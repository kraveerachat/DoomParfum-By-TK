"""EXPERIMENTAL, NOT EFFECTIVE (IMP-APP-01 S5, Lane B): the A1-2 counterexample against rule ``a1r2`` and the
retirement-anchored rule ``a1r3`` (support/fence_a1r3.py) in the disposable PostgreSQL 16.16 database. NOT
accepted-contract evidence; never mapped to an accepted U03 r7 row; experiments illustrate the source-based
argument of A1 r3 §4 and prove nothing by themselves. No live procedure is run or authorized.

Cases:
1. counterexample (rule a1r2): a startup begins after the a1r2 first observation and before R5, so the server
   reads the EARLIER verifier; it holds its SCRAM exchange open; a1r2 completes; R8 (a) re-enables the LOGIN; the
   startup then completes with the earlier secret. Observed outcome recorded (the defect if it is accepted);
2. the same interleaving under a1r3: the startup is in the startup set (taken after t_V), stays pending, the
   fence does not count, the earlier-secret completion is refused while NOLOGIN, the member exits, and only then
   R7 completes and R8 follows;
3. retirement probe semantics: before R5 the earlier secret passes the password exchange (refused by NOLOGIN,
   28000); after R5 it fails the exchange (28P01) and the current secret is refused by NOLOGIN (28000);
4. authority and state continuity, negative controls: a fence role with pg_signal_backend, with SET on the
   LOGIN, and a LOGIN found able to log in each fail closed; the fence role needs no pg_read_all_stats;
5. identity-free classification controls (no database).
"""
from __future__ import annotations

import os
import tempfile
import threading
import time
import unittest

from psycopg import sql

from service.principal.session import new_secret
from service.tests.support.dbharness import APP_DB, HOST, Cluster, evidence, requires_db, unique_login
from service.tests.support.fence_a1r2 import OrderedFence
from service.tests.support.fence_a1r3 import Member, Observation, RetirementFence, classify
from service.tests.support.operator import FenceUnestablished, Operator
from service.tests.support.pgwire import Wire, WireError
from service.tests.test_db_wr7_amendment import set_timeout

OBS: dict = {}
FENCE_ROLE = "u03_s5_fence_op"
AUTH_TIMEOUT_S = 4
START_OFFSET_S = 2.0    # the earlier-verifier startup begins this long after t_N (after the a1r2 first observation)


class A1r3_Classification(unittest.TestCase):
    """Case 5: no database needed."""
    LOGIN = 5001

    def test_identity_free_classification(self):
        m = Member(100, "3/7")
        cases = {
            "still_in_startup": (Observation(None, frozenset({(100, "3/7")}), {}), "pending"),
            "reported_as_login": (Observation(None, frozenset(), {100: str(self.LOGIN)}), "login"),
            "reported_other_role": (Observation(None, frozenset(), {100: "6001"}), "other_role"),
            "reported_while_vxid_held": (Observation(None, frozenset({(100, "3/7")}), {100: "6001"}), "other_role"),
            "no_session_user": (Observation(None, frozenset(), {100: ""}), "not_session"),
            "exited": (Observation(None, frozenset(), {}), "exited"),
            "pid_reused_by_other_role": (Observation(None, frozenset(), {100: "6001"}), "other_role"),
            "pid_reused_by_login": (Observation(None, frozenset(), {100: str(self.LOGIN)}), "login"),
            "pid_reused_in_startup": (Observation(None, frozenset({(100, "4/1")}), {}), "exited"),
        }
        got = {k: classify(m, o, self.LOGIN) for k, (o, _) in cases.items()}
        OBS["5_classification"] = got
        self.assertEqual(got, {k: want for k, (_, want) in cases.items()})


@requires_db
class A1r3_Validation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-a1r3-ledger-")
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, AUTH_TIMEOUT_S)
        with cls.cl.admin() as c:                 # NO pg_read_all_stats: pid and usesysid are readable by any role
            c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(FENCE_ROLE)))

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
            c.execute(sql.SQL("DROP ROLE IF EXISTS {}").format(sql.Identifier(FENCE_ROLE)))
        OBS["ledger_steps"] = [(r.get("rule"), r["step"]) for r in Operator(cls.cl, cls.ledger).ledger_entries()]
        evidence("wr7_a1r3_validation.json", OBS)

    def subject(self):
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        with self.cl.admin() as c:   # the fence role's only signalling authority: membership in this LOGIN
            c.execute(sql.SQL("GRANT {} TO {} WITH INHERIT TRUE, SET FALSE").format(
                sql.Identifier(login), sql.Identifier(FENCE_ROLE)))
        self.addCleanup(self.release_subject, login)
        return login, s1, oid

    def release_subject(self, login):
        with self.cl.admin() as c:
            c.execute(sql.SQL("REVOKE {} FROM {}").format(sql.Identifier(login), sql.Identifier(FENCE_ROLE)))
        self.cl.drop_login(login)

    def held_startup(self, login):
        """A startup that has read the verifier current NOW and holds its SCRAM exchange open."""
        w = Wire(self.cl.addr, 5432, HOST, self.cl.ca, timeout=AUTH_TIMEOUT_S + 10)
        w.start(login, APP_DB)                        # server: get_role_password() done, AuthenticationSASL sent
        return w

    @staticmethod
    def complete(w, secret) -> dict:
        try:
            w.finish(secret)
        except WireError as exc:
            return {"outcome": "refused", "sqlstate": exc.sqlstate}
        except OSError as exc:
            return {"outcome": "closed", "error": type(exc).__name__}
        try:
            return {"outcome": "session", "session_user": w.query_one("SELECT session_user")}
        finally:
            w.close()

    # -- case 1 ---------------------------------------------------------------------------------------------
    def test_1_counterexample_against_a1r2(self):
        login, s1, oid = self.subject()
        op = Operator(self.cl, self.ledger)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        f2 = OrderedFence(op, fence_role=FENCE_ROLE, budget_s=30)
        with self.cl.admin() as c:                    # a1r2 needs pg_read_all_stats for backend_start
            c.execute(sql.SQL("GRANT pg_read_all_stats TO {}").format(sql.Identifier(FENCE_ROLE)))
        try:
            st = f2.anchor(login, "R1")               # NOLOGIN, t_N, first observation (S_N fixed here)
            t0 = time.monotonic()
            time.sleep(START_OFFSET_S)
            w = self.held_startup(login)              # reads the EARLIER verifier (R5 not yet done)
            s2, _ = new_secret()
            op.rotate_secret(login, s2, 2)            # R5
            checks = f2.fence(st)                     # a1r2 completes: the startup is not in S_N
            r8 = op.reenable(login, s2, s1, 2)        # R8 (a), (b)
            r8_at = round(time.monotonic() - t0, 3)
            got = self.complete(w, s1)                # the startup completes with the EARLIER secret
            done_at = round(time.monotonic() - t0, 3)
        finally:
            with self.cl.admin() as c:
                c.execute(sql.SQL("REVOKE pg_read_all_stats FROM {}").format(sql.Identifier(FENCE_ROLE)))
        rec = {"startup_set_size": len(st.members), "a1r2_checks": len(checks), "r8_probe": r8["probe"],
               "r8_after_s": r8_at, "earlier_secret_completion": got, "completed_after_s": done_at,
               "auth_timeout_s": AUTH_TIMEOUT_S, "start_offset_s": START_OFFSET_S}
        OBS["1_counterexample_a1r2"] = rec
        # The defect: an earlier-generation authentication establishes a session as the LOGIN after R8.
        self.assertEqual(rec["earlier_secret_completion"], {"outcome": "session", "session_user": login}, rec)

    # -- case 2 ---------------------------------------------------------------------------------------------
    def test_2_same_interleaving_under_a1r3(self):
        login, s1, oid = self.subject()
        op = Operator(self.cl, self.ledger)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        f3 = RetirementFence(op, fence_role=FENCE_ROLE, budget_s=30)
        st = f3.nologin(login)                        # R1 (a): t_N
        t0 = time.monotonic()
        time.sleep(START_OFFSET_S)
        w = self.held_startup(login)                  # reads the EARLIER verifier
        s2, _ = new_secret()
        f3.retire(st, s2, 2, s1)                      # R5, t_V, retirement evidence
        f3.anchor(st)                                 # S_N after t_V: the held startup is a member
        result: dict = {}

        def run_fence():
            try:
                result["checks"] = f3.fence(st, old_secret=s1, new_secret=s2)
            except FenceUnestablished as exc:
                result["error"] = str(exc)
            result["fence_done_s"] = round(time.monotonic() - t0, 3)
        th = threading.Thread(target=run_fence)
        th.start()
        # when a1r2 would already have completed (case 1: about t_N + V + 0.7 s), well before the held startup's
        # own authentication timer (about t_N + START_OFFSET_S + V)
        time.sleep(max(0.0, t0 + AUTH_TIMEOUT_S + 0.8 - time.monotonic()))
        attempt_at = round(time.monotonic() - t0, 3)
        fence_running = th.is_alive()
        got = self.complete(w, s1)
        th.join(40)
        r8 = op.reenable(login, s2, s1, 2) if "checks" in result else None
        checks = result.get("checks", [])
        rec = {"startup_set_size": len(st.members), "member_status": [m.status for m in st.members],
               "fence_running_at_attempt": fence_running, "attempt_after_s": attempt_at,
               "earlier_secret_completion": got, "fence": {k: v for k, v in result.items() if k != "checks"},
               "checks": checks, "probes": st.probes, "r8_probe": r8 and r8["probe"]}
        OBS["2_a1r3_same_interleaving"] = rec
        self.assertGreaterEqual(len(st.members), 1, rec)
        self.assertTrue(fence_running, rec)                                      # not complete while pending
        self.assertTrue(any(c["conjunct"] and c["unresolved"] for c in checks), rec)   # a1r2 would have counted
        self.assertEqual(got, {"outcome": "refused", "sqlstate": "28000"}, rec)  # NOLOGIN still in force
        self.assertIn("exited", rec["member_status"], rec)
        self.assertNotIn("error", result, rec)
        self.assertEqual(r8["probe"], {"old": "refused", "new": "accepted"}, rec)
        self.assertEqual([p["old"] for p in st.probes], ["refused_password", "refused_password"], rec)

    # -- case 3 ---------------------------------------------------------------------------------------------
    def test_3_retirement_probe_semantics(self):
        login, s1, _ = self.subject()
        op = Operator(self.cl, self.ledger)
        f3 = RetirementFence(op, fence_role=FENCE_ROLE, budget_s=20)
        st = f3.nologin(login)
        before = f3.probe(login, s1)                  # verifier still current: passes SCRAM, refused by NOLOGIN
        s2, _ = new_secret()
        f3.retire(st, s2, 2, s1)
        rec = {"earlier_before_R5": before, "after_R5": st.probes[-1]}
        OBS["3_retirement_probes"] = rec
        self.assertEqual(before, "refused_nologin", rec)
        self.assertEqual((rec["after_R5"]["old"], rec["after_R5"]["new"]), ("refused_password", "refused_nologin"))

    # -- case 4 ---------------------------------------------------------------------------------------------
    def test_4_authority_and_state_continuity_fail_closed(self):
        login, s1, oid = self.subject()
        other = unique_login()
        so, _, _ = self.cl.provision(other)
        self.addCleanup(self.cl.drop_login, other)
        co = self.cl.connect_as(other, so)            # another subject's live backend
        self.addCleanup(co.close)
        op = Operator(self.cl, self.ledger)
        f3 = RetirementFence(op, fence_role=FENCE_ROLE, budget_s=20)
        st = f3.nologin(login)
        s2, _ = new_secret()
        f3.retire(st, s2, 2, s1)
        o = f3.observe(st)                            # baseline: allowed, without pg_read_all_stats
        rec = {"other_row_visible": o.activity.get(co.info.backend_pid),
               "other_classified": classify(Member(co.info.backend_pid, "x/y"), o, oid)}
        controls = {
            "pg_signal_backend": ("GRANT pg_signal_backend TO {f}", "REVOKE pg_signal_backend FROM {f}"),
            "set_option": ("GRANT {l} TO {f} WITH SET TRUE", "GRANT {l} TO {f} WITH SET FALSE"),
            "login_enabled": ("ALTER ROLE {l} LOGIN", "ALTER ROLE {l} NOLOGIN"),
        }
        for name, (do, undo) in controls.items():
            with self.cl.admin() as c:
                c.execute(sql.SQL(do).format(f=sql.Identifier(FENCE_ROLE), l=sql.Identifier(login)))
            try:
                f3.observe(st)
                rec[name] = "accepted"
            except FenceUnestablished as exc:
                rec[name] = "fail_closed:" + str(exc)
            finally:
                with self.cl.admin() as c:
                    c.execute(sql.SQL(undo).format(f=sql.Identifier(FENCE_ROLE), l=sql.Identifier(login)))
        try:
            f3.terminate(co.info.backend_pid, rec["other_row_visible"])
            rec["signal_other"] = "sent"
        except Exception as exc:  # noqa: BLE001
            rec["signal_other"] = "refused:" + (getattr(exc, "sqlstate", None) or type(exc).__name__)
        rec["other_alive"] = co.execute("SELECT 1").fetchone()[0] == 1
        OBS["4_continuity"] = rec
        self.assertTrue(rec["other_row_visible"], rec)                      # usesysid readable, no extra role
        self.assertEqual(rec["other_classified"], "other_role", rec)
        self.assertEqual(rec["pg_signal_backend"], "fail_closed:observer or signal authority not as required")
        self.assertEqual(rec["set_option"], "fail_closed:observer or signal authority not as required")
        self.assertEqual(rec["login_enabled"], "fail_closed:LOGIN able to log in during the window")
        self.assertTrue(rec["signal_other"].startswith("refused"), rec)
        self.assertTrue(rec["other_alive"], rec)


if __name__ == "__main__":
    unittest.main()
