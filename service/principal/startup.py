"""Start-up guards (U03-T21, T22, T23, T26). Each refuses start-up with a fixed message; none prints values."""
from __future__ import annotations

import importlib.metadata
import importlib.util
import os
import sys

from service.config import LIBPQ_VERSION_FLOOR

LOCK_PATH = "/tmp/dpt-service.lock"


class StartupRefused(SystemExit):
    def __init__(self, reason: str) -> None:
        super().__init__(f"startup refused: {reason}")
        self.reason = reason


def check_platform() -> None:
    """U03-T22 (direction W1): the supported runtime is the Linux container only."""
    if sys.platform != "linux":
        raise StartupRefused("native non-Linux start-up is not supported; run the Linux container (W1)")


def check_libpq() -> None:
    """U03-T23 (ADR r4 §4.2 L2): pure-Python psycopg over system libpq >= 17."""
    if os.environ.get("PSYCOPG_IMPL") != "python":
        raise StartupRefused("PSYCOPG_IMPL must be 'python'")
    import psycopg  # noqa: PLC0415 - imported only after the environment check
    if psycopg.pq.__impl__ != "python":
        raise StartupRefused("psycopg implementation is not the pure-Python one")
    if psycopg.pq.version() < LIBPQ_VERSION_FLOOR:
        raise StartupRefused("libpq is older than 17")


def check_telemetry() -> None:
    """U03-T21 (ADR r4 §4.3): opentelemetry-api exactly 1.45.2, no SDK, no auto-configuration."""
    if os.environ.get("FASTAPI_OTEL_AUTO_CONFIGURE") is not None:
        raise StartupRefused("FASTAPI_OTEL_AUTO_CONFIGURE is set")
    if any(k.startswith("OTEL_") for k in os.environ):
        raise StartupRefused("an OTEL_* variable is set")
    if importlib.util.find_spec("opentelemetry.sdk") is not None:
        raise StartupRefused("the OpenTelemetry SDK is importable")
    if importlib.metadata.version("opentelemetry-api") != "1.45.2":
        raise StartupRefused("opentelemetry-api is not exactly 1.45.2")


AUTHLIB_VERSION = "1.9.11"
# The exact import closure of `authlib.oauth2.rfc7636` in Authlib 1.9.11 (observed in the runtime image,
# IMP-APP-01 S2). Loading it does not load authlib.jose, authlib.oidc, authlib.integrations, the RFC 7591 /
# 7592 registration modules or OAuth 1: the code paths of the four 2026-12-02 advisories stay unloaded.
AUTHLIB_ALLOWED = frozenset({
    "authlib", "authlib.common", "authlib.common.encoding", "authlib.common.errors", "authlib.common.security",
    "authlib.common.urls", "authlib.consts", "authlib.deprecate", "authlib.oauth2", "authlib.oauth2.auth",
    "authlib.oauth2.base", "authlib.oauth2.client", "authlib.oauth2.rfc6749",
    "authlib.oauth2.rfc6749.authenticate_client", "authlib.oauth2.rfc6749.authorization_server",
    "authlib.oauth2.rfc6749.endpoint", "authlib.oauth2.rfc6749.errors", "authlib.oauth2.rfc6749.grants",
    "authlib.oauth2.rfc6749.grants.authorization_code", "authlib.oauth2.rfc6749.grants.base",
    "authlib.oauth2.rfc6749.grants.client_credentials", "authlib.oauth2.rfc6749.grants.implicit",
    "authlib.oauth2.rfc6749.grants.refresh_token", "authlib.oauth2.rfc6749.grants.resource_owner_password_credentials",
    "authlib.oauth2.rfc6749.hooks", "authlib.oauth2.rfc6749.models", "authlib.oauth2.rfc6749.parameters",
    "authlib.oauth2.rfc6749.requests", "authlib.oauth2.rfc6749.resource_protector",
    "authlib.oauth2.rfc6749.token_endpoint", "authlib.oauth2.rfc6749.util", "authlib.oauth2.rfc6749.wrappers",
    "authlib.oauth2.rfc6750", "authlib.oauth2.rfc6750.errors", "authlib.oauth2.rfc6750.parameters",
    "authlib.oauth2.rfc6750.token", "authlib.oauth2.rfc6750.validator", "authlib.oauth2.rfc7009",
    "authlib.oauth2.rfc7009.parameters", "authlib.oauth2.rfc7009.revocation", "authlib.oauth2.rfc7636",
    "authlib.oauth2.rfc7636.challenge"})


def authlib_extra_modules() -> set:
    return {m for m in sys.modules if (m == "authlib" or m.startswith("authlib.")) and m not in AUTHLIB_ALLOWED}


def check_authlib() -> None:
    """S2 direction D1 (replaces the S1 "never import Authlib" guard): Authlib exactly 1.9.11, used only for
    the RFC 7636 S256 primitive; any other loaded Authlib module refuses start-up."""
    if importlib.metadata.version("authlib") != AUTHLIB_VERSION:
        raise StartupRefused("authlib is not exactly 1.9.11")
    from authlib.oauth2.rfc7636 import create_s256_code_challenge  # noqa: PLC0415,F401
    if authlib_extra_modules():
        raise StartupRefused("an Authlib module outside the PKCE primitive is loaded")


_lock_fd = None


def acquire_single_instance_lock(path: str = LOCK_PATH) -> None:
    """U03-T26: one process only; a second process in the same container is refused."""
    global _lock_fd
    import fcntl  # noqa: PLC0415 - Linux only (check_platform runs first)
    fd = os.open(path, os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        raise StartupRefused("another service process holds the single-instance lock") from None
    _lock_fd = fd


def check_workers(workers: int) -> None:
    if workers != 1 or os.environ.get("WEB_CONCURRENCY", "1") != "1":
        raise StartupRefused("exactly one worker is permitted (single authority)")


def run_all(workers: int = 1) -> None:
    check_platform()
    check_workers(workers)
    check_telemetry()
    check_libpq()
    check_authlib()
    acquire_single_instance_lock()
