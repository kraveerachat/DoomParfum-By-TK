"""DoomParfum read service — the U03 HTTP surface only (U03 r7 §2: two authentication operations, session
end and a session-status check that returns no private data).

Routes: GET /v1/session, POST /v1/session/end, and — when an OIDC configuration is present — the sign-in start
POST /v1/auth/start/{en,th} and the callback GET /v1/auth/callback (SUS-1 r8 §4A AT-01 to AT-20, §4B PV-01 to
PV-27). No data route exists in U03 (U05, U06).

Routing (S4, review R2): every route is a FastAPI path operation (`APIRoute`, exactly the declared method; no
implicit HEAD or OPTIONS). The `U03Service` layer in front of FastAPI only applies the request-size admission of
U03 r7 §6 (target ≤ 2048 B, header block ≤ 16384 B, cookies ≤ 4096 B, no compressed or chunked body), which is
decided before any routing or work. Method rejection happens in the router, before the endpoint runs (AT-04):
on the start and callback paths a wrong method gets `405` with an `Allow` header naming only the permitted
method; on the other paths it keeps the S1 fixed 404. The `405` carries the closed `invalid_request` envelope
with a fresh `request_ref`, the frozen error and privacy headers and no `Set-Cookie`: annex AT-04-M1 r3 of the
effective Amendment A1-core (PR #41, merge `6c60de3`; linked by annex index entry IDX-1), the one authorized
exception to the frozen `invalid_request` → 400 mapping. Structural refusals (U03 r7 §6) stay 400 and come first.

Public response ≤ 4096 B (error body ≤ 512 B); `Cache-Control: no-store`; `Referrer-Policy: no-referrer`
(AT-07, AT-08, AT-15). Every failure body is the frozen `Post30SafeError.v1` exactly:
{schema: "post30.error.v1", code, message, request_ref} (principal/errors.py). Every admitted callback
failure is the same fixed 401 `authentication_required` with no `Set-Cookie` (AT-08 cookie neutrality),
including a budget refusal (T11); no claim of timing equivalence between causes is made.

Session end (S4, review R2; SUS-1 r8 LO-01, LO-02, SP-06): a same-origin mutation, refused before any state
change unless `Origin` equals the canonical origin (a missing `Origin` is refused) and, where sent,
`Sec-Fetch-Site` is `same-origin`. The acknowledgement carries the clearing `Set-Cookie` of the session cookie.

Success bodies (Amendment A1-core §4, A1-3; effective since the PR #41 merge, so the schema names are final):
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

from fastapi import FastAPI, Request
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import Response

from service.principal.errors import MAX_ERROR_BYTES, STATUS, SafeError, error_body

MAX_TARGET = 2048
MAX_HEADERS = 16384
MAX_COOKIE = 4096
RESPONSE_CAP = 4096
START_BODY_MAX = 256
# Provisional binding of the relayed session credential (the UI-server relay format is a SUS-1 / U07 item).
SESSION_COOKIE = b"__Host-dpt-session"
TXN_COOKIE = b"__Host-dpt-txn"
SESSION_PATHS = (b"/v1/session", b"/v1/session/end")
AUTH_PATHS = {b"/v1/auth/start/en": (b"POST", "en"), b"/v1/auth/start/th": (b"POST", "th"),
              b"/v1/auth/callback": (b"GET", None)}
SCHEMA_STATUS = "post30.session.status.v1"     # A1-core §4 (A1-3), effective
SCHEMA_END = "post30.session.end.v1"           # A1-core §4 (A1-3), effective
SCHEMA_SIGNIN = "post30.signin.result.v1"      # A1-core §4 (A1-3), effective
_BASE_HEADERS = [(b"cache-control", b"no-store"), (b"referrer-policy", b"no-referrer")]
CLEAR_SESSION_COOKIE = SESSION_COOKIE + b"=; Secure; HttpOnly; Path=/; SameSite=Strict; Max-Age=0"


class _Response:
    __slots__ = ("status", "payload", "headers")

    def __init__(self, status: int, payload=None, headers=()) -> None:
        self.status, self.payload, self.headers = status, payload, list(headers)


class _Exact(Response):
    """A response whose status, header list and body are exactly the ones rendered by `_render` (no header is
    added or reordered by the framework)."""

    def __init__(self, status: int, headers: list, body: bytes) -> None:  # noqa: D107 - no super().__init__
        self.status_code = status
        self.raw_headers = headers
        self.body = body
        self.background = None

    async def __call__(self, scope, receive, send) -> None:
        await send({"type": "http.response.start", "status": self.status_code, "headers": self.raw_headers})
        await send({"type": "http.response.body", "body": self.body})


def _render(resp: _Response) -> _Exact:
    headers = list(_BASE_HEADERS)
    body = b""
    status = resp.status
    route_headers = resp.headers
    if resp.payload is not None:
        body = json.dumps(resp.payload, separators=(",", ":")).encode()
        if len(body) > (MAX_ERROR_BYTES if status >= 400 else RESPONSE_CAP):  # checked before the first byte
            body = json.dumps(error_body("temporarily_unavailable"), separators=(",", ":")).encode()
            status, route_headers = 503, []      # no Set-Cookie or other route header survives
        headers.append((b"content-type", b"application/json"))
    headers += route_headers
    headers.append((b"content-length", str(len(body)).encode()))
    return _Exact(status, headers, body)


def _error(code: str, headers=()) -> _Exact:
    return _render(_Response(STATUS[code], error_body(code), headers))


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


def _raw_path(scope) -> bytes:
    return scope.get("raw_path") or scope["path"].encode("utf-8")


PUBLICATION_KEY = "dpt.signin_publication"


class _Publication:
    """S6 (S5 review R2): the service-level publication of a sign-in success.

    A sign-in is PUBLISHED when the complete success response carrying the session cookie has been accepted by
    the ASGI server's `send`: the `http.response.start` with status 200 and the session `Set-Cookie`, then the
    final `http.response.body`. Acceptance means the awaited `send` returned normally. That is the service's
    handoff to the ASGI server. It is not browser receipt, and the relay and transport obligations (U06, U07)
    stay separate gates. Any other outcome is unpublished: a send that raised or was cancelled (an ambiguous
    delivery), a different response (for example the 503 that replaces an oversize body), or no send. An
    unpublished issued session is revoked in `settle`. A cookie the client might hold after an ambiguous send is
    then inert, so the ambiguity fails closed."""
    __slots__ = ("ctl", "_start_ok", "_carries_cookie", "published", "settled")

    def __init__(self) -> None:
        self.ctl = None              # the callback's CallbackControl, registered by the callback handler
        self._start_ok = False
        self._carries_cookie = False
        self.published = False
        self.settled = False

    def before_send(self, msg) -> None:
        if msg["type"] == "http.response.start":
            self._carries_cookie = msg.get("status") == 200 and any(
                k == b"set-cookie" and v.startswith(SESSION_COOKIE + b"=") for k, v in msg.get("headers", ()))

    def after_send(self, msg) -> None:
        if msg["type"] == "http.response.start":
            self._start_ok = True
        elif msg["type"] == "http.response.body" and not msg.get("more_body", False):
            if self._start_ok and self._carries_cookie:
                self.published = True

    def settle(self, authority) -> None:
        """Synchronous and idempotent. Stops the child from issuing (one step), then revokes exactly the
        session this request issued, unless it was published. No other session is touched."""
        if self.settled:
            return
        self.settled = True
        ctl = self.ctl
        if ctl is None:
            return
        ctl.live = False
        if ctl.issued is not None and not self.published:
            authority.revoke_session(ctl.issued, "signin_unpublished")


class U03Service:
    """Pure ASGI layer in front of FastAPI: request-size admission before any routing or work, then the FastAPI
    application, whose HTTP surface consists of APIRoute path operations only (AT-04)."""

    def __init__(self, authority, fastapi_app: FastAPI, *, auth=None, canonical_origin: str | None = None) -> None:
        self.authority = authority
        self.fastapi_app = fastapi_app  # constructed with native telemetry disabled
        self.auth = auth                # AuthTransactions, or None when no OIDC configuration is mounted
        self.canonical_origin = canonical_origin.encode("ascii") if canonical_origin else None
        _mount_routes(fastapi_app, self)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.fastapi_app(scope, receive, send)
        started = False
        # S6 (S5 review R2): the sign-in publication record of this request. It exists for every request and
        # is used only by the callback handler, which registers its CallbackControl in it.
        pub = _Publication()
        scope[PUBLICATION_KEY] = pub

        async def tracked_send(msg):
            nonlocal started
            if msg["type"] == "http.response.start":
                started = True
            pub.before_send(msg)
            await send(msg)
            pub.after_send(msg)      # reached only when the ASGI server accepted the message
        try:
            try:
                early = self._admit(scope)
            except SafeError as exc:
                early = _error(exc.code)
            if early is not None:
                return await early(scope, receive, tracked_send)
            try:
                await self.fastapi_app(scope, receive, tracked_send)
            except Exception:  # noqa: BLE001 - an unexpected fault: the frozen 503 if nothing was sent yet
                if not started:
                    await _error("temporarily_unavailable")(scope, receive, tracked_send)
        finally:
            # One synchronous step (no await, so a cancellation cannot interrupt it): a session issued by this
            # request's callback that was not published by an accepted send is revoked. This covers a send that
            # raised or was cancelled, a cancellation after the handler returned, a rendered 503 and no send.
            pub.settle(self.authority)

    # ------------------------------------------------------------------------------------------ admission
    def _admit(self, scope):
        """U03 r7 §6 size admission, before any routing (and so before the AT-04 method check and any lookup).
        Returns an early response, or None to route."""
        raw = _raw_path(scope)
        target = raw + (b"?" + scope["query_string"] if scope.get("query_string") else b"")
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
        if raw != scope["path"].encode("utf-8"):
            return _error("unavailable")  # only the literal route paths exist (no encoded variant)
        auth_path = self.auth is not None and raw in AUTH_PATHS
        if not auth_path:
            clen = _single(headers, b"content-length")
            if clen is not None and clen.strip() != b"0":
                raise SafeError("invalid_request")  # these routes take no body
        return None

    def _same_origin(self, headers) -> None:
        """AT-01 / SP-06 class (a): Origin byte-equal to the canonical origin (missing → refused); a sent
        Sec-Fetch-Site must be same-origin. Raises SafeError('invalid_request') before any state change."""
        origin = _single(headers, b"origin")
        if origin is None or self.canonical_origin is None or origin != self.canonical_origin:
            raise SafeError("invalid_request")
        sfs = _single(headers, b"sec-fetch-site")
        if sfs is not None and sfs != b"same-origin":
            raise SafeError("invalid_request")

    # ------------------------------------------------------------------------------------------ session routes
    async def session_status(self, request: Request) -> _Response:
        if request.scope.get("query_string"):
            raise SafeError("unavailable")
        secret = _session_from_cookies([v for k, v in request.scope["headers"] if k == b"cookie"])
        return _Response(200, {"schema": SCHEMA_STATUS,
                               "active": bool(secret) and self.authority.session_status(secret)})

    async def session_end(self, request: Request) -> _Response:
        """LO-01 / LO-02: Origin check first (no state change on refusal); then the single revocation step,
        then the acknowledgement with the clearing Set-Cookie. Cancellation of the session's database work is
        dispatched by the authority's revocation hook (runtime wiring); cleanup never restores eligibility."""
        if request.scope.get("query_string"):
            raise SafeError("unavailable")
        headers = request.scope["headers"]
        self._same_origin(headers)
        secret = _session_from_cookies([v for k, v in headers if k == b"cookie"])
        if not secret or not self.authority.end_session(secret):
            raise SafeError("authentication_required")
        return _Response(200, {"schema": SCHEMA_END, "ended": True}, [(b"set-cookie", CLEAR_SESSION_COOKIE)])

    # ------------------------------------------------------------------------------------------ start
    async def start(self, request: Request, lang: str) -> _Response:
        """AT-01 (Origin, Sec-Fetch-Site), AT-14 (no query, urlencoded ≤ 256 B) before any state change; then
        the one-step `AuthTransactions.start`. Refusals carry no Set-Cookie."""
        from service.principal.oidc import parse_start_body
        scope = request.scope
        headers = scope["headers"]
        cookies = [v for k, v in headers if k == b"cookie"]
        if scope.get("query_string"):
            raise SafeError("invalid_request")
        self._same_origin(headers)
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
            msg = await request.receive()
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
    async def callback(self, request: Request) -> _Response:
        """AT-20 rule (f): the method and size checks are already done. Everything else — cookie parsing, the
        no-body rule — happens inside `AuthTransactions.callback` AFTER the AD-4 budget admission (T11 first),
        so a malformed request is counted as a failed attempt. A disconnect of the service hop (ASGI
        `http.disconnect`) cancels the callback's work; its owner bookkeeping and AD-4 conversion still run.
        S5 (review R2): so does every other teardown of this handler, its own cancellation included. The child
        is cancelled and drained, can no longer issue a session, and an unpublished completion is revoked."""
        from service.principal.oidc import REQUEST_DEADLINE_MS, CallbackControl, run_with_deadline
        scope = request.scope
        headers = scope["headers"]

        def parse_cookies():
            cookies = [v for k, v in headers if k == b"cookie"]
            return _cookie(cookies, TXN_COOKIE), _cookie(cookies, SESSION_COOKIE)

        def body_present() -> bool:
            try:
                clen = _single(headers, b"content-length")
            except SafeError:
                return True
            return clen is not None and clen.strip() != b"0"

        pub = scope.get(PUBLICATION_KEY)
        if pub is None or pub.ctl is not None:
            raise SafeError("temporarily_unavailable")     # only reachable through U03Service, once per request
        deadline = self.authority.clock.now_ms() + REQUEST_DEADLINE_MS
        loop = asyncio.get_running_loop()
        # S7 (S6 split review, C1): ONE absolute cleanup cutoff on the loop's monotonic clock, fixed here: the
        # request deadline plus a single cancellation-acknowledgement period. Every later wait (the first wait,
        # the anomaly fallback and the teardown drain) receives only the time left before it; none restarts or
        # extends the budget. A stop requested earlier (disconnect, success, the handler's own cancellation)
        # fixes the drain's cutoff once, at that moment, to min(cutoff, now + one acknowledgement period).
        cutoff = loop.time() + max(deadline - self.authority.clock.now_ms(), 0) / 1000 + CALLBACK_DRAIN_MS / 1000

        def left() -> float:
            return max(cutoff - loop.time(), 0.0)
        ctl = CallbackControl()   # S5 (review R2): shared with the child (live / issued)
        pub.ctl = ctl             # S6: the outermost layer owns publication and revocation of what ctl issues
        # S9 (Post-PR42 independent review, finding 1; U03 r7 §6A AD-4, SUS-1 AT-20 (f)): the body classification
        # is passed as a callable and evaluated only inside the admitted callback, never before the budget step.
        work = asyncio.ensure_future(run_with_deadline(
            self.auth.callback(raw_query=scope.get("query_string", b""), cookie_parser=parse_cookies,
                               body_present=body_present, control=ctl),
            deadline, self.authority.clock))
        watcher = asyncio.ensure_future(_watch_disconnect(request.receive))
        try:
            # S6 (S5 review R2): the handler never awaits the child itself. It waits, bounded by the request
            # deadline plus the cancellation-acknowledgement bound, for the child's completion or a disconnect.
            # A child that ignores its deadline cancellation therefore cannot hold the handler, and a cancelled
            # child is never assumed to have stopped.
            await asyncio.wait({work, watcher}, timeout=left(), return_when=asyncio.FIRST_COMPLETED)
            if not work.done() and watcher.done() and not watcher.result():
                # The watcher stopped watching (a protocol anomaly of the caller): wait for the child alone,
                # within what is left before the same cutoff.
                await asyncio.wait({work}, timeout=left())
            disconnected = watcher.done() and not watcher.cancelled() and watcher.result() is True
            if disconnected or not work.done():
                # A disconnect of the service hop (it wins even over a finished child: an ASGI server may accept
                # sends after the client has gone, so no success is offered to a known-absent client), or the
                # deadline plus the bound has passed. In one step the
                # request stops wanting a result, so the child's final compare-and-issue refuses; the bounded
                # drain in `finally` then cancels it. Its own `finally` keeps the AD-4 owner failure and the
                # exactly-once conversion (ownership stays with the child).
                ctl.live = False
                return _failure()
            if work.cancelled():
                return _failure()                                       # the child alone was cancelled: AT-08
            if work.exception() is not None:
                return _failure()                                       # every failure is AT-08
            result = work.result()
            if not result.ok or not ctl.live:
                return _failure()
            return _Response(200, {"schema": SCHEMA_SIGNIN, "completed": True, "return": result.return_route,
                                   "lang": result.lang},
                             [(b"set-cookie", c.encode("ascii")) for c in result.set_cookies])
        finally:
            # Every exit, including this handler's own cancellation (never swallowed: it propagates from the
            # awaits above). One step: the request stops wanting a result. Then the child and the watcher are
            # cancelled and drained within the bound. Publication and the revocation of an unpublished issued
            # session are decided by the ASGI send outcome in U03Service (`_Publication.settle`), not here.
            ctl.live = False
            drain_cutoff = min(cutoff, loop.time() + CALLBACK_DRAIN_MS / 1000)   # fixed once; never restarted
            await asyncio.shield(_drain_callback(work, watcher, drain_cutoff))


CALLBACK_DRAIN_MS = 1000  # U03 r7 §5: cancellation acknowledgement <= 1000 ms (the child's cleanup has no await)


async def _drain_callback(work, watcher, cutoff: float) -> None:
    """Cancel and wait for the callback's child tasks until the absolute `cutoff` (event-loop time). Never raises.
    S7: the drain gets only the time left before the handler's single cleanup cutoff, never a fresh period. A child
    still running at the cutoff is NOT treated as stopped: `ctl.live` is already False, so it cannot issue, and its
    own `finally` keeps the AD-4 owner bookkeeping when it eventually ends."""
    pending = {t for t in (work, watcher) if not t.done()}
    for t in pending:
        t.cancel()
    if pending:
        try:
            await asyncio.wait(pending, timeout=max(cutoff - asyncio.get_running_loop().time(), 0.0))
        except BaseException:  # noqa: BLE001
            pass
    for t in (work, watcher):
        if t.done() and not t.cancelled():
            t.exception()  # retrieved, never re-raised


async def _watch_disconnect(receive) -> bool:
    """True when the ASGI server reports `http.disconnect`. A callback has no body; after the (empty) request
    message the server blocks `receive` until the client goes away (ASGI HTTP spec). Any other message after
    the body is complete is a protocol anomaly of the caller: stop watching (False)."""
    body_done = False
    while True:
        msg = await receive()
        if msg["type"] == "http.disconnect":
            return True
        if msg["type"] != "http.request" or body_done:
            return False
        if not msg.get("more_body", False):
            body_done = True


def _mount_routes(app: FastAPI, svc: U03Service) -> None:
    """The exact path operations (APIRoute; one method each). Rejections of every kind are rendered by the
    handlers below with the frozen envelope; nothing reaches FastAPI's default handlers."""

    def endpoint(handler):
        async def run(request: Request):
            try:
                resp = await handler(request)
            except SafeError as exc:
                return _error(exc.code)
            return _render(resp)
        return run

    app.add_api_route("/v1/session", endpoint(svc.session_status), methods=["GET"], include_in_schema=False)
    app.add_api_route("/v1/session/end", endpoint(svc.session_end), methods=["POST"], include_in_schema=False)
    if svc.auth is not None:
        app.add_api_route("/v1/auth/start/en", endpoint(lambda r: svc.start(r, "en")), methods=["POST"],
                          include_in_schema=False)
        app.add_api_route("/v1/auth/start/th", endpoint(lambda r: svc.start(r, "th")), methods=["POST"],
                          include_in_schema=False)
        app.add_api_route("/v1/auth/callback", endpoint(svc.callback), methods=["GET"], include_in_schema=False)

    async def http_exception(request: Request, exc: StarletteHTTPException):
        raw = _raw_path(request.scope)
        if exc.status_code == 405 and svc.auth is not None and raw in AUTH_PATHS:
            allowed = AUTH_PATHS[raw][0]
            # AT-04 / annex AT-04-M1 r3 (A1-core, effective): the router refused the method before the endpoint
            # ran, so no parameter, cookie or body was parsed; Allow names only the permitted method.
            return _render(_Response(405, error_body("invalid_request"), [(b"allow", allowed)]))
        return _error("unavailable")                 # unknown path, or wrong method on a session path (S1 404)

    async def safe_error(request: Request, exc: SafeError):
        return _error(exc.code)

    app.add_exception_handler(StarletteHTTPException, http_exception)
    app.add_exception_handler(SafeError, safe_error)


def build_fastapi(lifespan=None) -> FastAPI:
    app = FastAPI(telemetry={"tracing": False, "metrics": False, "logs": False, "auto_configure": False},
                  openapi_url=None, docs_url=None, redoc_url=None, lifespan=lifespan, redirect_slashes=False)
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


class Runtime:
    """The production wiring of the U03 state (S4, review R1): activation managers registered with the
    authority, the broker with its refusal hook wired to the binding stop, the authority's revocation hook
    wired to the broker's cancellation of the affected database work, and the operator reload entry point.
    `main()` uses exactly this object; the disposable integration tests drive the same object."""

    def __init__(self, cfg, *, clock=None, diag=None, approved=None) -> None:
        from service.principal.activation import ActivationError, ActivationManager
        from service.principal.broker import Broker
        from service.principal.clock import MonotonicClock
        from service.principal.primitive import Authority
        self.cfg = cfg
        self.diag = diag
        self._approved = approved  # operator input: callable -> approved LOGIN set; default the configured set
        self.authority = Authority(clock or MonotonicClock())
        self.managers: dict = {}
        for login in cfg.logins:
            try:
                m = ActivationManager(cfg.activation_dir, login)
            except ActivationError:
                self._event("config_invalid", "refused")
                continue
            self.authority.register_binding(m)
            m.load()  # any defect leaves it DISABLED (fail closed)
            self.managers[login] = m
        self.broker = Broker(cfg.database, self.approved_logins, on_refusal=self.authority.stop_binding)
        self.authority.on_revoked = self.broker.cancel_leases
        self._reload_lock = asyncio.Lock()

    def _event(self, kind: str, result: str) -> None:
        if self.diag is not None:
            self.diag.event(kind, result)

    def approved_logins(self) -> set:
        """The operator-approved LOGIN identities, never read from the group membership that admission polices.
        By default the configured logins; an operator-provided source (its provisioning ledger) when given."""
        if self._approved is not None:
            return set(self._approved())
        return set(self.cfg.logins)

    async def verify(self, login: str) -> bool:
        """Bootstrap verification (§5A currency fence item 5 (a), (b)) including the start-up G1 self-check."""
        return await self.broker.bootstrap_verify(self.managers[login])

    async def verify_all(self) -> dict:
        return {login: await self.verify(login) for login in self.managers}

    async def reload(self) -> dict:
        """Operator reload (SIGHUP). Per binding, and only for a binding whose mounted records changed: the
        single-step authority transition (new snapshot or disable, plus revocation of that binding's sessions
        and leases, plus cancellation dispatch of their database work), then bootstrap verification of the new
        snapshot. A binding whose mount is unchanged is not reloaded and stays available (no cross-subject
        interruption, §5A). Reloads are serialized."""
        async with self._reload_lock:
            changed = [login for login, m in self.managers.items() if m.mount_changed()]
            for login in changed:
                self.authority.reload_binding(login)
            return {login: await self.verify(login) for login in changed}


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
    try:
        cfg = load_config_file()
    except Exception:
        diag.event("config_invalid", "refused")
        raise SystemExit("startup refused: configuration invalid") from None
    diag.event("config_valid", "ok")
    rt = Runtime(cfg, diag=diag)
    authority = rt.authority
    try:
        auth = build_auth(authority, cfg.oidc) if cfg.oidc is not None else None
    except Exception:
        diag.event("config_invalid", "refused")
        raise SystemExit("startup refused: sign-in configuration invalid") from None

    @contextlib.asynccontextmanager
    async def lifespan(_app):
        await rt.verify_all()
        loop = asyncio.get_running_loop()
        pending: set = set()

        def on_sighup() -> None:  # operator reload of the mounted records (§5A), per changed binding
            t = asyncio.ensure_future(rt.reload())
            pending.add(t)
            t.add_done_callback(pending.discard)
        loop.add_signal_handler(signal.SIGHUP, on_sighup)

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
            for t in list(pending):
                t.cancel()

    app = create_app(authority, auth=auth, canonical_origin=cfg.oidc.canonical_origin if cfg.oidc else None,
                     lifespan=lifespan)
    uvicorn.run(app, host=cfg.listen_host, port=cfg.listen_port, http="h11", loop="asyncio", workers=1,
                lifespan="on", access_log=False, log_config=None, server_header=False, date_header=False)


if __name__ == "__main__":
    main()
