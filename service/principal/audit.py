"""Audit custody and diagnostics (U03 r7 §5D AU-1 to AU-5, DG-1 to DG-4; U03-T16, T39).

Audit records live only in a bounded in-memory ring (≤ 10000 records of ≤ 512 bytes) with the principal
plan's safe fields; they are never written to any stream. Diagnostics are a separate sanitized stream of
lifecycle events and aggregate counters only, rate-limited, never per-request values.
"""
from __future__ import annotations

import collections
import json
import logging
import sys
import time

RING_CAPACITY = 10_000
RECORD_MAX_BYTES = 512
SAFE_FIELDS = ("correlation", "actor_ref", "operation", "gate_result", "policy_version", "ts")
OPERATIONS = frozenset({"admit", "authorize", "reserve", "emit_start", "emit_body", "revoke", "cancel",
                        "confirm", "issue", "verify", "end", "connection_admission"})
POLICY_VERSION = "u03-r7"


class AuditRing:
    def __init__(self, capacity: int = RING_CAPACITY) -> None:
        self._ring: collections.deque = collections.deque(maxlen=capacity)
        self.capacity = capacity
        self.overflow = 0

    def record(self, *, correlation: str, actor_ref: str, operation: str, gate_result: str) -> None:
        if operation not in OPERATIONS:
            raise ValueError("unknown audit operation")
        rec = {"correlation": correlation, "actor_ref": actor_ref, "operation": operation,
               "gate_result": gate_result, "policy_version": POLICY_VERSION, "ts": int(time.time())}
        encoded = json.dumps(rec, separators=(",", ":")).encode()
        if len(encoded) > RECORD_MAX_BYTES:
            raise ValueError("audit record exceeds its bound")
        if len(self._ring) == self.capacity:
            self.overflow += 1  # AU-2: oldest overwritten
        self._ring.append(encoded)

    # AU-4: in-process test interface only; no endpoint, no file
    def snapshot_for_tests(self) -> list:
        return [json.loads(r) for r in self._ring]

    def __len__(self) -> int:
        return len(self._ring)


# ---- diagnostics (DG-1 to DG-3) -------------------------------------------------------------------
DIAG_EVENTS = frozenset({"start", "stop", "config_valid", "config_invalid", "startup_refused", "health",
                         "counters"})


class _DGFilter(logging.Filter):
    """Framework loggers pass only through this filter: no tracebacks, no per-request records."""

    def filter(self, record: logging.LogRecord) -> bool:
        return getattr(record, "dpt_diag", False) is True


def configure_framework_logging() -> None:
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access", "fastapi", "psycopg", "authlib", "urllib3",
                 "asyncio"):
        lg = logging.getLogger(name)
        lg.handlers[:] = []
        lg.addFilter(_DGFilter())
        lg.propagate = False
        lg.setLevel(logging.CRITICAL + 1)
    logging.getLogger("uvicorn.access").disabled = True


class Diagnostics:
    def __init__(self, stream=None, counter_interval_s: float = 60.0) -> None:
        self._stream = stream or sys.stderr
        self._interval = counter_interval_s
        self._last_counters = 0.0

    def event(self, name: str, outcome: str = "") -> None:
        if name not in DIAG_EVENTS:
            raise ValueError("unknown diagnostic event")
        if outcome and outcome not in ("ok", "refused", "failed"):
            raise ValueError("outcome is a fixed word, never a value")
        self._stream.write(json.dumps({"diag": name, "outcome": outcome}) + "\n")
        self._stream.flush()

    def counters(self, **aggregate: int) -> bool:
        now = time.monotonic()
        if now - self._last_counters < self._interval:  # DG-2: at most every 60 s
            return False
        if any(type(v) is not int for v in aggregate.values()):
            raise ValueError("aggregate counters are integers only")
        self._last_counters = now
        self._stream.write(json.dumps({"diag": "counters", **aggregate}) + "\n")
        self._stream.flush()
        return True
