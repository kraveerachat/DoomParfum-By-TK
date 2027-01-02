"""IV-1 (Register r9 §19.2) at its owning test U03-T45, plus the server-side parts of U03-T08 (b), (c).

IV-1 = the PostgreSQL premise of U03 §5A W-R7: (1) an authentication in progress when the LOGIN becomes
NOLOGIN is refused when the session is established; (2) startup visibility: when a backend becomes
attributable to the LOGIN in pg_stat_activity; (3) authentication_timeout ends an in-flight
authentication; (4) which authentication_timeout governs an in-flight authentication when the value is
reloaded meanwhile. Measured on the disposable PostgreSQL 16.16; results are evidence, not live proof
(C-PROV still owns the operator procedure before any live use)."""
from __future__ import annotations

import time
import unittest

import psycopg
from psycopg import sql

from service.principal.session import new_secret
from service.tests.support.dbharness import APP_DB, HOST, Cluster, evidence, requires_db, unique_login
from service.tests.support.pgwire import Wire, WireError, scram_verifier

OBS = {}


def counted(t: float, t_n: float, timeout_s: float) -> bool:
    """W-R7 (iii): a zero-backend check counts only if taken strictly after t_N + authentication_timeout."""
    return t > t_n + timeout_s


@requires_db
class IV1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        evidence("iv1_observations.json", OBS)

    def set_timeout(self, seconds: int) -> None:
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER SYSTEM SET authentication_timeout = {}").format(sql.Literal(f"{seconds}s")))
            c.execute("SELECT pg_reload_conf()")
        for _ in range(50):  # the postmaster has reloaded once a new backend reports the value
            with self.cl.admin() as c:
                if c.execute("SHOW authentication_timeout").fetchone()[0] == f"{seconds}s":
                    return
            time.sleep(0.05)
        self.fail("reload not observed")

    def wire(self) -> Wire:
        return Wire(self.cl.addr, 5432, HOST, self.cl.ca)

    def backends(self, login: str) -> list:
        with self.cl.admin() as c:
            return [r[0] for r in c.execute("SELECT pid FROM pg_stat_activity WHERE usename=%s", (login,))]

    # -- (1) NOLOGIN refuses an in-progress authentication ------------------------------------------------
    def test_1_nologin_refuses_in_progress_authentication(self):
        login = unique_login()
        secret, _, _ = self.cl.provision(login)
        w = self.wire()
        try:
            w.start(login, APP_DB)                       # authentication in progress
            with self.cl.admin() as c:                   # R1 (a)
                c.execute(sql.SQL("ALTER ROLE {} NOLOGIN").format(sql.Identifier(login)))
            with self.assertRaises(WireError) as cm:
                w.finish(secret)                         # the password is right; the LOGIN attribute is checked
            OBS["1_in_progress_after_nologin"] = {"sqlstate": cm.exception.sqlstate, "message": cm.exception.message}
            self.assertEqual(cm.exception.sqlstate, "28000")
        finally:
            w.close()

    # -- (2) startup visibility ---------------------------------------------------------------------------
    def test_2_startup_visibility(self):
        login = unique_login()
        secret, _, _ = self.cl.provision(login)
        w = self.wire()
        try:
            port = w.sock.getsockname()[1]
            w.start(login, APP_DB)
            with self.cl.admin() as c:
                during = c.execute("SELECT usename::text, datname::text, state, backend_type FROM pg_stat_activity"
                                   " WHERE client_port=%s", (port,)).fetchall()
            w.finish(secret)
            with self.cl.admin() as c:
                after = c.execute("SELECT usename::text, datname::text, backend_type FROM pg_stat_activity"
                                  " WHERE client_port=%s", (port,)).fetchall()
            OBS["2_visibility"] = {"during_authentication": during, "after_authentication": after,
                                   "attributable_by_usename_during": any(r[0] == login for r in during)}
            self.assertEqual([r[0] for r in after], [login])  # once established it is found by the usename fence
        finally:
            w.close()

    # -- (3) authentication_timeout ends an in-flight authentication -------------------------------------
    def test_3_timeout_enforced(self):
        login = unique_login()
        self.cl.provision(login)
        self.set_timeout(2)
        w = self.wire()
        try:
            w.start(login, APP_DB)
            t0 = time.monotonic()
            end = w.wait_closed()
            elapsed = time.monotonic() - t0
        finally:
            w.close()
        OBS["3_timeout_2s"] = {"elapsed_s": round(elapsed, 3), "end": end.decode(errors="replace")}
        self.assertTrue(1.5 <= elapsed <= 4.0, elapsed)

    # -- (4) reload during an in-flight authentication --------------------------------------------------
    def test_4_reload_during_in_flight(self):
        login = unique_login()
        self.cl.provision(login)
        result = {}
        for start, reload_to in ((6, 2), (2, 6)):
            self.set_timeout(start)
            w = self.wire()
            try:
                w.start(login, APP_DB)
                t0 = time.monotonic()
                self.set_timeout(reload_to)                # reloaded while the authentication is in flight
                w.wait_closed()
                result[f"start_{start}s_reload_{reload_to}s"] = round(time.monotonic() - t0, 3)
            finally:
                w.close()
        lowered, raised = result["start_6s_reload_2s"], result["start_2s_reload_6s"]
        governs = ("value_in_force_when_the_backend_started" if lowered > 4.0 and raised < 4.0 else
                   "reloaded_value" if lowered < 4.0 and raised > 4.0 else "inconclusive")
        OBS["4_reload_during_in_flight"] = {"elapsed_s": result, "governing_value": governs}
        self.assertNotEqual(governs, "inconclusive")
        self.set_timeout(2)

    # -- (5) W-R7 with the initial-activation anchor (U03-T45 R-r boundary) --------------------------------
    def test_5_wr7_initial_activation(self):
        self.assertFalse(counted(10.0, 8.0, 2.0))      # exactly t_N + timeout: not counted (R-r)
        self.assertTrue(counted(10.000001, 8.0, 2.0))
        self.set_timeout(2)
        login = unique_login()
        secret, _, _ = self.cl.provision(login, activate=False)   # created NOLOGIN: t_N = creation
        t_n = time.monotonic()
        with self.cl.admin() as c:
            timeout_s = int(c.execute("SHOW authentication_timeout").fetchone()[0].rstrip("s"))
        checks, consecutive = [], 0
        while consecutive < 2:
            t = time.monotonic()
            zero = self.backends(login) == []
            ok = counted(t, t_n, timeout_s)
            checks.append({"t_minus_tN_s": round(t - t_n, 3), "zero": zero, "counted": ok})
            consecutive = consecutive + 1 if (ok and zero) else (0 if not zero else consecutive)
            time.sleep(0.5)
        with self.cl.admin() as c:                       # R8 (a)
            c.execute(sql.SQL("ALTER ROLE {} LOGIN").format(sql.Identifier(login)))
        self.cl.connect_as(login, secret).close()        # R8 (b) new-secret probe (no earlier secret exists)
        OBS["5_wr7_initial"] = {"anchor": "creation", "authentication_timeout_s": timeout_s, "checks": checks}
        self.assertFalse(checks[0]["counted"])
        self.assertTrue(all(c["t_minus_tN_s"] > timeout_s for c in checks if c["counted"]))

    # -- (6) T08 (b), (c): rotation against the server -----------------------------------------------------
    def test_6_rotation_server_behaviour(self):
        self.set_timeout(2)
        login = unique_login()
        s1, _, _ = self.cl.provision(login)
        held = self.cl.connect_as(login, s1)             # authenticated before R1, kept open on purpose
        rec = {}
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} NOLOGIN").format(sql.Identifier(login)))           # R1 (a)
        t_n = time.monotonic()
        try:
            self.cl.connect_as(login, s1).close()
            rec["b_old_secret_after_R1"] = "accepted"
        except psycopg.OperationalError as exc:
            rec["b_old_secret_after_R1"] = "refused: not permitted to log in" if "not permitted to log in" in str(exc) else "refused"
        rec["c_held_after_R1"] = held.execute("SELECT 1").fetchone()[0] == 1              # PostgreSQL still serves it
        s2, _ = new_secret()
        with self.cl.admin() as c:                                                           # R5 new generation
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login), sql.Literal(scram_verifier(s2))))
        rec["c_held_after_R5"] = held.execute("SELECT 1").fetchone()[0] == 1
        terminated, consecutive, checks = 0, 0, 0
        while consecutive < 2:                                                               # R7 under W-R7
            t = time.monotonic()
            pids = self.backends(login)
            checks += 1
            if pids:
                with self.cl.admin() as c:
                    for pid in pids:
                        c.execute("SELECT pg_terminate_backend(%s, 1000)", (pid,))
                        terminated += 1
                consecutive = 0
            elif counted(t, t_n, 2):
                consecutive += 1
            time.sleep(0.5)
        rec["R7_terminated"] = terminated
        rec["R7_checks"] = checks
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} LOGIN").format(sql.Identifier(login)))          # R8 (a)
        try:
            self.cl.connect_as(login, s1).close()
            rec["b_old_secret_after_R8"] = "accepted"
        except psycopg.OperationalError as exc:
            rec["b_old_secret_after_R8"] = ("refused: password" if "password authentication failed" in str(exc)
                                            else "refused")
        self.cl.connect_as(login, s2).close()                                                 # R8 (b) new probe
        try:
            held.execute("SELECT 1")
            rec["c_held_after_fence"] = "still served"
        except psycopg.Error:
            rec["c_held_after_fence"] = "terminated"
        finally:
            held.close()
        OBS["6_rotation"] = rec
        self.assertEqual(rec["b_old_secret_after_R1"], "refused: not permitted to log in")
        self.assertTrue(rec["c_held_after_R1"] and rec["c_held_after_R5"])
        self.assertGreaterEqual(rec["R7_terminated"], 1)
        self.assertEqual(rec["b_old_secret_after_R8"], "refused: password")
        self.assertEqual(rec["c_held_after_fence"], "terminated")


if __name__ == "__main__":
    unittest.main()
