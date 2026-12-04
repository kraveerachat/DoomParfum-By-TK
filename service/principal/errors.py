"""Fixed, safe failure codes (`Post30SafeError.v1`). No SQLSTATE, role, LOGIN, subject, token or trace
ever appears in a code or in its public body (U03 r7 §5 "Safe failure")."""
from __future__ import annotations

SAFE_CODES = frozenset({
    "authentication_required",
    "temporarily_unavailable",
    "rate_limited",
    "invalid_request",
    "unavailable",
})


class SafeError(Exception):
    """Raised with one fixed code; `str()` is the code only."""

    def __init__(self, code: str) -> None:
        if code not in SAFE_CODES:
            raise ValueError("unknown safe error code")
        super().__init__(code)
        self.code = code

    def public_body(self) -> dict:
        return {"schema": "Post30SafeError.v1", "code": self.code}
