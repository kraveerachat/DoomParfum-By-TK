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
import time
from dataclasses import dataclass, field

import psycopg

from service.config import SEARCH_PATH, SERVER_VERSION_FLOOR
from service.principal.errors import SafeError

ACQUIRE_MS = 500
CANCEL_ACK_MS = 1000
STATEMENT_MS = 3000
LOCK_MS = 1000
IDLE_TX_MS = 2000
REQUEST_DEADLINE_MS = 5000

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


class AdmissionRefused(Exception):
    """Internal only (reason codes are for tests and the T2 operator); the public result is fixed."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


@dataclass
class DbLease:
    login: str
    state: str = OPEN
    history: list = field(default_factory=lambda: [OPEN])

    def move(self, state: str) -> None:
        if self.state in (CLOSED, DISCARDED):
            return  # terminal
        self.state = state
        self.history.append(state)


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
        self.refusals: list = []  # (login, reason) for tests and the operator; never in a response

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

    async def _acquire(self, snap):
        """≤ acquire_ms or a fixed failure; a half-open connection is closed on the way out."""
        task = asyncio.ensure_future(psycopg.AsyncConnection.connect(autocommit=False, **self._conninfo(snap)))
        done, _ = await asyncio.wait({task}, timeout=self.acquire_ms / 1000)
        if task in done:
            return task.result()  # raises psycopg.OperationalError on refusal
        task.cancel()
        try:
            conn = await task
        except BaseException:  # noqa: BLE001 - cancelled or failed: nothing to keep
            conn = None
        if conn is not None:
            await conn.close()
        raise TimeoutError("acquisition")

    async def open(self, snap, *, bootstrap: bool = False):
        """Open, begin READ ONLY, run the checks. Returns (connection, DbLease). Never runs an operation."""
        if snap is None or (snap.login, snap.load_seq) in self.stopped:
            raise SafeError("temporarily_unavailable")
        if not bootstrap and snap.state != "VERIFIED":
            raise SafeError("temporarily_unavailable")
        try:
            conn = await self._acquire(snap)
        except Exception:  # noqa: BLE001 - any acquisition failure is the same fixed failure
            raise SafeError("temporarily_unavailable") from None
        lease = DbLease(snap.login)
        try:
            await conn.set_isolation_level(psycopg.IsolationLevel.READ_COMMITTED)
            await conn.set_read_only(True)
            await self._checks(conn, snap, bootstrap=bootstrap)
        except AdmissionRefused as exc:
            self.refusals.append((snap.login, exc.reason))
            self.stopped.add((snap.login, snap.load_seq))  # cleared only by an operator reload (new load_seq)
            if self.on_refusal is not None:
                self.on_refusal(snap.login)  # ActivationManager.stop_connections
            await self.discard(conn, lease)
            raise SafeError("temporarily_unavailable") from None
        except BaseException:  # noqa: BLE001 - any other failure: discard, fail closed, no detail
            await self.discard(conn, lease)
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
            raise AdmissionRefused("snapshot")

    # -- operation, cancellation, discard ---------------------------------------------------------------
    async def run(self, snap, operation, *, timeout_ms: int | None = None, deadline_ms: int | None = None):
        """Admit, run `operation(conn)` before the request deadline, then discard. No late result is ever
        returned. The deadline is absolute (monotonic ms) and never later than start + 5000 ms; acquisition
        and the admission checks count against it."""
        start = time.monotonic_ns() // 1_000_000
        limit = start + REQUEST_DEADLINE_MS
        deadline = min(limit, deadline_ms if deadline_ms is not None else start + (timeout_ms or REQUEST_DEADLINE_MS))
        conn, lease = await self.open(snap)
        try:
            remaining = deadline - time.monotonic_ns() // 1_000_000
            if remaining <= 0:
                raise SafeError("temporarily_unavailable")
            stmt_ms = max(1, min(self.statement_ms, remaining))  # capped by the remaining deadline (D4)
            try:
                await conn.execute(f"SET LOCAL statement_timeout = {int(stmt_ms)}")
            except Exception:  # noqa: BLE001
                raise SafeError("temporarily_unavailable") from None
            self.last_statement_timeout_ms = int(stmt_ms)
            task = asyncio.ensure_future(operation(conn))
            done, _ = await asyncio.wait({task}, timeout=max(0.0, (deadline - time.monotonic_ns() // 1_000_000) / 1000))
            if task in done:
                try:
                    return task.result()
                except Exception:  # noqa: BLE001 - operation failure: fixed failure, no detail
                    raise SafeError("temporarily_unavailable") from None
            await self.cancel(conn, lease, task)
            if task.done() and not task.cancelled():
                task.exception()  # retrieved and discarded: the late outcome is never returned
            if not task.done():
                task.cancel()
                try:
                    await asyncio.wait_for(task, self.cancel_ack_ms / 1000)
                except BaseException:  # noqa: BLE001 - late result discarded
                    pass
            raise SafeError("temporarily_unavailable")  # never the late result
        finally:
            await self.discard(conn, lease)

    async def cancel(self, conn, lease: DbLease, task) -> None:
        """Acknowledged = the running operation actually ended within cancel_ack_ms of the request.
        psycopg's cancel_safe() swallows its own timeout, so its return proves nothing by itself."""
        lease.move(CANCEL_REQUESTED)
        loop = asyncio.get_running_loop()
        end = loop.time() + self.cancel_ack_ms / 1000
        try:
            await asyncio.wait_for(conn.cancel_safe(timeout=self.cancel_ack_ms / 1000), self.cancel_ack_ms / 1000)
        except BaseException:  # noqa: BLE001 - the request itself failed or timed out
            pass
        remaining = end - loop.time()
        if remaining > 0:
            done, _ = await asyncio.wait({task}, timeout=remaining)
            if task in done:
                lease.move(CANCEL_ACKED)
                return
        lease.move(DISCARDED)

    async def discard(self, conn, lease: DbLease) -> None:
        """Never reused: close (Terminate) within the bound; on timeout the object is dropped."""
        try:
            await asyncio.wait_for(conn.close(), self.cancel_ack_ms / 1000)
        except BaseException:  # noqa: BLE001
            pass
        lease.move(CLOSED)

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
