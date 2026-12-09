"""EXPERIMENTAL, NOT EFFECTIVE (IMP-APP-01 S4, Lane B): validation of the A1 r2 ordered-observation R7 fence
(support/fence_a1r2.py, rule ``a1r2``) in the disposable PostgreSQL 16.16 database. NOT accepted-contract
evidence; never mapped to an accepted U03 r7 row. The accepted rule ``r7`` stays the accepted text until an
amendment is independently reviewed and merged by the Owner. No live procedure is run or authorized.

Cases:
1. gap (b) hidden backend (database-lock wait, then `post_auth_delay` in full): the member stays pending past
   t_N + V_N, reports as the LOGIN, is terminated through the identity-checked statement under the scoped fence
   role, then exits; two consecutive counted checks; after R8 the old-generation backend is refused;
2. the startup set does not drain within the budget W: not established, ledger R7_unestablished, quarantine;
3. a single stalled observation is cut at its bound and fails closed within the budget;
4. the scoped fence role cannot terminate another subject's backend (server-enforced; no cross-subject
   termination even under PID reuse) but can terminate the LOGIN's;
5. pure classification controls (stable identity, PID reuse, unknown usesysid, exit evidence) — no database.
"""
from __future__ import annotations

import datetime
import os
import tempfile
import threading
import time
import unittest

import psycopg
from psycopg import sql

from service.principal.session import new_secret
from service.tests.support.dbharness import Cluster, evidence, requires_db, unique_login
from service.tests.support.fence_a1r2 import Member, Observation, OrderedFence, classify
from service.tests.support.operator import FenceUnestablished, Operator
from service.tests.test_db_wr7_amendment import DbLock, HiddenClient, set_timeout, wait_for_lock_waiter

OBS: dict = {}
FENCE_ROLE = "u03_s4_fence_op"


def _ts(s: float) -> datetime.datetime:
    return datetime.datetime(2026, 12, 9, tzinfo=datetime.timezone.utc) + datetime.timedelta(seconds=s)


class A1r2_Classification(unittest.TestCase):
    """Case 5: no database needed."""
    LOGIN = 5001

    def obs(self, locks=(), activity=None, btype="client backend"):
        activity = activity or {}
        return Observation(_ts(10), _ts(10.001), frozenset(locks),
                           {p: (u, str(s), btype) for p, (u, s) in activity.items()},
                           {p: s for p, (_, s) in activity.items()})

    def test_classification(self):
        m = Member(100, "3/7", _ts(5))
        cases = {
            "still_in_startup": (self.obs(locks={(100, "3/7")}), "pending"),
            "reported_as_login": (self.obs(activity={100: (str(self.LOGIN), _ts(1))}), "login"),
            "reported_other_role": (self.obs(activity={100: ("6001", _ts(1))}), "other_role"),
            "reported_unknown_user": (self.obs(activity={100: ("", _ts(1))}), "unknown"),
            "reported_non_client_no_role": (self.obs(activity={100: ("", _ts(1))}, btype="autovacuum worker"),
                                            "not_session"),
            "exited": (self.obs(), "exited"),
            "pid_reused_later_process": (self.obs(activity={100: (str(self.LOGIN), _ts(8))}), "exited"),
            "pid_reused_in_startup": (self.obs(locks={(100, "4/1")}), "exited"),
            "reported_but_vxid_still_held": (self.obs(locks={(100, "3/7")}, activity={100: ("6001", _ts(1))}),
                                             "other_role"),
        }
        got = {k: classify(m, o, self.LOGIN) for k, (o, _) in cases.items()}
        OBS["5_classification"] = got
        self.assertEqual(got, {k: want for k, (_, want) in cases.items()})


@requires_db
class A1r2_Validation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-a1r2-ledger-")
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, 2)
        with cls.cl.admin() as c:
            c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(FENCE_ROLE)))
            c.execute(sql.SQL("GRANT pg_read_all_stats TO {}").format(sql.Identifier(FENCE_ROLE)))

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
            c.execute(sql.SQL("DROP ROLE IF EXISTS {}").format(sql.Identifier(FENCE_ROLE)))
        OBS["ledger_steps"] = [(r.get("rule"), r["step"]) for r in Operator(cls.cl, cls.ledger).ledger_entries()]
        evidence("wr7_a1r2_validation.json", OBS)

    def subject(self):
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        with self.cl.admin() as c:   # the fence role's only signalling authority: membership in this LOGIN
            c.execute(sql.SQL("GRANT {} TO {} WITH INHERIT TRUE").format(sql.Identifier(login),
                                                                         sql.Identifier(FENCE_ROLE)))
        return login, s1, oid

    def release_subject(self, login):
        with self.cl.admin() as c:
            c.execute(sql.SQL("REVOKE {} FROM {}").format(sql.Identifier(login), sql.Identifier(FENCE_ROLE)))
            c.execute("SELECT pg_terminate_backend(pid, 1000) FROM pg_stat_activity WHERE usename=%s", (login,))

    def hidden(self, fence, login, s1, delay_s, hold_after_tn_s=3.0):
        lock = DbLock(self.cl)
        h = HiddenClient(self.cl, login, s1, delay_s)
        h.start()
        wait_for_lock_waiter(self.cl)
        st = fence.anchor(login, "R1")
        timer = threading.Timer(hold_after_tn_s, lock.release)
        timer.start()
        return st, h, lock, timer

    # -- case 1 ---------------------------------------------------------------------------------------------
    def test_1_hidden_backend_drained_and_terminated(self):
        login, s1, oid = self.subject()
        op = Operator(self.cl, self.ledger)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        fence = OrderedFence(op, fence_role=FENCE_ROLE, budget_s=40)
        st, h, lock, timer = self.hidden(fence, login, s1, 8)
        try:
            s2, _ = new_secret()
            op.rotate_secret(login, s2, 2)
            checks = fence.fence(st)
            res = op.reenable(login, s2, s1, 2)
        finally:
            timer.join()
            lock.release()
        h.join(40)
        rec = {"startup_set_size": len(st.members), "checks": checks, "r8_probe": res["probe"],
               "hidden_client": {k: v for k, v in h.result.items() if k != "pid"},
               "old_generation_backend_after_R8": h.query_after()}
        h.close()
        self.release_subject(login)
        OBS["1_hidden_backend"] = rec
        self.assertGreaterEqual(len(st.members), 1)
        self.assertTrue(any(c["counted"] and c["pending"] for c in checks), rec)     # waited past t_N + V_N
        self.assertGreaterEqual(sum(c["terminated"] for c in checks), 1, rec)
        self.assertEqual(checks[-1]["member_status"].count("pending"), 0, rec)
        self.assertTrue(rec["old_generation_backend_after_R8"].startswith("refused") or "error" in rec["hidden_client"])

    # -- case 2 ---------------------------------------------------------------------------------------------
    def test_2_budget_not_drained_fails_closed(self):
        login, s1, oid = self.subject()
        op = Operator(self.cl, self.ledger)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        fence = OrderedFence(op, fence_role=FENCE_ROLE, budget_s=6)
        st, h, lock, timer = self.hidden(fence, login, s1, 20)
        t0 = time.monotonic()
        try:
            with self.assertRaises(FenceUnestablished) as cm:
                fence.fence(st)
            elapsed = time.monotonic() - t0
            op.quarantine(login)
        finally:
            timer.join()
            lock.release()
        steps = [r["step"] for r in op.ledger_entries(login)]
        h.join(40)
        rec = {"reason": str(cm.exception), "elapsed_s": round(elapsed, 2), "ledger_steps": steps,
               "nologin": op.is_nologin(login)}
        h.close()
        self.release_subject(login)
        OBS["2_budget"] = rec
        self.assertEqual(str(cm.exception), "startup set not drained")
        self.assertTrue(rec["nologin"])
        self.assertEqual(steps[-2:], ["R7_unestablished", "quarantine"])
        self.assertLessEqual(elapsed, 6 + 1.0, rec)

    # -- case 3 ---------------------------------------------------------------------------------------------
    def test_3_single_observation_bounded(self):
        login, _, oid = self.subject()
        op = Operator(self.cl, self.ledger)
        fence = OrderedFence(op, fence_role=FENCE_ROLE, budget_s=1.5)
        st = fence.anchor(login, "R1")
        fence.fault = "observation_stall"
        t0 = time.monotonic()
        with self.assertRaises(FenceUnestablished) as cm:
            fence.fence(st)
        elapsed = time.monotonic() - t0
        self.release_subject(login)
        OBS["3_observation_bound"] = {"reason": str(cm.exception).split(":")[0], "elapsed_s": round(elapsed, 3)}
        self.assertTrue(str(cm.exception).startswith("observation failed or exceeded its bound"))
        self.assertLessEqual(elapsed, 1.5 + 0.5)

    # -- case 4 ---------------------------------------------------------------------------------------------
    def test_4_scoped_signal_never_crosses_subject(self):
        a, sa, oid_a = self.subject()
        b = unique_login()
        sb, oid_b, _ = self.cl.provision(b)                           # NOT granted to the fence role
        ca, cb = self.cl.connect_as(a, sa), self.cl.connect_as(b, sb)
        pid_a, pid_b = ca.info.backend_pid, cb.info.backend_pid
        fence = OrderedFence(Operator(self.cl, self.ledger), fence_role=FENCE_ROLE, budget_s=10)
        fence._end = time.monotonic() + 10
        o = fence.observe()
        rec = {}
        try:
            fence.terminate(pid_b, o.activity[pid_b][0], o.activity[pid_b][1])
            rec["other_subject"] = "terminated"
        except psycopg.Error as exc:
            rec["other_subject"] = "refused:" + (exc.sqlstate or type(exc).__name__)
        rec["other_subject_alive"] = cb.execute("SELECT 1").fetchone()[0] == 1
        rec["stale_identity"] = fence.terminate(pid_a, o.activity[pid_a][0], "2000-01-01 00:00:00+00")
        rec["own_subject"] = fence.terminate(pid_a, o.activity[pid_a][0], o.activity[pid_a][1])
        time.sleep(0.3)
        try:
            ca.execute("SELECT 1")
            rec["own_subject_alive"] = True
        except psycopg.Error:
            rec["own_subject_alive"] = False
        cb.close()
        ca.close()
        self.release_subject(a)
        self.cl.drop_login(b)
        OBS["4_scoped_signal"] = rec
        self.assertTrue(rec["other_subject"].startswith("refused"), rec)
        self.assertTrue(rec["other_subject_alive"], rec)
        self.assertFalse(rec["stale_identity"], rec)                   # identity mismatch: nothing signalled
        self.assertTrue(rec["own_subject"], rec)
        self.assertFalse(rec["own_subject_alive"], rec)


if __name__ == "__main__":
    unittest.main()
