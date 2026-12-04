"""U03-T08, T45 (with IV-1) and the I-ROT rows of T47 that need the server: the §5A activation and rotation
procedure, simulated by the test operator in the disposable PostgreSQL 16.16 (never a live server; no live
rotation is authorized or executed). S2 direction D3: W-R7 with the configuration-stability bound
B = max(t_N + V_N, L + V_max) (see support/operator.py).

Run order matters: setUpClass sets authentication_timeout = 2 s, then waits until the server time is past
L + V_max (the last configuration load plus the server-reported maximum, 600 s), so that the bound reduces to
t_N + V_N for the procedural tests. The two tests that reload the configuration on purpose run last (test_y,
test_z) because a reload moves L and re-opens the 600 s window, which is exactly what they demonstrate."""
from __future__ import annotations

import datetime
import os
import tempfile
import time
import unittest

import psycopg
from psycopg import sql

from service.principal.session import new_secret
from service.tests.support.dbharness import APP_DB, HOST, Cluster, evidence, requires_db, unique_login
from service.tests.support.operator import Anchor, FenceUnestablished, Operator, RotationRefused, counted
from service.tests.support.pgwire import Wire, WireError

OBS: dict = {}
TS = datetime.datetime(2026, 12, 5, tzinfo=datetime.timezone.utc)


def set_timeout(cl, seconds: int) -> None:
    with cl.admin() as c:
        c.execute(sql.SQL("ALTER SYSTEM SET authentication_timeout = {}").format(sql.Literal(f"{seconds}s")))
        c.execute("SELECT pg_reload_conf()")
    for _ in range(100):
        with cl.admin() as c:
            if c.execute("SHOW authentication_timeout").fetchone()[0] == f"{seconds}s":
                return
        time.sleep(0.05)
    raise RuntimeError("reload not observed")


class RR_Boundary(unittest.TestCase):
    """R-r / W-R7 (iii) and (iv) with the D3 bound, deterministic (no server)."""

    @staticmethod
    def complete_after(check_times, bound):
        consecutive = 0
        for i, t in enumerate(check_times):
            consecutive = consecutive + 1 if counted(t, bound) else 0
            if consecutive == 2:
                return i
        return None

    def test_Rr_three_anchor_kinds(self):
        ms = datetime.timedelta(milliseconds=1)
        for kind in ("creation", "R1", "R8_return"):
            with self.subTest(kind=kind):
                t_n = TS + datetime.timedelta(seconds=7)
                bound = max(t_n + datetime.timedelta(seconds=2), TS + datetime.timedelta(seconds=600))
                self.assertEqual(bound, TS + datetime.timedelta(seconds=600))       # L + V_max dominates here
                checks = [bound, bound + ms, bound + 2 * ms]
                if kind == "R8_return":
                    checks.insert(0, TS + datetime.timedelta(seconds=2) + ms)      # timed from the original R1 (a)
                self.assertFalse(counted(bound, bound))                             # exactly B: not counted
                self.assertEqual(self.complete_after(checks, bound), len(checks) - 1)
                old_rule = t_n + datetime.timedelta(seconds=2)                      # t_N + V_N alone
                self.assertTrue(counted(old_rule + ms, old_rule) and not counted(old_rule + ms, bound))


@requires_db
class T45_Procedure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-ledger-")
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, 2)
        with cls.cl.admin() as c:
            now, load, max_val, unit = c.execute(
                "SELECT clock_timestamp(), pg_conf_load_time(), max_val, unit FROM pg_settings"
                " WHERE name='authentication_timeout'").fetchone()
        wait = (load + datetime.timedelta(seconds=int(max_val) + 1) - now).total_seconds()
        OBS["setup"] = {"v_max_s": int(max_val), "unit": unit, "waited_for_L_plus_vmax_s": round(max(wait, 0), 1)}
        if wait > 0:
            time.sleep(wait)

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        OBS["ledger_steps"] = [r["step"] for r in Operator(cls.cl, cls.ledger).ledger_entries()]
        evidence("t45_rotation_observations.json", OBS)

    def op(self, **kw) -> Operator:
        return Operator(self.cl, self.ledger, **kw)

    def backends(self, login):
        with self.cl.admin() as c:
            return [r[0] for r in c.execute("SELECT pid FROM pg_stat_activity WHERE usename=%s", (login,))]

    # -- initial activation (anchor = creation) -------------------------------------------------------------
    def test_a_initial_activation(self):
        op = self.op()
        login = unique_login()
        secret, oid, _ = self.cl.provision(login, activate=False)             # created NOLOGIN
        a = op.anchor(login, "creation")
        self.assertEqual(a.v_max_s, 600)                                         # server-reported maximum
        self.assertEqual(a.bound, a.t_n + datetime.timedelta(seconds=2))         # L + V_max already passed
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        checks = op.fence(login, a)
        self.assertFalse(checks[0]["counted"])
        self.assertTrue(all(c["t_minus_tN_s"] > 2 for c in checks if c["counted"]))
        res = op.reenable(login, secret, None, 1)
        self.assertEqual(res["probe"], {"old": "no earlier secret", "new": "accepted"})
        OBS["a_initial"] = {"anchor": a.public(), "checks": checks}
        with self.assertRaises(RotationRefused):                                 # re-enable without rotation
            op.set_login(login, False)
            op.rotate_secret(login, new_secret()[0], 1)

    # -- T08 / R-e / R-l: rotation with a backend that survives R1 ------------------------------------------
    def test_b_rotation_fence_terminates_survivor(self):
        op = self.op()
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        held = self.cl.connect_as(login, s1)                                     # authenticated before R1
        a = op.nologin(login, "R1")
        self.assertEqual(held.execute("SELECT 1").fetchone()[0], 1)             # PostgreSQL still serves it
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        checks = op.fence(login, a)
        self.assertGreaterEqual(sum(c["terminated"] for c in checks), 1)
        res = op.reenable(login, s2, s1, 2)
        self.assertEqual(res["probe"], {"old": "refused", "new": "accepted"})
        with self.assertRaises(psycopg.Error):
            held.execute("SELECT 1")
        held.close()
        OBS["b_rotation"] = {"anchor": a.public(), "checks": checks}

    # -- R-k: ambiguous R8 probe ------------------------------------------------------------------------------
    def test_c_ambiguous_R8_returns_to_nologin(self):
        op = self.op()
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        a = op.nologin(login, "R1")
        op.fence(login, a)
        with self.assertRaises(RotationRefused):
            op.reenable(login, s1, s1, 2)                                        # old secret still accepted
        self.assertTrue(op.is_nologin(login))

    # -- R-o: interrupted R8; a slow authentication with the new secret began after R8 (a) ------------------
    def test_d_interrupted_R8_repeated_fence(self):
        op = self.op()
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        a1 = op.nologin(login, "R1")
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        op.fence(login, a1)
        op.reenable(login, s2, s1, 2, interrupt=True)                           # R8 (a) then interrupted
        w = Wire(self.cl.addr, 5432, HOST, self.cl.ca)
        try:
            w.start(login, APP_DB)                                               # slow auth with the new secret
            a2 = op.nologin(login, "R8_return")                                  # the R8 rule: NOLOGIN at once
            self.assertGreater(a2.t_n, a1.t_n)                                   # the later return replaces t_N
            checks = op.fence(login, a2)
            try:
                w.finish(s2)
                outcome = "established"
            except (WireError, OSError) as exc:
                outcome = f"refused:{getattr(exc, 'sqlstate', 'closed')}"
        finally:
            w.close()
        self.assertNotEqual(outcome, "established")
        s3, _ = new_secret()
        op.rotate_secret(login, s3, 3)                                           # R5 with a new generation
        a3 = op.nologin(login, "R1")
        op.fence(login, a3)
        res = op.reenable(login, s3, s2, 3)
        self.assertEqual(res["probe"], {"old": "refused", "new": "accepted"})
        OBS["d_interrupted_R8"] = {"anchor_R1": a1.public(), "anchor_R8_return": a2.public(),
                                   "slow_auth_outcome": outcome, "checks": checks}

    # -- D3: unverifiable facts keep the binding disabled -----------------------------------------------------
    def test_e_unverifiable_facts_fail_closed(self):
        login = unique_login()
        self.cl.provision(login, activate=False)
        seen = {}
        for fault in ("conf_load_unreadable", "unit_mismatch", "max_unreadable"):
            with self.subTest(fault=fault):
                op = self.op(fault=fault)
                with self.assertRaises(FenceUnestablished) as cm:
                    op.anchor(login, "creation")
                seen[fault] = str(cm.exception)
                self.assertTrue(op.is_nologin(login))
        OBS["e_unverifiable"] = seen

    # -- D3 premise (IV-1 finding): an authentication begun under a larger timeout survives t_N + V_N --------
    def test_y_D3_premise_slow_auth_across_reduction(self):
        """The authentication starts while authentication_timeout = 30 s, the value is then reduced to 2 s
        (reload), then R1 and R5. The rule t_N + V_N alone lets R7 complete after ~2 s and R8 re-enable while
        the authentication is still in flight; the D3 bound does not: B = L + 600 s lies beyond the wait budget,
        so the fence is not established and the binding stays disabled."""
        out = {}
        for mode in ("value_at_tN_only", "d3_bound"):
            login = unique_login()
            s1, oid, _ = self.cl.provision(login)
            op = self.op(max_wait_s=20)
            op.ledger(step="initial", login=login, generation=1, role_oid=oid)
            set_timeout(self.cl, 30)
            w = Wire(self.cl.addr, 5432, HOST, self.cl.ca)
            try:
                w.start(login, APP_DB)                                           # old secret's verifier fetched
                set_timeout(self.cl, 2)                                          # reduced while in flight
                a = op.nologin(login, "R1")
                s2, _ = new_secret()
                op.rotate_secret(login, s2, 2)
                rec = {"anchor": a.public(), "visible_in_pg_stat_activity": bool(self.backends(login))}
                if mode == "value_at_tN_only":
                    naive = Anchor(login, "R1", a.t_n, a.v_n_s, a.l_load, a.v_max_s,
                                   a.t_n + datetime.timedelta(seconds=a.v_n_s))
                    op.max_wait_s = 600
                    try:
                        rec["fence"] = "complete after %d checks" % len(op.fence(login, naive))
                    except FenceUnestablished as exc:                            # e.g. a reload seen in-window
                        rec["fence"] = f"unestablished: {exc}"
                    if rec["fence"].startswith("complete"):
                        op.set_login(login, True)                                # R8 (a) on the naive rule
                else:
                    with self.assertRaises(FenceUnestablished):
                        op.fence(login, a)
                    op.quarantine(login)
                    rec["fence"] = "unestablished (bound beyond budget); quarantined"
                try:
                    w.finish(s1)                                                 # the OLD secret
                    rec["old_secret_auth"] = "established"
                except (WireError, OSError) as exc:
                    rec["old_secret_auth"] = f"refused:{getattr(exc, 'sqlstate', 'closed')}"
            finally:
                w.close()
            rec["nologin_after"] = op.is_nologin(login)
            out[mode] = rec
        OBS["y_d3_premise"] = out
        self.assertTrue(out["d3_bound"]["nologin_after"])
        self.assertNotEqual(out["d3_bound"]["old_secret_auth"], "established")
        set_timeout(self.cl, 2)

    # -- D3: a reload during the window restarts the count and extends the bound --------------------------------
    def test_z_D3_reload_during_window(self):
        op = self.op(max_wait_s=20)
        login = unique_login()
        _, oid, _ = self.cl.provision(login, activate=False)
        a = op.anchor(login, "creation")
        set_timeout(self.cl, 2)                                                  # a reload (same value) in-window
        with self.assertRaises(FenceUnestablished):
            op.fence(login, a)
        op.quarantine(login)
        self.assertTrue(op.is_nologin(login))
        self.assertTrue(a.history)
        steps = [r["step"] for r in op.ledger_entries(login)]
        self.assertIn("R7_reload_restart", steps)
        self.assertEqual(steps[-2:], ["R7_unestablished", "quarantine"])
        self.assertLess(steps.index("R7_reload_restart"), steps.index("R7_unestablished"))
        OBS["z_reload_in_window"] = {"anchor": a.public(), "ledger_steps": steps}


if __name__ == "__main__":
    unittest.main()
