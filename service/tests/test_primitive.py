"""U03-T25, T30, T31, T32, T33, T44 and the I-PUB rows of U03-T47 (P-1 to P-15): the authorization,
reservation and handoff primitive with the synthetic controlled enqueue, on a controllable monotonic clock.
One oracle (O-PUB, U03 r7 §5B) governs every expectation below."""
from __future__ import annotations

import asyncio
import itertools
import unittest

from service.principal import primitive as P
from service.principal.clock import ManualClock
from service.principal.errors import SafeError
from service.tests.support.fakes import StubManager, SyntheticEmitter

INVALIDATING = ("revoke", "binding", "credential", "epoch", "cancel")
EXPIRING = ("request", "rights", "selection", "idle", "absolute", "gate_age")


class Base(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock(50_000_000)
        self.auth = P.Authority(self.clock)
        self.mgr = StubManager()
        self.auth.register_binding(self.mgr)
        self.auth.epochs.update({"rights": 1, "selection": 1})
        self.secret, self.s = self.auth.issue_session(self.mgr.login)

    def pipeline(self, position, *, emitter=None, deadlines=None, secret=None, request_ref="rr-1"):
        secret = secret or self.secret
        lease = self.auth.admit(secret)
        self.assertEqual(self.auth.authorize(lease), P.AUTHORIZED)
        now = self.clock.now_ms()
        dl = {"request": now + 5000, "rights": now + 4000, "selection": now + 4500}
        dl.update(deadlines or {})
        handle = self.auth.reserve(lease, epochs={"rights": 1, "selection": 1}, t_gate=now, deadlines=dl,
                                   request_ref=request_ref)
        em = emitter or SyntheticEmitter()
        if position >= 2:
            self.assertEqual(self.auth.emit_start(lease, em, {"status": 200, "handle": handle}).lease_state,
                             P.START_HANDED_OFF)
        if position >= 3:
            self.assertEqual(self.auth.emit_body(lease, em, b"{}").lease_state, P.HANDED_OFF)
        if position >= 4:
            self.assertTrue(self.auth.confirm(handle, secret, request_ref))
        return lease, handle, em

    # event application (each is the authority step that makes e take effect)
    def apply(self, event, lease):
        t0 = lease.t_gate
        if event == "revoke":
            g = self.s.generation
            self.auth.revoke_session(self.s, "revoked")
            self.assertEqual(self.s.generation, g + 1)  # incremented before revoke returns
        elif event == "binding":
            self.mgr.bump(binding_version=1)
            self.auth.revoke_login(self.mgr.login, "binding_change")
        elif event == "credential":
            self.mgr.bump(credential_generation=1)
            self.auth.revoke_login(self.mgr.login, "binding_change")
        elif event == "epoch":
            self.auth.set_epoch("rights", 2)
        elif event == "cancel":
            self.auth.cancel(lease)
        elif event in ("request", "rights", "selection"):
            self.clock.set(max(self.clock.now_ms(), dict(lease.deadlines)[event]))
        elif event == "idle":
            self.clock.set(max(self.clock.now_ms(), self.s.idle_expiry))
        elif event == "absolute":
            self.clock.set(max(self.clock.now_ms(), self.s.absolute_expiry))
        elif event == "gate_age":
            self.clock.set(t0 + 101)
        else:
            raise AssertionError(event)

    def near_deadlines(self, event):
        """Put the deadline under test 50 ms after t_gate so it is reached before gate age (isolation)."""
        now = self.clock.now_ms()
        if event in ("request", "rights", "selection"):
            return {event: now + 50}
        if event == "idle":
            self.s.idle_expiry = now + 50
        if event == "absolute":
            self.s.absolute_expiry = now + 50
            self.s.idle_expiry = min(self.s.idle_expiry, self.s.absolute_expiry)
        return {}


class T30_OPUB_Matrix(Base):
    """U03-T30: O-PUB outcomes at P1, P2, P3 (and P4) for every event in E."""

    def _expect(self, event):
        return (P.INVALIDATED, P.R_INVALIDATED) if event in INVALIDATING else (P.EXPIRED, P.R_EXPIRED)

    def run_case(self, event, position):
        self.setUp()
        # the admit step touches the session's idle expiry, so idle/absolute are set after reserve
        dl = self.near_deadlines(event) if event in ("request", "rights", "selection") else {}
        lease, handle, em = self.pipeline(position, deadlines=dl)
        if event in ("idle", "absolute"):
            self.near_deadlines(event)
        calls_before = list(em.calls)
        if position == 3 and event == "gate_age":
            return  # gate age is a bound before handoff only (not an event at P3/P4)
        self.apply(event, lease)
        lease_exp, rec_exp = self._expect(event)
        if position == 1:
            r = self.auth.emit_start(lease, em, {"handle": handle})
            self.assertEqual(r.lease_state, lease_exp, (event, position))
            self.assertEqual(lease.record.state, rec_exp, (event, position))
            self.assertEqual(em.calls, calls_before, "the synthetic enqueue receives nothing at P1")
        elif position == 2:
            r = self.auth.emit_body(lease, em, b"{}")
            self.assertEqual(lease.state, lease_exp, (event, position))
            self.assertEqual(lease.record.state, rec_exp, (event, position))
            self.assertNotIn("body", em.kinds(), "no body ever at P2")
            self.assertEqual([k for k, *_ in em.calls], ["start"], "holds the start only")
            if event not in INVALIDATING:
                self.assertTrue(r.abort_connection)  # T-5 (for revocation the caller aborts on revoke)
            again = self.auth.emit_body(lease, em, b"{}")
            self.assertEqual(again.lease_state, lease_exp)
            self.assertFalse(again.enqueued)  # T-4: a later emit_body changes nothing
        elif position == 3:
            self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
            self.assertEqual(lease.state, P.HANDED_OFF, "bytes already handed off stay (C5)")
            self.assertEqual(lease.record.state, rec_exp, (event, position))
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"), "confirmation refused")
        self.assertEqual(self.auth.records, {}, "slot reclaimed")

    def test_matrix_P1_P2_P3(self):
        for event in INVALIDATING + EXPIRING:
            for position in (1, 2, 3):
                with self.subTest(event=event, position=position):
                    self.run_case(event, position)

    def test_P4_consumed_unchanged(self):
        for event in INVALIDATING + ("request", "idle", "absolute"):
            with self.subTest(event=event):
                self.setUp()
                lease, handle, em = self.pipeline(4)
                self.assertEqual(lease.record.state, P.R_CONSUMED)
                self.apply(event, lease)
                self.assertEqual(lease.state, P.HANDED_OFF)
                self.assertEqual(lease.record.state, P.R_CONSUMED)
                self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))  # single use


class T31_Boundaries(Base):
    def test_gate_age(self):
        for delta, ok in ((99, True), (100, True), (101, False)):
            with self.subTest(delta=delta):
                self.setUp()
                lease, handle, em = self.pipeline(1)
                self.clock.set(lease.t_gate + delta)
                r = self.auth.emit_start(lease, em, {"handle": handle})
                self.assertEqual(r.lease_state, P.START_HANDED_OFF if ok else P.EXPIRED)

    def test_each_strict_deadline(self):
        for event in ("request", "rights", "selection", "idle", "absolute"):
            for offset, ok in ((-1, True), (0, False)):
                with self.subTest(deadline=event, offset=offset):
                    self.setUp()
                    dl = self.near_deadlines(event) if event in ("request", "rights", "selection") else {}
                    lease, handle, em = self.pipeline(1, deadlines=dl)
                    if event in ("idle", "absolute"):
                        self.near_deadlines(event)
                    d = {"idle": self.s.idle_expiry, "absolute": self.s.absolute_expiry}.get(event) or dict(lease.deadlines)[event]
                    self.clock.set(d + offset)
                    r = self.auth.emit_start(lease, em, {"handle": handle})
                    self.assertEqual(r.lease_state, P.START_HANDED_OFF if ok else P.EXPIRED)


class T32_SingleStepRevocation(Base):
    def test_revoke_while_held_before_each_handoff(self):
        for position in (1, 2):
            with self.subTest(position=position):
                self.setUp()
                secret_b, s_b = self.auth.issue_session(self.mgr.login)
                lease, handle, em = self.pipeline(position)
                other, other_handle, other_em = self.pipeline(1, secret=secret_b, request_ref="rr-b")
                g = self.s.generation
                affected = self.auth.revoke_session(self.s, "revoked")
                self.assertEqual(self.s.generation, g + 1)
                self.assertIn(lease, affected)
                self.assertEqual(lease.state, P.INVALIDATED)
                fn = self.auth.emit_start if position == 1 else self.auth.emit_body
                r = fn(lease, em, {"handle": handle} if position == 1 else b"{}")
                self.assertFalse(r.enqueued)
                # the second session proceeds: no lock held
                self.assertEqual(self.auth.emit_start(other, other_em, {"handle": other_handle}).lease_state,
                                 P.START_HANDED_OFF)
                self.assertEqual(self.auth.emit_body(other, other_em, b"{}").lease_state, P.HANDED_OFF)
                self.assertTrue(self.auth.confirm(other_handle, secret_b, "rr-b"))

    def test_cancelled_cleanup_await_leaves_invalidation(self):
        lease, handle, em = self.pipeline(1)

        async def scenario():
            affected = self.auth.revoke_session(self.s, "revoked")  # one step; returns at once

            async def cleanup():
                await asyncio.sleep(10)
            task = asyncio.create_task(cleanup())
            await asyncio.sleep(0)
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
            return affected
        asyncio.run(scenario())
        self.assertEqual(lease.state, P.INVALIDATED)
        self.assertFalse(self.auth.emit_start(lease, em, {"handle": handle}).enqueued)
        with self.assertRaises(SafeError):
            self.auth.admit(self.secret)  # P-7: another lease of the same session cannot even be admitted


class T33_PublicationRecords(Base):
    def test_handle_in_start_metadata_only(self):
        lease, handle, em = self.pipeline(3)
        start = [p for k, p, o in em.calls if k == "start"][0]
        body = [p for k, p, o in em.calls if k == "body"][0]
        self.assertEqual(start["handle"], handle)
        self.assertNotIn(handle.encode(), body)
        self.assertEqual(len(handle), 43)
        self.assertNotIn(handle, str(self.auth.audit.snapshot_for_tests()))  # never in the audit ring

    def test_confirm_refusals_and_wrong_owner_unchanged(self):
        secret_b, s_b = self.auth.issue_session(self.mgr.login)
        lease, handle, em = self.pipeline(2)
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))  # before handoff (RESERVED)
        self.assertEqual(lease.record.state, P.R_RESERVED)
        self.auth.emit_body(lease, em, b"{}")
        self.assertFalse(self.auth.confirm(handle, secret_b, "rr-1"))   # wrong session
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-X"))  # wrong request_ref
        self.assertEqual(lease.record.state, P.R_ELIGIBLE, "a wrong owner leaves the record unchanged")
        self.assertTrue(self.auth.confirm(handle, self.secret, "rr-1"))
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))  # replay
        self.assertFalse(self.auth.confirm("A" * 43, self.secret, "rr-1"))  # unknown
        self.assertEqual(self.auth.confirm_refusals, 5)

    def test_capacity_per_session_and_total(self):
        handles = []
        for i in range(4):
            lease, h, em = self.pipeline(3, request_ref=f"r{i}")
            self.auth.finish(lease)  # database lease cleaned up; the record survives (PH-7)
            handles.append(h)
        lease = self.auth.admit(self.secret)
        self.auth.authorize(lease)
        now = self.clock.now_ms()
        with self.assertRaises(SafeError) as cm:
            self.auth.reserve(lease, epochs={"rights": 1, "selection": 1}, t_gate=now,
                              deadlines={"request": now + 5000}, request_ref="r5")
        self.assertEqual(cm.exception.code, "temporarily_unavailable")
        self.assertEqual(lease.state, P.REFUSED)
        self.auth.finish(lease)
        # total ≤ 16: four subjects-worth of sessions
        mgrs = [StubManager(login=f"dpta_{c * 16}", subject=f"sub-{c}") for c in "bcdefg"]
        count = 4
        refused = False
        for m in mgrs:
            self.auth.register_binding(m)
            sec, _ = self.auth.issue_session(m.login)
            for i in range(4):
                try:
                    lz, h, em = self.pipeline(3, secret=sec, request_ref=f"{m.login}-{i}")
                    self.auth.finish(lz)
                    count += 1
                except SafeError:
                    refused = True
        self.assertEqual(count, 16)
        self.assertTrue(refused)
        self.assertEqual(len(self.auth.records), 16)

    def test_each_expiry_bound(self):
        for which in ("ttl", "request", "rights", "absolute", "idle"):
            for offset, ok in ((-1, True), (0, False)):
                with self.subTest(bound=which, offset=offset):
                    self.setUp()
                    now = self.clock.now_ms()
                    dl = {"request": now + 1500} if which == "request" else {"rights": now + 1200} if which == "rights" else {}
                    lease, handle, em = self.pipeline(3, deadlines=dl)
                    if which == "absolute":
                        self.s.absolute_expiry = now + 800
                        lease.record.expiry = min(lease.record.expiry, self.s.absolute_expiry)
                        self.s.idle_expiry = min(self.s.idle_expiry, self.s.absolute_expiry)
                    if which == "idle":
                        self.s.idle_expiry = now + 700
                    bound = {"ttl": lease.record.reserved_at + 2000, "request": now + 1500, "rights": now + 1200,
                             "absolute": now + 800, "idle": now + 700}[which]
                    self.clock.set(bound + offset)
                    self.assertEqual(self.auth.confirm(handle, self.secret, "rr-1"), ok)
                    if not ok:
                        self.assertEqual(lease.record.state, P.R_EXPIRED)

    def test_purge_and_restart(self):
        lease, handle, em = self.pipeline(3)
        self.clock.advance(2000)
        self.auth.purge()
        self.assertEqual(lease.record.state, P.R_EXPIRED)
        self.assertEqual(self.auth.records, {})
        lease2, handle2, _ = self.pipeline(3, request_ref="r2")
        restarted = P.Authority(self.clock)  # a restart drops every record and every session
        self.assertFalse(restarted.confirm(handle2, self.secret, "r2"))


class T44_EnqueueOutcomes(Base):
    def test_outcomes_at_each_position(self):
        for mode in ("raise", "would_block", "unknown", "timeout"):
            for position in ("start", "body"):
                with self.subTest(mode=mode, position=position):
                    self.setUp()
                    em = SyntheticEmitter("accepted")
                    lease, handle, _ = self.pipeline(1, emitter=em)
                    if position == "body":
                        self.auth.emit_start(lease, em, {"handle": handle})
                    em.mode = mode
                    calls = len(em.calls)
                    fn = self.auth.emit_start if position == "start" else self.auth.emit_body
                    r = fn(lease, em, {"handle": handle} if position == "start" else b"{}")
                    self.assertEqual(lease.state, P.ABORTED)
                    self.assertEqual(lease.record.state, P.R_INVALIDATED)
                    self.assertEqual(r.abort_connection, position == "body")
                    self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
                    if mode == "would_block":
                        self.assertEqual(r.delivery, "definite_refusal")
                        self.assertIsNone(em.calls[-1][1], "the emitter took nothing")
                    else:
                        self.assertEqual(r.delivery, "unknown")  # never asserted either way
                        self.assertEqual(em.calls[-1][1], "UNKNOWN")
                    em.mode = "accepted"
                    again = self.auth.emit_body(lease, em, b"{}")
                    self.assertFalse(again.enqueued)
                    self.assertEqual(len(em.calls), calls + 1, "no further enqueue call for that lease")
                    # P-13: later revoke / cancel / deadline leave ABORTED and INVALIDATED
                    self.auth.cancel(lease)
                    self.clock.advance(10_000)
                    self.auth.revoke_session(self.s, "revoked")
                    self.assertEqual(lease.state, P.ABORTED)
                    self.assertEqual(lease.record.state, P.R_INVALIDATED)


class T47_IPUB(Base):
    def test_P1(self):
        lease, handle, em = self.pipeline(1)
        self.auth.revoke_session(self.s, "revoked")
        r = self.auth.emit_start(lease, em, {"handle": handle})
        self.assertEqual((r.lease_state, r.record_state, r.enqueued), (P.INVALIDATED, P.R_INVALIDATED, False))

    def test_P2(self):
        lease, handle, em = self.pipeline(2)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual((lease.state, lease.record.state), (P.INVALIDATED, P.R_INVALIDATED))
        r = self.auth.emit_body(lease, em, b"{}")
        self.assertFalse(r.enqueued)
        self.assertEqual(lease.state, P.INVALIDATED)

    def test_P3(self):
        lease, handle, em = self.pipeline(3)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(lease.record.state, P.R_INVALIDATED)
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))

    def test_P4(self):
        lease, handle, em = self.pipeline(4)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(lease.record.state, P.R_CONSUMED)  # nothing to invalidate in U03 (UP-G1 is U07)

    def test_P5(self):
        em = SyntheticEmitter("would_block")
        lease, handle, _ = self.pipeline(1, emitter=em)
        r = self.auth.emit_start(lease, em, {"handle": handle})
        self.assertEqual((lease.state, lease.record.state, r.delivery), (P.ABORTED, P.R_INVALIDATED, "definite_refusal"))
        self.assertFalse(self.auth.emit_body(lease, SyntheticEmitter(), b"{}").enqueued)

    def test_P6(self):
        lease, handle, em = self.pipeline(1)
        self.clock.set(lease.t_gate + 101)
        r = self.auth.emit_start(lease, em, {"handle": handle})
        self.assertEqual((r.lease_state, r.record_state, r.enqueued), (P.EXPIRED, P.R_EXPIRED, False))

    def test_P7(self):
        T32_SingleStepRevocation.test_cancelled_cleanup_await_leaves_invalidation(self)

    def test_P8(self):
        secret_b, s_b = self.auth.issue_session(self.mgr.login)
        lb, hb, eb = self.pipeline(2, secret=secret_b, request_ref="b")
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(self.auth.emit_body(lb, eb, b"{}").lease_state, P.HANDED_OFF)

    def test_P9(self):
        for mode in ("unknown", "raise", "timeout"):
            with self.subTest(mode=mode):
                self.setUp()
                em = SyntheticEmitter()
                lease, handle, _ = self.pipeline(2, emitter=em)
                em.mode = mode
                r = self.auth.emit_body(lease, em, b"{}")
                self.assertEqual((lease.state, lease.record.state, r.abort_connection, r.delivery),
                                 (P.ABORTED, P.R_INVALIDATED, True, "unknown"))
                self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))

    def test_P10(self):
        lease, handle, em = self.pipeline(2)
        self.clock.set(lease.t_gate + 101)
        r = self.auth.emit_body(lease, em, b"{}")
        self.assertEqual((lease.state, lease.record.state, r.abort_connection), (P.EXPIRED, P.R_EXPIRED, True))
        self.assertNotIn("body", em.kinds())

    def test_P11(self):
        lease, handle, em = self.pipeline(3)
        self.auth.finish(lease)
        self.assertNotIn(lease.id, self.auth.leases)
        self.assertTrue(self.auth.confirm(handle, self.secret, "rr-1"))

    def test_P12(self):
        lease, handle, em = self.pipeline(1, deadlines={"request": self.clock.now_ms() + 10})
        self.clock.advance(10)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual((lease.state, lease.record.state), (P.INVALIDATED, P.R_INVALIDATED))
        self.auth.cancel(lease)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual((lease.state, lease.record.state), (P.INVALIDATED, P.R_INVALIDATED))

    def test_P13(self):
        em = SyntheticEmitter()
        lease, handle, _ = self.pipeline(2, emitter=em)
        em.mode = "raise"
        self.auth.emit_body(lease, em, b"{}")
        n = len(em.calls)
        secret_b, s_b = self.auth.issue_session(self.mgr.login)
        g = self.s.generation
        self.auth.revoke_session(self.s, "revoked")
        self.clock.set(dict(lease.deadlines)["request"])
        self.assertEqual((lease.state, lease.record.state), (P.ABORTED, P.R_INVALIDATED))
        self.assertEqual(len(em.calls), n)
        self.assertEqual(self.s.generation, g + 1)

    def test_P14(self):
        lease, handle, em = self.pipeline(3)
        self.clock.advance(2000)
        self.auth.purge()
        self.assertEqual(lease.record.state, P.R_EXPIRED)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(lease.record.state, P.R_EXPIRED)
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
        self.assertEqual(lease.state, P.HANDED_OFF)
        # variant: revoke is the first step to observe the passed bound → INVALIDATED
        self.setUp()
        lease, handle, em = self.pipeline(3)
        self.clock.advance(2000)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual(lease.record.state, P.R_INVALIDATED)
        # second run: revoke before the bound → INVALIDATED stays after the bound
        self.setUp()
        lease, handle, em = self.pipeline(3)
        self.auth.revoke_session(self.s, "revoked")
        self.clock.advance(3000)
        self.auth.purge()
        self.assertEqual((lease.state, lease.record.state), (P.HANDED_OFF, P.R_INVALIDATED))

    def test_P15(self):
        lease, handle, em = self.pipeline(3)
        self.assertIsNotNone(lease.record.proof)
        n = len(em.calls)
        self.auth.cancel(lease)
        self.assertEqual((lease.state, lease.record.state), (P.HANDED_OFF, P.R_INVALIDATED))
        self.assertEqual(self.auth.records, {})
        self.assertFalse(self.auth.confirm(handle, self.secret, "rr-1"))
        g = self.s.generation
        self.auth.cancel(lease)
        self.auth.revoke_session(self.s, "revoked")
        self.assertEqual((lease.state, lease.record.state), (P.HANDED_OFF, P.R_INVALIDATED))
        self.assertEqual(self.s.generation, g + 1)
        self.assertEqual(len(em.calls), n)


class T25_Interleavings(Base):
    """Every placement of one or two interfering operations (revoke, cancel) between the steps of one
    lease's pipeline, with a second session's lease interleaved, under accepted and unknown enqueue."""

    PIPE = ("emit_start", "emit_body", "confirm")

    def test_all_placements(self):
        cases = 0
        for mode in ("accepted", "unknown"):
            for k in (1, 2):
                for ops in itertools.permutations(("revoke", "cancel"), k):
                    for slots in itertools.combinations_with_replacement(range(len(self.PIPE) + 1), k):
                        self.setUp()
                        secret_b, _ = self.auth.issue_session(self.mgr.login)
                        em = SyntheticEmitter(mode)
                        lease, handle, _ = self.pipeline(1, emitter=em)
                        other, oh, oem = self.pipeline(1, secret=secret_b, request_ref="other")
                        plan = list(self.PIPE)
                        for op, slot in sorted(zip(ops, slots), key=lambda x: x[1], reverse=True):
                            plan.insert(slot, op)
                        effective = False
                        for step in plan:
                            terminal_before = lease.state in P.LEASE_TERMINAL
                            state_before = lease.state
                            rec_before = lease.record.state
                            calls_before = len(em.calls)
                            if step == "revoke":
                                self.auth.revoke_session(self.s, "revoked")
                                effective = True
                            elif step == "cancel":
                                self.auth.cancel(lease)
                                effective = True
                            elif step == "emit_start":
                                self.auth.emit_start(lease, em, {"handle": handle})
                            elif step == "emit_body":
                                if lease.state == P.START_HANDED_OFF or lease.state in P.LEASE_TERMINAL:
                                    self.auth.emit_body(lease, em, b"{}")
                            elif step == "confirm":
                                ok = self.auth.confirm(handle, self.secret, "rr-1")
                                if effective:
                                    self.assertFalse(ok, plan)
                            if effective and step in ("emit_start", "emit_body"):
                                self.assertEqual(len(em.calls), calls_before, f"enqueue after effect: {plan}")
                            if terminal_before:
                                self.assertEqual(lease.state, state_before, f"terminal lease changed: {plan}")
                            if rec_before in P.RECORD_TERMINAL:
                                self.assertEqual(lease.record.state, rec_before, f"terminal record changed: {plan}")
                            if lease.record.state == P.R_ELIGIBLE:
                                self.assertIsNotNone(lease.record.proof)
                        # the other session proceeds untouched
                        self.assertEqual(self.auth.emit_start(other, oem, {"handle": oh}).lease_state, P.START_HANDED_OFF)
                        self.auth.finish(lease)
                        self.assertNotIn(lease.id, self.auth.leases, "lease cleaned up")
                        self.assertNotIn(lease.record.verifier, self.auth.records, "record reclaimed")
                        cases += 1
        self.assertGreater(cases, 30)


if __name__ == "__main__":
    unittest.main()
