"""S4 (independent review R1, R6): the production runtime object (`service.app.Runtime`, the one `main()` uses)
against the disposable PostgreSQL 16.16 database. Disposable resources only; every role, grant and function a
test creates is removed by that test.

* reload: only the binding whose mount changed is reloaded; its in-flight database work is cancelled through
  the revocation hook (R3/R4 on real work) with the actual disposition recorded; the other binding keeps its
  snapshot, session and work;
* refusal wiring: a failed ordinary admission check stops the binding and revokes its sessions (runtime hook);
* snapshot currency: a snapshot superseded during the asynchronous admission is refused, without a refusal
  record and without stopping the binding;
* start-up G1 self-check (M1 to M7, M11): negative controls, one per row exercised, refuse the bootstrap;
* migration 009 refuses a pre-existing group role (no adoption);
* external cancellation of acquisition and of a running operation; late-completion rejection.

The approved LOGIN set comes from the independent provisioning ledger (support/ledger.py), never from the
group membership under test."""
from __future__ import annotations

import asyncio
import os
import pathlib
import shutil
import tempfile
import time
import unittest
from unittest import mock

import psycopg
from psycopg import sql

from service.app import Runtime
from service.config import ServiceConfig
from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.support.dbharness import (GROUP, MIGRATIONS, Cluster, catalog_fingerprint, evidence, requires_db,
                                              unique_login)
from service.tests.support.ledger import LEDGER
from service.tests.test_db_integrated import Mount

OBS: dict = {}


def slow(seconds: float):
    async def op(conn):
        cur = await conn.execute(f"SELECT pg_sleep({seconds}), 'late'")
        return await cur.fetchone()
    return op


async def who(conn):
    cur = await conn.execute("SELECT session_user::text")
    return (await cur.fetchone())[0]


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class S4Runtime(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-s4rt-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)

    @classmethod
    def tearDownClass(cls):
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("s4_runtime.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        return login, secret, m

    def runtime(self, logins) -> Runtime:
        cfg = ServiceConfig(database=self.cl.db_config(), activation_dir=self.root, listen_host="127.0.0.1",
                            listen_port=8080, logins=tuple(logins))
        return Runtime(cfg, approved=LEDGER.approved)

    def backends(self, login: str) -> list:
        with self.cl.admin() as c:
            return [r[0] for r in c.execute("SELECT pid FROM pg_stat_activity WHERE usename=%s", (login,))]

    def wait_no_backend(self, login: str, limit_s: float = 3.0) -> list:
        end = time.monotonic() + limit_s
        while time.monotonic() < end:
            left = self.backends(login)
            if not left:
                return []
            time.sleep(0.05)
        return self.backends(login)

    # ------------------------------------------------------------------------------------- reload (R-m, R3/R4)
    def test_reload_only_changed_binding_and_cancels_its_work(self):
        a, _, ma = self.subject("rl-a")
        b, _, _ = self.subject("rl-b")
        rt = self.runtime([a, b])

        async def scenario():
            self.assertEqual(await rt.verify_all(), {a: True, b: True}, rt.broker.refusals)
            sa, _ = rt.authority.issue_session(a)
            sb, sess_b = rt.authority.issue_session(b)
            lease_a = rt.authority.admit(sa)
            self.assertEqual(rt.authority.authorize(lease_a), "AUTHORIZED")
            lease_b = rt.authority.admit(sb)
            rt.authority.authorize(lease_b)
            work_a = asyncio.ensure_future(rt.broker.run(rt.managers[a].verified, slow(10), timeout_ms=4500,
                                                         lease=lease_a))
            work_b = asyncio.ensure_future(rt.broker.run(rt.managers[b].verified, slow(1.0), timeout_ms=4500,
                                                         lease=lease_b))
            for _ in range(100):                                   # A's statement is running on the server
                db_a = [x for x in rt.broker.leases if x.lease_id == lease_a.id]
                if db_a and B.OPEN in db_a[0].states and await asyncio.to_thread(self.backends, a):
                    break
                await asyncio.sleep(0.02)
            pid_a = db_a[0].backend_pid
            ma.write(binding_version=1, generation=1, state="DISABLED")      # R1 (b): A's record changes
            t0 = time.monotonic()
            reloaded = await rt.reload()                                      # R-m: one runtime transition
            cancelled = False
            try:
                await work_a
            except asyncio.CancelledError:
                cancelled = True
            a_done_ms = round((time.monotonic() - t0) * 1000, 1)
            b_result = await work_b
            return (reloaded, cancelled, a_done_ms, db_a[0], pid_a, lease_a, lease_b, b_result, sb, sess_b)

        reloaded, cancelled, a_done_ms, db_a, pid_a, lease_a, lease_b, b_result, sb, sess_b = asyncio.run(scenario())
        left = self.wait_no_backend(a)
        rec = {"reloaded": reloaded, "a_cancelled": cancelled, "a_work_ended_after_reload_ms": a_done_ms,
               "a_db_lease_states": db_a.states, "a_cancel_outcome": db_a.cancel_outcome,
               "a_authority_lease": lease_a.state, "a_backends_left": len(left), "b_result": list(b_result),
               "b_authority_lease_state": lease_b.state, "b_state": rt.managers[b].state,
               "b_session_active": sess_b.active}
        OBS["reload"] = rec
        self.assertEqual(reloaded, {a: False}, rec)                          # B's unchanged mount: not reloaded
        self.assertTrue(cancelled, rec)
        self.assertEqual(lease_a.state, "INVALIDATED", rec)
        self.assertEqual(db_a.states[:3], [B.OPEN, B.CANCEL_REQUESTED, B.CANCEL_ACKED], rec)
        self.assertIn(db_a.cancel_outcome, ("query_canceled", "task_cancelled"), rec)
        self.assertEqual(db_a.states[-1], B.CLOSED, rec)
        self.assertLess(a_done_ms, 2000, rec)                                # cancel ≤ 1000 ms + close bound
        self.assertEqual(left, [], rec)
        self.assertNotIn(pid_a, self.backends(a))
        self.assertEqual(list(b_result), ["", "late"], rec)                   # B's work completed normally
        self.assertEqual(rt.managers[b].state, "VERIFIED", rec)
        self.assertTrue(sess_b.active and rt.authority.session_status(sb), rec)
        self.assertEqual(asyncio.run(rt.broker.run(rt.managers[b].verified, who, timeout_ms=3000)), b)
        self.assertEqual(rt.managers[a].state, "DISABLED")

    # ------------------------------------------------------------------------------------- refusal wiring
    def test_refusal_stops_binding_and_revokes(self):
        c, _, _ = self.subject("refusal")
        rt = self.runtime([c])
        self.assertEqual(asyncio.run(rt.verify_all()), {c: True}, rt.broker.refusals)
        secret, sess = rt.authority.issue_session(c)
        stray = "u03_s4_unapproved"
        with self.cl.admin() as adm:                       # a group member outside the operator's ledger
            adm.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(stray)))
            adm.execute(sql.SQL("GRANT {} TO {}").format(sql.Identifier(GROUP), sql.Identifier(stray)))
        try:
            snap = rt.managers[c].verified
            with self.assertRaises(SafeError):
                asyncio.run(rt.broker.run(snap, who, timeout_ms=3000))
            rec = {"refusal": rt.broker.refusals[-1], "state": rt.managers[c].state,
                   "stopped": rt.managers[c].stopped, "session_active": sess.active,
                   "snapshot_state": snap.state}
            OBS["refusal"] = {k: (v if k != "refusal" else v[1]) for k, v in rec.items()}
            self.assertEqual(rt.broker.refusals[-1], (c, "group_members"))
            self.assertTrue(rt.managers[c].stopped)
            self.assertIsNone(rt.managers[c].verified)
            self.assertFalse(sess.active)
            self.assertFalse(rt.authority.session_status(secret))
            with self.assertRaises(SafeError):                         # no further connection for that LOGIN
                rt.authority.admit(secret)
        finally:
            with self.cl.admin() as adm:
                adm.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(stray)))

    # ------------------------------------------------------------------------------------- snapshot currency
    def test_snapshot_superseded_during_admission_is_refused(self):
        d, _, _ = self.subject("superseded")
        rt = self.runtime([d])
        self.assertEqual(asyncio.run(rt.verify_all()), {d: True}, rt.broker.refusals)
        snap = rt.managers[d].verified
        orig = rt.broker._checks

        async def checks_then_disable(conn, s, *, bootstrap):
            await orig(conn, s, bootstrap=bootstrap)
            rt.authority.disable_binding(d, "operator")             # the snapshot is replaced meanwhile
        refusals_before = list(rt.broker.refusals)
        with mock.patch.object(rt.broker, "_checks", checks_then_disable):
            with self.assertRaises(SafeError):
                asyncio.run(rt.broker.run(snap, who, timeout_ms=3000))
        db = rt.broker.leases[-1]
        OBS["superseded"] = {"snapshot_state": snap.state, "db_lease_states": db.states,
                             "refusal_recorded": rt.broker.refusals != refusals_before}
        self.assertEqual(snap.state, "SUPERSEDED")
        self.assertEqual(rt.broker.refusals, refusals_before)          # not a server refusal
        self.assertNotIn((d, snap.load_seq), rt.broker.stopped)
        self.assertEqual(db.states[-1], B.CLOSED)

    # ------------------------------------------------------------------------------------- G1 start-up self-check
    def test_g1_negative_controls(self):
        e, _, _ = self.subject("g1")
        # M2 (the group is a member of a role) is not separable here: the per-connection membership-closure
        # check refuses it first ("membership_closure", test_db_admission T01). Every other row has a control.
        controls = [
            ("M1", "ALTER ROLE dpt_catalogue_reader CREATEDB", "ALTER ROLE dpt_catalogue_reader NOCREATEDB"),
            ("M7", "CREATE FUNCTION public.u03_s4_definer() RETURNS int LANGUAGE sql SECURITY DEFINER"
                   " SET search_path = pg_catalog AS 'SELECT 1'", "DROP FUNCTION public.u03_s4_definer()"),
            ("M3","GRANT CREATE ON DATABASE dpt_u03 TO dpt_catalogue_reader",
             "REVOKE CREATE ON DATABASE dpt_u03 FROM dpt_catalogue_reader"),
            ("M4", "GRANT USAGE ON SCHEMA dpt_public TO dpt_catalogue_reader",
             "REVOKE USAGE ON SCHEMA dpt_public FROM dpt_catalogue_reader"),
            ("M5", "GRANT SELECT ON TABLE dpt.users TO dpt_catalogue_reader",
             "REVOKE SELECT ON TABLE dpt.users FROM dpt_catalogue_reader"),
            ("M6", "CREATE FUNCTION dpt_guard.u03_s4_probe() RETURNS int LANGUAGE sql AS 'SELECT 1'",
             "DROP FUNCTION dpt_guard.u03_s4_probe()"),
            ("M11", None, None),   # a large object owned by the group (no ACL effect elsewhere)
        ]
        results = {}
        with self.cl.admin() as adm:
            fp_before = catalog_fingerprint(adm)
            datacl_was_null = adm.execute("SELECT datacl IS NULL FROM pg_database"
                                          " WHERE datname=current_database()").fetchone()[0]
        rt0 = self.runtime([e])
        self.assertEqual(asyncio.run(rt0.verify_all()), {e: True}, rt0.broker.refusals)    # positive control first
        for row, apply, undo in controls:
            with self.cl.admin() as adm:
                if row == "M11":
                    lo = adm.execute("SELECT lo_create(0)").fetchone()[0]
                    apply = f"ALTER LARGE OBJECT {int(lo)} OWNER TO dpt_catalogue_reader"
                    undo = f"SELECT lo_unlink({int(lo)})"
                adm.execute(apply)
            try:
                rt = self.runtime([e])                                 # a fresh process start-up
                ok = asyncio.run(rt.verify_all())[e]
                reason = rt.broker.refusals[-1][1] if rt.broker.refusals else None
                results[row] = {"bootstrap_ok": ok, "reason": reason, "state": rt.managers[e].state}
            finally:
                with self.cl.admin() as adm:
                    adm.execute(undo)
                    if row == "M3" and datacl_was_null:
                        # GRANT then REVOKE leaves an explicit ACL equal to the default where there was none
                        # (S4 run s4db3, T19 'database_acl'). Restore the representation, guarded: only when the
                        # explicit ACL is exactly acldefault, i.e. no privilege changes (disposable cluster only).
                        same = adm.execute("SELECT datacl = acldefault('d', datdba) FROM pg_database"
                                           " WHERE datname=current_database()").fetchone()[0]
                        self.assertTrue(same, "M3 undo left a non-default database ACL")
                        adm.execute("UPDATE pg_catalog.pg_database SET datacl = NULL"
                                    " WHERE datname=current_database()")
            self.assertFalse(ok, row)
            self.assertEqual(reason, "g1_" + row, results[row])
            self.assertNotEqual(rt.managers[e].state, "VERIFIED")
        with self.cl.admin() as adm:
            fp_after = catalog_fingerprint(adm)
        results["catalog_unchanged"] = fp_after["sha256"] == fp_before["sha256"]
        self.assertEqual(sorted(k for k in fp_before["json"] if fp_before["json"][k] != fp_after["json"].get(k)), [])
        rt2 = self.runtime([e])
        results["restored"] = asyncio.run(rt2.verify_all())[e]
        OBS["g1_negative_controls"] = results
        self.assertTrue(results["restored"])

    # ------------------------------------------------------------------------------------- T05 / T09 / T17 (review R6)
    def counting_acquire(self, rt) -> list:
        calls: list = []
        orig = rt.broker._acquire

        async def counted(snap, *a, **k):  # S12: forwards every argument (S11-BE-01 added the reserved slot `life`)
            calls.append(snap.load_seq)
            return await orig(snap, *a, **k)
        rt.broker._acquire = counted
        return calls

    def test_T05_stale_snapshot_refused_before_connect_current_admitted(self):
        s, _, m = self.subject("t05")
        rt = self.runtime([s])
        self.assertEqual(asyncio.run(rt.verify_all()), {s: True}, rt.broker.refusals)
        stale = rt.managers[s].verified
        m.write(binding_version=1, generation=1, state="ACTIVE")             # same generation, new record
        self.assertEqual(asyncio.run(rt.reload()), {s: True}, rt.broker.refusals)
        current = rt.managers[s].verified
        calls = self.counting_acquire(rt)
        before = len(self.backends(s))
        with self.assertRaises(SafeError):
            asyncio.run(rt.broker.run(stale, who, timeout_ms=3000))
        stale_calls = list(calls)
        self.assertEqual(asyncio.run(rt.broker.run(current, who, timeout_ms=3000)), s)
        OBS["t05"] = {"stale_state": stale.state, "stale_load_seq_lt_current": stale.load_seq < current.load_seq,
                      "acquisitions_for_stale": len(stale_calls), "acquisitions_for_current": len(calls) - len(stale_calls),
                      "backends_before": before}
        self.assertEqual(stale.state, "SUPERSEDED")
        self.assertEqual(stale_calls, [])                                     # refused before any connection
        self.assertEqual(calls, [current.load_seq])

    def test_T09_limits_refuse_before_any_acquisition(self):
        """U03-T09 in one case: the per-session in-flight limit (2), the global in-flight limit (8) and the
        rolling session read rate (30 / 60 s) each refuse the excess read in Authority.admit, so the broker is
        never reached: zero acquisitions and no new backend for the refused attempts, while the admitted reads
        of the same case do reach the database. Two subjects, because one subject holds at most 3 sessions."""
        from service.principal import admission as AD
        from service.principal.clock import ManualClock
        s, _, _ = self.subject("t09a")
        s2, _, _ = self.subject("t09b")
        clock = ManualClock()
        cfg = ServiceConfig(database=self.cl.db_config(), activation_dir=self.root, listen_host="127.0.0.1",
                            listen_port=8080, logins=(s, s2))
        rt = Runtime(cfg, clock=clock, approved=LEDGER.approved)
        self.assertEqual(asyncio.run(rt.verify_all()), {s: True, s2: True}, rt.broker.refusals)
        calls = self.counting_acquire(rt)

        def read(lease):
            try:
                return asyncio.run(rt.broker.run(rt.managers[lease.login].verified, who, timeout_ms=3000,
                                                 lease=lease))
            finally:
                rt.authority.finish(lease)

        def refused(secret, code):
            before = (len(calls), len(self.backends(s)) + len(self.backends(s2)))
            with self.assertRaises(SafeError) as cm:
                lease = rt.authority.admit(secret)
                read(lease)                                                   # reached only if admitted
            self.assertEqual(cm.exception.code, code)
            return len(calls) - before[0], len(self.backends(s)) + len(self.backends(s2)) - before[1]

        out = {}
        a, _ = rt.authority.issue_session(s)
        held = [rt.authority.admit(a) for _ in range(AD.READ_INFLIGHT_SESSION)]
        out["per_session_refused"] = refused(a, "temporarily_unavailable")
        rt.authority.finish(held.pop())
        self.assertEqual(read(rt.authority.admit(a)), s)                      # admitted: reaches the database
        rt.authority.finish(held.pop())
        sessions = [a, rt.authority.issue_session(s)[0], rt.authority.issue_session(s)[0],
                    rt.authority.issue_session(s2)[0]]
        held = [rt.authority.admit(x) for x in sessions for _ in range(AD.READ_INFLIGHT_SESSION)]
        self.assertEqual(rt.authority.reads.inflight(), AD.READ_INFLIGHT_GLOBAL)
        fresh, _ = rt.authority.issue_session(s2)
        out["global_refused"] = refused(fresh, "temporarily_unavailable")
        for lease in held:
            rt.authority.finish(lease)
        for x in sessions + [fresh]:
            rt.authority.end_session(x)
        r, _ = rt.authority.issue_session(s)
        for _ in range(AD.READ_RATE - 1):
            rt.authority.finish(rt.authority.admit(r))
        self.assertEqual(read(rt.authority.admit(r)), s)                      # the 30th read reaches the database
        out["rate_refused"] = refused(r, "rate_limited")
        clock.advance(60_001)
        self.assertEqual(read(rt.authority.admit(r)), s)                      # after the window: admitted again
        out["acquisitions_total"] = len(calls)
        OBS["t09_limits"] = out
        for k in ("per_session_refused", "global_refused", "rate_refused"):
            self.assertEqual(out[k], (0, 0), k)                               # no acquisition, no backend
        self.assertEqual(out["acquisitions_total"], 3)                        # only the three admitted reads

    def test_LO02_revoked_session_never_acquires(self):
        """SUS-1 r8 LO-02: a revoked session never reaches the database. (Named test_T09_revoked_session_never_acquires
        at ed35f19; it never covered U03-T09, whose limits are tested above.)"""
        s, _, _ = self.subject("t09")
        rt = self.runtime([s])
        self.assertEqual(asyncio.run(rt.verify_all()), {s: True}, rt.broker.refusals)
        secret, sess = rt.authority.issue_session(s)
        lease = rt.authority.admit(secret)
        calls = self.counting_acquire(rt)
        self.assertTrue(rt.authority.end_session(secret))                    # revocation in the same case
        verdict = rt.authority.authorize(lease)
        with self.assertRaises(SafeError):
            rt.authority.admit(secret)
        OBS["lo02_revoked"] = {"authorize_after_revocation": verdict, "acquisitions": len(calls),
                      "backends": len(self.backends(s))}
        self.assertEqual(verdict, "INVALIDATED")
        self.assertEqual(calls, [])                                           # the service never reached the DB
        self.assertEqual(self.backends(s), [])

    def test_T17_attribute_change_refused_through_runtime_hook(self):
        s, _, _ = self.subject("t17")
        rt = self.runtime([s])
        self.assertEqual(asyncio.run(rt.verify_all()), {s: True}, rt.broker.refusals)
        secret, sess = rt.authority.issue_session(s)
        self.assertEqual(asyncio.run(rt.broker.run(rt.managers[s].verified, who, timeout_ms=3000)), s)
        with self.cl.admin() as adm:
            adm.execute(sql.SQL("ALTER ROLE {} CREATEDB").format(sql.Identifier(s)))
        try:
            with self.assertRaises(SafeError):
                asyncio.run(rt.broker.run(rt.managers[s].verified, who, timeout_ms=3000))
            OBS["t17"] = {"refusal": rt.broker.refusals[-1][1], "stopped": rt.managers[s].stopped,
                          "session_active": sess.active}
            self.assertEqual(rt.broker.refusals[-1], (s, "attributes"))
            self.assertTrue(rt.managers[s].stopped)                           # the production hook, not a stub
            self.assertFalse(sess.active)
        finally:
            with self.cl.admin() as adm:
                adm.execute(sql.SQL("ALTER ROLE {} NOCREATEDB").format(sql.Identifier(s)))

    def test_Rq_no_authority_until_reload_bootstrap_promotes(self):
        """R-q through the runtime entry point: during Runtime.reload, while the new snapshot is UNVERIFIED and
        its bootstrap connection runs, neither issuance nor admission is possible; after promotion both are."""
        s, _, m = self.subject("rq")
        rt = self.runtime([s])
        seen: dict = {}

        async def scenario():
            self.assertEqual(await rt.verify_all(), {s: True}, rt.broker.refusals)
            secret, _ = rt.authority.issue_session(s)
            orig = rt.broker.bootstrap_verify

            async def during(mgr):
                seen["state"] = mgr.state
                for name, call in (("issue", lambda: rt.authority.issue_session(s)),
                                   ("admit", lambda: rt.authority.admit(secret))):
                    try:
                        call()
                        seen[name] = "allowed"
                    except SafeError:
                        seen[name] = "refused"
                return await orig(mgr)
            rt.broker.bootstrap_verify = during
            m.write(binding_version=1, generation=1, state="ACTIVE")
            res = await rt.reload()
            rt.broker.bootstrap_verify = orig
            new_secret_, s2 = rt.authority.issue_session(s)
            return res, s2.active, rt.authority.authorize(rt.authority.admit(new_secret_))
        res, active, verdict = asyncio.run(scenario())
        OBS["Rq_runtime"] = {**seen, "reload": list(res.values()), "after_promotion_issue": active,
                             "after_promotion_authorize": verdict}
        self.assertEqual(seen, {"state": "UNVERIFIED", "issue": "refused", "admit": "refused"})
        self.assertEqual(res, {s: True})
        self.assertTrue(active)
        self.assertEqual(verdict, "AUTHORIZED")

    # ------------------------------------------------------------------------------------- migration 009
    def test_009_refuses_preexisting_group_role(self):
        text = next(MIGRATIONS.glob("009*.sql")).read_text("utf-8").replace("\r\n", "\n")
        with self.cl.admin() as adm:
            fp = adm.execute("SELECT count(*), max(oid::bigint) FROM pg_roles").fetchone()
            with self.assertRaises(psycopg.errors.RaiseException) as cm:
                with adm.transaction():
                    adm.execute(text)
            fp2 = adm.execute("SELECT count(*), max(oid::bigint) FROM pg_roles").fetchone()
        OBS["009_preexisting"] = {"refused": True, "message_prefix": str(cm.exception).split(":")[0],
                                  "roles_unchanged": fp == fp2}
        self.assertIn("pre-existing role state is not adopted", str(cm.exception))
        self.assertEqual(fp, fp2)

    # ------------------------------------------------------------------------------------- cancellation paths
    def test_external_cancellation_of_operation(self):
        f, _, _ = self.subject("cancel-op")
        rt = self.runtime([f])

        async def scenario():
            await rt.verify_all()
            t = asyncio.ensure_future(rt.broker.run(rt.managers[f].verified, slow(10), timeout_ms=4500))
            await asyncio.sleep(0.6)
            t.cancel()
            try:
                await t
            except asyncio.CancelledError:
                return True
            return False
        cancelled = asyncio.run(scenario())
        db = rt.broker.leases[-1]
        left = self.wait_no_backend(f)
        OBS["external_cancel_operation"] = {"cancelled": cancelled, "states": db.states,
                                            "outcome": db.cancel_outcome, "backends_left": len(left)}
        self.assertTrue(cancelled)
        self.assertEqual(db.states[:3], [B.OPEN, B.CANCEL_REQUESTED, B.CANCEL_ACKED])
        self.assertEqual(db.states[-1], B.CLOSED)
        self.assertEqual(left, [])
        self.assertEqual(rt.broker._running, {})

    def test_external_cancellation_during_acquisition(self):
        g, _, _ = self.subject("cancel-acq")
        rt = self.runtime([g])
        self.assertEqual(asyncio.run(rt.verify_all()), {g: True}, rt.broker.refusals)
        n_before = len(rt.broker.leases)

        async def scenario():
            t = asyncio.ensure_future(rt.broker.run(rt.managers[g].verified, who, timeout_ms=4500))
            await asyncio.sleep(0)                                    # inside the connection attempt
            t.cancel()
            try:
                await t
            except asyncio.CancelledError:
                return True
            return False
        cancelled = asyncio.run(scenario())
        left = self.wait_no_backend(g)
        OBS["external_cancel_acquisition"] = {"cancelled": cancelled, "leases_opened": len(rt.broker.leases) - n_before,
                                              "backends_left": len(left)}
        self.assertTrue(cancelled)
        self.assertEqual(left, [])                                    # the drained connection was closed
        for db in rt.broker.leases[n_before:]:
            self.assertIn(db.states[-1], (B.CLOSED, B.DISCARDED))

    def test_late_completion_rejected(self):
        h, _, _ = self.subject("late")
        rt = self.runtime([h])
        self.assertEqual(asyncio.run(rt.verify_all()), {h: True}, rt.broker.refusals)
        real = B._now_ms
        flag = {"done": False}

        async def op(conn):
            r = await who(conn)
            flag["done"] = True                                       # completes; the clock then reads ≥ D
            return r
        with mock.patch.object(B, "_now_ms", lambda: real() + (10_000 if flag["done"] else 0)):
            with self.assertRaises(SafeError):
                asyncio.run(rt.broker.run(rt.managers[h].verified, op, timeout_ms=3000))
        OBS["late_completion"] = {"late_rejected": rt.broker.late_rejected, "states": rt.broker.leases[-1].states}
        self.assertEqual(rt.broker.late_rejected, 1)
        self.assertEqual(rt.broker.leases[-1].states[-1], B.CLOSED)


if __name__ == "__main__":
    unittest.main()
