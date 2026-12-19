"""Authorization, reservation and handoff primitive and publication records (U03 r7 §5B, §5C; O-PUB;
U03-T25, T30 to T33, T44, T47 I-PUB).

The Authority is the single in-process session authority (single instance, one event-loop thread).
Every public method is ONE non-yielding step: it contains no `await`, so no other coroutine can run
between its check and its effect. The enqueue is an explicitly synthetic, synchronous callable supplied
by the caller (U03 never claims ASGI publication, transport acceptance or browser receipt; U06 binds the
real controlled enqueue).

Lease states: ADMITTED → AUTHORIZED → RESERVED → START_HANDED_OFF → HANDED_OFF, or terminal REFUSED,
EXPIRED, INVALIDATED, ABORTED. Record states: RESERVED → ELIGIBLE → CONSUMED, or INVALIDATED / EXPIRED.
First terminal transition wins for both (T-1, PH-10); record transitions never read the lease's history.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
from dataclasses import dataclass, field

from service.principal.admission import ReadAdmission
from service.principal.audit import AuditRing
from service.principal.errors import SafeError
from service.principal.session import Session, SessionStore, verifier_of

GATE_AGE_MS = 100            # inclusive (frozen final-gate bound)
RECORD_TTL_MS = 2000         # PH-3 / E15
RECORDS_TOTAL = 16           # PH-4
RECORDS_PER_SESSION = 4
BODY_MAX = 131072

ADMITTED, AUTHORIZED, RESERVED, START_HANDED_OFF, HANDED_OFF = (
    "ADMITTED", "AUTHORIZED", "RESERVED", "START_HANDED_OFF", "HANDED_OFF")
REFUSED, EXPIRED, INVALIDATED, ABORTED = "REFUSED", "EXPIRED", "INVALIDATED", "ABORTED"
LEASE_TERMINAL = frozenset({HANDED_OFF, REFUSED, EXPIRED, INVALIDATED, ABORTED})
LEASE_NONTERMINAL = frozenset({ADMITTED, AUTHORIZED, RESERVED, START_HANDED_OFF})

R_RESERVED, R_ELIGIBLE, R_CONSUMED, R_INVALIDATED, R_EXPIRED = (
    "RESERVED", "ELIGIBLE", "CONSUMED", "INVALIDATED", "EXPIRED")
RECORD_LIVE = frozenset({R_RESERVED, R_ELIGIBLE})
RECORD_TERMINAL = frozenset({R_CONSUMED, R_INVALIDATED, R_EXPIRED})

OUTCOMES = frozenset({"accepted", "would_block", "unknown", "timeout"})


@dataclass(frozen=True)
class HandoffProof:  # PH-11: immutable, written in the step in which emit_body is accepted
    lease_id: str
    request_ref: str
    generation: int
    binding_version: int
    credential_generation: int
    epochs: tuple
    handed_off_at: int


@dataclass(eq=False)
class PublicationRecord:
    verifier: bytes = field(repr=False)
    session: Session = field(repr=False)
    lease_id: str
    request_ref: str
    g_req: int
    binding_version: int
    credential_generation: int
    epochs: tuple
    reserved_at: int
    expiry: int
    state: str = R_RESERVED
    proof: HandoffProof | None = None


@dataclass(eq=False)
class Lease:
    id: str
    session: Session = field(repr=False)
    g_req: int
    login: str
    binding_version: int
    credential_generation: int
    correlation: str
    state: str = ADMITTED
    cancelled: bool = False
    epochs: tuple = ()
    t_gate: int | None = None
    deadlines: tuple = ()          # ((name, ms), ...) strict deadlines supplied by the caller
    request_ref: str = ""
    record: PublicationRecord | None = None
    finished: bool = False         # database-lease cleanup done (broker)


@dataclass(frozen=True)
class EmitResult:
    lease_state: str
    record_state: str | None
    enqueued: bool                 # the enqueue callable was called
    delivery: str                  # not_called | accepted | definite_refusal | unknown
    abort_connection: bool         # T-5: the caller aborts the response's connection without a body


class Authority:
    def __init__(self, clock, *, audit: AuditRing | None = None) -> None:
        self.clock = clock
        self.sessions = SessionStore(clock)
        self.sessions.on_expired = self._session_expired   # S9 (finding 3): PH-8 expiry observed in the same step
        self.reads = ReadAdmission(clock)
        self.audit = audit or AuditRing()
        self.bindings: dict = {}          # login -> ActivationManager
        self.leases: dict[str, Lease] = {}
        self.records: dict[bytes, PublicationRecord] = {}  # live records only (RESERVED / ELIGIBLE)
        self.epochs: dict[str, int] = {}  # caller-supplied epoch tokens (U06 rights/selection; synthetic here)
        self.confirm_refusals = 0         # sanitized counter (PH-6)
        # SUS-1 r8 AT-17 (5): a global binding-registry epoch, incremented on every binding or activation
        # change of ANY subject, and each LOGIN's last-change epoch.
        self.binding_epoch = 0
        self._binding_changed: dict[str, int] = {}
        # S4 (review R1): the runtime wires this to the broker's cancellation of the affected leases' database
        # work (U03 r7 §5A R3/R4; SUS-1 r8 LO-02 (2)). It is called synchronously at the end of the revocation
        # step with the leases that step invalidated; it may only schedule work, never wait.
        self.on_revoked = None

    # ------------------------------------------------------------------ helpers (no state change)
    def _audit(self, lease_or_session, operation: str, result: str) -> None:
        if isinstance(lease_or_session, Lease):
            corr, actor = lease_or_session.correlation, lease_or_session.session.actor_ref
        else:
            corr, actor = "-", lease_or_session.actor_ref
        self.audit.record(correlation=corr, actor_ref=actor, operation=operation, gate_result=result)

    def _binding_current(self, lease: Lease) -> bool:
        mgr = self.bindings.get(lease.login)
        snap = mgr.verified if mgr is not None else None
        return (snap is not None and snap.binding_version == lease.binding_version
                and snap.credential_generation == lease.credential_generation)

    def _session_generation_invalidating(self, lease: Lease) -> bool:
        s = lease.session
        if s.generation == lease.g_req:
            return not s.active and s.end_reason != "expired"
        # generation moved: only an expiry-only end (exactly one step) is an expiry, not an invalidation
        return not (s.end_reason == "expired" and s.generation == lease.g_req + 1)

    def _classify(self, lease: Lease, now: int) -> str:
        """V(lease, now). Returns 'ok', 'invalidated' or 'expired' (precedence T-3: invalidated wins)."""
        epochs_now = tuple((k, self.epochs.get(k)) for k, _ in lease.epochs)
        invalid = (lease.cancelled or self._session_generation_invalidating(lease)
                   or not self._binding_current(lease) or epochs_now != lease.epochs)
        if invalid:
            return "invalidated"
        s = lease.session
        expired = (now >= s.idle_expiry or now >= s.absolute_expiry
                   or (lease.t_gate is not None and now - lease.t_gate > GATE_AGE_MS)
                   or any(now >= d for _, d in lease.deadlines))
        return "expired" if expired else "ok"

    def _terminate_lease(self, lease: Lease, state: str) -> None:
        if lease.state in LEASE_TERMINAL:
            return  # first terminal wins (T-1)
        lease.state = state
        if lease.finished:
            self.leases.pop(lease.id, None)

    def _terminate_record(self, rec: PublicationRecord | None, state: str) -> None:
        if rec is None or rec.state in RECORD_TERMINAL:
            return  # first terminal wins (PH-10)
        rec.state = state
        self.records.pop(rec.verifier, None)  # slot reclaimed in the same step (PH-8)

    def _record_expired(self, rec: PublicationRecord, now: int) -> bool:
        return now >= rec.expiry or now >= rec.session.idle_expiry

    @staticmethod
    def _expiry_only_end(s: Session, g_req: int) -> bool:
        """S9 (finding 3): the session's only change since g_req is its end by expiry (one generation step). That
        is an expiry condition for a record (PH-10), never an invalidating one."""
        return not s.active and s.end_reason == "expired" and s.generation == g_req + 1

    def _session_expired(self, s: Session) -> None:
        """S9 (finding 3; PH-8, PH-10): the step that ends a session by expiry is the first step that observes the
        expiry for that session's live records: each becomes EXPIRED and its slot is reclaimed in this step,
        whatever its lease's state, and whether or not the lease still exists. First terminal wins."""
        for rec in list(self.records.values()):
            if rec.session is s:
                self._terminate_record(rec, R_EXPIRED)

    # ------------------------------------------------------------------ bindings / activation
    def register_binding(self, manager) -> None:
        self.bindings[manager.login] = manager
        manager.on_change = lambda login=manager.login: self.note_binding_change(login)
        self.note_binding_change(manager.login)

    def note_binding_change(self, login: str) -> None:
        """One step: every binding or activation change advances the global epoch (AT-17 (5))."""
        self.binding_epoch += 1
        self._binding_changed[login] = self.binding_epoch

    def binding_last_change(self, login: str) -> int:
        return self._binding_changed.get(login, 0)

    def login_for_subject(self, issuer: str, subject: str) -> str | None:
        """The LOGIN whose VERIFIED snapshot binds exactly (issuer, subject); None if none or ambiguous.
        Identity is the pair only (PV-13); no other claim is consulted."""
        found = [login for login, mgr in self.bindings.items()
                 if mgr.verified is not None and mgr.verified.issuer == issuer and mgr.verified.subject == subject]
        return found[0] if len(found) == 1 else None

    def reload_binding(self, login: str) -> list:
        """One step (R-m): reload the mount; the binding's sessions are revoked and its leases fail V; the
        database work of those leases is dispatched for cancellation (on_revoked). Returns the affected
        leases. Only this binding changes: no other binding's snapshot, session or lease is touched."""
        mgr = self.bindings[login]
        mgr.load()
        return self.revoke_login(login, "binding_change")

    def disable_binding(self, login: str, reason: str) -> list:
        self.bindings[login].disable(reason)
        return self.revoke_login(login, "binding_change")

    def stop_binding(self, snapshot) -> list | None:
        """One step (§5 Safe failure, §7.4): a failed per-connection admission check stops further
        connections for that LOGIN until an operator clears it (a changed mount and a reload), clears its
        snapshot and revokes its sessions and leases. Wired as the broker's refusal hook in the runtime.

        S5 (review R1-a): the stop is bound to the exact snapshot (generation) whose connection was refused. If
        that snapshot is no longer the binding's current one, it was already retired by the replacing step
        (which revoked its sessions and leases); nothing changes and None is returned, so a stale refusal can
        never stop or invalidate a current successor. Otherwise returns the affected leases."""
        mgr = self.bindings.get(getattr(snapshot, "login", None))
        if mgr is None or not mgr.stop_connections_for(snapshot):
            return None
        return self.revoke_login(snapshot.login, "binding_change")

    def _dispatch_revoked(self, leases: list) -> None:
        if leases and self.on_revoked is not None:
            self.on_revoked(list(leases))

    # ------------------------------------------------------------------ sessions
    def issue_session(self, login: str) -> tuple[str, Session]:
        """Issuance requires the binding's VERIFIED snapshot (§5A item 5 (c)). OIDC completion (SUS-1 r8
        AT-17) is the only intended caller; it is held in IMP-APP-01 S1 (see the task note)."""
        mgr = self.bindings.get(login)
        now = self.clock.now_ms()
        secret, s = self.sessions.issue(mgr.verified if mgr else None, now)
        self._audit(s, "issue", "ok")
        return secret, s

    def session_status(self, secret: str) -> bool:
        s = self.sessions.lookup(secret, self.clock.now_ms())
        return s is not None and self._session_snapshot_current(s)

    def _session_snapshot_current(self, s: Session) -> bool:
        mgr = self.bindings.get(s.login)
        snap = mgr.verified if mgr else None
        if snap is None or (snap.record_version, snap.credential_generation, snap.binding_version) != (
                s.record_version, s.credential_generation, s.binding_version):
            self.revoke_session(s, "binding_change")  # recorded values differ from the current snapshot
            return False
        return True

    def end_session(self, secret: str) -> bool:
        s = self.sessions.lookup(secret, self.clock.now_ms())
        if s is None:
            return False
        self.revoke_session(s, "ended")
        return True

    # ------------------------------------------------------------------ §5B operations
    def admit(self, secret: str) -> Lease:
        now = self.clock.now_ms()
        s = self.sessions.lookup(secret, now)
        if s is None:
            raise SafeError("authentication_required")
        mgr = self.bindings.get(s.login)
        if mgr is None or mgr.stopped:
            raise SafeError("temporarily_unavailable")
        if not self._session_snapshot_current(s):
            raise SafeError("authentication_required")
        self.reads.admit(s.verifier)  # per-session and global in-flight, rolling read rate (before lookup)
        self.sessions.touch(s, now)
        lease = Lease(secrets.token_hex(8), s, s.generation, s.login, s.binding_version, s.credential_generation,
                      secrets.token_hex(8))
        self.leases[lease.id] = lease
        self._audit(lease, "admit", "ok")
        return lease

    def authorize(self, lease: Lease) -> str:
        if lease.state in LEASE_TERMINAL:
            return lease.state  # T-4
        if lease.state != ADMITTED:
            raise ValueError("authorize requires ADMITTED")
        verdict = self._classify(lease, self.clock.now_ms())
        if verdict == "ok":
            lease.state = AUTHORIZED
        else:
            self._terminate_lease(lease, INVALIDATED if verdict == "invalidated" else EXPIRED)
        self._audit(lease, "authorize", lease.state)
        return lease.state

    def reserve(self, lease: Lease, *, epochs: dict, t_gate: int, deadlines: dict, request_ref: str) -> str:
        """Returns the pending handle (32 random bytes, base64url) for the response-start metadata."""
        if lease.state in LEASE_TERMINAL:
            raise SafeError("temporarily_unavailable")
        if lease.state != AUTHORIZED:
            raise ValueError("reserve requires AUTHORIZED")
        now = self.clock.now_ms()
        lease.epochs = tuple(sorted(epochs.items()))
        lease.t_gate = t_gate
        lease.deadlines = tuple(sorted(deadlines.items()))
        lease.request_ref = request_ref
        verdict = self._classify(lease, now)
        if verdict != "ok":
            self._terminate_lease(lease, INVALIDATED if verdict == "invalidated" else EXPIRED)
            raise SafeError("temporarily_unavailable")
        per_session = sum(1 for r in self.records.values() if r.session is lease.session)
        if len(self.records) >= RECORDS_TOTAL or per_session >= RECORDS_PER_SESSION:
            self._terminate_lease(lease, REFUSED)  # refused at capacity before any byte (PH-4)
            raise SafeError("temporarily_unavailable")
        handle = base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=").decode("ascii")  # PH-1
        verifier = hashlib.sha256(handle.encode("ascii")).digest()
        s = lease.session
        expiry = min([now + RECORD_TTL_MS, s.absolute_expiry] + [d for _, d in lease.deadlines])  # PH-3
        rec = PublicationRecord(verifier, s, lease.id, request_ref, lease.g_req, lease.binding_version,
                                lease.credential_generation, lease.epochs, now, expiry)
        self.records[verifier] = rec
        lease.record = rec
        lease.state = RESERVED
        self._audit(lease, "reserve", "ok")
        return handle

    def commit(self, lease: Lease) -> bool:
        """PB-3: evaluates V and reports; changes nothing and confers nothing."""
        return lease.state not in LEASE_TERMINAL and self._classify(lease, self.clock.now_ms()) == "ok"

    def _fail_v(self, lease: Lease, verdict: str) -> None:
        if verdict == "invalidated":
            self._terminate_lease(lease, INVALIDATED)
            self._terminate_record(lease.record, R_INVALIDATED)
        else:
            self._terminate_lease(lease, EXPIRED)
            self._terminate_record(lease.record, R_EXPIRED)

    @staticmethod
    def _call(enqueue, kind: str, payload) -> str:
        try:
            outcome = enqueue(kind, payload)
        except Exception:  # noqa: BLE001 - "raise" is an uncertain outcome (T-6)
            return "raise"
        return outcome if outcome in OUTCOMES else "unknown"

    def emit_start(self, lease: Lease, enqueue, start_metadata: dict) -> EmitResult:
        rec = lease.record
        if lease.state in LEASE_TERMINAL:  # T-4: nothing enqueued, no lease change; no record effect
            return EmitResult(lease.state, rec.state if rec else None, False, "not_called", False)
        if lease.state != RESERVED:
            raise ValueError("emit_start requires RESERVED")
        verdict = self._classify(lease, self.clock.now_ms())
        if verdict != "ok":
            self._fail_v(lease, verdict)
            self._audit(lease, "emit_start", lease.state)
            return EmitResult(lease.state, rec.state, False, "not_called", False)
        outcome = self._call(enqueue, "start", start_metadata)
        if outcome == "accepted":
            lease.state = START_HANDED_OFF
            self._audit(lease, "emit_start", "handed_off")
            return EmitResult(lease.state, rec.state, True, "accepted", False)
        self._terminate_lease(lease, ABORTED)
        self._terminate_record(rec, R_INVALIDATED)
        self._audit(lease, "emit_start", ABORTED)
        return EmitResult(lease.state, rec.state, True, "definite_refusal" if outcome == "would_block" else "unknown",
                          False)

    def emit_body(self, lease: Lease, enqueue, body: bytes) -> EmitResult:
        rec = lease.record
        if lease.state in LEASE_TERMINAL:  # T-4 (the caller has already aborted the connection, T-5)
            return EmitResult(lease.state, rec.state if rec else None, False, "not_called", False)
        if lease.state != START_HANDED_OFF:
            raise ValueError("emit_body requires START_HANDED_OFF")
        if len(body) > BODY_MAX:
            raise ValueError("body exceeds the 131072-byte cap")
        now = self.clock.now_ms()
        verdict = self._classify(lease, now)
        if verdict != "ok":
            self._fail_v(lease, verdict)
            self._audit(lease, "emit_body", lease.state)
            return EmitResult(lease.state, rec.state, False, "not_called", True)
        outcome = self._call(enqueue, "body", body)
        if outcome == "accepted":
            lease.state = HANDED_OFF
            if rec.state == R_RESERVED:  # same step: ELIGIBLE with its handoff proof (PH-11)
                rec.proof = HandoffProof(lease.id, lease.request_ref, lease.g_req, lease.binding_version,
                                         lease.credential_generation, lease.epochs, now)
                rec.state = R_ELIGIBLE
            self._audit(lease, "emit_body", "handed_off")
            return EmitResult(lease.state, rec.state, True, "accepted", False)
        self._terminate_lease(lease, ABORTED)
        self._terminate_record(rec, R_INVALIDATED)
        self._audit(lease, "emit_body", ABORTED)
        return EmitResult(lease.state, rec.state, True, "definite_refusal" if outcome == "would_block" else "unknown",
                          True)

    def revoke_session(self, s: Session, reason: str, *, _dispatch: bool = True) -> list:
        """One step, no wait: state change and generation + 1; every non-terminal lease of the scope →
        INVALIDATED (cancellation flag set); every live record of the scope → INVALIDATED. Returns the
        leases whose database cleanup the caller (broker) must run afterwards."""
        if s.active:
            self.sessions.end(s, reason)  # generation + 1
        else:
            s.generation += 1             # every revoke increments, including a repeated one (P-15)
            s.end_reason = reason
        affected = []
        for lease in list(self.leases.values()):
            if lease.session is s:
                if lease.state in LEASE_NONTERMINAL:
                    lease.cancelled = True
                    self._terminate_lease(lease, INVALIDATED)
                affected.append(lease)
        for rec in list(self.records.values()):
            if rec.session is s:
                self._terminate_record(rec, R_INVALIDATED)
        self.reads.forget_session(s.verifier)
        self._audit(s, "revoke", reason)
        if _dispatch:
            self._dispatch_revoked([lease for lease in affected if not lease.finished])
        return affected

    def revoke_login(self, login: str, reason: str) -> list:
        affected = []
        for s in self.sessions.sessions_of_login(login):
            affected += self.revoke_session(s, reason, _dispatch=False)
        for lease in list(self.leases.values()):  # leases of already-ended sessions of this binding
            if lease.login == login and lease.state in LEASE_NONTERMINAL:
                lease.cancelled = True
                self._terminate_lease(lease, INVALIDATED)
                self._terminate_record(lease.record, R_INVALIDATED)
                affected.append(lease)
        # S9 (finding 3; PH-8, PH-10): every live record of this binding is transitioned on its own, independent of
        # its lease's presence or state (a HANDED_OFF lease, or one already removed), including a record whose
        # session is no longer in the store. This revocation step invalidates it (same-step precedence over an
        # unobserved expiry); a record already terminal keeps its state (first terminal wins).
        for rec in list(self.records.values()):
            if rec.session.login == login:
                self._terminate_record(rec, R_INVALIDATED)
        self._dispatch_revoked([lease for lease in affected if not lease.finished])
        return affected

    def set_epoch(self, name: str, value: int) -> None:
        """One step: an epoch change invalidates every non-terminal lease and live record bound to an older
        token of that epoch (PH-10; O-PUB)."""
        self.epochs[name] = value
        for lease in list(self.leases.values()):
            tok = dict(lease.epochs).get(name, value) if lease.epochs else value
            if lease.state in LEASE_NONTERMINAL and tok != value:
                self._terminate_lease(lease, INVALIDATED)
        for rec in list(self.records.values()):
            if dict(rec.epochs).get(name, value) != value:
                self._terminate_record(rec, R_INVALIDATED)

    def cancel(self, lease: Lease) -> str:
        """One step: a non-terminal lease → INVALIDATED; in every case its live record → INVALIDATED."""
        if lease.state in LEASE_NONTERMINAL:
            lease.cancelled = True
            self._terminate_lease(lease, INVALIDATED)
        self._terminate_record(lease.record, R_INVALIDATED)
        self._audit(lease, "cancel", lease.state)
        return lease.state

    def confirm(self, handle: str, session_secret: str, request_ref: str) -> bool:
        """PH-5 / PH-6: one step, single use. Reads only the record's own fields and its handoff proof."""
        now = self.clock.now_ms()
        try:
            verifier = hashlib.sha256(handle.encode("ascii")).digest()
        except (UnicodeEncodeError, AttributeError):
            self.confirm_refusals += 1
            return False
        rec = self.records.get(verifier)
        if rec is None or not hmac.compare_digest(rec.verifier, verifier):
            self.confirm_refusals += 1  # unknown, removed or terminal
            return False
        presented = verifier_of(session_secret)
        if (presented is None or not hmac.compare_digest(presented, rec.session.verifier)
                or not hmac.compare_digest(request_ref.encode(), rec.request_ref.encode())):
            self.confirm_refusals += 1  # wrong owner: record left unchanged
            return False
        if rec.state != R_ELIGIBLE or rec.proof is None:
            self.confirm_refusals += 1  # RESERVED (before handoff) or no proof
            return False
        s = rec.session
        epochs_now = tuple((k, self.epochs.get(k)) for k, _ in rec.epochs)
        # S9 (finding 3; PH-10): an end of the session by expiry alone is an expiry condition, not an invalidating
        # one. Invalidation still wins when both are observed in this step (PH-10 precedence, as §5B T-3).
        expiry_only = self._expiry_only_end(s, rec.g_req)
        session_invalidating = (not s.active or s.generation != rec.g_req) and not expiry_only
        if session_invalidating or epochs_now != rec.epochs or not self._snapshot_matches(rec):
            self._terminate_record(rec, R_INVALIDATED)
            self.confirm_refusals += 1
            return False
        if expiry_only or self._record_expired(rec, now):
            self._terminate_record(rec, R_EXPIRED)
            self.confirm_refusals += 1
            return False
        rec.state = R_CONSUMED
        self.records.pop(rec.verifier, None)
        self._audit(s, "confirm", "ok")
        return True

    def _snapshot_matches(self, rec: PublicationRecord) -> bool:
        mgr = self.bindings.get(rec.session.login)
        snap = mgr.verified if mgr else None
        return (snap is not None and snap.binding_version == rec.binding_version
                and snap.credential_generation == rec.credential_generation)

    def purge(self) -> None:
        """Timers only purge (expiry needs no timer): expire live records past their bound or whose session
        idle-expired; drop finished terminal leases. Called on access and at least every second."""
        now = self.clock.now_ms()
        for rec in list(self.records.values()):
            if self._record_expired(rec, now):
                self._terminate_record(rec, R_EXPIRED)
        for lease in list(self.leases.values()):
            if lease.finished and lease.state in LEASE_TERMINAL:
                self.leases.pop(lease.id, None)

    def finish(self, lease: Lease) -> None:
        """Database-lease cleanup done (connection closed or discarded). Never touches records (PH-7)."""
        if lease.finished:
            return
        if lease.state in LEASE_NONTERMINAL:
            self.cancel(lease)
        lease.finished = True
        self.reads.release(lease.session.verifier)
        if lease.state in LEASE_TERMINAL:
            self.leases.pop(lease.id, None)
