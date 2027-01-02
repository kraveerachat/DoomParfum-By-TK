"""U03-T36 with genuine process termination and restart (S5; S4 focused delta review, "T36: demonstrate real
process restart across the required boundaries").

At every R1 to R8 boundary of U03 r7 §5A, including between R1 (a) and (b) and inside R8, the running service
process (support/t36_child.py: a separate OS process that builds the production `Runtime` exactly as `main()`
does, with the production logging configuration and DG-1 diagnostics on stderr) is killed with SIGKILL, and a
new process is started against the same mount, ledger and database. Asserted for each boundary:

* the killed process is gone (exit by SIGKILL) and none of its database backends survives it;
* the new process's start-up state matches the §5A restart table: admissible only before R1 and after R8 (c);
  never VERIFIED without the operator's record and marker; never activated by a mounted secret alone; every
  stale secret refused by the server;
* a second subject B, configured in the same process, is admissible after every restart (no cross-subject loss);
* U03-T15: the killed process's stdout and stderr contain DG-1 diagnostics only and no forbidden content.

Additionally (crash during work): a process killed while its statement is running leaves a backend that ends
with the statement; the time is recorded (PostgreSQL detects the lost client when it next reads from it,
since `client_connection_check_interval` is 0 by default). The next process starts unaffected.

Stated scope: the HTTP layer of `main()` is not inside this process (U03-T39 starts the runtime image itself). The
operator steps are the simulated operator of support/operator.py under the ACCEPTED rule ``r7``; no live
server, no live rotation."""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

from service.principal.session import new_secret
from service.tests.support import t15
from service.tests.support.dbharness import Cluster, evidence, requires_db, unique_login
from service.tests.support.ledger import LEDGER
from service.tests.support.operator import Operator
from service.tests.test_db_integrated import Mount, set_timeout

OBS: dict = {"boundaries": []}
DG1 = {"start", "config_valid", "config_invalid", "counters", "health", "stop", "startup_refused"}


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class T36_ProcessRestart(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-s5t36-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)
        cls.ledger = os.path.join(cls.tmp, "ledger.jsonl")
        set_timeout(cls.cl, 2)
        cls.proc = None

    @classmethod
    def tearDownClass(cls):
        if cls.proc is not None and cls.proc.poll() is None:
            cls.proc.kill()
            cls.proc.wait(10)
        with cls.cl.admin() as c:
            c.execute("ALTER SYSTEM RESET authentication_timeout")
            c.execute("SELECT pg_reload_conf()")
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("s5_t36_process_restart.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        return login, secret, m

    def backend_alive(self, pid) -> bool:
        with self.cl.admin() as c:
            return bool(c.execute("SELECT 1 FROM pg_stat_activity WHERE pid=%s", (pid,)).fetchone())

    # -- one service process ------------------------------------------------------------------------------
    def start(self, logins: list, tag: str, hold: float | None = None, extra: dict | None = None) -> dict:
        spec = os.path.join(self.tmp, f"spec-{tag}.json")
        report = os.path.join(self.tmp, f"report-{tag}.json")
        self.report_path = report
        with open(spec, "w", encoding="utf-8") as fh:
            json.dump({"root": self.root, "logins": logins, "approved": sorted(LEDGER.approved()), "hold": hold,
                       **(extra or {})}, fh)
        self.out = open(os.path.join(self.tmp, f"stdout-{tag}"), "w+b")
        self.err = open(os.path.join(self.tmp, f"stderr-{tag}"), "w+b")
        type(self).proc = subprocess.Popen([sys.executable, "-B", "-m", "service.tests.support.t36_child", spec, report],
                                           cwd="/app", stdout=self.out, stderr=self.err, stdin=subprocess.DEVNULL)
        end = time.monotonic() + 30
        while not os.path.exists(report):
            if self.proc.poll() is not None:
                self.fail(f"service process exited early at {tag}: {self.proc.returncode}")
            if time.monotonic() > end:
                self.fail(f"no report at {tag}")
            time.sleep(0.05)
        with open(report, encoding="utf-8") as fh:
            return json.load(fh)

    def kill(self, rep: dict, tag: str) -> dict:
        """SIGKILL the running process; its backends must not survive it (idle ones end at once)."""
        pid = self.proc.pid
        self.assertEqual(rep["pid"], pid)
        os.kill(pid, signal.SIGKILL)
        rc = self.proc.wait(10)
        self.assertEqual(rc, -signal.SIGKILL, tag)
        pids = [e["backend_pid"] for e in rep["logins"].values() if e.get("backend_pid")]
        held = [e["held_backend_pid"] for e in rep["logins"].values() if e.get("held_backend_pid")]
        t0 = time.monotonic()
        gone_after = {}
        while time.monotonic() - t0 < 15 and len(gone_after) < len(pids) + len(held):
            for b in pids + held:
                if b not in gone_after and not self.backend_alive(b):
                    gone_after[b] = round(time.monotonic() - t0, 2)
            time.sleep(0.05)
        self.out.seek(0)
        self.err.seek(0)
        stdout, stderr = self.out.read().decode("utf-8", "replace"), self.err.read().decode("utf-8", "replace")
        self.out.close()
        self.err.close()
        lines = [ln for ln in (stdout + stderr).splitlines() if ln.strip()]
        dg1_only = all(ln.startswith("{") and json.loads(ln).get("diag") in DG1 for ln in lines)
        hits = t15.scan(stdout + stderr)
        res = {"exit": rc, "backends": pids, "held": held, "gone_after_s": gone_after,
               "stream_lines": len(lines), "dg1_only": dg1_only, "t15_hits": hits}
        self.assertEqual(sorted(gone_after), sorted(pids + held), (tag, res))
        self.assertTrue(dg1_only, (tag, lines[:5]))
        self.assertEqual(hits, [], tag)
        return res

    # ------------------------------------------------------------------------------------------------ T36
    def test_T36_genuine_process_restart_at_every_boundary(self):
        op = Operator(self.cl, self.ledger)
        a, a1, ma = self.subject("t36p-a")
        b, _, _ = self.subject("t36p-b")
        op.ledger(step="initial", login=a, generation=1, role_oid=ma.oid)
        logins = [a, b]
        state = {"rep": None}

        def restart(point: str, expected: bool, hold: float | None = None) -> dict:
            killed = self.kill(state["rep"], point) if state["rep"] is not None else None
            rep = self.start(logins, point, hold)
            ea, eb = rep["logins"][a], rep["logins"][b]
            row = {"point": point, "killed_previous": killed, "a": ea, "b_admissible": eb["admissible"]}
            OBS["boundaries"].append(row)
            self.assertEqual(ea["admissible"], expected, (point, ea))
            if not expected:
                self.assertNotEqual(ea["state"], "VERIFIED", point)      # never ACTIVE without record and marker
            self.assertTrue(eb["admissible"], (point, eb))              # the other subject is unaffected
            state["rep"] = rep
            return rep

        restart("before_R1", True)
        # a crash during database work: the next start-up is unaffected, the busy backend ends with its statement
        restart("before_R1_crash_while_busy", True, hold=3.0)
        restart("before_R1_after_busy_crash", True)
        anchor = op.nologin(a, "R1")
        restart("R1a_before_R1b", False)                                  # record ACTIVE, server refuses
        ma.write(binding_version=1, generation=1, state="DISABLED")
        restart("after_R1b", False)
        restart("after_R2_R3_R4", False)
        a2, _ = new_secret()
        op.rotate_secret(a, a2, 2)
        restart("after_R5", False)
        ma.write(binding_version=2, generation=2, state="DISABLED", secrets={2: a2}, activation_generation=1)
        restart("during_R6", False)
        ma.write(binding_version=2, generation=2, state="ACTIVE", activation_generation=1)
        rep = restart("during_R6_active_record_out_of_step", False)
        self.assertEqual(rep["logins"][a]["reason"], "mismatch")
        ma.write(binding_version=2, generation=2, state="DISABLED")
        restart("after_R6", False)
        op.fence(a, anchor)
        restart("after_R7", False)
        op.reenable(a, a2, a1, 2, interrupt=True)                         # R8 (a) only
        restart("R8a_before_R8b", False)
        with self.cl.connect_as(a, a2):
            pass                                                          # (b) the new secret is accepted
        try:
            self.cl.connect_as(a, a1).close()
            old = "accepted"
        except Exception:  # noqa: BLE001
            old = "refused"
        self.assertEqual(old, "refused")                                  # the stale secret: refused by the server
        restart("R8b_before_R8c", False)
        saved = dict(ma.secrets)
        stale = Mount(self.root, a, ma.oid, ma.actor, ma.subject)
        stale.secrets = {1: a1}
        stale.record_version = 50
        stale.write(binding_version=1, generation=1, state="ACTIVE")
        rep = restart("stale_generation_1_mount", False)                  # coherent stale mount: refused by server
        OBS["stale_mount_outcome"] = rep["logins"][a]["outcome"]
        ma.secrets = saved
        ma.record_version = 60
        ma.write(binding_version=2, generation=2, state="ACTIVE", kind="rotation")   # R8 (c)
        restart("after_R8c", True)
        OBS["final_kill"] = self.kill(state["rep"], "final")
        state["rep"] = None
        type(self).proc = None
        busy = [r for r in OBS["boundaries"] if r["point"] == "before_R1_after_busy_crash"][0]["killed_previous"]
        OBS["busy_backend_end_after_kill_s"] = busy["gone_after_s"]
        OBS["stale_old_secret_probe"] = old
        self.assertEqual(len(busy["held"]), 2)                            # A and B were each busy when killed


    # ------------------------------------------------------------------------- T36, S7: R2 / R3 / R4 separately
    def test_T36_separate_R2_R3_R4_kill_and_restart(self):
        """S7 (S6 split review, T36): for each of R2 (session revocation), R3 (cancellation) and R4 (connection
        close/discard) a real service process holding an authorized lease of subject A is driven through R1 (a)
        NOLOGIN, R1 (b) record DISABLED and the production reload signal (SIGHUP), frozen right after that one step
        (support/t36_child.py), and killed with SIGKILL there. Asserted at each boundary: the observed lease and
        session state is exactly that step's; the process is gone and none of its backends survives it (after the
        operator's R4 sweep, recorded); the restarted process finds A not admissible and never VERIFIED (restart
        table R-b: record DISABLED, LOGIN NOLOGIN), and subject B, configured in the same process, admissible.
        Interrupted or ambiguous R8 recovery is NOT covered here: it depends on the W-R7 successor (OD-W7-2) and
        an effective rule (AMENDMENT-DEPENDENT)."""
        from service.principal import broker as BR
        op = Operator(self.cl, self.ledger)
        b, _, _ = self.subject("t36s7-b")
        OBS["s7_boundaries"] = []
        expect = {
            "R2": lambda m: (m["sessions_active"] == 0 and m["auth_lease_state"] != "AUTHORIZED"
                             and m["db_lease_states"][-1] == BR.OPEN),
            "R3": lambda m: (m["db_lease_states"][-1] in (BR.CANCEL_ACKED, BR.DISCARDED)
                             and BR.CANCEL_REQUESTED in m["db_lease_states"] and BR.CLOSED not in m["db_lease_states"]),
            "R4": lambda m: m["db_lease_states"][-1] in (BR.CLOSED, BR.DISCARDED),
        }
        for point in ("R2", "R3", "R4"):
            a, _, ma = self.subject(f"t36s7-{point.lower()}")
            op.ledger(step="initial", login=a, generation=1, role_oid=ma.oid)
            tag = f"s7-{point}"
            rep = self.start([a, b], tag, extra={"lease_for": a, "lease_hold": 4.0, "pause": point})
            self.assertTrue(rep["logins"][a]["admissible"] and rep["logins"][b]["admissible"], rep)
            self.assertEqual(rep["s7"]["lease_authorized"], "AUTHORIZED", rep)
            pause = self.report_path + ".pause"
            op.nologin(a, "R1")                                            # R1 (a)
            ma.write(binding_version=1, generation=1, state="DISABLED")    # R1 (b)
            os.kill(self.proc.pid, signal.SIGHUP)                          # the reload signal
            end = time.monotonic() + 15
            while not os.path.exists(pause):
                self.assertIsNone(self.proc.poll(), (point, "process ended before the boundary"))
                self.assertLess(time.monotonic(), end, (point, "boundary not reached"))
                time.sleep(0.02)
            with open(pause, encoding="utf-8") as fh:
                seen = json.load(fh)
            self.assertEqual(seen["point"], point)
            self.assertTrue(expect[point](seen), (point, seen))
            killed = self.kill(rep, tag)                                   # SIGKILL at the boundary
            self.assertTrue(rep["s7"].get("db_backend_pid"), rep)            # the held statement was running
            with self.cl.admin() as c:                                     # R4 operator part (T2 sweep), recorded
                swept = [r[0] for r in c.execute(
                    "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE usename=%s", (a,)).fetchall()]
            end = time.monotonic() + 10
            while True:                                                    # no backend of A remains after it
                with self.cl.admin() as c:
                    left = c.execute("SELECT count(*) FROM pg_stat_activity WHERE usename=%s", (a,)).fetchone()[0]
                if left == 0 or time.monotonic() > end:
                    break
                time.sleep(0.05)
            after = self.start([a, b], tag + "-restart")
            ea, eb = after["logins"][a], after["logins"][b]
            row = {"point": point, "observed": seen, "killed": killed, "operator_sweep_terminated": len(swept),
                   "a_backends_after_sweep": left, "held_backend_pid": rep["s7"]["db_backend_pid"],
                   "restart_a": ea, "restart_b_admissible": eb["admissible"], "a_nologin": op.is_nologin(a)}
            OBS["s7_boundaries"].append(row)
            self.assertFalse(ea["admissible"], row)
            self.assertNotEqual(ea["state"], "VERIFIED", row)
            self.assertTrue(op.is_nologin(a), row)
            self.assertTrue(eb["admissible"], row)
            self.assertEqual(left, 0, row)                                 # nothing of A survives kill + sweep
            self.kill(after, tag + "-restart")
            type(self).proc = None
        self.assertEqual([r["point"] for r in OBS["s7_boundaries"]], ["R2", "R3", "R4"])


if __name__ == "__main__":
    unittest.main()
