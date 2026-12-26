"""S12 (S11 consolidated independent delta review, finding S11-BE-01; U03 r7 §5 "Connection acquisition and cleanup"
("on any uncertainty, discard"), §14 E8 per-LOGIN connection limit 9 = 8 in flight + 1 admission self-check).

Two residuals of S10-BE-01 reproduced by the reviewer:

1. Failed disposal. A close that raises, returns without the connection reporting closed, or resists cancellation and
   ends badly is NOT proof of disposal. Such a connection must stay quarantined (counted against the limit) until the
   close is actually proven (the connection reports closed) or the operator stops the service; a finished close task by
   itself never re-admits.
2. Concurrent quota. The limit is enforced by a reservation taken in the same synchronous step as the check, before
   any acquisition, and held until the connection's cleanup is proven. Concurrent requests can therefore never put more
   than `quarantine_limit` connections into the not-proven-closed state (live or quarantined).

The doubles record every acquisition (`calls`), every close overlapping live work (`overlaps`), and the connection's
reported `closed` state, so each test asserts the failure mechanism (what was acquired, what was retained, what was
re-admitted and why), not only the public status. Each test was first run against ac0a4e3 (RED, S12 report)."""
from __future__ import annotations

import asyncio
import time
import unittest
from unittest import mock

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.test_s9_review_remediation import _SNAP
from service.tests.test_s11_broker_lifecycle import (ACK_MS, BOUND, D_MS, _make, _op_resisting, _resist,
                                                     _resist_until, _TrackedConn)


class _CloseRaises(_TrackedConn):
    """close() fails before the connection is closed (the client close did not complete)."""

    async def close(self):
        self.close_calls += 1
        if self.active:
            self.overlaps.append(("close_while_active", self.active))
        raise OSError("synthetic close failure")


class _CloseReturnsOpen(_TrackedConn):
    """close() returns normally but the connection still reports not closed (unproven)."""

    async def close(self):
        self.close_calls += 1
        if self.active:
            self.overlaps.append(("close_while_active", self.active))


class _CloseResists(_TrackedConn):
    """close() ignores cancellation for `hold` seconds, then either closes or fails (`ends_closed`)."""

    def __init__(self, hold: float, ends_closed: bool) -> None:
        super().__init__()
        self.hold, self.ends_closed = hold, ends_closed

    async def close(self):
        self.close_calls += 1
        if self.active:
            self.overlaps.append(("close_while_active", self.active))
        await _resist(self.hold)
        if not self.ends_closed:
            raise OSError("synthetic late close failure")
        self.closed = True


async def _ok(_c):
    return "result"


def _unproven(b) -> int:
    """Slots held (S12 accessor). -1 on a broker without reservations (the pre-S12 baseline), so the behavioural
    assertions of each test still decide the outcome there and no test aborts before releasing its own gates."""
    fn = getattr(b, "unproven_connections", None)
    return fn() if fn is not None else -1


async def _run(b, op=_ok, d_ms: int = D_MS):
    t0 = time.monotonic()
    try:
        out = await b.run(_SNAP, op, deadline_ms=B._now_ms() + d_ms)
    except SafeError as exc:
        out = exc
    return time.monotonic() - t0, out


class S12_BE01_FailedCloseIsNotProof(unittest.TestCase):
    """Residual 1: a failed or unproven close keeps the connection quarantined; re-admission only after proof."""

    def _check_retained_until_proof(self, bad):
        good = _TrackedConn()
        b, connect, calls = _make([bad, good], limit=1)

        async def go():
            first = await _run(b)                      # the operation succeeds; the disposal fails
            state = b.leases[-1].states[-1]
            pending = b.cleanup_pending()
            n_before = len(calls)
            refused = await _run(b)                    # limit 1 is held by the unproven connection
            n_refused = len(calls)
            bad.closed = True                          # proof arrives: the connection now reports closed
            admitted = await _run(b)
            return first, state, pending, n_before, refused, n_refused, admitted, b.cleanup_pending()
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            first, state, pending, n_before, refused, n_refused, admitted, after = asyncio.run(go())
        self.assertEqual(first[1], "result")
        self.assertLess(first[0], BOUND, first[0])          # the request is not delayed by the failed disposal
        self.assertEqual(state, B.DISCARDED)                # never CLOSED without proof
        self.assertEqual(pending, 1)                        # retained, counted against the limit
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(n_refused, n_before)               # refused before any acquisition
        self.assertEqual(admitted[1], "result")             # re-admitted only once the close was proven
        self.assertEqual(after, 0)
        self.assertEqual((bad.close_calls, bad.overlaps), (1, []))   # closed once, never under live work

    def test_throwing_close_is_retained_until_proven(self):
        self._check_retained_until_proof(_CloseRaises())

    def test_returned_but_unclosed_close_is_retained_until_proven(self):
        self._check_retained_until_proof(_CloseReturnsOpen())

    def test_failed_close_is_never_released_by_the_finished_task_alone(self):
        """No time-based or task-completion-based release: without proof the slot stays held."""
        bad = _CloseRaises()
        b, connect, calls = _make([bad, _TrackedConn()], limit=1)

        async def go():
            await _run(b)
            await asyncio.sleep(3 * ACK_MS / 1000)     # every task on the connection has long ended
            n = len(calls)
            refused = await _run(b)
            return b.cleanup_pending(), refused, len(calls) - n
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            pending, refused, extra_calls = asyncio.run(go())
        self.assertEqual(pending, 1)
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(extra_calls, 0)

    def test_timed_out_close_that_ends_badly_is_retained(self):
        bad = _CloseResists(hold=0.3, ends_closed=False)
        b, connect, calls = _make([bad, _TrackedConn()], limit=1)

        async def go():
            first = await _run(b)
            during = b.cleanup_pending()
            await asyncio.sleep(0.6)                   # the resistant close has ended, by raising
            n = len(calls)
            refused = await _run(b)
            return first, during, b.cleanup_pending(), refused, len(calls) - n
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            first, during, after, refused, extra = asyncio.run(go())
        self.assertEqual(first[1], "result")
        self.assertLess(first[0], BOUND, first[0])
        self.assertEqual((during, after), (1, 1))
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(extra, 0)
        self.assertEqual(bad.close_calls, 1)

    def test_timed_out_close_that_completes_is_released_by_proof(self):
        slow = _CloseResists(hold=0.3, ends_closed=True)
        b, connect, _ = _make([slow, _TrackedConn()], limit=1)

        async def go():
            first = await _run(b)
            during = b.cleanup_pending()
            await asyncio.sleep(0.6)
            return first, during, b.cleanup_pending(), await _run(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            first, during, after, second = asyncio.run(go())
        self.assertEqual(first[1], "result")
        self.assertEqual((during, after), (1, 0))
        self.assertEqual(second[1], "result")

    def test_failed_close_after_resistant_operation_is_retained(self):
        """Quarantine-reaper path: the operation resists cancellation, the deferred close then fails."""
        bad = _CloseRaises()
        b, connect, calls = _make([bad, _TrackedConn()], limit=1)

        async def go():
            first = await _run(b, _op_resisting(0.3))
            await asyncio.sleep(0.6)                   # resistant work ended; the reaper's close raised
            n = len(calls)
            refused = await _run(b)
            return first, b.cleanup_pending(), refused, len(calls) - n
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            first, pending, refused, extra = asyncio.run(go())
        self.assertIsInstance(first[1], SafeError)
        self.assertEqual(pending, 1)
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(extra, 0)
        self.assertEqual((bad.close_calls, bad.overlaps), (1, []))

    def test_failed_close_during_external_cancellation_is_retained(self):
        bad = _CloseRaises()
        b, connect, calls = _make([bad, _TrackedConn()], limit=1)

        async def slow(c):
            await asyncio.sleep(30)

        async def go():
            t = asyncio.ensure_future(b.run(_SNAP, slow, deadline_ms=B._now_ms() + 2000))
            await asyncio.sleep(0.05)
            t.cancel()
            try:
                await t
            except asyncio.CancelledError:
                pass
            n = len(calls)
            refused = await _run(b)
            return b.cleanup_pending(), refused, len(calls) - n
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            pending, refused, extra = asyncio.run(go())
        self.assertEqual(pending, 1)
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(extra, 0)


class S12_BE01_ConcurrentQuotaReservation(unittest.TestCase):
    """Residual 2: the bound holds under concurrency; nothing is acquired beyond the reserved slots."""

    def _concurrent(self, limit: int, n: int):
        release = asyncio.Event()
        conns = [_TrackedConn() for _ in range(n)]
        b, connect, calls = _make(conns, limit=limit)
        peak = []

        async def go():
            nonlocal release
            release = asyncio.Event()

            async def watch():
                while True:
                    peak.append(b.cleanup_pending())
                    await asyncio.sleep(0.005)
            w = asyncio.ensure_future(watch())
            res = await asyncio.gather(*(_run(b, _op_resisting(release=release)) for _ in range(n)))
            held = (b.cleanup_pending(), len(calls))
            release.set()
            await asyncio.sleep(0.3)
            w.cancel()
            return res, held, b.cleanup_pending()
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            res, held, after = asyncio.run(go())
        return res, held, after, max(peak), conns

    def test_limit_one_three_concurrent(self):
        res, (pending, acquired), after, peak, conns = self._concurrent(1, 3)
        self.assertEqual(acquired, 1)                       # only the reserved slot was ever acquired
        self.assertEqual(pending, 1)
        self.assertLessEqual(peak, 1)
        self.assertTrue(all(isinstance(o, SafeError) and e < BOUND for e, o in res), res)
        self.assertEqual(after, 0)
        self.assertEqual([c.overlaps for c in conns], [[]] * 3)

    def test_limit_two_five_concurrent(self):
        res, (pending, acquired), after, peak, _ = self._concurrent(2, 5)
        self.assertEqual((acquired, pending), (2, 2))
        self.assertLessEqual(peak, 2)
        self.assertTrue(all(isinstance(o, SafeError) and e < BOUND for e, o in res), res)
        self.assertEqual(after, 0)

    def test_concurrent_successful_requests_hold_slots_until_closed(self):
        """Positive control: live (not yet disposed) connections count against the limit too."""
        gate = asyncio.Event()
        conns = [_TrackedConn() for _ in range(3)]
        b, connect, calls = _make(conns, limit=2)

        async def waiting(_c):
            await gate.wait()
            return "result"

        async def go():
            nonlocal gate
            gate = asyncio.Event()
            t1 = asyncio.ensure_future(_run(b, waiting, 2000))
            t2 = asyncio.ensure_future(_run(b, waiting, 2000))
            await asyncio.sleep(0.05)
            third = await _run(b, _ok, 2000)            # both slots live: refused before acquisition
            n_third = len(calls)
            gate.set()
            r1, r2 = await t1, await t2
            fourth = await _run(b, _ok, 2000)           # slots released by the proven closes
            return third, n_third, r1, r2, fourth, _unproven(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            third, n_third, r1, r2, fourth, unproven = asyncio.run(go())
        self.assertIsInstance(third[1], SafeError)
        self.assertEqual(n_third, 2)
        self.assertEqual((r1[1], r2[1], fourth[1]), ("result", "result", "result"))
        self.assertEqual(unproven, 0)

    def test_repeated_persistent_failures_fail_closed_then_recover(self):
        release = asyncio.Event()
        conns = [_TrackedConn() for _ in range(4)]
        b, connect, calls = _make(conns, limit=2)

        async def go():
            nonlocal release
            release = asyncio.Event()
            wave1 = await asyncio.gather(*(_run(b, _op_resisting(release=release)) for _ in range(3)))
            n1 = len(calls)
            wave2 = await asyncio.gather(*(_run(b) for _ in range(3)))
            n2 = len(calls)
            release.set()
            await asyncio.sleep(0.3)
            recovered = await _run(b)
            return wave1, n1, wave2, n2, recovered, b.cleanup_pending(), _unproven(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            wave1, n1, wave2, n2, recovered, pending, unproven = asyncio.run(go())
        self.assertEqual(n1, 2)
        self.assertTrue(all(isinstance(o, SafeError) for _, o in wave2))
        self.assertEqual(n2, 2)                             # the second wave acquired nothing
        self.assertEqual(recovered[1], "result")
        self.assertEqual((pending, unproven), (0, 0))

    def test_reservation_released_when_acquisition_fails(self):
        """An acquisition that produces no connection holds no slot afterwards (no leak, no false fail-closed)."""
        attempts = []

        async def refuse(**_kw):
            attempts.append(1)
            raise B.psycopg.OperationalError("synthetic refusal")
        b, _, _ = _make(_TrackedConn(), limit=1)

        async def go():
            out = [await _run(b) for _ in range(3)]
            return out, _unproven(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", refuse):
            out, unproven = asyncio.run(go())
        self.assertTrue(all(isinstance(o, SafeError) for _, o in out))
        self.assertEqual(len(attempts), 3)                  # each request was admitted to acquisition
        self.assertEqual(unproven, 0)

    def test_late_connection_attempt_holds_its_slot_until_closed(self):
        late = _TrackedConn()
        gate = asyncio.Event()

        async def slow_connect(**_kw):
            await _resist_until(gate)
            return late
        b, _, _ = _make(late, limit=1)

        async def go():
            nonlocal gate
            gate = asyncio.Event()
            first = await _run(b)
            held = (b.cleanup_pending(), _unproven(b))
            second = await _run(b)
            gate.set()
            await asyncio.sleep(0.2)
            return first, held, second, _unproven(b), late.closed
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", slow_connect):
            first, held, second, unproven, closed = asyncio.run(go())
        self.assertIsInstance(first[1], SafeError)
        self.assertEqual(held, (1, 1))
        self.assertIsInstance(second[1], SafeError)
        self.assertEqual((unproven, closed), (0, True))


class S12_BE01_DefaultLimit(unittest.TestCase):
    def test_default_limit_is_the_e8_connection_limit(self):
        """U03 r7 §14 E8: 9 per LOGIN (8 in flight + 1 admission self-check); the broker never holds more."""
        self.assertEqual(B.QUARANTINE_LIMIT, 9)


if __name__ == "__main__":
    unittest.main()
