"""B-3 H1 demonstration and U03-T42 (transport part): back-channel deadline and worker budget.

Real time, real TLS, loopback synthetic endpoints. D = admission + 4000 ms (BC-1 / E17). The suite
measures, for every fault, (a) when the awaiting coroutine finished relative to D and (b) when the
worker thread actually returned relative to D (BC-6: measured, not assumed), and asserts the bounds:
coroutine ≤ D + COROUTINE_SLACK_MS, thread ≤ D + THREAD_GRANULARITY_MS. Measurements are written to
$DPT_EVIDENCE_DIR/h1_measurements.json when that variable is set.
"""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import tempfile
import time
import unittest

from unittest import mock

from service.principal import backchannel as bcmod
from service.principal.backchannel import BackChannel, BackChannelError, build_tls_context
from service.tests.support.issuer import BacklogBlackhole, FaultServer
from service.tests.support.pki import TestCA, write_temp

D_MS = 4000
COROUTINE_SLACK_MS = 100
THREAD_GRANULARITY_MS = 250
HOST = "idp.test"

MEASUREMENTS: list = []


def _rel_ms(ns, ref_ms):
    """Observation time in ms relative to ref_ms; None when the observation does not exist."""
    return None if ns is None else round(ns / 1e6 - ref_ms, 3)


def now_ms() -> int:
    return time.monotonic_ns() // 1_000_000


class H1Demonstration(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-pki-")
        cls.ca = TestCA()
        cls.other_ca = TestCA("dpt-u03 unrelated CA")
        cls.ca_file = write_temp(cls.ca.cert_pem(), ".pem", cls.tmp)
        c, k = cls.ca.issue([HOST])
        cls.cert, cls.key = write_temp(c, ".pem", cls.tmp), write_temp(k, ".key", cls.tmp)
        c, k = cls.other_ca.issue([HOST])
        cls.wrong_ca_cert, cls.wrong_ca_key = write_temp(c, ".pem", cls.tmp), write_temp(k, ".key", cls.tmp)
        c, k = cls.ca.issue(["other-host.test"])
        cls.wrong_host_cert, cls.wrong_host_key = write_temp(c, ".pem", cls.tmp), write_temp(k, ".key", cls.tmp)
        c, k = cls.ca.issue([HOST], expired=True)
        cls.expired_cert, cls.expired_key = write_temp(c, ".pem", cls.tmp), write_temp(k, ".key", cls.tmp)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)
        out = os.environ.get("DPT_EVIDENCE_DIR")
        if out:
            with open(os.path.join(out, "h1_measurements.json"), "w") as fh:
                json.dump({"D_ms": D_MS, "coroutine_slack_ms": COROUTINE_SLACK_MS,
                           "thread_granularity_bound_ms": THREAD_GRANULARITY_MS, "cases": MEASUREMENTS}, fh, indent=1)

    def client(self, port: int, workers: int = 2) -> BackChannel:
        return BackChannel(tls_context=build_tls_context(self.ca_file),
                           address_map={(HOST, port): ("127.0.0.1", port)}, workers=workers)

    def _run_fault(self, name: str, bc: BackChannel, port: int, expected_reason: str, *, expect_full_deadline: bool):
        async def go():
            start = now_ms()
            deadline = start + D_MS
            reason = None
            try:
                await bc.fetch("POST", f"https://{HOST}:{port}/token", deadline_ms=deadline, body=b"grant_type=x",
                               headers={"Content-Type": "application/x-www-form-urlencoded"})
            except BackChannelError as exc:
                reason = exc.reason
            returned = now_ms()
            # wait for the worker thread to really return (slot released)
            for _ in range(200):
                if bc.free_slots == 2:
                    break
                await asyncio.sleep(0.02)
            return start, deadline, returned, reason
        start, deadline, returned, reason = asyncio.run(go())
        obs = bc.observations[-1]
        thread_end_ms = obs["thread_end_ns"] / 1e6
        rec = {"case": name, "reason": reason, "coroutine_return_minus_D_ms": returned - deadline,
               "thread_return_minus_D_ms": round(thread_end_ms - deadline, 3),
               "elapsed_ms": returned - start, "late_result_discarded": obs["late_discarded"],
               "slots_free_after": bc.free_slots}
        MEASUREMENTS.append(rec)
        self.assertEqual(reason, expected_reason, rec)
        self.assertLessEqual(returned - deadline, COROUTINE_SLACK_MS, rec)
        self.assertLessEqual(thread_end_ms - deadline, THREAD_GRANULARITY_MS, rec)
        self.assertEqual(bc.free_slots, 2, rec)
        if expect_full_deadline:
            self.assertGreaterEqual(returned - start, D_MS - 5, rec)
        return rec

    # ---- positive control -------------------------------------------------------------------------
    def test_00_positive_control(self):
        with FaultServer(self.cert, self.key, "ok") as srv:
            bc = self.client(srv.port)
            resp = asyncio.run(bc.fetch("GET", f"https://{HOST}:{srv.port}/jwks", deadline_ms=now_ms() + D_MS))
            self.assertEqual(resp.status, 200)
            self.assertEqual(resp.body, b'{"ok":true}')

    def test_01_proxy_environment_ignored(self):
        old = {k: os.environ.get(k) for k in ("HTTPS_PROXY", "https_proxy", "ALL_PROXY")}
        os.environ.update({"HTTPS_PROXY": "http://127.0.0.1:9", "https_proxy": "http://127.0.0.1:9",
                           "ALL_PROXY": "http://127.0.0.1:9"})
        try:
            with FaultServer(self.cert, self.key, "ok") as srv:
                resp = asyncio.run(self.client(srv.port).fetch("GET", f"https://{HOST}:{srv.port}/x",
                                                                deadline_ms=now_ms() + D_MS))
                self.assertEqual(resp.status, 200)
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    # ---- deadline faults: every phase ----------------------------------------------------------------
    def test_10_slow_connect(self):
        with BacklogBlackhole() as hole:
            self._run_fault("slow_connect", self.client(hole.port), hole.port, "deadline", expect_full_deadline=True)

    def test_11_slow_handshake(self):
        with FaultServer(self.cert, self.key, "slow_handshake") as srv:
            self._run_fault("slow_handshake", self.client(srv.port), srv.port, "deadline", expect_full_deadline=True)

    def test_12_slow_headers(self):
        with FaultServer(self.cert, self.key, "slow_headers", interval_s=0.2) as srv:
            self._run_fault("slow_headers_drip", self.client(srv.port), srv.port, "deadline", expect_full_deadline=True)

    def test_13_slow_drip_body(self):
        with FaultServer(self.cert, self.key, "drip_body", interval_s=0.2) as srv:
            self._run_fault("slow_drip_body", self.client(srv.port), srv.port, "deadline", expect_full_deadline=True)

    def test_14_no_response(self):
        with FaultServer(self.cert, self.key, "hang_after_request") as srv:
            self._run_fault("no_response", self.client(srv.port), srv.port, "deadline", expect_full_deadline=True)

    def test_15_late_response_discarded(self):
        with FaultServer(self.cert, self.key, "late_response", hold_s=4.6) as srv:
            self._run_fault("late_response_after_D", self.client(srv.port), srv.port, "deadline",
                            expect_full_deadline=True)

    # ---- immediate refusals ------------------------------------------------------------------------
    def test_20_oversized_declared(self):
        with FaultServer(self.cert, self.key, "oversize_declared") as srv:
            self._run_fault("oversize_declared", self.client(srv.port), srv.port, "oversize", expect_full_deadline=False)

    def test_21_oversized_chunked(self):
        with FaultServer(self.cert, self.key, "oversize_chunked") as srv:
            self._run_fault("oversize_chunked", self.client(srv.port), srv.port, "oversize", expect_full_deadline=False)

    def test_22_redirect_not_followed(self):
        with FaultServer(self.cert, self.key, "redirect") as srv:
            self._run_fault("redirect", self.client(srv.port), srv.port, "redirect", expect_full_deadline=False)

    def test_23_wrong_ca(self):
        with FaultServer(self.wrong_ca_cert, self.wrong_ca_key, "ok") as srv:
            self._run_fault("wrong_ca", self.client(srv.port), srv.port, "tls", expect_full_deadline=False)

    def test_24_wrong_host_name(self):
        with FaultServer(self.wrong_host_cert, self.wrong_host_key, "ok") as srv:
            self._run_fault("wrong_host_name", self.client(srv.port), srv.port, "tls", expect_full_deadline=False)

    def test_25_expired_certificate(self):
        with FaultServer(self.expired_cert, self.expired_key, "ok") as srv:
            self._run_fault("expired_certificate", self.client(srv.port), srv.port, "tls", expect_full_deadline=False)

    def test_26_unknown_host_no_dns(self):
        bc = BackChannel(tls_context=build_tls_context(self.ca_file), address_map={})
        with self.assertRaises(BackChannelError) as cm:
            asyncio.run(bc.fetch("GET", "https://localhost:443/x", deadline_ms=now_ms() + D_MS))
        self.assertEqual(cm.exception.reason, "unknown_host")

    def test_27_plain_http_refused(self):
        bc = BackChannel(tls_context=build_tls_context(self.ca_file), address_map={})
        with self.assertRaises(BackChannelError) as cm:
            asyncio.run(bc.fetch("GET", "http://idp.test:80/x", deadline_ms=now_ms() + D_MS))
        self.assertEqual(cm.exception.reason, "scheme")

    # ---- worker budget -------------------------------------------------------------------------------
    def test_30_both_workers_busy_fail_fast(self):
        with FaultServer(self.cert, self.key, "hang_after_request") as srv:
            bc = self.client(srv.port)

            async def go():
                deadline = now_ms() + D_MS
                t1 = asyncio.create_task(bc.fetch("GET", f"https://{HOST}:{srv.port}/a", deadline_ms=deadline))
                t2 = asyncio.create_task(bc.fetch("GET", f"https://{HOST}:{srv.port}/b", deadline_ms=deadline))
                await asyncio.sleep(0.3)
                busy_slots = bc.free_slots
                t0 = now_ms()
                third = None
                try:
                    await bc.fetch("GET", f"https://{HOST}:{srv.port}/c", deadline_ms=deadline)
                except BackChannelError as exc:
                    third = exc.reason
                fail_fast_ms = now_ms() - t0
                r = await asyncio.gather(t1, t2, return_exceptions=True)
                for _ in range(200):
                    if bc.free_slots == 2:
                        break
                    await asyncio.sleep(0.02)
                return busy_slots, third, fail_fast_ms, r
            busy, third, fail_fast_ms, results = asyncio.run(go())
            MEASUREMENTS.append({"case": "both_workers_busy", "third_reason": third, "fail_fast_ms": fail_fast_ms,
                                 "slots_while_busy": busy, "slots_after": bc.free_slots})
            self.assertEqual(busy, 0)
            self.assertEqual(third, "no_worker")
            self.assertLess(fail_fast_ms, 50)
            self.assertTrue(all(isinstance(r, BackChannelError) and r.reason == "deadline" for r in results))
            self.assertEqual(bc.free_slots, 2)

    def test_31_slot_held_until_thread_returns(self):
        """The awaiting coroutine gives up (cancelled) long before D; the slot stays taken until the thread
        itself returns at D (BC-4: never released when the coroutine gives up)."""
        with FaultServer(self.cert, self.key, "hang_after_request") as srv:
            bc = self.client(srv.port, workers=1)

            async def go():
                deadline = now_ms() + D_MS
                task = asyncio.create_task(bc.fetch("GET", f"https://{HOST}:{srv.port}/a", deadline_ms=deadline))
                await asyncio.sleep(0.3)
                task.cancel()
                try:
                    await task
                except asyncio.CancelledError:
                    pass
                after_cancel = bc.free_slots
                refused = None
                try:
                    await bc.fetch("GET", f"https://{HOST}:{srv.port}/b", deadline_ms=deadline)
                except BackChannelError as exc:
                    refused = exc.reason
                while bc.free_slots == 0:
                    await asyncio.sleep(0.02)
                return deadline, after_cancel, refused, now_ms()
            deadline, after_cancel, refused, released_at = asyncio.run(go())
            obs = bc.observations[-1]
            MEASUREMENTS.append({"case": "slot_held_after_cancel", "slots_after_cancel": after_cancel,
                                 "second_reason": refused, "slot_released_minus_D_ms": released_at - deadline,
                                 "late_result_discarded": obs["late_discarded"]})
            self.assertEqual(after_cancel, 0)
            self.assertEqual(refused, "no_worker")
            self.assertTrue(obs["late_discarded"])
            self.assertLessEqual(obs["thread_end_ns"] / 1e6 - deadline, THREAD_GRANULARITY_MS)


    def test_40_no_socket_leak(self):
        """H1-5: sockets closed in `finally` on every path (fd count returns to baseline)."""
        def fds():
            return len(os.listdir("/proc/self/fd"))
        baseline = fds()
        for mode in ("ok", "redirect", "oversize_declared", "oversize_chunked", "drip_body"):
            with FaultServer(self.cert, self.key, mode, interval_s=0.05) as srv:
                bc = self.client(srv.port)
                try:
                    asyncio.run(bc.fetch("POST", f"https://{HOST}:{srv.port}/t", body=b"a=b",
                                         deadline_ms=now_ms() + 1500))
                except BackChannelError:
                    pass
        for _ in range(100):
            if fds() <= baseline:
                break
            time.sleep(0.05)
        MEASUREMENTS.append({"case": "fd_leak_check", "baseline_fds": baseline, "after_fds": fds()})
        self.assertLessEqual(fds(), baseline)

    def test_50_result_acceptance_boundary(self):
        """B-3 / H1-5 (S2): result ACCEPTANCE is strict at D with no grace: a completed result whose acceptance
        step runs at exactly D (or later) is discarded, at D - 1 ns it is accepted. This is distinct from the
        measured worker-COMPLETION granularity of H1-6 (threads end by D + one operation, THREAD_GRANULARITY_MS),
        which bounds resource containment, never the acceptance of a result."""
        outcomes = {}
        for label, offset_ns in (("D_minus_1ns", -1), ("exactly_D", 0), ("D_plus_1ms", 1_000_000)):
            with FaultServer(self.cert, self.key, "ok") as srv:
                bc = self.client(srv.port)
                deadline = now_ms() + D_MS

                async def go():
                    with mock.patch.object(bcmod, "_now_ns", return_value=deadline * 1_000_000 + offset_ns):
                        try:
                            r = await bc.fetch("GET", f"https://{HOST}:{srv.port}/x", deadline_ms=deadline)
                            res = ("accepted", r.status)
                        except BackChannelError as exc:
                            res = ("rejected", exc.reason)
                    for _ in range(200):                      # cleanup: the slot returns with the thread
                        if bc.free_slots == 2:
                            break
                        await asyncio.sleep(0.01)
                    return res
                res = asyncio.run(go())
                outcomes[label] = {"result": res, "late_rejected": bc.late_rejected, "slots_free_after": bc.free_slots}
        MEASUREMENTS.append({"case": "result_acceptance_boundary", "outcomes": outcomes})
        self.assertEqual(outcomes["D_minus_1ns"]["result"], ("accepted", 200))
        self.assertEqual(outcomes["exactly_D"]["result"], ("rejected", "deadline"))
        self.assertEqual(outcomes["D_plus_1ms"]["result"], ("rejected", "deadline"))
        self.assertEqual([o["late_rejected"] for o in outcomes.values()], [0, 1, 1])
        self.assertTrue(all(o["slots_free_after"] == 2 for o in outcomes.values()))

    # ---- S4 (independent review R7) -------------------------------------------------------------------
    async def _await_free(self, bc, want: int, limit_s: float = 5.0) -> int:
        t0 = now_ms()
        while bc.free_slots != want and now_ms() - t0 < limit_s * 1000:
            await asyncio.sleep(0.002)
        return now_ms()

    def test_60_stalled_send_bounded_by_D(self):
        """H1-3: a send that blocks (the peer never reads; TLS established) gets only the remaining time, so the
        worker ends at D + one operation; the result is never accepted; the slot returns after the thread has
        exited, within the 250 ms containment bound (cleanup only, no acceptance grace)."""
        body = b"x" * (64 * 1024 * 1024)
        with FaultServer(self.cert, self.key, "stall_read", hold_s=8.0) as srv:
            bc = self.client(srv.port)

            async def go():
                deadline = now_ms() + D_MS
                reason = None
                try:
                    await bc.fetch("POST", f"https://{HOST}:{srv.port}/token", deadline_ms=deadline, body=body,
                                   headers={"Content-Type": "application/x-www-form-urlencoded"})
                except BackChannelError as exc:
                    reason = exc.reason
                returned = now_ms()
                freed = await self._await_free(bc, 2)
                return deadline, reason, returned, freed
            deadline, reason, returned, freed = asyncio.run(go())
        obs = bc.observations[-1]
        rec = {"case": "stalled_send", "reason": reason, "coroutine_return_minus_D_ms": returned - deadline,
               "thread_return_minus_D_ms": round(obs["thread_end_ns"] / 1e6 - deadline, 3),
               "thread_exit_minus_D_ms": _rel_ms(obs.get("thread_exit_ns"), deadline),
               "slot_free_minus_D_ms": freed - deadline, "slots_free_after": bc.free_slots}
        MEASUREMENTS.append(rec)
        self.assertEqual(reason, "deadline", rec)
        self.assertLessEqual(returned - deadline, COROUTINE_SLACK_MS, rec)
        self.assertEqual(bc.free_slots, 2, rec)
        self.assertEqual(bc.late_rejected, 0, rec)
        self.assertIsNotNone(obs.get("thread_exit_ns"), rec)           # the slot release is tied to thread exit
        self.assertLessEqual(obs["thread_exit_ns"] / 1e6 - deadline, THREAD_GRANULARITY_MS, rec)

    def test_61_thread_start_failure_restores_slot(self):
        """A worker that cannot be started gives its slot back at once and the call fails fast."""
        with FaultServer(self.cert, self.key, "ok") as srv:
            bc = self.client(srv.port)
            with mock.patch.object(bcmod.threading.Thread, "start", side_effect=RuntimeError("can't start new thread")):
                with self.assertRaises(BackChannelError) as cm:
                    asyncio.run(bc.fetch("GET", f"https://{HOST}:{srv.port}/x", deadline_ms=now_ms() + D_MS))
            self.assertEqual(cm.exception.reason, "no_worker")
            self.assertEqual((bc.free_slots, bc.start_failures), (2, 1))

            async def after():
                r = await bc.fetch("GET", f"https://{HOST}:{srv.port}/x", deadline_ms=now_ms() + D_MS)
                await self._await_free(bc, 2)
                return r.status
            self.assertEqual(asyncio.run(after()), 200)            # the restored slot is really usable
        MEASUREMENTS.append({"case": "thread_start_failure", "slots_after": bc.free_slots,
                             "start_failures": bc.start_failures})

    def test_62_two_workers_stalled_cleanup(self):
        """Both workers blocked in a send at the same time: both end by D + one operation, both slots return
        after their threads exit, within the containment bound."""
        body = b"x" * (64 * 1024 * 1024)
        with FaultServer(self.cert, self.key, "stall_read", hold_s=8.0) as srv:
            bc = self.client(srv.port)

            async def go():
                deadline = now_ms() + D_MS

                async def one(path):
                    try:
                        await bc.fetch("POST", f"https://{HOST}:{srv.port}/{path}", deadline_ms=deadline, body=body)
                    except BackChannelError as exc:
                        return exc.reason
                    return "accepted"
                reasons = await asyncio.gather(one("a"), one("b"))
                returned = now_ms()
                freed = await self._await_free(bc, 2)
                return deadline, reasons, returned, freed
            deadline, reasons, returned, freed = asyncio.run(go())
        obs = list(bc.observations)[-2:]
        rec = {"case": "two_workers_stalled", "reasons": reasons, "coroutines_return_minus_D_ms": returned - deadline,
               "threads_exit_minus_D_ms": [_rel_ms(o.get("thread_exit_ns"), deadline) for o in obs],
               "slots_free_minus_D_ms": freed - deadline, "slots_free_after": bc.free_slots}
        MEASUREMENTS.append(rec)
        self.assertEqual(reasons, ["deadline", "deadline"], rec)
        self.assertLessEqual(returned - deadline, COROUTINE_SLACK_MS, rec)
        self.assertEqual(bc.free_slots, 2, rec)
        for o in obs:
            self.assertIsNotNone(o.get("thread_exit_ns"), rec)
            self.assertLessEqual(o["thread_exit_ns"] / 1e6 - deadline, THREAD_GRANULARITY_MS, rec)

    def test_63_slot_held_until_actual_thread_exit(self):
        """BC-4 exactness: the outcome is posted just before the worker returns; a worker that is still alive
        after posting keeps its slot until it has really exited (is_alive() False)."""
        linger_s = 0.2

        class LingeringThread(bcmod.threading.Thread):
            def run(self):
                super().run()
                time.sleep(linger_s)                                # alive after the outcome was posted

        with FaultServer(self.cert, self.key, "ok") as srv:
            bc = self.client(srv.port, workers=1)

            async def go():
                with mock.patch.object(bcmod.threading, "Thread", LingeringThread):
                    r = await bc.fetch("GET", f"https://{HOST}:{srv.port}/x", deadline_ms=now_ms() + D_MS)
                got = now_ms()
                held = bc.free_slots
                freed = await self._await_free(bc, 1)
                return r.status, held, freed - got
            status, held_after_result, freed_after_ms = asyncio.run(go())
        obs = bc.observations[-1]
        rec = {"case": "slot_until_exit", "status": status, "slots_right_after_result": held_after_result,
               "slot_free_after_result_ms": freed_after_ms,
               "exit_minus_post_ms": _rel_ms(obs.get("thread_exit_ns"), obs["thread_end_ns"] / 1e6)}
        MEASUREMENTS.append(rec)
        self.assertEqual(status, 200)
        self.assertEqual(held_after_result, 0, rec)                 # still held: the thread has not exited
        self.assertGreaterEqual(freed_after_ms, linger_s * 1000 * 0.75, rec)
        self.assertIsNotNone(obs.get("thread_exit_ns"), rec)
        self.assertGreaterEqual(obs["thread_exit_ns"] - obs["thread_end_ns"], int(linger_s * 1e9 * 0.75), rec)


if __name__ == "__main__":
    unittest.main()
