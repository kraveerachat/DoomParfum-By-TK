"""A1-core conformance (DPT-PLAN-011 Amendment A1-core, effective since the PR #41 merge `6c60de3`).

Exact checks of the two service-side items of the effective amendment:
* A1-3 (§4): the three success bodies are closed JSON objects, rendered exactly, with the frozen privacy headers;
  the session credential travels only in the `__Host-dpt-session` cookie.
* AT-04-M1 r3 (§5.1, linked by IDX-1): on POST /v1/auth/start/en, POST /v1/auth/start/th and GET
  /v1/auth/callback only, a wrong method is refused before any operation work (no parameter, cookie or body is
  parsed; no lookup, admission, record, budget or state change) with 405, `Allow` equal to the single method,
  the closed `invalid_request` envelope with a fresh `request_ref`, the frozen error and privacy headers, and no
  `Set-Cookie`. Every other `invalid_request` stays 400; structural refusals stay 400 and come first.
A1-1 (E-SUB-1) is enforced by `esub1_probe.py` / `test_E_SUB_1_structured_events` and `runtime_containment.py`
in the exact images, not here.
"""
from __future__ import annotations

import asyncio
import json
import re
import unittest
import urllib.parse

from service import app as appmod
from service.principal import oidc as O
from service.tests import test_oidc_routes as R

AUTH_OPS = (("/v1/auth/start/en", b"POST"), ("/v1/auth/start/th", b"POST"), ("/v1/auth/callback", b"GET"))
WRONG = ("GET", "POST", "HEAD", "OPTIONS", "PUT", "DELETE", "PATCH", "TRACE", "BREW")
REF = re.compile(r"^[A-Za-z0-9_-]{22}$")
ERROR_HEADER_NAMES = [b"cache-control", b"referrer-policy", b"content-type", b"allow", b"content-length"]
SUCCESS_HEADER_NAMES = [b"cache-control", b"referrer-policy", b"content-type", b"content-length"]


async def _acall_counting(app, method, path, headers=(), query=b"", body=b""):
    """Like R.acall, and also counts `receive` calls (a refusal before body parsing never calls it)."""
    sent, calls = [], [0]
    chunks = [body]

    async def receive():
        calls[0] += 1
        b = chunks.pop(0) if chunks else b""
        return {"type": "http.request", "body": b, "more_body": False}

    async def send(msg):
        sent.append(msg)
    scope = {"type": "http", "method": method, "path": path, "raw_path": path.encode(), "query_string": query,
             "headers": [(k.lower(), v) for k, v in headers]}
    await app(scope, receive, send)
    return sent[0]["status"], sent[0]["headers"], sent[1]["body"], calls[0]


def call_counting(app, *a, **k):
    return asyncio.run(_acall_counting(app, *a, **k))


def _state(e):
    return (dict(e.tx.rows), e.tx.admission.outstanding, e.tx.admission.failures, len(e.tx.records),
            {k: r.state for k, r in e.tx.records.items()})


class A1Core_AT04M1(unittest.TestCase):
    def test_405_exact_envelope_headers_and_fresh_ref(self):
        e = R.Env()
        refs = []
        for path, allowed in AUTH_OPS:
            for m in WRONG:
                if m.encode() == allowed:
                    continue
                with self.subTest(m=m, path=path):
                    status, hdrs, body = R.call(e.app, m, path, R.start_headers())
                    self.assertEqual(status, 405)
                    self.assertEqual([k for k, _ in hdrs], ERROR_HEADER_NAMES)       # no Set-Cookie, nothing else
                    self.assertEqual(R.hget(hdrs, b"allow"), [allowed])
                    self.assertEqual(R.hget(hdrs, b"cache-control"), [b"no-store"])
                    self.assertEqual(R.hget(hdrs, b"referrer-policy"), [b"no-referrer"])
                    self.assertEqual(R.hget(hdrs, b"content-type"), [b"application/json"])
                    self.assertEqual(R.hget(hdrs, b"content-length"), [str(len(body)).encode()])
                    obj = json.loads(body)
                    self.assertEqual(list(obj), ["schema", "code", "message", "request_ref"])
                    self.assertEqual(R.no_ref(obj), R.FROZEN["invalid_request"])
                    self.assertRegex(obj["request_ref"], REF)
                    self.assertLessEqual(len(body), 512)
                    refs.append(obj["request_ref"])
        self.assertEqual(len(refs), len(set(refs)))                                   # fresh per response

    def test_405_before_cookie_query_or_body_parsing(self):
        """Inputs that the operation itself would refuse with 400 (or fail with 401) are not looked at."""
        e = R.Env()
        txn, q = e.sign_in()
        before = _state(e)
        dup_txn = b"__Host-dpt-txn=" + txn.encode() + b"; __Host-dpt-txn=" + txn.encode()
        bad_session = b"__Host-dpt-session=\xff\xfe"
        bad_query = b"code=%zz&code=&state=" + b"x" * 100 + b"&&=&iss"
        body = b"not=a&valid\x00body" * 8
        for path, allowed in AUTH_OPS:
            for m in ("PUT", "DELETE", "PATCH", "GET" if allowed == b"POST" else "POST"):
                for ck in (dup_txn, bad_session):
                    with self.subTest(m=m, path=path, ck=ck[:20]):
                        hdrs = [(b"cookie", ck), (b"content-type", b"text/plain"),
                                (b"content-length", str(len(body)).encode()), (b"origin", b"https://evil.test"),
                                (b"sec-fetch-site", b"cross-site")]
                        status, rh, rb, receives = call_counting(e.app, m, path, hdrs, query=bad_query, body=body)
                        self.assertEqual((status, R.hget(rh, b"allow")), (405, [allowed]))
                        self.assertEqual(R.no_ref(json.loads(rb)), R.FROZEN["invalid_request"])
                        self.assertEqual(R.hget(rh, b"set-cookie"), [])
                        self.assertEqual(receives, 0)                                 # the body was never read
        self.assertEqual(_state(e), before)                                           # no lookup, record or budget

    def test_same_inputs_with_the_right_method_are_parsed(self):
        """Contrast: the start operation's own header checks run for POST (400) and not for a wrong method (405)."""
        e = R.Env()
        for origin in (None, b"https://evil.test"):
            with self.subTest(origin=origin):
                self.assertEqual(e.start(origin=origin)[0], 400)
                status, hdrs, _ = R.call(e.app, "GET", "/v1/auth/start/en", R.start_headers(origin=origin))
                self.assertEqual((status, R.hget(hdrs, b"allow")), (405, [b"POST"]))

    def test_structural_refusal_stays_400_and_comes_first(self):
        e = R.Env()
        big_cookie = [(b"cookie", b"a=" + b"x" * (appmod.MAX_COOKIE + 1))]
        long_query = b"q=" + b"y" * appmod.MAX_TARGET
        for path, allowed in AUTH_OPS:
            wrong = "GET" if allowed == b"POST" else "POST"
            for hdrs, query in ((big_cookie, b""), ([], long_query), ([(b"transfer-encoding", b"chunked")], b"")):
                with self.subTest(path=path, h=hdrs[:1], q=len(query)):
                    status, rh, rb = R.call(e.app, wrong, path, hdrs, query=query)
                    self.assertEqual(status, 400)
                    self.assertEqual(R.hget(rh, b"allow"), [])
                    self.assertEqual(R.no_ref(json.loads(rb)), R.FROZEN["invalid_request"])

    def test_annex_applies_to_the_three_operations_only(self):
        e = R.Env()
        for path, m in (("/v1/session", "POST"), ("/v1/session", "HEAD"), ("/v1/session/end", "GET"),
                        ("/v1/session/end", "PUT"), ("/v1/auth/start/fr", "POST"), ("/v1/auth/start", "GET")):
            with self.subTest(path=path, m=m):
                status, hdrs, body = R.call(e.app, m, path, [])
                self.assertEqual(status, 404)
                self.assertEqual(R.hget(hdrs, b"allow"), [])
                self.assertEqual(R.no_ref(json.loads(body)), R.FROZEN["unavailable"])

    def test_no_oidc_configuration_mounts_no_auth_operation(self):
        e = R.Env()
        plain = appmod.create_app(e.authority)
        for path, allowed in AUTH_OPS:
            for m in (allowed.decode(), "PUT"):
                with self.subTest(path=path, m=m):
                    status, hdrs, _ = R.call(plain, m, path, [(b"origin", R.ORIGIN.encode())])
                    self.assertEqual((status, R.hget(hdrs, b"allow")), (404, []))
                    # Not an auth path here, so the U03 r7 §6 structural rule "no body" applies first: 400.
                    status, hdrs, body = R.call(plain, m, path, R.start_headers())
                    self.assertEqual((status, R.hget(hdrs, b"allow")), (400, []))
                    self.assertEqual(R.no_ref(json.loads(body)), R.FROZEN["invalid_request"])


class A1Core_SuccessBodies(unittest.TestCase):
    def _success_headers(self, hdrs, body, cookies):
        names = [k for k, _ in hdrs]
        self.assertEqual([n for n in names if n != b"set-cookie"], SUCCESS_HEADER_NAMES)
        self.assertEqual(R.hget(hdrs, b"cache-control"), [b"no-store"])
        self.assertEqual(R.hget(hdrs, b"referrer-policy"), [b"no-referrer"])
        self.assertEqual(R.hget(hdrs, b"content-type"), [b"application/json"])
        self.assertEqual(R.hget(hdrs, b"content-length"), [str(len(body)).encode()])
        self.assertEqual(R.hget(hdrs, b"set-cookie"), cookies)

    def test_session_status_exact(self):
        e = R.Env()
        status, hdrs, body = R.call(e.app, "GET", "/v1/session", [])
        self.assertEqual((status, body), (200, b'{"schema":"post30.session.status.v1","active":false}'))
        self._success_headers(hdrs, body, [])
        secret, _s = e.authority.issue_session(e.mgr.login)
        status, hdrs, body = R.call(e.app, "GET", "/v1/session", [(b"cookie", b"__Host-dpt-session=" + secret.encode())])
        self.assertEqual((status, body), (200, b'{"schema":"post30.session.status.v1","active":true}'))
        self._success_headers(hdrs, body, [])
        self.assertNotIn(secret.encode(), body)

    def test_session_end_exact(self):
        e = R.Env()
        secret, s = e.authority.issue_session(e.mgr.login)
        status, hdrs, body = R.call(e.app, "POST", "/v1/session/end",
                                    [(b"cookie", b"__Host-dpt-session=" + secret.encode()), (b"origin", R.ORIGIN.encode())])
        self.assertEqual((status, body), (200, b'{"schema":"post30.session.end.v1","ended":true}'))
        self._success_headers(hdrs, body, [appmod.CLEAR_SESSION_COOKIE])
        self.assertFalse(s.active)

    def test_signin_result_exact_for_every_return_and_lang(self):
        for lang in ("en", "th"):
            for ret in ("home", "explore", "notes", "about", "settings"):
                with self.subTest(lang=lang, ret=ret):
                    e = R.Env()
                    status, hdrs, _ = e.start(lang=lang, body=f"return={ret}&intent=sign_in".encode())
                    self.assertEqual(status, 303)
                    loc = R.hget(hdrs, b"location")[0].decode()
                    txn = R.cookie_value(R.hget(hdrs, b"set-cookie")[0])[1]
                    code, state = e.iss.authorize(loc)
                    q = urllib.parse.urlencode({"code": code, "state": state, "iss": R.ISSUER,
                                                "session_state": "s"}).encode()
                    status, hdrs, body = R.call(e.app, "GET", "/v1/auth/callback",
                                                [(b"cookie", b"__Host-dpt-txn=" + txn.encode())], query=q)
                    expected = ('{"schema":"post30.signin.result.v1","completed":true,"return":"%s","lang":"%s"}'
                                % (ret, lang)).encode()
                    self.assertEqual((status, body), (200, expected))
                    cookies = R.hget(hdrs, b"set-cookie")
                    session = [c for c in cookies if c.startswith(b"__Host-dpt-session=")]
                    self.assertEqual(len(session), 1)
                    secret = R.cookie_value(session[0])[1]
                    self.assertEqual(session[0].decode(), O.session_cookie(secret))     # Secure; HttpOnly; Path=/
                    self.assertNotIn(b"domain", session[0].lower())
                    for other in cookies:
                        if other is not session[0]:
                            self.assertEqual(other.decode(), O.clear_txn_cookie())      # only the txn clearing
                    self.assertNotIn(secret.encode(), body)
                    self.assertNotIn(txn.encode(), body)
                    self._success_headers(hdrs, body, cookies)


if __name__ == "__main__":
    unittest.main()
