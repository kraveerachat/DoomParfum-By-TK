"""Shared strict JSON parser (U03 r7 §6 table row "Strict parser"; U03-T14; P30-SEC-13).

Order: raw byte cap → strict UTF-8 decode (invalid UTF-8 and encoded surrogates refused) → bounded
pre-scan of nesting depth and node count, *before* any parse (so deep input never reaches the
recursive decoder) → parse with duplicate-key and non-finite rejection → string scan (NUL and lone
surrogates from escapes refused) → exact node count. Every failure is one fixed error; the input is
never echoed.
"""
from __future__ import annotations

import datetime
import json
import math
import re

MAX_DEPTH = 8
MAX_NODES = 8192


class StrictJSONError(Exception):
    code = "invalid_request"

    def __init__(self) -> None:
        super().__init__("invalid_request")


def _prescan(text: str) -> None:
    depth = 0
    estimate = 1
    in_str = False
    esc = False
    for ch in text:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "[{":
            depth += 1
            estimate += 1
            if depth > MAX_DEPTH:
                raise StrictJSONError()
        elif ch in "]}":
            depth -= 1
            if depth < 0:
                raise StrictJSONError()
        elif ch == ",":
            estimate += 1
        if estimate > MAX_NODES * 2:  # conservative upper bound; exact count enforced after parse
            raise StrictJSONError()


def _reject_constant(_name: str):
    raise StrictJSONError()  # NaN, Infinity, -Infinity


def _finite_float(s: str) -> float:
    value = float(s)
    if not math.isfinite(value):  # e.g. 1e999
        raise StrictJSONError()
    return value


def _no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise StrictJSONError()
        out[key] = value
    return out


def _bad_string(s: str) -> bool:
    return any(c == "\x00" or "\ud800" <= c <= "\udfff" for c in s)


def _walk(value, depth: int, counter: list) -> None:
    counter[0] += 1
    if counter[0] > MAX_NODES or depth > MAX_DEPTH:
        raise StrictJSONError()
    if isinstance(value, str):
        if _bad_string(value):
            raise StrictJSONError()
    elif isinstance(value, dict):
        for k, v in value.items():
            if _bad_string(k):
                raise StrictJSONError()
            _walk(v, depth + 1, counter)
    elif isinstance(value, list):
        for v in value:
            _walk(v, depth + 1, counter)


def parse_strict(raw: bytes, *, max_bytes: int):
    if not isinstance(raw, (bytes, bytearray)) or len(raw) > max_bytes:
        raise StrictJSONError()
    try:
        text = bytes(raw).decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        raise StrictJSONError() from None
    if "\x00" in text:
        raise StrictJSONError()
    _prescan(text)
    try:
        value = json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant,
                           parse_float=_finite_float)
    except StrictJSONError:
        raise
    except (ValueError, RecursionError, TypeError):
        raise StrictJSONError() from None
    _walk(value, 0, [0])
    return value


def check_closed(obj, spec: dict) -> dict:
    """Exact closed key set and exact types: bool is never an int, no numeric strings, no coercion."""
    if type(obj) is not dict or set(obj) != set(spec):
        raise StrictJSONError()
    for key, typ in spec.items():
        if type(obj[key]) is not typ:
            raise StrictJSONError()
    return obj


_TS = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


def parse_timestamp(value) -> datetime.datetime:
    """Exact `YYYY-MM-DDTHH:MM:SSZ` grammar (no fractions, no offsets, no lowercase)."""
    if type(value) is not str or not _TS.fullmatch(value):
        raise StrictJSONError()
    try:
        return datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        raise StrictJSONError() from None
