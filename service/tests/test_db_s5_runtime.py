"""S5 regressions for the S4 focused delta review, finding "R1 stale refusal can stop the current generation"
(service/principal/broker.py:238-294 at d2a5adb; U03 r7 §5 Safe failure, §5A, §7.4).

Production runtime object (`service.app.Runtime`) against the disposable PostgreSQL 16.16 database. The
supersession happens WHILE the old generation's admission checks are awaited (its connection is open and its
checks are suspended at a gate inside `Broker._checks`), which is the path the S4 test did not exercise (it
superseded only after the checks had returned). Real reloads; credential generations are rotated with ALTER
ROLE ... PASSWORD and a changed mount. Disposable resources only; every role a test creates is removed by it.

* ordinary admission of a superseded generation: no refusal hook, no stop; the successor keeps serving;
* lease-bound work of the superseded generation is cancelled by the revocation and its connection closed;
* a GENUINE server refusal observed by a superseded generation is recorded as stale and does not stop the
  successor; the successor's own connection then refuses for itself and stops the current generation;
* bootstrap verification of a superseded snapshot that refuses does not disable its successor;
* two successive generation transitions with both older generations gated: neither stops the newest one.

The approved LOGIN set comes from the independent provisioning ledger (support/ledger.py)."""
from __future__ import annotations

import asyncio
import os
import shutil
import tempfile
import unittest

from psycopg import sql

from service.app import Runtime
from service.config import ServiceConfig
from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.support.dbharness import GROUP, Cluster, evidence, new_secret, requires_db, scram_verifier, unique_login
from service.tests.support.ledger import LEDGER
from service.tests.test_db_integrated import Mount

OBS: dict = {}


def stale(rt):
    """The stale-refusal record (S5). Read defensively so that the same test is a behavioral RED on S4 code."""
    return list(getattr(rt.broker, "stale_refusals", ["<absent: S4 code>"]))


async def who(conn):
    cur = await conn.execute("SELECT session_user::text")
    return (await cur.fetchone())[0]


class Gate:
    """Suspends `Broker._checks` for chosen snapshots (by identity) after the connection is open and before the
    checks run, so another step can supersede the snapshot while its checks are awaited."""

    def __init__(self, broker) -> None:
        self.orig = broker._checks
        self.held: dict = {}      # id(snapshot) -> (reached Event, release Event)

    def hold(self, snap):
        self.held[id(snap)] = (asyncio.Event(), asyncio.Event())
        return self.held[id(snap)]

    async def checks(self, conn, snap, *, bootstrap):
        ev = self.held.get(id(snap))
        if ev is not None:
            ev[0].set()
            await ev[1].wait()
        await self.orig(conn, snap, bootstrap=bootstrap)


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class S5Supersession(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-s5rt-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)

    @classmethod
    def tearDownClass(cls):
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("s5_supersession.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        self.addCleanup(self.cl.drop_login, login)
        return login, m

    def runtime(self, logins) -> Runtime:
        cfg = ServiceConfig(database=self.cl.db_config(), activation_dir=self.root, listen_host="127.0.0.1",
                            listen_port=8080, logins=tuple(logins))
        return Runtime(cfg, approved=LEDGER.approved)

    def rotate(self, login: str, m: Mount, generation: int) -> None:
        """A credential generation change: new verifier on the server, new mounted generation (R8 (c) form)."""
        secret, _ = new_secret()
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login),
                                                                   sql.Literal(scram_verifier(secret))))
        m.write(binding_version=generation, generation=generation, state="ACTIVE", secrets={generation: secret},
                kind="rotation")

    def stray(self, add: bool) -> None:
        """A group member outside the operator's ledger: a genuine server-side `group_members` refusal."""
        name = "u03_s5_unapproved"
        with self.cl.admin() as c:
            if add:
                c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(name)))
                c.execute(sql.SQL("GRANT {} TO {}").format(sql.Identifier(GROUP), sql.Identifier(name)))
            else:
                c.execute(sql.SQL("DROP ROLE IF EXISTS {}").format(sql.Identifier(name)))

    def serves(self, rt, login) -> str:
        return asyncio.run(rt.broker.run(rt.managers[login].verified, who, timeout_ms=3000))

    # ------------------------------------------------------------------------------------------------------
    def test_superseded_during_awaited_checks_does_not_stop_successor(self):
        d, m = self.subject("s5-sup")
        rt = self.runtime([d])
        gate = Gate(rt.broker)
        rt.broker._checks = gate.checks

        async def scenario():
            self.assertEqual(await rt.verify_all(), {d: True}, rt.broker.refusals)
            old = rt.managers[d].verified
            secret, sess = rt.authority.issue_session(d)
            lease = rt.authority.admit(secret)
            rt.authority.authorize(lease)
            reached, release = gate.hold(old)
            leased = asyncio.ensure_future(rt.broker.run(old, who, timeout_ms=4500, lease=lease))
            unleased = asyncio.ensure_future(rt.broker.run(old, who, timeout_ms=4500))
            await asyncio.wait_for(reached.wait(), 3)
            for _ in range(300):                             # both connections are open
                if len([x for x in rt.broker.leases if x.state == B.OPEN]) >= 2:
                    break
                await asyncio.sleep(0.01)
            self.rotate(d, m, 2)
            reloaded = await rt.reload()                     # supersedes `old` while its checks are awaited
            new = rt.managers[d].verified
            release.set()
            out = {}
            for name, t in (("leased", leased), ("unleased", unleased)):
                try:
                    out[name] = await t
                except asyncio.CancelledError:
                    out[name] = "cancelled"
                except SafeError as exc:
                    out[name] = "safe_error:" + exc.code
            return old, new, reloaded, out, lease, sess

        old, new, reloaded, out, lease, sess = asyncio.run(scenario())
        dbl = rt.broker.leases[-2:]
        rec = {"reloaded": reloaded, "old_state": old.state, "new_generation": getattr(new, "credential_generation", None),
               "new_state": getattr(new, "state", None), "manager": rt.managers[d].state,
               "stopped": rt.managers[d].stopped, "results": out, "authority_lease": lease.state,
               "old_session_active": sess.active, "refusals": rt.broker.refusals,
               "stale_refusals": stale(rt), "old_db_leases": [x.states for x in dbl]}
        OBS["superseded_during_checks"] = rec
        self.assertEqual(reloaded, {d: True}, rec)
        self.assertEqual(old.state, "SUPERSEDED", rec)
        self.assertEqual(out["leased"], "cancelled", rec)                 # revocation cancelled the leased work
        self.assertEqual(out["unleased"], "safe_error:temporarily_unavailable", rec)
        self.assertEqual(lease.state, "INVALIDATED", rec)
        self.assertFalse(sess.active, rec)
        self.assertEqual(rt.broker.refusals, [], rec)                     # a supersession is not a refusal
        self.assertEqual(stale(rt), [], rec)
        for x in dbl:
            self.assertIn(x.states[-1], (B.CLOSED, B.DISCARDED), rec)    # old connections not kept
        self.assertEqual(rt.managers[d].state, "VERIFIED", rec)           # successor untouched
        self.assertFalse(rt.managers[d].stopped, rec)
        self.assertIs(rt.managers[d].verified, new)
        self.assertEqual(new.credential_generation, 2)
        self.assertEqual(self.serves(rt, d), d)                           # ... and keeps serving
        s2, _ = rt.authority.issue_session(d)
        self.assertTrue(rt.authority.session_status(s2))

    def test_stale_genuine_refusal_is_bound_to_its_generation(self):
        d, m = self.subject("s5-stale")
        rt = self.runtime([d])
        gate = Gate(rt.broker)
        rt.broker._checks = gate.checks
        self.addCleanup(self.stray, False)

        async def scenario():
            self.assertEqual(await rt.verify_all(), {d: True}, rt.broker.refusals)
            old = rt.managers[d].verified
            reached, release = gate.hold(old)
            t = asyncio.ensure_future(rt.broker.run(old, who, timeout_ms=4500))
            await asyncio.wait_for(reached.wait(), 3)
            self.rotate(d, m, 2)
            reloaded = await rt.reload()
            await asyncio.to_thread(self.stray, True)       # server fact appears after the successor verified
            release.set()
            try:
                await t
                res = "served"
            except SafeError as exc:
                res = "safe_error:" + exc.code
            return old, reloaded, res

        old, reloaded, res = asyncio.run(scenario())
        after_stale = {"manager": rt.managers[d].state, "stopped": rt.managers[d].stopped,
                       "refusals": list(rt.broker.refusals), "stale_refusals": list(stale(rt))}
        succ = rt.managers[d].verified
        with self.assertRaises(SafeError):                   # negative control: the successor's OWN connection
            self.serves(rt, d)                               # refuses on the same server fact ...
        rec = {"reloaded": reloaded, "old_result": res, "after_stale": after_stale,
               "after_successor_refusal": {"manager": rt.managers[d].state, "stopped": rt.managers[d].stopped,
                                           "refusals": rt.broker.refusals,
                                           "successor_state": getattr(succ, "state", None)}}
        OBS["stale_genuine_refusal"] = rec
        self.assertEqual(res, "safe_error:temporarily_unavailable", rec)
        self.assertEqual(after_stale["stale_refusals"], [(d, "group_members")], rec)
        self.assertEqual(after_stale["refusals"], [], rec)
        self.assertEqual(after_stale["manager"], "VERIFIED", rec)         # the stale refusal stopped nothing
        self.assertFalse(after_stale["stopped"], rec)
        self.assertEqual(rt.broker.refusals, [(d, "group_members")], rec)  # ... and stops the CURRENT generation
        self.assertTrue(rt.managers[d].stopped, rec)
        self.assertEqual(succ.state, "SUPERSEDED", rec)

    def test_superseded_bootstrap_refusal_does_not_disable_successor(self):
        d, m = self.subject("s5-boot")
        rt = self.runtime([d])
        gate = Gate(rt.broker)
        rt.broker._checks = gate.checks
        self.addCleanup(self.stray, False)

        async def scenario():
            first = rt.managers[d].bootstrap_target()              # UNVERIFIED generation 1
            reached, release = gate.hold(first)
            t = asyncio.ensure_future(rt.verify(d))
            await asyncio.wait_for(reached.wait(), 3)
            self.rotate(d, m, 2)
            rt.authority.reload_binding(d)                         # generation 2 replaces it, still UNVERIFIED
            second = rt.managers[d].bootstrap_target()
            await asyncio.to_thread(self.stray, True)
            release.set()
            first_ok = await t                                     # generation 1 refuses (group_members)
            await asyncio.to_thread(self.stray, False)
            second_ok = await rt.verify(d)
            return first, second, first_ok, second_ok

        first, second, first_ok, second_ok = asyncio.run(scenario())
        rec = {"first_ok": first_ok, "second_ok": second_ok, "first_state": first.state,
               "second_state": getattr(second, "state", None), "manager": rt.managers[d].state,
               "refusals": rt.broker.refusals, "stale_refusals": stale(rt)}
        OBS["superseded_bootstrap"] = rec
        self.assertIsNotNone(second, rec)
        self.assertFalse(first_ok, rec)
        self.assertEqual(stale(rt), [(d, "group_members")], rec)
        self.assertEqual(rt.broker.refusals, [], rec)
        self.assertTrue(second_ok, rec)                            # the successor was not disabled
        self.assertEqual(rt.managers[d].state, "VERIFIED", rec)
        self.assertIs(rt.managers[d].verified, second)
        self.assertEqual(self.serves(rt, d), d)

    def test_two_transitions_with_both_older_generations_gated(self):
        d, m = self.subject("s5-two")
        rt = self.runtime([d])
        gate = Gate(rt.broker)
        rt.broker._checks = gate.checks

        async def scenario():
            self.assertEqual(await rt.verify_all(), {d: True}, rt.broker.refusals)
            g1 = rt.managers[d].verified
            r1, rel1 = gate.hold(g1)
            t1 = asyncio.ensure_future(rt.broker.run(g1, who, timeout_ms=4500))
            await asyncio.wait_for(r1.wait(), 3)
            self.rotate(d, m, 2)
            self.assertEqual(await rt.reload(), {d: True})
            g2 = rt.managers[d].verified
            r2, rel2 = gate.hold(g2)
            t2 = asyncio.ensure_future(rt.broker.run(g2, who, timeout_ms=4500))
            await asyncio.wait_for(r2.wait(), 3)
            self.rotate(d, m, 3)
            self.assertEqual(await rt.reload(), {d: True})
            g3 = rt.managers[d].verified
            rel2.set()                                     # release the newer stale one first, then the oldest
            res = []
            for t, rel in ((t2, None), (t1, rel1)):
                if rel is not None:
                    rel.set()
                try:
                    res.append(await t)
                except SafeError as exc:
                    res.append("safe_error:" + exc.code)
            return g1, g2, g3, res

        g1, g2, g3, res = asyncio.run(scenario())
        rec = {"states": [g1.state, g2.state, g3.state], "generations": [g1.credential_generation,
               g2.credential_generation, g3.credential_generation], "results": res,
               "manager": rt.managers[d].state, "stopped": rt.managers[d].stopped,
               "refusals": rt.broker.refusals, "stale_refusals": stale(rt)}
        OBS["two_transitions"] = rec
        self.assertEqual(rec["states"], ["SUPERSEDED", "SUPERSEDED", "VERIFIED"], rec)
        self.assertEqual(res, ["safe_error:temporarily_unavailable"] * 2, rec)
        self.assertEqual((rt.broker.refusals, stale(rt)), ([], []), rec)
        self.assertIs(rt.managers[d].verified, g3)
        self.assertEqual(self.serves(rt, d), d)


if __name__ == "__main__":
    unittest.main()
