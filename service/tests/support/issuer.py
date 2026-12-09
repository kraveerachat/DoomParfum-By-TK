"""Fault-injecting synthetic TLS endpoint (test-only; U03 r7 §14 E10, U03-T42). In-process, loopback only.

Modes: ok, slow_handshake, slow_headers, drip_body, oversize_declared, oversize_chunked, redirect,
hang_after_request, late_response. A separate `BacklogBlackhole` makes TCP connect itself stall.
"""
from __future__ import annotations

import socket
import ssl
import threading
import time


class FaultServer:
    def __init__(self, cert_file: str, key_file: str, mode: str = "ok", *, interval_s: float = 0.25,
                 hold_s: float = 8.0, body: bytes = b'{"ok":true}') -> None:
        self.mode = mode
        self.interval_s = interval_s
        self.hold_s = hold_s
        self.body = body
        self._stop = threading.Event()
        self._ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self._ctx.load_cert_chain(cert_file, key_file)
        self._lsock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._lsock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        if mode == "stall_read":  # S4 (R7): a small receive window so a client's send blocks quickly
            self._lsock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
        self._lsock.bind(("127.0.0.1", 0))
        self._lsock.listen(16)
        self.port = self._lsock.getsockname()[1]
        self.requests = 0
        self._thread = threading.Thread(target=self._serve, daemon=True)
        self._thread.start()

    def close(self) -> None:
        self._stop.set()
        try:
            self._lsock.close()
        except OSError:
            pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _serve(self) -> None:
        while not self._stop.is_set():
            try:
                conn, _ = self._lsock.accept()
            except OSError:
                return
            threading.Thread(target=self._handle, args=(conn,), daemon=True).start()

    def _sleep(self, seconds: float) -> bool:
        return not self._stop.wait(seconds)

    def _handle(self, raw: socket.socket) -> None:
        try:
            if self.mode == "slow_handshake":
                self._sleep(self.hold_s)  # TCP accepted, no ServerHello ever sent
                return
            raw.settimeout(10)
            tls = self._ctx.wrap_socket(raw, server_side=True)
            try:
                if self.mode == "stall_read":  # TLS established, then the request is never read
                    self._sleep(self.hold_s)
                    return
                buf = b""
                while b"\r\n\r\n" not in buf:
                    chunk = tls.recv(4096)
                    if not chunk:
                        return
                    buf += chunk
                head, _, rest = buf.partition(b"\r\n\r\n")
                length = 0
                for line in head.split(b"\r\n")[1:]:
                    name, _, value = line.partition(b":")
                    if name.strip().lower() == b"content-length":
                        length = int(value.strip())
                while len(rest) < length:  # drain the request body so closing never resets the client
                    chunk = tls.recv(4096)
                    if not chunk:
                        return
                    rest += chunk
                self.requests += 1
                self._respond(tls)
            finally:
                try:
                    tls.close()
                except OSError:
                    pass
        except (OSError, ssl.SSLError):
            pass
        finally:
            try:
                raw.close()
            except OSError:
                pass

    def _respond(self, tls: ssl.SSLSocket) -> None:
        m = self.mode
        if m == "ok":
            tls.sendall(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n"
                        % len(self.body) + self.body)
        elif m == "redirect":
            tls.sendall(b"HTTP/1.1 302 Found\r\nLocation: https://elsewhere.test/\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
        elif m == "oversize_declared":
            tls.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 100000\r\nConnection: close\r\n\r\n" + b"x" * 100000)
        elif m == "oversize_chunked":
            tls.sendall(b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n")
            for _ in range(40):
                tls.sendall(b"1000\r\n" + b"y" * 4096 + b"\r\n")
            tls.sendall(b"0\r\n\r\n")
        elif m == "slow_headers":
            head = b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nX-Pad: " + b"p" * 200 + b"\r\n"
            for i in range(len(head)):
                tls.sendall(head[i:i + 1])
                if not self._sleep(self.interval_s):
                    return
        elif m == "drip_body":
            tls.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 2000\r\nConnection: close\r\n\r\n")
            for _ in range(2000):
                tls.sendall(b"z")
                if not self._sleep(self.interval_s):
                    return
        elif m == "hang_after_request":
            self._sleep(self.hold_s)
        elif m == "late_response":
            if self._sleep(self.hold_s):
                tls.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\n{}")
        else:
            raise ValueError("unknown mode")


class BacklogBlackhole:
    """A listener whose accept queue is full and never drained, so a new TCP connect stalls in SYN."""

    def __init__(self) -> None:
        self._lsock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._lsock.bind(("127.0.0.1", 0))
        self._lsock.listen(0)
        self.port = self._lsock.getsockname()[1]
        self._fillers = []
        for _ in range(8):  # more than enough to fill a minimal backlog
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.setblocking(False)
            try:
                s.connect(("127.0.0.1", self.port))
            except (BlockingIOError, OSError):
                pass
            self._fillers.append(s)
        time.sleep(0.2)

    def close(self) -> None:
        for s in self._fillers:
            s.close()
        self._lsock.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
