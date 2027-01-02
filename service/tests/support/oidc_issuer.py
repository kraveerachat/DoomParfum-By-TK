"""Synthetic OIDC issuer (test-only; IV-2 disposable issuer; U03-T24, T28, T40, T41). Synthetic keys and
subjects only; never a real provider, never a real account.

`SyntheticIssuer` mints RS256 ID tokens (signed with `cryptography`) from throw-away RSA keys and serves the discovery document,
the key set and the token endpoint either in-process (`fetch`, `token_post` coroutines for the deterministic
suites) or over real TLS on loopback (`HTTPSIssuer`, through the production H1 back channel).
"""
from __future__ import annotations

import base64
import hashlib
import json
import socket
import ssl
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from service.principal.proof import FetchFailure, ProviderConfig

ISSUER = "https://idp.test/realms/dpt"
CLIENT_ID = "dpt-read-service"
REDIRECT = "https://app.test/v1/auth/callback"
ORIGIN = "https://app.test"
SECRET = "synthetic-client-secret-0123456789abcdef"


def b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _int_b64(i: int) -> str:
    return b64url(i.to_bytes((i.bit_length() + 7) // 8, "big"))


def provider_config(version: int = 1, secret: str = SECRET) -> ProviderConfig:
    base = ISSUER + "/protocol/openid-connect"
    return ProviderConfig(issuer=ISSUER, client_id=CLIENT_ID, redirect_uri=REDIRECT,
                          authorization_endpoint=base + "/auth", token_endpoint=base + "/token",
                          jwks_uri=base + "/certs", discovery_url=ISSUER + "/.well-known/openid-configuration",
                          config_version=version, client_secret=secret)


class SyntheticKey:
    def __init__(self, kid: str, bits: int = 2048, e: int = 65537) -> None:
        self.kid = kid
        self.private = rsa.generate_private_key(public_exponent=e, key_size=bits)
        pub = self.private.public_key().public_numbers()
        self.public_jwk = {"kty": "RSA", "kid": kid, "use": "sig", "alg": "RS256", "n": _int_b64(pub.n),
                           "e": _int_b64(pub.e)}


class SyntheticIssuer:
    """Deterministic in-process provider. `wall_s` is the token time source (whole seconds)."""

    def __init__(self, *, wall_s=lambda: int(time.time()), cfg: ProviderConfig | None = None) -> None:
        self.cfg = cfg or provider_config()
        self.wall_s = wall_s
        self.keys = [SyntheticKey("k1")]
        self.signing = self.keys[0]
        self.codes: dict = {}          # code -> (nonce, challenge, subject, claim overrides, header overrides)
        self.discovery_override: bytes | None = None
        self.keyset_override: bytes | None = None
        self.fetch_failure: str | None = None   # transient | definitive
        self.token_override: tuple | None = None
        self.fetch_log: list = []
        self.token_requests: list = []

    # -- documents -----------------------------------------------------------------------------------
    def discovery(self) -> bytes:
        if self.discovery_override is not None:
            return self.discovery_override
        c = self.cfg
        return json.dumps({"issuer": c.issuer, "authorization_endpoint": c.authorization_endpoint,
                           "token_endpoint": c.token_endpoint, "jwks_uri": c.jwks_uri,
                           "response_types_supported": ["code"], "id_token_signing_alg_values_supported": ["RS256"]}
                          ).encode()

    def keyset(self) -> bytes:
        if self.keyset_override is not None:
            return self.keyset_override
        return json.dumps({"keys": [k.public_jwk for k in self.keys]}).encode()

    # -- authorization (the browser leg is simulated: the test hands the issuer the start's parameters) --
    def authorize(self, location: str, *, subject: str = "synthetic-sub-1", claims: dict | None = None,
                  header: dict | None = None) -> tuple[str, str]:
        """Returns (code, state) for an authorization URL the service built."""
        q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(location).query))
        code = b64url(hashlib.sha256(q["state"].encode() + str(len(self.codes)).encode()).digest())[:32]
        self.codes[code] = (q["nonce"], q["code_challenge"], subject, claims or {}, header or {})
        return code, q["state"]

    def id_token(self, *, nonce: str, subject: str, claims: dict | None = None, header: dict | None = None,
                 access_token: str = "", key: SyntheticKey | None = None) -> str:
        now = self.wall_s()
        c = {"iss": self.cfg.issuer, "aud": self.cfg.client_id, "azp": self.cfg.client_id, "sub": subject,
             "nonce": nonce, "auth_time": now, "iat": now, "exp": now + 300, "typ": "ID"}
        if access_token:
            c["at_hash"] = b64url(hashlib.sha256(access_token.encode()).digest()[:16])
        for k, v in (claims or {}).items():
            if v is _DROP:
                c.pop(k, None)
            else:
                c[k] = v
        key = key or self.signing
        h = {"alg": "RS256", "kid": key.kid, "typ": "JWT"}
        for k, v in (header or {}).items():
            if v is _DROP:
                h.pop(k, None)
            else:
                h[k] = v
        payload = json.dumps(c, separators=(",", ":")).encode()
        signing_input = (b64url(json.dumps(h, separators=(",", ":")).encode()) + "." + b64url(payload)).encode()
        # Signed directly with `cryptography` (RS256 = RSASSA-PKCS1-v1_5 with SHA-256) so any header, including
        # a forged one, can be produced; joserfc is used only on the verifying side (the service).
        sig = key.private.sign(signing_input, padding.PKCS1v15(), hashes.SHA256())
        return signing_input.decode() + "." + b64url(sig)

    def token_response(self, code: str, verifier: str) -> tuple[int, str, bytes]:
        if self.token_override is not None:
            return self.token_override
        entry = self.codes.pop(code, None)  # single use
        if entry is None:
            return 400, "application/json", b'{"error":"invalid_grant"}'
        nonce, challenge, subject, claims, header = entry
        if b64url(hashlib.sha256(verifier.encode()).digest()) != challenge:
            return 400, "application/json", b'{"error":"invalid_grant"}'
        at = b64url(hashlib.sha256(code.encode()).digest())
        idt = self.id_token(nonce=nonce, subject=subject, claims=claims, header=header, access_token=at)
        return 200, "application/json", json.dumps({"token_type": "Bearer", "id_token": idt, "access_token": at,
                                                    "expires_in": 300}).encode()

    # -- in-process transport for the deterministic suites ----------------------------------------------
    async def fetch(self, kind: str, deadline_ms: int) -> bytes:
        self.fetch_log.append(kind)
        if self.fetch_failure is not None:
            raise FetchFailure(self.fetch_failure)
        return self.discovery() if kind == "discovery" else self.keyset()

    async def token_post(self, body: bytes, headers: dict, deadline_ms: int):
        self.token_requests.append((body, dict(headers)))
        form = dict(urllib.parse.parse_qsl(body.decode()))
        basic = base64.b64decode(headers["Authorization"].split(" ", 1)[1]).decode()
        cid, _, sec = basic.partition(":")
        if (urllib.parse.unquote(cid), urllib.parse.unquote(sec)) != (self.cfg.client_id, self.cfg.client_secret):
            return 401, "application/json", b'{"error":"invalid_client"}'
        if form.get("grant_type") != "authorization_code" or form.get("redirect_uri") != self.cfg.redirect_uri:
            return 400, "application/json", b'{"error":"invalid_request"}'
        return self.token_response(form.get("code", ""), form.get("code_verifier", ""))


_DROP = object()
DROP = _DROP


class HTTPSIssuer:
    """The same issuer over real TLS on loopback (IV-2): discovery, key set and token endpoint."""

    def __init__(self, issuer: SyntheticIssuer, cert_file: str, key_file: str) -> None:
        self.issuer = issuer
        paths = {urllib.parse.urlsplit(issuer.cfg.discovery_url).path: "discovery",
                 urllib.parse.urlsplit(issuer.cfg.jwks_uri).path: "keyset"}
        token_path = urllib.parse.urlsplit(issuer.cfg.token_endpoint).path
        outer = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *a):  # no request logging (AT-15)
                pass

            def _send(self, status: int, ctype: str, body: bytes) -> None:
                self.send_response(status)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self):
                kind = paths.get(self.path)
                if kind is None:
                    return self._send(404, "application/json", b"{}")
                outer.requests.append(kind)
                body = outer.issuer.discovery() if kind == "discovery" else outer.issuer.keyset()
                self._send(200, "application/json", body)

            def do_POST(self):
                if self.path != token_path:
                    return self._send(404, "application/json", b"{}")
                outer.requests.append("token")
                n = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(n)
                status, ctype, raw = _sync(outer.issuer.token_post(body, {"Authorization": self.headers["Authorization"]}, 0))
                self._send(status, ctype, raw)

        self.requests: list = []
        self._srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(cert_file, key_file)
        self._srv.socket = ctx.wrap_socket(self._srv.socket, server_side=True)
        self.port = self._srv.server_address[1]
        self._t = threading.Thread(target=self._srv.serve_forever, daemon=True)
        self._t.start()

    def close(self) -> None:
        self._srv.shutdown()
        self._srv.server_close()


def _sync(coro):
    try:
        coro.send(None)
    except StopIteration as stop:
        return stop.value
    raise RuntimeError("the synthetic token endpoint never awaits")


def free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p
