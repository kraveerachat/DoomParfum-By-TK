"""B-2 advisory applicability evidence (S9; dated re-verification 2026-12-19). Pins are NOT changed here.

Starlette 1.11.1 (released 2026-12-18) anchors compiled route patterns with \\Z instead of $, so a path ending in a
newline no longer matches a literal route. The pinned Starlette 1.10.0 still matches `/route\\n`. These tests show
that the service never lets such a path reach the router:
* a percent-encoded suffix (`%0A`) leaves raw_path different from the decoded path, which U03 r7 §6 admission
  refuses as `unavailable` before any routing, so no handler (and no admission bypass) is reached;
* a literal LF inside the request target is refused by h11 (the only HTTP implementation main() configures)
  before an ASGI scope exists.
The residual (a decoded path ending in LF with an equal raw_path) is therefore not reachable through the
configured server; it is recorded for the independent B-2 review, not hidden."""
from __future__ import annotations

import unittest

import h11

from service.principal.errors import STATUS
from service.tests.test_oidc_routes import Env, acall, start_headers

PATHS = ("/v1/auth/callback", "/v1/auth/start/en", "/v1/auth/start/th", "/v1/session", "/v1/session/end")


class S9_StarletteTrailingNewline(unittest.TestCase):
    def test_percent_encoded_newline_suffix_refused_before_routing(self):
        import asyncio
        e = Env()
        calls = []
        for name in ("callback", "start"):
            orig = getattr(e.tx, name)

            def spy(*a, _o=orig, _n=name, **k):
                calls.append(_n)
                return _o(*a, **k)
            setattr(e.tx, name, spy)

        async def one(path, method):
            sent = []

            async def receive():
                return {"type": "http.request", "body": b"", "more_body": False}

            async def send(msg):
                sent.append(msg)
            scope = {"type": "http", "method": method, "path": path + "\n",
                     "raw_path": path.encode() + b"%0A", "query_string": b"", "headers": start_headers()}
            await e.app(scope, receive, send)
            return sent[0]["status"]
        for p in PATHS:
            for m in ("GET", "POST"):
                with self.subTest(path=p, method=m):
                    self.assertEqual(asyncio.run(one(p, m)), STATUS["unavailable"])
        self.assertEqual(calls, [])

    def test_control_literal_path_still_routes(self):
        """Control: the same harness reaches the router for the literal path (the refusal above is not a
        harness artifact)."""
        import asyncio
        e = Env()
        status, _h, _b = asyncio.run(acall(e.app, "GET", "/v1/session"))
        self.assertNotEqual(status, STATUS["unavailable"])

    def test_h11_refuses_a_literal_lf_in_the_target(self):
        conn = h11.Connection(h11.SERVER)
        conn.receive_data(b"GET /v1/auth/callback\n HTTP/1.1\r\nHost: x\r\n\r\n")
        with self.assertRaises(h11.RemoteProtocolError):
            conn.next_event()

    def test_control_h11_accepts_the_literal_target(self):
        conn = h11.Connection(h11.SERVER)
        conn.receive_data(b"GET /v1/auth/callback HTTP/1.1\r\nHost: x\r\n\r\n")
        ev = conn.next_event()
        self.assertIsInstance(ev, h11.Request)
        self.assertEqual(ev.target, b"/v1/auth/callback")


if __name__ == "__main__":
    unittest.main()
