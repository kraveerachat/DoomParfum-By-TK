"""DoomParfum read service — the U03 HTTP surface only (U03 r7 §2: two authentication operations, session
end and a session-status check that returns no private data).

IMP-APP-01 S1 registers only session status and session end. The OIDC sign-in start and callback
(SUS-1 r8 AT-01 to AT-20, PV-01 to PV-27) are NOT registered in S1 (held; see the task note: B-2 Authlib
condition and session scope). No data route exists in U03 (U05, U06).

Request admission (U03 r7 §6, owned by U03): request target ≤ 2048 B, header block ≤ 16384 B, session
cookie ≤ 4096 B, all rejected before any work; no request body, no compressed or chunked body on U03
routes; method allowlist per route; public response ≤ 4096 B; `Cache-Control: no-store` (APP-07);
fixed `Post30SafeError.v1` bodies only.
"""
from __future__ import annotations

import json
import sys

from fastapi import FastAPI

from service.principal.errors import SafeError

MAX_TARGET = 2048
MAX_HEADERS = 16384
MAX_COOKIE = 4096
RESPONSE_CAP = 4096
# Provisional binding of the relayed session credential (the UI-server relay format is a SUS-1 / U07 item).
SESSION_COOKIE = b"__Host-dpt-session"
ROUTES = {(b"GET", b"/v1/session"): "status", (b"POST", b"/v1/session/end"): "end"}
_STATUS = {"authentication_required": 401, "temporarily_unavailable": 503, "rate_limited": 429,
           "invalid_request": 400, "unavailable": 404}


def _session_from_cookies(cookie_values: list) -> str | None:
    found = None
    for raw in cookie_values:
        for part in raw.split(b";"):
            name, sep, value = part.strip().partition(b"=")
            if sep and name == SESSION_COOKIE:
                if found is not None:
                    raise SafeError("invalid_request")  # duplicate session cookie: ambiguous
                try:
                    found = value.decode("ascii")
                except UnicodeDecodeError:
                    raise SafeError("invalid_request") from None
    return found


class U03Service:
    """Pure ASGI callable in front of FastAPI. Everything is decided before any route work."""

    def __init__(self, authority, fastapi_app: FastAPI) -> None:
        self.authority = authority
        self.fastapi_app = fastapi_app  # lifespan only; constructed with native telemetry disabled

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.fastapi_app(scope, receive, send)
        try:
            code, payload = self._handle(scope)
        except SafeError as exc:
            code, payload = _STATUS[exc.code], exc.public_body()
        body = json.dumps(payload, separators=(",", ":")).encode()
        if len(body) > RESPONSE_CAP:  # checked before the first byte
            body = json.dumps(SafeError("temporarily_unavailable").public_body()).encode()
            code = 503
        await send({"type": "http.response.start", "status": code, "headers": [
            (b"content-type", b"application/json"), (b"cache-control", b"no-store"),
            (b"content-length", str(len(body)).encode())]})
        await send({"type": "http.response.body", "body": body})

    def _handle(self, scope):
        target = scope.get("raw_path", scope["path"].encode()) + (b"?" + scope["query_string"] if scope.get("query_string") else b"")
        if len(target) > MAX_TARGET:
            raise SafeError("invalid_request")
        headers = scope["headers"]
        if sum(len(k) + len(v) + 4 for k, v in headers) > MAX_HEADERS:
            raise SafeError("invalid_request")
        cookies = [v for k, v in headers if k == b"cookie"]
        if sum(len(v) for v in cookies) > MAX_COOKIE:
            raise SafeError("invalid_request")
        for k, v in headers:
            if k in (b"content-encoding", b"transfer-encoding"):
                raise SafeError("invalid_request")
            if k == b"content-length" and v.strip() != b"0":
                raise SafeError("invalid_request")  # U03 routes take no body
        route = ROUTES.get((scope["method"].encode(), scope["path"].encode()))
        if route is None or scope.get("query_string"):
            raise SafeError("unavailable")
        secret = _session_from_cookies(cookies)
        if route == "status":
            return 200, {"schema": "Post30SessionStatus.v1", "active": bool(secret) and self.authority.session_status(secret)}
        if not secret or not self.authority.end_session(secret):
            raise SafeError("authentication_required")
        return 200, {"schema": "Post30SessionEnd.v1", "ended": True}


def build_fastapi() -> FastAPI:
    app = FastAPI(telemetry={"tracing": False, "metrics": False, "logs": False, "auto_configure": False},
                  openapi_url=None, docs_url=None, redoc_url=None)
    if app._native_telemetry.enabled():  # U03-T21
        raise RuntimeError("native telemetry must be disabled")
    return app


def create_app(authority) -> U03Service:
    return U03Service(authority, build_fastapi())


def main() -> None:  # pragma: no cover - exercised by the container start-up test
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
    import uvicorn
    from service.config import load_config_file
    from service.principal.clock import MonotonicClock
    from service.principal.primitive import Authority
    try:
        cfg = load_config_file()
    except Exception:
        diag.event("config_invalid", "refused")
        raise SystemExit("startup refused: configuration invalid") from None
    diag.event("config_valid", "ok")
    app = create_app(Authority(MonotonicClock()))
    diag.event("start", "ok")
    uvicorn.run(app, host=cfg.listen_host, port=cfg.listen_port, http="h11", loop="asyncio", workers=1,
                lifespan="on", access_log=False, log_config=None, server_header=False, date_header=False)


if __name__ == "__main__":
    main()
