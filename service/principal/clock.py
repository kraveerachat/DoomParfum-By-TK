"""Monotonic clocks. All contract times are integer milliseconds on a monotonic clock.

`MonotonicClock` is the runtime clock; `ManualClock` is the controllable clock that the deterministic
tests (U03-T30 to T32, T47) drive. Neither reads wall time.
"""
from __future__ import annotations

import time


class MonotonicClock:
    def now_ms(self) -> int:
        return time.monotonic_ns() // 1_000_000


class ManualClock:
    def __init__(self, start_ms: int = 1_000_000) -> None:
        self._now = start_ms

    def now_ms(self) -> int:
        return self._now

    def advance(self, ms: int) -> None:
        if ms < 0:
            raise ValueError("a monotonic clock never goes backwards")
        self._now += ms

    def set(self, ms: int) -> None:
        if ms < self._now:
            raise ValueError("a monotonic clock never goes backwards")
        self._now = ms
