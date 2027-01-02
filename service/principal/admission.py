"""Admission and rate limits (U03 r7 §6A AD-1 to AD-11; §14 E1 to E3).

Every check-and-record is one synchronous call on the event-loop thread (AD-7); no counter is ever
updated from a worker thread. Every rate is a rolling 60-second window on the monotonic clock: an event
counts while now − t < 60000 ms (AD-2), kept as a bounded timestamp log trimmed on every check (AD-8).
Four separate limits (AD-11): live-transaction capacity, start rate, failed-attempt budget, per-session
read rate (with in-flight limits). Nothing is queued; exhaustion refuses before any record or connection
(AD-10). Everything resets on restart (AD-9).
"""
from __future__ import annotations

import collections

from service.principal.errors import SafeError

WINDOW_MS = 60_000
START_RATE = 10          # AD-3
FAILED_BUDGET = 5        # AD-4 (frozen ≤ 5 per rolling 60 s)
LIVE_TRANSACTIONS = 4    # AD-5 / AD-11 (1)
READ_RATE = 30           # AD-6
READ_INFLIGHT_SESSION = 2
READ_INFLIGHT_GLOBAL = 8


class RollingLog:
    def __init__(self, limit: int) -> None:
        self.limit = limit
        self._ts: collections.deque = collections.deque()

    def trim(self, now: int) -> None:
        while self._ts and not (now - self._ts[0] < WINDOW_MS):
            self._ts.popleft()

    def count(self, now: int) -> int:
        self.trim(now)
        return len(self._ts)

    def add(self, now: int) -> None:
        self._ts.append(now)
        if len(self._ts) > self.limit:  # never exceeds its bound (AD-8)
            raise AssertionError("rolling log bound violated")


class _CallbackSlot:
    """One admitted callback's reservation; converted or released exactly once (AD-4 (i) to (iii))."""

    __slots__ = ("_owner", "_done")

    def __init__(self, owner: "AuthAdmission") -> None:
        self._owner = owner
        self._done = False

    def release_success(self) -> None:
        if not self._done:
            self._done = True
            self._owner._outstanding -= 1

    def convert_failure(self, now: int) -> None:
        if not self._done:
            self._done = True
            self._owner._outstanding -= 1
            self._owner._failures.add(now)

    @property
    def done(self) -> bool:
        return self._done


class AuthAdmission:
    """One global, subject-independent key for the loopback single-owner pilot (AD-1)."""

    def __init__(self, clock) -> None:
        self._clock = clock
        self._starts = RollingLog(START_RATE)
        self._failures = RollingLog(FAILED_BUDGET)
        self._outstanding = 0
        self.refused_callbacks = 0  # sanitized counter only (AD-4)

    @property
    def failures(self) -> int:
        return self._failures.count(self._clock.now_ms())

    @property
    def outstanding(self) -> int:
        return self._outstanding

    def admit_start(self, live_transactions: int) -> None:
        """A start must pass (1) live capacity, (2) start rate and (3) the failed-attempt budget."""
        now = self._clock.now_ms()
        if live_transactions >= LIVE_TRANSACTIONS:
            raise SafeError("rate_limited")
        if self._starts.count(now) >= START_RATE:
            raise SafeError("rate_limited")
        if self._failures.count(now) + self._outstanding >= FAILED_BUDGET:
            raise SafeError("rate_limited")
        self._starts.add(now)

    def admit_callback(self) -> _CallbackSlot | None:
        """F + O < 5 in one step, O incremented in the same step; refused → None (no work, not logged)."""
        now = self._clock.now_ms()
        if self._failures.count(now) + self._outstanding >= FAILED_BUDGET:
            self.refused_callbacks += 1
            return None
        self._outstanding += 1
        return _CallbackSlot(self)


class ReadAdmission:
    def __init__(self, clock) -> None:
        self._clock = clock
        self._inflight_global = 0
        self._inflight: dict = collections.defaultdict(int)
        self._rates: dict = {}

    def admit(self, session_key) -> None:
        now = self._clock.now_ms()
        if self._inflight_global >= READ_INFLIGHT_GLOBAL or self._inflight[session_key] >= READ_INFLIGHT_SESSION:
            raise SafeError("temporarily_unavailable")
        log = self._rates.setdefault(session_key, RollingLog(READ_RATE))
        if log.count(now) >= READ_RATE:
            raise SafeError("rate_limited")
        log.add(now)
        self._inflight_global += 1
        self._inflight[session_key] += 1

    def release(self, session_key) -> None:
        if self._inflight[session_key] <= 0:
            raise AssertionError("in-flight release without admission")
        self._inflight[session_key] -= 1
        self._inflight_global -= 1
        if self._inflight[session_key] == 0:
            del self._inflight[session_key]

    def forget_session(self, session_key) -> None:
        self._rates.pop(session_key, None)  # per-session logs removed with the session (AD-8)

    def inflight(self, session_key=None) -> int:
        return self._inflight_global if session_key is None else self._inflight.get(session_key, 0)
