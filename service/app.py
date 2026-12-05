"""DoomParfum read service — the U03 HTTP surface only (U03 r7 §2: two authentication operations, session
end and a session-status check that returns no private data).

Routes (S2): GET /v1/session, POST /v1/session/end, and — when an OIDC configuration is present — the sign-in
start POST /v1/auth/start/{en,th} and the callback GET /v1/auth/callback (SUS-1 r8 §4A AT-01 to AT-20, §4B
PV-01 to PV-27). No data route exists in U03 (U05, U06).

Request admission (U03 r7 §6, owned by U03): request target ≤ 2048 B, header block ≤ 16384 B, cookies ≤ 4096 B,
all rejected before any work; no compressed or chunked body; a body only on the start route (AT-14:
urlencoded, ≤ 256 B); the start and callback paths answer every other method with a fixed 405 and an `Allow`
header naming only the permitted method (AT-04) before any lookup; the other paths keep the S1 fixed 404.
Public response ≤ 4096 B (error body ≤ 512 B); `Cache-Control: no-store`; `Referrer-Policy: no-referrer`
(AT-07, AT-08, AT-15). Every failure body is the frozen `Post30SafeError.v1` exactly:
{schema: "post30.error.v1", code, message, request_ref} with the fixed message of the code and a fresh
22-character base64url `request_ref` (principal/errors.py); status by the frozen POST30-READ-1 mapping, except
the AT-04 `405` (status fixed by AT-04; body `invalid_request`). Every callback failure is the same fixed 401
`authentication_required` with no `Set-Cookie` (AT-08 cookie neutrality), including a budget refusal (T11);
it never varies with the internal cause. The localized browser page of AT-07 / AT-08 belongs to the UI server.

PROVISIONAL success bodies (S3; proposed for Owner review in Amendment A1, not accepted):
  Post30SessionStatus.v1  {schema: "post30.session.status.v1", active: boolean}            GET /v1/session 200
  Post30SessionEnd.v1     {schema: "post30.session.end.v1", ended: true}                   POST /v1/session/end 200
  Post30SignInResult.v1   {schema: "post30.signin.result.v1", completed: true,
                           return: home|explore|notes|about|settings, lang: en|th}         GET /v1/auth/callback 200
The relay form of the cookies stays a SUS-1 / U07 item.
"""
from __future__ import annotations

import asyncio
import json
import sys

from fastapi import FastAPI

from service.principal.errors import MAX_ERROR_BYTES, STATUS, SafeError, error_body

MAX_TARGET = 2048
MAX_HEADERS = 16384
MAX_COOKIE = 4096
RESPONSE_CAP = 4096
START_BODY_MAX = 256
# Provisional binding of the relayed session credential (the UI-server relay format is a SUS-1 / U07 item).
SESSION_COOKIE = b"__Host-dpt-session"
TXN_COOKIE = b"__Host-dpt-txn"
ROUTES = {(b"GET", b"/v1/session"): "status", (b"POST", b"/v1/session/end"): "end"}
AUTH_PATHS = {b"/v1/auth/start/en": (b"POST", "en"), b"/v1/auth/start/th": (b"POST", "th"),
              b"/v1/auth/callback": (b"GET", None)}
SCHEMA_STATUS = "post30.session.status.v1"     # PROVISIONAL (see module docstring)
SCHEMA_END = "post30.session.end.v1"           # PROVISIONAL
SCHEMA_SIGNIN = "post30.signin.result.v1"      # PROVISIONAL
_BASE_HEADERS = [(b"cache-control", b"no-store"), (b"referrer-policy", b"no-referrer")]


class _Response:
    __slots__ = ("status", "payload", "headers")

    def __init__(self, status: int, payload=None, headers=()) -> None:
        self.status, self.payload, self.headers = status, payload, list(headers)


def _cookie(cookie_values: list, name: bytes) -> str | None:
    found = None
    for raw in cookie_values:
        for part in raw.split(b";"):
            key, sep, value = part.strip().partition(b"=")
            if sep and key == name:
                if found is not None:
                    raise SafeError("invalid_request")  # duplicate cookie: ambiguous
                try:
                    found = value.decode("ascii")
                except UnicodeDecodeError:
                    raise SafeError("invalid_request") from None
    return found


def _session_from_cookies(cookie_values: list) -> str | None:
    return _cookie(cookie_values, SESSION_COOKIE)


def _single(headers, name: bytes) -> bytes | None:
    vals = [v for k, v in headers if k == name]
    if len(vals) > 1:
        raise SafeError("invalid_request")
    return vals[0] if vals else None


def _failure() -> _Response:
    """AT-08: the one fixed callback failure. No Set-Cookie of any kind."""
    return _Response(401, error_body("authentication_required"))


class U03Service:
    """Pure ASGI callable in front of FastAPI. Everything is decided before any route work."""

    def __init__(self, authority, fastapi_app: FastAPI, *, auth=None, canonical_origin: str | None = None) -> None:
        self.authority = authority
        self.fastapi_app = fastapi_app  # lifespan only; constructed with native telemetry disabled
        self.auth = auth                # AuthTransactions, or None when no OIDC configuration is mounted
        self.canonical_origin = canonical_origin.encode("ascii") if canonical_origin else None

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.fastapi_app(scope, receive, send)
        try:
            resp = await self._dispatch(scope, receive)
        except SafeError as exc:
            resp = _Response(STATUS[exc.code], exc.public_body())
        headers = list(_BASE_HEADERS)
        body = b""
        if resp.payload is not None:
            body = json.dumps(resp.payload, separators=(",", ":")).encode()
            is_error = resp.status >= 400
            if len(body) > (MAX_ERROR_BYTES if is_error else RESPONSE_CAP):  # checked before the first byte
                body = json.dumps(error_body("temporarily_unavailable"), separators=(",", ":")).encode()
                resp = _Response(503)  # no Set-Cookie or other route header survives
            headers.append((b"content-type", b"application/json"))
        headers += resp.headers
        headers.append((b"content-length", str(len(body)).encode()))
        await send({"type": "http.response.start", "status": resp.status, "headers": headers})
        await send({"type": "http.response.body", "body": body})

    # ------------------------------------------------------------------------------------------ admission
    def _admit(self, scope):
        target = scope.get("raw_path", scope["path"].encode()) + (b"?" + scope["query_string"] if scope.get("query_string") else b"")
        if len(target) > MAX_TARGET:
            raise SafeError("invalid_request")
        headers = scope["headers"]
        if sum(len(k) + len(v) + 4 for k, v in headers) > MAX_HEADERS:
            raise SafeError("invalid_request")
        cookies = [v for k, v in headers if k == b"cookie"]
        if sum(len(v) for v in cookies) > MAX_COOKIE:
            raise SafeError("invalid_request")
        for k, _v in headers:
            if k in (b"content-encoding", b"transfer-encoding"):
                raise SafeError("invalid_request")
        return headers, cookies

    async def _dispatch(self, scope, receive) -> _Response:
        headers, cookies = self._admit(scope)
        method, path = scope["method"].encode(), scope.get("raw_path", scope["path"].encode())
        if self.auth is not None and path in AUTH_PATHS:
            allowed, lang = AUTH_PATHS[path]
            if method != allowed:                                       # AT-04: before any lookup
                return _Response(405, error_body("invalid_request"), [(b"allow", allowed)])
            if lang is not None:
                return await self._start(scope, receive, headers, cookies, lang)
            return await self._callback(scope, headers, cookies)
        clen = _single(headers, b"content-length")
        if clen is not None and clen.strip() != b"0":
            raise SafeError("invalid_request")  # these routes take no body
        route = ROUTES.get((method, scope["path"].encode()))
        if route is None or scope.get("query_string"):
            raise SafeError("unavailable")
        secret = _session_from_cookies(cookies)
        if route == "status":
            return _Response(200, {"schema": SCHEMA_STATUS,
                                   "active": bool(secret) and self.authority.session_status(secret)})
        if not secret or not self.authority.end_session(secret):
            raise SafeError("authentication_required")
        return _Response(200, {"schema": SCHEMA_END, "ended": True})

    # ------------------------------------------------------------------------------------------ start
    async def _start(self, scope, receive, headers, cookies, lang) -> _Response:
        """AT-01 (Origin, Sec-Fetch-Site), AT-14 (no query, urlencoded ≤ 256 B) before any state change; then
        the one-step `AuthTransactions.start`. Refusals carry no Set-Cookie."""
        from service.principal.oidc import parse_start_body
        if scope.get("query_string"):
            raise SafeError("invalid_request")
        origin = _single(headers, b"origin")
        if origin is None or self.canonical_origin is None or origin != self.canonical_origin:
            raise SafeError("invalid_request")                          # a missing Origin is refused
        sfs = _single(headers, b"sec-fetch-site")
        if sfs is not None and sfs != b"same-origin":
            raise SafeError("invalid_request")
        ctype = _single(headers, b"content-type")
        if ctype is None or ctype.split(b";")[0].strip().lower() != b"application/x-www-form-urlencoded":
            raise SafeError("invalid_request")
        clen = _single(headers, b"content-length")
        try:
            declared = int(clen) if clen is not None else 0
        except ValueError:
            raise SafeError("invalid_request") from None
        if not 0 <= declared <= START_BODY_MAX:
            raise SafeError("invalid_request")
        body = b""
        while True:
            msg = await receive()
            if msg["type"] != "http.request":
                raise SafeError("invalid_request")
            body += msg.get("body", b"")
            if len(body) > START_BODY_MAX:
                raise SafeError("invalid_request")
            if not msg.get("more_body", False):
                break
        if len(body) != declared:
            raise SafeError("invalid_request")
        ret, intent = parse_start_body(body)
        res = self.auth.start(session_secret=_cookie(cookies, SESSION_COOKIE), txn_handle=_cookie(cookies, TXN_COOKIE),
                              return_route=ret, intent=intent, lang=lang)
        hdrs = [(b"location", res.location.encode("ascii"))] + [(b"set-cookie", c.encode("ascii")) for c in res.set_cookies]
        return _Response(303, None, hdrs)

    # ------------------------------------------------------------------------------------------ callback
    async def _callback(self, scope, headers, cookies) -> _Response:
        from service.principal.oidc import REQUEST_DEADLINE_MS, run_with_deadline
        try:
            clen = _single(headers, b"content-length")
            if clen is not None and clen.strip() != b"0":
                return _failure()
            txn = _cookie(cookies, TXN_COOKIE)
            session = _cookie(cookies, SESSION_COOKIE)
        except SafeError:
            return _failure()
        deadline = self.authority.clock.now_ms() + REQUEST_DEADLINE_MS
        try:
            result = await run_with_deadline(
                self.auth.callback(txn_handle=txn, raw_query=scope.get("query_string", b""), session_secret=session),
                deadline, self.authority.clock)
        except (asyncio.TimeoutError, SafeError, Exception):  # noqa: BLE001 - every failure is AT-08
            return _failure()
        if not result.ok:
            return _failure()
        return _Response(200, {"schema": SCHEMA_SIGNIN, "completed": True, "return": result.return_route,
                               "lang": result.lang},
                         [(b"set-cookie", c.encode("ascii")) for c in result.set_cookies])


def build_fastapi(lifespan=None) -> FastAPI:
    app = FastAPI(telemetry={"tracing": False, "metrics": False, "logs": False, "auto_configure": False},
                  openapi_url=None, docs_url=None, redoc_url=None, lifespan=lifespan)
    if app._native_telemetry.enabled():  # U03-T21
        raise RuntimeError("native telemetry must be disabled")
    return app


def create_app(authority, *, auth=None, canonical_origin: str | None = None, lifespan=None) -> U03Service:
    return U03Service(authority, build_fastapi(lifespan), auth=auth, canonical_origin=canonical_origin)


def parse_address_map(raw: dict) -> dict:
    """Config form {"host:port": "ip:port"} → the back channel's {(host, port): (ip, port)} (H1-2: no DNS)."""
    import ipaddress
    out = {}
    for k, v in raw.items():
        host, _, port = k.rpartition(":")
        ip, _, iport = v.rpartition(":")
        ipaddress.ip_address(ip.strip("[]"))  # an address, never a name
        out[(host, int(port))] = (ip.strip("[]"), int(iport))
    return out


def build_auth(authority, ocfg, *, backchannel=None, wall_s=None):
    """Production wiring of the sign-in: the H1 back channel (pinned CA, fixed address map, two workers) for
    discovery, key set and token requests; Authlib only for the PKCE primitive; joserfc for RS256."""
    import time

    from service.principal.admission import AuthAdmission
    from service.principal.backchannel import BackChannel, BackChannelError, build_tls_context
    from service.principal.oidc import AuthTransactions
    from service.principal.proof import FetchFailure, ProofError, ProviderCache, ProviderConfig
    with open(ocfg.client_secret_file, "rb") as fh:
        secret = fh.read(512).decode("ascii").strip()
    if not secret:
        raise SafeError("temporarily_unavailable")
    pcfg = ProviderConfig(issuer=ocfg.issuer, client_id=ocfg.client_id, redirect_uri=ocfg.redirect_uri,
                          authorization_endpoint=ocfg.authorization_endpoint, token_endpoint=ocfg.token_endpoint,
                          jwks_uri=ocfg.jwks_uri, discovery_url=ocfg.discovery_url,
                          config_version=ocfg.config_version, client_secret=secret)
    bc = backchannel or BackChannel(tls_context=build_tls_context(ocfg.ca_file),
                                    address_map=parse_address_map(ocfg.address_map))

    async def fetch(kind: str, deadline_ms: int) -> bytes:
        url = pcfg.discovery_url if kind == "discovery" else pcfg.jwks_uri
        try:
            r = await bc.fetch("GET", url, deadline_ms=deadline_ms, headers={"Accept": "application/json"})
        except BackChannelError:
            raise FetchFailure("transient") from None
        if r.status == 200:
            return r.body
        raise FetchFailure("transient" if r.status >= 500 or r.status == 429 else "definitive")

    async def token_post(body: bytes, headers: dict, deadline_ms: int):
        try:
            r = await bc.fetch("POST", pcfg.token_endpoint, deadline_ms=deadline_ms, body=body, headers=headers)
        except BackChannelError:
            raise ProofError("backchannel") from None
        return r.status, dict(r.headers).get("content-type", ""), r.body

    cache = ProviderCache(pcfg, authority.clock, fetch)
    return AuthTransactions(authority, AuthAdmission(authority.clock), pcfg, cache, token_post=token_post,
                            wall_s=wall_s or (lambda: int(time.time())))


def main() -> None:  # pragma: no cover - exercised by the container start-up test (T39)
    from service.principal import startup
    from service.principal.audit import Diagnostics, configure_framework_logging
    diag = Diagnostics()
    try:
        startup.run_all(workers=1)
    except startup.StartupRefused as exc:
        diag.event("startup_refused", "refused")
        sys.stderr.write(str(exc) + "\n")
        raise
    configure_framework_logging()
    import contextlib
    import signal

    import uvicorn

    from service.config import load_config_file
    from service.principal.activation import ActivationError, ActivationManager
    from service.principal.broker import Broker
    from service.principal.clock import MonotonicClock
    from service.principal.primitive import Authority
    try:
        cfg = load_config_file()
    except Exception:
        diag.event("config_invalid", "refused")
        raise SystemExit("startup refused: configuration invalid") from None
    diag.event("config_valid", "ok")
    authority = Authority(MonotonicClock())
    managers = []
    for login in cfg.logins:
        try:
            m = ActivationManager(cfg.activation_dir, login)
        except ActivationError:
            diag.event("config_invalid", "refused")
            continue
        authority.register_binding(m)
        m.load()  # any defect leaves it DISABLED (fail closed)
        managers.append(m)
    broker = Broker(cfg.database, lambda: {m.login for m in managers})
    try:
        auth = build_auth(authority, cfg.oidc) if cfg.oidc is not None else None
    except Exception:
        diag.event("config_invalid", "refused")
        raise SystemExit("startup refused: sign-in configuration invalid") from None

    async def verify_all() -> None:
        for m in managers:
            await broker.bootstrap_verify(m)

    @contextlib.asynccontextmanager
    async def lifespan(_app):
        await verify_all()
        loop = asyncio.get_running_loop()

        def reload() -> None:  # SIGHUP: operator reload of the mounted records (§5A)
            for m in managers:
                m.load()
            asyncio.ensure_future(verify_all())
        loop.add_signal_handler(signal.SIGHUP, reload)

        async def purge_loop() -> None:
            while True:
                await asyncio.sleep(1)
                authority.purge()
                if auth is not None:
                    auth.purge()
        task = asyncio.ensure_future(purge_loop())
        diag.event("start", "ok")
        try:
            yield
        finally:
            task.cancel()
            loop.remove_signal_handler(signal.SIGHUP)

    app = create_app(authority, auth=auth, canonical_origin=cfg.oidc.canonical_origin if cfg.oidc else None,
                     lifespan=lifespan)
    uvicorn.run(app, host=cfg.listen_host, port=cfg.listen_port, http="h11", loop="asyncio", workers=1,
                lifespan="on", access_log=False, log_config=None, server_header=False, date_header=False)


if __name__ == "__main__":
    main()
