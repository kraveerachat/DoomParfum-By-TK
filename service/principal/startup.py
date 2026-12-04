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


def check_forbidden_modules() -> None:
    """B-2 usage restriction: service code never imports Authlib (four 2026-12-02 advisories in 1.9.10)."""
    if "authlib" in sys.modules:
        raise StartupRefused("authlib must not be imported by the service (B-2 condition)")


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
    check_forbidden_modules()
    acquire_single_instance_lock()
