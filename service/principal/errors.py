"""Fixed, safe failure bodies: the frozen `Post30SafeError.v1` of POST30-READ-1
([[Post_PR30_First_Readonly_Web_Slice_ADR]]): exactly {schema: "post30.error.v1", code, message, request_ref}.

* `code` is one of the eight frozen codes; `message` is the fixed safe literal of that code (the frozen
  pairing; any other combination is refused here, before a body can exist);
* `request_ref` is 22 base64url characters (16 random bytes), fresh per response, an opaque non-object
  correlation value that is never logged, stored or derived from request data;
* no SQLSTATE, role, LOGIN, subject, token, trace or denial reason ever appears in a body (U03 r7 §5 "Safe
  failure"). The status codes are the frozen POST30-READ-1 mapping (APP-06 ACCEPT-DESIGN)."""
from __future__ import annotations

import re
import secrets

SCHEMA = "post30.error.v1"
# Frozen code → fixed message, in the frozen order.
MESSAGES = {
    "authentication_required": "Authentication required",
    "unavailable": "Unavailable",
    "invalid_request": "Invalid request",
    "request_too_large": "Request too large",
    "unsupported_media_type": "Unsupported media type",
    "unsupported_version": "Unsupported version",
    "temporarily_unavailable": "Temporarily unavailable",
    "rate_limited": "Rate limited",
}
SAFE_CODES = frozenset(MESSAGES)
# Frozen POST30-READ-1 status mapping (401 / 404 / 400 / 413 / 415 / 406 / 503 / 429).
STATUS = {
    "authentication_required": 401,
    "unavailable": 404,
    "invalid_request": 400,
    "request_too_large": 413,
    "unsupported_media_type": 415,
    "unsupported_version": 406,
    "temporarily_unavailable": 503,
    "rate_limited": 429,
}
REQUEST_REF = re.compile(r"[A-Za-z0-9_-]{22}")
FIELDS = ("schema", "code", "message", "request_ref")
MAX_ERROR_BYTES = 512  # POST30-READ-BUDGET-1: error JSON at most 512 bytes


def new_request_ref() -> str:
    ref = secrets.token_urlsafe(16)  # 16 random bytes → exactly 22 base64url characters, no padding
    if not REQUEST_REF.fullmatch(ref):
        raise RuntimeError("request_ref grammar")
    return ref


def error_body(code: str, request_ref: str | None = None) -> dict:
    """The one constructor of a public error body. Refuses an unknown code or a malformed request_ref."""
    if code not in SAFE_CODES:
        raise ValueError("unknown safe error code")
    ref = new_request_ref() if request_ref is None else request_ref
    if not isinstance(ref, str) or not REQUEST_REF.fullmatch(ref):
        raise ValueError("request_ref grammar")
    return {"schema": SCHEMA, "code": code, "message": MESSAGES[code], "request_ref": ref}


def is_valid_error_body(obj) -> bool:
    """Closed-schema check of a decoded body (used by the tests as the oracle, and by nothing at run time)."""
    return (isinstance(obj, dict) and tuple(sorted(obj)) == tuple(sorted(FIELDS)) and obj.get("schema") == SCHEMA
            and obj.get("code") in SAFE_CODES and obj.get("message") == MESSAGES.get(obj.get("code"))
            and isinstance(obj.get("request_ref"), str) and REQUEST_REF.fullmatch(obj["request_ref"]) is not None)


class SafeError(Exception):
    """Raised with one fixed code; `str()` is the code only."""

    def __init__(self, code: str) -> None:
        if code not in SAFE_CODES:
            raise ValueError("unknown safe error code")
        super().__init__(code)
        self.code = code

    @property
    def status(self) -> int:
        return STATUS[self.code]

    def public_body(self, request_ref: str | None = None) -> dict:
        return error_body(self.code, request_ref)
