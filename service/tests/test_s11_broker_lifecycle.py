"""S11 (S10 consolidated independent review, finding S10-BE-01; U03 r7 §5 "Connection acquisition and cleanup",
U03-T10, T47): one owner per physical connection. Every task that acts on a connection (setup phases, the operation,
the cancellation request, the close) is tracked by that connection's owner, and the connection is disposed of in one
terminal step: the close never runs while another tracked task is still acting on the connection; work that resists
cancellation past the acknowledgement bound leaves the connection quarantined (lease DISCARDED) until that work has
ended, and only then is it closed; a late connection attempt is quarantined the same way; while the number of
connections whose cleanup is not yet proven reaches the broker's limit, new connections are refused before any
acquisition (fail closed). The request itself still returns by D plus the cancellation and disposal bounds.

The regression detects the forbidden boundary directly: the connection double records every close() that happens
while one of its operations is still active (`overlaps`), not merely a count after delayed natural completion.
Each test was first run against 2aba025 (RED where noted in the S11 report) and then against the corrected source."""
from __future__ import annotations

import asyncio
import time
import types
import unittest
from unittest import mock

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.test_s9_review_remediation import _SNAP, _broker

D_MS, ACK_MS = 150, 100
# A request returns by D + cancel acknowledgement + disposal wait + close; generous scheduling margin.
BOUND = (D_MS + 3 * ACK_MS) / 1000 + 0.25


async def _resist(seconds: float) -> None:
    """Keep running for `seconds`, ignoring every cancellation in between (a cancellation-resistant step)."""
    end = time.monotonic() + seconds
    while (left := end - time.monotonic()) > 0:
        try:
            await asyncio.sleep(left)
        except asyncio.CancelledError:
            continue


async def _resist_until(event: asyncio.Event) -> None:
    """Keep running until `event` is set, ignoring every cancellation (a persistent resistant step)."""
    while not event.is_set():
        try:
            await event.wait()
        except asyncio.CancelledError:
            continue


class _QueryCanceled(Exception):
    sqlstate = "57014"


class _TrackedConn:
    """psycopg.AsyncConnection double that records any close() overlapping one of its active operations."""

    def __init__(self, stubborn: str | None = None, linger: float = 0.0) -> None:
        self.info = types.SimpleNamespace(backend_pid=4242, server_version=160016)
        self.closed = False
        self.close_calls = 0
        self.active = 0
        self.overlaps: list = []
        self.statements: list = []
        self.stubborn, self.linger = stubborn, linger

    def _done(self, _phase: str) -> None:              # hook used by the shared fake admission checks
        return None

    async def _step(self, name: str) -> None:
        if name != self.stubborn:
            return
        self.active += 1
        try:
            try:
                await asyncio.sleep(30)
            except asyncio.CancelledError:
                await _resist(self.linger)
        finally:
            self.active -= 1

    async def set_isolation_level(self, _level):
        await self._step("isolation")

    async def set_read_only(self, _ro):
        await self._step("read_only")

    async def execute(self, sql_text):
        self.statements.append(sql_text)
        await self._step("set_local")

    async def cancel_safe(self, timeout=None):
        self._server_cancel().set()                 # the server cancels the running query (if it listens)

    def _server_cancel(self) -> asyncio.Event:
        if getattr(self, "_ev", None) is None:
            self._ev = asyncio.Event()
        return self._ev

    async def until_server_cancel(self) -> None:
        await self._server_cancel().wait()

    async def close(self):
        self.close_calls += 1
        if self.active:
            self.overlaps.append(("close_while_active", self.active))
        self.closed = True


def _op_resisting(linger: float = 0.0, release: asyncio.Event | None = None):
    async def op(c):
        c.active += 1
        try:
            try:
                await asyncio.sleep(30)
            except asyncio.CancelledError:
                if release is not None:
                    await _resist_until(release)
                else:
                    await _resist(linger)
                raise
        finally:
            c.active -= 1
    return op


def _make(conn_or_list, limit: int | None = None):
    conns = conn_or_list if isinstance(conn_or_list, list) else [conn_or_list]
    it = iter(conns)
    calls = []

    async def connect(**_kw):
        calls.append(1)
        return next(it)
    b = _broker(conns[0])
    b.cancel_ack_ms = ACK_MS
    if limit is not None:
        b.quarantine_limit = limit
    return b, connect, calls


async def _timed_run(b, op):
    t0 = time.monotonic()
    try:
        await b.run(_SNAP, op, deadline_ms=B._now_ms() + D_MS)
        out = None
    except SafeError as exc:
        out = exc
    return time.monotonic() - t0, out


def _pending(b) -> int:
    return b.cleanup_pending()


class S11_BE01_NoCloseOverlapsLiveWork(unittest.TestCase):
    def test_resistant_operation_close_never_overlaps(self):
        """RED at 2aba025: discard() closed the connection while the cancellation-resistant operation still ran."""
        conn = _TrackedConn()
        b, connect, _ = _make(conn)

        async def go():
            elapsed, out = await _timed_run(b, _op_resisting(0.6))
            at_return = (conn.close_calls, conn.overlaps[:], b.leases[-1].states[-1], b.leases[-1].cancel_outcome)
            await asyncio.sleep(0.9)
            return elapsed, out, at_return
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            elapsed, out, at_return = asyncio.run(go())
        self.assertEqual(conn.overlaps, [])                      # the forbidden boundary was never crossed
        self.assertIsInstance(out, SafeError)
        self.assertLess(elapsed, BOUND, elapsed)                 # prompt return
        closes_at_return, _, state, outcome = at_return
        self.assertEqual(closes_at_return, 0)                    # not closed while the operation still ran
        self.assertEqual((state, outcome), (B.DISCARDED, "unacknowledged"))
        self.assertEqual((conn.close_calls, conn.closed), (1, True))   # eventually closed exactly once

    def test_resistant_setup_phase_close_never_overlaps(self):
        """RED at 2aba025: the setup-phase failure path discarded the connection while the abandoned phase ran."""
        for phase in ("isolation", "read_only", "set_local"):
            with self.subTest(phase=phase):
                conn = _TrackedConn(phase, 0.5)
                b, connect, _ = _make(conn)

                async def go():
                    elapsed, out = await _timed_run(b, lambda c: None)
                    closes = conn.close_calls
                    await asyncio.sleep(0.8)
                    return elapsed, out, closes
                with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                    elapsed, out, closes = asyncio.run(go())
                self.assertEqual(conn.overlaps, [])
                self.assertIsInstance(out, SafeError)
                self.assertLess(elapsed, BOUND, elapsed)
                self.assertEqual(closes, 0)
                self.assertEqual(b.leases[-1].states[-1], B.DISCARDED)
                self.assertEqual((conn.close_calls, conn.closed), (1, True))


class S11_BE01_TrackedUntilCleanupIsProven(unittest.TestCase):
    def test_quarantine_is_observable_and_drains(self):
        """RED at 2aba025: no broker-level record of connections whose cleanup is not proven (cleanup_pending)."""
        conn = _TrackedConn()
        b, connect, _ = _make(conn)

        async def go():
            await _timed_run(b, _op_resisting(0.4))
            during = _pending(b)
            await asyncio.sleep(0.7)
            return during, _pending(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            during, after = asyncio.run(go())
        self.assertEqual((during, after), (1, 0))
        self.assertEqual(conn.overlaps, [])

    def test_late_acquisition_is_quarantined_until_closed(self):
        """RED at 2aba025: a late connection's close ran as an untracked task (_close_late)."""
        late = _TrackedConn()

        async def slow_connect(**_kw):
            await _resist(0.4)                    # ignores cancellation and completes anyway
            return late
        b, _, _ = _make(late)

        async def go():
            elapsed, out = await _timed_run(b, lambda c: None)
            during = (_pending(b), late.close_calls)
            await asyncio.sleep(0.7)
            return elapsed, out, during, _pending(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", slow_connect):
            elapsed, out, during, after = asyncio.run(go())
        self.assertIsInstance(out, SafeError)
        self.assertLess(elapsed, BOUND, elapsed)
        self.assertEqual(during, (1, 0))
        self.assertEqual(after, 0)
        self.assertEqual((late.close_calls, late.closed), (1, True))


class S11_BE01_ConcurrentRepeatedPersistent(unittest.TestCase):
    def test_concurrent_resistant_failures(self):
        conns = [_TrackedConn() for _ in range(6)]
        b, connect, _ = _make(conns, limit=10)

        async def go():
            res = await asyncio.gather(*(_timed_run(b, _op_resisting(0.5)) for _ in conns))
            during = _pending(b)
            await asyncio.sleep(0.8)
            return res, during, _pending(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            res, during, after = asyncio.run(go())
        for i, (elapsed, out) in enumerate(res):
            with self.subTest(request=i):
                self.assertIsInstance(out, SafeError)
                self.assertLess(elapsed, BOUND, elapsed)
        self.assertEqual(during, 6)
        self.assertEqual(after, 0)
        self.assertEqual([c.overlaps for c in conns], [[]] * 6)
        self.assertEqual([c.close_calls for c in conns], [1] * 6)

    def test_repeated_resistant_failures_on_one_loop(self):
        conns = [_TrackedConn("set_local", 0.3) for _ in range(4)]
        b, connect, _ = _make(conns, limit=10)

        async def go():
            res = []
            for _ in conns:
                res.append(await _timed_run(b, lambda c: None))
            await asyncio.sleep(0.6)
            return res, _pending(b)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            res, after = asyncio.run(go())
        self.assertTrue(all(isinstance(o, SafeError) and e < BOUND for e, o in res), res)
        self.assertEqual(after, 0)
        self.assertEqual([c.overlaps for c in conns], [[]] * 4)
        self.assertEqual([c.close_calls for c in conns], [1] * 4)

    def test_persistent_resistance_fails_closed_then_recovers(self):
        """While the cleanup of `quarantine_limit` connections is unproven, a new run is refused before any
        acquisition; after the resistant work ends, the connections are closed and service resumes."""
        conns = [_TrackedConn() for _ in range(3)]
        b, connect, calls = _make(conns, limit=2)

        async def ok(c):
            return "result"

        async def go():
            release = asyncio.Event()
            first = [await _timed_run(b, _op_resisting(release=release)) for _ in range(2)]
            during = _pending(b)
            calls_before = len(calls)
            refused = await _timed_run(b, ok)
            calls_after = len(calls)
            release.set()
            await asyncio.sleep(0.3)
            drained = _pending(b)
            final = await b.run(_SNAP, ok, deadline_ms=B._now_ms() + 2000)
            return first, during, calls_before, refused, calls_after, drained, final
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            first, during, cb, refused, ca, drained, final = asyncio.run(go())
        self.assertTrue(all(isinstance(o, SafeError) and e < BOUND for e, o in first), first)
        self.assertEqual(during, 2)
        self.assertIsInstance(refused[1], SafeError)
        self.assertEqual(ca, cb)                                   # refused before any acquisition
        self.assertEqual(drained, 0)
        self.assertEqual(final, "result")
        self.assertEqual([c.overlaps for c in conns], [[]] * 3)
        self.assertEqual([c.close_calls for c in conns], [1, 1, 1])

    def test_loop_shutdown_still_closes_after_the_work_ends(self):
        conn = _TrackedConn()
        b, connect, _ = _make(conn)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, _op_resisting(0.3), deadline_ms=B._now_ms() + D_MS))
        self.assertEqual(conn.overlaps, [])
        self.assertEqual((conn.close_calls, conn.closed), (1, True))


class S11_BE01_PositiveControls(unittest.TestCase):
    def test_normal_request_closes_immediately_and_leaves_nothing(self):
        conn = _TrackedConn()
        b, connect, _ = _make(conn)

        async def ok(c):
            return "result"
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            self.assertEqual(asyncio.run(b.run(_SNAP, ok, deadline_ms=B._now_ms() + 2000)), "result")
        self.assertEqual((conn.close_calls, conn.overlaps, b.leases[-1].states[-1]), (1, [], B.CLOSED))
        self.assertEqual(b.cleanup_pending(), 0)

    def test_cancellable_operation_is_acknowledged_and_closed(self):
        conn = _TrackedConn()
        b, connect, _ = _make(conn)

        async def slow(c):
            c.active += 1
            try:
                await c.until_server_cancel()
                raise _QueryCanceled()
            finally:
                c.active -= 1
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, slow, deadline_ms=B._now_ms() + D_MS))
        self.assertEqual(b.leases[-1].states, [B.OPEN, B.CANCEL_REQUESTED, B.CANCEL_ACKED, B.CLOSED])
        self.assertEqual((conn.close_calls, conn.overlaps), (1, []))


if __name__ == "__main__":
    unittest.main()
