"""EXPERIMENTAL amendment validation (IMP-APP-01 S3, direction D3). NOT accepted-contract evidence.

These cases test the PostgreSQL 16.16 premise of U03 r7 §5A W-R7 and compare three R7 rules in the
disposable database (support/operator.py):

* ``r7``    the ACCEPTED rule (bound t_N + V_N);
* ``d3_s2`` the S2 alternative (bound max(t_N + V_N, L + V_max)), superseded;
* ``a1``    the proposed Amendment A1 (strict boundary t_N + V_N kept, plus a drain of the startup set S_N).

Premise examined (PostgreSQL REL_16_16 source; S3 run s3a1it1 corrected the first hypothesis):

* `postinit.c` InitPostgres: PerformAuthentication (915; arms the authentication timeout) → InitializeSessionUserId,
  the `rolcanlogin` check (916) → LockSharedObject on the database, an untimed wait (1065) →
  process_startup_options (1202) → `pg_usleep(PostAuthDelay)` (1208) → pgstat_bestart (1237).
* `timeout.c`: disable_timeout() leaves the timer armed; `pgsleep.c`: pg_usleep is nanosleep(&d, NULL), which a
  signal ends and which is not resumed. So on the normal path the authentication SIGALRM ends a client-requested
  `post_auth_delay` at authentication start + `authentication_timeout` (observed: test_1).
* If the backend waits on the database lock past that alarm, the alarm is spent before the sleep and
  `post_auth_delay` (PGC_BACKEND, 0..2147 s) runs in full (test_1b). The operator-side lock here is an
  uncommitted `ALTER DATABASE … RENAME`, rolled back; any holder of a conflicting database lock has the same
  effect. The reduction case (test_5) is the IV-1 finding.

Nothing here changes an accepted document; the A1 rule stays EXPERIMENTAL until the amendment is merged and
reviewed. No live procedure is run or authorized.

Run order: setUpClass waits until the server is past L + V_max (600 s) so that the d3_s2 bound reduces to
t_N + V_N in test_2; test_5 and later reload the configuration on purpose. The operator connects to the
maintenance database, so the application-database lock never blocks the operator itself."""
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
from service.tests.support.dbharness import APP_DB, HOST, Cluster, evidence, requires_db, unique_login
from service.tests.support.operator import FenceUnestablished, Operator, startup_backends
from service.tests.support.pgwire import Wire, WireError, scram_verifier

OBS: dict = {}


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


class HiddenClient(threading.Thread):
    """A client of the LOGIN that asks for `post_auth_delay` in its startup packet (a PGC_BACKEND setting a
    non-superuser may set), then runs one query when the connection is established."""

    def __init__(self, cl, login: str, secret: str, delay_s: int) -> None:
        super().__init__(daemon=True)
        self.cl, self.login, self.secret, self.delay_s = cl, login, secret, delay_s
        self.conn = None
        self.result: dict = {}
        self.started_at = None

    def run(self):
        self.started_at = time.monotonic()
        try:
            self.conn = psycopg.connect(host=HOST, hostaddr=self.cl.addr, port=5432, dbname=APP_DB, user=self.login,
                                        password=self.secret, sslmode="verify-full", sslrootcert=self.cl.ca,
                                        autocommit=True, options=f"-c post_auth_delay={self.delay_s}")
            self.result["established_at"] = time.monotonic()
            self.result["established_after_s"] = round(self.result["established_at"] - self.started_at, 2)
            self.result["session_user"] = self.conn.execute("SELECT session_user::text").fetchone()[0]
            self.result["pid"] = self.conn.info.backend_pid
        except psycopg.Error as exc:
            self.result["error"] = type(exc).__name__ + ":" + (getattr(exc, "sqlstate", None) or "")

    def query_after(self) -> str:
        """One query on the hidden client's connection, now (e.g. after R8)."""
        if self.conn is None:
            return "no connection"
        try:
            return "served:" + self.conn.execute("SELECT session_user::text").fetchone()[0]
        except psycopg.Error as exc:
            return "refused:" + type(exc).__name__
        finally:
            pass

    def close(self):
        if self.conn is not None:
            try:
                self.conn.close()
            except psycopg.Error:
                pass


class DbLock:
    """Operator-side: an uncommitted `ALTER DATABASE <app> RENAME` holds AccessExclusiveLock on the database
    object; a connecting backend waits for it in InitPostgres (after its `rolcanlogin` check). Rolled back, so
    the database keeps its name."""

    def __init__(self, cl) -> None:
        # The harness connection is autocommit; an explicit BEGIN keeps the rename uncommitted.
        self.conn = cl.admin("postgres")
        self.conn.execute("BEGIN")
        self.conn.execute(sql.SQL("ALTER DATABASE {} RENAME TO {}").format(sql.Identifier(APP_DB),
                                                                         sql.Identifier(APP_DB + "_held")))
        self.released_at = None

    def release(self) -> None:
        if self.released_at is None:
            self.conn.execute("ROLLBACK")
            self.released_at = time.monotonic()
            self.conn.close()


WAITERS_SQL = ("SELECT l.pid FROM pg_locks l WHERE l.locktype = 'object' AND NOT l.granted"
               " AND l.classid = 'pg_database'::regclass")


def wait_for_lock_waiter(cl, timeout_s: float = 10.0) -> int:
    end = time.monotonic() + timeout_s
    while time.monotonic() < end:
        with cl.admin("postgres") as c:
            rows = c.execute(WAITERS_SQL).fetchall()
        if rows:
            return rows[0][0]
        time.sleep(0.05)
    raise AssertionError("no backend waiting on the database lock")


@requires_db
class WR7_AmendmentValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-a1-ledger-")
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, 2)
        with cls.cl.admin() as c:
            now, load, max_val = c.execute("SELECT clock_timestamp(), pg_conf_load_time(), max_val FROM pg_settings"
                                           " WHERE name='authentication_timeout'").fetchone()
            pad, padmax = c.execute("SELECT context, max_val FROM pg_settings WHERE name='post_auth_delay'").fetchone()
        wait = (load + datetime.timedelta(seconds=int(max_val) + 1) - now).total_seconds()
        OBS["setup"] = {"v_max_s": int(max_val), "post_auth_delay_context": pad, "post_auth_delay_max_s": int(padmax),
                        "waited_for_L_plus_vmax_s": round(max(wait, 0), 1)}
        if wait > 0:
            time.sleep(wait)

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        OBS["ledger_steps"] = [(r.get("rule"), r["step"]) for r in Operator(cls.cl, cls.ledger).ledger_entries()]
        evidence("wr7_amendment_validation.json", OBS)

    def op(self, rule, **kw) -> Operator:
        return Operator(self.cl, self.ledger, rule=rule, **kw)

    def reported_logins(self, login):
        with self.cl.admin("postgres") as c:
            return [r[0] for r in c.execute("SELECT pid FROM pg_stat_activity WHERE usename=%s", (login,))]

    def cleanup(self, h: HiddenClient, login: str):
        h.join(60)
        with self.cl.admin("postgres") as c:
            c.execute("SELECT pg_terminate_backend(pid, 1000) FROM pg_stat_activity WHERE usename=%s", (login,))
        h.close()

    # -- premise P1/P2: the unreported window on the normal path (S3 correction: truncated by the auth alarm) --
    def test_1_premise_postauth_window(self):
        login = unique_login()
        s1, _, _ = self.cl.provision(login)
        rec = {}
        w = Wire(self.cl.addr, 5432, HOST, self.cl.ca)
        try:
            w.start(login, APP_DB)                                   # authentication in progress (SCRAM)
            with self.cl.admin("postgres") as c:
                unreported, reported = startup_backends(c)
            rec["in_scram_exchange"] = {"listed_for_login": login in reported.values(),
                                        "unreported_startup_backends": len(unreported)}
        finally:
            w.close()
        h = HiddenClient(self.cl, login, s1, 6)
        h.start()
        time.sleep(1.0)
        with self.cl.admin("postgres") as c:
            unreported, reported = startup_backends(c)
        rec["during_post_auth_delay"] = {"listed_for_login": login in reported.values(),
                                         "unreported_startup_backends": len(unreported)}
        s2, _ = new_secret()
        op = self.op("r7")
        op.set_login(login, False)                                   # R1 (a) during the window
        with self.cl.admin("postgres") as c:
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login), sql.Literal(scram_verifier(s2))))
        h.join(30)
        rec["after_delay"] = dict(h.result)
        rec["after_delay"]["requested_post_auth_delay_s"] = 6
        rec["after_delay"]["listed_now"] = bool(self.reported_logins(login))
        rec["while_nologin_and_password_changed"] = h.query_after()
        self.cleanup(h, login)
        OBS["1_premise"] = rec
        self.assertFalse(rec["in_scram_exchange"]["listed_for_login"])
        self.assertGreaterEqual(rec["in_scram_exchange"]["unreported_startup_backends"], 1)
        self.assertFalse(rec["during_post_auth_delay"]["listed_for_login"])
        self.assertGreaterEqual(rec["during_post_auth_delay"]["unreported_startup_backends"], 1)
        self.assertEqual(rec["after_delay"].get("session_user"), login)          # established despite NOLOGIN
        self.assertEqual(rec["while_nologin_and_password_changed"], "served:" + login)
        # S3 correction: the requested 6 s sleep ends at authentication start + authentication_timeout (2 s).
        self.assertLess(rec["after_delay"]["established_after_s"], 2 + 1.0)

    # -- premise P3: a database-lock wait past the alarm, then post_auth_delay in full -------------------------
    def test_1b_premise_lock_wait_then_full_delay(self):
        login = unique_login()
        s1, _, _ = self.cl.provision(login)
        lock = DbLock(self.cl)
        h = HiddenClient(self.cl, login, s1, 8)
        try:
            h.start()
            waiter = wait_for_lock_waiter(self.cl)                   # authenticated, rolcanlogin passed, waiting
            op = self.op("r7")
            op.set_login(login, False)                               # R1 (a) during the lock wait
            time.sleep(3.0)                                          # past authentication start + 2 s
            lock.release()
        finally:
            lock.release()
        time.sleep(1.0)
        with self.cl.admin("postgres") as c:
            unreported, reported = startup_backends(c)
        mid = {"waiter_unreported_1s_after_release": waiter in unreported,
               "listed_for_login": login in reported.values()}
        h.join(30)
        rec = {"requested_post_auth_delay_s": 8, "lock_held_s": 3.0, **mid, "client": dict(h.result),
               "established_after_release_s": round(h.result.get("established_at", 0) - lock.released_at, 2)
               if "established_at" in h.result else None,
               "while_nologin": h.query_after()}
        self.cleanup(h, login)
        OBS["1b_lock_wait"] = rec
        self.assertTrue(mid["waiter_unreported_1s_after_release"])
        self.assertFalse(mid["listed_for_login"])
        self.assertEqual(rec["client"].get("session_user"), login)
        self.assertGreaterEqual(rec["established_after_release_s"], 7.0)        # the full 8 s sleep ran
        self.assertEqual(rec["while_nologin"], "served:" + login)

    def hidden_behind_lock(self, op, login, s1, delay_s, hold_after_tn_s=3.0):
        """Client authenticates and waits on the database lock; R1 (a) at t_N; the lock is released at
        t_N + hold_after_tn_s (> V_N), after which the client sleeps `delay_s` unreported."""
        lock = DbLock(self.cl)
        h = HiddenClient(self.cl, login, s1, delay_s)
        h.start()
        wait_for_lock_waiter(self.cl)
        a = op.nologin(login, "R1")
        timer = threading.Timer(hold_after_tn_s, lock.release)
        timer.start()
        return a, h, lock, timer

    # -- the hazard under the accepted rule and under the S2 alternative ---------------------------------------
    def test_2_hazard_r7_and_d3_s2(self):
        out = {}
        for rule in ("r7", "d3_s2"):
            login = unique_login()
            s1, oid, _ = self.cl.provision(login)
            op = self.op(rule)
            op.ledger(step="initial", login=login, generation=1, role_oid=oid)
            a, h, lock, timer = self.hidden_behind_lock(op, login, s1, 10)
            try:
                s2, _ = new_secret()
                op.rotate_secret(login, s2, 2)
                checks = op.fence(login, a)                          # completes while the backend is unreported
                fence_done = (datetime.datetime.now(datetime.timezone.utc) - a.t_n).total_seconds()
                res = op.reenable(login, s2, s1, 2)                  # R8: old refused, new accepted
            finally:
                timer.join()
                lock.release()
            h.join(40)
            rec = {"anchor": a.public(), "checks": len(checks), "fence_complete_after_tN_s": round(fence_done, 2),
                   "r8_probe": res["probe"], "hidden_client": dict(h.result),
                   "old_generation_backend_after_R8": h.query_after()}
            self.cleanup(h, login)
            out[rule] = rec
        OBS["2_hazard"] = out
        for rule in ("r7", "d3_s2"):                                 # an old-generation backend served after R8
            self.assertEqual(out[rule]["old_generation_backend_after_R8"], "served:" + out[rule]["hidden_client"].get("session_user", "?"))

    # -- the A1 drain: the fence waits until S_N drains and terminates the backend once it reports -------------
    def test_3_a1_drains_and_terminates(self):
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        op = self.op("a1", max_wait_s=40)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        a, h, lock, timer = self.hidden_behind_lock(op, login, s1, 8)
        try:
            s2, _ = new_secret()
            op.rotate_secret(login, s2, 2)
            checks = op.fence(login, a)
            res = op.reenable(login, s2, s1, 2)
        finally:
            timer.join()
            lock.release()
        h.join(40)
        rec = {"anchor": a.public(), "checks": checks, "r8_probe": res["probe"], "hidden_client": dict(h.result),
               "old_generation_backend_after_R8": h.query_after()}
        self.cleanup(h, login)
        OBS["3_a1_drain"] = rec
        self.assertGreaterEqual(a.public()["startup_set_size"], 1)
        self.assertTrue(any(c["startup_pending"] for c in checks if c["counted"]))   # waited past t_N + V_N
        self.assertGreaterEqual(sum(c["terminated"] for c in checks), 1)
        self.assertTrue(rec["old_generation_backend_after_R8"].startswith("refused") or "error" in rec["hidden_client"])

    # -- A1 fail-closed: S_N does not drain within the budget → quarantine --------------------------------------
    def test_4_a1_budget_exceeded_fails_closed(self):
        login = unique_login()
        s1, oid, _ = self.cl.provision(login)
        op = self.op("a1", max_wait_s=6)
        op.ledger(step="initial", login=login, generation=1, role_oid=oid)
        a, h, lock, timer = self.hidden_behind_lock(op, login, s1, 20)
        try:
            with self.assertRaises(FenceUnestablished) as cm:
                op.fence(login, a)
            op.quarantine(login)
        finally:
            timer.join()
            lock.release()
        steps = [r["step"] for r in op.ledger_entries(login)]
        h.join(40)
        rec = {"reason": str(cm.exception), "ledger_steps": steps, "nologin": op.is_nologin(login),
               "hidden_client_after_delay": dict(h.result), "operator_note":
               "the unreported backend became established while the LOGIN was NOLOGIN; the binding stayed disabled"}
        self.cleanup(h, login)
        OBS["4_a1_budget"] = rec
        self.assertEqual(str(cm.exception), "startup set not drained")
        self.assertTrue(rec["nologin"])
        self.assertEqual(steps[-2:], ["R7_unestablished", "quarantine"])

    # -- the D3 premise (IV-1): an authentication begun under a larger timeout, reduced before R1 --------------
    def test_5_in_progress_auth_across_reduction(self):
        out = {}
        for rule in ("r7", "d3_s2", "a1"):
            login = unique_login()
            s1, oid, _ = self.cl.provision(login)
            op = self.op(rule, max_wait_s=45 if rule == "a1" else 20)
            op.ledger(step="initial", login=login, generation=1, role_oid=oid)
            set_timeout(self.cl, 30)
            w = Wire(self.cl.addr, 5432, HOST, self.cl.ca)
            rec = {}
            try:
                w.start(login, APP_DB)                               # the old secret's verifier fetched
                set_timeout(self.cl, 2)                              # reduced while in flight
                a = op.nologin(login, "R1")
                s2, _ = new_secret()
                op.rotate_secret(login, s2, 2)
                rec["anchor"] = a.public()
                t0 = time.monotonic()
                try:
                    op.fence(login, a)
                    rec["fence"] = f"complete after {round(time.monotonic() - t0, 1)} s"
                    op.set_login(login, True)                        # R8 (a) on this rule's fence
                except FenceUnestablished as exc:
                    rec["fence"] = f"unestablished: {exc}"
                    op.quarantine(login)
                try:
                    w.finish(s1)                                     # the OLD secret
                    rec["old_secret_auth"] = "established"
                except (WireError, OSError) as exc:
                    rec["old_secret_auth"] = f"refused:{getattr(exc, 'sqlstate', None) or 'closed'}"
            finally:
                w.close()
                with self.cl.admin() as c:
                    c.execute("SELECT pg_terminate_backend(pid, 1000) FROM pg_stat_activity WHERE usename=%s", (login,))
            out[rule] = rec
        OBS["5_across_reduction"] = out
        self.assertEqual(out["r7"]["old_secret_auth"], "established")          # the accepted rule's gap
        self.assertTrue(out["d3_s2"]["fence"].startswith("unestablished"))      # S2: fail-closed by budget
        self.assertTrue(out["a1"]["fence"].startswith("complete"))              # A1: waited for the drain
        self.assertNotEqual(out["a1"]["old_secret_auth"], "established")
        set_timeout(self.cl, 2)

    # -- the S2 alternative's own fail-closed paths (kept for reproducibility of the S2 evidence) --------------
    def test_8_d3_s2_unverifiable_facts(self):
        login = unique_login()
        self.cl.provision(login, activate=False)
        seen = {}
        for fault in ("conf_load_unreadable", "unit_mismatch", "max_unreadable"):
            op = self.op("d3_s2", fault=fault)
            with self.assertRaises(FenceUnestablished) as cm:
                op.anchor(login, "creation")
            seen[fault] = str(cm.exception)
            self.assertTrue(op.is_nologin(login))
        OBS["8_d3_s2_unverifiable"] = seen

    def test_9_d3_s2_reload_during_window(self):
        op = self.op("d3_s2", max_wait_s=20)
        login = unique_login()
        self.cl.provision(login, activate=False)
        a = op.anchor(login, "creation")
        set_timeout(self.cl, 2)                                      # a reload (same value) in-window
        with self.assertRaises(FenceUnestablished):
            op.fence(login, a)
        op.quarantine(login)
        steps = [r["step"] for r in op.ledger_entries(login)]
        self.assertTrue(op.is_nologin(login) and a.history)
        self.assertIn("R7_reload_restart", steps)
        self.assertEqual(steps[-2:], ["R7_unestablished", "quarantine"])
        OBS["9_d3_s2_reload"] = {"anchor": a.public(), "ledger_steps": steps}


if __name__ == "__main__":
    unittest.main()
