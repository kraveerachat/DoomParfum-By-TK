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
import contextlib
import json
import re
import unittest
import urllib.parse
from unittest import mock

from service import app as appmod
from service.principal import oidc as O
from service.tests import test_oidc_routes as R

AUTH_OPS = (("/v1/auth/start/en", b"POST"), ("/v1/auth/start/th", b"POST"), ("/v1/auth/callback", b"GET"))
WRONG = ("GET", "POST", "HEAD", "OPTIONS", "PUT", "DELETE", "PATCH", "TRACE", "BREW")
REF = re.compile(r"^[A-Za-z0-9_-]{22}$")
ERROR_HEADER_NAMES = [b"cache-control", b"referrer-policy", b"content-type", b"allow", b"content-length"]
SUCCESS_HEADER_NAMES = [b"cache-control", b"referrer-policy", b"content-type", b"content-length"]
# Test-local frozen literals (review R-03): written out here, not derived from production constants.
INVALID = {"schema": "post30.error.v1", "code": "invalid_request", "message": "Invalid request"}
UNAVAILABLE = {"schema": "post30.error.v1", "code": "unavailable", "message": "Unavailable"}
SESSION_SET = re.compile(rb"^__Host-dpt-session=([^;\s]+); Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=28800$")
CLEAR_SESSION = b"__Host-dpt-session=; Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=0"
CLEAR_TXN = b"__Host-dpt-txn=; Secure; HttpOnly; Path=/; SameSite=Lax; Max-Age=0"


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
    """Transaction-side and authority-side state (review R-02: sessions, audit, leases, records, epochs ...)."""
    a = e.authority
    return (dict(e.tx.rows), e.tx.admission.outstanding, e.tx.admission.failures, len(e.tx.records),
            {k: r.state for k, r in e.tx.records.items()},
            dict(a.sessions._by_verifier), list(a.audit._ring), a.audit.overflow, dict(a.bindings), dict(a.leases),
            dict(a.records), dict(a.epochs), a.confirm_refusals, a.binding_epoch)


@contextlib.contextmanager
def operation_spies(e):
    """Review R-02: observe the operation's own parsing and work directly. Each spy records its name and then
    delegates, so the same spies show the work happening under the right method (positive control)."""
    calls = []

    def spy(name, real):
        def wrapper(*a, **k):
            calls.append(name)
            return real(*a, **k)
        return wrapper
    with contextlib.ExitStack() as st:
        st.enter_context(mock.patch.object(appmod, "_cookie", spy("cookie", appmod._cookie)))
        st.enter_context(mock.patch.object(appmod, "_single", spy("single", appmod._single)))
        st.enter_context(mock.patch.object(O, "parse_start_body", spy("parse_start_body", O.parse_start_body)))
        st.enter_context(mock.patch.object(e.app, "_same_origin", spy("same_origin", e.app._same_origin)))
        st.enter_context(mock.patch.object(e.tx, "start", spy("tx.start", e.tx.start)))
        st.enter_context(mock.patch.object(e.tx, "callback", spy("tx.callback", e.tx.callback)))
        yield calls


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
                    self.assertEqual(R.no_ref(obj), INVALID)
                    self.assertRegex(obj["request_ref"], REF)
                    self.assertLessEqual(len(body), 512)
                    refs.append(obj["request_ref"])
        self.assertEqual(len(refs), len(set(refs)))                                   # fresh per response

    def test_405_before_cookie_query_or_body_parsing(self):
        """Inputs that the operation itself would refuse with 400 (or fail with 401) are not looked at: no cookie,
        header or body parser, origin check or transaction operation is called, and no state changes."""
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
                        with operation_spies(e) as calls:
                            status, rh, rb, receives = call_counting(e.app, m, path, hdrs, query=bad_query,
                                                                     body=body)
                        self.assertEqual(calls, [])                                   # nothing parsed or run
                        self.assertEqual((status, R.hget(rh, b"allow")), (405, [allowed]))
                        self.assertEqual(R.no_ref(json.loads(rb)), INVALID)
                        self.assertEqual(R.hget(rh, b"set-cookie"), [])
                        self.assertEqual(receives, 0)                                 # the body was never read
        self.assertEqual(_state(e), before)                                           # no lookup, record or budget

    def test_same_inputs_with_the_right_method_are_parsed_and_refused(self):
        """Review R-05 contrast: the very inputs that a wrong method ignores (405, nothing parsed) are parsed under
        the right method and refused by the operation itself; the same spies observe that parsing. On start a
        malformed cookie is `invalid_request` (400); on the callback an admitted callback whose cookies cannot be
        parsed is the fixed failure T14 (401, U03 r7 AT-08), not 400."""
        e = R.Env()
        txn, _q = e.sign_in()
        dup_txn = b"__Host-dpt-txn=" + txn.encode() + b"; __Host-dpt-txn=" + txn.encode()
        bad_session = b"__Host-dpt-session=\xff\xfe"
        ok_body = b"return=home&intent=sign_in"
        auth_required = {"schema": "post30.error.v1", "code": "authentication_required"}
        cases = []
        for lang in ("en", "th"):
            path = "/v1/auth/start/" + lang
            for ck in (dup_txn, bad_session):
                cases.append((path, "POST", R.start_headers(cookie=ck), b"", ok_body, ("parse_start_body", "cookie"),
                              400, INVALID))
            # a query on start is refused inline, first (no spied helper runs, and no later step does either)
            cases.append((path, "POST", R.start_headers(), b"x=1", ok_body, (), 400, INVALID))
            cases.append((path, "POST", R.start_headers(origin=b"https://evil.test"), b"", ok_body,
                          ("same_origin",), 400, INVALID))
            cases.append((path, "POST", R.start_headers(body=b"return=home&return=home"), b"",
                          b"return=home&return=home", ("parse_start_body",), 400, INVALID))
        q = b"code=c&state=s&iss=" + urllib.parse.quote(R.ISSUER, safe="").encode()
        for ck in (dup_txn, bad_session):
            cases.append(("/v1/auth/callback", "GET", [(b"cookie", ck)], q, b"", ("tx.callback", "cookie"),
                          401, auth_required))
        for path, m, hdrs, query, body, seen, code, envelope in cases:
            with self.subTest(path=path, m=m, seen=seen, q=query, h=hdrs[-1]):
                with operation_spies(e) as calls:
                    status, rh, rb = R.call(e.app, m, path, hdrs, query=query, body=body)
                for name in seen:
                    self.assertIn(name, calls)
                if not seen:
                    self.assertNotIn("tx.start", calls)
                self.assertEqual((status, R.hget(rh, b"allow")), (code, []))
                obj = R.no_ref(json.loads(rb))
                self.assertEqual({k: obj[k] for k in envelope}, envelope)
                self.assertEqual(R.hget(rh, b"set-cookie"), [])
                with operation_spies(e) as calls:                                   # same inputs, wrong method
                    status, rh, _ = R.call(e.app, "PUT", path, hdrs, query=query, body=body)
                self.assertEqual((status, calls), (405, []))

    def test_structural_refusal_stays_400_and_comes_first(self):
        e = R.Env()
        big_cookie = [(b"cookie", b"a=" + b"x" * (appmod.MAX_COOKIE + 1))]
        long_query = b"q=" + b"y" * appmod.MAX_TARGET
        big_headers = [(b"x-pad-%d" % i, b"z" * 1000) for i in range(appmod.MAX_HEADERS // 1000 + 1)]  # R-04
        structural = ((big_cookie, b""), ([], long_query), ([(b"transfer-encoding", b"chunked")], b""),
                      (big_headers, b""), ([(b"content-encoding", b"gzip")], b""))
        for path, allowed in AUTH_OPS:
            wrong = "GET" if allowed == b"POST" else "POST"
            for hdrs, query in structural:
                with self.subTest(path=path, h=hdrs[:1], q=len(query)):
                    with operation_spies(e) as calls:
                        status, rh, rb = R.call(e.app, wrong, path, hdrs, query=query)
                    self.assertEqual(calls, [])
                    self.assertEqual(status, 400)
                    self.assertEqual(R.hget(rh, b"allow"), [])
                    self.assertEqual(R.no_ref(json.loads(rb)), INVALID)

    def test_annex_applies_to_the_three_operations_only(self):
        e = R.Env()
        for path, m in (("/v1/session", "POST"), ("/v1/session", "HEAD"), ("/v1/session/end", "GET"),
                        ("/v1/session/end", "PUT"), ("/v1/auth/start/fr", "POST"), ("/v1/auth/start", "GET")):
            with self.subTest(path=path, m=m):
                status, hdrs, body = R.call(e.app, m, path, [])
                self.assertEqual(status, 404)
                self.assertEqual(R.hget(hdrs, b"allow"), [])
                self.assertEqual(R.no_ref(json.loads(body)), UNAVAILABLE)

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
                    self.assertEqual(R.no_ref(json.loads(body)), INVALID)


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
        self._success_headers(hdrs, body, [CLEAR_SESSION])                          # exactly one, literal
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
                    self.assertEqual(len(cookies), 2)                                 # exact count and order
                    m = SESSION_SET.match(cookies[0])
                    self.assertIsNotNone(m, cookies[0])                               # Secure; HttpOnly; Path=/
                    self.assertEqual(cookies[1], CLEAR_TXN)                           # only the txn clearing
                    secret = m.group(1).decode()
                    self.assertNotIn(b"domain", cookies[0].lower())
                    self.assertNotIn(secret.encode(), body)
                    self.assertNotIn(txn.encode(), body)
                    self._success_headers(hdrs, body, cookies)


if __name__ == "__main__":
    unittest.main()
