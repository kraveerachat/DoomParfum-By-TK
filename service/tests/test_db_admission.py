"""U03-T01, T02, T03a/b/c, T04, T05, T10, T13, T17, T27, T34, T35 and bootstrap verification (T37 subset)
against the disposable PostgreSQL 16.16 database (compose test network only)."""
from __future__ import annotations

import asyncio
import os
import socket
import threading
import time
import unittest

import psycopg
from psycopg import errors as pe
from psycopg import sql

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.support.dbharness import GROUP, Cluster, evidence, requires_db, unique_login
from service.tests.support.ledger import LEDGER

OBS = {}


def arun(coro):
    return asyncio.run(coro)


@requires_db
class DbAdmission(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.approved = set()

    def make(self, *, extra_sql=()):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        self.approved.add(login)
        with self.cl.admin() as c:
            for stmt in extra_sql:
                c.execute(sql.SQL(stmt).format(login=sql.Identifier(login)))
        return login, self.cl.snapshot(login, secret, oid, actor)

    def broker(self, **kw):
        self.calls = []
        b = B.Broker(self.cl.db_config(**kw.pop("cfg", {})), lambda: self.approved,
                     on_refusal=lambda snap: self.calls.append(snap.login) or [], **kw)  # S5: hook takes the snapshot
        return b

    def refused(self, snap, reason, **kw):
        b = self.broker(**kw)
        ran = []

        async def op(conn):
            ran.append(1)
        with self.assertRaises(SafeError) as cm:
            arun(b.run(snap, op, timeout_ms=2000))
        self.assertEqual(cm.exception.code, "temporarily_unavailable")
        self.assertEqual(ran, [])                         # refused before any operation statement
        self.assertEqual(b.refusals[-1], (snap.login, reason))
        self.assertEqual(self.calls, [snap.login])        # further connections stopped
        with self.assertRaises(SafeError):
            arun(b.open(snap))
        self.assertEqual(len(b.refusals), 1)              # the stopped LOGIN did not even connect again
        return b

    def ok(self, snap, **kw):
        b = self.broker(**kw)

        async def op(conn):
            cur = await conn.execute("SELECT session_user::text, pg_backend_pid()")
            return await cur.fetchone()
        return arun(b.run(snap, op, timeout_ms=2000))

    # -- T01 / T02 / T03 ----------------------------------------------------------------------------
    def test_T00_correct_login_admitted(self):
        login, snap = self.make()
        self.assertEqual(self.ok(snap)[0], login)

    def test_T01_extra_memberships(self):
        with self.cl.admin() as c:
            for r in ("u03_other_role", "u03_mid_role"):
                if not c.execute("SELECT 1 FROM pg_roles WHERE rolname=%s", (r,)).fetchone():
                    c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(r)))
            c.execute("GRANT dpt_runtime TO u03_mid_role")
        cases = [f"GRANT {r} TO {{login}}" for r in
                 ("dpt_runtime", "dpt_curator", "dpt_writer", "dpt_owner", "dpt_anonymous", "u03_other_role",
                  "pg_read_all_data", "u03_mid_role")]
        for stmt in cases:
            with self.subTest(stmt=stmt):
                _, snap = self.make(extra_sql=[stmt])
                self.refused(snap, "membership_closure")

    def test_T02_attributes(self):
        for attr in ("SUPERUSER", "BYPASSRLS", "CREATEROLE", "CREATEDB", "REPLICATION"):
            with self.subTest(attr=attr):
                _, snap = self.make(extra_sql=[f"ALTER ROLE {{login}} {attr}"])
                self.refused(snap, "attributes")

    def test_T03a_server_refuses_set_role(self):
        login, snap = self.make()
        with self.cl.connect_as(login, snap.secret) as c:
            for target in (GROUP, "dpt_runtime", "dpt_owner", "postgres"):
                with self.subTest(target=target), self.assertRaises(pe.InsufficientPrivilege):
                    c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(target)))
        self.ok(snap)  # admission passes

    def test_T03b_misconfigured_options_refused_by_admission(self):
        for opt in ("SET TRUE", "ADMIN TRUE", "INHERIT FALSE"):
            with self.subTest(opt=opt):
                _, snap = self.make(extra_sql=[f"GRANT {GROUP} TO {{login}} WITH {opt}"])
                self.refused(snap, "membership_options")

    def test_T03c_server_permits_what_set_true_grants(self):
        login, snap = self.make(extra_sql=[f"GRANT {GROUP} TO {{login}} WITH SET TRUE"])
        with self.cl.connect_as(login, snap.secret) as c:
            c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(GROUP)))  # permitted, as the grant says
            self.assertEqual(c.execute("SELECT current_user::text").fetchone()[0], GROUP)
        self.refused(snap, "membership_options")  # detected by admission (T03b); no service statement ran

    # -- T04 / T05 ----------------------------------------------------------------------------------
    def test_T04_two_subjects_interleaved(self):
        (la, sa), (lb, sb) = self.make(), self.make()
        b = self.broker()

        async def who(conn):
            cur = await conn.execute("SELECT session_user::text, pg_backend_pid()")
            return await cur.fetchone()

        async def fail(conn):
            await conn.execute("SELECT 1/0")

        async def main():
            jobs = []
            for i in range(6):
                snap = sa if i % 2 == 0 else sb
                jobs.append(b.run(snap, fail if i % 3 == 2 else who, timeout_ms=2000))
            return await asyncio.gather(*jobs, return_exceptions=True)
        res = arun(main())
        pids = set()
        for i, r in enumerate(res):
            if i % 3 == 2:
                self.assertIsInstance(r, SafeError)
                continue
            self.assertEqual(r[0], la if i % 2 == 0 else lb)
            pids.add(r[1])
        self.assertEqual(len(pids), 4)  # one dedicated physical connection per request, never reused

    def test_T05_no_binding_or_unverified_opens_no_connection(self):
        login, snap = self.make()
        b = self.broker()
        attempts = []
        orig = b._acquire

        async def counting(s, *a, **k):  # S12: forwards every argument (S11-BE-01 added the reserved slot `life`)
            attempts.append(s.login)
            return await orig(s, *a, **k)
        b._acquire = counting
        for s in (None, self.cl.snapshot(login, snap.secret, snap.role_oid, snap.actor_ref, state="UNVERIFIED")):
            with self.assertRaises(SafeError):
                arun(b.open(s))
        self.assertEqual(attempts, [])

    # -- T10 ----------------------------------------------------------------------------------------
    def test_T10_acquisition_deadline(self):
        _, snap = self.make()
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(8)
        held = []
        stop = threading.Event()

        def accept():
            srv.settimeout(0.2)
            while not stop.is_set():
                try:
                    held.append(srv.accept()[0])  # never answers the SSLRequest
                except OSError:
                    pass
        t = threading.Thread(target=accept, daemon=True)
        t.start()
        try:
            b = self.broker(cfg={"host_address": "127.0.0.1", "port": srv.getsockname()[1]})
            t0 = time.monotonic()
            with self.assertRaises(SafeError):
                arun(b.open(snap))
            elapsed = (time.monotonic() - t0) * 1000
        finally:
            stop.set()
            t.join()
            for s in held:
                s.close()
            srv.close()
        OBS["acquisition_ms"] = round(elapsed, 1)
        self.assertLess(elapsed, B.ACQUIRE_MS + 150)

    def test_T10_statement_and_lock_timeouts(self):
        _, snap = self.make()
        b = self.broker(statement_ms=300)

        async def slow(conn):
            await conn.execute("SELECT pg_sleep(5)")
        t0 = time.monotonic()
        with self.assertRaises(SafeError):
            arun(b.run(snap, slow, timeout_ms=4000))
        OBS["statement_timeout_ms"] = round((time.monotonic() - t0) * 1000, 1)
        self.assertLess(time.monotonic() - t0, 2.0)
        with self.cl.admin() as holder:
            holder.execute("SELECT pg_advisory_lock(424242)")
            b2 = self.broker(lock_ms=200)

            async def locked(conn):
                await conn.execute("SELECT pg_advisory_xact_lock_shared(424242)")
            t0 = time.monotonic()
            with self.assertRaises(SafeError):
                arun(b2.run(snap, locked, timeout_ms=4000))
            OBS["lock_timeout_ms"] = round((time.monotonic() - t0) * 1000, 1)
            self.assertLess(time.monotonic() - t0, 2.0)

    def test_T10_cancellation_and_no_late_result(self):
        _, snap = self.make()
        leases = []
        b = self.broker(statement_ms=30000)
        orig_cancel = b.cancel

        async def spy(conn, lease, task):
            leases.append(lease)
            await orig_cancel(conn, lease, task)
        b.cancel = spy

        async def slow(conn):
            cur = await conn.execute("SELECT pg_sleep(10), 'late'")
            return await cur.fetchone()
        t0 = time.monotonic()
        with self.assertRaises(SafeError):
            arun(b.run(snap, slow, timeout_ms=300))
        OBS["cancel_ack_path_ms"] = round((time.monotonic() - t0) * 1000, 1)
        OBS["cancel_ack_outcome"] = leases[0].cancel_outcome
        self.assertEqual(leases[0].states, [B.OPEN, B.CANCEL_REQUESTED, B.CANCEL_ACKED, B.CLOSED])
        self.assertEqual(leases[0].cancel_outcome, "query_canceled")
        # Acknowledgement bound exceeded: the operation does not end within the bound, so DISCARDED, terminal.
        # (S4: a 1 ms bound alone does not simulate this. The statement timeout is capped at the remaining
        # deadline, so the server itself can end the query within 1 ms of the request; S4 run s4db3 observed
        # exactly that. The operation here outlives the bound on the client side after the server error.)
        async def outlives_bound(conn):
            try:
                await slow(conn)
            finally:
                await asyncio.sleep(2)
        b2 = self.broker(statement_ms=30000, cancel_ack_ms=50)
        orig_cancel = b2.cancel
        b2.cancel = spy
        with self.assertRaises(SafeError):
            arun(b2.run(snap, outlives_bound, timeout_ms=300))
        OBS["cancel_unacked_outcome"] = leases[1].cancel_outcome
        self.assertEqual(leases[1].states[:3], [B.OPEN, B.CANCEL_REQUESTED, B.DISCARDED])
        self.assertEqual(leases[1].state, B.DISCARDED)
        self.assertEqual(leases[1].cancel_outcome, "unacknowledged")

    # -- T13 / T17 / T27 ----------------------------------------------------------------------------
    def test_T13_principal_id(self):
        login, snap = self.make()
        with self.cl.connect_as(login, snap.secret) as c:
            self.assertEqual(c.execute("SELECT dpt_guard.principal_id()::text").fetchone()[0], snap.actor_ref)
        unbound = unique_login()
        secret = "u" * 43
        from service.tests.support.pgwire import scram_verifier
        with self.cl.admin() as c:
            c.execute(sql.SQL("CREATE ROLE {} LOGIN CONNECTION LIMIT 9 PASSWORD {}").format(
                sql.Identifier(unbound), sql.Literal(scram_verifier(secret))))
            c.execute(sql.SQL("GRANT {} TO {} WITH INHERIT TRUE, SET FALSE, ADMIN FALSE").format(
                sql.Identifier(GROUP), sql.Identifier(unbound)))
            oid = c.execute("SELECT oid FROM pg_roles WHERE rolname=%s", (unbound,)).fetchone()[0]
        LEDGER.record(unbound, step="provisioned", role_oid=int(oid))   # the operator's own record (S4, R6)
        self.approved.add(unbound)
        with self.cl.connect_as(unbound, secret) as c:
            self.assertIsNone(c.execute("SELECT dpt_guard.principal_id()").fetchone()[0])
        self.refused(self.cl.snapshot(unbound, secret, int(oid), "00000000-0000-0000-0000-000000000000"), "principal")

    def test_T17_attribute_change_after_admission(self):
        login, snap = self.make()
        self.ok(snap)
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} CREATEDB").format(sql.Identifier(login)))
        self.refused(snap, "attributes")

    def test_T27_server_version_floor(self):
        _, snap = self.make()
        self.ok(snap)  # 16.16 meets the floor 160016
        self.refused(snap, "server_version", version_floor=160017)  # simulated: a server below the floor

    def test_role_oid_and_unapproved_member(self):
        login, snap = self.make()
        stale = self.cl.snapshot(login, snap.secret, snap.role_oid + 1, snap.actor_ref)
        self.refused(stale, "role_oid")  # a LOGIN dropped and re-created would have another OID (T37)
        login2, _ = self.make()
        self.approved.discard(login2)  # a group member outside the approved set
        try:
            b = self.broker()
            with self.assertRaises(SafeError):
                arun(b.open(self.make()[1]))
            self.assertEqual(b.refusals[-1][1], "group_members")
        finally:
            self.approved.add(login2)

    def test_wrong_ca_and_wrong_host_name(self):
        _, snap = self.make()
        for over in ({"ca_file": "/pki/other_ca.crt"}, {"server_hostname": "not-the-db"}):
            with self.subTest(over=over):
                b = self.broker(cfg=over)
                with self.assertRaises(SafeError):
                    arun(b.open(snap))
                self.assertEqual(b.refusals, [])  # refused at TLS, before authentication

    # -- bootstrap verification (§5A fence item 5; T37 subset) --------------------------------------
    def test_bootstrap_promotes_only_current_snapshot(self):
        _, snap = self.make()

        class Mgr:
            def __init__(s, sn):
                s.snapshot, s.state, s.promoted = sn, "UNVERIFIED", []

            def bootstrap_target(s):
                return s.snapshot if s.state == "UNVERIFIED" else None

            def promote(s, seq, ok):
                if s.snapshot.load_seq != seq:
                    return False
                s.promoted.append(ok)
                s.state = "VERIFIED" if ok else "DISABLED"
                return ok
        unverified = self.cl.snapshot(snap.login, snap.secret, snap.role_oid, snap.actor_ref, state="UNVERIFIED")
        m = Mgr(unverified)
        self.assertTrue(arun(self.broker().bootstrap_verify(m)))
        self.assertEqual(m.promoted, [True])
        bad = self.cl.snapshot(snap.login, "w" * 43, snap.role_oid, snap.actor_ref, state="UNVERIFIED")
        m2 = Mgr(bad)
        self.assertFalse(arun(self.broker().bootstrap_verify(m2)))
        self.assertEqual(m2.state, "DISABLED")
        with self.assertRaises(SafeError):  # an ordinary admission never uses an UNVERIFIED snapshot
            arun(self.broker().open(unverified))

    # -- T34 / T35 ----------------------------------------------------------------------------------
    def test_T34_service_connection_g2(self):
        _, snap = self.make()
        attempts = {
            "create_temp": "CREATE TEMP TABLE t(x int)",
            "create_table": "CREATE TABLE public.t(x int)",
            "lo_create": "SELECT lo_create(0)",
            "lo_from_bytea": "SELECT lo_from_bytea(0, 'x')",
            "insert_users": "INSERT INTO dpt.users(auth_subject) VALUES ('x')",
            "set_read_write": "SET transaction_read_only = off",
        }
        seen = {}
        for name, stmt in attempts.items():
            b = self.broker()

            async def op(conn, stmt=stmt):
                try:
                    await conn.execute(stmt)
                    return "accepted"
                except psycopg.Error as exc:
                    return exc.sqlstate
            seen[name] = arun(b.run(snap, op, timeout_ms=2000))
        b = self.broker()

        async def settings(conn):
            cur = await conn.execute(
                "SELECT current_setting('search_path'), current_setting('statement_timeout'),"
                " current_setting('lock_timeout'), current_setting('row_security'),"
                " current_setting('transaction_read_only'), current_setting('idle_in_transaction_session_timeout'),"
                " (SELECT count(*) FROM pg_class WHERE relpersistence='t')")
            return await cur.fetchone()
        st = arun(b.run(snap, settings, timeout_ms=2000))
        evidence("t34_g2.json", {"attempts": seen, "settings": st})
        for name in ("create_temp", "create_table", "lo_create", "lo_from_bytea"):
            self.assertEqual(seen[name], "25006", name)  # read_only_sql_transaction (G2)
        # DML on a persistent table: refused; the server reports the G1 privilege refusal (42501) first,
        # because the LOGIN holds no table privilege (M5). Recorded, not forced to 25006.
        self.assertIn(seen["insert_users"], ("42501", "25006"))
        self.assertNotEqual(seen["set_read_write"], "accepted")
        # S2 / D4: statement_timeout is SET LOCAL to min(3000 ms, remaining deadline) for the operation, so
        # within this 2000 ms run it is below 2000 ms; idle-in-transaction is the accepted 2000 ms.
        self.assertEqual((st[0], st[2], st[3], st[4], st[5], st[6]), ("pg_catalog, pg_temp", "1s", "on", "on", "2s", 0))
        self.assertTrue(st[1].endswith("ms") and 0 < int(st[1][:-2]) <= 2000, st[1])

    def test_D4_accepted_timeouts(self):
        """S2 / D4, U03 r7 §5: acquisition ≤ 500 ms, statement ≤ 3000 ms capped by the remaining deadline,
        lock ≤ 1000 ms, idle-in-transaction ≤ 2000 ms, request total 5000 ms, cancellation ≤ 1000 ms."""
        self.assertEqual((B.ACQUIRE_MS, B.STATEMENT_MS, B.LOCK_MS, B.IDLE_TX_MS, B.REQUEST_DEADLINE_MS, B.CANCEL_ACK_MS),
                         (500, 3000, 1000, 2000, 5000, 1000))
        _, snap = self.make()
        b = self.broker()
        seen = {}

        async def show(conn):
            cur = await conn.execute("SELECT current_setting('statement_timeout'),"
                                     " current_setting('idle_in_transaction_session_timeout')")
            return await cur.fetchone()
        seen["full"] = arun(b.run(snap, show))                       # default: the whole 5000 ms deadline
        self.assertEqual(seen["full"], ("3s", "2s"))
        self.assertEqual(b.last_statement_timeout_ms, 3000)
        seen["capped"] = arun(b.run(snap, show, timeout_ms=1200))      # remaining < 3000: capped
        self.assertLessEqual(b.last_statement_timeout_ms, 1200)
        self.assertGreater(b.last_statement_timeout_ms, 0)

        async def slow(conn):
            await conn.execute("SELECT pg_sleep(4)")
        t0 = time.monotonic()
        with self.assertRaises(SafeError):
            arun(b.run(snap, slow, timeout_ms=1200))
        seen["capped_elapsed_ms"] = round((time.monotonic() - t0) * 1000, 1)
        self.assertLess(seen["capped_elapsed_ms"], 1200 + 1000 + 300)  # deadline + cancellation bound + slack
        t0 = time.monotonic()
        with self.assertRaises(SafeError):
            arun(b.run(snap, slow, timeout_ms=60_000))                  # a longer request is cut at 5000 ms
        seen["total_cap_elapsed_ms"] = round((time.monotonic() - t0) * 1000, 1)
        self.assertLess(seen["total_cap_elapsed_ms"], 5000 + 1000 + 300)
        self.assertEqual(b.last_statement_timeout_ms, 3000)             # then the statement bound fires first

        async def idle(conn):
            await conn.execute("SELECT 1")
            await asyncio.sleep(2.6)                                     # idle inside the transaction > 2000 ms
            await conn.execute("SELECT 1")
        with self.assertRaises(SafeError):
            arun(b.run(snap, idle, timeout_ms=4500))
        evidence("d4_timeouts.json", seen)

    def test_T35_read_write_control(self):
        ctl = "u03ctl_" + unique_login()[5:]
        from service.tests.support.pgwire import scram_verifier
        pw = "c" * 43
        with self.cl.admin() as c:
            c.execute("CREATE SCHEMA IF NOT EXISTS u03_scratch")
            c.execute("CREATE TABLE IF NOT EXISTS u03_scratch.t(x int)")
            c.execute(sql.SQL("CREATE ROLE {} LOGIN PASSWORD {}").format(sql.Identifier(ctl), sql.Literal(scram_verifier(pw))))
            c.execute(sql.SQL("GRANT USAGE ON SCHEMA u03_scratch TO {0}; GRANT INSERT, SELECT ON u03_scratch.t TO {0}")
                      .format(sql.Identifier(ctl)))
        with self.cl.connect_as(ctl, pw) as c:  # same harness, explicit READ WRITE transaction
            c.execute("SET default_transaction_read_only = off")
            c.execute("BEGIN READ WRITE")
            c.execute("INSERT INTO u03_scratch.t VALUES (1)")
            c.execute("COMMIT")
        with self.cl.admin() as c:
            self.assertEqual(c.execute("SELECT count(*) FROM u03_scratch.t").fetchone()[0], 1)
            c.execute("DROP TABLE u03_scratch.t; DROP SCHEMA u03_scratch")
            c.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(ctl)))

    @classmethod
    def tearDownClass(cls):
        evidence("db_admission_observations.json", OBS)


if __name__ == "__main__":
    unittest.main()
