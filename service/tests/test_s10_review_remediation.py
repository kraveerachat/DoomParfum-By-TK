"""S10: regression tests for the new findings of the S10 author-commissioned non-author review of implementation
commit 4bee6a8 (Codex, bundle-based; held privately). Every test was first run against the unremediated checkpoint
4bee6a8 (RED where noted in the S10 report) and then against the corrected source.

* NEW-1 (MEDIUM, broker): an operation created while now < D could still take its first step at or after D, because
  the check preceded scheduling and the coroutine only starts at the next loop iteration. The operation must begin
  only in a step with now < D; otherwise it is never invoked.
* NEW-2 (MEDIUM, broker): asyncio.wait_for waits for a cancelled awaitable to finish, so a setup phase, a connection
  attempt, a cancel request or a close that ignores or delays cancellation could hold the request past D (or the
  cancellation bound) without limit. Every such wait must end within its own bound; the late work is left to end on
  its own and a connection that completes late is closed.
* NEW-3 (MEDIUM, T39 provenance): the running-container result must bind the exact images and the mounted source
  blobs; the blob listing uses Git's blob identity so it can be compared with `git ls-tree`.
Deterministic where possible (patched broker clock); the cancellation-bound tests use real time with wide margins."""
from __future__ import annotations

import asyncio
import hashlib
import os
import tempfile
import time
import unittest
from unittest import mock

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests import t39_stack as T39S
from service.tests.test_s9_review_remediation import _SNAP, _broker, _Clock, _FakeConn


# ---------------------------------------------------------------------------------------------------------- NEW-1
class S10_NEW1_OperationStartsOnlyBeforeD(unittest.TestCase):
    def test_operation_created_before_D_whose_first_step_is_at_D_never_runs(self):
        """RED at 4bee6a8: the operation body ran although its first step came at D (the result was then rejected
        as late, but the operation had already been invoked against the database connection).
        S10 round 2: the operation factory is now invoked only inside the guarded first step, after the now < D
        check. Here the factory itself moves the clock to D, so the operation began (legitimately) before D, and its
        result, available only at D, is rejected as late. The start rule for a task whose first step comes at D is
        tested in test_s10_round2_remediation (scheduling model)."""
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        conn = _FakeConn(clock, D, None)
        calls = []

        async def connect(**_kw):
            return conn

        async def body(c):
            calls.append(c)
            return "result"

        def op(c):
            clock.now = D                   # time reaches D after the operation is created, before its first step
            return body(c)
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, op, deadline_ms=D))
        self.assertEqual(calls, [conn])                    # began in the guarded step (now < D)
        self.assertEqual(conn.close_calls, 1)
        self.assertIn(b.leases[-1].states[-1], (B.CLOSED, B.DISCARDED))
        self.assertEqual(b.deadline_unstarted, 0)
        self.assertEqual(b.late_rejected, 1)                # never the late result

    def test_positive_control_operation_starting_before_D_runs(self):
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        conn = _FakeConn(clock, D, None)
        calls = []

        async def connect(**_kw):
            return conn

        async def op(c):
            calls.append(c)
            return "result"
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            self.assertEqual(asyncio.run(b.run(_SNAP, op, deadline_ms=D)), "result")
        self.assertEqual(calls, [conn])
        self.assertEqual(b.deadline_unstarted, 0)

    def test_a_setup_phase_whose_first_step_is_at_D_never_starts(self):
        """The same start rule for the setup phases: a phase scheduled before D but starting at D is not begun."""
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        started = []

        class _Conn(_FakeConn):
            def set_read_only(self, _ro):          # creating the phase moves the clock to D (before its first step)
                clock.now = D

                async def phase():
                    started.append("read_only")
                return phase()
        conn = _Conn(clock, D, None)

        async def connect(**_kw):
            return conn
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, lambda c: None, deadline_ms=D))
        self.assertEqual(started, [])
        self.assertEqual(conn.close_calls, 1)


# ---------------------------------------------------------------------------------------------------------- NEW-2
class _StubbornConn(_FakeConn):
    """A connection double whose named step ignores the first cancellation and keeps running for `linger` seconds."""

    def __init__(self, stubborn: str, linger: float = 1.5) -> None:
        super().__init__(_Clock(0), 0, None)
        self.stubborn, self.linger = stubborn, linger
        self.lingered: list = []

    async def _step(self, name: str) -> None:
        if name != self.stubborn:
            return
        try:
            await asyncio.sleep(10)
        except asyncio.CancelledError:
            self.lingered.append(name)
            await asyncio.sleep(self.linger)            # the cancellation is delayed by `linger` seconds

    async def set_isolation_level(self, _level):
        await self._step("isolation")

    async def set_read_only(self, _ro):
        await self._step("read_only")

    async def execute(self, sql_text):
        self.statements.append(sql_text)
        await self._step("set_local")

    async def close(self):
        self.close_calls += 1
        await self._step("close")
        self.closed = True

    async def cancel_safe(self, timeout=None):
        await self._step("cancel_safe")


def _timed(coro_factory):
    """Run one broker call on a fresh loop and return (elapsed seconds of that call, outcome)."""
    async def go():
        t0 = time.monotonic()
        try:
            out = await coro_factory()
        except SafeError as exc:
            out = exc
        return time.monotonic() - t0, out
    return asyncio.run(go())


class S10_NEW2_BoundedCancellation(unittest.TestCase):
    D_MS, ACK_MS, LINGER = 150, 100, 1.5
    BOUND = 0.6                                         # D + ack + generous scheduling margin, far below LINGER

    def _broker(self, conn):
        b = _broker(conn)
        b.cancel_ack_ms = self.ACK_MS
        return b

    def test_each_cancellation_delaying_setup_phase_ends_by_D(self):
        """RED at 4bee6a8: _phase used asyncio.wait_for, which waited the full linger after cancelling the phase."""
        for phase in ("isolation", "read_only", "set_local"):
            with self.subTest(phase=phase):
                conn = _StubbornConn(phase, self.LINGER)

                async def connect(**_kw):
                    return conn
                b = self._broker(conn)
                with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                    elapsed, out = _timed(lambda: b.run(_SNAP, lambda c: None, deadline_ms=B._now_ms() + self.D_MS))
                self.assertIsInstance(out, SafeError)
                self.assertEqual(conn.lingered, [phase])          # the phase really delayed its cancellation
                self.assertLess(elapsed, self.BOUND, (phase, elapsed))
                self.assertIn(b.leases[-1].states[-1], (B.CLOSED, B.DISCARDED))

    def test_cancellation_delaying_close_is_bounded_and_discarded(self):
        """RED at 4bee6a8: discard() waited for the delayed close after its acknowledgement bound."""
        conn = _StubbornConn("close", self.LINGER)

        async def connect(**_kw):
            return conn

        async def op(c):
            return "result"
        b = self._broker(conn)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            elapsed, out = _timed(lambda: b.run(_SNAP, op, deadline_ms=B._now_ms() + 2000))
        self.assertEqual(out, "result")
        self.assertLess(elapsed, self.BOUND, elapsed)
        self.assertEqual(b.leases[-1].states[-1], B.DISCARDED)    # the close did not complete within the bound

    def test_cancellation_delaying_cancel_request_is_bounded(self):
        """RED at 4bee6a8: cancel() waited for the delayed cancel_safe after its bound."""
        conn = _StubbornConn("cancel_safe", self.LINGER)

        async def connect(**_kw):
            return conn

        async def op(c):
            await asyncio.sleep(5)
        b = self._broker(conn)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            elapsed, out = _timed(lambda: b.run(_SNAP, op, deadline_ms=B._now_ms() + self.D_MS))
        self.assertIsInstance(out, SafeError)
        self.assertLess(elapsed, self.BOUND + self.ACK_MS / 1000, elapsed)
        self.assertIn(B.CANCEL_REQUESTED, b.leases[-1].states)
        self.assertIn(b.leases[-1].states[-1], (B.CLOSED, B.DISCARDED))

    def test_cancellation_delaying_connect_is_bounded_and_a_late_connection_is_closed(self):
        """RED at 4bee6a8: _drain_connect waited for the delayed connection attempt after its bound; the corrected
        broker stops waiting at the bound and closes the connection if the attempt completes later."""
        late = _FakeConn(_Clock(0), 0, None)

        async def slow_connect(**_kw):
            try:
                await asyncio.sleep(10)
            except asyncio.CancelledError:
                await asyncio.sleep(0.5)            # ignores the cancellation and completes anyway
            return late
        b = self._broker(None)

        async def go():
            t0 = time.monotonic()
            with self.assertRaises(SafeError):
                await b.run(_SNAP, lambda c: None, deadline_ms=B._now_ms() + self.D_MS)
            elapsed = time.monotonic() - t0
            await asyncio.sleep(0.8)                # let the late attempt complete and its close run
            return elapsed
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", slow_connect):
            elapsed = asyncio.run(go())
        self.assertLess(elapsed, self.BOUND, elapsed)
        self.assertEqual((late.close_calls, late.closed), (1, True))

    def test_positive_control_prompt_steps_unchanged(self):
        conn = _StubbornConn("none")

        async def connect(**_kw):
            return conn

        async def op(c):
            return "result"
        b = self._broker(conn)
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            elapsed, out = _timed(lambda: b.run(_SNAP, op, deadline_ms=B._now_ms() + 2000))
        self.assertEqual(out, "result")
        self.assertEqual(b.leases[-1].states[-1], B.CLOSED)


# ---------------------------------------------------------------------------------------------------------- NEW-3
class S10_NEW3_T39Provenance(unittest.TestCase):
    def test_phase1_driver_provenance_gate(self):
        from service.tests import t39_driver as T39D
        a, b = "sha256:" + "a" * 64, "sha256:" + "b" * 64          # S10 round 2: well-formed ids, started by id
        good = {"runtime_image_id": a, "test_image_id": b, "service_container_image_id": a,
                "containers_started_by_id": True}
        self.assertTrue(T39D._provenance_bound(good))
        for k, v in (("service_container_image_id", b), ("service_container_image_id", None),
                     ("runtime_image_id", ""), ("test_image_id", ""), ("runtime_image_id", "sha256:aa"),
                     ("containers_started_by_id", False)):
            with self.subTest(field=k, value=v):
                self.assertFalse(T39D._provenance_bound(dict(good, **{k: v})))

    def test_blob_listing_uses_git_blob_identity(self):
        """Known Git blob ids: the empty blob and 'hello\\n'. A changed byte changes the listing."""
        with tempfile.TemporaryDirectory() as root:
            for rel, data in (("database/migrations/a.sql", b""), ("service/provisioning/b.sql", b"hello\n")):
                os.makedirs(os.path.dirname(os.path.join(root, rel)), exist_ok=True)
                with open(os.path.join(root, rel), "wb") as fh:
                    fh.write(data)
            rows = T39S.blob_listing(root)
            self.assertEqual(rows, ["e69de29bb2d1d6434b8b29ae775ad8c2e48c5391  database/migrations/a.sql",
                                    "ce013625030ba8dba906f756967f9e9ca394464a  service/provisioning/b.sql"])
            with open(os.path.join(root, "service/provisioning/b.sql"), "wb") as fh:
                fh.write(b"hellp\n")
            self.assertNotEqual(T39S.blob_listing(root), rows)

    def test_blob_listing_refuses_an_empty_tree(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                T39S.blob_listing(root)

    def test_provenance_check_requires_the_running_container_to_use_the_named_runtime_image(self):
        row = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391  database/migrations/001.sql"   # S10 round 2 (R2-3)
        good = {"runtime_image_id": "sha256:" + "a" * 64, "test_image_id": "sha256:" + "b" * 64,
                "service_container_image_id": "sha256:" + "a" * 64, "containers_started_by_id": True,
                "mounted_source_blobs": [row], "expected_commit": "0" * 40, "expected_source_blobs": [row],
                "mounted_source_listing_sha256": hashlib.sha256((row + "\n").encode()).hexdigest()}
        self.assertTrue(T39S.provenance_bound(good))
        for bad in ({**good, "service_container_image_id": "sha256:" + "c" * 64},
                    {**good, "runtime_image_id": ""}, {**good, "test_image_id": ""},
                    {**good, "mounted_source_blobs": []},
                    {**good, "mounted_source_listing_sha256": "0" * 64}):
            self.assertFalse(T39S.provenance_bound(bad), bad)


if __name__ == "__main__":
    unittest.main()
