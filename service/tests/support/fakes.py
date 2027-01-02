"""Test-only doubles: the explicitly synthetic controlled enqueue (U03 r7 §5B boundary statement) and an
activation manager with a VERIFIED snapshot that tests can change deterministically."""
from __future__ import annotations

from service.principal.activation import Snapshot


class SyntheticEmitter:
    """Records what it is given. Mode: accepted | would_block | unknown | timeout | raise.
    For raise, timeout and unknown, transport delivery is UNKNOWN and is recorded as such (T-6)."""

    def __init__(self, mode: str = "accepted") -> None:
        self.mode = mode
        self.calls: list = []     # (kind, payload, outcome)

    def __call__(self, kind, payload):
        if self.mode == "would_block":
            self.calls.append((kind, None, "would_block"))  # definite refusal: took nothing
            return "would_block"
        if self.mode == "raise":
            self.calls.append((kind, "UNKNOWN", "raise"))
            raise RuntimeError("synthetic transport failure")
        if self.mode in ("unknown", "timeout"):
            self.calls.append((kind, "UNKNOWN", self.mode))
            return self.mode
        self.calls.append((kind, payload, "accepted"))
        return "accepted"

    def kinds(self):
        return [k for k, _, o in self.calls if o == "accepted"]


class StubManager:
    def __init__(self, login="dpta_aaaaaaaaaaaaaaaa", actor_ref="actor-1", issuer="https://idp.test/realms/dpt",
                 subject="synthetic-sub-1") -> None:
        self.login = login
        self.stopped = False
        self.state = "VERIFIED"
        self.snapshot = Snapshot(login, 1, 1, 1, "0" * 64, 1, 16384, actor_ref, issuer, subject, ("scope-1",),
                                 "x" * 43, "VERIFIED")

    @property
    def verified(self):
        return self.snapshot if self.state == "VERIFIED" else None

    def load(self):
        """Simulates a reload that installs a new UNVERIFIED snapshot (R-m)."""
        s = self.snapshot
        self.snapshot = Snapshot(s.login, s.load_seq + 1, s.record_version + 1, s.binding_version, s.scope_digest,
                                 s.credential_generation, s.role_oid, s.actor_ref, s.issuer, s.subject, s.scope_refs,
                                 s.secret, "UNVERIFIED")
        self.state = "UNVERIFIED"

    def bump(self, *, binding_version=0, credential_generation=0):
        self.load()
        self.snapshot.binding_version += binding_version
        self.snapshot.credential_generation += credential_generation

    def verify_now(self):
        self.snapshot.state = "VERIFIED"
        self.state = "VERIFIED"

    def disable(self, reason):
        self.state = "DISABLED"


def track_issued(authority) -> dict:
    """S11 (S10-BE-02), test support only: record every Session issued by `authority`'s store, keyed by its
    issued-session identifier. Production tombstones and lineages hold identifiers only, so a test that inspects a
    session after it has ended resolves it through this registry, never through a production reference."""
    store = authority.sessions
    issued: dict = {}
    orig = store.issue

    def issue(*a, **kw):
        secret, s = orig(*a, **kw)
        issued[s.sid] = s
        return secret, s
    store.issue = issue
    return issued
