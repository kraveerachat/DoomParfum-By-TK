"""EXPERIMENTAL, NOT EFFECTIVE: the R7 retirement-anchored fence proposed in Amendment A1 r3 (rule ``a1r3``).
Disposable database only (support/dbharness.py isolation guard). Never mapped as evidence for an accepted U03 r7
row. support/fence_a1r2.py (rule ``a1r2``) and support/operator.py (rules r7, d3_s2, a1) stay unchanged.

What changes against ``a1r2`` (A1 r3 §4; S4 focused delta review, A1-2):

* **Population bound by verifier retirement.** The startup set is taken from the first observation that follows
  t_V, the acknowledged commit of the latest change of the LOGIN's verifier (R5), not from t_N. A credential
  of an earlier generation can be validated only against a verifier read through a catalog snapshot or cache
  entry obtained before t_V, and every such read happens inside the backend's startup transaction, i.e. after
  its VXID lock was inserted. So every startup that can still present an earlier generation inserted its VXID
  before t_V and is in the first observation after t_V (in L, or already reported in A).
* **Positive retirement evidence.** While the LOGIN is NOLOGIN, a probe with the earlier secret must fail the
  password exchange (28P01) and a probe with the current secret must pass it and be refused by NOLOGIN (28000).
  The same probe pair is repeated after the second counted check, immediately before R8 may start.
* **No wall-clock identity.** Classification uses only (pid, vxid) membership in L and the pid's usesysid in A
  (both readable by any role). Whichever process holds the pid at A, a non-LOGIN role cannot serve as the LOGIN
  and a LOGIN row is terminated; so ambiguity between the original process and a reuse never resolves a member
  unsafely. The L-before-A order is established by execution (A is issued after L's result is received), not by
  comparing server timestamps.
* **Continuity per observation.** Each observation also reads the LOGIN's rolcanlogin and the fence role's
  authority (memberships, attributes); any deviation fails closed.
* **One deadline.** Every connection, statement and signal is bounded by the time remaining to one monotonic
  operator deadline; any loss of evidence, authority or time leaves R7 not established.
"""
from __future__ import annotations

import datetime
import time
from dataclasses import dataclass, field

import psycopg
from psycopg import sql

from service.tests.support.dbharness import APP_DB, HOST
from service.tests.support.operator import FenceUnestablished, _seconds
from service.tests.support.pgwire import Wire, WireError

LOCKS_SQL = ("SELECT coalesce(array_agg(ARRAY[pid::text, virtualxid] ORDER BY pid), '{}')"
             " FROM pg_catalog.pg_locks WHERE locktype = 'virtualxid' AND granted AND pid IS NOT NULL")
ACTIVITY_SQL = ("SELECT clock_timestamp(), coalesce(array_agg(ARRAY[pid::text, coalesce(usesysid::text, '')]"
                " ORDER BY pid), '{}') FROM pg_catalog.pg_stat_activity")
CONTINUITY_SQL = """
SELECT (SELECT rolcanlogin FROM pg_catalog.pg_roles WHERE oid = %(login)s),
       (SELECT rolsuper OR rolcreaterole OR rolbypassrls OR rolreplication FROM pg_catalog.pg_roles
         WHERE rolname = %(fence)s),
       (SELECT coalesce(array_agg(ARRAY[r.rolname::text, m.inherit_option::text, m.set_option::text,
                                        m.admin_option::text] ORDER BY r.rolname), '{}')
          FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles r ON r.oid = m.roleid
          JOIN pg_catalog.pg_roles f ON f.oid = m.member WHERE f.rolname = %(fence)s)"""
TERMINATE_SQL = ("SELECT pg_catalog.pg_terminate_backend(pid, 1000) FROM pg_catalog.pg_stat_activity"
                 " WHERE pid = %s AND usesysid = %s")
OBSERVATION_CAP_MS = 2000


@dataclass(frozen=True)
class Observation:
    t: datetime.datetime      # server time of A (used only for the kept r7 conjunct, never for identity)
    locks: frozenset          # {(pid, vxid)} granted virtualxid locks
    activity: dict            # pid -> usesysid str ('' when the process type has no session user)


@dataclass
class Member:
    pid: int
    vxid: str
    status: str = "pending"   # pending | login | other_role | not_session | exited


def classify(m: Member, o: Observation, login_oid: int) -> str:
    """Identity-free classification (module docstring). A row for the pid decides by its role, whether it is
    the original process or a later one: both readings are safe. Otherwise the pair still held is pending, and a
    pair no longer held with no row is a positive exit (a living original process is in L or in A)."""
    row = o.activity.get(m.pid)
    if row is not None:
        if row == "":
            return "not_session"
        return "login" if int(row) == login_oid else "other_role"
    if (m.pid, m.vxid) in o.locks:
        return "pending"
    return "exited"


@dataclass
class FenceState:
    login: str
    login_oid: int
    t_n: datetime.datetime
    v_n_s: int
    t_v: datetime.datetime | None = None
    members: list = field(default_factory=list)
    checks: list = field(default_factory=list)
    probes: list = field(default_factory=list)


class RetirementFence:
    """W-R7 under rule ``a1r3``. Uses the given test Operator for the ledger and the LOGIN steps."""

    def __init__(self, op, *, fence_role: str, budget_s: float, interval_s: float = 0.3) -> None:
        self.op, self.cl = op, op.cl
        self.fence_role = fence_role
        self.budget_s = budget_s
        self.interval_s = interval_s
        self._end = None

    # -- the single deadline ----------------------------------------------------------------------------------
    def _remaining_ms(self) -> int:
        return int((self._end - time.monotonic()) * 1000)

    def _limit_ms(self) -> int:
        rem = self._remaining_ms()
        if rem <= 0:
            raise FenceUnestablished("wait budget exhausted")
        return max(1, min(rem, OBSERVATION_CAP_MS))

    def _conn(self):
        limit = self._limit_ms()
        c = self.cl.admin(self.op.admin_db, connect_timeout=max(2, -(-limit // 1000)))
        c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(self.fence_role)))
        c.execute(f"SET statement_timeout = {self._limit_ms()}")
        return c

    # -- R1 (a) / R8 return and R5 -----------------------------------------------------------------------------
    def nologin(self, login: str) -> FenceState:
        self._end = time.monotonic() + self.budget_s
        self.op.set_login(login, False)
        with self.cl.admin(self.op.admin_db) as c:
            t_n, setting = c.execute("SELECT clock_timestamp(), current_setting('authentication_timeout')").fetchone()
            oid = c.execute("SELECT oid FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]
        return FenceState(login, int(oid), t_n, _seconds(setting))

    def probe(self, login: str, secret: str) -> str:
        """One bounded startup against the LOGIN's own database: 'refused_password' (28P01 after the SCRAM
        exchange), 'refused_nologin' (28000 after the exchange), 'accepted', or 'failed:<reason>'. A refusal
        BEFORE the exchange (for example an hba rejection, also 28000) is never read as either refusal."""
        try:
            w = Wire(self.cl.addr, 5432, HOST, self.cl.ca, timeout=max(0.5, self._limit_ms() / 1000))
        except OSError as exc:
            return "failed:connect:" + type(exc).__name__
        try:
            try:
                w.start(login, APP_DB)                         # stops at AuthenticationSASL (SCRAM offered)
            except WireError as exc:
                return "failed:before_exchange:" + (exc.sqlstate or "?")
            w.finish(secret)
            return "accepted"
        except WireError as exc:
            return {"28P01": "refused_password", "28000": "refused_nologin"}.get(exc.sqlstate, "failed:" + str(exc.sqlstate))
        except OSError as exc:
            return "failed:" + type(exc).__name__
        finally:
            w.close()

    def retirement_evidence(self, st: FenceState, old: str, new: str, when: str) -> None:
        got = (self.probe(st.login, old), self.probe(st.login, new))
        st.probes.append({"when": when, "old": got[0], "new": got[1]})
        if got != ("refused_password", "refused_nologin"):
            raise FenceUnestablished("verifier retirement not evidenced")

    def retire(self, st: FenceState, new_secret: str, generation: int, old_secret: str) -> None:
        """R5, then t_V (read after the commit was acknowledged), then positive retirement evidence."""
        self.op.rotate_secret(st.login, new_secret, generation)
        with self.cl.admin(self.op.admin_db) as c:
            st.t_v = c.execute("SELECT clock_timestamp()").fetchone()[0]
        self.retirement_evidence(st, old_secret, new_secret, "after_R5")

    # -- one bounded observation -------------------------------------------------------------------------------
    def observe(self, st: FenceState) -> Observation:
        try:
            with self._conn() as c:
                login_ok, fence_attr, fence_members = c.execute(
                    CONTINUITY_SQL, {"login": st.login_oid, "fence": self.fence_role}).fetchone()
                locks = c.execute(LOCKS_SQL).fetchone()[0]                    # L first ...
                c.execute("SELECT pg_catalog.pg_stat_clear_snapshot()")
                t, act = c.execute(ACTIVITY_SQL).fetchone()                   # ... A issued after L returned
        except psycopg.Error as exc:
            raise FenceUnestablished("observation failed or exceeded its bound: " + type(exc).__name__) from None
        if self._remaining_ms() < 0:
            raise FenceUnestablished("observation exceeded the wait budget")
        if login_ok is not False:
            raise FenceUnestablished("LOGIN able to log in during the window")
        if fence_attr is not False or fence_members != [[st.login, "true", "false", "false"]]:
            raise FenceUnestablished("observer or signal authority not as required")
        return Observation(t, frozenset((int(p), v) for p, v in locks), {int(p): u for p, u in act})

    def anchor(self, st: FenceState) -> None:
        """S_N from the first observation after t_V: every (pid, vxid) in L whose pid has no row in A."""
        if st.t_v is None:
            raise FenceUnestablished("no verifier retirement recorded")
        o = self.observe(st)
        st.members = [Member(pid, vxid) for pid, vxid in sorted(o.locks) if pid not in o.activity]
        self.op.ledger(step="anchor", login=st.login, rule="a1r3", t_n=st.t_n, t_v=st.t_v, v_n_s=st.v_n_s,
                       startup_set_size=len(st.members))

    def terminate(self, pid: int, usesysid: str) -> bool:
        with self._conn() as c:
            row = c.execute(TERMINATE_SQL, (pid, int(usesysid))).fetchone()
        return bool(row and row[0])

    def fence(self, st: FenceState, *, old_secret: str, new_secret: str) -> list:
        consecutive = 0
        try:
            while consecutive < 2:
                o = self.observe(st)
                login_rows = [pid for pid, u in o.activity.items() if u == str(st.login_oid)]
                terminated = sum(1 for pid in login_rows if self.terminate(pid, str(st.login_oid)))
                for m in st.members:
                    if m.status in ("pending", "login"):
                        m.status = classify(m, o, st.login_oid)
                unresolved = [m for m in st.members if m.status in ("pending", "login")]
                conjunct = o.t > st.t_n + datetime.timedelta(seconds=st.v_n_s)    # kept r7 condition only
                zero = not login_rows and not unresolved
                st.checks.append({"t_minus_tN_s": round((o.t - st.t_n).total_seconds(), 3), "conjunct": conjunct,
                                  "zero": zero, "terminated": terminated, "unresolved": len(unresolved),
                                  "member_status": sorted(m.status for m in st.members)})
                consecutive = consecutive + 1 if (conjunct and zero) else 0
                if consecutive < 2:
                    if self._remaining_ms() <= int(self.interval_s * 1000):
                        raise FenceUnestablished("startup set not drained" if unresolved else "wait budget exhausted")
                    time.sleep(self.interval_s)
            self.retirement_evidence(st, old_secret, new_secret, "before_R8")      # continuity through to R8
        except FenceUnestablished as exc:
            self.op.ledger(step="R7_unestablished", login=st.login, rule="a1r3", reason=str(exc).split(":")[0])
            raise
        self.op.ledger(step="R7", login=st.login, rule="a1r3", checks=len(st.checks))
        return st.checks
