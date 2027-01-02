"""S6 route-level regressions for the independent S5 focused delta review, finding R2 (OPEN, medium):

1. "The success path sets `published = True` before the awaited shielded drain, rendering and ASGI response-start
   send. Cancellation at that await or failed delivery before the cookie becomes observable can leave an issued
   session active with no published success."
2. "The receive-watcher path directly awaits the cancelled child before entering the bounded drain. A child that
   delays cancellation can therefore exceed the stated 1,000 ms acknowledgement period."

Definition used here (service-level handoff, S6): a sign-in success is PUBLISHED when the complete success
response carrying the session cookie has been accepted by the ASGI server's `send`, both `http.response.start`
and the final `http.response.body`. Acceptance by the ASGI server is not browser receipt. The U06/U07 transport
requirements are separate gates. Every other outcome is unpublished: a send that raises or is cancelled, a response
that is not the success response, or no send at all. In that case the exact issued session is revoked
(`signin_unpublished`). A revoked cookie the client may still hold is merely inert: the ambiguity fails closed.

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


def disconnecting_receive(gate: asyncio.Event):
    """The (empty) request message, then `http.disconnect` once `gate` is set: the service hop goes away."""
    msgs = [{"type": "http.request", "body": b"", "more_body": False}]

    async def receive():
        if msgs:
            return msgs.pop(0)
        await gate.wait()
        return {"type": "http.disconnect"}
    return receive


def other_tasks():
    return [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]


class S6_PublicationBoundary(unittest.TestCase):
    """Publication is decided by the ASGI send outcome, not by building a Response object."""

    def run_with_send(self, e, q, txn, send, *, cancel_on=None):
        """Run one callback request with the given `send`. `cancel_on(msg)` (optional) is consulted at each send;
        when it returns True the request task is cancelled while that send is pending."""
        holder = {}

        async def wrapped_send(msg):
            if cancel_on is not None and cancel_on(msg):
                holder["req"].cancel()
                await asyncio.Event().wait()          # the send never completes: cancelled mid-send
            await send(msg)

        async def scenario():
            req = asyncio.ensure_future(e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q),
                                              quiet_receive(), wrapped_send))
            holder["req"] = req
            outcome = "returned"
            try:
                await req
            except asyncio.CancelledError:
                outcome = "cancelled"
            except Exception as exc:  # noqa: BLE001
                outcome = "raised:" + type(exc).__name__
            await asyncio.sleep(0)
            return outcome, other_tasks()
        return asyncio.run(scenario())

    def issued_session(self, e):
        rec = next(iter(e.tx.records.values()))
        return rec, e.issued.get(rec.session_id)

    def test_failed_response_start_send_revokes_the_issued_session(self):
        e = R.Env()
        txn, q = e.sign_in()
        sent = []

        async def send(msg):
            if msg["type"] == "http.response.start":
                raise OSError("connection reset while sending the header block")
            sent.append(msg)
        outcome, alive = self.run_with_send(e, q, txn, send)
        rec, s = self.issued_session(e)
        OBS["start_send_fails"] = {"outcome": outcome, "record": rec.state, "alive": len(alive),
                                   "session_active": None if s is None else s.active,
                                   "end_reason": None if s is None else s.end_reason}
        self.assertEqual(rec.state, O.COMPLETED, OBS["start_send_fails"])   # the child did issue
        self.assertIsNotNone(s)
        self.assertFalse(s.active, OBS["start_send_fails"])                 # ... and it was not published
        self.assertEqual(s.end_reason, "signin_unpublished")
        self.assertEqual(active_sessions(e), [])
        self.assertEqual(alive, [])

    def test_cancellation_during_response_start_send_revokes(self):
        e = R.Env()
        txn, q = e.sign_in()

        async def send(msg):
            return None
        outcome, alive = self.run_with_send(e, q, txn, send,
                                            cancel_on=lambda m: m["type"] == "http.response.start")
        rec, s = self.issued_session(e)
        OBS["start_send_cancelled"] = {"outcome": outcome, "record": rec.state, "alive": len(alive),
                                       "session_active": None if s is None else s.active,
                                       "end_reason": None if s is None else s.end_reason}
        self.assertEqual(outcome, "cancelled", OBS["start_send_cancelled"])  # never swallowed
        self.assertIsNotNone(s)
        self.assertFalse(s.active, OBS["start_send_cancelled"])
        self.assertEqual(s.end_reason, "signin_unpublished")
        self.assertEqual(active_sessions(e), [])
        self.assertEqual(alive, [])

    def test_cancellation_during_body_send_revokes(self):
        """The header block was accepted, the body send was interrupted: the success is incomplete, so it is
        not published (fail closed; a cookie the client may hold is inert)."""
        e = R.Env()
        txn, q = e.sign_in()

        async def send(msg):
            return None
        outcome, alive = self.run_with_send(e, q, txn, send,
                                            cancel_on=lambda m: m["type"] == "http.response.body")
        rec, s = self.issued_session(e)
        OBS["body_send_cancelled"] = {"outcome": outcome, "session_active": None if s is None else s.active,
                                      "end_reason": None if s is None else s.end_reason}
        self.assertEqual(outcome, "cancelled")
        self.assertFalse(s.active, OBS["body_send_cancelled"])
        self.assertEqual(s.end_reason, "signin_unpublished")
        self.assertEqual(active_sessions(e), [])

    def test_success_replaced_by_503_is_not_a_publication(self):
        """A success body over the response cap is rendered as the frozen 503 without any route header: the
        issued session's cookie never leaves the service, so the session is revoked."""
        e = R.Env()
        txn, q = e.sign_in()
        sent = []

        async def send(msg):
            sent.append(msg)
        with mock.patch.object(appmod, "RESPONSE_CAP", 8):
            outcome, alive = self.run_with_send(e, q, txn, send)
        rec, s = self.issued_session(e)
        OBS["rendered_503"] = {"outcome": outcome, "status": sent[0]["status"] if sent else None,
                               "set_cookie": len(R.hget(sent[0]["headers"], b"set-cookie")) if sent else None,
                               "session_active": None if s is None else s.active}
        self.assertEqual(sent[0]["status"], 503, OBS["rendered_503"])
        self.assertEqual(R.hget(sent[0]["headers"], b"set-cookie"), [])
        self.assertFalse(s.active, OBS["rendered_503"])
        self.assertEqual(s.end_reason, "signin_unpublished")

    def test_completed_send_publishes_and_keeps_the_session(self):
        """Negative control: both sends accepted -> published; the session stays active; nothing revoked."""
        e = R.Env()
        txn, q = e.sign_in()
        sent = []

        async def send(msg):
            sent.append(msg)
        outcome, alive = self.run_with_send(e, q, txn, send)
        rec, s = self.issued_session(e)
        OBS["published"] = {"outcome": outcome, "status": sent[0]["status"], "session_active": s.active}
        self.assertEqual(outcome, "returned")
        self.assertEqual(sent[0]["status"], 200)
        self.assertEqual(len(R.hget(sent[0]["headers"], b"set-cookie")), 2)
        self.assertTrue(s.active)
        self.assertEqual(len(active_sessions(e)), 1)
        self.assertEqual(alive, [])

    def test_only_the_issued_session_is_revoked(self):
        """Generation-specific revocation: an unrelated active session of the same login survives the revocation
        of an unpublished sign-in."""
        e = R.Env()
        txn1, q1 = e.sign_in()
        status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback", txn_cookie(txn1), query=q1)
        self.assertEqual(status, 200)
        first = [s for s in active_sessions(e)]
        self.assertEqual(len(first), 1)
        txn2, q2 = e.sign_in()

        async def send(msg):
            if msg["type"] == "http.response.start":
                raise OSError("reset")
        self.run_with_send(e, q2, txn2, send)
        recs = list(e.tx.records.values())
        second = e.issued[recs[-1].session_id]
        OBS["unrelated"] = {"first_active": first[0].active, "second_active": second.active}
        self.assertTrue(first[0].active, OBS["unrelated"])
        self.assertFalse(second.active)
        self.assertEqual(second.end_reason, "signin_unpublished")


class S6_BoundedDisconnect(unittest.TestCase):
    """A disconnect enters the same bounded teardown; a slow-cancelling child cannot hold the handler."""

    def test_slow_cancelling_child_on_disconnect_respects_the_drain_bound(self):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        events = []
        SLOW = 0.6

        async def slow_cancel_exchange():
            events.append("exchange_started")
            try:
                await asyncio.sleep(5)
            except asyncio.CancelledError:
                events.append("cancel_delayed")
                await asyncio.sleep(SLOW)                # non-cooperative: keeps running after the request
            events.append("exchange_returned")
        e.hook = slow_cancel_exchange
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            gate = asyncio.Event()
            req = asyncio.ensure_future(e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q),
                                              disconnecting_receive(gate), send))
            for _ in range(500):
                if rec.state == O.IN_EXCHANGE and events == ["exchange_started"]:
                    break
                await asyncio.sleep(0.002)
            t0 = time.monotonic()
            gate.set()                                   # the service hop goes away
            await req
            handler_s = time.monotonic() - t0
            alive_at_end = len(other_tasks())
            for _ in range(400):
                if events[-1:] == ["exchange_returned"] and rec.state != O.IN_EXCHANGE:
                    break
                await asyncio.sleep(0.005)
            await asyncio.sleep(0.02)
            return handler_s, alive_at_end
        with mock.patch.object(appmod, "CALLBACK_DRAIN_MS", 50, create=True), \
                mock.patch.object(e.authority, "issue_session", wraps=e.authority.issue_session) as issue:
            handler_s, alive_at_end = asyncio.run(scenario())
        OBS["slow_disconnect"] = {"handler_s": round(handler_s, 3), "bound_s": 0.05, "child_delay_s": SLOW,
                                  "alive_at_handler_end": alive_at_end, "events": events, "record": rec.state,
                                  "issue_calls": issue.call_count, "failures": e.tx.admission.failures,
                                  "outstanding": e.tx.admission.outstanding,
                                  "sent_status": sent[0]["status"] if sent else None}
        self.assertLess(handler_s, 0.05 + 0.25, OBS["slow_disconnect"])   # bound + scheduling margin, << SLOW
        self.assertEqual(alive_at_end, 1, OBS["slow_disconnect"])         # the child had NOT stopped: not assumed
        self.assertEqual(events, ["exchange_started", "cancel_delayed", "exchange_returned"])
        self.assertEqual(issue.call_count, 0, OBS["slow_disconnect"])     # late result rejected
        self.assertEqual(rec.state, O.FAILED)                             # child-owned AD-4 conversion ran
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (1, 0))
        self.assertEqual(active_sessions(e), [])
        if sent:
            self.assertEqual((sent[0]["status"], R.hget(sent[0]["headers"], b"set-cookie")), (401, []))

    def test_cooperative_disconnect_still_drains_completely(self):
        """Negative control: a cooperative child is cancelled and drained; no task survives the handler."""
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        events = []

        async def pending_exchange():
            events.append("exchange_started")
            await asyncio.sleep(5)
        e.hook = pending_exchange

        async def send(msg):
            return None

        async def scenario():
            gate = asyncio.Event()
            req = asyncio.ensure_future(e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q),
                                              disconnecting_receive(gate), send))
            for _ in range(500):
                if rec.state == O.IN_EXCHANGE and events:
                    break
                await asyncio.sleep(0.002)
            gate.set()
            await req
            return other_tasks()
        alive = asyncio.run(scenario())
        self.assertEqual(alive, [])
        self.assertEqual(rec.state, O.FAILED)
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (1, 0))

    def test_deadline_with_non_cooperative_child_is_bounded(self):
        """No disconnect, but the request deadline passes while a child ignores its cancellation: the handler
        answers AT-08 within deadline + drain bound instead of waiting for the child."""
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        events = []

        async def stubborn():
            events.append("exchange_started")
            try:
                await asyncio.sleep(5)
            except asyncio.CancelledError:
                events.append("cancel_delayed")
                await asyncio.sleep(0.6)
            events.append("exchange_returned")
        e.hook = stubborn
        sent = []

        async def send(msg):
            sent.append(msg)

        async def scenario():
            t0 = time.monotonic()
            await e.app(scope_for("/v1/auth/callback", txn_cookie(txn), q), quiet_receive(), send)
            handler_s = time.monotonic() - t0
            for _ in range(400):
                if events[-1:] == ["exchange_returned"] and rec.state != O.IN_EXCHANGE:
                    break
                await asyncio.sleep(0.005)
            await asyncio.sleep(0.02)
            return handler_s
        # The ManualClock is frozen, so `run_with_deadline` turns a 100 ms request deadline into a real 100 ms
        # `wait_for` timeout; the handler's own bound is computed from the same frozen clock.
        with mock.patch.object(O, "REQUEST_DEADLINE_MS", 100), \
                mock.patch.object(appmod, "CALLBACK_DRAIN_MS", 50, create=True):
            handler_s = asyncio.run(scenario())
        OBS["deadline_stubborn"] = {"handler_s": round(handler_s, 3), "events": events, "record": rec.state,
                                    "sent_status": sent[0]["status"] if sent else None}
        self.assertLess(handler_s, 0.1 + 0.05 + 0.25, OBS["deadline_stubborn"])
        self.assertEqual((sent[0]["status"], R.hget(sent[0]["headers"], b"set-cookie")), (401, []))
        self.assertEqual(active_sessions(e), [])


def tearDownModule():
    from service.tests.support.dbharness import evidence
    try:
        evidence("s6_callback_publication.json", OBS)
    except Exception:  # noqa: BLE001 - evidence directory absent outside the disposable run
        pass


if __name__ == "__main__":
    unittest.main()
