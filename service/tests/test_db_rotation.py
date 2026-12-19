"""U03-T45 (with IV-1) and the I-ROT rows of T47 that need the server: the §5A activation and rotation
procedure, simulated by the test operator in the disposable PostgreSQL 16.16 (never a live server; no live
rotation is authorized or executed).

ACCEPTED CONTRACT ONLY: every test here runs the operator under rule ``r7``, U03 r7 §5A W-R7 as written
(B = t_N + V_N, strict boundary, two consecutive counted zero checks). The S2 alternative bound (``d3_s2``) and
the proposed Amendment A1 drain predicate (``a1``) are EXPERIMENTAL and live only in test_db_wr7_amendment.py,
which also holds the S3 counter-evidence that no `authentication_timeout`-only bound is complete in PostgreSQL
16.16. A pass here shows that the implementation follows the accepted procedure; it does not show that the
accepted W-R7 bound is sufficient (it is not: see that module and the D3 disposition)."""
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
from service.tests.support.operator import FenceUnestablished, Operator, RotationRefused, counted
from service.tests.support.pgwire import Wire, WireError, scram_verifier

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
    """R-r / W-R7 (iii) and (iv) under the accepted bound B = t_N + V_N, deterministic (no server)."""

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
        v_n = datetime.timedelta(seconds=2)
        r1_original = TS
        for kind in ("creation", "R1", "R8_return"):
            with self.subTest(kind=kind):
                t_n = TS + datetime.timedelta(seconds=7)
                bound = t_n + v_n
                checks = [bound, bound + ms, bound + 2 * ms]                       # exactly B, + 1 ms, + 2 ms
                if kind == "R8_return":
                    checks.insert(0, r1_original + v_n + ms)                       # timed from the original R1 (a)
                self.assertFalse(counted(bound, bound))                             # exactly B: not counted
                self.assertTrue(counted(bound + ms, bound))
                self.assertEqual(self.complete_after(checks, bound), len(checks) - 1)
                if kind == "R8_return":
                    self.assertFalse(counted(checks[0], bound))                     # the original anchor is void


@requires_db
class T45_Procedure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-ledger-")
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, 2)

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        OBS["ledger_steps"] = [r["step"] for r in Operator(cls.cl, cls.ledger).ledger_entries()]
        evidence("t45_rotation_observations.json", OBS)

    def op(self, **kw) -> Operator:
        return Operator(self.cl, self.ledger, rule="r7", **kw)

    def rotated(self):
        """A provisioned, initially activated LOGIN under the accepted procedure."""
        op = self.op()
        login = unique_login()
        secret, oid, _ = self.cl.provision(login)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        return op, login, secret, oid

    # -- initial activation (anchor = creation); a re-enable without rotation ------------------------------
    def test_a_initial_activation(self):
        op = self.op()
        login = unique_login()
        secret, oid, _ = self.cl.provision(login, activate=False)             # created NOLOGIN
        a = op.anchor(login, "creation")
        self.assertEqual(a.rule, "r7")
        self.assertEqual(a.bound, a.t_n + datetime.timedelta(seconds=2))         # B = t_N + V_N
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

    # -- T08 (b), (c) / R-e / R-l: rotation with a backend that survives R1 ----------------------------------
    def test_b_rotation_fence_terminates_survivor(self):
        op, login, s1, _ = self.rotated()
        held = self.cl.connect_as(login, s1)                                     # authenticated before R1
        a = op.nologin(login, "R1")
        with self.assertRaises(psycopg.Error):                                   # R-a / T08 (b): NOLOGIN refuses
            self.cl.connect_as(login, s1)
        self.assertEqual(held.execute("SELECT 1").fetchone()[0], 1)             # PostgreSQL still serves it
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        self.assertEqual(held.execute("SELECT 1").fetchone()[0], 1)             # still served after R5
        checks = op.fence(login, a)
        self.assertGreaterEqual(sum(c["terminated"] for c in checks), 1)
        res = op.reenable(login, s2, s1, 2)
        self.assertEqual(res["probe"], {"old": "refused", "new": "accepted"})  # T08 (b) after R8: the password
        with self.assertRaises(psycopg.Error):
            held.execute("SELECT 1")
        held.close()
        OBS["b_rotation"] = {"anchor": a.public(), "checks": checks}

    # -- R-k: ambiguous R8 probe -----------------------------------------------------------------------------
    def test_c_ambiguous_R8_returns_to_nologin(self):
        op, login, s1, _ = self.rotated()
        a = op.nologin(login, "R1")
        op.fence(login, a)
        with self.assertRaises(RotationRefused):
            op.reenable(login, s1, s1, 2)                                        # old secret still accepted
        self.assertTrue(op.is_nologin(login))
        self.assertEqual(op.ledger_entries(login)[-1]["step"], "R8_ambiguous")

    # -- R-o: interrupted R8; a slow authentication with the new secret began after R8 (a) ------------------
    def test_d_interrupted_R8_repeated_fence(self):
        op, login, s1, _ = self.rotated()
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

    # -- the facts r7 needs (V_N in whole seconds) unverifiable → not established ---------------------------
    def test_e_unverifiable_facts_fail_closed(self):
        login = unique_login()
        self.cl.provision(login, activate=False)
        seen = {}
        for fault in ("setting_unreadable", "unit_mismatch"):
            with self.subTest(fault=fault):
                op = self.op(fault=fault)
                with self.assertRaises(FenceUnestablished) as cm:
                    op.anchor(login, "creation")
                seen[fault] = str(cm.exception)
                self.assertTrue(op.is_nologin(login))
        OBS["e_unverifiable"] = seen

    # -- currency fence item 1: binding-version, scope or evidence change without R5 -------------------------
    def test_f_version_change_without_R5_refused(self):
        op, login, _, _ = self.rotated()
        op.record_version(login, 1, 1, "d" * 64, "ledger:initial")
        op.record_version(login, 1, 1, "d" * 64, "ledger:initial")              # the same triple: idempotent
        for name, triple in {"binding_version": (2, "d" * 64, "ledger:initial"),
                             "scope_digest": (1, "e" * 64, "ledger:initial"),
                             "evidence": (1, "d" * 64, "ledger:other")}.items():
            with self.subTest(change=name):
                with self.assertRaises(RotationRefused):
                    op.record_version(login, 1, *triple)
        with self.assertRaises(RotationRefused):                                 # a generation no R5 issued
            op.record_version(login, 2, 2, "d" * 64, "ledger:r5")
        op.set_login(login, False)
        op.rotate_secret(login, new_secret()[0], 2)                              # R5 issues generation 2
        op.record_version(login, 2, 2, "d" * 64, "ledger:r5")                    # now accepted
        OBS["f_version"] = [r["step"] for r in op.ledger_entries(login)]

    # -- E18: the R8 bound exceeded → NOLOGIN at once ---------------------------------------------------------
    def test_g_R8_bound_exceeded(self):
        op, login, s1, _ = self.rotated()
        a = op.nologin(login, "R1")
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        op.fence(login, a)
        slow = self.op(fault="slow_r8", r8_bound_s=1.0)
        with self.assertRaises(RotationRefused):
            slow.reenable(login, s2, s1, 2)
        self.assertTrue(op.is_nologin(login))
        self.assertEqual(op.ledger_entries(login)[-1]["step"], "R8_bound_exceeded")
        self.assertNotIn("R8", [r["step"] for r in op.ledger_entries(login)])  # no completed R8 recorded

    # -- R-j: database state restored together with the mount → quarantine -----------------------------------
    def test_h_restore_quarantine(self):
        op, login, s1, _ = self.rotated()
        op2, login2, _, _ = self.rotated()
        a = op.nologin(login, "R1")
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        op.fence(login, a)
        op.reenable(login, s2, s1, 2)
        # Restore an earlier coherent state (database password of generation 1, mount of generation 1).
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login), sql.Literal(scram_verifier(s1))))
        op.restore_quarantine([login, login2])                                   # before any application connection
        self.assertTrue(op.is_nologin(login) and op.is_nologin(login2))
        with self.assertRaises(psycopg.Error):
            self.cl.connect_as(login, s1)                                        # the restored secret is not usable
        for gen in (1, 2):                                                       # not above the ledger's highest
            with self.subTest(generation=gen):
                with self.assertRaises(RotationRefused):
                    op.rotate_secret(login, new_secret()[0], gen)
        s3, _ = new_secret()
        a3 = op.nologin(login, "R1")
        op.rotate_secret(login, s3, 3)
        op.fence(login, a3)
        self.assertEqual(op.reenable(login, s3, s1, 3)["probe"], {"old": "refused", "new": "accepted"})
        OBS["h_restore"] = [r["step"] for r in op.ledger_entries(login)]

    # -- R-o variant: an interrupted INITIAL R8 ---------------------------------------------------------------
    def test_i_interrupted_initial_R8(self):
        op = self.op()
        login = unique_login()
        s1, oid, _ = self.cl.provision(login, activate=False)
        a = op.anchor(login, "creation")
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        op.fence(login, a)
        op.reenable(login, s1, None, 1, interrupt=True)                          # R8 (a) then interrupted
        w = Wire(self.cl.addr, 5432, HOST, self.cl.ca)
        try:
            w.start(login, APP_DB)                                               # slow auth began after R8 (a)
            a2 = op.nologin(login, "R8_return")
            self.assertGreater(a2.t_n, a.t_n)
            op.fence(login, a2)                                                  # repeated R7 from the return
            try:
                w.finish(s1)
                outcome = "established"
            except (WireError, OSError) as exc:
                outcome = f"refused:{getattr(exc, 'sqlstate', 'closed')}"
        finally:
            w.close()
        self.assertNotEqual(outcome, "established")
        with self.assertRaises(RotationRefused):
            op.rotate_secret(login, new_secret()[0], 1)                          # the same generation: refused
        s2, _ = new_secret()
        op.rotate_secret(login, s2, 2)
        a3 = op.nologin(login, "R1")
        op.fence(login, a3)
        self.assertEqual(op.reenable(login, s2, s1, 2)["probe"], {"old": "refused", "new": "accepted"})
        OBS["i_initial_interrupted"] = {"slow_auth_outcome": outcome,
                                        "steps": [r["step"] for r in op.ledger_entries(login)]}


if __name__ == "__main__":
    unittest.main()
