"""S5 route-level regressions for the S4 focused delta review, finding "R2 callback child can outlive its request"
(service/app.py:286-303 at d2a5adb; SUS-1 r8 AT-08, AT-17, AT-20; U03 r7 §6A AD-4).

The enclosing request is the ASGI application call itself (U03Service -> FastAPI -> endpoint -> callback), run as
one asyncio task and cancelled the way a server tears a request down. Each case asserts, separately:

* the handler's cancellation propagates (it is not converted into a response);
* the callback child is cancelled and drained before the handler returns: no task of the request survives;
* the child's own cleanup ran: the owner failure (T7, record FAILED) and the exactly-once AD-4 conversion;
* a late child completion issues no session and publishes nothing;
* a completion that issued a session before teardown is not published, and that session is revoked;
* AT-08 cookie neutrality: nothing is sent, so no Set-Cookie of any kind leaves the service.

Deterministic: ManualClock, the synthetic in-process issuer, no network. The disconnect case of S4
(test_s4_routes) stays as it is; these cases cover the enclosing-cancellation teardown it did not."""
from __future__ import annotations

import asyncio
import unittest
from unittest import mock

from service import app as appmod
from service.principal import oidc as O
from service.tests import test_oidc_routes as R
from service.tests.test_s4_routes import txn_cookie

OBS: dict = {}


def scope_for(path: str, headers, query: bytes) -> dict:
    return {"type": "http", "method": "GET", "path": path, "raw_path": path.encode(), "query_string": query,
            "headers": [(k.lower(), v) for k, v in headers]}


def quiet_receive():
    """An ASGI receive whose client stays connected (no disconnect): only an enclosing cancellation ends it."""
    msgs = [{"type": "http.request", "body": b"", "more_body": False}]

    async def receive():
        if msgs:
            return msgs.pop(0)
        await asyncio.Event().wait()   # blocks until cancelled
    return receive


def active_sessions(e) -> list:
    return [s for s in e.authority.sessions.sessions_of_login(e.mgr.login) if s.active]


class S5_CallbackTeardown(unittest.TestCase):
    def run_cancelled(self, e, query, txn, *, until, after_cancel=None):
        """Start the callback as one request task; once `until()` holds, cancel that task. Returns
        (cancel_propagated, sent messages, tasks of the request still alive after the handler ended)."""
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            req = asyncio.ensure_future(e.app(scope_for("/v1/auth/callback", txn_cookie(txn), query),
                                              quiet_receive(), send))
            for _ in range(500):
                if until():
                    break
                await asyncio.sleep(0.002)
            self.assertTrue(until(), "precondition: the exchange is pending")
            req.cancel()
            propagated = False
            try:
                await req
            except asyncio.CancelledError:
                propagated = True
            alive = [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]
            if after_cancel is not None:
                await after_cancel()
            return propagated, alive
        propagated, alive = asyncio.run(scenario())
        return propagated, sent, alive

    def test_enclosing_cancellation_with_exchange_pending(self):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        events = []

        async def pending_exchange():
            events.append("exchange_started")
            try:
                await asyncio.sleep(5)                       # still running when the request is torn down
            except asyncio.CancelledError:
                events.append("exchange_cancelled")
                raise
        e.hook = pending_exchange
        propagated, sent, alive = self.run_cancelled(e, q, txn, until=lambda: rec.state == O.IN_EXCHANGE
                                                     and events == ["exchange_started"])
        OBS["pending"] = {"propagated": propagated, "sent": len(sent), "alive": len(alive), "events": events,
                          "record": rec.state, "failures": e.tx.admission.failures,
                          "outstanding": e.tx.admission.outstanding, "T7": e.tx.rows.get("T7")}
        self.assertTrue(propagated, OBS["pending"])                         # cancellation is not swallowed
        self.assertEqual(alive, [], OBS["pending"])                         # child and watcher drained
        self.assertEqual(events, ["exchange_started", "exchange_cancelled"])
        self.assertEqual(rec.state, O.FAILED)                               # owner failure in the child
        self.assertIsNone(rec.session_id)
        self.assertEqual(active_sessions(e), [])
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (1, 0))  # AD-4 (iii) once
        self.assertEqual(e.tx.rows.get("T7"), 1)
        self.assertEqual(sent, [])                                          # nothing published, no cookie

    def test_late_child_completion_issues_nothing(self):
        """An uncooperative exchange that swallows the cancellation and completes anyway, after the drain bound:
        the final compare-and-issue refuses because its request is gone."""
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        events = []

        async def stubborn_exchange():
            events.append("exchange_started")
            try:
                await asyncio.sleep(5)
            except asyncio.CancelledError:
                events.append("cancel_swallowed")
                await asyncio.sleep(0.15)                    # outlives the (shortened) drain bound
            events.append("exchange_returned")
        e.hook = stubborn_exchange

        async def let_child_finish():
            for _ in range(200):
                if events[-1:] == ["exchange_returned"] and rec.state != O.IN_EXCHANGE:
                    break
                await asyncio.sleep(0.005)
            await asyncio.sleep(0.02)
        with mock.patch.object(appmod, "CALLBACK_DRAIN_MS", 20, create=True), \
                mock.patch.object(e.authority, "issue_session", wraps=e.authority.issue_session) as issue:
            propagated, sent, alive = self.run_cancelled(
                e, q, txn, until=lambda: rec.state == O.IN_EXCHANGE and events == ["exchange_started"],
                after_cancel=let_child_finish)
        OBS["late"] = {"propagated": propagated, "sent": len(sent), "alive_at_handler_end": len(alive),
                       "events": events, "record": rec.state, "issue_calls": issue.call_count,
                       "failures": e.tx.admission.failures, "outstanding": e.tx.admission.outstanding,
                       "T7": e.tx.rows.get("T7"), "T5": e.tx.rows.get("T5")}
        self.assertTrue(propagated, OBS["late"])
        self.assertEqual(len(alive), 1, OBS["late"])                         # the stubborn child outlived the bound
        self.assertEqual(events, ["exchange_started", "cancel_swallowed", "exchange_returned"], OBS["late"])
        self.assertEqual(issue.call_count, 0, OBS["late"])                  # no session state was issued
        self.assertIsNone(e.tx.rows.get("T5"), OBS["late"])
        self.assertEqual(rec.state, O.FAILED)
        self.assertIsNone(rec.session_id)
        self.assertEqual(active_sessions(e), [])
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (1, 0))
        self.assertEqual(sent, [])

    def test_completion_before_teardown_is_revoked_and_not_published(self):
        """The child issued its session in the step in which the request task was cancelled: the handler does
        not publish it and revokes the session; the AD-4 slot was released once, as a success."""
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        holder = {}
        orig_complete = e.tx.complete

        def complete_then_teardown(owned, proof):
            out = orig_complete(owned, proof)
            holder["req"].cancel()                           # teardown requested in the issuing step
            return out
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            req = asyncio.ensure_future(e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q),
                                              quiet_receive(), send))
            holder["req"] = req
            try:
                await req
            except asyncio.CancelledError:
                return True, [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]
            return False, []
        with mock.patch.object(e.tx, "complete", complete_then_teardown):
            propagated, alive = asyncio.run(scenario())
        s = e.issued.get(rec.session_id)
        OBS["revoked"] = {"propagated": propagated, "sent": len(sent), "alive": len(alive), "record": rec.state,
                          "session_active": None if s is None else s.active,
                          "end_reason": None if s is None else s.end_reason,
                          "failures": e.tx.admission.failures, "outstanding": e.tx.admission.outstanding}
        self.assertTrue(propagated, OBS["revoked"])
        self.assertEqual(alive, [])
        self.assertEqual(rec.state, O.COMPLETED)                            # issued before the teardown step
        self.assertIsNotNone(s)
        self.assertFalse(s.active, OBS["revoked"])                          # ... and revoked by the teardown
        self.assertEqual(s.end_reason, "signin_unpublished")
        self.assertEqual(active_sessions(e), [])
        self.assertEqual(sent, [])                                          # no 200, no Set-Cookie
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (0, 0))

    def test_success_path_unchanged_and_leaves_no_task(self):
        """Negative control: an undisturbed callback still returns the success body with its cookies, the
        session stays active, and the request leaves no task behind (the watcher is drained)."""
        e = R.Env()
        txn, q = e.sign_in()
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            await e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q), quiet_receive(), send)
            await asyncio.sleep(0)
            return [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]
        alive = asyncio.run(scenario())
        self.assertEqual(alive, [])
        self.assertEqual(sent[0]["status"], 200)
        self.assertEqual(len(R.hget(sent[0]["headers"], b"set-cookie")), 2)
        self.assertEqual(len(active_sessions(e)), 1)
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (0, 0))

    def test_child_cancellation_is_still_the_fixed_401(self):
        """Negative control for the narrowed except clause: a cancellation of the CHILD alone (not of the
        handler) remains the AT-08 response, not a propagated cancellation."""
        e = R.Env()
        txn, q = e.sign_in()

        async def cancelled_exchange():
            raise asyncio.CancelledError()
        e.hook = cancelled_exchange
        status, hdrs, body = R.call(e.app, "GET", "/v1/auth/callback", txn_cookie(txn), query=q)
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(active_sessions(e), [])


def tearDownModule():
    from service.tests.support.dbharness import evidence
    try:
        evidence("s5_callback_teardown.json", OBS)
    except Exception:  # noqa: BLE001 - evidence directory absent outside the disposable run
        pass


if __name__ == "__main__":
    unittest.main()
