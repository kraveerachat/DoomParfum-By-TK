"""In-memory, single-instance session store (U03 r7 §5 "Session issuance, expiry, generation, revocation";
§14 E3, E4; U03-T06, T07). Principal-plan profile: 32-byte random secret (base64url, 43 characters),
SHA-256 verifier stored server-side and compared in constant time, 15 min idle, 8 h absolute (no extension
past absolute), ≤ 3 active sessions per subject (no eviction), ≤ 16 in total, a generation counter
incremented on end, revocation, privilege or binding change. Nothing is persisted: a restart ends every
session (U03-T07). The secret itself is never stored.
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import re
import secrets
from dataclasses import dataclass, field

from service.principal.errors import SafeError

SECRET_BYTES = 32
IDLE_MS = 15 * 60 * 1000
ABSOLUTE_MS = 8 * 60 * 60 * 1000
MAX_PER_SUBJECT = 3
MAX_TOTAL = 16
_B64URL43 = re.compile(r"[A-Za-z0-9_-]{43}")


def new_secret() -> tuple[str, bytes]:
    raw = secrets.token_bytes(SECRET_BYTES)
    text = base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")
    return text, hashlib.sha256(raw).digest()


def verifier_of(secret_text: str) -> bytes | None:
    """Strict format: exactly 43 base64url characters decoding to 32 bytes; else None."""
    if type(secret_text) is not str or not _B64URL43.fullmatch(secret_text):
        return None
    try:
        raw = base64.urlsafe_b64decode(secret_text + "=")
    except (binascii.Error, ValueError):
        return None
    if len(raw) != SECRET_BYTES or base64.urlsafe_b64encode(raw).rstrip(b"=").decode() != secret_text:
        return None
    return hashlib.sha256(raw).digest()


@dataclass(eq=False)
class Session:
    verifier: bytes = field(repr=False)
    login: str
    subject_key: tuple
    actor_ref: str
    created: int
    idle_expiry: int
    absolute_expiry: int
    record_version: int
    binding_version: int
    credential_generation: int
    generation: int = 1
    active: bool = True
    end_reason: str = ""
    # S11 (S10-BE-02; SUS-1 r8 AT-16, AT-20 (d)): opaque, non-authorizing issued-session identifier (random, unrelated
    # to the secret or its verifier). Attempt tombstones and lineages hold only this, never the Session itself.
    sid: str = field(default_factory=lambda: secrets.token_hex(16), repr=False)

    def live_at(self, now: int) -> bool:
        """Active and strictly before both expiries."""
        return self.active and now < self.idle_expiry and now < self.absolute_expiry


class SessionStore:
    def __init__(self, clock) -> None:
        self._clock = clock
        self._by_verifier: dict[bytes, Session] = {}
        self._by_sid: dict[str, Session] = {}       # S11: live sessions by issued-session identifier
        # S9 (Post-PR42 independent review, finding 3; U03 r7 §5C PH-8, PH-10): called synchronously, in the step
        # that ends a session by expiry, so that step is the one that observes the expiry for its publication
        # records (EXPIRED) as well. Never called for an end by revocation.
        self.on_expired = None

    def __len__(self) -> int:
        return len(self._by_verifier)

    def _expire_due(self, now: int) -> None:
        for s in list(self._by_verifier.values()):
            if not s.live_at(now):
                self.end(s, "expired")

    def issue(self, snapshot, now: int) -> tuple[str, Session]:
        """Requires a VERIFIED activation snapshot (§5A item 5; SUS-1 r8 AT-17 (5))."""
        if snapshot is None or snapshot.state != "VERIFIED":
            raise SafeError("temporarily_unavailable")
        self._expire_due(now)
        key = (snapshot.issuer, snapshot.subject)
        if sum(1 for s in self._by_verifier.values() if s.subject_key == key) >= MAX_PER_SUBJECT:
            raise SafeError("temporarily_unavailable")  # cap; no eviction
        if len(self._by_verifier) >= MAX_TOTAL:
            raise SafeError("temporarily_unavailable")
        secret_text, verifier = new_secret()
        absolute = now + ABSOLUTE_MS
        s = Session(verifier, snapshot.login, key, snapshot.actor_ref, now, min(now + IDLE_MS, absolute), absolute,
                    snapshot.record_version, snapshot.binding_version, snapshot.credential_generation)
        self._by_verifier[verifier] = s
        self._by_sid[s.sid] = s
        return secret_text, s

    def by_id(self, sid) -> Session | None:
        """S11 (S10-BE-02): resolve an issued-session identifier against the current authority: the Session only while
        it is still active in this store, otherwise None (an ended session is never resolvable again)."""
        if type(sid) is not str:
            return None
        s = self._by_sid.get(sid)
        return s if s is not None and s.active else None

    def lookup(self, secret_text: str, now: int) -> Session | None:
        verifier = verifier_of(secret_text)
        if verifier is None:
            return None
        s = self._by_verifier.get(verifier)
        if s is None or not hmac.compare_digest(s.verifier, verifier):
            return None
        if not s.live_at(now):
            self.end(s, "expired")
            return None
        return s

    def peek(self, secret_text: str, now: int) -> Session | None:
        """Like `lookup` but with no side effect (no expiry bookkeeping): used where a refusal must leave
        every state unchanged (SUS-1 r8 AT-11, AT-20 T0)."""
        verifier = verifier_of(secret_text)
        if verifier is None:
            return None
        s = self._by_verifier.get(verifier)
        if s is None or not hmac.compare_digest(s.verifier, verifier) or not s.live_at(now):
            return None
        return s

    def touch(self, s: Session, now: int) -> None:
        s.idle_expiry = min(now + IDLE_MS, s.absolute_expiry)  # never past absolute

    def end(self, s: Session, reason: str) -> None:
        if not s.active:
            return
        s.active = False
        s.end_reason = reason
        s.generation += 1
        self._by_verifier.pop(s.verifier, None)
        self._by_sid.pop(s.sid, None)
        if reason == "expired" and self.on_expired is not None:
            self.on_expired(s)

    def sessions_of_login(self, login: str) -> list[Session]:
        return [s for s in self._by_verifier.values() if s.login == login]

    def all(self) -> list[Session]:
        return list(self._by_verifier.values())
