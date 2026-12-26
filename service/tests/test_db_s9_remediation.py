"""S9 (Post-PR42 independent review): disposable PostgreSQL 16.16 checks of the corrected source.

* F5: the start-up M7 repetition compares the exact fixed configuration of `dpt_guard.principal_id()`. Negative
  control: an unexpected fixed value (`search_path=pg_catalog,pg_temp`) refuses the bootstrap with `g1_M7`, and an
  ordinary operation is then refused before any connection is opened. The shipped definition is restored byte-exactly
  and the catalog fingerprint is unchanged. The stored form of the shipped value is recorded.
* F2: on the real driver, an operation whose request deadline is already reached after the admission phases is
  never started (no statement of the operation reaches the server).
Disposable resources only; the approved LOGIN set comes from the provisioning ledger."""
from __future__ import annotations

import asyncio
import os
import shutil
import tempfile
import unittest
from unittest import mock

from service.app import Runtime
from service.config import ServiceConfig
from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.support.dbharness import Cluster, catalog_fingerprint, evidence, requires_db, unique_login
from service.tests.support.ledger import LEDGER
from service.tests.test_db_integrated import Mount

OBS: dict = {}
PROC = "dpt_guard.principal_id()"


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class S9Remediation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-s9-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)

    @classmethod
    def tearDownClass(cls):
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("s9_remediation.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        return login

    def runtime(self, logins) -> Runtime:
        cfg = ServiceConfig(database=self.cl.db_config(), activation_dir=self.root, listen_host="127.0.0.1",
                            listen_port=8080, logins=tuple(logins))
        return Runtime(cfg, approved=LEDGER.approved)

    def proconfig(self, adm):
        return adm.execute("SELECT proconfig FROM pg_catalog.pg_proc WHERE oid = %s::regprocedure",
                           (PROC,)).fetchone()[0]

    def test_F5_m7_refuses_an_unexpected_fixed_value(self):
        login = self.subject("s9m7")
        with self.cl.admin() as adm:
            shipped = self.proconfig(adm)
            fp_before = catalog_fingerprint(adm)
        rec = {"shipped_proconfig": shipped}
        self.assertEqual([x.replace(" ", "") for x in shipped], [B.PRINCIPAL_ID_PROCONFIG])
        rt0 = self.runtime([login])
        self.assertEqual(asyncio.run(rt0.verify_all()), {login: True}, rt0.broker.refusals)   # positive control
        with self.cl.admin() as adm:
            adm.execute(f"ALTER FUNCTION {PROC} SET search_path = pg_catalog, pg_temp")
            rec["negative_proconfig"] = self.proconfig(adm)
        try:
            rt = self.runtime([login])
            ok = asyncio.run(rt.verify_all())[login]
            reason = rt.broker.refusals[-1][1] if rt.broker.refusals else None
            snap = rt.managers[login].verified
            acquired = []
            orig = rt.broker._acquire

            async def counting(s, *a, **k):
                acquired.append(1)
                return await orig(s, *a, **k)
            rt.broker._acquire = counting
            target = rt.managers[login].bootstrap_target() or snap
            with self.assertRaises(SafeError):
                asyncio.run(rt.broker.run(target, lambda c: None, timeout_ms=3000))
            rec.update(bootstrap_ok=ok, reason=reason, state=rt.managers[login].state,
                       operation_connections=len(acquired))
        finally:
            with self.cl.admin() as adm:
                adm.execute(f"ALTER FUNCTION {PROC} SET search_path = pg_catalog,dpt,pg_temp")
                restored = self.proconfig(adm)
                fp_after = catalog_fingerprint(adm)
        rec["restored_proconfig"] = restored
        rec["catalog_unchanged"] = fp_after["sha256"] == fp_before["sha256"]
        OBS["F5_m7"] = rec
        self.assertFalse(ok)
        self.assertEqual(reason, "g1_M7", rec)
        self.assertNotEqual(rec["state"], "VERIFIED")
        self.assertEqual(rec["operation_connections"], 0)                # refused before any connection
        self.assertEqual(restored, shipped)
        self.assertTrue(rec["catalog_unchanged"],
                        sorted(k for k in fp_before["json"] if fp_before["json"][k] != fp_after["json"].get(k)))
        rt2 = self.runtime([login])
        self.assertEqual(asyncio.run(rt2.verify_all()), {login: True})   # restored positive control

    def test_F2_operation_never_starts_after_D_on_the_real_driver(self):
        login = self.subject("s9dl")
        rt = self.runtime([login])
        self.assertEqual(asyncio.run(rt.verify_all()), {login: True}, rt.broker.refusals)
        snap = rt.managers[login].verified
        started = []

        async def op(conn):
            started.append(1)
            await conn.execute("SELECT 1")
        orig = rt.broker._checks

        async def slow_checks(conn, s, *, bootstrap):
            await orig(conn, s, bootstrap=bootstrap)
            await asyncio.sleep(0.6)                                     # the checks end after D
        rt.broker._checks = slow_checks
        with self.assertRaises(SafeError):
            asyncio.run(rt.broker.run(snap, op, timeout_ms=400))
        db = rt.broker.leases[-1]
        OBS["F2_real_driver"] = {"operation_started": len(started), "db_lease_states": db.states}
        self.assertEqual(started, [])
        self.assertIn(db.states[-1], (B.CLOSED, B.DISCARDED))
        self.assertEqual(rt.managers[login].state, "VERIFIED")           # a deadline is not a refusal
        self.assertNotIn((login, snap.load_seq), rt.broker.stopped)


if __name__ == "__main__":
    unittest.main()
