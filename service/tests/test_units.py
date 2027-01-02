"""U03-T06, T07, T14, T16, T38 and the I-ADM rows of U03-T47 (F-1 to F-8). Pure in-process tests on the
controllable monotonic clock."""
from __future__ import annotations

import json
import sys
import unittest

from service.principal import admission as A
from service.principal import session as S
from service.principal.audit import AuditRing, Diagnostics
from service.principal.clock import ManualClock
from service.principal.errors import SafeError
from service.principal.primitive import Authority
from service.principal.strict_json import MAX_DEPTH, StrictJSONError, check_closed, parse_strict, parse_timestamp
from service.tests.support.fakes import StubManager


class T14_StrictParser(unittest.TestCase):
    def bad(self, raw, max_bytes=8192):
        with self.assertRaises(StrictJSONError) as cm:
            parse_strict(raw, max_bytes=max_bytes)
        self.assertEqual(str(cm.exception), "invalid_request")  # fixed error, no echo, no trace

    def test_rejections(self):
        self.bad(b'{"a":1,"a":2}')                       # duplicate key
        self.bad(b'{"a":NaN}'); self.bad(b'{"a":Infinity}'); self.bad(b'{"a":-Infinity}')
        self.bad(b'{"a":1e999}')                         # non-finite after parse
        self.bad(b"[" * 9 + b"]" * 9)                    # depth 9 > 8
        self.bad(b"[" * 100000 + b"]" * 100000)          # far beyond the recursion limit; refused in the pre-scan
        self.bad(b"[" + b"0," * 8192 + b"0]")            # node count beyond 8192
        self.bad(b'{"a":"\xff"}')                        # invalid UTF-8
        self.bad(b'{"a":"\xed\xa0\x80"}')                # encoded surrogate
        self.bad(b'{"a":"\\ud800"}')                     # lone surrogate escape
        self.bad(b'{"a":"\x00"}'); self.bad(b'{"a":"\\u0000"}')  # NUL raw and escaped
        self.bad(b'{"a":1}', max_bytes=6)                # raw byte cap
        self.bad(b"{'a':1}")

    def test_cap_boundaries(self):
        ok = b"[" * MAX_DEPTH + b"]" * MAX_DEPTH
        self.assertEqual(parse_strict(ok, max_bytes=8192), [[[[[[[[]]]]]]]])
        doc = b'{"a":1}'
        self.assertEqual(parse_strict(doc, max_bytes=len(doc)), {"a": 1})
        self.bad(doc, max_bytes=len(doc) - 1)
        self.assertEqual(len(parse_strict(b"[" + b"0," * 8190 + b"0]", max_bytes=1 << 20)), 8191)  # 8192 nodes

    def test_strict_types_and_unknown_keys(self):
        spec = {"n": int, "s": str}
        self.assertEqual(check_closed({"n": 1, "s": "x"}, spec), {"n": 1, "s": "x"})
        for obj in ({"n": True, "s": "x"}, {"n": "1", "s": "x"}, {"n": 1.0, "s": "x"}, {"n": 1},
                    {"n": 1, "s": "x", "extra": 1}):
            with self.assertRaises(StrictJSONError):
                check_closed(obj, spec)

    def test_timestamp_grammar(self):
        parse_timestamp("2026-12-04T15:00:00Z")
        for bad in ("2026-12-04T15:00:00.1Z", "2026-12-04T15:00:00+00:00", "2026-12-04 15:00:00Z",
                    "2026-13-04T15:00:00Z", "2026-12-04t15:00:00z", "２０２６-12-04T15:00:00Z", 20261204):
            with self.assertRaises(StrictJSONError):
                parse_timestamp(bad)


class T06_T07_Sessions(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock(1_000_000)
        self.auth = Authority(self.clock)
        self.mgr = StubManager()
        self.auth.register_binding(self.mgr)

    def test_secret_format_and_verifier(self):
        secret, s = self.auth.issue_session(self.mgr.login)
        self.assertEqual(len(secret), 43)
        self.assertEqual(S.verifier_of(secret), s.verifier)
        self.assertNotIn(secret, repr(s))
        for bad in ("", secret + "A", secret[:-1], secret[:-1] + "=", secret.replace(secret[0], "+", 1)):
            self.assertIsNone(self.auth.sessions.lookup(bad, self.clock.now_ms()))

    def test_idle_and_absolute(self):
        secret, s = self.auth.issue_session(self.mgr.login)
        self.clock.advance(S.IDLE_MS - 1)
        self.assertTrue(self.auth.session_status(secret))  # status does not extend idle
        self.clock.advance(1)
        self.assertFalse(self.auth.session_status(secret))  # exactly at idle expiry: refused
        secret, s = self.auth.issue_session(self.mgr.login)
        for _ in range(40):  # keep it busy for > 8 h: never extended past absolute
            self.clock.advance(S.IDLE_MS - 1000)
            lease = None
            try:
                lease = self.auth.admit(secret)
            except SafeError:
                break
            self.auth.finish(lease)
        self.assertGreaterEqual(self.clock.now_ms(), s.absolute_expiry)
        self.assertFalse(self.auth.session_status(secret))

    def test_cap_three_no_eviction_and_generation(self):
        secrets_ = [self.auth.issue_session(self.mgr.login)[0] for _ in range(3)]
        with self.assertRaises(SafeError):
            self.auth.issue_session(self.mgr.login)
        self.assertTrue(all(self.auth.session_status(x) for x in secrets_))  # no eviction
        s = self.auth.sessions.lookup(secrets_[0], self.clock.now_ms())
        g = s.generation
        self.assertTrue(self.auth.end_session(secrets_[0]))
        self.assertEqual(s.generation, g + 1)
        self.assertFalse(self.auth.session_status(secrets_[0]))
        self.auth.issue_session(self.mgr.login)  # a slot is free again

    def test_issuance_requires_verified_snapshot(self):
        self.mgr.load()  # UNVERIFIED
        with self.assertRaises(SafeError):
            self.auth.issue_session(self.mgr.login)
        self.mgr.verify_now()
        self.auth.issue_session(self.mgr.login)

    def test_session_revoked_when_snapshot_changes(self):
        secret, s = self.auth.issue_session(self.mgr.login)
        self.mgr.load()
        self.mgr.verify_now()  # a new snapshot (record version + 1) is VERIFIED
        self.assertFalse(self.auth.session_status(secret))
        self.assertFalse(s.active)

    def test_T07_restart(self):
        secret, _ = self.auth.issue_session(self.mgr.login)
        restarted = Authority(self.clock)
        restarted.register_binding(self.mgr)
        self.assertFalse(restarted.session_status(secret))
        self.assertEqual(len(restarted.sessions), 0)


class T38_Admission(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock(0)
        self.a = A.AuthAdmission(self.clock)

    def test_a_start_rate_rolling(self):
        for _ in range(10):
            self.a.admit_start(0)
        self.clock.set(59_900)
        with self.assertRaises(SafeError):
            self.a.admit_start(0)
        self.clock.set(60_100)
        self.a.admit_start(0)

    def test_a_concurrent_starts(self):
        ok = 0
        for _ in range(20):
            try:
                self.a.admit_start(0)
                ok += 1
            except SafeError:
                pass
        self.assertEqual(ok, 10)

    def test_b_live_cap(self):
        with self.assertRaises(SafeError):
            self.a.admit_start(4)
        self.a.admit_start(3)

    def test_c_failed_budget_and_accounting(self):
        slots = [self.a.admit_callback() for _ in range(5)]
        self.assertTrue(all(slots))
        self.assertIsNone(self.a.admit_callback())  # 6th concurrent: refused, no work, not logged
        self.assertEqual(self.a.refused_callbacks, 1)
        for s in slots:
            s.convert_failure(self.clock.now_ms())
            s.convert_failure(self.clock.now_ms())  # exactly once
        self.assertEqual((self.a.failures, self.a.outstanding), (5, 0))
        with self.assertRaises(SafeError):
            self.a.admit_start(0)
        self.clock.advance(60_000)
        self.a.admit_start(0)
        good = self.a.admit_callback()
        good.release_success()
        good.convert_failure(self.clock.now_ms())  # no double accounting
        self.assertEqual((self.a.failures, self.a.outstanding), (0, 0))

    def test_d_read_rate_straddling_window(self):
        r = A.ReadAdmission(self.clock)
        for i in range(30):
            self.clock.set(30_000 + i)
            r.admit("s")
            r.release("s")
        self.clock.set(30_000 + 59_999)
        with self.assertRaises(SafeError):
            r.admit("s")  # 31st within a rolling 60 s
        self.clock.set(30_000 + 60_000)
        r.admit("s")      # the oldest left the window: no fixed-window doubling

    def test_inflight_limits(self):
        r = A.ReadAdmission(self.clock)
        r.admit("a"); r.admit("a")
        with self.assertRaises(SafeError):
            r.admit("a")
        for k in "bcd":
            r.admit(k); r.admit(k)
        with self.assertRaises(SafeError):
            r.admit("e")  # global 8
        self.assertEqual(r.inflight(), 8)


class T47_IADM(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock(0)
        self.a = A.AuthAdmission(self.clock)

    def fail(self, n):
        for _ in range(n):
            self.a.admit_callback().convert_failure(self.clock.now_ms())

    def test_F1_F2_F3(self):
        self.fail(4)
        c1 = self.a.admit_callback()
        self.assertIsNone(self.a.admit_callback())  # F1: F + O = 5
        c1.convert_failure(self.clock.now_ms())     # F2
        self.assertEqual((self.a.outstanding, self.a.failures), (0, 5))
        self.setUp()
        c1 = self.a.admit_callback()
        c1.release_success()                       # F3
        self.assertEqual((self.a.outstanding, self.a.failures), (0, 0))

    def test_F4_F6_F7_F8(self):
        c = self.a.admit_callback()
        c.convert_failure(self.clock.now_ms())     # F4: cancelled/deadline/internal error → one failure
        self.assertEqual(self.a.failures, 1)
        self.setUp()
        self.fail(5)
        self.clock.set(59_900)
        with self.assertRaises(SafeError):
            self.a.admit_start(0)                   # F6
        self.clock.set(60_100)
        self.a.admit_start(0)
        self.setUp()
        admitted = [x for x in (self.a.admit_callback() for _ in range(20)) if x]
        self.assertEqual(len(admitted), 5)          # F7
        self.assertEqual(A.AuthAdmission(self.clock).failures, 0)  # F8: restart resets


class T16_Audit(unittest.TestCase):
    def test_ring_bounds_and_fields(self):
        ring = AuditRing(capacity=10)
        for i in range(25):
            ring.record(correlation=f"c{i}", actor_ref="actor-1", operation="admit", gate_result="ok")
        self.assertEqual((len(ring), ring.overflow), (10, 15))
        for rec in ring.snapshot_for_tests():
            self.assertEqual(set(rec), {"correlation", "actor_ref", "operation", "gate_result", "policy_version", "ts"})
        with self.assertRaises(ValueError):
            ring.record(correlation="x" * 600, actor_ref="a", operation="admit", gate_result="ok")
        with self.assertRaises(ValueError):
            ring.record(correlation="c", actor_ref="a", operation="select * from", gate_result="ok")
        self.assertEqual(AuditRing().capacity, 10_000)

    def test_diagnostics_never_carry_values(self):
        import io
        buf = io.StringIO()
        d = Diagnostics(buf)
        d.event("start", "ok")
        with self.assertRaises(ValueError):
            d.event("start", "user=alice")
        self.assertTrue(d.counters(sessions=1))
        self.assertFalse(d.counters(sessions=2))  # DG-2: at most every 60 s
        with self.assertRaises(ValueError):
            Diagnostics(buf, 0).counters(actor="x")
        self.assertEqual([json.loads(x)["diag"] for x in buf.getvalue().splitlines()], ["start", "counters"])


if __name__ == "__main__":
    unittest.main()
