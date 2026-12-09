"""Proof-validation profile and provider cache (SUS-1 r8 §4B PV-01 to PV-27; U03 r7 §5 "Trusted authentication
proof", §6B BC-7; U03-T24, T41, T42 cache part).

Library boundary (PV-18, stack ADR r4 §4.6, IMP-APP-01 S2 direction D1): joserfc 1.8.0 verifies the JWS
signature with an explicit algorithm list and nothing else; its decoded header and claims are never read
(PV-21). Every PV rule is the service's own code. The PKCE S256 challenge uses Authlib 1.9.11's RFC 7636
primitive (`oidc.py`). No other Authlib module is used.

Clocks: `now_ms` is the monotonic clock (cache ages, deadlines); token times use the wall clock in whole
seconds (`wall_s`), with T = 30 s tolerance only in the frozen direction and A = 300 s proof age.
"""
from __future__ import annotations

import asyncio
import base64
import binascii
import hashlib
import hmac
import json
import re
from dataclasses import dataclass, field

from service.principal.strict_json import StrictJSONError, parse_strict

T_S = 30                    # frozen clock tolerance, provider proof only
A_S = 300                   # frozen proof age (auth_time, iat)
MAX_INT = 2 ** 53 - 1
TOKEN_RESPONSE_CAP = 65536  # PV-03 / PV-19
DISCOVERY_CAP = 65536
KEYSET_CAP = 65536
HEADER_CAP = 1024
CLAIMS_CAP = 4096
ID_TOKEN_CAP = 4096         # PV-20 (frozen)
ALG = "RS256"               # PV-04 / KC-D4
KEYSET_FRESH_MS = 300_000   # PV-24 (b)
KEYSET_FALLBACK_MS = 900_000
DISCOVERY_CUTOFF_MS = 3_600_000  # PV-24 (c), hard
UNKNOWN_KID_INTERVAL_MS = 60_000  # PV-24 (d)
MAX_KEYS = 10
PRIVATE_MEMBERS = frozenset({"d", "p", "q", "dp", "dq", "qi", "oth", "k"})
HEADER_MEMBERS = frozenset({"alg", "kid", "typ"})
_B64URL = re.compile(r"[A-Za-z0-9_-]+")
_VISIBLE = re.compile(r"[\x21-\x7e]+")


class ProofError(Exception):
    """Every PV failure. `reason` is a fixed internal word for tests and sanitized counters (PV-26)."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


class FetchFailure(Exception):
    """A provider fetch failed. kind: 'transient' or 'definitive' (PV-24 (b), (c))."""

    def __init__(self, kind: str) -> None:
        if kind not in ("transient", "definitive"):
            raise ValueError("kind")
        super().__init__(kind)
        self.kind = kind


@dataclass(frozen=True)
class ProviderConfig:
    issuer: str
    client_id: str
    redirect_uri: str
    authorization_endpoint: str
    token_endpoint: str
    jwks_uri: str
    discovery_url: str
    config_version: int
    client_secret: str = field(repr=False)


@dataclass(frozen=True)
class EligibleKey:
    kid: str
    thumbprint: str         # RFC 7638 JWK SHA-256 thumbprint over (e, kty, n), base64url
    jwk: dict = field(repr=False)


@dataclass(frozen=True)
class KeySnapshot:
    version: int
    keys: dict              # kid -> EligibleKey


@dataclass(frozen=True)
class ValidatedProof:
    issuer: str
    subject: str
    kid: str
    thumbprint: str
    snapshot_version: int


# ---------------------------------------------------------------------------------------------- helpers
def b64url_decode(seg: str) -> bytes:
    """Strict base64url without padding; non-canonical encodings refused."""
    if type(seg) is not str or not seg or not _B64URL.fullmatch(seg) or len(seg) % 4 == 1:
        raise ProofError("encoding")
    try:
        raw = base64.urlsafe_b64decode(seg + "=" * (-len(seg) % 4))
    except (binascii.Error, ValueError):
        raise ProofError("encoding") from None
    if base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii") != seg:
        raise ProofError("encoding")
    return raw


def b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def rfc7638_thumbprint(n: str, e: str) -> str:
    canonical = json.dumps({"e": e, "kty": "RSA", "n": n}, separators=(",", ":"), sort_keys=True)
    return b64url(hashlib.sha256(canonical.encode("ascii")).digest())


def _json_int(v) -> int:
    """PV-05: a JSON integer in 0 … 2^53−1; bool (an int subclass) and every other type refused."""
    if type(v) is not int or v < 0 or v > MAX_INT:
        raise ProofError("claim_type")
    return v


def _strict(raw: bytes, cap: int):
    try:
        return parse_strict(raw, max_bytes=cap)
    except StrictJSONError:
        raise ProofError("parse") from None


# ---------------------------------------------------------------------------------------------- documents
def parse_discovery(raw: bytes, cfg: ProviderConfig) -> None:
    """PV-19 and PV-24 (c): strict parse; issuer and every endpoint used byte-equal to the pinned values."""
    doc = _strict(raw, DISCOVERY_CAP)
    if type(doc) is not dict:
        raise ProofError("discovery")
    for key, pinned in (("issuer", cfg.issuer), ("authorization_endpoint", cfg.authorization_endpoint),
                        ("token_endpoint", cfg.token_endpoint), ("jwks_uri", cfg.jwks_uri)):
        if type(doc.get(key)) is not str or doc[key] != pinned:
            raise ProofError("discovery")


def parse_keyset(raw: bytes) -> dict:
    """PV-19, PV-23. Returns kid -> EligibleKey. A refusal of the whole set raises ProofError."""
    doc = _strict(raw, KEYSET_CAP)
    if type(doc) is not dict or set(doc) != {"keys"} or type(doc["keys"]) is not list:
        raise ProofError("keyset")
    keys = doc["keys"]
    if len(keys) > MAX_KEYS:
        raise ProofError("keyset")
    seen, eligible = set(), {}
    for k in keys:
        if type(k) is not dict:
            raise ProofError("keyset")
        if PRIVATE_MEMBERS & set(k):
            raise ProofError("keyset")  # a private-key member refuses the whole set
        kid = k.get("kid")
        if kid is not None:
            if type(kid) is not str:
                raise ProofError("keyset")
            if kid in seen:
                raise ProofError("keyset")  # duplicate kid refuses the whole set
            seen.add(kid)
        key = _eligible(k)
        if key is not None:
            eligible[key.kid] = key
    return eligible


def _eligible(k: dict) -> EligibleKey | None:
    kid = k.get("kid")
    if type(kid) is not str or not (1 <= len(kid) <= 128) or not _VISIBLE.fullmatch(kid):
        return None
    if k.get("kty") != "RSA":
        return None
    if "use" in k and k["use"] != "sig":
        return None
    if "alg" in k and k["alg"] != ALG:
        return None
    if "key_ops" in k and (type(k["key_ops"]) is not list or "verify" not in k["key_ops"]):
        return None
    n, e = k.get("n"), k.get("e")
    if type(n) is not str or type(e) is not str:
        return None
    try:
        n_raw, e_raw = b64url_decode(n), b64url_decode(e)
    except ProofError:
        return None
    if n_raw[:1] == b"\x00" or int.from_bytes(e_raw, "big") != 65537:
        return None
    bits = int.from_bytes(n_raw, "big").bit_length()
    if not (2048 <= bits <= 4096):
        return None
    # Only the required RSA members are imported; x5c / x5u / certificate members are ignored (PV-23).
    return EligibleKey(kid, rfc7638_thumbprint(n, e), {"kty": "RSA", "n": n, "e": e})


def parse_token_response(raw: bytes) -> tuple[str, str]:
    """PV-03 / PV-19: JSON ≤ 65536 B, token_type Bearer (case-insensitive), an id_token. Returns
    (id_token, access_token or None when the member is absent). The access token is never decoded; a refresh
    token is discarded unread."""
    doc = _strict(raw, TOKEN_RESPONSE_CAP)
    if type(doc) is not dict:
        raise ProofError("token_response")
    tt, idt, at = doc.get("token_type"), doc.get("id_token"), doc.get("access_token")
    if type(tt) is not str or tt.lower() != "bearer" or type(idt) is not str or (at is not None and type(at) is not str):
        raise ProofError("token_response")
    return idt, at


# ---------------------------------------------------------------------------------------------- ID token
@dataclass(frozen=True)
class ParsedToken:
    header: dict
    claims: dict
    kid: str


def parse_id_token(token: str) -> ParsedToken:
    """PV-20, PV-21, PV-22, PV-03 (header): the service's own strict parse of the exact segment bytes."""
    if type(token) is not str:
        raise ProofError("shape")
    try:
        encoded = token.encode("ascii")
    except UnicodeEncodeError:
        raise ProofError("shape") from None
    if len(encoded) > ID_TOKEN_CAP:
        raise ProofError("size")
    segs = token.split(".")
    if len(segs) != 3 or not all(segs):
        raise ProofError("shape")  # compact JWS only: an encrypted (5-segment) token is refused
    header_raw, claims_raw = b64url_decode(segs[0]), b64url_decode(segs[1])
    b64url_decode(segs[2])
    header = _strict(header_raw, HEADER_CAP)
    claims = _strict(claims_raw, CLAIMS_CAP)
    if type(header) is not dict or type(claims) is not dict:
        raise ProofError("shape")
    if not set(header) <= HEADER_MEMBERS:
        raise ProofError("header")  # crit, jku, x5u, jwk, x5c, x5t or anything else
    if header.get("alg") != ALG:
        raise ProofError("alg")
    if "typ" in header and (type(header["typ"]) is not str or header["typ"].lower() != "jwt"):
        raise ProofError("typ")
    kid = header.get("kid")
    if type(kid) is not str or not (1 <= len(kid) <= 128) or not _VISIBLE.fullmatch(kid):
        raise ProofError("kid")
    return ParsedToken(header, claims, kid)


def verify_signature(token: str, key: EligibleKey) -> None:
    """joserfc verifies the signature only, with the explicit allowlist (PV-04); its output is discarded."""
    from joserfc import jws  # noqa: PLC0415
    from joserfc.jwk import RSAKey  # noqa: PLC0415
    try:
        jws.deserialize_compact(token, RSAKey.import_key(dict(key.jwk)), algorithms=[ALG])
    except Exception:  # noqa: BLE001 - any library refusal is one fixed failure
        raise ProofError("signature") from None


def validate_claims(c: dict, *, cfg: ProviderConfig, nonce: str, access_token: str | None, now_s: int) -> str:
    """PV-05 to PV-14. Returns the subject. PV-14 (S4, review R2): an `at_hash` is compared only with an actual
    access token of the same response; an absent or empty access token with an `at_hash` present is refused,
    never compared against a substituted empty string."""
    if type(c.get("iss")) is not str or c["iss"] != cfg.issuer:
        raise ProofError("iss")
    aud = c.get("aud")
    if not (aud == cfg.client_id and type(aud) is str) and not (
            type(aud) is list and len(aud) == 1 and type(aud[0]) is str and aud[0] == cfg.client_id):
        raise ProofError("aud")
    if "azp" in c and (type(c["azp"]) is not str or c["azp"] != cfg.client_id):
        raise ProofError("azp")
    tn = c.get("nonce")
    if type(tn) is not str or not hmac.compare_digest(tn.encode(), nonce.encode()):
        raise ProofError("nonce")
    sub = c.get("sub")
    if type(sub) is not str or not (1 <= len(sub) <= 255) or not _VISIBLE.fullmatch(sub):
        raise ProofError("sub")
    if "typ" in c and c["typ"] != "ID":
        raise ProofError("typ")
    for name in ("auth_time", "iat", "exp"):
        if name not in c:
            raise ProofError(name)
    auth_time, iat, exp = _json_int(c["auth_time"]), _json_int(c["iat"]), _json_int(c["exp"])
    if auth_time > now_s + T_S or now_s - auth_time > A_S or auth_time > iat:
        raise ProofError("auth_time")
    if iat > now_s + T_S or now_s - iat > A_S:
        raise ProofError("iat")
    if not (exp > iat and now_s < exp + T_S):
        raise ProofError("exp")
    if "nbf" in c and _json_int(c["nbf"]) > now_s + T_S:
        raise ProofError("nbf")
    if "at_hash" in c:
        if type(access_token) is not str or not access_token:
            raise ProofError("at_hash")
        try:
            encoded = access_token.encode("ascii", "strict")
        except UnicodeEncodeError:
            raise ProofError("at_hash") from None
        expected = b64url(hashlib.sha256(encoded).digest()[:16])
        if type(c["at_hash"]) is not str or not hmac.compare_digest(c["at_hash"].encode(), expected.encode()):
            raise ProofError("at_hash")
    return sub


# ---------------------------------------------------------------------------------------------- cache
@dataclass
class _Refresh:
    seq: int
    deadline_ms: int        # D_r, fixed at submission (PV-24 (i), BC-7)
    future: asyncio.Future


class ProviderCache:
    """PV-24 one cache rule, PV-27 snapshot at issuance, BC-7 cache-owned refreshes.

    `fetch(kind, deadline_ms) -> bytes` performs one back-channel fetch (raises FetchFailure); production
    binds it to the H1 BackChannel. Every state change happens in one synchronous step on the loop.
    """

    def __init__(self, cfg: ProviderConfig, clock, fetch) -> None:
        self.cfg = cfg
        self.clock = clock
        self._fetch = fetch
        self.discovery_ok_at: int | None = None
        self.discovery_unusable = False
        self.keyset: KeySnapshot | None = None
        self.keyset_ok_at: int | None = None
        self.keyset_unusable = False
        self._snapshot_version = 0
        self._seq = {"discovery": 0, "keyset": 0}
        self._applied_seq = {"discovery": 0, "keyset": 0}
        self._inflight: dict = {}
        self._last_unknown_kid_refresh: int | None = None
        self.counters = {"discarded_late": 0, "transient": 0, "definitive": 0, "fetches": 0}

    # -- state predicates (no change) ------------------------------------------------------------------
    def _age(self, ok_at: int | None, now: int) -> int | None:
        return None if ok_at is None else now - ok_at

    def discovery_usable(self, now: int | None = None) -> bool:
        now = self.clock.now_ms() if now is None else now
        age = self._age(self.discovery_ok_at, now)
        return not self.discovery_unusable and age is not None and age < DISCOVERY_CUTOFF_MS

    def keyset_usable(self, now: int | None = None, *, allow_fallback: bool) -> bool:
        now = self.clock.now_ms() if now is None else now
        age = self._age(self.keyset_ok_at, now)
        if self.keyset_unusable or age is None or self.keyset is None:
            return False
        return age < (KEYSET_FALLBACK_MS if allow_fallback else KEYSET_FRESH_MS)

    def key_current(self, kid: str, thumbprint: str) -> bool:
        """PV-27 / AT-17 (4): the newest usable snapshot holds `kid` with exactly this thumbprint, and the
        discovery document is usable (PV-24 (f) precedence)."""
        if not self.discovery_usable() or not self.keyset_usable(allow_fallback=True):
            return False
        k = self.keyset.keys.get(kid)
        return k is not None and hmac.compare_digest(k.thumbprint, thumbprint)

    # -- refreshes (cache-owned, single-flight) ----------------------------------------------------------
    def _start_refresh(self, kind: str, deadline_ms: int) -> _Refresh:
        cur = self._inflight.get(kind)
        if cur is not None:
            return cur  # single-flight: waiters share it, each within its own deadline
        self._seq[kind] += 1
        loop = asyncio.get_running_loop()
        ref = _Refresh(self._seq[kind], deadline_ms, loop.create_future())
        self._inflight[kind] = ref
        self.counters["fetches"] += 1

        async def run() -> None:
            try:
                raw = await self._fetch(kind, deadline_ms)
                outcome = ("ok", raw)
            except FetchFailure as exc:
                outcome = ("fail", exc.kind)
            except BaseException:  # noqa: BLE001 - any other failure of the fetch is transient
                outcome = ("fail", "transient")
            self.apply(kind, ref, outcome)

        asyncio.ensure_future(run())  # owned by the cache: never cancelled by a waiter (BC-7)
        return ref

    def apply(self, kind: str, ref: _Refresh, outcome) -> None:
        """One step (BC-7, PV-24 (i)): applied only if now < D_r; at or after D_r discarded as transient."""
        now = self.clock.now_ms()
        if self._inflight.get(kind) is ref:
            del self._inflight[kind]
        if now >= ref.deadline_ms:
            self.counters["discarded_late"] += 1
            result = "transient"
        elif ref.seq <= self._applied_seq[kind]:
            result = "transient"  # an older refresh than one already applied never wins
        elif outcome[0] == "fail":
            result = outcome[1]
        else:
            result = self._classify_and_apply(kind, outcome[1], now, ref.seq)
        if result in ("transient", "definitive"):
            self.counters[result] += 1
            if result == "definitive":
                if kind == "keyset":
                    self.keyset_unusable = True
                else:
                    self.discovery_unusable = True
        if not ref.future.done():
            ref.future.set_result(result)

    def _classify_and_apply(self, kind: str, raw: bytes, now: int, seq: int) -> str:
        try:
            if kind == "discovery":
                parse_discovery(raw, self.cfg)
            else:
                keys = parse_keyset(raw)
        except ProofError:
            return "definitive"  # a 200 that fails PV-19 / PV-23 / pinning
        self._applied_seq[kind] = seq
        if kind == "discovery":
            self.discovery_ok_at, self.discovery_unusable = now, False
        else:
            self._snapshot_version += 1
            self.keyset = KeySnapshot(self._snapshot_version, keys)
            self.keyset_ok_at, self.keyset_unusable = now, False
        return "ok"

    async def _await(self, ref: _Refresh, deadline_ms: int) -> str:
        remaining = (deadline_ms - self.clock.now_ms()) / 1000
        if remaining <= 0:
            raise ProofError("deadline")
        try:
            return await asyncio.wait_for(asyncio.shield(ref.future), timeout=remaining)
        except TimeoutError:
            raise ProofError("deadline") from None

    async def ensure_discovery(self, deadline_ms: int) -> None:
        if self.discovery_usable():
            return
        await self._await(self._start_refresh("discovery", deadline_ms), deadline_ms)
        if not self.discovery_usable():
            raise ProofError("discovery_unusable")  # hard cutoff: no stale fallback (PV-24 (c))

    async def key_for(self, kid: str, deadline_ms: int) -> tuple[EligibleKey, int]:
        """Returns (key, snapshot version) from the newest usable snapshot, refreshing per PV-24."""
        now = self.clock.now_ms()
        refreshed = False
        if not self.keyset_usable(now, allow_fallback=False):
            result = await self._await(self._start_refresh("keyset", deadline_ms), deadline_ms)
            if result == "definitive" or not self.keyset_usable(allow_fallback=(result == "transient")):
                raise ProofError("keyset_unusable")
            refreshed = result == "ok"
        snap = self.keyset
        key = snap.keys.get(kid)
        if key is None and refreshed:
            raise ProofError("unknown_kid")  # absent from a snapshot fetched for this very callback
        if key is None:
            now = self.clock.now_ms()
            last = self._last_unknown_kid_refresh
            if last is not None and now - last < UNKNOWN_KID_INTERVAL_MS and "keyset" not in self._inflight:
                raise ProofError("unknown_kid")  # inside the 60 s interval: refused (PV-24 (d))
            if "keyset" not in self._inflight:
                self._last_unknown_kid_refresh = now
            result = await self._await(self._start_refresh("keyset", deadline_ms), deadline_ms)
            if result != "ok" and not self.keyset_usable(allow_fallback=(result == "transient")):
                raise ProofError("keyset_unusable")
            snap = self.keyset
            key = snap.keys.get(kid) if snap is not None else None
            if key is None:
                raise ProofError("unknown_kid")
        return key, snap.version


# ---------------------------------------------------------------------------------------------- validation
async def validate_proof(*, cfg: ProviderConfig, cache: ProviderCache, token_response: bytes, nonce: str,
                         deadline_ms: int, now_s: int | None = None, wall_s=None) -> ValidatedProof:
    """The whole §4B profile for one callback's token response. Every failure raises ProofError.

    Time sampling (S4, review R2): with `wall_s` (the production path) the wall clock is read at the claim
    checks, AFTER the possibly asynchronous key-set refresh, so a refresh that crosses a token time boundary
    is judged at the time of the check. `now_s` (a fixed value) remains for deterministic unit tests only."""
    if (now_s is None) == (wall_s is None):
        raise ValueError("exactly one of now_s / wall_s")
    id_token, access_token = parse_token_response(token_response)
    parsed = parse_id_token(id_token)
    key, version = await cache.key_for(parsed.kid, deadline_ms)
    verify_signature(id_token, key)
    checked_at = wall_s() if wall_s is not None else now_s
    subject = validate_claims(parsed.claims, cfg=cfg, nonce=nonce, access_token=access_token, now_s=checked_at)
    return ValidatedProof(cfg.issuer, subject, key.kid, key.thumbprint, version)
