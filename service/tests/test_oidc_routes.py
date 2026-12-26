"""U03 sign-in HTTP surface (SUS-1 r8 AT-01, AT-04, AT-07, AT-08, AT-14, AT-15, AT-18; U03-T28 sign-in routes,
T15 leakage, T40 route part) and IV-2: the whole sign-in against the disposable synthetic issuer over real TLS
through the production H1 back channel (no live Keycloak, no real account)."""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import tempfile
import types
import unittest
import urllib.parse
from unittest import mock

from service import app as appmod
from service.principal import errors as E
from service.principal import oidc as O
from service.principal.admission import AuthAdmission
from service.principal.clock import ManualClock, MonotonicClock
from service.principal.primitive import Authority
from service.principal.proof import ProviderCache
from service.tests.support.fakes import StubManager, track_issued
from service.tests.support.oidc_issuer import (CLIENT_ID, ISSUER, ORIGIN, REDIRECT, SECRET, HTTPSIssuer,
                                               SyntheticIssuer)
from service.tests.support.pki import TestCA, write_temp

NOW_S = 2_000_000_000


async def acall(app, method, path, headers=(), query=b"", body=b""):
    sent = []
    chunks = [body]

    async def receive():
        b = chunks.pop(0) if chunks else b""
        return {"type": "http.request", "body": b, "more_body": False}

    async def send(msg):
        sent.append(msg)
    scope = {"type": "http", "method": method, "path": path, "raw_path": path.encode(), "query_string": query,
             "headers": [(k.lower(), v) for k, v in headers]}
    await app(scope, receive, send)
    return sent[0]["status"], sent[0]["headers"], sent[1]["body"]


def call(app, *a, **k):
    return asyncio.run(acall(app, *a, **k))


def hget(headers, name):
    return [v for k, v in headers if k == name]


def start_headers(origin=ORIGIN.encode(), sfs=b"same-origin", ctype=b"application/x-www-form-urlencoded",
                  body=b"return=home&intent=sign_in", cookie=None):
    h = [(b"content-type", ctype), (b"content-length", str(len(body)).encode())]
    if origin is not None:
        h.append((b"origin", origin))
    if sfs is not None:
        h.append((b"sec-fetch-site", sfs))
    if cookie:
        h.append((b"cookie", cookie))
    return h


def cookie_value(set_cookie: bytes) -> tuple[str, str]:
    name, _, rest = set_cookie.decode().partition("=")
    return name, rest.split(";")[0]



FROZEN = {c: {"schema": "post30.error.v1", "code": c, "message": m} for c, m in E.MESSAGES.items()}


def no_ref(obj: dict) -> dict:
    """The frozen envelope without its per-response request_ref (N-1: identical except that field)."""
    return {k: v for k, v in obj.items() if k != "request_ref"}

class Env:
    def __init__(self, clock=None) -> None:
        self.clock = clock or ManualClock(10_000_000)
        self.authority = Authority(self.clock)
        self.issued = track_issued(self.authority)       # S11: test-only registry (identifier -> Session)
        self.mgr = StubManager()
        self.authority.register_binding(self.mgr)
        self.iss = SyntheticIssuer(wall_s=lambda: NOW_S)
        self.cache = ProviderCache(self.iss.cfg, self.clock, self.iss.fetch)
        self.hook = None

        async def token_post(body, headers, deadline_ms):
            if self.hook is not None:
                await self.hook()
            return await self.iss.token_post(body, headers, deadline_ms)
        self.tx = O.AuthTransactions(self.authority, AuthAdmission(self.clock), self.iss.cfg, self.cache,
                                     token_post=token_post, wall_s=lambda: NOW_S)
        self.app = appmod.create_app(self.authority, auth=self.tx, canonical_origin=ORIGIN)

    def start(self, lang="en", **kw):
        body = kw.pop("body", b"return=home&intent=sign_in")
        return call(self.app, "POST", f"/v1/auth/start/{lang}", start_headers(body=body, **kw), body=body)

    def sign_in(self):
        status, hdrs, _ = self.start()
        loc = hget(hdrs, b"location")[0].decode()
        txn = cookie_value(hget(hdrs, b"set-cookie")[0])[1]
        code, state = self.iss.authorize(loc)
        q = urllib.parse.urlencode({"code": code, "state": state, "iss": ISSUER, "session_state": "s"}).encode()
        return txn, q


class AT04_Methods(unittest.TestCase):
    def test_405_with_allow_before_any_lookup(self):
        e = Env()
        for m, p, allow in (("GET", "/v1/auth/start/en", b"POST"), ("HEAD", "/v1/auth/start/th", b"POST"),
                            ("OPTIONS", "/v1/auth/start/en", b"POST"), ("PUT", "/v1/auth/start/en", b"POST"),
                            ("POST", "/v1/auth/callback", b"GET"), ("HEAD", "/v1/auth/callback", b"GET"),
                            ("OPTIONS", "/v1/auth/callback", b"GET"), ("DELETE", "/v1/auth/callback", b"GET"),
                            ("BREW", "/v1/auth/callback", b"GET")):
            with self.subTest(m=m, p=p):
                status, hdrs, body = call(e.app, m, p, start_headers())
                self.assertEqual((status, hget(hdrs, b"allow")), (405, [allow]))
                self.assertEqual(hget(hdrs, b"set-cookie"), [])
        self.assertEqual((len(e.tx.records), e.tx.admission.outstanding, e.tx.admission.failures), (0, 0, 0))

    def test_unknown_language_and_no_oidc_config(self):
        e = Env()
        self.assertEqual(call(e.app, "POST", "/v1/auth/start/fr", [(b"origin", ORIGIN.encode())])[0], 404)
        plain = appmod.create_app(e.authority)
        self.assertEqual(call(plain, "POST", "/v1/auth/start/en", [(b"origin", ORIGIN.encode())])[0], 404)


class AT01_AT14_Start(unittest.TestCase):
    def test_success(self):
        e = Env()
        secret, s = e.authority.issue_session(e.mgr.login)
        status, hdrs, body = e.start(lang="th", cookie=b"__Host-dpt-session=" + secret.encode())
        self.assertEqual((status, body), (303, b""))
        loc = hget(hdrs, b"location")[0].decode()
        self.assertTrue(loc.startswith(e.iss.cfg.authorization_endpoint + "?"))
        self.assertIn("ui_locales=th", loc)
        cookies = [c.decode() for c in hget(hdrs, b"set-cookie")]
        self.assertTrue(cookies[0].startswith("__Host-dpt-txn="))
        self.assertEqual(cookies[1], O.clear_session_cookie())
        self.assertFalse(s.active)
        self.assertEqual((hget(hdrs, b"cache-control"), hget(hdrs, b"referrer-policy")), ([b"no-store"], [b"no-referrer"]))
        self.assertEqual(e.start(sfs=None)[0], 303)                  # Sec-Fetch-Site optional

    def test_refusals_before_any_state(self):
        e = Env()
        cases = {"no_origin": dict(origin=None), "other_origin": dict(origin=b"https://evil.test"),
                 "origin_case": dict(origin=ORIGIN.upper().encode()), "null_origin": dict(origin=b"null"),
                 "cross_site": dict(sfs=b"cross-site"), "same_site": dict(sfs=b"same-site"),
                 "json": dict(ctype=b"application/json"), "multipart": dict(ctype=b"multipart/form-data"),
                 "dup_key": dict(body=b"return=home&return=notes"), "unknown_key": dict(body=b"return=home&x=1"),
                 "bad_return": dict(body=b"return=https%3A%2F%2Fevil"), "bad_intent": dict(body=b"intent=admin"),
                 "oversize": dict(body=b"return=home&intent=sign_in&" + b"a" * 240)}
        for name, kw in cases.items():
            with self.subTest(case=name):
                status, hdrs, body = e.start(**kw)
                self.assertEqual(status, 400)
                self.assertEqual(hget(hdrs, b"set-cookie"), [])
                self.assertEqual(no_ref(json.loads(body)), FROZEN["invalid_request"])
        dup = start_headers() + [(b"origin", ORIGIN.encode())]
        self.assertEqual(call(e.app, "POST", "/v1/auth/start/en", dup, body=b"return=home&intent=sign_in")[0], 400)
        self.assertEqual(call(e.app, "POST", "/v1/auth/start/en", start_headers(), query=b"return=home",
                              body=b"return=home&intent=sign_in")[0], 400)
        self.assertEqual((len(e.tx.records), e.tx.admission._starts.count(e.clock.now_ms())), (0, 0))


class AT08_Callback(unittest.TestCase):
    FAIL = FROZEN["authentication_required"]

    def assertFailure(self, resp):
        status, hdrs, body = resp
        obj = json.loads(body)
        self.assertTrue(E.is_valid_error_body(obj))                    # closed frozen envelope
        self.assertEqual((status, no_ref(obj)), (401, self.FAIL))
        self.assertEqual(hget(hdrs, b"set-cookie"), [])               # AT-08 cookie neutrality
        self.assertEqual(hget(hdrs, b"referrer-policy"), [b"no-referrer"])
        self.refs.append(obj["request_ref"])
        return json.dumps(no_ref(obj), sort_keys=True)                # identical except the per-response ref

    def setUp(self):
        self.refs = []

    def test_success_then_failures_are_one_fixed_response(self):
        e = Env()
        txn, q = e.sign_in()
        cookie = (b"cookie", b"__Host-dpt-txn=" + txn.encode())
        status, hdrs, body = call(e.app, "GET", "/v1/auth/callback", [cookie], query=q)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"schema": "post30.signin.result.v1", "completed": True, "return": "home",
                                            "lang": "en"})
        sc = [c.decode() for c in hget(hdrs, b"set-cookie")]
        self.assertTrue(sc[0].startswith("__Host-dpt-session=") and "SameSite=Strict" in sc[0] and "HttpOnly" in sc[0])
        self.assertEqual(sc[1], O.clear_txn_cookie())
        secret = sc[0].split(";")[0].split("=", 1)[1]
        st = call(e.app, "GET", "/v1/session", [(b"cookie", b"__Host-dpt-session=" + secret.encode())])
        self.assertEqual(json.loads(st[2])["active"], True)
        bodies = {self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [cookie], query=q))}   # replay
        bodies.add(self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [], query=q)))      # no cookie
        bodies.add(self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [cookie], query=b"")))
        bodies.add(self.assertFailure(call(e.app, "GET", "/v1/auth/callback",
                                           [cookie, (b"cookie", b"__Host-dpt-txn=x")], query=q)))   # duplicate
        bodies.add(self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [cookie, (b"content-length", b"3")],
                                           query=q)))
        for _ in range(5):
            call(e.app, "GET", "/v1/auth/callback", [], query=b"")
        bodies.add(self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [cookie], query=q)))  # T11
        self.assertEqual(len(bodies), 1)
        self.assertEqual(len(set(self.refs)), len(self.refs))         # a fresh request_ref per response

    def test_request_hard_deadline(self):
        e = Env(MonotonicClock())
        txn, q = e.sign_in()

        async def hook():
            await asyncio.sleep(1.0)
        e.hook = hook
        with mock.patch.object(O, "REQUEST_DEADLINE_MS", 200):
            self.assertFailure(call(e.app, "GET", "/v1/auth/callback", [(b"cookie", b"__Host-dpt-txn=" + txn.encode())],
                                    query=q))
        rec = e.tx._lookup(txn)
        self.assertEqual((rec.state, e.tx.admission.outstanding, e.tx.admission.failures), (O.FAILED, 0, 1))
        self.assertEqual(len(e.authority.sessions), 0)

    def test_T15_AT15_no_secret_material_in_any_response(self):
        e = Env()
        txn, q = e.sign_in()
        rec = e.tx._lookup(txn)
        sensitive = [txn, rec.state_param, rec.nonce, rec.code_verifier, SECRET, e.mgr.login, "synthetic-sub-1"]
        sensitive += [v for k, v in urllib.parse.parse_qsl(q.decode()) if k in ("code", "state")]
        observed = []
        for resp in (call(e.app, "GET", "/v1/auth/callback", [(b"cookie", b"__Host-dpt-txn=" + txn.encode())],
                          query=q + b"&x=1"),
                     call(e.app, "GET", "/v1/auth/callback", [], query=q),
                     call(e.app, "POST", "/v1/auth/start/en", start_headers(origin=b"https://evil.test"),
                          body=b"return=home")):
            observed.append(repr(resp))
        blob = " ".join(observed)
        for needle in sensitive:
            self.assertNotIn(needle, blob)
        audit = json.dumps(e.authority.audit.snapshot_for_tests(), default=str)
        for needle in sensitive[:5]:
            self.assertNotIn(needle, audit)


class IV2_DisposableIssuer(unittest.TestCase):
    """The whole sign-in over real TLS (loopback) through build_auth's production wiring."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-iv2-")
        cls.ca = TestCA()
        cls.ca_file = write_temp(cls.ca.cert_pem(), ".pem", cls.tmp)
        c, k = cls.ca.issue(["idp.test"])
        cls.cert, cls.key = write_temp(c, ".pem", cls.tmp), write_temp(k, ".key", cls.tmp)
        cls.other_ca_file = write_temp(TestCA("unrelated").cert_pem(), ".pem", cls.tmp)
        cls.secret_file = write_temp(SECRET.encode() + b"\n", ".secret", cls.tmp)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def build(self, ca_file):
        clock = MonotonicClock()
        authority = Authority(clock)
        mgr = StubManager()
        authority.register_binding(mgr)
        iss = SyntheticIssuer()
        srv = HTTPSIssuer(iss, self.cert, self.key)
        self.addCleanup(srv.close)
        base = ISSUER + "/protocol/openid-connect"
        ocfg = types.SimpleNamespace(issuer=ISSUER, client_id=CLIENT_ID, redirect_uri=REDIRECT,
                                     authorization_endpoint=base + "/auth", token_endpoint=base + "/token",
                                     jwks_uri=base + "/certs", discovery_url=ISSUER + "/.well-known/openid-configuration",
                                     config_version=1, client_secret_file=self.secret_file, ca_file=ca_file,
                                     address_map={"idp.test:443": f"127.0.0.1:{srv.port}"}, canonical_origin=ORIGIN)
        auth = appmod.build_auth(authority, ocfg)
        return appmod.create_app(authority, auth=auth, canonical_origin=ORIGIN), iss, srv, auth

    def flow(self, app, iss):
        async def go():
            body = b"return=about&intent=switch"
            s, h, _ = await acall(app, "POST", "/v1/auth/start/en", start_headers(body=body), body=body)
            loc = hget(h, b"location")[0].decode()
            self.assertIn("prompt=login", loc)
            txn = cookie_value(hget(h, b"set-cookie")[0])[1]
            code, state = iss.authorize(loc)
            q = urllib.parse.urlencode({"code": code, "state": state, "iss": ISSUER, "session_state": "s"}).encode()
            return await acall(app, "GET", "/v1/auth/callback", [(b"cookie", b"__Host-dpt-txn=" + txn.encode())], query=q)
        return asyncio.run(go())

    def test_iv2_sign_in_over_tls(self):
        app, iss, srv, auth = self.build(self.ca_file)
        status, hdrs, body = self.flow(app, iss)
        self.assertEqual(status, 200, body)
        self.assertEqual(json.loads(body)["return"], "about")
        self.assertEqual(sorted(srv.requests), ["discovery", "keyset", "token"])
        out = os.environ.get("DPT_EVIDENCE_DIR")
        if out:
            with open(os.path.join(out, "iv2_disposable_issuer.json"), "w") as fh:
                json.dump({"result": "sign-in completed over TLS", "issuer_requests": sorted(srv.requests),
                           "rows": auth.rows}, fh, indent=1)

    def test_iv2_untrusted_issuer_certificate_fails_closed(self):
        app, iss, srv, auth = self.build(self.other_ca_file)
        status, hdrs, body = self.flow(app, iss)
        self.assertEqual((status, hget(hdrs, b"set-cookie")), (401, []))
        self.assertEqual(srv.requests, [])


if __name__ == "__main__":
    unittest.main()
