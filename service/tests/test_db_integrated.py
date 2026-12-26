"""U03-T08 (g) and U03-T36 against the disposable PostgreSQL 16.16 database, with the real service components:
ActivationManager over a read-only mount, Authority, and Broker (admission and bootstrap verification). The
operator steps R1 to R8 are simulated by support/operator.py under the ACCEPTED rule ``r7`` (U03 r7 §5A W-R7);
no live server is touched and no live rotation is executed.

* T08 (g): subject B stays admissible, keeps its session and its open connection, and is never terminated while
  subject A goes through R1 to R8.
* T36: a service restart (a fresh in-process stack: new ActivationManager, Authority and Broker, then bootstrap
  verification) at every R1 to R8 boundary, including between R1 (a) and (b) and inside R8, with the start-up
  state of the U03 r7 §5A restart table.

Simulation limitation (stated, not hidden): a restart here is a fresh in-process stack in the same test process,
not a process or container restart; the mount, the ledger and the database persist exactly as they would. A
crash between two writes of one step is represented by the boundary before or after that step."""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import stat
import tempfile
import time
import unittest

from psycopg import sql

from service.app import Runtime
from service.config import ServiceConfig
from service.principal import broker as B
from service.principal.activation import scope_digest
from service.principal.errors import SafeError
from service.principal.session import new_secret
from service.tests.support.dbharness import Cluster, evidence, requires_db, unique_login
from service.tests.support.ledger import LEDGER
from service.tests.support.operator import Operator

OBS: dict = {}
REFS = ["scope-1"]
ISSUER = "https://idp.test/realms/dpt"


def arun(coro):
    return asyncio.run(coro)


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


class Mount:
    """The operator-only read-only mount of one binding (binding record, activation record, secret files)."""

    def __init__(self, root: str, login: str, oid: int, actor: str, subject: str) -> None:
        self.dir = os.path.join(root, login)
        os.makedirs(self.dir, exist_ok=True)
        self.login, self.oid, self.actor, self.subject = login, oid, actor, subject
        self.secrets: dict = {}
        self.record_version = 0

    def write(self, *, binding_version: int, generation: int, state: str, secrets: dict | None = None,
              activation_generation: int | None = None, kind: str = "initial") -> None:
        if secrets:
            self.secrets.update(secrets)
        self.record_version += 1
        binding = {"schema": "dpt.binding.v1", "binding_version": binding_version, "issuer": ISSUER,
                   "subject": self.subject, "actor_ref": self.actor, "login": self.login, "role_oid": self.oid,
                   "credential_generation": generation, "scope_refs": REFS, "scope_digest": scope_digest(REFS)}
        act = {"schema": "dpt.activation.v1", "record_version": self.record_version,
               "binding_version": binding_version, "login": self.login, "role_oid": self.oid,
               "credential_generation": activation_generation or generation, "scope_digest": scope_digest(REFS),
               "state": state}
        if state == "ACTIVE":
            ev = {"r7_zero_backends": "ledger:r7", "r8_probe": "ledger:r8", "ledger": "ledger:1"}
            if kind == "rotation":
                ev["r1_nologin"] = "ledger:r1"
            act["marker"] = {"kind": kind, "evidence": ev, "recorded_at": "2026-12-06T00:00:00Z"}
        os.chmod(self.dir, 0o700)
        for name in os.listdir(self.dir):
            os.chmod(os.path.join(self.dir, name), 0o600)
            os.remove(os.path.join(self.dir, name))
        files = {"binding.json": json.dumps(binding).encode(), "activation.json": json.dumps(act).encode()}
        for gen, value in self.secrets.items():
            files[f"credential.{gen}"] = value.encode()
        for name, data in files.items():
            path = os.path.join(self.dir, name)
            with open(path, "wb") as fh:
                fh.write(data)
            os.chmod(path, 0o400)
        os.chmod(self.dir, stat.S_IRUSR | stat.S_IXUSR)

    def release(self) -> None:
        os.chmod(self.dir, 0o700)
        for name in os.listdir(self.dir):
            os.chmod(os.path.join(self.dir, name), 0o600)


class Stack:
    """One service process's U03 state, built by the production runtime object (`service.app.Runtime`, the one
    `main()` uses; S4, review R6 R-m): activation managers, the session authority, the broker and their hooks.
    The operator-approved LOGIN set is the independent provisioning ledger (never the group membership)."""

    def __init__(self, cl, root: str, logins: list, approved) -> None:
        cfg = ServiceConfig(database=cl.db_config(), activation_dir=root, listen_host="127.0.0.1",
                            listen_port=8080, logins=tuple(logins))
        self.rt = Runtime(cfg, approved=approved)
        self.authority, self.mgrs, self.broker = self.rt.authority, self.rt.managers, self.rt.broker

    def boot(self) -> dict:
        """Bootstrap verification (incl. the G1 start-up self-check) and promotion for every binding."""
        return arun(self.rt.verify_all())

    def reload(self, login: str) -> bool:
        """The operator reload entry point (SIGHUP): only bindings whose mount changed are reloaded."""
        res = arun(self.rt.reload())
        assert set(res) <= {login}, res  # no other binding is touched
        return res.get(login, False)

    def query(self, login: str) -> str:
        async def op(conn):
            cur = await conn.execute("SELECT session_user::text")
            return (await cur.fetchone())[0]
        return arun(self.broker.run(self.mgrs[login].verified, op, timeout_ms=3000))

    def admissible(self, login: str) -> bool:
        try:
            return self.query(login) == login
        except SafeError:
            return False


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class Integrated(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-int-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        # S4 (review R6): the operator-approved set is the independent provisioning ledger written when each
        # LOGIN is provisioned (support/ledger.py), never derived from the group membership under test.
        cls.approved = LEDGER.approved
        set_timeout(cls.cl, 2)

    @classmethod
    def tearDownClass(cls):
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("integrated_t08g_t36.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)                       # LOGIN (initial activation shortcut)
        self.assertIn(login, LEDGER.approved())                             # recorded by the operator
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        return login, secret, m

    # ------------------------------------------------------------------------------------------------ T08 (g)
    def test_T08g_other_subject_unaffected_through_R1_to_R8(self):
        op = Operator(self.cl, self.ledger)
        a, a1, ma = self.subject("a")
        b, b1, mb = self.subject("b")
        op.ledger(step="initial", login=a, generation=1, role_oid=ma.oid)
        st = Stack(self.cl, self.root, [a, b], self.approved)
        self.assertEqual(st.boot(), {a: True, b: True}, st.broker.refusals)
        b_secret, b_session = st.authority.issue_session(b)
        a_secret, a_session = st.authority.issue_session(a)
        held_b = self.cl.connect_as(b, b1)                                  # B's connection open throughout
        pid_b = held_b.execute("SELECT pg_backend_pid()").fetchone()[0]
        log = []

        def check_b(step):
            ok = (st.query(b) == b and st.authority.session_status(b_secret) and b_session.active
                  and st.mgrs[b].state == "VERIFIED"
                  and held_b.execute("SELECT pg_backend_pid()").fetchone()[0] == pid_b)
            log.append({"after": step, "b_ok": ok, "a_state": st.mgrs[a].state})
            self.assertTrue(ok, step)

        check_b("start")
        # S4 (review R6): A has admitted database work in flight across R1 (a) and R1 (b), so R2 to R4 act on
        # real work: the work is started first, then R1 (a) (NOLOGIN), the B check, then R1 (b) and the reload.
        anchor, r1b = arun(self._r1_with_inflight_work(st, op, a, a_secret, ma, check_b))
        self.assertEqual(r1b["reloaded"], {a: False}, r1b)
        self.assertEqual(st.mgrs[a].state, "DISABLED")
        self.assertFalse(st.admissible(a))
        check_b("R1b")
        self.assertFalse(a_session.active)                                   # R2: A's sessions revoked
        self.assertEqual(r1b["authority_lease"], "INVALIDATED", r1b)
        check_b("R2")
        self.assertTrue(r1b["cancelled"], r1b)                               # R3: cancellation of A's work
        self.assertEqual(r1b["db_states"][:3], [B.OPEN, B.CANCEL_REQUESTED, B.CANCEL_ACKED], r1b)
        self.assertEqual(r1b["db_states"][-1], B.CLOSED, r1b)                # R4: closed, never reused
        check_b("R3_R4")
        a2, _ = new_secret()
        op.rotate_secret(a, a2, 2)                                           # R5
        check_b("R5")
        ma.write(binding_version=2, generation=2, state="DISABLED", secrets={2: a2})   # R6
        st.reload(a)
        self.assertFalse(st.admissible(a))
        check_b("R6")
        checks = op.fence(a, anchor)                                         # R7 (r7): terminates A's LOGIN only
        check_b("R7")
        op.reenable(a, a2, a1, 2)                                            # R8 (a), (b)
        check_b("R8ab")
        ma.write(binding_version=2, generation=2, state="ACTIVE", kind="rotation")      # R8 (c)
        self.assertTrue(st.reload(a))
        self.assertTrue(st.admissible(a))
        check_b("R8c")
        held_b.close()
        OBS["t08g"] = {"steps": log, "b_backend_survived": True, "r7_checks": len(checks),
                       "a_inflight_at_R1b": {k: v for k, v in r1b.items() if k != "reloaded"}}

    @staticmethod
    async def _r1_with_inflight_work(st, op, a, a_secret, ma, check_b):
        lease = st.authority.admit(a_secret)
        st.authority.authorize(lease)
        opened = asyncio.Event()
        orig_open = st.broker.open

        async def open_then_signal(snap, **kw):
            res = await orig_open(snap, **kw)
            opened.set()
            return res
        st.broker.open = open_then_signal

        async def slow(conn):
            cur = await conn.execute("SELECT pg_sleep(10)")
            return await cur.fetchone()
        snap = st.mgrs[a].verified
        work = asyncio.ensure_future(st.broker.run(snap, slow, timeout_ms=4500, lease=lease))
        await asyncio.wait_for(opened.wait(), 3)
        await asyncio.sleep(0.2)                                             # the statement is running
        st.broker.open = orig_open
        anchor = await asyncio.to_thread(op.nologin, a, "R1")                # R1 (a)
        await asyncio.to_thread(check_b, "R1a")
        ma.write(binding_version=1, generation=1, state="DISABLED")          # R1 (b) record + reload signal
        t0 = time.monotonic()
        reloaded = await st.rt.reload()                                      # one runtime transition (R-m)
        cancelled = False
        try:
            await work
        except asyncio.CancelledError:
            cancelled = True
        db = [x for x in st.broker.leases if x.lease_id == lease.id][0]
        return anchor, {"reloaded": reloaded, "cancelled": cancelled, "authority_lease": lease.state,
                        "db_states": db.states, "cancel_outcome": db.cancel_outcome,
                        "ended_after_reload_ms": round((time.monotonic() - t0) * 1000, 1)}

    # ------------------------------------------------------------------------------------------------ T36
    def test_T36_restart_at_every_boundary(self):
        op = Operator(self.cl, self.ledger)
        a, a1, ma = self.subject("t36")
        op.ledger(step="initial", login=a, generation=1, role_oid=ma.oid)
        results = []

        def restart(point, expected):
            st = Stack(self.cl, self.root, [a], self.approved)               # a fresh process
            booted = st.boot()[a]
            if expected:
                self.assertTrue(booted, (point, st.broker.refusals))
            admissible = st.admissible(a)
            results.append({"point": point, "state": st.mgrs[a].state, "reason": st.mgrs[a].disabled_reason,
                            "promoted": booted, "admissible": admissible})
            self.assertEqual(admissible, expected, point)
            if not expected:
                self.assertNotEqual(st.mgrs[a].state, "VERIFIED", point)    # never ACTIVE without the record
            return st

        restart("before_R1", True)
        anchor = op.nologin(a, "R1")
        restart("R1a_before_R1b", False)                                     # record ACTIVE, server refuses
        ma.write(binding_version=1, generation=1, state="DISABLED")
        restart("after_R1b", False)
        restart("after_R2_R3_R4", False)
        a2, _ = new_secret()
        op.rotate_secret(a, a2, 2)
        restart("after_R5", False)
        # During R6: the binding record moved to generation 2 while the activation record still names 1.
        ma.write(binding_version=2, generation=2, state="DISABLED", secrets={2: a2}, activation_generation=1)
        restart("during_R6", False)
        # The same out-of-step pair with an ACTIVE record (e.g. a partial restore): refused as a mismatch.
        ma.write(binding_version=2, generation=2, state="ACTIVE", activation_generation=1)
        st = restart("during_R6_active_record_out_of_step", False)
        self.assertEqual(st.mgrs[a].disabled_reason, "mismatch")
        ma.write(binding_version=2, generation=2, state="DISABLED")
        restart("after_R6", False)
        op.fence(a, anchor)
        restart("after_R7", False)
        op.reenable(a, a2, a1, 2, interrupt=True)                            # R8 (a) only
        restart("R8a_before_R8b", False)
        with self.cl.connect_as(a, a2):
            pass                                                             # (b) new secret probe succeeds
        restart("R8b_before_R8c", False)
        # A coherent stale mount of generation 1 restored after R8 (a): the server refuses the old password.
        saved = dict(ma.secrets)
        stale = Mount(self.root, a, ma.oid, ma.actor, ma.subject)
        stale.secrets = {1: a1}
        stale.record_version = 50
        stale.write(binding_version=1, generation=1, state="ACTIVE")
        restart("stale_generation_1_mount", False)
        ma.secrets = saved
        ma.record_version = 60
        ma.write(binding_version=2, generation=2, state="ACTIVE", kind="rotation")       # R8 (c)
        restart("after_R8c", True)
        OBS["t36"] = results


if __name__ == "__main__":
    unittest.main()
