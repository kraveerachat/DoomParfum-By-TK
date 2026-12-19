"""OIDC back-channel HTTP client, direction H1 (POST30-STACK-ADR-1 r4 §4.6 H1-1 to H1-7; U03 r7 §6B BC-1 to BC-6).

Standard library only: `urllib.request` with a hardened `OpenerDirector` that holds exactly one handler
(no redirect handler, no proxy handler, no unknown-scheme handler), over `http.client` and `ssl`.

* H1-1 / BC-1: the caller passes one monotonic deadline D (milliseconds) for the whole sequence.
* H1-2 / BC-2: no DNS phase. The canonical host name maps to a configured internal address; the
  certificate is verified for the canonical host name against the pinned CA file only; no redirects;
  environment proxies are never consulted (no ProxyHandler exists in the opener).
* H1-3 / BC-3: every blocking operation (connect, TLS handshake, each send, each receive of the status
  line, headers and body) gets the time remaining until D, computed immediately before it. At or below
  zero the attempt fails. The body is read in chunks of at most 65536 bytes, up to a total cap.
* H1-4 / BC-4: at most two worker threads. A slot is held from submission until the thread has actually
  exited (`Thread.is_alive()` is False, observed on the event loop after the outcome is posted); a thread that
  cannot be started gives its slot back at once and the call fails fast; when no slot is free the call fails
  fast.
* H1-5 / BC-5: a result posted after the awaiting coroutine gave up is matched to a closed attempt and
  discarded on the event loop; sockets are closed in `finally` blocks.
* H1-6 / BC-6: containment is measured, not assumed: each attempt records when its thread returned
  relative to D (`observations`), and U03-T42 / the B-3 demonstration assert the bound.
"""
from __future__ import annotations

import asyncio
import collections
import http.client
import io
import ipaddress
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass

READ_CHUNK = 65536
REAP_POLL_S = 0.001          # exit poll of a worker that has posted its outcome but not yet exited
_now_ns = time.monotonic_ns  # indirection so the acceptance boundary can be tested on a controlled clock


class BackChannelError(Exception):
    """A back-channel attempt failed. `reason` is a fixed internal code (never sent to a client)."""

    REASONS = frozenset({"deadline", "tls", "connect", "redirect", "oversize", "protocol", "no_worker",
                         "unknown_host", "scheme"})

    def __init__(self, reason: str) -> None:
        if reason not in self.REASONS:
            raise ValueError("unknown back-channel reason")
        super().__init__(reason)
        self.reason = reason


class _Deadline:
    __slots__ = ("deadline_ns",)

    def __init__(self, deadline_ns: int) -> None:
        self.deadline_ns = deadline_ns

    def remaining(self) -> float:
        left = (self.deadline_ns - time.monotonic_ns()) / 1e9
        if left <= 0:
            raise BackChannelError("deadline")
        return left


class _DeadlineRaw(io.RawIOBase):
    """Raw reader over the TLS socket: each `readinto` is one receive with the remaining time."""

    def __init__(self, owner: "_DeadlineSock", sock: ssl.SSLSocket, dl: _Deadline) -> None:
        self._owner = owner
        self._sock = sock
        self._dl = dl

    def readable(self) -> bool:
        return True

    def close(self) -> None:
        if not self.closed:
            self._owner._reader_closed()
        super().close()

    def readinto(self, b) -> int:
        self._sock.settimeout(self._dl.remaining())
        try:
            return self._sock.recv_into(b)
        except TimeoutError:
            raise BackChannelError("deadline") from None
        except ssl.SSLError:
            raise BackChannelError("tls") from None


class _DeadlineSock:
    """The object `http.client` sees as its socket. Sends are bounded per operation as well."""

    def __init__(self, sock: ssl.SSLSocket, dl: _Deadline) -> None:
        self._sock = sock
        self._dl = dl
        # Like socket.makefile(): closing the connection's socket while a response reader is open
        # defers the real close until the reader is closed (urllib's do_open closes h.sock early).
        self._readers = 0
        self._close_requested = False

    def sendall(self, data) -> None:
        view = memoryview(data)
        while view:
            self._sock.settimeout(self._dl.remaining())
            try:
                sent = self._sock.send(view[:READ_CHUNK])
            except TimeoutError:
                raise BackChannelError("deadline") from None
            view = view[sent:]

    def makefile(self, mode="rb", *args, **kwargs):
        if "b" not in mode or "w" in mode:
            raise BackChannelError("protocol")
        self._readers += 1
        return io.BufferedReader(_DeadlineRaw(self, self._sock, self._dl), 8192)

    def _reader_closed(self) -> None:
        self._readers -= 1
        if self._close_requested and self._readers <= 0:
            self._sock.close()

    def close(self) -> None:
        self._close_requested = True
        if self._readers <= 0:
            self._sock.close()

    def hard_close(self) -> None:
        self._sock.close()


class _DeadlineHTTPSConnection(http.client.HTTPSConnection):
    def __init__(self, host, *, bc_context: ssl.SSLContext, bc_address_map: dict, bc_deadline: _Deadline,
                 bc_track: list, timeout=None, **_ignored) -> None:
        super().__init__(host, timeout=timeout, context=bc_context)
        self._bc_context = bc_context
        self._bc_map = bc_address_map
        self._bc_dl = bc_deadline
        bc_track.append(self)

    def connect(self) -> None:  # H1-2: no DNS; H1-3: per-operation remaining time
        address = self._bc_map.get((self.host, self.port))
        if address is None:
            raise BackChannelError("unknown_host")
        ip = ipaddress.ip_address(address[0])
        raw = socket.socket(socket.AF_INET6 if ip.version == 6 else socket.AF_INET, socket.SOCK_STREAM)
        try:
            raw.settimeout(self._bc_dl.remaining())
            try:
                raw.connect((str(ip), address[1]))
            except TimeoutError:
                raise BackChannelError("deadline") from None
            except OSError:
                raise BackChannelError("connect") from None
            tls = self._bc_context.wrap_socket(raw, server_hostname=self.host, do_handshake_on_connect=False)
        except BaseException:
            raw.close()
            raise
        try:
            tls.settimeout(self._bc_dl.remaining())
            try:
                tls.do_handshake()
            except TimeoutError:
                raise BackChannelError("deadline") from None
            except (ssl.SSLError, ssl.CertificateError):
                raise BackChannelError("tls") from None
            except OSError:
                raise BackChannelError("connect") from None
        except BaseException:
            tls.close()
            raise
        self.sock = self.bc_sock = _DeadlineSock(tls, self._bc_dl)


class _DeadlineHTTPSHandler(urllib.request.HTTPSHandler):
    def __init__(self, context, address_map, deadline, track) -> None:
        super().__init__(context=context)
        self._kw = dict(bc_context=context, bc_address_map=address_map, bc_deadline=deadline, bc_track=track)

    def https_open(self, req):
        return self.do_open(lambda host, **kw: _DeadlineHTTPSConnection(host, **self._kw, **kw), req)


@dataclass(frozen=True)
class BackChannelResponse:
    status: int
    headers: tuple
    body: bytes


@dataclass
class _Attempt:
    deadline_ms: int
    closed: bool = False
    thread: threading.Thread | None = None


def build_tls_context(ca_file: str) -> ssl.SSLContext:
    """Pinned CA only (no system trust store), hostname checking on, TLS 1.2 minimum."""
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.check_hostname = True
    ctx.verify_mode = ssl.CERT_REQUIRED
    ctx.load_verify_locations(cafile=ca_file)
    return ctx


class BackChannel:
    def __init__(self, *, tls_context: ssl.SSLContext, address_map: dict, workers: int = 2,
                 max_body: int = 65536) -> None:
        if workers < 1 or workers > 2:
            raise ValueError("the worker budget is at most two threads (BC-4)")
        self._ctx = tls_context
        self._map = dict(address_map)
        self._workers = workers
        self._free = workers
        self._max_body = max_body
        # Timing observations only (no content): deadline and thread return, nanoseconds.
        self.observations: collections.deque = collections.deque(maxlen=256)
        self.late_rejected = 0  # results that reached the acceptance step at or after D
        self.start_failures = 0  # worker threads that could not be started (slot restored)

    @property
    def free_slots(self) -> int:
        return self._free

    # ---- worker side (blocking) ---------------------------------------------------------------
    def _blocking(self, method: str, url: str, body: bytes | None, headers: dict, deadline_ns: int):
        dl = _Deadline(deadline_ns)
        parts = urllib.parse.urlsplit(url)
        if parts.scheme != "https":
            raise BackChannelError("scheme")
        track: list = []
        opener = urllib.request.OpenerDirector()  # exactly one handler: no redirects, no proxies
        opener.add_handler(_DeadlineHTTPSHandler(self._ctx, self._map, dl, track))
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        resp = None
        try:
            dl.remaining()
            try:
                resp = opener.open(req, timeout=None)
            except urllib.error.URLError as exc:  # an OSError raised inside do_open
                reason = getattr(exc, "reason", None)
                if isinstance(reason, BackChannelError):
                    raise reason from None
                raise BackChannelError("connect") from None
            except http.client.HTTPException:
                raise BackChannelError("protocol") from None
            if resp is None:
                raise BackChannelError("scheme")
            if 300 <= resp.status < 400:
                raise BackChannelError("redirect")
            declared = resp.getheader("Content-Length")
            if declared is not None:
                try:
                    if int(declared) > self._max_body:
                        raise BackChannelError("oversize")
                except ValueError:
                    raise BackChannelError("protocol") from None
            chunks, total = [], 0
            while True:
                dl.remaining()
                try:
                    chunk = resp.read(min(READ_CHUNK, self._max_body + 1 - total))
                except http.client.HTTPException:
                    raise BackChannelError("protocol") from None
                if not chunk:
                    break
                total += len(chunk)
                if total > self._max_body:
                    raise BackChannelError("oversize")
                chunks.append(chunk)
            return BackChannelResponse(resp.status, tuple((k.lower(), v) for k, v in resp.getheaders()), b"".join(chunks))
        finally:
            if resp is not None:
                try:
                    resp.close()
                except Exception:
                    pass
            for conn in track:  # H1-5: the TLS socket is closed in every case
                try:
                    conn.close()
                except Exception:
                    pass
                bc_sock = getattr(conn, "bc_sock", None)
                if bc_sock is not None:
                    try:
                        bc_sock.hard_close()
                    except Exception:
                        pass

    # ---- event-loop side -------------------------------------------------------------------------
    async def fetch(self, method: str, url: str, *, deadline_ms: int, body: bytes | None = None,
                    headers: dict | None = None) -> BackChannelResponse:
        loop = asyncio.get_running_loop()
        if self._free <= 0:
            raise BackChannelError("no_worker")  # fail fast (BC-4)
        now_ms = time.monotonic_ns() // 1_000_000
        if deadline_ms - now_ms <= 0:
            raise BackChannelError("deadline")
        self._free -= 1
        attempt = _Attempt(deadline_ms)
        fut = loop.create_future()
        deadline_ns = deadline_ms * 1_000_000

        def run() -> None:
            outcome = None
            try:
                outcome = ("ok", self._blocking(method, url, body, dict(headers or {}), deadline_ns))
            except BaseException as exc:  # noqa: BLE001 - every outcome is posted back
                outcome = ("err", exc)
            finally:
                end_ns = time.monotonic_ns()
                try:
                    loop.call_soon_threadsafe(self._thread_returned, attempt, fut, outcome, deadline_ns, end_ns)
                except RuntimeError:
                    pass  # loop closed: nothing to post to

        worker = threading.Thread(target=run, name="dpt-backchannel", daemon=True)
        attempt.thread = worker
        try:
            worker.start()
        except BaseException:  # noqa: BLE001 - e.g. RuntimeError "can't start new thread" (S4, review R7)
            self._free += 1    # the slot was never used by a thread: restored in the same step
            self.start_failures += 1
            attempt.closed = True
            raise BackChannelError("no_worker") from None
        try:
            remaining = (deadline_ns - time.monotonic_ns()) / 1e9
            if remaining <= 0:
                raise BackChannelError("deadline")
            try:
                kind, value = await asyncio.wait_for(asyncio.shield(fut), timeout=remaining)
            except TimeoutError:
                raise BackChannelError("deadline") from None
            # Result-acceptance deadline (S2): a result is accepted only in a step with now < D, strictly.
            # A thread result posted before D but reaching this step at or after D is discarded: no grace.
            if _now_ns() >= deadline_ns:
                self.late_rejected += 1
                raise BackChannelError("deadline")
            if kind == "err":
                if isinstance(value, BackChannelError):
                    raise value
                raise BackChannelError("protocol")
            return value
        finally:
            attempt.closed = True

    def _thread_returned(self, attempt: _Attempt, fut, outcome, deadline_ns: int, end_ns: int) -> None:
        """Runs on the event loop when the worker has posted its outcome. The outcome is matched (or discarded,
        BC-5) now; the SLOT is released only when the thread has actually exited (S4, review R7: posting the
        callback happens just before the thread returns, so the post alone is not the exit)."""
        obs = {"deadline_ns": deadline_ns, "thread_end_ns": end_ns, "late_discarded": attempt.closed,
               "thread_exit_ns": None}
        self.observations.append(obs)
        if not (attempt.closed or fut.done()):
            fut.set_result(outcome)
        self._reap(attempt, obs)

    def _reap(self, attempt: _Attempt, obs: dict) -> None:
        thread = attempt.thread
        if thread is not None and thread.is_alive():
            asyncio.get_running_loop().call_later(REAP_POLL_S, self._reap, attempt, obs)
            return
        obs["thread_exit_ns"] = time.monotonic_ns()
        self._free += 1  # the thread has actually exited (is_alive() is False): the slot is free (BC-4)
