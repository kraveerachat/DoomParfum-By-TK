"""S9: regression tests for the confirmed source findings of the Post-PR42 consolidated independent technical review
(held privately; 51,166 bytes, SHA-256 7a59248d…7fb). One class per finding; every test was first run against the
unremediated checkpoint 10e633e (RED where noted in the S9 report) and then against the corrected source.

* F1 (MEDIUM, AD-4 budget ordering): no operation header is classified before the callback's budget admission; an
  admitted malformed request converts exactly one slot; structural precedence and cookie neutrality hold.
* F2 (MEDIUM, broker deadline): one absolute deadline D through acquisition and every setup phase; a phase that
  completes at D yields zero operation calls and a closed or discarded connection.
* F3 (MEDIUM, PH-8/PH-10 record transitions): expiry-only → EXPIRED, both event orders, same-step invalidation
  precedence, transitions independent of the lease, wrong owner unchanged, immediate reclamation.
* F4 (MEDIUM, AT-16 terminal retention): every terminal transition keeps only terminal metadata; lineage compaction
  under repeated serial renewal; tombstone start, replay refusal and fixed responses preserved.
* F5 (MEDIUM, M7 start-up value): the start-up M7 repetition compares the exact fixed configuration value (the
  disposable negative control is in test_db_s9_remediation).
Deterministic: ManualClock and in-process doubles; the broker tests use a fake psycopg connection (no database)."""
from __future__ import annotations

import asyncio
import contextlib
import time
import types
import unittest
from unittest import mock

from service import app as appmod
from service.principal import broker as B
from service.principal import oidc as O
from service.principal import primitive as P
from service.principal.errors import SafeError
from service.tests import test_oidc_routes as R
from service.tests import test_oidc_transactions as TX
from service.tests.test_primitive import Base as PrimitiveBase


# ---------------------------------------------------------------------------------------------------------- F1
@contextlib.contextmanager
def _order_spies(e):
    """Records, in order, the budget admission and every header/cookie/parameter classification of the callback."""
    calls = []

    def spy(name, real):
        def wrapper(*a, **k):
            calls.append(name)
            return real(*a, **k)
        return wrapper
    with contextlib.ExitStack() as st:
        st.enter_context(mock.patch.object(appmod, "_single", spy("single", appmod._single)))
        st.enter_context(mock.patch.object(appmod, "_cookie", spy("cookie", appmod._cookie)))
        st.enter_context(mock.patch.object(O, "parse_callback_params", spy("params", O.parse_callback_params)))
        st.enter_context(mock.patch.object(e.tx.admission, "admit_callback",
                                           spy("admit", e.tx.admission.admit_callback)))
        st.enter_context(mock.patch.object(e.tx, "_lookup", spy("lookup", e.tx._lookup)))
        yield calls


def _cb_headers(txn=None, extra=()):
    h = [(b"cookie", b"__Host-dpt-txn=" + txn.encode())] if txn else []
    return h + list(extra)


class S9_F1_CallbackAdmissionOrder(unittest.TestCase):
    def _saturate(self, e):
        return [e.tx.admission.admit_callback() for _ in range(5)]      # O = 5: F + O < 5 fails

    def test_budget_refusal_classifies_no_header_cookie_or_parameter(self):
        """RED at 10e633e: the handler classified Content-Length (`_single`) before the budget step."""
        e = R.Env()
        txn, q = e.sign_in()
        held = self._saturate(e)
        failures, outstanding = e.tx.admission.failures, e.tx.admission.outstanding
        with _order_spies(e) as calls:
            status, hdrs, body = R.call(e.app, "GET", "/v1/auth/callback",
                                        _cb_headers(txn, [(b"content-length", b"3"), (b"content-length", b"4")]),
                                        query=q)
        self.assertEqual(status, 401)
        self.assertEqual(R.hget(hdrs, b"set-cookie"), [])                        # AT-08 cookie neutrality
        self.assertEqual(calls, ["admit"])                                        # nothing before or after
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (failures, outstanding))
        self.assertEqual(e.tx.rows.get("T11"), 1)
        for s in held:
            s.release_success()

    def test_admitted_body_classified_after_admission_converts_exactly_one_slot(self):
        for extra in ([(b"content-length", b"5")], [(b"content-length", b"0"), (b"content-length", b"0")]):
            with self.subTest(extra=extra):
                e = R.Env()
                txn, q = e.sign_in()
                rec = e.tx._lookup(txn)
                with _order_spies(e) as calls:
                    status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback", _cb_headers(txn, extra), query=q)
                self.assertEqual(status, 401)
                self.assertEqual(R.hget(hdrs, b"set-cookie"), [])
                self.assertEqual(calls[0], "admit")                                # admission is the first step
                self.assertIn("single", calls)                                     # the body check ran, after it
                self.assertLess(calls.index("admit"), calls.index("single"))
                self.assertEqual(e.tx.admission.failures, 1)                       # exactly one conversion
                self.assertEqual(e.tx.admission.outstanding, 0)
                self.assertEqual(rec.state, O.FAILED)                              # T4 (AT-14 parameter failure)

    def test_body_probe_failure_inside_cleanup_still_converts_once(self):
        """An exception from the classification itself is inside the exactly-once cleanup (no slot leak)."""
        e = TX.Env()
        res, h = e.start()

        def boom():
            raise RuntimeError("synthetic classification fault")
        with self.assertRaises(RuntimeError):
            asyncio.run(e.tx.callback(raw_query=e.query(res.location), txn_handle=h, body_present=boom))
        self.assertEqual((e.adm.failures, e.adm.outstanding), (1, 0))

    def test_structural_refusal_precedes_admission(self):
        e = R.Env()
        txn, q = e.sign_in()
        with _order_spies(e) as calls:
            status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback",
                                     _cb_headers(txn, [(b"content-encoding", b"gzip")]), query=q)
        self.assertEqual(status, 400)
        self.assertEqual(calls, [])                                                # no admission, no parsing
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (0, 0))
        self.assertEqual(R.hget(hdrs, b"set-cookie"), [])

    def test_positive_control_success_unchanged(self):
        e = R.Env()
        txn, q = e.sign_in()
        status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback", _cb_headers(txn), query=q)
        self.assertEqual(status, 200)
        self.assertEqual((e.tx.admission.failures, e.tx.admission.outstanding), (0, 0))


# ---------------------------------------------------------------------------------------------------------- F2
class _Clock:
    def __init__(self, now: int) -> None:
        self.now = now

    def __call__(self) -> int:
        return self.now


class _FakeConn:
    """psycopg.AsyncConnection double. `at_deadline` names the phase whose completion moves the clock to D."""

    def __init__(self, clock: _Clock, deadline: int, at_deadline: str | None) -> None:
        self.clock, self.deadline, self.at_deadline = clock, deadline, at_deadline
        self.info = types.SimpleNamespace(backend_pid=4242, server_version=160016)
        self.closed = False
        self.close_calls = 0
        self.statements: list = []

    def _done(self, phase: str) -> None:
        if phase == self.at_deadline:
            self.clock.now = self.deadline

    async def set_isolation_level(self, _level):
        self._done("isolation")

    async def set_read_only(self, _ro):
        self._done("read_only")

    async def execute(self, sql_text):
        self.statements.append(sql_text)
        self._done("set_local")

    async def close(self):
        self.close_calls += 1
        self.closed = True

    async def cancel_safe(self, timeout=None):
        return None


def _broker(clock_conn):
    cfg = types.SimpleNamespace(server_hostname="db", host_address="10.0.0.1", port=5432, dbname="dpt_u03",
                                ca_file="/x", group_role="dpt_catalogue_reader")
    b = B.Broker(cfg, lambda: {"dpta_aaaaaaaaaaaaaaaa"})

    async def fake_checks(conn, snap, *, bootstrap):
        conn._done("checks")
    b._checks = fake_checks
    return b


_SNAP = types.SimpleNamespace(login="dpta_aaaaaaaaaaaaaaaa", load_seq=1, state="VERIFIED", role_oid=1,
                              actor_ref="actor-1", secret="x" * 43)


class S9_F2_BrokerDeadline(unittest.TestCase):
    PHASES = ("acquire", "isolation", "read_only", "checks", "set_local")

    def test_each_setup_phase_completing_at_D_runs_no_operation(self):
        """RED at 10e633e for `set_local`: the operation was created after the final setup await with no fresh
        now < D check."""
        for phase in self.PHASES:
            with self.subTest(phase=phase):
                clock = _Clock(1_000_000)
                D = clock.now + 1000
                conn = _FakeConn(clock, D, phase)
                calls = []

                async def connect(**_kw):
                    conn._done("acquire")
                    return conn

                async def op(c):
                    calls.append(c)
                    return "result"
                b = _broker(conn)
                with mock.patch.object(B, "_now_ms", clock), \
                        mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
                    with self.assertRaises(SafeError):
                        asyncio.run(b.run(_SNAP, op, deadline_ms=D))
                self.assertEqual(calls, [])                                       # zero operation calls
                self.assertEqual(conn.close_calls, 1)                             # the connection is not kept
                self.assertIn(b.leases[-1].states[-1], (B.CLOSED, B.DISCARDED))    # consistent disposition
                self.assertEqual(b.late_rejected, 0)

    def test_positive_control_operation_runs_before_D(self):
        clock = _Clock(1_000_000)
        conn = _FakeConn(clock, clock.now + 1000, None)

        async def connect(**_kw):
            return conn

        async def op(c):
            return "result"
        b = _broker(conn)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            self.assertEqual(asyncio.run(b.run(_SNAP, op, deadline_ms=clock.now + 1000)), "result")
        self.assertEqual(b.leases[-1].states[-1], B.CLOSED)
        self.assertTrue(any(s.startswith("SET LOCAL statement_timeout") for s in conn.statements))

    def test_acquisition_waits_only_the_remaining_budget(self):
        """RED at 10e633e: acquisition always waited up to the fixed 500 ms, past a nearer D (real clock)."""
        cancelled = []

        async def slow_connect(**_kw):
            try:
                await asyncio.sleep(0.4)
            except asyncio.CancelledError:
                cancelled.append(True)
                raise
            return _FakeConn(_Clock(0), 0, None)

        async def op(c):
            raise AssertionError("must not run")
        b = _broker(None)
        t0 = time.monotonic()
        with mock.patch.object(B.psycopg.AsyncConnection, "connect", slow_connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, op, deadline_ms=B._now_ms() + 100))
        elapsed = time.monotonic() - t0
        self.assertLess(elapsed, 0.3, elapsed)
        self.assertEqual(cancelled, [True])                                       # the attempt was abandoned

    def test_no_connection_attempt_at_or_after_D(self):
        attempts = []

        async def connect(**_kw):
            attempts.append(1)
            raise AssertionError("must not connect")
        b = _broker(None)
        clock = _Clock(5_000_000)
        with mock.patch.object(B, "_now_ms", clock), mock.patch.object(B.psycopg.AsyncConnection, "connect", connect):
            with self.assertRaises(SafeError):
                asyncio.run(b.run(_SNAP, lambda c: None, deadline_ms=clock.now))
        self.assertEqual(attempts, [])

    def test_deadline_does_not_leak_outside_run(self):
        self.assertIsNone(B._DEADLINE.get())


# ---------------------------------------------------------------------------------------------------------- F3
class S9_F3_RecordTransitions(PrimitiveBase):
    def _eligible(self):
        lease, handle, _ = self.pipeline(3)
        rec = lease.record
        self.assertEqual((lease.state, rec.state), (P.HANDED_OFF, P.R_ELIGIBLE))
        return lease, handle, rec

    def _expire_session_observed(self):
        """The session's idle expiry is reached and observed by a session-store step (lookup)."""
        self.s.idle_expiry = self.clock.now_ms() + 10
        self.clock.advance(10)
        self.assertIsNone(self.auth.sessions.lookup(self.secret, self.clock.now_ms()))
        self.assertEqual((self.s.active, self.s.end_reason), (False, "expired"))

    def test_expiry_only_gives_EXPIRED_in_the_observing_step_and_reclaims(self):
        """RED at 10e633e: the record stayed live after the session's expiry, and `confirm` then labelled it
        INVALIDATED."""
        lease, handle, rec = self._eligible()
        self._expire_session_observed()
        self.assertEqual(rec.state, P.R_EXPIRED)
        self.assertNotIn(rec.verifier, self.auth.records)                         # reclaimed in the same step
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
        self.assertEqual(rec.state, P.R_EXPIRED)
        self.assertEqual(lease.state, P.HANDED_OFF)                               # lease untouched (T-1)

    def test_confirm_classifies_an_expiry_only_end_as_EXPIRED(self):
        """The confirm path itself: a record still live when its session's expiry-only end is observed."""
        lease, handle, rec = self._eligible()
        with mock.patch.object(self.auth.sessions, "on_expired", None):   # isolate the confirm path
            self._expire_session_observed()
        self.assertEqual(rec.state, P.R_ELIGIBLE)
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
        self.assertEqual(rec.state, P.R_EXPIRED)

    def test_order_expiry_then_login_revocation_keeps_EXPIRED(self):
        lease, handle, rec = self._eligible()
        self.auth.finish(lease)                                                   # lease removed (absent)
        self.assertNotIn(lease.id, self.auth.leases)
        self._expire_session_observed()
        self.auth.revoke_login(self.mgr.login, "binding_change")
        self.assertEqual(rec.state, P.R_EXPIRED)                                  # first terminal wins

    def test_order_revocation_then_expiry_keeps_INVALIDATED(self):
        lease, handle, rec = self._eligible()
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(rec.state, P.R_INVALIDATED)
        self.clock.advance(10_000_000)
        self.auth.purge()
        self.assertEqual(rec.state, P.R_INVALIDATED)

    def test_same_step_revocation_observing_a_passed_bound_gives_INVALIDATED(self):
        lease, handle, rec = self._eligible()
        self.clock.set(rec.expiry)                                                # bound passed, not yet observed
        self.auth.revoke_login(self.mgr.login, "binding_change")
        self.assertEqual(rec.state, P.R_INVALIDATED)                              # PH-10 precedence

    def test_login_revocation_transitions_a_record_whose_session_left_the_store(self):
        """Independent of the lease: a HANDED_OFF lease already removed and a session no longer in the store."""
        lease, handle, rec = self._eligible()
        self.auth.finish(lease)
        with mock.patch.object(self.auth.sessions, "on_expired", None):   # a record left live by an ended
            self._expire_session_observed()                                       # session (isolated)
        self.assertNotIn(self.s, self.auth.sessions.all())
        self.assertEqual(rec.state, P.R_ELIGIBLE)
        self.auth.revoke_login(self.mgr.login, "binding_change")
        self.assertEqual(rec.state, P.R_INVALIDATED)                              # RED at 10e633e: stayed live
        self.assertNotIn(rec.verifier, self.auth.records)

    def test_wrong_owner_leaves_record_unchanged(self):
        lease, handle, rec = self._eligible()
        other_secret, _ = self.auth.issue_session(self.mgr.login)
        self.assertFalse(self.auth.confirm(handle, other_secret, "rr-1"))
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-other"))
        self.assertEqual(rec.state, P.R_ELIGIBLE)
        self.assertTrue(self.auth.confirm(handle, self.secret, "rr-1"))           # still confirmable by its owner

    def test_capacity_slot_free_immediately_after_expiry(self):
        leases = []
        for i in range(2):                                                        # per-session in-flight limit 2
            lease, _, _ = self.pipeline(1, request_ref=f"rr-{i}")
            leases.append(lease)
        self._expire_session_observed()
        self.assertEqual(len(self.auth.records), 0)
        self.assertTrue(all(lease.record.state == P.R_EXPIRED for lease in leases))


# ---------------------------------------------------------------------------------------------------------- F4
LIVE_ONLY = ("code_verifier", "nonce", "state_param", "return_route", "intent", "lang")


class S9_F4_TerminalRetention(unittest.TestCase):
    def assertMinimal(self, rec, *, session_kept=False):
        for f in LIVE_ONLY:
            self.assertEqual(getattr(rec, f), "", f)
        self.assertEqual((rec.config_version, rec.epoch_start, rec.owner), (0, 0, None))
        if not session_kept:
            self.assertIsNone(rec.session_id)
        self.assertIn(rec.state, O.TERMINAL)
        self.assertEqual(len(rec.verifier), 32)                                   # lookup key kept
        self.assertIsNotNone(rec.lineage)

    def test_every_terminal_transition_minimizes(self):
        """RED at 10e633e: live-only material (PKCE verifier, nonce, state, intent, owner …) stayed in tombstones."""
        # T8 expiry by purge
        e = TX.Env()
        _, h = e.start()
        rec = e.rec(h)
        e.clock.advance(O.LIFETIME_MS)
        e.tx.purge()
        self.assertEqual(rec.state, O.EXPIRED)
        self.assertMinimal(rec)
        # T2 supersede
        e = TX.Env()
        _, h = e.start()
        rec = e.rec(h)
        e.start(txn=h)
        self.assertEqual(rec.state, O.SUPERSEDED)
        self.assertMinimal(rec)
        # T4 failure (provider denial)
        e = TX.Env()
        res, h = e.start()
        rec = e.rec(h)
        self.assertEqual(e.callback(h, e.query(res.location, error=True)).row, "T4")
        self.assertMinimal(rec)
        # T5 completion: the issued session is the one kept reference
        e = TX.Env()
        res, h = e.start(ret="explore", lang="th")
        rec = e.rec(h)
        out = e.callback(h, e.query(res.location))
        self.assertEqual((out.row, out.ok, out.return_route, out.lang), ("T5", True, "explore", "th"))
        self.assertMinimal(rec, session_kept=True)
        self.assertTrue(e.authority.sessions.by_id(rec.session_id).active)   # S11: identifier only
        # T7 owner failure (token endpoint failure)
        e = TX.Env()
        res, h = e.start()
        rec = e.rec(h)

        async def fail():
            raise O.ProofError("synthetic")
        e.hook = fail
        self.assertFalse(e.callback(h, e.query(res.location)).ok)
        self.assertEqual(rec.state, O.FAILED)
        self.assertMinimal(rec)

    def test_former_owner_after_supersession_gets_T12_and_nothing_issued(self):
        e = TX.Env()
        res, h = e.start()
        rec = e.rec(h)
        q = e.query(res.location)

        async def restart():
            e.start(txn=h)                                                         # supersedes during exchange
        e.hook = restart
        out = e.callback(h, q)
        self.assertEqual((out.row, out.ok), ("T12", False))
        self.assertEqual(rec.state, O.SUPERSEDED)
        self.assertMinimal(rec)
        self.assertEqual(len(e.authority.sessions), 0)

    def test_tombstone_start_revokes_the_completed_session(self):
        e = TX.Env()
        res, h = e.start()
        e.callback(h, e.query(res.location))
        rec = e.rec(h)
        s = e.issued[rec.session_id]                                               # S11: identifier only
        self.assertTrue(s.active)
        r2, _ = e.start(txn=h)
        self.assertEqual(r2.row, "T2a")
        self.assertFalse(s.active)                                                 # AT-11 (e) still holds
        self.assertEqual(e.callback(h, e.query(res.location)).row, "T9")          # replay refused

    def test_lineage_bounded_under_repeated_serial_renewal(self):
        """RED at 10e633e: Lineage.sessions grew by one ended session object per renewal."""
        e = TX.Env()
        res, h = e.start()
        e.callback(h, e.query(res.location))
        lineage = e.rec(h).lineage
        for _ in range(25):
            e.clock.advance(1000)
            res, h2 = e.start(txn=h)
            self.assertEqual(e.callback(h2, e.query(res.location)).row, "T5")
            e.tx.admission._starts._ts.clear()                                     # start rate is not under test
            h = h2
        self.assertLessEqual(len(lineage.session_ids), 1)                        # S11: identifiers only
        self.assertTrue(all(e.authority.sessions.by_id(i) is not None for i in lineage.session_ids))
        self.assertLessEqual(len(e.tx.records), O.MAX_RECORDS)


# ---------------------------------------------------------------------------------------------------------- F5
class S9_F5_M7StartupValue(unittest.TestCase):
    def test_m7_compares_the_exact_fixed_value(self):
        """RED at 10e633e: M7 only required that some search_path setting exist."""
        m7 = dict(B.G1_CHECKS)["M7"]
        self.assertIn("%(m7_config)s", m7)
        self.assertNotIn("LIKE", m7)
        self.assertEqual(B.PRINCIPAL_ID_PROCONFIG, "search_path=pg_catalog,dpt,pg_temp")   # migration 005 text


if __name__ == "__main__":
    unittest.main()
