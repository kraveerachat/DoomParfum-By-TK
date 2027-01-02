"""S7 regressions for the independent S6 split review, Scope C remaining C1 issue (medium):

"In `service/app.py`, the request-deadline wait can consume D plus the acknowledgement period. The fallback can
calculate another minimum full period after D, and the finally block starts its own full timed drain. Thus the code
cannot guarantee its stated single D-plus-cleanup bound in the no-disconnect path. [...] Use one monotonic absolute
cleanup cutoff and pass only remaining time to every post-deadline wait. Test that the handler cannot consume a
second full drain period while preserving late-issuance prevention, child-owned accounting and cancellation
propagation."

Bound under test: the callback handler returns no later than ONE absolute cutoff, fixed when the handler starts:
cutoff = start + (D - now) + CALLBACK_DRAIN_MS. Every post-deadline wait (the first wait, the protocol-anomaly
fallback and the teardown drain) receives only the time left before that cutoff.

The child used here ignores EVERY cancellation (it catches CancelledError in a loop) until a fixed wall-clock end
far beyond the cutoff. It is therefore never treated as stopped: the tests assert it is still alive when the handler
returns, that it cannot issue a session afterwards, and that its own AD-4 conversion runs when it finally ends.

The margins are chosen so the former behaviour fails: with D = 100 ms and drain = 300 ms the former code returns at
about D + 2 x drain = 700 ms (no-disconnect path) or later (anomaly fallback), the bound asserted is
D + drain + 150 ms = 550 ms, and the child keeps running until 1.5 s.

Each case runs the whole ASGI application (U03Service -> FastAPI -> endpoint -> callback) as one asyncio task, with
ManualClock and the synthetic in-process issuer; no network, no database."""
from __future__ import annotations

import asyncio
import time
import unittest
from unittest import mock

from service import app as appmod
from service.principal import oidc as O
from service.tests import test_oidc_routes as R
from service.tests.test_s4_routes import txn_cookie
from service.tests.test_s5_callback_teardown import active_sessions, quiet_receive, scope_for

OBS: dict = {}

D_MS = 100          # request deadline (frozen ManualClock -> a real 100 ms wait_for timeout)
DRAIN_MS = 300      # cancellation-acknowledgement / cleanup budget under test
MARGIN_S = 0.15     # scheduling margin; must stay well below DRAIN_MS so a second drain period cannot pass
CHILD_END_S = 1.5   # the non-cooperative child keeps running until this long after it starts


def other_tasks():
    return [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]


def anomaly_receive(at_s: float):
    """The (empty) request message, then, `at_s` seconds later, a second `http.request`: a protocol anomaly of the
    caller after the body is complete. `_watch_disconnect` stops watching (False) without a disconnect."""
    msgs = [{"type": "http.request", "body": b"", "more_body": False}]

    async def receive():
        if msgs:
            return msgs.pop(0)
        await asyncio.sleep(at_s)
        return {"type": "http.request", "body": b"", "more_body": False}
    return receive


class _Stubborn:
    """A child exchange that ignores every cancellation until a fixed wall-clock end."""

    def __init__(self):
        self.events: list[str] = []
        self.cancels = 0

    async def __call__(self):
        self.events.append("exchange_started")
        end = time.monotonic() + CHILD_END_S
        while True:
            left = end - time.monotonic()
            if left <= 0:
                break
            try:
                await asyncio.sleep(left)
            except asyncio.CancelledError:
                self.cancels += 1          # ignored: non-cooperative
        self.events.append("exchange_returned")


class S7_AbsoluteCleanupCutoff(unittest.TestCase):

    def _run(self, receive_factory, hook, name):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        e.hook = hook
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            t0 = time.monotonic()
            await e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q), receive_factory(), send)
            handler_s = time.monotonic() - t0
            alive_at_end = len(other_tasks())
            sessions_at_end = len(active_sessions(e))
            for _ in range(600):                      # let the child finish on its own
                if not other_tasks() and rec.state != O.IN_EXCHANGE:
                    break
                await asyncio.sleep(0.005)
            await asyncio.sleep(0.02)
            return handler_s, alive_at_end, sessions_at_end, len(other_tasks())
        with mock.patch.object(O, "REQUEST_DEADLINE_MS", D_MS), \
                mock.patch.object(appmod, "CALLBACK_DRAIN_MS", DRAIN_MS, create=True), \
                mock.patch.object(e.authority, "issue_session", wraps=e.authority.issue_session) as issue:
            handler_s, alive_at_end, sessions_at_end, alive_after = asyncio.run(scenario())
        obs = {"handler_s": round(handler_s, 3), "bound_s": round((D_MS + DRAIN_MS) / 1000 + MARGIN_S, 3),
               "former_minimum_s": round((D_MS + 2 * DRAIN_MS) / 1000, 3),
               "alive_at_handler_end": alive_at_end, "alive_after_child_end": alive_after,
               "events": getattr(hook, "events", None), "cancels_ignored": getattr(hook, "cancels", None),
               "record": rec.state, "issue_calls": issue.call_count,
               "failures": e.tx.admission.failures, "outstanding": e.tx.admission.outstanding,
               "sessions_at_handler_end": sessions_at_end, "sessions_after": len(active_sessions(e)),
               "sent_status": sent[0]["status"] if sent else None,
               "set_cookie": R.hget(sent[0]["headers"], b"set-cookie") if sent else None}
        OBS[name] = obs
        return obs

    def _assert_safe_failure(self, obs):
        self.assertEqual((obs["sent_status"], obs["set_cookie"]), (401, []), obs)      # AT-08, no cookie
        self.assertEqual(obs["issue_calls"], 0, obs)                                   # late result rejected
        self.assertEqual((obs["sessions_at_handler_end"], obs["sessions_after"]), (0, 0), obs)
        self.assertEqual(obs["record"], O.FAILED, obs)                                 # child-owned AD-4 ran
        self.assertEqual((obs["failures"], obs["outstanding"]), (1, 0), obs)
        self.assertEqual(obs["alive_after_child_end"], 0, obs)

    def test_deadline_non_cooperative_child_single_cutoff(self):
        """No disconnect: the handler returns by D + drain, not D + 2 x drain, and does not wait for the child."""
        hook = _Stubborn()
        obs = self._run(quiet_receive, hook, "deadline_single_cutoff")
        self.assertLess(obs["handler_s"], obs["bound_s"], obs)
        self.assertGreaterEqual(obs["handler_s"], D_MS / 1000, obs)                    # not before D
        self.assertEqual(obs["alive_at_handler_end"], 1, obs)                          # child NOT assumed stopped
        self.assertGreaterEqual(obs["cancels_ignored"], 1, obs)                        # cancellation propagated
        self.assertEqual(hook.events, ["exchange_started", "exchange_returned"])
        self._assert_safe_failure(obs)

    def test_anomaly_fallback_after_deadline_does_not_restart_the_budget(self):
        """The watcher stops after D (protocol anomaly). The former fallback recomputed a fresh full period from that
        moment and the drain added another; with one cutoff the handler still returns by D + drain."""
        hook = _Stubborn()
        anomaly_at = (D_MS + DRAIN_MS / 2) / 1000                                      # after D, before cutoff
        obs = self._run(lambda: anomaly_receive(anomaly_at), hook, "anomaly_fallback_single_cutoff")
        obs["anomaly_at_s"] = anomaly_at
        self.assertLess(obs["handler_s"], obs["bound_s"], obs)
        self.assertEqual(obs["alive_at_handler_end"], 1, obs)
        self._assert_safe_failure(obs)

    def test_cooperative_child_still_drains_completely_before_cutoff(self):
        """Negative control: a child that honours cancellation is drained within the time left; nothing survives."""
        events = []

        async def pending_exchange():
            events.append("exchange_started")
            await asyncio.sleep(5)
        obs = self._run(quiet_receive, pending_exchange, "cooperative_deadline")
        self.assertLess(obs["handler_s"], obs["bound_s"], obs)
        self.assertEqual(obs["alive_at_handler_end"], 0, obs)
        self._assert_safe_failure(obs)


class S7_DrainUsesRemainingTime(unittest.TestCase):
    """Unit level: the teardown drain waits only until the given absolute cutoff and never raises."""

    def test_drain_past_cutoff_returns_without_a_new_period(self):
        async def scenario():
            loop = asyncio.get_running_loop()
            stop = asyncio.Event()

            async def stubborn():
                while not stop.is_set():
                    try:
                        await asyncio.sleep(10)
                    except asyncio.CancelledError:
                        pass
            work = asyncio.ensure_future(stubborn())
            watcher = asyncio.ensure_future(asyncio.sleep(10))
            await asyncio.sleep(0)
            try:
                t0 = time.monotonic()
                with mock.patch.object(appmod, "CALLBACK_DRAIN_MS", 5000, create=True):
                    await appmod._drain_callback(work, watcher, loop.time() - 1)      # cutoff already passed
                elapsed = time.monotonic() - t0
                state = (work.done(), watcher.cancelled() or watcher.done())
            finally:
                stop.set()                     # always release the stubborn task (asyncio.run cancels and gathers)
                watcher.cancel()
                work.cancel()
                await asyncio.wait({work, watcher}, timeout=1)
            return elapsed, state
        elapsed, (work_done, watcher_done) = asyncio.run(scenario())
        OBS["drain_past_cutoff"] = {"elapsed_s": round(elapsed, 3), "work_done": work_done}
        self.assertLess(elapsed, 0.1)
        self.assertFalse(work_done)            # not reported as stopped


def tearDownModule():
    from service.tests.support.dbharness import evidence
    try:
        evidence("s7_deadline_cutoff.json", OBS)
    except Exception:  # noqa: BLE001 - evidence directory absent outside the disposable run
        pass


if __name__ == "__main__":
    unittest.main()
