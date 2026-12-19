"""SUS-1 r8 AT-20 transition table and AT-11, AT-16 to AT-19 (U03-T40, T47 I-AUTH; APP03-T58 to T64, T71 to
T73, T78; U03 r7 §6A AD-4, AD-5, AD-11). Deterministic: ManualClock, fixed wall clock, the in-process synthetic
issuer, and explicit hooks inside the token exchange for every interleaving."""
from __future__ import annotations

import asyncio
import unittest
import urllib.parse

from service.principal import oidc as O
from service.principal.admission import AuthAdmission
from service.principal.clock import ManualClock
from service.principal.errors import SafeError
from service.principal.primitive import Authority
from service.principal.proof import ProviderCache, ValidatedProof
from service.tests.support.fakes import StubManager, track_issued
from service.tests.support.oidc_issuer import ISSUER, SyntheticIssuer, provider_config

NOW_S = 2_000_000_000


def handle_of(cookies) -> str:
    c = cookies[0]
    assert c.startswith(O.TXN_COOKIE + "=")
    return c.split(";")[0].split("=", 1)[1]


class Env:
    def __init__(self) -> None:
        self.clock = ManualClock(10_000_000)
        self.authority = Authority(self.clock)
        self.issued = track_issued(self.authority)       # S11: test-only registry (identifier -> Session)
        self.mgr = StubManager()
        self.authority.register_binding(self.mgr)
        self.other = StubManager(login="dpta_bbbbbbbbbbbbbbbb", subject="synthetic-sub-2")
        self.authority.register_binding(self.other)
        self.iss = SyntheticIssuer(wall_s=lambda: NOW_S)
        self.cache = ProviderCache(self.iss.cfg, self.clock, self.iss.fetch)
        self.adm = AuthAdmission(self.clock)
        self.hook = None

        async def token_post(body, headers, deadline_ms):
            if self.hook is not None:
                await self.hook()
            return await self.iss.token_post(body, headers, deadline_ms)
        self.tx = O.AuthTransactions(self.authority, self.adm, self.iss.cfg, self.cache, token_post=token_post,
                                     wall_s=lambda: NOW_S)

    def start(self, txn=None, session=None, intent="sign_in", ret="home", lang="en"):
        res = self.tx.start(session_secret=session, txn_handle=txn, return_route=ret, intent=intent, lang=lang)
        return res, handle_of(res.set_cookies)

    def query(self, location, *, subject="synthetic-sub-1", state=None, error=False, iss=ISSUER):
        code, st = self.iss.authorize(location, subject=subject)
        if error:
            return urllib.parse.urlencode({"error": "access_denied", "state": state or st, "iss": iss}).encode()
        return urllib.parse.urlencode({"code": code, "state": state or st, "iss": iss,
                                       "session_state": "ss-1"}).encode()

    def callback(self, txn, query, session=None):
        return asyncio.run(self.tx.callback(txn_handle=txn, raw_query=query, session_secret=session))

    def rec(self, handle):
        return self.tx._lookup(handle)

    def session(self, login=None):
        return self.authority.issue_session(login or self.mgr.login)


class Start_T0_T1_T2_T2a(unittest.TestCase):
    def test_T1_authorization_request(self):
        e = Env()
        res, h = e.start(lang="th", ret="notes")
        self.assertEqual(res.row, "T1")
        q = urllib.parse.parse_qs(urllib.parse.urlsplit(res.location).query, strict_parsing=True)
        self.assertEqual(set(q), {"response_type", "client_id", "redirect_uri", "scope", "response_mode", "state",
                                  "nonce", "code_challenge", "code_challenge_method", "max_age", "ui_locales"})
        self.assertEqual((q["response_type"], q["scope"], q["response_mode"], q["code_challenge_method"], q["max_age"],
                          q["ui_locales"]), (["code"], ["openid"], ["query"], ["S256"], ["300"], ["th"]))
        rec = e.rec(h)
        self.assertEqual(q["code_challenge"], [O.pkce_challenge(rec.code_verifier)])
        self.assertTrue(res.location.startswith(e.iss.cfg.authorization_endpoint + "?"))
        self.assertEqual(res.set_cookies[0], f"__Host-dpt-txn={h}; Secure; HttpOnly; Path=/; SameSite=Lax; Max-Age=300")
        self.assertEqual((rec.state, rec.return_route, rec.lang), (O.PENDING, "notes", "th"))
        res2, _ = e.start(intent="switch")
        self.assertIn("prompt=login", res2.location)

    def test_T0_refusals_change_nothing(self):
        e = Env()
        secret, s = e.session()
        before = (len(e.tx.records), s.active, e.adm._starts.count(e.clock.now_ms()))
        for kw in ({"session": "not-a-secret"}, {"intent": "other"}, {"ret": "https://evil"}, {"lang": "fr"}):
            with self.subTest(kw=kw):
                with self.assertRaises(SafeError):
                    e.start(**kw)
        self.assertEqual((len(e.tx.records), s.active, e.adm._starts.count(e.clock.now_ms())), before)
        self.assertEqual(e.tx.rows.get("T1"), None)

    def test_T0_bounds_live_capacity_rate_and_record_bound(self):
        e = Env()
        hs = [e.start()[1] for _ in range(4)]                      # AD-5: 4 live transactions
        with self.assertRaises(SafeError) as cm:
            e.start()
        self.assertEqual(cm.exception.code, "rate_limited")
        self.assertEqual(len(e.tx.records), 4)
        e2 = Env()
        for _ in range(10):                                         # AD-3: 10 starts per rolling 60 s
            r, h = e2.start()
            e2.rec(h).state = O.FAILED                              # keep live capacity free
        with self.assertRaises(SafeError):
            e2.start()
        e2.clock.advance(60_000)
        e2.start()
        e3 = Env()                                                  # AT-09: 64 records including tombstones
        for _ in range(64):
            # White-box: the start-rate log is emptied so that the 64-record bound (not AD-3) is what refuses;
            # at 10 starts per 60 s the bound is otherwise unreachable within one 300 s record lifetime.
            e3.adm._starts._ts.clear()
            r, h = e3.start()
            e3.rec(h).state = O.FAILED
        e3.adm._starts._ts.clear()
        self.assertEqual(len(e3.tx.records), 64)
        with self.assertRaises(SafeError):
            e3.start()
        self.assertEqual(len(e3.tx.records), 64)                     # nothing evicted early
        self.assertEqual(hs and len(hs), 4)

    def test_T1_with_active_session_ends_it_and_clears_cookie(self):
        e = Env()
        secret, s = e.session()
        res, _ = e.start(session=secret)
        self.assertFalse(s.active)
        self.assertIn(O.clear_session_cookie(), res.set_cookies)
        unknown = "A" * 43
        res, _ = e.start(session=unknown)                           # well-formed unknown: cleared, nothing ended
        self.assertIn(O.clear_session_cookie(), res.set_cookies)

    def test_T2_supersedes_live_and_T58_late_callback(self):
        e = Env()
        ra, ha = e.start()
        qa = e.query(ra.location)
        rb, hb = e.start(txn=ha)
        self.assertEqual(rb.row, "T2")
        self.assertEqual(e.rec(ha).state, O.SUPERSEDED)
        res = e.callback(ha, qa)
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T9", False, ()))
        self.assertEqual(e.rec(ha).state, O.SUPERSEDED)             # never FAILED
        res = e.callback(hb, e.query(rb.location))
        self.assertTrue(res.ok)

    def test_T2a_tombstones(self):
        e = Env()
        ra, ha = e.start()
        res = e.callback(ha, e.query(ra.location))
        self.assertEqual(res.row, "T5")
        done = e.rec(ha)
        sess = e.issued[done.session_id]
        sid = done.session_id
        self.assertTrue(sess.active)
        rb, hb = e.start(txn=ha)                                    # missing case 1, live attempt absent
        self.assertEqual(rb.row, "T2a")
        self.assertFalse(sess.active)                               # the completed attempt's session revoked
        self.assertEqual((done.state, done.session_id), (O.COMPLETED, sid))  # tombstone unchanged
        rc, hc = e.start(txn=ha)                                    # again: a live current attempt (B) exists
        self.assertEqual(rc.row, "T2a")
        self.assertEqual(e.rec(hb).state, O.SUPERSEDED)
        self.assertEqual((done.state, done.session_id), (O.COMPLETED, sid))
        self.assertEqual(e.rec(hc).lineage, done.lineage)
        self.assertEqual(e.rec(hc).attempt_gen, 3)


class Callback_Rows(unittest.TestCase):
    def test_T3_T5_success_and_T9_replay(self):
        e = Env()
        r, h = e.start(ret="explore", lang="th")
        q = e.query(r.location)
        old, old_s = e.session()
        res = e.callback(h, q, session=old)
        self.assertEqual((res.row, res.ok, res.return_route, res.lang), ("T5", True, "explore", "th"))
        self.assertEqual(e.tx.rows["T3"], 1)
        self.assertFalse(old_s.active)                              # AT-06: revoked in the T3 step
        cookie, clear = res.set_cookies
        self.assertTrue(cookie.startswith("__Host-dpt-session=") and "SameSite=Strict" in cookie)
        self.assertEqual(clear, O.clear_txn_cookie())
        secret = cookie.split(";")[0].split("=", 1)[1]
        self.assertTrue(e.authority.session_status(secret))
        sid = e.rec(h).session_id
        res2 = e.callback(h, q)                                     # replay after COMPLETED
        self.assertEqual((res2.row, res2.ok, res2.set_cookies), ("T9", False, ()))
        self.assertEqual((e.rec(h).state, e.rec(h).session_id), (O.COMPLETED, sid))

    def test_T14_no_or_unknown_cookie(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        secret, s = e.session()
        for txn in (None, "B" * 43, "short"):
            with self.subTest(txn=txn):
                res = e.callback(txn, q, session=secret)
                self.assertEqual((res.row, res.ok, res.set_cookies), ("T14", False, ()))
        self.assertTrue(s.active)                                   # T14 revokes nothing
        self.assertEqual(e.rec(h).state, O.PENDING)

    def test_T4_mismatch_and_provider_denial(self):
        for case in ("state", "error", "error_with_session", "params"):
            with self.subTest(case=case):
                e = Env()
                r, h = e.start()
                secret, s = e.session()
                if case == "state":
                    q = e.query(r.location, state="C" * 43)
                elif case == "params":
                    q = e.query(r.location) + b"&extra=1"
                else:
                    q = e.query(r.location, error=True)
                res = e.callback(h, q, session=secret if case != "error" else None)
                self.assertEqual((res.row, res.ok, res.set_cookies), ("T4", False, ()))
                self.assertEqual(e.rec(h).state, O.FAILED)
                self.assertTrue(s.active)                           # T4 never revokes (case 3)
                self.assertEqual(e.tx.rows.get("T3"), None)

    def test_T64_two_tabs(self):
        e = Env()
        r1, h1 = e.start()
        r2, h2 = e.start()
        q2 = e.query(r2.location)
        res = e.callback(h1, q2)                                    # tab 1's cookie, tab 2's state
        self.assertEqual((res.row, res.ok), ("T4", False))
        self.assertEqual(e.rec(h1).state, O.FAILED)
        self.assertEqual(e.rec(h2).state, O.PENDING)

    def test_T8_expiry_then_T13_purge(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        e.clock.advance(O.LIFETIME_MS)
        res = e.callback(h, q)
        # S4 (review R2): the record is looked up before any purge, so at created + 300 s the matched live
        # record is made EXPIRED (T8) and classified as a tombstone (T9); the purge (T13) follows in the step.
        self.assertEqual(res.row, "T9")
        self.assertEqual(e.tx.rows["T8"], 1)
        self.assertEqual(e.tx.rows["T13"], 1)
        e2 = Env()
        r, h = e2.start()
        e2.clock.advance(O.LIFETIME_MS - 1)
        self.assertEqual(e2.callback(h, e2.query(r.location)).row, "T5")

    def test_T10_T60_non_owner_during_exchange(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        secret, s = e.session()
        seen = {}

        async def hook():
            res = await e.tx.callback(txn_handle=h, raw_query=q, session_secret=secret)
            seen["second"] = res
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual(res.row, "T5")
        self.assertEqual((seen["second"].row, seen["second"].ok, seen["second"].set_cookies), ("T10", False, ()))
        self.assertTrue(s.active)                                   # case 2: T10 revokes nothing

    def test_T59_supersession_during_exchange_T12(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)
        seen = {}

        async def hook():
            seen["b"] = e.start(txn=h)
        e.hook = hook
        res = e.callback(h, q)
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T12", False, ()))
        self.assertEqual(e.rec(h).state, O.SUPERSEDED)
        self.assertEqual(seen["b"][0].row, "T2")
        self.assertEqual(len(e.authority.sessions), 0)

    def test_T72_final_predicate(self):
        cases = {
            "expiry_exact": (lambda e, rec: e.clock.set(rec.expiry), "T6", O.EXPIRED, False),
            "deadline": (lambda e, rec: e.clock.advance(O.REQUEST_DEADLINE_MS), "T7", O.FAILED, False),
            "own_binding": (lambda e, rec: e.authority.note_binding_change(e.mgr.login), "T7", O.FAILED, False),
            "other_binding": (lambda e, rec: e.authority.note_binding_change(e.other.login), "T5", O.COMPLETED, True),
            "provider_config": (lambda e, rec: setattr(e.tx, "cfg", provider_config(version=2)), "T7", O.FAILED, False),
            "unverified": (lambda e, rec: e.mgr.load(), "T7", O.FAILED, False),
        }
        for name, (act, row, state, ok) in cases.items():
            with self.subTest(case=name):
                e = Env()
                r, h = e.start()
                if name == "expiry_exact":
                    e.clock.advance(O.LIFETIME_MS - 3000)           # callback admitted 3 s before expiry
                rec = e.rec(h)
                q = e.query(r.location)

                async def hook(e=e, rec=rec, act=act):
                    act(e, rec)
                e.hook = hook
                res = e.callback(h, q)
                self.assertEqual((res.row, res.ok, rec.state), (row, ok, state))
                if not ok:
                    self.assertEqual(res.set_cookies, ())

    def test_T61_session_cap(self):
        e = Env()
        e.session()
        e.session()
        r1, h1 = e.start()
        r2, h2 = e.start()
        res1 = e.callback(h1, e.query(r1.location))
        res2 = e.callback(h2, e.query(r2.location))
        self.assertEqual(sorted([res1.ok, res2.ok]), [False, True])
        self.assertEqual(len(e.authority.sessions.sessions_of_login(e.mgr.login)), 3)

    def test_PV27_thumbprint_mismatch_at_issuance(self):
        e = Env()
        r, h = e.start()
        e.query(r.location)
        asyncio.run(e.cache.ensure_discovery(e.clock.now_ms() + 4000))
        asyncio.run(e.cache.key_for("k1", e.clock.now_ms() + 4000))
        slot = e.adm.admit_callback()
        rec = e.rec(h)
        row, owned = e.tx.classify(slot, txn_handle=h, params=O.CallbackParams("success", "c", rec.state_param, ISSUER),
                                   session_secret=None, request_deadline=e.clock.now_ms() + 5000,
                                   bc_deadline=e.clock.now_ms() + 4000)
        self.assertEqual(row, "T3")
        stale = ValidatedProof(ISSUER, "synthetic-sub-1", "k1", "wrong-thumbprint", 1)
        row, secret, _ = e.tx.complete(owned, stale)
        self.assertEqual((row, secret, rec.state), ("T7", None, O.FAILED))

    def test_unbound_subject_fails(self):
        e = Env()
        r, h = e.start()
        res = e.callback(h, e.query(r.location, subject="nobody"))
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T7", False, ()))

    def test_token_endpoint_and_proof_failures_are_T7(self):
        for name in ("http_400", "bad_json", "wrong_aud", "transient_keys"):
            with self.subTest(case=name):
                e = Env()
                r, h = e.start()
                q = e.query(r.location)
                if name == "http_400":
                    e.iss.token_override = (400, "application/json", b'{"error":"invalid_grant"}')
                elif name == "bad_json":
                    e.iss.token_override = (200, "application/json", b'{"token_type":"Bearer","id_token":1}')
                elif name == "wrong_aud":
                    code = next(iter(e.iss.codes))
                    n, c, s, _cl, hd = e.iss.codes[code]
                    e.iss.codes[code] = (n, c, s, {"aud": "other"}, hd)
                else:
                    e.iss.fetch_failure = "transient"               # nothing cached: no fallback
                res = e.callback(h, q)
                self.assertEqual((res.row, res.ok, res.set_cookies), ("T7", False, ()))
                self.assertEqual(e.rec(h).state, O.FAILED)


class AD4_Budget(unittest.TestCase):
    def test_T11_budget_first_and_conversion(self):
        e = Env()
        for _ in range(5):                                          # five failures (T14 counts as a failed attempt)
            self.assertEqual(e.callback(None, b"").row, "T14")
        self.assertEqual(e.adm.failures, 5)
        with self.assertRaises(SafeError):                          # the budget also refuses starts (AD-11 (3))
            e.start()
        e2 = Env()                                                  # a PENDING record created before exhaustion
        r, h = e2.start()
        q = e2.query(r.location)
        secret, s = e2.session()
        for _ in range(5):
            e2.callback(None, b"")
        res = e2.callback(h, q, session=secret)                     # case 4: cookie names a current PENDING
        self.assertEqual((res.row, res.ok, res.set_cookies), ("T11", False, ()))
        self.assertEqual(e2.rec(h).state, O.PENDING)                # no lookup, no change
        self.assertTrue(s.active)                                   # T11 revokes nothing
        self.assertEqual(e2.adm.failures, 5)                        # a refusal is not itself a failure
        e2.clock.advance(60_000)
        self.assertEqual(e2.callback(h, q).row, "T5")               # rolling window

    def test_outstanding_counts_toward_budget(self):
        e = Env()
        results = []

        async def scenario():
            gate = asyncio.Event()

            async def hook():
                await gate.wait()
            e.hook = hook
            pending = []
            for _ in range(5):
                r, h = e.start()
                e.rec(h).state = O.PENDING
                pending.append(asyncio.ensure_future(e.tx.callback(txn_handle=h, raw_query=e.query(r.location),
                                                                   session_secret=None)))
                await asyncio.sleep(0)
                if len(pending) == 4:
                    break
            for _ in range(10):
                await asyncio.sleep(0)
            self.assertEqual(e.adm.outstanding, 4)
            extra = await e.tx.callback(txn_handle=None, raw_query=b"", session_secret=None)
            results.append(extra.row)                               # O = 4, F = 0 → admitted (T14), F = 1
            refused = await e.tx.callback(txn_handle=None, raw_query=b"", session_secret=None)
            results.append(refused.row)                             # F + O = 5 → T11
            gate.set()
            done = await asyncio.gather(*pending)
            results.extend(r.row for r in done)
        asyncio.run(scenario())
        self.assertEqual(results[:2], ["T14", "T11"])
        self.assertEqual(results[2:], ["T5"] * 3 + ["T7"])          # fourth hits the subject cap (3 sessions)
        self.assertEqual(e.adm.outstanding, 0)

    def test_cancellation_converts_exactly_once(self):
        e = Env()
        r, h = e.start()
        q = e.query(r.location)

        async def scenario():
            gate = asyncio.Event()

            async def hook():
                await gate.wait()
            e.hook = hook
            t = asyncio.ensure_future(e.tx.callback(txn_handle=h, raw_query=q, session_secret=None))
            for _ in range(5):
                await asyncio.sleep(0)
            t.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await t
        asyncio.run(scenario())
        self.assertEqual((e.rec(h).state, e.adm.outstanding, e.adm.failures), (O.FAILED, 0, 1))


if __name__ == "__main__":
    unittest.main()
