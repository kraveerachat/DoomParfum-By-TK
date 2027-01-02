"""Minimal PostgreSQL wire client for IV-1 (U03-T45): it can stop *inside* authentication, which libpq
cannot. TLS (SSLRequest, verify-full against the throw-away CA) and SCRAM-SHA-256 without channel
binding. Test support only; never shipped in the runtime image."""
from __future__ import annotations

import base64
import hashlib
import hmac
import os
import socket
import ssl
import struct


class WireError(Exception):
    def __init__(self, fields: dict) -> None:
        super().__init__(fields.get("C", "?") + " " + fields.get("M", ""))
        self.sqlstate = fields.get("C")
        self.message = fields.get("M", "")


def _msg(tag: bytes, payload: bytes) -> bytes:
    return tag + struct.pack("!I", len(payload) + 4) + payload


class Wire:
    def __init__(self, addr: str, port: int, server_name: str, ca_file: str, timeout: float = 30.0) -> None:
        raw = socket.create_connection((addr, port), timeout=timeout)
        raw.sendall(struct.pack("!II", 8, 80877103))  # SSLRequest
        if raw.recv(1) != b"S":
            raw.close()
            raise OSError("server refused TLS")
        ctx = ssl.create_default_context(cafile=ca_file)
        self.sock = ctx.wrap_socket(raw, server_hostname=server_name)
        self.sock.settimeout(timeout)
        self.pid = None

    def _read(self):
        hdr = self._exact(5)
        tag, ln = hdr[:1], struct.unpack("!I", hdr[1:])[0]
        return tag, self._exact(ln - 4)

    def _exact(self, n: int) -> bytes:
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionResetError("server closed the connection")
            buf += chunk
        return buf

    @staticmethod
    def _error(payload: bytes) -> WireError:
        fields = {}
        for part in payload.split(b"\x00"):
            if part:
                fields[chr(part[0])] = part[1:].decode("utf-8", "replace")
        return WireError(fields)

    def start(self, user: str, database: str) -> None:
        """Send the startup packet and stop at AuthenticationSASL (authentication now in progress)."""
        params = b"user\x00" + user.encode() + b"\x00database\x00" + database.encode() + b"\x00\x00"
        body = struct.pack("!I", 196608) + params
        self.sock.sendall(struct.pack("!I", len(body) + 4) + body)
        tag, payload = self._read()
        if tag == b"E":
            raise self._error(payload)
        if tag != b"R" or struct.unpack("!I", payload[:4])[0] != 10 or b"SCRAM-SHA-256" not in payload:
            raise OSError("unexpected authentication request")

    def finish(self, password: str) -> None:
        """Complete SCRAM-SHA-256. Raises WireError (for example 28000/28P01) or returns after ReadyForQuery."""
        nonce = base64.b64encode(os.urandom(18)).decode()
        first_bare = f"n=,r={nonce}"
        msg = b"n,," + first_bare.encode()
        self.sock.sendall(_msg(b"p", b"SCRAM-SHA-256\x00" + struct.pack("!I", len(msg)) + msg))
        tag, payload = self._read()
        if tag == b"E":
            raise self._error(payload)
        server_first = payload[4:].decode()
        attrs = dict(kv.split("=", 1) for kv in server_first.split(","))
        salted = hashlib.pbkdf2_hmac("sha256", password.encode(), base64.b64decode(attrs["s"]), int(attrs["i"]))
        client_key = hmac.new(salted, b"Client Key", "sha256").digest()
        stored = hashlib.sha256(client_key).digest()
        final_wo_proof = f"c=biws,r={attrs['r']}"
        auth_msg = f"{first_bare},{server_first},{final_wo_proof}".encode()
        sig = hmac.new(stored, auth_msg, "sha256").digest()
        proof = base64.b64encode(bytes(a ^ b for a, b in zip(client_key, sig))).decode()
        self.sock.sendall(_msg(b"p", f"{final_wo_proof},p={proof}".encode()))
        while True:
            tag, payload = self._read()
            if tag == b"E":
                raise self._error(payload)
            if tag == b"K":
                self.pid = struct.unpack("!I", payload[:4])[0]
            if tag == b"Z":
                return

    def query_one(self, text: str):
        self.sock.sendall(_msg(b"Q", text.encode() + b"\x00"))
        value = None
        while True:
            tag, payload = self._read()
            if tag == b"E":
                err = self._error(payload)
                self._drain_to_ready()
                raise err
            if tag == b"D":
                ln = struct.unpack("!i", payload[2:6])[0]
                value = None if ln < 0 else payload[6:6 + ln].decode()
            if tag == b"Z":
                return value

    def _drain_to_ready(self) -> None:
        while self._read()[0] != b"Z":
            pass

    def wait_closed(self) -> bytes:
        """Block until the server ends the connection; return the error SQLSTATE if one was sent."""
        try:
            tag, payload = self._read()
            return (self._error(payload).sqlstate or "").encode() if tag == b"E" else tag
        except (ConnectionResetError, ssl.SSLError, OSError):
            return b"closed"

    def close(self) -> None:
        try:
            self.sock.close()
        except OSError:
            pass


def scram_verifier(password: str, iterations: int = 4096) -> str:
    """The SCRAM-SHA-256 verifier the operator's tooling sends instead of a cleartext password."""
    salt = os.urandom(16)
    salted = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    stored = hashlib.sha256(hmac.new(salted, b"Client Key", "sha256").digest()).digest()
    server = hmac.new(salted, b"Server Key", "sha256").digest()
    b64 = lambda b: base64.b64encode(b).decode()  # noqa: E731
    return f"SCRAM-SHA-256${iterations}:{b64(salt)}${b64(stored)}:{b64(server)}"
