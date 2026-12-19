"""Authentication transactions and the sign-in callback (SUS-1 r8 §4A AT-01 to AT-20, §4B; U03 r7 §6A AD-3 to
AD-5, AD-11, §6B BC-1, BC-5; §5E I-AUTH A-1 to A-20, I-ADM F-1 to F-8; U03-T28, T40, T47).

Every public method except `callback` is ONE non-yielding step on the event loop (no `await`), so a check and
its effect can never be separated by another coroutine (AT-09, AT-17, AT-19, AD-7). `callback` awaits only the
back-channel; it owns its record between the T3 step and its completion step.

Records: PENDING and IN_EXCHANGE are live; COMPLETED, FAILED, SUPERSEDED and EXPIRED are terminal and never
change (AT-20 (a)); a terminal record is a non-authorizing tombstone until creation + 300 s (AT-16). S9 (Post-PR42
independent review, finding 4): the terminal transition is ONE step (`_terminal`) that also discards every live-only
field (PKCE verifier, nonce, state, return route, intent, language, configuration version, binding epoch, owner);
a tombstone keeps only its verifier, lineage, state, purge timing and, for COMPLETED, the IDENTIFIER of the session it
issued (S11, S10-BE-02: never the Session object; a lineage likewise keeps only identifiers). Rows of the
AT-20 table are returned as strings ("T0" … "T14") for the deterministic tests; they never reach a response.
"""
from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import re
import secrets
import urllib.parse
from dataclasses import dataclass, field

from authlib.oauth2.rfc7636 import create_s256_code_challenge

from service.principal.admission import AuthAdmission
from service.principal.errors import SafeError
from service.principal.proof import (FetchFailure, ProofError, ProviderCache, ProviderConfig, parse_token_response,
                                     validate_proof)
from service.principal.session import verifier_of

TXN_COOKIE = "__Host-dpt-txn"
SESSION_COOKIE = "__Host-dpt-session"
LIFETIME_MS = 300_000       # AT-09 (frozen ≤ 5 min, single use)
MAX_RECORDS = 64            # AT-09 / AT-16: including tombstones; none evicted early
REQUEST_DEADLINE_MS = 5000  # frozen request deadline
BACKCHANNEL_MS = 4000       # BC-1: D = callback admission + 4000 ms
RETURN_ROUTES = frozenset({"home", "explore", "notes", "about", "settings"})
INTENTS = frozenset({"sign_in", "switch"})
LANGS = frozenset({"en", "th"})
START_BODY_MAX = 256        # AT-14

PENDING, IN_EXCHANGE, COMPLETED, FAILED, SUPERSEDED, EXPIRED = (
    "PENDING", "IN_EXCHANGE", "COMPLETED", "FAILED", "SUPERSEDED", "EXPIRED")
LIVE = frozenset({PENDING, IN_EXCHANGE})
TERMINAL = frozenset({COMPLETED, FAILED, SUPERSEDED, EXPIRED})

_B64URL43 = re.compile(r"[A-Za-z0-9_-]{43}")
_VISIBLE = re.compile(r"[\x21-\x7e]+")
_ERROR_TOKEN = re.compile(r"[\x20\x21\x23-\x5b\x5d-\x7e]{1,64}")  # RFC 6749 error-code characters


def _token43() -> str:
    return base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=").decode("ascii")


def session_cookie(secret: str) -> str:
    return f"{SESSION_COOKIE}={secret}; Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=28800"


def clear_session_cookie() -> str:
    return f"{SESSION_COOKIE}=; Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=0"


def txn_cookie(handle: str) -> str:
    return f"{TXN_COOKIE}={handle}; Secure; HttpOnly; Path=/; SameSite=Lax; Max-Age=300"


def clear_txn_cookie() -> str:
    return f"{TXN_COOKIE}=; Secure; HttpOnly; Path=/; SameSite=Lax; Max-Age=0"


def pkce_challenge(verifier: str) -> str:
    """PKCE S256 via Authlib 1.9.11's RFC 7636 primitive (the one Authlib use; S2 direction D1)."""
    return create_s256_code_challenge(verifier)


@dataclass(eq=False)
class Lineage:
    id: int
    generation: int = 0
    current: "TxnRecord | None" = None
    session_ids: list = field(default_factory=list)   # S11: identifiers of sessions revocation may still need
    records: int = 0


@dataclass(eq=False)
class TxnRecord:
    verifier: bytes = field(repr=False)
    lineage: Lineage = field(repr=False)
    attempt_gen: int
    created: int
    expiry: int
    state_param: str = field(repr=False)
    nonce: str = field(repr=False)
    code_verifier: str = field(repr=False)
    return_route: str
    intent: str
    lang: str
    config_version: int
    epoch_start: int
    state: str = PENDING
    owner: object = None
    session_id: str | None = None   # S11: identifier of the session a COMPLETED attempt issued (AT-16, AT-20 (d))


@dataclass(frozen=True)
class StartResult:
    row: str
    location: str
    set_cookies: tuple


@dataclass
class Owned:
    token: object
    record: TxnRecord
    request_deadline: int
    bc_deadline: int
    control: object = None   # S5 (review R2): the owning request's CallbackControl, or None
    return_route: str = ""   # S9 (finding 4): copied at T3, so the terminal record need not keep them
    lang: str = ""


@dataclass(frozen=True)
class CallbackParams:
    shape: str               # "success" | "error" | "invalid"
    code: str = field(default="", repr=False)
    state: str = field(default="", repr=False)
    iss: str = ""


@dataclass(frozen=True)
class CallbackResult:
    row: str
    ok: bool
    return_route: str = ""
    lang: str = ""
    set_cookies: tuple = ()


def parse_start_body(raw: bytes) -> tuple[str, str]:
    """AT-14 start body: urlencoded, ≤ 256 B, keys `return` and `intent` only, closed values, no duplicates,
    no empty values. Raises SafeError('invalid_request')."""
    if len(raw) > START_BODY_MAX:
        raise SafeError("invalid_request")
    try:
        text = raw.decode("ascii")
        pairs = urllib.parse.parse_qsl(text, keep_blank_values=True, strict_parsing=bool(text),
                                       encoding="ascii", errors="strict", max_num_fields=2)
    except (UnicodeDecodeError, ValueError):
        raise SafeError("invalid_request") from None
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys) or not set(keys) <= {"return", "intent"}:
        raise SafeError("invalid_request")
    d = dict(pairs)
    ret, intent = d.get("return", "home"), d.get("intent", "sign_in")
    if ret not in RETURN_ROUTES or intent not in INTENTS:
        raise SafeError("invalid_request")
    return ret, intent


def parse_callback_params(raw_query: bytes, issuer: str) -> CallbackParams:
    """AT-14 callback: the success shape {code, state, iss, session_state}, or the error shape {error, state,
    iss} plus optional error_description, error_uri (discarded unread) and session_state. Never raises."""
    bad = CallbackParams("invalid")
    try:
        text = raw_query.decode("ascii")
        pairs = urllib.parse.parse_qsl(text, keep_blank_values=True, strict_parsing=True, encoding="utf-8",
                                       errors="strict", max_num_fields=8)
    except (UnicodeDecodeError, ValueError):
        return bad
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys):
        return bad
    d = dict(pairs)
    if not (type(d.get("state")) is str and _B64URL43.fullmatch(d["state"])):
        return bad
    if d.get("iss") != issuer:  # byte-equal, no normalization (PV-09)
        return bad
    if "session_state" in d and not (1 <= len(d["session_state"]) <= 256 and _VISIBLE.fullmatch(d["session_state"])):
        return bad
    if "code" in d and "error" in d:
        return bad
    if "code" in d:
        if set(d) != {"code", "state", "iss", "session_state"}:
            return bad
        if not (1 <= len(d["code"]) <= 1024 and _VISIBLE.fullmatch(d["code"])):
            return bad
        return CallbackParams("success", d["code"], d["state"], d["iss"])
    if "error" in d:
        if not {"error", "state", "iss"} <= set(d) <= {"error", "error_description", "error_uri", "state", "iss",
                                                        "session_state"}:
            return bad
        if not _ERROR_TOKEN.fullmatch(d["error"]):
            return bad
        if len(d.get("error_description", "")) > 512 or len(d.get("error_uri", "")) > 512:
            return bad
        return CallbackParams("error", "", d["state"], d["iss"])
    return bad


class AuthTransactions:
    def __init__(self, authority, admission: AuthAdmission, cfg: ProviderConfig, cache: ProviderCache, *,
                 token_post, wall_s) -> None:
        self.authority = authority
        self.clock = authority.clock
        self.admission = admission
        self.cfg = cfg
        self.cache = cache
        self._token_post = token_post   # async (body: bytes, headers: dict, deadline_ms) -> (status, ctype, body)
        self._wall_s = wall_s           # wall clock, whole seconds (token times)
        self.records: dict[bytes, TxnRecord] = {}
        self._lineage_ids = 0
        self.rows: dict[str, int] = {}  # sanitized per-row counters (tests and DG-1 aggregates)

    # ------------------------------------------------------------------ helpers (no state change)
    def _row(self, row: str) -> str:
        self.rows[row] = self.rows.get(row, 0) + 1
        return row

    def live_count(self) -> int:
        return sum(1 for r in self.records.values() if r.state in LIVE)

    @staticmethod
    def _terminal(rec: TxnRecord, state: str, session=None) -> None:
        """S9 (finding 4; AT-16, AT-20 (a)): ONE step. The record becomes terminal and, in the same step, keeps only
        terminal metadata: its verifier (lookup), lineage, state, creation time (purge timing) and, for COMPLETED,
        the issued session's IDENTIFIER (AT-11 (e) revocation on a restart; S11, S10-BE-02: no Session reference).
        Every live-only field is discarded."""
        rec.state = state
        rec.session_id = session.sid if (state == COMPLETED and session is not None) else None
        rec.code_verifier = rec.nonce = rec.state_param = ""
        rec.return_route = rec.intent = rec.lang = ""
        rec.config_version = rec.epoch_start = 0
        rec.owner = None

    def _compact(self, lineage: Lineage) -> None:
        """S9 (finding 4): drop ended sessions from the lineage. Only an active session can need revocation, so
        the lineage keeps every session revocation still requires, and its size stays bounded by the per-subject
        session cap across any number of serial renewals. S11 (S10-BE-02): identifiers only, resolved against the
        current session authority."""
        lineage.session_ids = [i for i in lineage.session_ids if self.authority.sessions.by_id(i) is not None]

    def _lookup(self, handle: str | None) -> TxnRecord | None:
        if not handle:
            return None
        verifier = verifier_of(handle)
        if verifier is None:
            return None
        rec = self.records.get(verifier)
        return rec if rec is not None and hmac.compare_digest(rec.verifier, verifier) else None

    # ------------------------------------------------------------------ expiry and purge (T8, T13)
    def purge(self) -> None:
        now = self.clock.now_ms()
        for rec in list(self.records.values()):
            if rec.state in LIVE and now >= rec.expiry:
                self._terminal(rec, EXPIRED)             # T8
                self._row("T8")
            if rec.state in TERMINAL and now >= rec.created + LIFETIME_MS:
                del self.records[rec.verifier]           # T13
                rec.lineage.records -= 1
                self._row("T13")
                if rec.lineage.current is rec:
                    rec.lineage.current = None

    # ------------------------------------------------------------------ start (AT-01, AT-11, AT-16, AT-19)
    def start(self, *, session_secret: str | None, txn_handle: str | None, return_route: str, intent: str,
              lang: str) -> StartResult:
        """ONE step. The route layer has already applied AT-01 (Origin, Sec-Fetch-Site), AT-04 and AT-14.
        Every refusal raises SafeError before any state change (T0)."""
        if return_route not in RETURN_ROUTES or intent not in INTENTS or lang not in LANGS:
            raise SafeError("invalid_request")
        now = self.clock.now_ms()
        # -- decisions, no state change ---------------------------------------------------------------
        active = None
        if session_secret is not None:
            if verifier_of(session_secret) is None:
                raise SafeError("invalid_request")                      # AT-11 (c)
            try:
                active = self.authority.sessions.peek(session_secret, now)
            except Exception:  # noqa: BLE001 - AT-11 (d): the authority cannot be consulted
                raise SafeError("temporarily_unavailable") from None
        self.purge()  # expiry bookkeeping only (T8/T13); never a refusal's side effect on live state
        if len(self.records) >= MAX_RECORDS:
            raise SafeError("rate_limited")                             # AT-09 bound; no eviction
        found = self._lookup(txn_handle)
        self.admission.admit_start(self.live_count())                   # AD-11 (1)-(3); records the start last
        # -- accepted: effects in this same step --------------------------------------------------------
        cookies = []
        if session_secret is not None:
            if active is not None:
                self.authority.revoke_session(active, "signin_start")   # AT-11 (a), before the transaction
            cookies.append(clear_session_cookie())                      # AT-11 (a), (b)
        if found is None:
            self._lineage_ids += 1
            lineage, row = Lineage(self._lineage_ids), "T1"
        elif found.state in LIVE:
            lineage, row = found.lineage, "T2"
            self._terminal(found, SUPERSEDED)                           # AT-16: terminal in the start's step
        else:
            lineage, row = found.lineage, "T2a"                         # tombstone left unchanged
            cur = lineage.current
            if cur is not None and cur is not found and cur.state in LIVE:
                self._terminal(cur, SUPERSEDED)
            issued = self.authority.sessions.by_id(found.session_id) if found.state == COMPLETED else None
            if issued is not None:                                      # S11: resolved from the current authority
                self.authority.revoke_session(issued, "signin_restart")
        if row in ("T2", "T2a"):
            for sid in list(lineage.session_ids):                       # AT-11 (e): any still-active lineage session
                s = self.authority.sessions.by_id(sid)
                if s is not None:
                    self.authority.revoke_session(s, "signin_restart")
            self._compact(lineage)                                      # S9: ended sessions are not retained
        lineage.generation += 1
        handle = _token43()
        rec = TxnRecord(hashlib.sha256(base64.urlsafe_b64decode(handle + "=")).digest(), lineage, lineage.generation,
                        now, now + LIFETIME_MS, _token43(), _token43(), _token43(), return_route, intent, lang,
                        self.cfg.config_version, self.authority.binding_epoch)
        self.records[rec.verifier] = rec
        lineage.current = rec
        lineage.records += 1
        cookies.insert(0, txn_cookie(handle))
        return StartResult(self._row(row), self._authorization_url(rec), tuple(cookies))

    def _authorization_url(self, rec: TxnRecord) -> str:
        """PV-01 closed parameter set; PV-02 max_age=300; prompt=login only for `switch` (AT-13)."""
        params = [("response_type", "code"), ("client_id", self.cfg.client_id), ("redirect_uri", self.cfg.redirect_uri),
                  ("scope", "openid"), ("response_mode", "query"), ("state", rec.state_param), ("nonce", rec.nonce),
                  ("code_challenge", pkce_challenge(rec.code_verifier)), ("code_challenge_method", "S256"),
                  ("max_age", "300")]
        if rec.intent == "switch":
            params.append(("prompt", "login"))
        params.append(("ui_locales", rec.lang))
        return self.cfg.authorization_endpoint + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)

    # ------------------------------------------------------------------ callback classification (rule (f))
    def classify(self, slot, *, txn_handle: str | None, params: CallbackParams,
                 session_secret: str | None, request_deadline: int, bc_deadline: int) -> tuple[str, Owned | None]:
        """ONE step: exactly one AT-20 row for a newly arriving callback that passed AT-04 and the size checks."""
        if slot is None:
            return self._row("T11"), None                                  # (1) budget, before any lookup
        # (2) lookup FIRST (S4, review R2): a whole-store purge before the lookup could remove a matched record
        # that is retained until this instant and turn T8 → T9 into an unmatched T14.
        rec = self._lookup(txn_handle)
        if rec is not None and rec.state in LIVE and self.clock.now_ms() >= rec.expiry:
            self._terminal(rec, EXPIRED)                                   # (3) T8 for the found record
            self._row("T8")
        self.purge()                                                       # expiry/purge of the other records
        if rec is None:
            return self._row("T14"), None                                  # (2)
        if rec.state in TERMINAL:
            return self._row("T9"), None                                   # (4)
        if rec.state == IN_EXCHANGE:
            return self._row("T10"), None                                  # (5)
        token = object()                                                   # (6) a current PENDING record
        rec.owner = token
        if (params.shape != "success" or not hmac.compare_digest(params.state.encode(), rec.state_param.encode())
                or params.iss != self.cfg.issuer):
            self._terminal(rec, FAILED)                                    # T4, incl. a provider denial
            return self._row("T4"), None
        rec.state = IN_EXCHANGE                                            # T3
        if session_secret is not None:                                     # AT-06: only the T3 callback revokes
            s = self.authority.sessions.peek(session_secret, self.clock.now_ms())
            if s is not None:
                self.authority.revoke_session(s, "signin_fixation")
        return self._row("T3"), Owned(token, rec, request_deadline, bc_deadline, None, rec.return_route, rec.lang)

    # ------------------------------------------------------------------ completion (AT-17) and owner failure
    def complete(self, owned: Owned, proof) -> tuple[str, str | None, object]:
        """ONE step: the final compare-and-issue. Returns (row, session secret or None, session)."""
        rec = owned.record
        if rec.state != IN_EXCHANGE or rec.owner is not owned.token:
            return self._row("T12"), None, None                            # AT-17 (1): no change
        ctl = owned.control
        if ctl is not None and not ctl.live:
            self._terminal(rec, FAILED)                                             # S5: the owning request is gone;
            return self._row("T7"), None, None                             # nothing is issued for it
        now = self.clock.now_ms()
        if rec.attempt_gen != rec.lineage.generation:
            self._terminal(rec, FAILED)
            return self._row("T7"), None, None                             # (2)
        if not now < rec.expiry:
            self._terminal(rec, EXPIRED)
            return self._row("T6"), None, None                             # (3) transaction expiry, strict
        if not now < owned.request_deadline:
            self._terminal(rec, FAILED)
            return self._row("T7"), None, None                             # (3) request hard deadline, strict
        if rec.config_version != self.cfg.config_version or not self.cache.key_current(proof.kid, proof.thumbprint):
            self._terminal(rec, FAILED)
            return self._row("T7"), None, None                             # (4), PV-27
        login = self.authority.login_for_subject(proof.issuer, proof.subject)
        if (login is None or self.authority.binding_last_change(login) > rec.epoch_start):
            self._terminal(rec, FAILED)
            return self._row("T7"), None, None                             # (5) admissible, unchanged since start
        try:
            secret, s = self.authority.issue_session(login)                # (5) VERIFIED snapshot, (6) caps
        except SafeError:
            self._terminal(rec, FAILED)
            return self._row("T7"), None, None
        if ctl is not None:
            ctl.issued = s                                                 # S5: same step as the issuance
        self._terminal(rec, COMPLETED, s)
        self._compact(rec.lineage)
        rec.lineage.session_ids.append(s.sid)
        return self._row("T5"), secret, s

    def owner_fail(self, owned: Owned) -> str | None:
        """ONE step (the owner's `finally`, T7): FAILED only while still IN_EXCHANGE and owned by it."""
        self.purge()
        rec = owned.record
        if rec.state == IN_EXCHANGE and rec.owner is owned.token:
            self._terminal(rec, FAILED)
            return self._row("T7")
        return None

    # ------------------------------------------------------------------ the callback request
    async def callback(self, *, raw_query: bytes, txn_handle: str | None = None, session_secret: str | None = None,
                       cookie_parser=None, body_present=False, control=None) -> CallbackResult:
        """The callback request. Order (S4, review R2; AT-20 rule (f); U03 r7 §6A AD-4): the budget admission
        is the FIRST step and a refused callback (T11) parses nothing. Only an admitted callback parses its
        cookies (`cookie_parser`, which may raise SafeError for an ambiguous or malformed cookie: no record can
        be named, so T14) and its parameters; a body on the callback is an AT-14 parameter failure. Every such
        failure of an admitted callback is counted (AD-4 (iii)).

        S9 (Post-PR42 independent review, finding 1): `body_present` may be a callable, the request's body
        classification. It is evaluated only here, after admission and inside the exactly-once cleanup that
        releases or converts the slot, so no header of the operation is classified before admission and an
        admitted malformed request converts exactly one slot to a failure.

        `control` (S5, review R2): a CallbackControl owned by the enclosing request. Once its `live` is False
        the final compare-and-issue step refuses (T7), so a completion that outlives its request issues nothing;
        a session issued while it was live is recorded in `issued` in the issuing step."""
        admitted = self.clock.now_ms()
        request_deadline, bc_deadline = admitted + REQUEST_DEADLINE_MS, admitted + BACKCHANNEL_MS
        slot = self.admission.admit_callback()                             # AD-4: F + O < 5, O += 1, one step
        if slot is None:
            return CallbackResult(self._row("T11"), False)                 # T11: no parse, no work, no record
        owned = None
        won = False
        try:
            cookies_ok = True
            if cookie_parser is not None:
                try:
                    txn_handle, session_secret = cookie_parser()
                except SafeError:
                    cookies_ok, txn_handle, session_secret = False, None, None
            has_body = body_present() if callable(body_present) else bool(body_present)
            params = CallbackParams("invalid") if has_body else parse_callback_params(raw_query, self.cfg.issuer)
            if not cookies_ok:
                self.purge()
                row = self._row("T14")                                     # no usable transaction cookie
            else:
                row, owned = self.classify(slot, txn_handle=txn_handle, params=params, session_secret=session_secret,
                                           request_deadline=request_deadline, bc_deadline=bc_deadline)
            if owned is None:
                return CallbackResult(row, False)
            owned.control = control
            try:
                await self.cache.ensure_discovery(bc_deadline)
                response = await self._exchange(owned, params.code)
                proof = await validate_proof(cfg=self.cfg, cache=self.cache, token_response=response,
                                             nonce=owned.record.nonce, deadline_ms=bc_deadline, wall_s=self._wall_s)
            except (ProofError, FetchFailure):
                return CallbackResult(self.owner_fail(owned) or "T12", False)
            row, secret, _s = self.complete(owned, proof)
            if secret is None:
                return CallbackResult(row, False)
            won = True
            return CallbackResult(row, True, owned.return_route, owned.lang,
                                  (session_cookie(secret), clear_txn_cookie()))
        finally:
            if owned is not None and not won:
                self.owner_fail(owned)                                      # cancellation, deadline, internal error
            if won:
                slot.release_success()                                      # AD-4 (ii)
            else:
                slot.convert_failure(self.clock.now_ms())                   # AD-4 (iii), exactly once

    async def _exchange(self, owned: Owned, code: str) -> bytes:
        """Token request (PV-03, PV-17 client_secret_basic, PKCE verifier); one back-channel call under D."""
        cfg = self.cfg
        body = urllib.parse.urlencode([("grant_type", "authorization_code"), ("code", code),
                                       ("redirect_uri", cfg.redirect_uri),
                                       ("code_verifier", owned.record.code_verifier)]).encode("ascii")
        basic = base64.b64encode((urllib.parse.quote(cfg.client_id, safe="") + ":"
                                  + urllib.parse.quote(cfg.client_secret, safe="")).encode("ascii")).decode("ascii")
        headers = {"Authorization": "Basic " + basic, "Content-Type": "application/x-www-form-urlencoded",
                   "Accept": "application/json"}
        status, ctype, raw = await self._token_post(body, headers, owned.bc_deadline)
        if status != 200 or ctype.split(";")[0].strip().lower() != "application/json":
            raise ProofError("token_endpoint")
        parse_token_response(raw)  # shape check before validation (fails fast; validated again in validate_proof)
        return raw


class CallbackControl:
    """S5 (review R2): shared between the route handler and its callback child. `live` is cleared by the handler
    in the step in which it stops wanting a result; `issued` is set by the child in the step that issues a
    session. Both are plain attributes: every read and write is one synchronous step."""
    __slots__ = ("live", "issued")

    def __init__(self) -> None:
        self.live = True
        self.issued = None


async def run_with_deadline(coro, deadline_ms: int, clock):
    """Helper for the route layer: the whole callback ends by its request hard deadline."""
    remaining = (deadline_ms - clock.now_ms()) / 1000
    return await asyncio.wait_for(coro, timeout=max(remaining, 0))
