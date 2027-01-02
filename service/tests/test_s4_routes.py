"""S4 route-level regressions for the S3 independent review, finding R2 (SUS-1 r8 AT-04, AT-08, AT-20 (f), LO-01,
LO-02, SP-06; U03 r7 §6A AD-4; §4B PV-14). Every case builds its own environment and its own records: no case
reuses a record consumed by another case, and responses are compared in full (status, every header, body
without its fresh request_ref). Deterministic: ManualClock, the synthetic in-process issuer, no network."""
from __future__ import annotations

import asyncio
import json
import unittest
import urllib.parse
from unittest import mock

from fastapi.routing import APIRoute

from service.principal import oidc as O
from service.principal import proof as P
from service.tests import test_oidc_routes as R
from service.tests.support.oidc_issuer import ISSUER

CLEAR_SESSION = b"__Host-dpt-session=; Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=0"
ORIGIN = R.ORIGIN.encode()


def txn_cookie(txn: str):
    return [(b"cookie", b"__Host-dpt-txn=" + txn.encode())]


def comparable(resp):
    """(status, headers, body without request_ref): what must not vary between AT-08 causes."""
    status, headers, body = resp
    obj = json.loads(body)
    return status, [(k, v) for k, v in headers], R.no_ref(obj)


async def acall_disconnect(app, method, path, headers=(), query=b""):
    """ASGI call whose client goes away after the (empty) request message: the second `receive` reports
    `http.disconnect`, as an ASGI server does when the service hop is closed."""
    sent = []
    msgs = [{"type": "http.request", "body": b"", "more_body": False}]

    async def receive():
        if msgs:
            return msgs.pop(0)
        await asyncio.sleep(0.01)
        return {"type": "http.disconnect"}

    async def send(msg):
        sent.append(msg)
    scope = {"type": "http", "method": method, "path": path, "raw_path": path.encode(), "query_string": query,
             "headers": [(k.lower(), v) for k, v in headers]}
    await app(scope, receive, send)
    return sent


class S4_AT04_APIRoute(unittest.TestCase):
    """AT-04: the service's start and callback operations are FastAPI path operations (APIRoute, exactly the
    declared method, no implicit HEAD/OPTIONS), and a wrong method is refused before the endpoint runs."""

    def test_routes_are_apiroutes_with_exact_methods(self):
        e = R.Env()
        expected = {"/v1/session": {"GET"}, "/v1/session/end": {"POST"}, "/v1/auth/start/en": {"POST"},
                    "/v1/auth/start/th": {"POST"}, "/v1/auth/callback": {"GET"}}
        found = {}
        for route in e.app.fastapi_app.routes:
            path = getattr(route, "path", None)
            if path in expected:
                self.assertIsInstance(route, APIRoute, path)
                found[path] = set(route.methods)
        self.assertEqual(found, expected)

    def test_wrong_method_refused_before_any_work(self):
        e = R.Env()
        txn, q = e.sign_in()
        before = (dict(e.tx.rows), e.tx.admission.outstanding, e.tx.admission.failures, len(e.tx.records),
                  {k: r.state for k, r in e.tx.records.items()})
        for m in ("HEAD", "POST", "OPTIONS", "PUT", "DELETE", "PATCH", "BREW"):
            with self.subTest(m=m):
                status, hdrs, body = R.call(e.app, m, "/v1/auth/callback", txn_cookie(txn), query=q)
                self.assertEqual(status, 405)
                self.assertEqual(R.hget(hdrs, b"allow"), [b"GET"])
                self.assertEqual(R.no_ref(json.loads(body)), R.FROZEN["invalid_request"])
                self.assertEqual(R.hget(hdrs, b"set-cookie"), [])
        for m in ("GET", "HEAD", "OPTIONS", "PUT"):
            with self.subTest(start=m):
                status, hdrs, _ = R.call(e.app, m, "/v1/auth/start/en", R.start_headers())
                self.assertEqual((status, R.hget(hdrs, b"allow")), (405, [b"POST"]))
        after = (dict(e.tx.rows), e.tx.admission.outstanding, e.tx.admission.failures, len(e.tx.records),
                 {k: r.state for k, r in e.tx.records.items()})
        self.assertEqual(after, before)                     # no admission, lookup, record change or row

    def test_no_implicit_head_on_get_session(self):
        e = R.Env()
        for m in ("HEAD", "OPTIONS"):
            status, hdrs, body = R.call(e.app, m, "/v1/session", [])
            self.assertEqual(status, 404)                   # S1 fixed 404 on the non-auth paths
            self.assertEqual(R.no_ref(json.loads(body)), R.FROZEN["unavailable"])


class S4_SessionEnd(unittest.TestCase):
    """LO-01 / LO-02 / SP-06: same-origin check before any state change; acknowledgement clears the cookie."""

    def setUp(self):
        self.e = R.Env()
        self.secret, self.session = self.e.authority.issue_session(self.e.mgr.login)
        self.ck = (b"cookie", b"__Host-dpt-session=" + self.secret.encode())

    def end(self, *extra):
        return R.call(self.e.app, "POST", "/v1/session/end", [self.ck, *extra])

    def test_origin_refusals_change_nothing(self):
        for name, extra in (("missing", ()), ("foreign", ((b"origin", b"https://evil.test"),)),
                            ("null", ((b"origin", b"null"),)),
                            ("cross_site", ((b"origin", ORIGIN), (b"sec-fetch-site", b"cross-site"))),
                            ("duplicate", ((b"origin", ORIGIN), (b"origin", ORIGIN)))):
            with self.subTest(name):
                status, hdrs, body = self.end(*extra)
                self.assertEqual(status, 400)
                self.assertEqual(R.no_ref(json.loads(body)), R.FROZEN["invalid_request"])
                self.assertEqual(R.hget(hdrs, b"set-cookie"), [])
                self.assertTrue(self.session.active)        # no state change on refusal
                self.assertTrue(self.e.authority.session_status(self.secret))

    def test_acknowledgement_clears_cookie_after_revocation(self):
        gen = self.session.generation
        status, hdrs, body = self.end((b"origin", ORIGIN), (b"sec-fetch-site", b"same-origin"))
        self.assertEqual((status, json.loads(body)), (200, {"schema": "post30.session.end.v1", "ended": True}))
        self.assertEqual(R.hget(hdrs, b"set-cookie"), [CLEAR_SESSION])
        self.assertFalse(self.session.active)
        self.assertEqual(self.session.generation, gen + 1)
        status, hdrs, body = self.end((b"origin", ORIGIN))   # already ended: fixed 401, no cookie
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))


class S4_CallbackOrdering(unittest.TestCase):
    """AT-20 rule (f) and AD-4 at the route: the budget is the first step; an admitted callback's cookie and
    parameter failures are counted; a matched expired record is T8 → T9; a service-hop disconnect cancels."""

    def test_malformed_cookie_counted_after_admission(self):
        e = R.Env()
        status, hdrs, body = R.call(e.app, "GET", "/v1/auth/callback",
                                    [(b"cookie", b"__Host-dpt-txn=a; __Host-dpt-txn=b")], query=b"x=1")
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(e.tx.admission.failures, 1)        # admitted, then counted (AD-4 (iii))
        self.assertEqual(e.tx.rows.get("T14"), 1)

    def test_body_on_callback_is_a_parameter_failure_of_the_owner(self):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback",
                                 txn_cookie(txn) + [(b"content-length", b"5")], query=q)
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(rec.state, O.FAILED)               # T4: the current PENDING record is burned
        self.assertEqual(e.tx.rows.get("T4"), 1)
        self.assertEqual(e.tx.admission.failures, 1)

    def test_budget_refused_callback_parses_nothing(self):
        e = R.Env()
        for _ in range(5):                                  # five counted failures exhaust F + O < 5
            R.call(e.app, "GET", "/v1/auth/callback", [], query=b"x=1")
        self.assertEqual(e.tx.admission.failures, 5)
        with mock.patch.object(O, "parse_callback_params", wraps=O.parse_callback_params) as parse:
            status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback",
                                     [(b"cookie", b"__Host-dpt-txn=a; __Host-dpt-txn=b")], query=b"code=c")
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(parse.call_count, 0)               # T11 before any parse
        self.assertEqual(e.tx.rows.get("T11"), 1)
        self.assertEqual(e.tx.admission.failures, 5)        # a refusal is not itself counted

    def test_expired_matched_record_is_T8_then_T9_at_the_route(self):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        e.clock.advance(O.LIFETIME_MS)                      # exactly created + 300 s
        status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/callback", txn_cookie(txn), query=q)
        self.assertEqual((status, R.hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(rec.state, O.EXPIRED)
        self.assertEqual((e.tx.rows.get("T8"), e.tx.rows.get("T9"), e.tx.rows.get("T14")), (1, 1, None))

    def test_service_hop_disconnect_cancels_the_exchange(self):
        e = R.Env()
        txn, q = e.sign_in()
        rec = next(iter(e.tx.records.values()))
        reached = []

        async def slow():
            reached.append(rec.state)
            await asyncio.sleep(0.5)                        # the exchange is still running at the disconnect
        e.hook = slow
        sent = asyncio.run(acall_disconnect(e.app, "GET", "/v1/auth/callback", txn_cookie(txn), query=q))
        self.assertEqual(reached, [O.IN_EXCHANGE])
        self.assertEqual(rec.state, O.FAILED)               # the owner's T7 after cancellation
        self.assertIsNone(rec.session_id)
        self.assertEqual(len([s for s in e.authority.sessions.sessions_of_login(e.mgr.login) if s.active]), 0)
        self.assertEqual(e.tx.admission.failures, 1)        # AD-4 (iii) conversion still ran
        self.assertEqual(e.tx.admission.outstanding, 0)
        self.assertEqual(sent[0]["status"], 401)
        self.assertEqual([v for k, v in sent[0]["headers"] if k == b"set-cookie"], [])


class S4_AT08_Causes(unittest.TestCase):
    """AT-08 (Owner direction: uniform 401, frozen authentication_required body, cookie neutrality; no timing
    claim): every cause with its own independent records yields the same complete response."""

    def cause(self, name):
        e = R.Env()
        cb = lambda headers, query: R.call(e.app, "GET", "/v1/auth/callback", headers, query=query)  # noqa: E731
        if name == "no_cookie":
            _, q = e.sign_in()
            return cb([], q), e
        if name == "unknown_cookie":
            _, q = e.sign_in()
            return cb(txn_cookie("A" * 43), q), e
        if name == "malformed_cookie":
            _, q = e.sign_in()
            return cb([(b"cookie", b"__Host-dpt-txn=a; __Host-dpt-txn=b")], q), e
        if name == "bad_state":
            txn, _ = e.sign_in()
            q = urllib.parse.urlencode({"code": "c", "state": "B" * 43, "iss": ISSUER, "session_state": "s"})
            return cb(txn_cookie(txn), q.encode()), e
        if name == "provider_denial":
            txn, q = e.sign_in()
            state = dict(urllib.parse.parse_qsl(q.decode()))["state"]
            q = urllib.parse.urlencode({"error": "access_denied", "state": state, "iss": ISSUER})
            return cb(txn_cookie(txn), q.encode()), e
        if name == "expired":
            txn, q = e.sign_in()
            e.clock.advance(O.LIFETIME_MS)
            return cb(txn_cookie(txn), q), e
        if name == "replay_tombstone":
            txn, q = e.sign_in()
            first = cb(txn_cookie(txn), q)
            self.assertEqual(first[0], 200)
            return cb(txn_cookie(txn), q), e
        if name == "budget_refused":
            for _ in range(5):
                cb([], b"x=1")
                return cb([], b"x=1"), e
        if name == "body_present":
            txn, q = e.sign_in()
            return cb(txn_cookie(txn) + [(b"content-length", b"3")], q), e
        if name == "token_endpoint_error":
            txn, q = e.sign_in()
            e.iss.token_override = (400, "application/json", b'{"error":"invalid_grant"}')
            return cb(txn_cookie(txn), q), e
        if name == "bad_nonce":
            status, hdrs, _ = e.start()
            loc = R.hget(hdrs, b"location")[0].decode()
            txn = R.cookie_value(R.hget(hdrs, b"set-cookie")[0])[1]
            code, state = e.iss.authorize(loc, claims={"nonce": "N" * 43})
            q = urllib.parse.urlencode({"code": code, "state": state, "iss": ISSUER, "session_state": "s"})
            return cb(txn_cookie(txn), q.encode()), e
        if name == "in_exchange_other_owner":
            txn, q = e.sign_in()

            async def both():
                gate = asyncio.Event()

                async def hold():
                    await gate.wait()
                e.hook = hold
                first = asyncio.ensure_future(R.acall(e.app, "GET", "/v1/auth/callback", txn_cookie(txn), query=q))
                await asyncio.sleep(0.05)
                second = await R.acall(e.app, "GET", "/v1/auth/callback", txn_cookie(txn), query=q)
                gate.set()
                await first
                return second
            return asyncio.run(both()), e
        raise AssertionError(name)

    def test_all_causes_identical_and_cookie_neutral(self):
        causes = ("no_cookie", "unknown_cookie", "malformed_cookie", "bad_state", "provider_denial", "expired",
                  "replay_tombstone", "budget_refused", "body_present", "token_endpoint_error", "bad_nonce",
                  "in_exchange_other_owner")
        results = {}
        for name in causes:
            resp, e = self.cause(name)
            results[name] = comparable(resp)
            self.assertEqual(R.hget(resp[1], b"set-cookie"), [], name)
        reference = results["no_cookie"]
        self.assertEqual(reference[0], 401)
        self.assertEqual(reference[2], R.FROZEN["authentication_required"])
        for name, got in results.items():
            with self.subTest(cause=name):
                self.assertEqual(got, reference)


class S4_PV14_and_time_sampling(unittest.TestCase):
    """PV-14: an at_hash is compared only with an actual access token. Claim-time sampling: the wall clock is
    read at the claim checks, after an asynchronous key refresh."""

    @classmethod
    def setUpClass(cls):
        cls.iss = R.SyntheticIssuer(wall_s=lambda: R.NOW_S)
        cls.cfg = cls.iss.cfg

    def claims(self, **c):
        return P.parse_id_token(self.iss.id_token(nonce="n" * 43, subject="s1", claims=c)).claims

    def test_at_hash_requires_an_access_token(self):
        at = "access-token-value"
        good = self.claims(at_hash=P.b64url(__import__("hashlib").sha256(at.encode()).digest()[:16]))
        self.assertEqual(P.validate_claims(good, cfg=self.cfg, nonce="n" * 43, access_token=at, now_s=R.NOW_S), "s1")
        for missing in (None, ""):
            with self.subTest(access_token=missing):
                with self.assertRaises(P.ProofError) as cm:
                    P.validate_claims(good, cfg=self.cfg, nonce="n" * 43, access_token=missing, now_s=R.NOW_S)
                self.assertEqual(str(cm.exception), "at_hash")
        empty_hash = self.claims(at_hash=P.b64url(__import__("hashlib").sha256(b"").digest()[:16]))
        with self.assertRaises(P.ProofError):               # the hash of "" never stands in for an absent token
            P.validate_claims(empty_hash, cfg=self.cfg, nonce="n" * 43, access_token=None, now_s=R.NOW_S)

    def test_absent_access_token_end_to_end(self):
        idt = self.iss.id_token(nonce="n" * 43, subject="s1", access_token="present-at-issue")
        response = json.dumps({"token_type": "Bearer", "id_token": idt}).encode()   # no access_token member
        cache = P.ProviderCache(self.cfg, R.ManualClock(1_000_000), self.iss.fetch)
        with self.assertRaises(P.ProofError) as cm:
            asyncio.run(P.validate_proof(cfg=self.cfg, cache=cache, token_response=response, nonce="n" * 43,
                                         deadline_ms=1_004_000, wall_s=lambda: R.NOW_S))
        self.assertEqual(str(cm.exception), "at_hash")

    def test_wall_clock_sampled_after_key_refresh(self):
        idt = self.iss.id_token(nonce="n" * 43, subject="s1")
        auth_time = P.parse_id_token(idt).claims["auth_time"]
        response = json.dumps({"token_type": "Bearer", "id_token": idt}).encode()
        # The first token-time boundary a delay can cross is the proof age: now - auth_time > A_S (300 s).
        for crossing, expect_ok in ((auth_time + P.A_S + 1, False), (auth_time + P.A_S, True)):
            with self.subTest(crossing=crossing):
                wall = [R.NOW_S]
                cache = P.ProviderCache(self.cfg, R.ManualClock(1_000_000), self.iss.fetch)
                real = cache.key_for

                async def slow_key_for(kid, deadline_ms, _real=real, _wall=wall, _t=crossing):
                    key = await _real(kid, deadline_ms)
                    _wall[0] = _t                           # the refresh took us across the boundary
                    return key
                cache.key_for = slow_key_for
                coro = P.validate_proof(cfg=self.cfg, cache=cache, token_response=response, nonce="n" * 43,
                                        deadline_ms=1_004_000, wall_s=lambda: wall[0])
                if expect_ok:
                    self.assertEqual(asyncio.run(coro).subject, "s1")
                else:
                    with self.assertRaises(P.ProofError) as cm:
                        asyncio.run(coro)
                    self.assertEqual(str(cm.exception), "auth_time")

    def test_exactly_one_time_source(self):
        with self.assertRaises(ValueError):
            asyncio.run(P.validate_proof(cfg=self.cfg, cache=None, token_response=b"{}", nonce="n", deadline_ms=0,
                                         now_s=1, wall_s=lambda: 1))


if __name__ == "__main__":
    unittest.main()
