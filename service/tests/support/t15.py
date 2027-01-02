"""U03-T15 (S5): error and log inspection after every negative test.

Contract (U03 r7, U03-T15): no SQLSTATE, role, LOGIN, subject, token, cookie, code or credential in any response
or log. `Capture` collects everything the code under test emits while one negative test runs: every record that
reaches the root logger (all levels, propagated library loggers included), and Python-level writes to stdout and
stderr. `scan` returns the forbidden matches. The fixed patterns below are independent of any one test; a test
adds the exact values it used (its LOGIN, secrets, subject, cookies) as literal needles.

Scope (stated): the service-side streams of the process under test. The PostgreSQL server log is the database
operator's custody (it names roles on authentication failure by PostgreSQL design) and is outside this check."""
from __future__ import annotations

import contextlib
import io
import logging
import re

PATTERNS = {
    "login": re.compile(r"dpta_[a-z2-7]{20}"),
    "group_role": re.compile(r"dpt_catalogue_reader"),
    "subject": re.compile(r"synthetic-[A-Za-z0-9-]+"),
    "sqlstate_word": re.compile(r"SQLSTATE|sqlstate"),
    "sqlstate_code": re.compile(r"\b(28P01|28000|42501|57P01|57014|08006|08001|08004|40001|55P03|42P01|3D000|"
                                r"53300|XX000|25P02)\b"),
    "scram": re.compile(r"SCRAM-SHA-256\$"),
    "password_word": re.compile(r"password", re.I),
    "cookie": re.compile(r"__Host-dpt-"),
    "token43": re.compile(r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{43}(?![A-Za-z0-9_-])"),
    "traceback": re.compile(r"Traceback \(most recent call last\)"),
}


def scan(text: str, needles=()) -> list:
    hits = [name for name, rx in PATTERNS.items() if rx.search(text)]
    hits += [f"literal:{i}" for i, n in enumerate(needles) if n and n in text]
    return hits


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__(logging.DEBUG)
        self.lines: list = []

    def emit(self, record: logging.LogRecord) -> None:
        try:
            msg = record.getMessage()
        except Exception:  # noqa: BLE001
            msg = str(record.msg)
        exc = logging.Formatter().formatException(record.exc_info) if record.exc_info else ""
        self.lines.append(f"{record.name}:{record.levelname}:{msg}{exc}")


FRAMEWORK = ("uvicorn", "uvicorn.error", "uvicorn.access", "fastapi", "psycopg", "authlib", "urllib3", "asyncio")


@contextlib.contextmanager
def capture():
    """Yields a dict whose 'text' is filled when the block exits. The production logging configuration that
    `main()` applies (`configure_framework_logging`) is in force inside the block and restored afterwards, so the
    capture is what the service process would emit."""
    from service.principal.audit import configure_framework_logging
    out: dict = {"text": ""}
    saved = {n: (lg.handlers[:], lg.filters[:], lg.propagate, lg.level, lg.disabled)
             for n, lg in ((n, logging.getLogger(n)) for n in FRAMEWORK)}
    configure_framework_logging()
    handler = _ListHandler()
    root = logging.getLogger()
    old_level = root.level
    root.addHandler(handler)
    root.setLevel(logging.DEBUG)
    so, se = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
            yield out
    finally:
        root.removeHandler(handler)
        root.setLevel(old_level)
        for n, (h, f, prop, lvl, dis) in saved.items():
            lg = logging.getLogger(n)
            lg.handlers[:], lg.filters[:], lg.propagate, lg.disabled = h, f, prop, dis
            lg.setLevel(lvl)
        out["log"] = handler.lines
        out["stdout"], out["stderr"] = so.getvalue(), se.getvalue()
        out["text"] = "\n".join(handler.lines) + "\n" + out["stdout"] + "\n" + out["stderr"]
