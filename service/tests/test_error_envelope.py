"""Frozen error-envelope conformance (IMP-APP-01 S3) and the closed provisional success bodies.

Oracle: [[Post_PR30_First_Readonly_Web_Slice_ADR]] POST30-READ-1 `Post30SafeError.v1`, exactly
{schema: "post30.error.v1", code, message, request_ref}; `code` one of the eight frozen codes; `message` the
fixed literal of that code; `request_ref` 22 base64url characters; error JSON ≤ 512 bytes (POST30-READ-BUDGET-1);
the frozen status mapping; no field value, object ID, SQL, trace or denial reason. The envelope is NOT amended
here; the service conforms to it. Negative controls show that the oracle rejects the S1/S2 body and every
near miss. The success bodies are those of Amendment A1-core §4 (A1-3), effective since the PR #41 merge."""
from __future__ import annotations

import json
import re
import unittest

from service.app import SCHEMA_END, SCHEMA_SIGNIN, SCHEMA_STATUS
from service.principal import errors as E
from service.tests import test_oidc_routes as R

FROZEN_CODES = ("authentication_required", "unavailable", "invalid_request", "request_too_large",
                "unsupported_media_type", "unsupported_version", "temporarily_unavailable", "rate_limited")
FROZEN_MESSAGES = ("Authentication required", "Unavailable", "Invalid request", "Request too large",
                   "Unsupported media type", "Unsupported version", "Temporarily unavailable", "Rate limited")
FROZEN_STATUS = (401, 404, 400, 413, 415, 406, 503, 429)
REF = re.compile(r"^[A-Za-z0-9_-]{22}$")


class Envelope_Unit(unittest.TestCase):
    def test_frozen_tables_exact(self):
        self.assertEqual(tuple(E.MESSAGES), FROZEN_CODES)                       # frozen order
        self.assertEqual(tuple(E.MESSAGES.values()), FROZEN_MESSAGES)
        self.assertEqual(tuple(E.STATUS[c] for c in FROZEN_CODES), FROZEN_STATUS)
        self.assertEqual(E.SCHEMA, "post30.error.v1")

    def test_every_code_closed_body(self):
        for code in FROZEN_CODES:
            with self.subTest(code=code):
                body = E.error_body(code)
                self.assertEqual(set(body), {"schema", "code", "message", "request_ref"})
                self.assertEqual((body["schema"], body["code"], body["message"]),
                                 ("post30.error.v1", code, E.MESSAGES[code]))
                self.assertRegex(body["request_ref"], REF)
                self.assertLessEqual(len(json.dumps(body, separators=(",", ":")).encode()), 512)
                self.assertTrue(E.is_valid_error_body(body))
                self.assertEqual(E.SafeError(code).status, E.STATUS[code])

    def test_request_ref_fresh_and_grammar(self):
        refs = {E.new_request_ref() for _ in range(2000)}
        self.assertEqual(len(refs), 2000)
        self.assertTrue(all(REF.match(r) for r in refs))

    def test_negative_controls_constructor(self):
        with self.assertRaises(ValueError):
            E.error_body("method_not_allowed")                                 # not a frozen code
        with self.assertRaises(ValueError):
            E.SafeError("internal_error")
        for bad in ("", "A" * 21, "A" * 23, "A" * 21 + "+", "A" * 21 + "/", "A" * 20 + "==", "A" * 21 + " ", None, 5):
            if bad is None:
                continue
            with self.subTest(ref=bad):
                with self.assertRaises(ValueError):
                    E.error_body("unavailable", bad)

    def test_negative_controls_oracle(self):
        good = E.error_body("invalid_request")
        near_misses = {
            "s1_s2_body": {"schema": "Post30SafeError.v1", "code": "invalid_request"},
            "old_schema_value": dict(good, schema="Post30SafeError.v1"),
            "missing_message": {k: v for k, v in good.items() if k != "message"},
            "missing_ref": {k: v for k, v in good.items() if k != "request_ref"},
            "extra_field": dict(good, detail="x"),
            "wrong_message": dict(good, message="Unavailable"),
            "message_case": dict(good, message="invalid request"),
            "unknown_code": dict(good, code="forbidden", message="Forbidden"),
            "ref_padded": dict(good, request_ref="A" * 20 + "=="),
            "ref_short": dict(good, request_ref="A" * 21),
            "ref_type": dict(good, request_ref=1234567890123456789012),
            "not_object": [good],
        }
        for name, obj in near_misses.items():
            with self.subTest(case=name):
                self.assertFalse(E.is_valid_error_body(obj))
        self.assertTrue(E.is_valid_error_body(good))


class Envelope_App(unittest.TestCase):
    """Every failure path of the U03 HTTP surface emits exactly the frozen envelope."""

    def setUp(self):
        self.e = R.Env()
        self.refs = []

    def check_error(self, resp, status, code, *, allow=None, secret_values=()):
        st, hdrs, body = resp
        self.assertEqual(st, status)
        obj = json.loads(body)
        self.assertTrue(E.is_valid_error_body(obj), obj)
        self.assertEqual(obj["code"], code)
        self.assertLessEqual(len(body), 512)
        self.assertEqual(R.hget(hdrs, b"cache-control"), [b"no-store"])
        self.assertEqual(R.hget(hdrs, b"referrer-policy"), [b"no-referrer"])
        self.assertEqual(R.hget(hdrs, b"content-type"), [b"application/json"])
        self.assertEqual(R.hget(hdrs, b"set-cookie"), [])                     # no failure carries a cookie
        self.assertEqual(R.hget(hdrs, b"allow"), [allow] if allow else [])
        for v in secret_values:                                               # no echo of request data
            self.assertNotIn(v, body)
        self.refs.append(obj["request_ref"])

    def test_failure_paths(self):
        e, call = self.e, R.call
        self.check_error(call(e.app, "GET", "/v1/catalogue", []), 404, "unavailable", secret_values=[b"catalogue"])
        self.check_error(call(e.app, "GET", "/v1/session", [], query=b"x=1"), 404, "unavailable")
        self.check_error(call(e.app, "GET", "/" + "a" * 2100, []), 400, "invalid_request")
        self.check_error(call(e.app, "POST", "/v1/session/end", [(b"cookie", b"__Host-dpt-session=nosuchsecret"),
                                                       (b"origin", R.ORIGIN.encode())]),
                         401, "authentication_required", secret_values=[b"nosuchsecret"])
        self.check_error(call(e.app, "GET", "/v1/session", [(b"content-encoding", b"gzip")]), 400, "invalid_request")
        self.check_error(call(e.app, "GET", "/v1/auth/start/en", R.start_headers()), 405, "invalid_request", allow=b"POST")
        self.check_error(call(e.app, "POST", "/v1/auth/callback", []), 405, "invalid_request", allow=b"GET")
        self.check_error(e.start(origin=b"https://evil.test"), 400, "invalid_request", secret_values=[b"evil"])
        self.check_error(call(e.app, "GET", "/v1/auth/callback", [(b"cookie", b"__Host-dpt-txn=abc")],
                              query=b"code=SECRETCODE&state=" + b"s" * 43), 401, "authentication_required",
                         secret_values=[b"SECRETCODE", b"abc"])
        self.assertEqual(len(set(self.refs)), len(self.refs))

    def test_rate_limited_body(self):
        for _ in range(10):
            self.e.start()
        self.check_error(self.e.start(), 429, "rate_limited")

    def test_callback_failure_independent_of_cause(self):
        """AT-08: one status, one code, one message whatever the internal cause (only request_ref differs)."""
        e = self.e
        txn, q = e.sign_in()
        causes = {
            "no_cookie": ([], q),
            "unknown_cookie": ([(b"cookie", b"__Host-dpt-txn=" + b"x" * 43)], q),
            "bad_state": ([(b"cookie", b"__Host-dpt-txn=" + txn.encode())], q.replace(b"state=", b"state=Z")),
            "empty_query": ([(b"cookie", b"__Host-dpt-txn=" + txn.encode())], b""),
            "provider_denial": ([(b"cookie", b"__Host-dpt-txn=" + txn.encode())], b"error=access_denied"),
        }
        seen = set()
        for name, (hdrs, query) in causes.items():
            with self.subTest(cause=name):
                st, rh, body = R.call(e.app, "GET", "/v1/auth/callback", hdrs, query=query)
                obj = json.loads(body)
                self.assertTrue(E.is_valid_error_body(obj))
                self.assertEqual(R.hget(rh, b"set-cookie"), [])
                seen.add((st, obj["code"], obj["message"]))
        self.assertEqual(seen, {(401, "authentication_required", "Authentication required")})

    def test_response_cap_fallback_is_frozen(self):
        """An over-cap payload becomes the fixed 503 envelope before the first byte, with no route header."""
        from service import app as appmod
        orig = appmod.RESPONSE_CAP
        appmod.RESPONSE_CAP = 10
        try:
            st, hdrs, body = R.call(self.e.app, "GET", "/v1/session", [])
        finally:
            appmod.RESPONSE_CAP = orig
        self.check_error((st, hdrs, body), 503, "temporarily_unavailable")


class SuccessBodies_Closed(unittest.TestCase):
    """A1-core §4 (A1-3) success bodies: exact closed field sets and values (effective)."""

    def test_identifiers(self):
        self.assertEqual((SCHEMA_STATUS, SCHEMA_END, SCHEMA_SIGNIN),
                         ("post30.session.status.v1", "post30.session.end.v1", "post30.signin.result.v1"))

    def test_status_end_signin_closed(self):
        e = R.Env()
        st, hdrs, body = R.call(e.app, "GET", "/v1/session", [])
        self.assertEqual((st, json.loads(body)), (200, {"schema": SCHEMA_STATUS, "active": False}))
        txn, q = e.sign_in()
        st, hdrs, body = R.call(e.app, "GET", "/v1/auth/callback", [(b"cookie", b"__Host-dpt-txn=" + txn.encode())], query=q)
        obj = json.loads(body)
        self.assertEqual(st, 200)
        self.assertEqual(set(obj), {"schema", "completed", "return", "lang"})
        self.assertEqual((obj["schema"], obj["completed"]), (SCHEMA_SIGNIN, True))
        self.assertIn(obj["return"], {"home", "explore", "notes", "about", "settings"})
        self.assertIn(obj["lang"], {"en", "th"})
        secret = R.cookie_value(R.hget(hdrs, b"set-cookie")[0])[1]
        self.assertNotIn(secret.encode(), body)                                # the credential is a cookie only
        ck = [(b"cookie", b"__Host-dpt-session=" + secret.encode())]
        st, _, body = R.call(e.app, "GET", "/v1/session", ck)
        self.assertEqual((st, json.loads(body)), (200, {"schema": SCHEMA_STATUS, "active": True}))
        st, _, body = R.call(e.app, "POST", "/v1/session/end", ck + [(b"origin", R.ORIGIN.encode())])
        self.assertEqual((st, json.loads(body)), (200, {"schema": SCHEMA_END, "ended": True}))


if __name__ == "__main__":
    unittest.main()
