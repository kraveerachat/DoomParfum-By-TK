"""S13 (S12 consolidated independent runtime verification and delta review, finding S12-BE-01; U03 r7 §5 "Connection
acquisition and cleanup", the S11/S12 single-owner lifecycle and the E8 fail-closed slot bound).

Invariants exercised (accepted contract, restated as test oracles):

I1  One owner. Each reserved slot (`_ConnLife`) owns its connection attempt, every task acting on the connection and
    the connection itself.
I2  Proof. A slot is released only when its cleanup is proven (`proven()`); never by a finished task alone.
I3  Live cleanup path. An unproven slot stays quarantined AND keeps a cleanup path that disposes of any connection that
    appears later (a late-successful attempt), derived from the owner's own state, not from whichever call site
    quarantined it first.
I4  No close under live work, and at most one close per connection.
I5  Cancellation idempotence. The eventual outcome does not depend on how many cancellations arrive or at which step:
    every acquired connection is eventually closed exactly once and its slot released, or remains accounted for
    (quarantined, counted) under the fail-closed policy when its close cannot be proven.

The reviewer's reproduction: an owner cancellation during acquisition starts the shielded drain; a second owner
cancellation reaches `open()`, which quarantined the slot WITHOUT the connection attempt; the drain's later quarantine
(with the attempt) returned early because the slot was already quarantined; the reaper never adopted the late
connection. Result: closed=False, close_calls=0, quarantine=1, reserved=1, reaper done, next admission refused.

The doubles never touch a database or the network (psycopg's connect is patched). Each test first ran RED at
8e01a0c (S13 report) except the controls marked PRESERVED, which pin behaviour that was already correct."""
from __future__ import annotations

import asyncio
import types
import unittest
from unittest import mock

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests.test_s9_review_remediation import _SNAP
from service.tests.test_s11_broker_lifecycle import ACK_MS, _make, _op_resisting, _resist, _resist_until, _TrackedConn

LONG_D_MS = 4000          # the request deadline plays no part: every cancellation here is an owner cancellation
SETTLE_S = 2.0            # generous upper bound for the reaper after the last gate opens


async def _ok(_c):
    return "result"


def _gated(conns: list, gates: list, outcomes: list, calls: list):
    """A connect double per request: ignores every cancellation until its gate opens, then returns its connection or
    raises (a late refusal)."""
    it = iter(zip(conns, gates, outcomes))

    async def connect(**_kw):
        conn, gate, outcome = next(it)
        calls.append(conn)
        if gate is not None:
            await _resist_until(gate)
        if outcome == "raise":
            raise OSError("synthetic late refusal")
        return conn
    return connect


async def _settled(b, timeout: float = SETTLE_S) -> bool:
    """Wait until no slot is held (or the timeout). Never releases anything itself."""
    end = asyncio.get_running_loop().time() + timeout
    while asyncio.get_running_loop().time() < end:
        b._recheck()
        if b.unproven_connections() == 0 and b.cleanup_pending() == 0:
            return True
        await asyncio.sleep(0.01)
    return False


async def _cancel_n(task, n: int, spacing: float) -> None:
    for _ in range(n):
        task.cancel()
        await asyncio.sleep(spacing)


async def _outcome(task):
    try:
        return await task
    except asyncio.CancelledError:
        return "cancelled"
    except SafeError as exc:
        return exc


class S13_BE01_RepeatedCancellationDuringAcquisition(unittest.TestCase):
    """S12-BE-01: repeated owner cancellation while the shielded drain of a late connection attempt is running."""

    def _scenario(self, *, n_cancels: int, spacing: float, release_at: float, outcome: str):
        conn, follow = _TrackedConn(), _TrackedConn()
        gate = asyncio.Event
        calls: list = []
        b, _c, _ = _make(conn, limit=1)
        b.cancel_ack_ms = ACK_MS

        async def go():
            g = gate()
            connect = _gated([conn, follow], [g, None], [outcome, "ok"], calls)
            with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                t = asyncio.ensure_future(b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS))
                await asyncio.sleep(0.02)                       # the attempt is in flight
                await _cancel_n(t, n_cancels, spacing)
                first = await _outcome(t)
                held_while_pending = b.unproven_connections()
                refused_while_pending = await _outcome(asyncio.ensure_future(
                    b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                await asyncio.sleep(max(0.0, release_at))
                g.set()                                         # the attempt ends late (success or refusal)
                settled = await _settled(b)
                state = dict(closed=conn.closed, close_calls=conn.close_calls, overlaps=list(conn.overlaps),
                             quarantine=b.cleanup_pending(), reserved=b.unproven_connections(), settled=settled)
                after = await _outcome(asyncio.ensure_future(
                    b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                return first, held_while_pending, refused_while_pending, state, after
        return asyncio.run(go())

    def _assert_invariants(self, res, outcome):
        first, held, refused, state, after = res
        self.assertEqual(first, "cancelled")
        self.assertEqual(held, 1)                               # I2/E8: the slot stays held while unproven
        self.assertIsInstance(refused, SafeError)               # fail closed at limit 1 meanwhile
        self.assertTrue(state["settled"], state)                # I3/I5: the late attempt is disposed of eventually
        self.assertEqual(state["overlaps"], [], state)          # I4
        if outcome == "ok":
            self.assertEqual((state["closed"], state["close_calls"]), (True, 1), state)   # exactly one close
        else:
            self.assertEqual(state["close_calls"], 0, state)    # nothing was ever opened
        self.assertEqual((state["quarantine"], state["reserved"]), (0, 0), state)
        self.assertEqual(after, "result")                       # admission recovers after proof

    def test_reported_sequence_two_cancels_late_success_after_ack_bound(self):
        """The reviewer's reproduction: release after the acknowledgement deadline."""
        res = self._scenario(n_cancels=2, spacing=0.02, release_at=2 * ACK_MS / 1000, outcome="ok")
        self._assert_invariants(res, "ok")

    def test_matrix_cancel_count_spacing_release_and_outcome(self):
        """The defect class, not one timing: 2 or 3 cancellations, the second early or late inside the drain's
        acknowledgement wait, the attempt ending before the bound, just after it, or much later, with a late success
        or a late refusal."""
        for n in (2, 3):
            for spacing in (0.005, 0.06):
                for release_at in (0.01, 0.15, 0.4):
                    for outcome in ("ok", "raise"):
                        with self.subTest(n=n, spacing=spacing, release_at=release_at, outcome=outcome):
                            self._assert_invariants(self._scenario(n_cancels=n, spacing=spacing,
                                                                   release_at=release_at, outcome=outcome), outcome)


class S13_BE01_RepeatedCancellationConcurrent(unittest.TestCase):
    """I5 under concurrency: several requests at limit 2, each cancelled repeatedly while its attempt is held."""

    def test_limit_two_two_repeatedly_cancelled_one_refused_then_recovery(self):
        c1, c2, c3, c4 = (_TrackedConn() for _ in range(4))
        b, _c, _ = _make(c1, limit=2)
        b.cancel_ack_ms = ACK_MS
        calls: list = []

        async def go():
            g1, g2 = asyncio.Event(), asyncio.Event()
            connect = _gated([c1, c2, c3, c4], [g1, g2, None, None], ["ok", "ok", "ok", "ok"], calls)
            with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                t1 = asyncio.ensure_future(b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS))
                t2 = asyncio.ensure_future(b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS))
                await asyncio.sleep(0.02)
                n_before = len(calls)
                t3 = await _outcome(asyncio.ensure_future(b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                refused_without_acquiring = len(calls) == n_before
                await asyncio.gather(_cancel_n(t1, 2, 0.01), _cancel_n(t2, 3, 0.007))
                o1, o2 = await _outcome(t1), await _outcome(t2)
                peak = b.unproven_connections()
                await asyncio.sleep(0.25)                       # both drains have passed their bound
                g2.set()
                await asyncio.sleep(0.05)
                g1.set()
                settled = await _settled(b)
                after = await _outcome(asyncio.ensure_future(
                    b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                return t3, refused_without_acquiring, o1, o2, peak, settled, after
        t3, refused_without_acquiring, o1, o2, peak, settled, after = asyncio.run(go())
        self.assertIsInstance(t3, SafeError)
        self.assertTrue(refused_without_acquiring)
        self.assertEqual((o1, o2), ("cancelled", "cancelled"))
        self.assertLessEqual(peak, 2)
        self.assertTrue(settled, (b.unproven_connections(), b.cleanup_pending()))
        for c in (c1, c2):
            self.assertEqual((c.closed, c.close_calls, c.overlaps), (True, 1, []))
        self.assertEqual(after, "result")


class S13_BE01_DisposalCannotBeInterrupted(unittest.TestCase):
    """I3/I5 at the disposal step: a caller that is cancelled (repeatedly) while the disposal is closing must not take
    the disposal down with it. `bootstrap_verify` awaited `discard` without a shield; the S13 correction makes the
    disposal itself uninterruptible, whatever the caller."""

    def _manager(self):
        promoted = []
        m = types.SimpleNamespace(bootstrap_target=lambda: _SNAP, promote=lambda seq, ok: promoted.append(ok) or ok)
        return m, promoted

    class _SlowClose(_TrackedConn):
        def __init__(self, hold: float) -> None:
            super().__init__()
            self.hold = hold

        async def close(self):
            self.close_calls += 1
            if self.active:
                self.overlaps.append(("close_while_active", self.active))
            await _resist(self.hold)                            # ignores cancellation, then closes
            self.closed = True

    def test_repeated_cancellation_of_bootstrap_verify_during_close(self):
        conn = self._SlowClose(hold=0.3)
        b, connect, _ = _make([conn, _TrackedConn()], limit=1)
        b.cancel_ack_ms = ACK_MS
        m, _promoted = self._manager()

        async def nothing(_conn):
            return None
        b._g1_startup = nothing

        async def go():
            with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                t = asyncio.ensure_future(b.bootstrap_verify(m))
                for _ in range(200):                            # until the close has started
                    if conn.close_calls:
                        break
                    await asyncio.sleep(0.005)
                await _cancel_n(t, 3, 0.01)
                first = await _outcome(t)
                settled = await _settled(b)
                after = await _outcome(asyncio.ensure_future(
                    b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                return first, settled, after
        first, settled, after = asyncio.run(go())
        self.assertEqual(first, "cancelled")
        self.assertTrue(settled, (b.unproven_connections(), b.cleanup_pending()))
        self.assertEqual((conn.closed, conn.close_calls, conn.overlaps), (True, 1, []))
        self.assertEqual(after, "result")

    def test_repeated_cancellation_of_a_direct_discard_keeps_the_slot_accounted_then_released(self):
        conn = self._SlowClose(hold=0.3)
        b, _connect, _ = _make(conn, limit=1)
        b.cancel_ack_ms = ACK_MS

        async def go():
            life = b._reserve()
            life.conn = conn
            lease = B.DbLease(_SNAP.login)
            lease.life = life
            t = asyncio.ensure_future(b.discard(conn, lease))
            await asyncio.sleep(0.02)
            await _cancel_n(t, 2, 0.01)
            await _outcome(t)
            held = b.unproven_connections()
            settled = await _settled(b)
            return held, settled, lease.states
        held, settled, states = asyncio.run(go())
        self.assertEqual(held, 1)                               # accounted while the close is unproven
        self.assertTrue(settled)                                # then released on proof
        self.assertEqual((conn.closed, conn.close_calls), (True, 1))
        self.assertIn(states[-1], (B.CLOSED, B.DISCARDED))


class S13_BE01_PreservedRepeatedCancellationControls(unittest.TestCase):
    """PRESERVED (already correct at 8e01a0c; pinned so the correction cannot regress them): repeated cancellation
    during a setup phase and during the operation. The shielded disposal continues; one close, no overlap, release."""

    def _run_cancelled(self, conn, op, wait: float):
        b, connect, _ = _make([conn, _TrackedConn()], limit=1)
        b.cancel_ack_ms = ACK_MS

        async def go():
            with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                t = asyncio.ensure_future(b.run(_SNAP, op, deadline_ms=B._now_ms() + LONG_D_MS))
                await asyncio.sleep(wait)
                await _cancel_n(t, 3, 0.01)
                first = await _outcome(t)
                settled = await _settled(b)
                after = await _outcome(asyncio.ensure_future(
                    b.run(_SNAP, _ok, deadline_ms=B._now_ms() + LONG_D_MS)))
                return first, settled, after
        first, settled, after = asyncio.run(go())
        self.assertEqual(first, "cancelled")
        self.assertTrue(settled, (b.unproven_connections(), b.cleanup_pending()))
        self.assertEqual((conn.closed, conn.close_calls, conn.overlaps), (True, 1, []))
        self.assertEqual(after, "result")

    def test_setup_phase_resisting_cancellation(self):
        self._run_cancelled(_TrackedConn(stubborn="isolation", linger=0.25), _ok, 0.03)

    def test_operation_resisting_cancellation(self):
        self._run_cancelled(_TrackedConn(), _op_resisting(linger=0.25), 0.03)


if __name__ == "__main__":
    unittest.main()
