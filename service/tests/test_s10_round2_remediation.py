"""S10 round 2: regression tests for the findings of the S10 round-2 author-commissioned non-author delta review of
2411024/6bf55a6 (Codex, bundle-based; held privately; NOT independent closure). Each test was first run against
6bf55a6 (RED where noted in the S10 report) and then against the corrected source.

* NEW-1 (strict reading): no part of the operation may run unless now < D holds in the step that begins it. At
  6bf55a6 `operation(conn)` was invoked before the guarded task was scheduled, so a synchronous part of an operation
  ran even when the task's first step came at D.
* R2-1/R2-2: an abandoned (cancelled, no longer awaited) task is tracked until it ends on its own; the bounded
  request returns while the connection is disposed, and nothing abandoned survives its own linger. Measured on a
  persistent event loop (loop shutdown is outside the request path).
* R2-3/R2-4: the T39 source provenance is compared with `git ls-tree` of a declared commit (not with a hash of
  itself); rows and image ids must be well formed and every container must be started by image id."""
from __future__ import annotations

import asyncio
import hashlib
import inspect
import os
import shutil
import subprocess
import time
import unittest
from unittest import mock

from service.principal import broker as B
from service.principal.errors import SafeError
from service.tests import t39_stack as T39S
from service.tests.test_s9_review_remediation import _SNAP, _broker, _Clock, _FakeConn
from service.tests.test_s10_review_remediation import _StubbornConn


class R2_NEW1_NoPartOfTheOperationRunsAtD(unittest.TestCase):
    def test_operation_is_not_invoked_when_its_task_begins_at_D(self):
        """RED at 6bf55a6: `operation(conn)` (including its synchronous part) ran before the guarded task began."""
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        conn = _FakeConn(clock, D, None)
        invoked = []
        real = asyncio.ensure_future

        def ensure_future(aw, *a, **kw):
            # the operation's guarded task: time reaches D after it is scheduled, before its first step
            if inspect.iscoroutine(aw) and aw.cr_code is B._start_before.__code__ \
                    and callable(inspect.getcoroutinelocals(aw).get("aw")):
                clock.now = D
            return real(aw, *a, **kw)

        async def connect(**_kw):
            return conn

        def op(c):
            invoked.append(clock.now)               # the synchronous part of the operation
            async def body():
                return "result"
            return body()
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect), \
                mock.patch.object(B.asyncio, "ensure_future", ensure_future):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, op, deadline_ms=D))
        self.assertEqual(invoked, [])
        self.assertEqual(b.deadline_unstarted, 1)
        self.assertEqual(conn.close_calls, 1)

    def test_positive_control_factory_invoked_once_before_D(self):
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        conn = _FakeConn(clock, D, None)
        invoked = []

        async def connect(**_kw):
            return conn

        def op(c):
            invoked.append(clock.now)
            async def body():
                return "result"
            return body()
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            self.assertEqual(asyncio.run(b.run(_SNAP, op, deadline_ms=D)), "result")
        self.assertEqual(len(invoked), 1)
        self.assertLess(invoked[0], D)


class R2_Abandoned_Tracked_And_Drained(unittest.TestCase):
    D_MS, ACK_MS, LINGER = 150, 100, 0.8
    BOUND = 0.6

    def test_abandoned_setup_phase_is_tracked_disposed_and_drains_on_a_persistent_loop(self):
        """RED at 6bf55a6: no tracking of abandoned work (B.abandoned_live does not exist)."""
        # S11 (S10-BE-01, changed expectation): S10 accepted a close of the connection while the abandoned phase was
        # still running on it, the overlap the S10 independent review rejected. The corrected broker's terminal
        # disposal cancels every live task on the connection again and closes only after they have ended. This
        # fixture resists only the FIRST cancellation, so the disposal's cancellation ends it within the bound and the
        # close follows it (no overlap). Work that resists every cancellation is quarantined instead; that is covered
        # by service/tests/test_s11_broker_lifecycle.py (overlap detector, concurrent, repeated, persistent).
        async def scenario():
            results, conns = [], []
            for _ in range(3):                      # repeated failures on one persistent loop
                conn = _StubbornConn("set_local", self.LINGER)
                conns.append(conn)

                async def connect(**_kw):
                    return conn
                b = _broker(conn)
                b.cancel_ack_ms = self.ACK_MS
                with mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                    t0 = time.monotonic()
                    try:
                        await b.run(_SNAP, lambda c: None, deadline_ms=B._now_ms() + self.D_MS)
                        out = None
                    except SafeError as exc:
                        out = exc
                    results.append((time.monotonic() - t0, out, conn.close_calls, B.abandoned_live(),
                                    b.leases[-1].states[-1], b.cleanup_pending(), conn.lingered[:]))
            await asyncio.sleep(self.LINGER + 0.4)
            return results, B.abandoned_live(), [c.close_calls for c in conns]
        results, left, closes_after = asyncio.run(scenario())
        for i, (elapsed, out, closes, live, state, pending, lingered) in enumerate(results):
            with self.subTest(run=i):
                self.assertIsInstance(out, SafeError)
                self.assertLess(elapsed, self.BOUND)             # the request itself is bounded
                self.assertEqual(lingered, ["set_local"])        # the phase really resisted the first cancellation
                self.assertEqual(live, 0)                        # the disposal's cancellation ended it before close
                self.assertEqual((closes, state, pending), (1, B.CLOSED, 0))
        self.assertEqual(left, 0)
        self.assertEqual(closes_after, [1, 1, 1])                # never closed twice

    def test_positive_control_no_abandoned_work_on_a_normal_request(self):
        clock = _Clock(1_000_000)
        D = clock.now + 1000
        conn = _FakeConn(clock, D, None)

        async def connect(**_kw):
            return conn

        async def op(c):
            return "result"
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            self.assertEqual(asyncio.run(b.run(_SNAP, op, deadline_ms=D)), "result")
        self.assertEqual(B.abandoned_live(), 0)


class R2_T39_Provenance(unittest.TestCase):
    ROW = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391  database/migrations/001.sql"

    def _good(self):
        return {"runtime_image_id": "sha256:" + "a" * 64, "test_image_id": "sha256:" + "b" * 64,
                "service_container_image_id": "sha256:" + "a" * 64, "containers_started_by_id": True,
                "mounted_source_blobs": [self.ROW], "expected_commit": "0" * 40, "expected_source_blobs": [self.ROW],
                "mounted_source_listing_sha256": hashlib.sha256((self.ROW + "\n").encode()).hexdigest()}

    def test_self_consistent_but_wrong_listing_is_refused(self):
        """RED at 6bf55a6: a fabricated row list with its own hash passed."""
        fake = "x  database/migrations/001.sql"
        bad = {**self._good(), "mounted_source_blobs": [fake],
               "mounted_source_listing_sha256": hashlib.sha256((fake + "\n").encode()).hexdigest()}
        self.assertFalse(T39S.provenance_bound(bad))

    def test_each_missing_or_mismatched_field_is_refused(self):
        g = self._good()
        self.assertTrue(T39S.provenance_bound(g))
        other = "ce013625030ba8dba906f756967f9e9ca394464a  database/migrations/001.sql"
        for name, bad in (("listing differs from git ls-tree", {**g, "expected_source_blobs": [other]}),
                          ("no declared commit", {**g, "expected_commit": ""}),
                          ("no expectation", {**g, "expected_source_blobs": []}),
                          ("path outside the mounted subtrees", {**g, "mounted_source_blobs": [self.ROW.replace(
                              "database/migrations", "service/app")], "expected_source_blobs": [self.ROW.replace(
                              "database/migrations", "service/app")]}),
                          ("tag instead of id", {**g, "runtime_image_id": "dpt-u03-svc:x",
                                                 "service_container_image_id": "dpt-u03-svc:x"}),
                          ("containers started by tag", {**g, "containers_started_by_id": False})):
            with self.subTest(name):
                self.assertFalse(T39S.provenance_bound(bad))

    @unittest.skipUnless(shutil.which("git") and os.path.isdir(os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".git")) or os.path.isfile(
        os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".git")),
        "needs the Git checkout (not available inside the images)")
    def test_expected_listing_is_git_ls_tree_of_the_commit(self):
        repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        rows = T39S.expected_listing(repo, "HEAD")
        raw = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "HEAD", "--", "database/migrations",
                              "service/provisioning"], capture_output=True, text=True, check=True).stdout
        self.assertEqual(sorted(r.split("  ", 1)[1] for r in rows),
                         sorted(ln.split("\t", 1)[1] for ln in raw.splitlines()))
        self.assertTrue(all(T39S._ROW.match(r) for r in rows))
        self.assertIn("database/migrations/001_identity.sql", " ".join(rows))


if __name__ == "__main__":
    unittest.main()
