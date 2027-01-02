"""EXPERIMENTAL, NOT EFFECTIVE: the R7 ordered-observation fence proposed in Amendment A1 r2 (rule ``a1r2``).
Disposable database only (support/dbharness.py isolation guard). Never mapped as evidence for an accepted
U03 r7 row. It replaces nothing in support/operator.py (rules r7, d3_s2, a1 stay reproducible there).

What it implements (A1 r2 §4.2, W-R7 (iii) to (viii)):

* **Observation** O(t) = (L, A): L is read first: every granted `virtualxid` lock with its holder pid
  (`pg_locks`) at server time t1; A is read second, in a NEW transaction with a cleared statistics snapshot:
  `pg_stat_activity` (pid, usesysid, backend_start, backend_type) at server time t2 > t1. Each statement runs
  under `statement_timeout` = the remaining wait budget (capped), so a single observation cannot exceed the
  budget; any failure, timeout or late observation fails closed.
* **Risk population** at the anchor: every process in L(t1) not reported in A(t2) with backend_start < t1
  (in startup), identified by the stable pair (pid, vxid) plus its first-seen t1.
* **Resolution** of a member needs positive evidence in a later observation:
  - the pair is still in L                                  → pending (startup transaction still open);
  - A has the pid with backend_start < first-seen t1 and a non-null usesysid
        = the LOGIN's OID                                    → a backend of the LOGIN (terminated, then tracked);
        = another role                                       → resolved: not the LOGIN (never terminated);
  - A has the pid with backend_start < t1 and usesysid NULL → unknown for a client backend (pending,
    fail-closed), not_session for any other backend type (no role session exists);
  - the pair is not in L and A has no row for the pid with backend_start < t1 → exited.
* **Termination** is identity-checked in one statement (pid AND usesysid AND backend_start) and runs under a
  fence role whose only signalling authority is membership in the LOGIN (no pg_signal_backend), so a PID
  reused by another subject's backend between the read and the signal is refused by the server.
* **Counted check**: t > t_N + V_N (the accepted r7 conjunction, kept), no reported backend of the LOGIN, no
  pending or unknown member, observation within its bound. Two consecutive counted checks complete R7.
"""
from __future__ import annotations

import datetime
import time
from dataclasses import dataclass, field

import psycopg
from psycopg import sql

from service.tests.support.operator import FenceUnestablished, _seconds

LOCKS_SQL = ("SELECT clock_timestamp(), coalesce(array_agg(ARRAY[pid::text, virtualxid] ORDER BY pid), '{}')"
             " FROM pg_catalog.pg_locks WHERE locktype = 'virtualxid' AND granted AND pid IS NOT NULL")
ACTIVITY_SQL = ("SELECT clock_timestamp(), coalesce(array_agg(ARRAY[pid::text, coalesce(usesysid::text, ''),"
                " coalesce(backend_start::text, ''), coalesce(backend_type, '')] ORDER BY pid), '{}')"
                " FROM pg_catalog.pg_stat_activity")
TERMINATE_SQL = ("SELECT pg_catalog.pg_terminate_backend(pid, 1000) FROM pg_catalog.pg_stat_activity"
                 " WHERE pid = %s AND usesysid = %s AND backend_start = %s::timestamptz")
OBSERVATION_CAP_MS = 2000


@dataclass(frozen=True)
class Observation:
    t1: datetime.datetime
    t2: datetime.datetime
    locks: frozenset          # {(pid, vxid)}
    activity: dict            # pid -> (usesysid str or '', backend_start str, backend_type)
    starts: dict              # pid -> backend_start as datetime (None if unknown)


@dataclass
class Member:
    pid: int
    vxid: str
    first_t1: datetime.datetime
    status: str = "pending"   # pending | unknown | login | other_role | not_session | exited


def classify(m: Member, o: Observation, login_oid: int) -> str:
    """Pure classification of one member against one later observation (see the module docstring)."""
    if (m.pid, m.vxid) in o.locks and m.pid not in o.activity:
        return "pending"
    row = o.activity.get(m.pid)
    start = o.starts.get(m.pid)
    if row is not None and start is not None and start < m.first_t1:
        usesysid, btype = row[0], row[2]
        if usesysid == "":
            # no role: a non-client process (autovacuum, auxiliary) is not a role session and cannot be the
            # LOGIN's; a client backend without a readable role is unknown (pending, fail-closed).
            return "unknown" if btype == "client backend" else "not_session"
        return "login" if int(usesysid) == login_oid else "other_role"
    if (m.pid, m.vxid) in o.locks:
        return "pending"      # in L, and the pid's activity row is a different (later) process or unreadable
    return "exited"           # positive evidence: the pair left L and no row of the original process exists


@dataclass
class FenceState:
    login: str
    login_oid: int
    t_n: datetime.datetime
    v_n_s: int
    members: list = field(default_factory=list)
    checks: list = field(default_factory=list)


class OrderedFence:
    """W-R7 under rule ``a1r2``. Uses the given test Operator for the ledger and the LOGIN steps."""

    def __init__(self, op, *, fence_role: str, budget_s: float, interval_s: float = 0.3,
                 fault: str | None = None) -> None:
        self.op, self.cl = op, op.cl
        self.fence_role = fence_role
        self.budget_s = budget_s
        self.interval_s = interval_s
        self.fault = fault            # test-only: "observation_stall"
        self._end = None

    # -- one bounded observation ----------------------------------------------------------------------------
    def _remaining_ms(self) -> int:
        return int((self._end - time.monotonic()) * 1000)

    def observe(self) -> Observation:
        rem = self._remaining_ms()
        if rem <= 0:
            raise FenceUnestablished("wait budget exhausted")
        limit = max(1, min(rem, OBSERVATION_CAP_MS))
        try:
            with self.cl.admin(self.op.admin_db, connect_timeout=max(1, limit // 1000 + 1)) as c:
                c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(self.fence_role)))
                c.execute(f"SET statement_timeout = {limit}")
                if self.fault == "observation_stall":
                    c.execute("SELECT pg_sleep(%s)", ((limit + 1000) / 1000,))
                t1, locks = c.execute(LOCKS_SQL).fetchone()                # L first
                c.execute("SELECT pg_catalog.pg_stat_clear_snapshot()")   # a fresh statistics snapshot
                t2, act = c.execute(ACTIVITY_SQL).fetchone()              # A second, a new transaction
        except psycopg.Error as exc:
            raise FenceUnestablished("observation failed or exceeded its bound: " + type(exc).__name__) from None
        if self._remaining_ms() < 0:
            raise FenceUnestablished("observation exceeded the wait budget")
        if not t2 > t1:
            raise FenceUnestablished("observation order not established")
        activity, starts = {}, {}
        for pid, usesysid, start, btype in act:
            activity[int(pid)] = (usesysid, start, btype)
            starts[int(pid)] = datetime.datetime.fromisoformat(start) if start else None
        return Observation(t1, t2, frozenset((int(p), v) for p, v in locks), activity, starts)

    # -- anchor and fence -----------------------------------------------------------------------------------
    def anchor(self, login: str, kind: str) -> FenceState:
        """R1 (a) / R8 return: NOLOGIN, then t_N and V_N (server facts), then the first observation (t1 > t_N)."""
        self._end = time.monotonic() + self.budget_s
        self.op.set_login(login, False)
        with self.cl.admin(self.op.admin_db) as c:
            t_n, setting = c.execute("SELECT clock_timestamp(), current_setting('authentication_timeout')").fetchone()
            oid = c.execute("SELECT oid FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]
        st = FenceState(login, int(oid), t_n, _seconds(setting))
        o = self.observe()
        if not o.t1 > t_n:
            raise FenceUnestablished("first observation not after t_N")
        for pid, vxid in sorted(o.locks):
            row, start = o.activity.get(pid), o.starts.get(pid)
            if row is None or start is None or not start < o.t1:
                st.members.append(Member(pid, vxid, o.t1))               # in startup at t1
        self.op.ledger(step="anchor", login=login, kind=kind, rule="a1r2", t_n=t_n, v_n_s=st.v_n_s,
                       startup_set_size=len(st.members))
        return st

    def terminate(self, pid: int, usesysid: str, start: str) -> bool:
        with self.cl.admin(self.op.admin_db) as c:
            c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(self.fence_role)))
            row = c.execute(TERMINATE_SQL, (pid, int(usesysid), start)).fetchone()
        return bool(row and row[0])

    def fence(self, st: FenceState) -> list:
        consecutive = 0
        try:
            while consecutive < 2:
                o = self.observe()
                with self.cl.admin(self.op.admin_db) as c:
                    if c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (st.login,)).fetchone()[0]:
                        raise FenceUnestablished("LOGIN able to log in during the window")
                login_rows = [(pid, r) for pid, r in o.activity.items() if r[0] == str(st.login_oid)]
                terminated = sum(1 for pid, r in login_rows if self.terminate(pid, r[0], r[1]))
                for m in st.members:
                    if m.status in ("pending", "unknown", "login"):
                        m.status = classify(m, o, st.login_oid)
                unresolved = [m for m in st.members if m.status in ("pending", "unknown")]
                bound = st.t_n + datetime.timedelta(seconds=st.v_n_s)
                counted = o.t1 > bound
                zero = not login_rows and not unresolved
                st.checks.append({"t1_minus_tN_s": round((o.t1 - st.t_n).total_seconds(), 3), "counted": counted,
                                  "zero": zero, "terminated": terminated, "pending": len(unresolved),
                                  "member_status": sorted(m.status for m in st.members)})
                consecutive = consecutive + 1 if (counted and zero) else 0
                if consecutive < 2:
                    if self._remaining_ms() <= int(self.interval_s * 1000):
                        raise FenceUnestablished("startup set not drained" if unresolved else "wait budget exhausted")
                    time.sleep(self.interval_s)
        except FenceUnestablished as exc:
            self.op.ledger(step="R7_unestablished", login=st.login, rule="a1r2", reason=str(exc).split(":")[0])
            raise
        self.op.ledger(step="R7", login=st.login, rule="a1r2", checks=len(st.checks))
        return st.checks
