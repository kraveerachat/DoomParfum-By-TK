"""U03 r7 §7.4 connection broker (G1 checks on every connection, G2 behaviour of service connections).

One dedicated physical connection per request, never reused; libpq over `sslmode=verify-full` with the
pinned test/production CA, SCRAM-SHA-256 only with channel binding, no DNS for identity (hostaddr), fixed
`search_path = pg_catalog, pg_temp`. Each connection runs one READ COMMITTED READ ONLY transaction whose
first statements are the admission checks; any failure discards the connection, returns a fixed failure
and stops further connections for that LOGIN.

Bootstrap checks = every check except the VERIFIED requirement; they run only on the bootstrap
verification connection (§5A currency fence item 5 (a)) and never serve an operation. Ordinary
checks = bootstrap checks + VERIFIED, on every application connection.

Timeouts are the accepted U03 r7 §5 "Connection acquisition and cleanup" values (S2 direction D4; S1 wrongly
described them as unfixed): acquisition <= 500 ms; statement <= 3000 ms, capped by the time remaining until the
request deadline and set with SET LOCAL immediately before the operation; lock <= 1000 ms; idle-in-transaction
<= 2000 ms; total request deadline 5000 ms; cancellation acknowledgement <= 1000 ms.
"""
from __future__ import annotations

import asyncio
import contextvars
import time
from dataclasses import dataclass, field

import psycopg

from service.config import SEARCH_PATH, SERVER_VERSION_FLOOR
from service.principal.errors import SafeError

ACQUIRE_MS = 500
# S9 (Post-PR42 independent review, finding 2; U03 r7 §5, U03-T10): the ONE absolute request deadline D (monotonic
# ms) of the current `run`, carried to acquisition and every admission/setup phase of the same task. Each phase
# waits at most for the time left before D, and a phase that completes at or after D refuses the run before any
# operation is created. None outside `run` (bootstrap verification keeps its own fixed bounds).
_DEADLINE: contextvars.ContextVar = contextvars.ContextVar("dpt_broker_deadline", default=None)
# S9 (finding 5): the exact fixed function configuration of `dpt_guard.principal_id()` as created by migration
# 005 (`SET search_path=pg_catalog,dpt,pg_temp`). The start-up M7 repetition compares this value, not merely the
# presence of a search_path setting. The shipped definition is unchanged.
PRINCIPAL_ID_PROCONFIG = "search_path=pg_catalog,dpt,pg_temp"
CANCEL_ACK_MS = 1000
STATEMENT_MS = 3000
LOCK_MS = 1000
IDLE_TX_MS = 2000
REQUEST_DEADLINE_MS = 5000
# S11 (S10-BE-01) / S12 (S11-BE-01): the bound on physical connections whose cleanup is not yet proven, LIVE OR
# QUARANTINED. A slot is reserved in the same synchronous step as this check, before any acquisition, and is released
# only when the cleanup is proven (the close completed and the connection reports closed, or the attempt produced no
# connection). A failed, unproven or still-running close keeps its slot until proof or an operator stop; concurrent
# requests can never exceed the bound (U03 r7 §5 "on any uncertainty, discard"). Value: U03 r7 §14 E8, the per-LOGIN
# connection limit 9 (8 in flight plus 1 for the admission self-checks); S11 used 4 for quarantined connections only,
# which a strict live-plus-quarantined bound would have turned into a cap below the frozen 8 in-flight reads.
QUARANTINE_LIMIT = 9

OPEN, CANCEL_REQUESTED, CANCEL_ACKED, CLOSED, DISCARDED = (
    "OPEN", "CANCEL_REQUESTED", "CANCEL_ACKED", "CLOSED", "DISCARDED")

_CHECK_SQL = """
SELECT session_user::text, current_user::text, r.oid::bigint, r.rolcanlogin, r.rolsuper, r.rolbypassrls,
       r.rolcreaterole, r.rolcreatedb, r.rolreplication, pg_catalog.current_database()::text,
       pg_catalog.current_setting('server_version_num')::int, pg_catalog.current_setting('row_security'),
       pg_catalog.current_setting('search_path'), pg_catalog.current_setting('transaction_read_only'),
       pg_catalog.current_setting('transaction_isolation')
  FROM pg_catalog.pg_roles r WHERE r.rolname = session_user"""
_CLOSURE_SQL = """
WITH RECURSIVE c(oid) AS (
  SELECT m.roleid FROM pg_catalog.pg_auth_members m WHERE m.member = %(oid)s
  UNION SELECT m.roleid FROM pg_catalog.pg_auth_members m JOIN c ON m.member = c.oid)
SELECT coalesce(array_agg(r.rolname::text ORDER BY r.rolname), '{}') FROM c JOIN pg_catalog.pg_roles r ON r.oid = c.oid"""
_DIRECT_SQL = """
SELECT g.rolname::text, m.inherit_option, m.set_option, m.admin_option
  FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles g ON g.oid = m.roleid WHERE m.member = %(oid)s"""
_GROUP_MEMBERS_SQL = """
SELECT coalesce(array_agg(r.rolname::text ORDER BY r.rolname), '{}')
  FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles r ON r.oid = m.member
  JOIN pg_catalog.pg_roles g ON g.oid = m.roleid WHERE g.rolname = %(group)s"""
_PRINCIPAL_SQL = "SELECT dpt_guard.principal_id()::text"

# Start-up G1 self-check (U03 r7 §7.4 last sentence, §7.6 "the start-up self-check repeats M1 to M7"; S4, review
# R1). Read-only catalog and privilege-function queries run as the LOGIN itself on the bootstrap verification
# connection, before promotion; the LOGIN needs no additional privilege (M10: catalogs are readable through
# PUBLIC). Each query returns one boolean row: true = the row holds. M11 (ownership) is checked as well, because
# an owned object would bypass every ACL row.
_SYSTEM_NS = "('pg_catalog','information_schema')"
_PERSISTENT_NS = ("n.nspname NOT LIKE 'pg\\_temp\\_%%' AND n.nspname NOT LIKE 'pg\\_toast\\_temp\\_%%'"
                  " AND n.nspname <> 'pg_toast'")
G1_CHECKS = (
    ("M1", """
SELECT r.rolconnlimit >= 0 AND NOT g.rolcanlogin AND NOT g.rolsuper AND NOT g.rolbypassrls AND NOT g.rolcreatedb
       AND NOT g.rolcreaterole AND NOT g.rolreplication
  FROM pg_catalog.pg_roles r, pg_catalog.pg_roles g WHERE r.rolname = session_user AND g.rolname = %(group)s"""),
    ("M2", """
SELECT NOT EXISTS (SELECT FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles g ON g.oid = m.member
                    WHERE g.rolname = %(group)s)
   AND NOT EXISTS (SELECT FROM pg_catalog.pg_database d JOIN pg_catalog.pg_roles r ON r.oid = d.datdba
                    WHERE r.rolname IN (session_user, %(group)s))"""),
    ("M3", """
SELECT pg_catalog.has_database_privilege(pg_catalog.current_database(), 'CONNECT')
   AND NOT pg_catalog.has_database_privilege(pg_catalog.current_database(), 'CREATE')"""),
    ("M4", """
SELECT NOT EXISTS (SELECT FROM pg_catalog.pg_namespace n WHERE """ + _PERSISTENT_NS + """
                      AND pg_catalog.has_schema_privilege(n.oid, 'CREATE'))
   AND NOT EXISTS (SELECT FROM pg_catalog.pg_namespace n WHERE n.nspname IN ('dpt', 'dpt_public', 'dpt_ops')
                      AND pg_catalog.has_schema_privilege(n.oid, 'USAGE'))
   AND EXISTS (SELECT FROM pg_catalog.pg_namespace n WHERE n.nspname = 'dpt_guard'
                  AND pg_catalog.has_schema_privilege(n.oid, 'USAGE'))"""),
    ("M5", """
SELECT NOT EXISTS (
  SELECT FROM pg_catalog.pg_class c JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
   WHERE n.nspname NOT IN """ + _SYSTEM_NS + """ AND n.nspname NOT LIKE 'pg\\_%%'
     AND c.relkind IN ('r', 'p', 'v', 'm', 'f', 'S')
     AND CASE WHEN c.relkind = 'S' THEN pg_catalog.has_sequence_privilege(c.oid, 'USAGE, SELECT, UPDATE')
              ELSE pg_catalog.has_table_privilege(c.oid,
                       'SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER')
                   OR pg_catalog.has_any_column_privilege(c.oid, 'SELECT, INSERT, UPDATE, REFERENCES') END)"""),
    ("M6", """
SELECT coalesce(array_agg(p.oid::pg_catalog.regprocedure::text ORDER BY 1), '{}') = '{dpt_guard.principal_id()}'
  FROM pg_catalog.pg_proc p JOIN pg_catalog.pg_namespace n ON n.oid = p.pronamespace
 WHERE n.nspname = 'dpt_guard' AND pg_catalog.has_function_privilege(p.oid, 'EXECUTE')"""),
    ("M7", """
SELECT coalesce(array_agg(p.oid::pg_catalog.regprocedure::text ORDER BY 1), '{}') = '{dpt_guard.principal_id()}'
   AND bool_and(pg_catalog.cardinality(p.proconfig) = 1
                AND pg_catalog.replace(p.proconfig[1], ' ', '') = %(m7_config)s)
  FROM pg_catalog.pg_proc p
 WHERE p.prosecdef AND pg_catalog.has_function_privilege(p.oid, 'EXECUTE')"""),
    ("M11", """
SELECT NOT EXISTS (SELECT FROM pg_catalog.pg_roles r WHERE r.rolname IN (session_user, %(group)s) AND (
          EXISTS (SELECT FROM pg_catalog.pg_class WHERE relowner = r.oid)
       OR EXISTS (SELECT FROM pg_catalog.pg_proc WHERE proowner = r.oid)
       OR EXISTS (SELECT FROM pg_catalog.pg_namespace WHERE nspowner = r.oid)
       OR EXISTS (SELECT FROM pg_catalog.pg_type WHERE typowner = r.oid)
       OR EXISTS (SELECT FROM pg_catalog.pg_largeobject_metadata WHERE lomowner = r.oid)
       OR EXISTS (SELECT FROM pg_catalog.pg_publication WHERE pubowner = r.oid)))"""),
)


class AdmissionRefused(Exception):
    """Internal only (reason codes are for tests and the T2 operator); the public result is fixed."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def _now_ms() -> int:
    return time.monotonic_ns() // 1_000_000


class _DeadlineReached(Exception):
    """A setup phase ended at or after the request deadline D (internal; the public result is fixed)."""


def _before(deadline) -> None:
    """Accept the step only strictly before D (a None deadline imposes nothing)."""
    if deadline is not None and not _now_ms() < deadline:
        raise _DeadlineReached()


_ABANDONED: set = set()          # S10 round 2 (R2-1): work stopped being awaited and not yet ended on its own


def abandoned_live() -> int:
    """Number of abandoned tasks (cancelled and no longer awaited) that have not ended yet: observable, not reused."""
    return len(_ABANDONED)


def _abandon(task) -> None:
    """Cancel a task that is no longer awaited, consume its outcome, and track it until it has ended (R2-1)."""
    task.cancel()
    _ABANDONED.add(task)
    task.add_done_callback(_ABANDONED.discard)
    task.add_done_callback(_retrieve)


def _retrieve(task) -> None:
    """Done-callback for a task that is no longer awaited: consume its outcome (no 'never retrieved' warning)."""
    if not task.cancelled():
        task.exception()


async def _start_before(aw, deadline):
    """S10 (NEW-1): begin `aw` only in a step with now < D. A phase or operation that was scheduled before D but
    whose first step falls at or after D never begins: its coroutine is closed unstarted. S10 round 2: `aw` may be a
    zero-argument factory, which is then invoked only in this step, after the check (so no part of the operation,
    synchronous or not, runs unless now < D holds in the step that begins it)."""
    if deadline is not None and not _now_ms() < deadline:
        if asyncio.iscoroutine(aw):
            aw.close()
        raise _DeadlineReached()
    if callable(aw):
        aw = aw()
    return await aw


class _ConnLife:
    """S11 (S10-BE-01): the single owner of one physical connection's lifecycle. Every task that acts on the
    connection (connection attempt, setup phases, the operation, the cancellation request, the close) is tracked here
    until it has ended, so the terminal disposal can prove that nothing else is acting on the connection before it is
    closed, and the broker can quarantine the connection while that is not yet proven."""

    __slots__ = ("conn", "tasks", "disposed", "close_started", "reaper", "connect_task")

    def __init__(self, conn=None) -> None:
        self.conn = conn
        self.tasks: set = set()
        self.disposed = False
        self.close_started = False
        self.reaper = None
        self.connect_task = None    # S12: the connection attempt, while no connection is known yet

    def track(self, task):
        self.tasks.add(task)
        task.add_done_callback(self.tasks.discard)
        task.add_done_callback(_retrieve)
        return task

    def live(self) -> set:
        return {t for t in self.tasks if not t.done()}

    def proven(self) -> bool:
        """S12 (S11-BE-01): the cleanup is proven only by observation: nothing acts on the connection any more AND
        either no connection was ever produced, or the close was started, has ended and the connection reports
        closed. A finished close task by itself (raised, returned with the connection still open) proves nothing."""
        if self.live():
            return False
        if self.conn is None:
            t = self.connect_task
            return t is None or t.cancelled() or t.exception() is not None
        return self.close_started and bool(getattr(self.conn, "closed", False))


async def _within(aw, seconds: float, life: _ConnLife | None = None):
    """S10 (NEW-2): await `aw` for at most `seconds`, never longer. asyncio.wait_for waits for a cancelled awaitable
    to finish, which a slow or cancellation-ignoring step can delay without bound; here the work is cancelled and
    left to end on its own (its outcome is consumed). Returns (True, result) or (False, None); an exception raised
    by `aw` propagates. An external cancellation of the caller cancels the work the same way and propagates.
    S11 (S10-BE-01): work that acts on a connection is tracked by that connection's owner `life`, so a cancelled
    but still running step keeps the connection from being closed underneath it."""
    task = asyncio.ensure_future(aw)
    if life is not None:
        life.track(task)
    try:
        done, _ = await asyncio.wait({task}, timeout=max(0.0, seconds))
    except asyncio.CancelledError:
        _abandon(task)
        raise
    if task in done:
        return True, task.result()
    _abandon(task)
    return False, None


async def _phase(aw, deadline, life: _ConnLife | None = None):
    """Await one setup phase for at most the time left before D, then accept its completion only before D. The
    phase begins only before D (S10, NEW-1) and the wait never outlasts D, also if the phase delays its
    cancellation (S10, NEW-2). S11: the phase task is tracked by the connection's owner (S10-BE-01)."""
    if deadline is None:
        return await aw
    remaining = (deadline - _now_ms()) / 1000
    if remaining <= 0:
        if asyncio.iscoroutine(aw):
            aw.close()                                 # never started
        raise _DeadlineReached()
    finished, result = await _within(_start_before(aw, deadline), remaining, life)
    if not finished:
        raise _DeadlineReached()
    _before(deadline)
    return result


@dataclass
class DbLease:
    """§5A lease tracking: physical-connection identity (backend PID, operator correlation only), the four
    disposition facts and their times. A state is recorded only when it was actually observed (S4, review R1):
    CANCEL_ACKED only when the running operation ended within the acknowledgement bound after the request;
    CLOSED only when the client close completed; anything else is DISCARDED."""
    login: str
    state: str = OPEN
    history: list = field(default_factory=lambda: [(OPEN, _now_ms())])
    lease_id: str | None = None
    backend_pid: int | None = None
    cancel_outcome: str | None = None   # how the operation ended after the cancel request (tests, operator)
    life: _ConnLife | None = field(default=None, repr=False, compare=False)   # S11: the connection's owner

    def move(self, state: str) -> None:
        if self.state in (CLOSED, DISCARDED):
            return  # terminal
        self.state = state
        self.history.append((state, _now_ms()))

    @property
    def states(self) -> list:
        return [s for s, _ in self.history]


class Broker:
    def __init__(self, cfg, approved_logins, *, version_floor: int = SERVER_VERSION_FLOOR,
                 acquire_ms: int = ACQUIRE_MS, cancel_ack_ms: int = CANCEL_ACK_MS,
                 statement_ms: int = STATEMENT_MS, lock_ms: int = LOCK_MS, idle_tx_ms: int = IDLE_TX_MS,
                 on_refusal=None) -> None:
        self.cfg = cfg
        self.on_refusal = on_refusal
        self.approved_logins = approved_logins  # callable -> set of approved LOGIN names
        self.version_floor = version_floor
        self.acquire_ms, self.cancel_ack_ms = acquire_ms, cancel_ack_ms
        self.statement_ms, self.lock_ms, self.idle_tx_ms = statement_ms, lock_ms, idle_tx_ms
        self.last_statement_timeout_ms = None  # the SET LOCAL value of the last run (tests, D4)
        self.stopped: set = set()
        self.refusals: list = []  # (login, reason) that stopped the current generation; never in a response
        self.stale_refusals: list = []  # (login, reason) of a superseded generation: recorded, no stop (S5)
        self.leases: list = []    # every DbLease opened (tests, operator correlation); bounded below
        self.late_rejected = 0    # operation results that reached the acceptance step at or after the deadline
        self.deadline_unstarted = 0   # operations created before D whose first step came at or after D (S10 NEW-1)
        self._running: dict = {}  # authority lease id -> the asyncio task running its database work
        # S11 (S10-BE-01): connection owners disposed of but whose cleanup is not yet proven (quarantined).
        self.quarantine: set = set()
        # S12 (S11-BE-01): every connection owner holding a slot: reserved before acquisition, released only on proof.
        self._reserved: set = set()
        self.quarantine_limit = QUARANTINE_LIMIT
        # S13 (S12-BE-01): cleanup steps (drains, disposals) running as their own tasks, referenced until they end.
        self._cleanups: set = set()

    def cleanup_pending(self) -> int:
        """Connections (or late connection attempts) disposed of whose cleanup is not yet proven (quarantined)."""
        return len(self.quarantine)

    def unproven_connections(self) -> int:
        """S12: slots held, i.e. connections not yet proven closed, live or quarantined; never above the limit."""
        return len(self._reserved)

    def _release(self, life: _ConnLife) -> None:
        self._reserved.discard(life)
        self.quarantine.discard(life)

    def _settle(self, life: _ConnLife) -> None:
        """Release the slot if the cleanup is proven; otherwise keep the connection quarantined (counted)."""
        if life.proven():
            self._release(life)
        else:
            self._quarantine(life)

    def _recheck(self) -> None:
        """Re-observe quarantined connections whose reaper has ended: release those now proven closed."""
        for life in list(self.quarantine):
            if (life.reaper is None or life.reaper.done()) and life.proven():
                self._release(life)

    def _reserve(self) -> _ConnLife:
        """Check the bound and reserve a slot in ONE synchronous step (no await): concurrent requests cannot all pass
        the check before any of them is counted (S12, S11-BE-01). Refused requests acquire nothing."""
        self._recheck()
        if len(self._reserved) >= self.quarantine_limit:
            raise SafeError("temporarily_unavailable")
        life = _ConnLife()
        self._reserved.add(life)
        return life

    # -- connection -------------------------------------------------------------------------------------
    def _conninfo(self, snap) -> dict:
        c = self.cfg
        path = SEARCH_PATH.replace(" ", "\\ ")  # libpq options: a backslash keeps the space in the value
        return dict(host=c.server_hostname, hostaddr=c.host_address, port=c.port, dbname=c.dbname,
                    user=snap.login, password=snap.secret, sslmode="verify-full", sslrootcert=c.ca_file,
                    sslcertmode="disable", require_auth="scram-sha-256", channel_binding="require",
                    gssencmode="disable", connect_timeout=2, application_name="dpt-u03",
                    options=(f"-c search_path={path} -c row_security=on "
                             f"-c statement_timeout={self.statement_ms} -c lock_timeout={self.lock_ms} "
                             f"-c idle_in_transaction_session_timeout={self.idle_tx_ms}"))

    async def _drain_connect(self, task, life: _ConnLife) -> None:
        """A connection attempt that is abandoned (timeout or external cancellation) is cancelled and, if it
        completed anyway, its connection is closed: nothing half-open survives."""
        task.cancel()
        # S10 (NEW-2): wait at most the acknowledgement bound, never for the cancellation itself. S11 (S10-BE-01): an
        # attempt that is still running is quarantined (tracked, counted against the fail-closed limit) and its
        # connection, if it completes after all, is closed by the quarantine reaper, never by an untracked task.
        # S12 (S11-BE-01): the attempt is owned by the request's reserved slot `life`, released only on proof.
        done, _ = await asyncio.wait({task}, timeout=self.cancel_ack_ms / 1000)
        if task not in done:
            self._quarantine(life)      # S13 (S12-BE-01): the reaper takes the attempt from the owner (life)
            return
        conn = None if task.cancelled() or task.exception() is not None else task.result()
        if conn is not None:
            life.conn = conn
            await self._close(life)
        self._settle(life)

    async def _acquire(self, snap, life: _ConnLife):
        """≤ acquire_ms or a fixed failure; a half-open connection is closed on the way out, also when the
        caller is cancelled while waiting (S4, review R1). S12: the attempt is tracked by the reserved slot `life`."""
        wait_s = self.acquire_ms / 1000
        deadline = _DEADLINE.get()
        if deadline is not None:                       # S9 (finding 2): never wait past the request deadline D
            wait_s = min(wait_s, (deadline - _now_ms()) / 1000)
            if wait_s <= 0:
                raise TimeoutError("deadline")         # no connection attempt is started at or after D
        task = asyncio.ensure_future(psycopg.AsyncConnection.connect(autocommit=False, **self._conninfo(snap)))
        life.connect_task = task
        life.track(task)
        try:
            done, _ = await asyncio.wait({task}, timeout=wait_s)
        except asyncio.CancelledError:
            await asyncio.shield(self._detach(self._drain_connect(task, life)))
            raise
        if task in done:
            return task.result()  # raises psycopg.OperationalError on refusal
        await asyncio.shield(self._detach(self._drain_connect(task, life)))
        raise TimeoutError("acquisition")

    async def open(self, snap, *, bootstrap: bool = False):
        """Open, begin READ ONLY, run the checks. Returns (connection, DbLease). Never runs an operation.

        Snapshot currency (S4, review R1): an ordinary connection is admitted only for the manager's CURRENT
        VERIFIED snapshot, checked before acquisition and again after the asynchronous acquisition and checks;
        a snapshot replaced or cleared in between (reload, refusal, disable) is SUPERSEDED and refused."""
        if snap is None or (snap.login, snap.load_seq) in self.stopped:
            raise SafeError("temporarily_unavailable")
        if not bootstrap and snap.state != "VERIFIED":
            raise SafeError("temporarily_unavailable")
        life = self._reserve()      # S12 (S11-BE-01): check and reserve in one step; refused requests acquire nothing
        try:
            conn = await self._acquire(snap, life)
        except asyncio.CancelledError:
            self._settle(life)
            raise
        except Exception:  # noqa: BLE001 - any acquisition failure is the same fixed failure
            self._settle(life)
            raise SafeError("temporarily_unavailable") from None
        life.conn = conn
        lease = DbLease(snap.login)
        lease.life = life
        try:
            lease.backend_pid = conn.info.backend_pid
        except Exception:  # noqa: BLE001
            lease.backend_pid = None
        self.leases.append(lease)
        del self.leases[:-256]
        deadline = None if bootstrap else _DEADLINE.get()
        try:
            # S9 (finding 2): every setup phase gets only the time left before D, and its completion is accepted
            # only strictly before D. A phase that ends at or after D discards the connection (below) and refuses.
            _before(deadline)                          # an acquisition that completed at or after D
            await _phase(conn.set_isolation_level(psycopg.IsolationLevel.READ_COMMITTED), deadline, life)
            await _phase(conn.set_read_only(True), deadline, life)
            await _phase(self._checks(conn, snap, bootstrap=bootstrap), deadline, life)
            if bootstrap:
                await self._g1_startup(conn)
            if not bootstrap and snap.state != "VERIFIED":
                raise _Superseded()
        except AdmissionRefused as exc:
            # S5 (review R1-a): the refusal and its state transition are bound to the exact snapshot whose
            # connection was refused. This block runs without an intervening await, so the currency test and
            # the stop hook are one step. A snapshot that was replaced while its checks were awaited is already
            # retired (the replacing step revoked its sessions and leases): its refusal is recorded as stale
            # and never stops or disables the current successor. The hook re-checks currency itself.
            self.stopped.add((snap.login, snap.load_seq))  # this generation only; a reload makes a new load_seq
            applied = snap.state != "SUPERSEDED"
            if applied and self.on_refusal is not None:
                applied = self.on_refusal(snap) is not None  # Authority.stop_binding (runtime wiring)
            (self.refusals if applied else self.stale_refusals).append((snap.login, exc.reason))
            await asyncio.shield(self.discard(conn, lease))
            raise SafeError("temporarily_unavailable") from None
        except asyncio.CancelledError:
            await asyncio.shield(self.discard(conn, lease))
            raise
        except BaseException:  # noqa: BLE001 - any other failure (incl. a superseded snapshot): discard, no detail
            await asyncio.shield(self.discard(conn, lease))
            raise SafeError("temporarily_unavailable") from None
        return conn, lease

    async def _checks(self, conn, snap, *, bootstrap: bool) -> None:
        cur = conn.cursor()
        await cur.execute(_CHECK_SQL)
        row = await cur.fetchone()
        if row is None:
            raise AdmissionRefused("role_missing")
        (su, cu, oid, canlogin, sup, bypass, createrole, createdb, repl, db, version, rls, path, ro, iso) = row
        if su != cu or su != snap.login:
            raise AdmissionRefused("session_user")
        if oid != snap.role_oid:
            raise AdmissionRefused("role_oid")
        if not canlogin or sup or bypass or createrole or createdb or repl:
            raise AdmissionRefused("attributes")
        if db != self.cfg.dbname:
            raise AdmissionRefused("database")
        if version < self.version_floor or conn.info.server_version < self.version_floor:
            raise AdmissionRefused("server_version")
        if rls != "on":
            raise AdmissionRefused("row_security")
        if path != SEARCH_PATH:
            raise AdmissionRefused("search_path")
        if ro != "on" or iso != "read committed":
            raise AdmissionRefused("transaction")
        await cur.execute(_CLOSURE_SQL, {"oid": oid})
        if (await cur.fetchone())[0] != [self.cfg.group_role]:
            raise AdmissionRefused("membership_closure")
        await cur.execute(_DIRECT_SQL, {"oid": oid})
        if await cur.fetchall() != [(self.cfg.group_role, True, False, False)]:
            raise AdmissionRefused("membership_options")
        await cur.execute(_GROUP_MEMBERS_SQL, {"group": self.cfg.group_role})
        if not set((await cur.fetchone())[0]) <= set(self.approved_logins()):
            raise AdmissionRefused("group_members")
        await cur.execute(_PRINCIPAL_SQL)
        if (await cur.fetchone())[0] != snap.actor_ref:
            raise AdmissionRefused("principal")
        if not bootstrap and snap.state != "VERIFIED":  # ordinary checks only
            # S5 (review R1-a): replaced or cleared while these checks were awaited. That is a supersession of
            # this generation, not a server refusal: it must not reach the refusal hook.
            raise _Superseded()

    async def _g1_startup(self, conn) -> None:
        """M1 to M7 (+ M11) on the bootstrap verification connection; any row that does not hold refuses the
        bootstrap (the binding is disabled and its connections stopped)."""
        cur = conn.cursor()
        for row_id, query in G1_CHECKS:
            await cur.execute(query, {"group": self.cfg.group_role, "m7_config": PRINCIPAL_ID_PROCONFIG})
            got = await cur.fetchone()
            if got is None or got[0] is not True:
                raise AdmissionRefused("g1_" + row_id)

    # -- operation, cancellation, discard ---------------------------------------------------------------
    async def run(self, snap, operation, *, timeout_ms: int | None = None, deadline_ms: int | None = None,
                  lease=None):
        """Admit, run `operation(conn)` before the request deadline, then discard. No late result is ever
        returned: a result is accepted only in a step with now < deadline, strictly (S4, review R1). The
        deadline is absolute (monotonic ms) and never later than start + 5000 ms; acquisition and the admission
        checks count against it. `lease` (an authority Lease) registers this run for `cancel_leases`. An
        external cancellation (revocation, disconnect, request cancellation) cancels the operation, records its
        actual disposition, closes or discards the connection, and then propagates."""
        start = _now_ms()
        limit = start + REQUEST_DEADLINE_MS
        deadline = min(limit, deadline_ms if deadline_ms is not None else start + (timeout_ms or REQUEST_DEADLINE_MS))
        key = getattr(lease, "id", None)
        if key is not None:
            self._running[key] = asyncio.current_task()
        token = _DEADLINE.set(deadline)   # S9 (finding 2): D reaches acquisition and every setup phase of this task
        try:
            conn, db = await self.open(snap)
            db.lease_id = key
            task = None
            try:
                remaining = deadline - _now_ms()
                if remaining <= 0:
                    raise SafeError("temporarily_unavailable")
                stmt_ms = max(1, min(self.statement_ms, remaining))  # capped by the remaining deadline (D4)
                try:
                    await _phase(conn.execute(f"SET LOCAL statement_timeout = {int(stmt_ms)}"), deadline, db.life)
                except asyncio.CancelledError:
                    raise
                except Exception:  # noqa: BLE001 - a failed or late setup statement: fixed failure
                    raise SafeError("temporarily_unavailable") from None
                self.last_statement_timeout_ms = int(stmt_ms)
                # S9 (finding 2): the acceptance check and the creation of the operation are ONE step (no await in
                # between), so no operation is created or scheduled unless now < D holds in that step. S10 (NEW-1):
                # the operation itself begins only in a step with now < D (its first step can come later than its
                # creation); otherwise it is never invoked.
                if not _now_ms() < deadline:
                    raise SafeError("temporarily_unavailable")
                task = asyncio.ensure_future(_start_before(lambda: operation(conn), deadline))
                if db.life is not None:
                    db.life.track(task)                    # S11: owned by the connection until it has ended
                done, _ = await asyncio.wait({task}, timeout=max(0.0, (deadline - _now_ms()) / 1000))
                if task in done:
                    if not task.cancelled() and isinstance(task.exception(), _DeadlineReached):
                        self.deadline_unstarted += 1       # never started: its first step came at or after D
                        raise SafeError("temporarily_unavailable")
                    if _now_ms() >= deadline:              # completed, but the acceptance step is too late
                        self.late_rejected += 1
                        if not task.cancelled():
                            task.exception()               # retrieved and discarded
                        raise SafeError("temporarily_unavailable")
                    try:
                        return task.result()
                    except Exception:  # noqa: BLE001 - operation failure: fixed failure, no detail
                        raise SafeError("temporarily_unavailable") from None
                await asyncio.shield(self.cancel(conn, db, task))
                raise SafeError("temporarily_unavailable")  # never the late result
            except asyncio.CancelledError:
                if task is not None and not task.done():
                    await asyncio.shield(self.cancel(conn, db, task))
                raise
            finally:
                await asyncio.shield(self.discard(conn, db))
        finally:
            _DEADLINE.reset(token)
            if key is not None and self._running.get(key) is asyncio.current_task():
                del self._running[key]

    def cancel_leases(self, leases) -> None:
        """Revocation hook (Authority.on_revoked; U03 r7 §5A R3, SUS-1 r8 LO-02 (2), LO-03): cancel the
        database work of each affected lease. Synchronous: it only schedules the cancellation, whose handling
        in `run` performs cancel_safe (≤ 1000 ms) and the close/discard."""
        for lease in leases:
            task = self._running.get(getattr(lease, "id", None))
            if task is not None and not task.done():
                task.cancel()

    async def cancel(self, conn, lease: DbLease, task) -> None:
        """CANCEL_REQUESTED when cancel_safe is sent; CANCEL_ACKED only if the running operation actually ended
        within cancel_ack_ms of the request, judged by the time the task ended (a done-callback), not by when
        this coroutine looks (psycopg's cancel_safe() swallows its own timeout, so its return proves nothing by
        itself); otherwise the connection is DISCARDED. The way the operation ended is recorded
        (`cancel_outcome`)."""
        loop = asyncio.get_running_loop()
        ended_at: list = []
        if task.done():
            ended_at.append(loop.time())
        else:
            task.add_done_callback(lambda _t: ended_at.append(loop.time()))
        lease.move(CANCEL_REQUESTED)
        end = loop.time() + self.cancel_ack_ms / 1000
        try:
            # S10 (NEW-2): bounded by the acknowledgement bound even if the request delays its cancellation
            await _within(conn.cancel_safe(timeout=self.cancel_ack_ms / 1000), self.cancel_ack_ms / 1000, lease.life)
        except BaseException:  # noqa: BLE001 - the request itself failed or timed out
            pass
        remaining = end - loop.time()
        if remaining > 0 and not task.done():
            await asyncio.wait({task}, timeout=remaining)
        await asyncio.sleep(0)                             # let a just-finished task's done-callback run
        if task.done() and ended_at and ended_at[0] <= end:   # ended WITHIN the acknowledgement bound
            if task.cancelled():
                lease.cancel_outcome = "task_cancelled"
            elif task.exception() is not None:
                exc = task.exception()
                lease.cancel_outcome = ("query_canceled" if getattr(exc, "sqlstate", None) == "57014"
                                        else "error:" + type(exc).__name__)
            else:
                lease.cancel_outcome = "completed_late"    # ended, result discarded
            lease.move(CANCEL_ACKED)
            return
        lease.cancel_outcome = "unacknowledged" if not task.done() else "ended_after_bound"
        # S11 (S10-BE-01): the task is NOT cancelled here; it is owned by the connection's lifecycle, and the one
        # terminal disposal (discard) cancels and tracks every live task before anything touches the connection.
        lease.move(DISCARDED)

    async def discard(self, conn, lease: DbLease) -> None:
        """Never reused: the one terminal disposal of the connection (S11, S10-BE-01). Every task still acting on
        the connection is cancelled and given the acknowledgement bound to end. If all have ended, the connection is
        closed (Terminate) within the bound: CLOSED only when the close completed and the connection reports closed.
        If any is still running, the connection is NOT closed underneath it: the lease is DISCARDED and the
        connection quarantined until that work ends, then closed by the quarantine reaper. Bounded for the caller.
        S13 (S12-BE-01): the disposal is never interrupted by its caller. It runs as its own task; a caller that is
        cancelled (once or repeatedly) only stops waiting for it, and the disposal still completes and settles the
        slot (released on proof, otherwise quarantined with a live reaper)."""
        await asyncio.shield(self._detach(self._dispose(conn, lease)))

    async def _dispose(self, conn, lease: DbLease) -> None:
        life = lease.life
        if life is None:
            life = lease.life = _ConnLife(conn)
        if life.disposed:
            return
        life.disposed = True
        live = life.live()
        for t in live:
            t.cancel()
        if live:
            try:
                await asyncio.wait(live, timeout=self.cancel_ack_ms / 1000)
            except BaseException:  # noqa: BLE001 - the disposal itself is never interrupted halfway
                pass
        if life.live():
            lease.move(DISCARDED)
            self._quarantine(life)
            return
        ok = await self._close(life)
        lease.move(CLOSED if ok else DISCARDED)
        self._settle(life)     # S12 (S11-BE-01): only a proven close releases the slot; otherwise quarantined

    async def _close(self, life: _ConnLife) -> bool:
        """Close the connection once, within the acknowledgement bound. A close that does not finish in time is
        tracked by the owner and the connection is quarantined until it has ended."""
        if life.close_started or life.conn is None:
            return False
        life.close_started = True
        conn = life.conn
        try:
            # S10 (NEW-2): never longer than the bound, also if the close delays its cancellation
            finished, _ = await _within(conn.close(), self.cancel_ack_ms / 1000, life)
            ok = finished and bool(getattr(conn, "closed", False))
        except asyncio.CancelledError:
            raise                                        # the caller decides; the close task stays tracked
        except BaseException:  # noqa: BLE001 - a close that raised proves nothing (S12: the slot stays held)
            ok = False
        return ok

    def _detach(self, coro):
        """S13 (S12-BE-01): run a cleanup step (connection drain, disposal) as its own task that no caller's
        cancellation can interrupt. The broker keeps a reference until it has ended and consumes its outcome."""
        task = asyncio.ensure_future(coro)
        self._cleanups.add(task)
        task.add_done_callback(self._cleanups.discard)
        task.add_done_callback(_retrieve)
        return task

    def _quarantine(self, life: _ConnLife) -> None:
        """Track a connection whose cleanup is not yet proven; a reaper closes it once its work has ended. S12: the
        connection keeps its reserved slot while quarantined, also after its reaper has ended without proof.
        S13 (S12-BE-01): idempotent and information-free. The reaper derives everything (the connection, a late
        connection attempt) from the owner `life`, never from the call site that happened to quarantine first, so a
        repeated cancellation that quarantines the slot early cannot drop the cleanup of a later connection. A
        quarantined slot whose reaper has ended without proof gets a new reaper when quarantined again."""
        if life in self.quarantine and life.reaper is not None and not life.reaper.done():
            return
        self.quarantine.add(life)
        self._reserved.add(life)
        try:
            life.reaper = asyncio.ensure_future(self._reap(life))
        except RuntimeError:                             # no running loop: the process is ending
            self.quarantine.discard(life)

    async def _reap(self, life: _ConnLife) -> None:
        """Wait (unbounded: every awaited task is tracked) until no task acts on the connection, then close it once.
        Survives an external cancellation (event-loop shutdown) without closing under live work: it keeps waiting
        and re-raises the cancellation afterwards. S13: a connection attempt that completed after all is taken from
        the owner (`life.connect_task`), whoever quarantined the slot."""
        cancelled = False
        try:
            while live := life.live():
                try:
                    await asyncio.wait(live)
                except asyncio.CancelledError:
                    cancelled = True
            attempt = life.connect_task
            if attempt is not None and life.conn is None and attempt.done() and not attempt.cancelled() \
                    and attempt.exception() is None:
                life.conn = attempt.result()           # a late connection attempt completed after all
            if life.conn is not None and not life.close_started:
                try:
                    await self._close(life)
                except asyncio.CancelledError:
                    cancelled = True
                while live := life.live():
                    try:
                        await asyncio.wait(live)
                    except asyncio.CancelledError:
                        cancelled = True
        finally:
            # S12 (S11-BE-01): released only on proof; a failed or unproven close stays quarantined and counted until
            # it is proven (re-observed at the next admission) or the operator stops the service.
            if life.proven():
                self._release(life)
        if cancelled:
            raise asyncio.CancelledError()

    # -- bootstrap verification (§5A currency fence item 5) --------------------------------------------
    async def bootstrap_verify(self, manager) -> bool:
        snap = manager.bootstrap_target()
        if snap is None:
            return False
        ok = False
        try:
            conn, lease = await self.open(snap, bootstrap=True)
            ok = True
            await self.discard(conn, lease)
        except SafeError:
            ok = False
        return manager.promote(snap.load_seq, ok)


class _Superseded(Exception):
    """The snapshot was replaced or cleared during the asynchronous admission (not a server refusal)."""
