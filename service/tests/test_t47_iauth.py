"""U03-T47 I-AUTH: one named test per row A-1 to A-20 of U03 r7 §5E (SUS-1 r8 AT-16 to AT-20, PV-27).

Deterministic: ManualClock, the in-process synthetic issuer, explicit hooks inside the token exchange, and (A-6,
A-15) a forced key-set refresh between proof validation and the AT-17 compare-and-issue. A-9 and A-10 use a
simulated browser cookie jar (the browser's header ordering is U07 evidence; the server infers none, AT-18).
A-20 runs through the HTTP route layer because AT-01 and AT-14 are route checks. Every assertion names the row's
expected outcome; a divergence fails the test against that row number."""
from __future__ import annotations

import asyncio
import json
import unittest
from unittest import mock

from service.principal import oidc as O
from service.principal.errors import SafeError
from service.tests import test_oidc_routes as RT
from service.tests import test_oidc_transactions as TX
from service.tests.support.oidc_issuer import SyntheticKey

Env = TX.Env


def state_of(e) -> tuple:
    """Every record's (state, attempt generation, lineage generation, owned), in creation order."""
    return tuple((r.state, r.attempt_gen, r.lineage.generation, r.owner is not None) for r in e.tx.records.values())


class Jar:
    """A minimal browser cookie jar: applies Set-Cookie headers in the order the test chooses."""

    def __init__(self) -> None:
        self.c: dict[str, str] = {}

    def apply(self, set_cookies) -> None:
        for h in set_cookies:
            name, _, rest = h.partition("=")
            value = rest.split(";")[0]
            if "Max-Age=0" in h or value == "":
                self.c.pop(name, None)
            else:
                self.c[name] = value

    def txn(self):
        return self.c.get(O.TXN_COOKIE)


def refresh_between_validation_and_issue(e, new_keys):
    """Patch: after the proof validates with the current key, install `new_keys` at the issuer and complete one
    key-set refresh, so that AT-17 (4) evaluates the newest snapshot (A-6, A-15)."""
    orig = O.validate_proof

    async def wrapper(**kw):
        proof = await orig(**kw)
        e.iss.keys = new_keys
        dl = e.clock.now_ms() + 4000
        await e.cache._await(e.cache._start_refresh("keyset", dl), dl)
        return proof
    return mock.patch.object(O, "validate_proof", wrapper)


class T47_IAUTH(unittest.TestCase):
    def test_A01_supersession_during_exchange(self):
        e = Env()
        ra, ha = e.start()
        qa = e.query(ra.location)
        seen = {}

        async def hook():
            e.hook = None
            seen["b"] = e.start(txn=ha)
            seen["a_after_start"] = e.rec(ha).state
        e.hook = hook
        res = e.callback(ha, qa)
        self.assertEqual(seen["a_after_start"], O.SUPERSEDED)               # terminal at B's start, at once
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T12", False, ()))  # AT-17 (1): no session
        self.assertEqual(e.rec(ha).state, O.SUPERSEDED)                     # never FAILED, no record update
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 0)
        rb, hb = seen["b"]
        self.assertEqual(e.callback(hb, e.query(rb.location)).row, "T5")    # B proceeds

    def test_A02_completed_then_start_with_cookie(self):
        e = Env()
        ra, ha = e.start()
        self.assertEqual(e.callback(ha, e.query(ra.location)).row, "T5")
        done = e.rec(ha)
        s_a = e.issued[done.session_id]                                    # S11: tombstones hold identifiers
        order = []
        orig = e.authority.revoke_session

        def spy(s, reason):
            order.append((s, len(e.tx.records)))
            return orig(s, reason)
        e.authority.revoke_session = spy
        rb, hb = e.start(txn=ha)
        self.assertEqual(rb.row, "T2a")
        self.assertFalse(s_a.active)
        self.assertEqual(order[0], (s_a, 1))                                # revoked before B's record exists
        self.assertEqual((done.state, done.session_id), (O.COMPLETED, s_a.sid))    # tombstone and association unchanged
        self.assertEqual((e.rec(hb).state, e.rec(hb).lineage, e.rec(hb).attempt_gen), (O.PENDING, done.lineage, 2))
        self.assertEqual(rb.set_cookies, (O.txn_cookie(hb),))               # the only Set-Cookie

    def test_A03_expiry_during_exchange(self):
        for variant in ("own_check", "purge_first"):
            with self.subTest(variant=variant):
                e = Env()
                r, h = e.start()
                rec = e.rec(h)
                q = e.query(r.location)
                e.clock.advance(O.LIFETIME_MS - 2000)

                async def hook(e=e, rec=rec, variant=variant):
                    e.clock.set(rec.expiry)                                 # creation + 300 s exactly (strict)
                    if variant == "purge_first":
                        e.tx.purge()                                        # the purge observes it first
                        self.assertEqual(rec.state, O.EXPIRED)
                e.hook = hook
                res = e.callback(h, q)
                self.assertFalse(res.ok)
                self.assertEqual(res.set_cookies, ())
                self.assertEqual(res.row, "T6" if variant == "own_check" else "T12")
                self.assertEqual(rec.state, O.EXPIRED)
                self.assertEqual(rec.session_id, None)

    def test_A04_own_binding_change(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)

        async def hook():
            e.authority.note_binding_change(e.mgr.login)                     # epoch > E_start
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual((res.row, res.ok, res.set_cookies, e.rec(h).state), ("T7", False, (), O.FAILED))

    def test_A05_other_subject_binding_change(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)

        async def hook():
            e.authority.note_binding_change(e.other.login)
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual((res.row, res.ok, e.rec(h).state), ("T5", True, O.COMPLETED))

    def test_A06_refresh_removes_kid(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        with refresh_between_validation_and_issue(e, [SyntheticKey("k2")]):
            res = e.callback(h, q)
        self.assertFalse(e.cache.keyset.keys.get("k1"))                     # k1 gone from the newest snapshot
        self.assertEqual((res.row, res.ok, res.set_cookies, e.rec(h).state), ("T7", False, (), O.FAILED))
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 0)

    def test_A07_two_completions_one_lineage(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        seen = {}

        async def hook():
            e.hook = None
            before = state_of(e)
            seen["second"] = await e.tx.callback(txn_handle=h, raw_query=q, session_secret=None)
            seen["unchanged"] = state_of(e) == before
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual(res.row, "T5")
        self.assertEqual((seen["second"].row, seen["second"].ok, seen["second"].set_cookies), ("T10", False, ()))
        self.assertTrue(seen["unchanged"])                                  # non-owner: no record change
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 1)   # at most one issues
        # An earlier attempt already SUPERSEDED: its owner's completion changes nothing (T12).
        e2 = Env()
        ra, ha = e2.start()
        qa = e2.query(ra.location)

        async def hook2():
            e2.start(txn=ha)
        e2.hook = hook2
        self.assertEqual(e2.callback(ha, qa).row, "T12")
        self.assertEqual(e2.rec(ha).state, O.SUPERSEDED)

    def test_A08_cap_two_lineages_together(self):
        e = Env()
        e.session()
        e.session()
        r1, h1 = e.start()
        r2, h2 = e.start()
        q1, q2 = e.query(r1.location), e.query(r2.location)

        async def hook():
            await asyncio.sleep(0)                                          # both lineages inside the exchange

        async def both():
            e.hook = hook
            return await asyncio.gather(e.tx.callback(txn_handle=h1, raw_query=q1, session_secret=None),
                                        e.tx.callback(txn_handle=h2, raw_query=q2, session_secret=None))
        before = [s for s in e.authority.sessions.sessions_of_login(e.mgr.login)]
        a, b = asyncio.run(both())
        self.assertEqual(sorted([a.ok, b.ok]), [False, True])               # exactly one issues
        self.assertEqual(sorted([a.row, b.row]), ["T5", "T7"])
        after = e.authority.sessions.sessions_of_login(e.mgr.login)
        self.assertEqual(len(after), 3)                                     # cap 3
        self.assertTrue(all(s.active for s in before))                      # no eviction

    def test_A09_clearing_header_applied_last(self):
        for correlated in (True, False):
            with self.subTest(correlated=correlated):
                e = Env()
                jar = Jar()
                ra, ha = e.start()
                jar.apply(ra.set_cookies)
                res_a = e.callback(jar.txn(), e.query(ra.location))          # A wins
                self.assertTrue(res_a.ok)
                s_a = e.issued[e.rec(ha).session_id]
                rb, hb = e.start(txn=jar.txn() if correlated else None)      # B's start, before A's headers apply
                jar.apply(rb.set_cookies)                                   # B's transaction cookie ...
                jar.apply(res_a.set_cookies)                                # ... then A's clearing header, last
                self.assertIsNone(jar.txn())                                # B's cookie deleted
                res_b = e.callback(jar.txn(), e.query(rb.location))
                self.assertEqual((res_b.row, res_b.ok, res_b.set_cookies), ("T14", False, ()))  # fails closed
                self.assertEqual(e.rec(hb).state, O.PENDING)                # the server inferred nothing
                self.assertEqual(s_a.active, not correlated)                # S_A unusable only if correlated (A-2)

    def test_A10_two_first_starts_cookie_two_kept(self):
        e = Env()
        jar = Jar()
        r1, h1 = e.start()
        r2, h2 = e.start()
        q1, q2 = e.query(r1.location), e.query(r2.location)
        jar.apply(r1.set_cookies)
        jar.apply(r2.set_cookies)                                           # the browser keeps cookie 2
        self.assertEqual(jar.txn(), h2)
        res = e.callback(jar.txn(), q1)                                     # callback 1 arrives
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T4", False, ()))
        self.assertEqual(e.rec(h2).state, O.FAILED)                         # record 2 burned in the same step
        self.assertEqual(e.rec(h1).state, O.PENDING)
        res2 = e.callback(jar.txn(), q2)                                    # tab 2 then fails closed too
        self.assertEqual((res2.row, res2.ok), ("T9", False))

    def test_A11_replay_after_completed(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        res = e.callback(h, q)
        secret = res.set_cookies[0].split(";")[0].split("=", 1)[1]
        s_a = e.issued[e.rec(h).session_id]
        res2 = e.callback(h, q, session=secret)                             # replay carrying S_A's own cookie
        self.assertEqual((res2.row, res2.ok, res2.set_cookies), ("T9", False, ()))
        self.assertEqual((e.rec(h).state, e.rec(h).session_id), (O.COMPLETED, s_a.sid))
        self.assertTrue(s_a.active)                                         # the replay revokes nothing
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 1)   # no second session
        e.start(txn=h)
        self.assertFalse(s_a.active)                                        # a later start still revokes (AT-11 (e))

    def test_A12_late_callback_superseded_while_pending(self):
        e = Env()
        ra, ha = e.start()
        qa = e.query(ra.location)
        rb, hb = e.start(txn=ha)
        before_b = (e.rec(hb).state, e.rec(hb).owner)
        res = e.callback(ha, qa)
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T9", False, ()))
        self.assertEqual(e.rec(ha).state, O.SUPERSEDED)                     # not FAILED
        self.assertEqual((e.rec(hb).state, e.rec(hb).owner), before_b)      # B's record untouched
        self.assertTrue(e.callback(hb, e.query(rb.location)).ok)            # B's cookie still works

    def test_A13_non_owner_during_exchange(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        seen = {}

        async def hook():
            e.hook = None
            rec = e.rec(h)
            before = (rec.state, rec.owner)
            seen["c2"] = await e.tx.callback(txn_handle=h, raw_query=q, session_secret=None)
            seen["same"] = (rec.state, rec.owner) == before
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual((seen["c2"].row, seen["c2"].ok, seen["c2"].set_cookies), ("T10", False, ()))
        self.assertTrue(seen["same"])
        self.assertEqual((res.row, res.ok), ("T5", True))                   # c1 proceeds under AT-17

    def test_A14_budget_refusal_at_admission(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        for _ in range(5):
            e.callback(None, b"")
        res = e.callback(h, q)
        rec = e.rec(h)
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T11", False, ()))
        self.assertEqual((rec.state, rec.owner), (O.PENDING, None))         # no ownership acquired
        self.assertEqual((e.adm.failures, e.adm.outstanding), (5, 0))       # no work, not recorded

    def test_A15_same_kid_new_key_material(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        with refresh_between_validation_and_issue(e, [SyntheticKey("k1")]):  # same kid, different modulus
            res = e.callback(h, q)
        self.assertIn("k1", e.cache.keyset.keys)
        self.assertEqual((res.row, res.ok, res.set_cookies, e.rec(h).state), ("T7", False, (), O.FAILED))
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 0)

    def test_A16_request_deadline_during_exchange(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        never = {}

        async def scenario():
            never["ev"] = asyncio.Event()

            async def hook():
                await never["ev"].wait()                                    # the exchange never answers
            e.hook = hook
            coro = e.tx.callback(txn_handle=h, raw_query=q, session_secret=None)
            with self.assertRaises(asyncio.TimeoutError):
                await O.run_with_deadline(coro, e.clock.now_ms() + 50, e.clock)
            never["ev"].set()                                               # a late result has nowhere to go
            await asyncio.sleep(0)
        asyncio.run(scenario())
        self.assertEqual(e.rec(h).state, O.FAILED)                          # the owner's finally step
        self.assertEqual(e.rec(h).session_id, None)
        self.assertEqual((e.adm.outstanding, e.adm.failures), (0, 1))
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 0)

    def test_A17_restored_tombstone_cookie_with_live_attempt(self):
        e = Env()
        ra, ha = e.start()
        e.callback(ha, e.query(ra.location))
        done = e.rec(ha)
        s_a = e.issued[done.session_id]                                    # S11: tombstones hold identifiers
        rc, hc = e.start(txn=ha)
        self.assertEqual((e.rec(hc).state, e.rec(hc).attempt_gen), (O.PENDING, 2))
        self.assertFalse(s_a.active)
        qc = e.query(rc.location)
        rb, hb = e.start(txn=ha)                                            # A's cookie again (restored or replayed)
        self.assertEqual(rb.row, "T2a")
        self.assertEqual((done.state, done.session_id), (O.COMPLETED, s_a.sid))    # tombstone unchanged
        self.assertEqual(e.rec(hc).state, O.SUPERSEDED)                     # C: the different live current attempt
        self.assertEqual((e.rec(hb).state, e.rec(hb).attempt_gen), (O.PENDING, 3))
        self.assertFalse(s_a.active)                                        # idempotent
        self.assertEqual(rb.set_cookies, (O.txn_cookie(hb),))
        before = state_of(e)
        res = e.callback(hc, qc)
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T9", False, ()))
        self.assertEqual(state_of(e), before)

    def test_A18_session_cookie_on_every_callback_row(self):
        def fresh():
            e = Env()
            secret, s_x = e.session(e.other.login)                          # S_X: an unrelated active session
            return e, secret, s_x

        cases = {}
        e, sx, s = fresh()                                                  # T9 replay after COMPLETED
        r, h = e.start()
        q = e.query(r.location)
        e.callback(h, q)
        cases["T9_replay"] = (e, s, lambda: e.callback(h, q, session=sx), "T9", None)
        e2, sx2, s2 = fresh()                                               # T9 late callback, SUPERSEDED
        r2, h2 = e2.start()
        q2 = e2.query(r2.location)
        e2.start(txn=h2)
        cases["T9_superseded"] = (e2, s2, lambda: e2.callback(h2, q2, session=sx2), "T9", None)
        e3, sx3, s3 = fresh()                                               # T14 no cookie / unknown cookie
        r3, h3 = e3.start()
        q3 = e3.query(r3.location)
        cases["T14_none"] = (e3, s3, lambda: e3.callback(None, q3, session=sx3), "T14", None)
        cases["T14_unknown"] = (e3, s3, lambda: e3.callback("Q" * 43, q3, session=sx3), "T14", None)
        e4, sx4, s4 = fresh()                                               # T4 AT-05 state mismatch
        r4, h4 = e4.start()
        cases["T4_state"] = (e4, s4, lambda: e4.callback(h4, e4.query(r4.location, state="C" * 43), session=sx4),
                             "T4", h4)
        e5, sx5, s5 = fresh()                                               # T4 AT-14 parameter failure
        r5, h5 = e5.start()
        cases["T4_params"] = (e5, s5, lambda: e5.callback(h5, e5.query(r5.location) + b"&x=1", session=sx5),
                              "T4", h5)
        e6, sx6, s6 = fresh()                                               # T4 provider denial (error shape)
        r6, h6 = e6.start()
        cases["T4_denial"] = (e6, s6, lambda: e6.callback(h6, e6.query(r6.location, error=True), session=sx6),
                              "T4", h6)
        e7, sx7, s7 = fresh()                                               # T11 with a cookie naming PENDING
        r7, h7 = e7.start()
        q7 = e7.query(r7.location)
        for _ in range(5):
            e7.callback(None, b"")
        cases["T11_pending"] = (e7, s7, lambda: e7.callback(h7, q7, session=sx7), "T11", None)
        for name, (env, sess, act, row, failed_handle) in cases.items():
            with self.subTest(case=name):
                before = state_of(env)
                t3_before = env.tx.rows.get("T3", 0)
                res = act()
                self.assertEqual((res.row, res.ok, res.set_cookies), (row, False, ()))
                self.assertTrue(sess.active)                                # S_X stays active
                self.assertEqual(env.tx.rows.get("T3", 0), t3_before)       # never T3 (never IN_EXCHANGE)
                if failed_handle is None:
                    self.assertEqual(state_of(env), before)                 # no record changes
                else:
                    self.assertEqual(env.rec(failed_handle).state, O.FAILED)  # only the T4 record, first step
        # T10: a non-owner during IN_EXCHANGE carrying S_X.
        e8, sx8, s8 = fresh()
        r8, h8 = e8.start()
        q8 = e8.query(r8.location)
        seen = {}

        async def hook8():
            e8.hook = None
            seen["c2"] = await e8.tx.callback(txn_handle=h8, raw_query=q8, session_secret=sx8)
            seen["sx"] = s8.active
        e8.hook = hook8
        e8.callback(h8, q8)
        self.assertEqual((seen["c2"].row, seen["c2"].set_cookies, seen["sx"]), ("T10", (), True))
        # T12: the former owner's completion after SUPERSEDED changes nothing. S_X here is issued after the
        # owner's T3 step (a T3 step carrying S_X revokes it by design), so only T12 can act on it.
        e9 = Env()
        r9, h9 = e9.start()
        q9 = e9.query(r9.location)
        held = {}

        async def hook9():
            held["sx"] = e9.session(e9.other.login)[1]
            e9.start(txn=h9)
            held["before"] = state_of(e9)
        e9.hook = hook9
        res9 = e9.callback(h9, q9)
        self.assertEqual((res9.row, res9.set_cookies), ("T12", ()))
        self.assertTrue(held["sx"].active)
        self.assertEqual(state_of(e9), held["before"])
        # T3: the admitted current callback is the only one that revokes S_X, in its T3 step.
        e10, sx10, s10 = fresh()
        r10, h10 = e10.start()
        q10 = e10.query(r10.location)
        at_t3 = {}

        async def hook10():
            at_t3["sx"] = s10.active
        e10.hook = hook10
        res10 = e10.callback(h10, q10, session=sx10)
        self.assertEqual((res10.row, at_t3["sx"], s10.active), ("T5", False, False))

    def test_A19_accepted_starts_end_the_session(self):
        for variant in ("T1", "T2", "T2a"):
            with self.subTest(variant=variant):
                e = Env()
                txn = None
                if variant in ("T2", "T2a"):
                    r0, txn = e.start()
                    if variant == "T2a":
                        e.callback(txn, e.query(r0.location))
                secret, s_x = e.session(e.other.login)
                order = []
                orig = e.authority.revoke_session

                def spy(s, reason, e=e, order=order, orig=orig):
                    order.append((s, len(e.tx.records)))
                    return orig(s, reason)
                e.authority.revoke_session = spy
                n_before = len(e.tx.records)
                res, h = e.start(txn=txn, session=secret)
                self.assertEqual(res.row, variant)
                self.assertFalse(s_x.active)
                self.assertEqual(order[0], (s_x, n_before))                 # ended before the new transaction exists
                self.assertEqual(res.set_cookies, (O.txn_cookie(h), O.clear_session_cookie()))
                if variant == "T2":
                    self.assertEqual(e.rec(txn).state, O.SUPERSEDED)
                if variant == "T2a":
                    self.assertEqual(e.rec(txn).state, O.COMPLETED)
                    self.assertFalse(e.issued[e.rec(txn).session_id].active)             # AT-11 (e)
        e = Env()                                                           # (4) well-formed, matches nothing
        _, s_y = e.session(e.other.login)
        res, h = e.start(session="A" * 43)
        self.assertTrue(s_y.active)                                         # nothing revoked
        self.assertEqual(res.set_cookies, (O.txn_cookie(h), O.clear_session_cookie()))
        late = e.callback("Q" * 43, b"")                                    # no callback response carries either
        self.assertEqual(late.set_cookies, ())

    def test_A20_refused_starts_change_nothing(self):
        def fresh():
            e = RT.Env()
            secret, s_x = e.authority.issue_session(e.mgr.login)
            _, hdrs, _ = e.start()
            txn = RT.cookie_value(RT.hget(hdrs, b"set-cookie")[0])[1]
            return e, secret, s_x, txn

        def snap(e, s_x):
            return (tuple((r.state, r.attempt_gen, r.lineage.generation) for r in e.tx.records.values()),
                    s_x.active, e.tx.admission.failures, e.tx.admission._starts.count(e.clock.now_ms()))

        def both(secret, txn):
            return f"{O.SESSION_COOKIE}={secret}; {O.TXN_COOKIE}={txn}".encode()

        cases = {
            "origin": lambda e, sx, t: e.start(origin=b"https://evil.test", cookie=both(sx, t)),
            "sec_fetch_site": lambda e, sx, t: e.start(sfs=b"cross-site", cookie=both(sx, t)),
            "at14_params": lambda e, sx, t: e.start(body=b"return=evil&intent=sign_in", cookie=both(sx, t)),
            "malformed_session": lambda e, sx, t: e.start(cookie=both("short", t)),
            "oversized_session": lambda e, sx, t: e.start(cookie=both("A" * 5000, t)),
        }
        for name, act in cases.items():
            with self.subTest(case=name):
                e, sx, s_x, txn = fresh()
                before = snap(e, s_x)
                st, hdrs, body = act(e, sx, txn)
                self.assertIn(st, (400, 413))
                self.assertEqual(RT.hget(hdrs, b"set-cookie"), [])
                self.assertEqual(snap(e, s_x), before)
                self.assertTrue(s_x.active)
                self.assertEqual(e.tx._lookup(txn).state, O.PENDING)        # A stays live and current
        # rate_limited: the AT-19 live bound and, separately, the failed-attempt budget.
        for name in ("live_bound", "budget"):
            with self.subTest(case=name):
                e, sx, s_x, txn = fresh()
                if name == "live_bound":
                    for _ in range(3):
                        e.start()
                else:
                    for _ in range(5):
                        e.tx.admission.admit_callback().convert_failure(e.clock.now_ms())
                before = snap(e, s_x)
                st, hdrs, body = e.start(cookie=both(sx, txn))
                self.assertEqual((st, json.loads(body)["code"]), (429, "rate_limited"))
                self.assertEqual(RT.hget(hdrs, b"set-cookie"), [])
                self.assertEqual(snap(e, s_x), before)
        # AT-11 (d): the authority cannot be consulted.
        e, sx, s_x, txn = fresh()
        before = snap(e, s_x)
        with mock.patch.object(e.authority.sessions, "peek", side_effect=RuntimeError("down")):
            st, hdrs, body = e.start(cookie=both(sx, txn))
        self.assertEqual((st, json.loads(body)["code"]), (503, "temporarily_unavailable"))
        self.assertEqual(RT.hget(hdrs, b"set-cookie"), [])
        self.assertEqual(snap(e, s_x), before)
        # AT-11 (d): the end-and-increment does not commit. The decision is taken before any state change, so a
        # failing revocation at the authority leaves the start refused with nothing applied.
        e, sx, s_x, txn = fresh()
        before = snap(e, s_x)
        with mock.patch.object(e.authority, "revoke_session", side_effect=RuntimeError("no commit")):
            with self.assertRaises(Exception):
                e.tx.start(session_secret=sx, txn_handle=txn, return_route="home", intent="sign_in", lang="en")
        self.assertEqual(snap(e, s_x)[0], before[0])


if __name__ == "__main__":
    unittest.main()
