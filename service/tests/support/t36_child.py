"""U03-T36 (S5): one real service process for the process-restart test (test_db_s5_restart.py).

    python -B -m service.tests.support.t36_child <spec.json> <report.json>

It builds the production runtime object (`service.app.Runtime`, the one `main()` uses) from the read-only mount
named in the spec, runs bootstrap verification (with the start-up G1 self-check) and one admission per binding,
writes its report atomically, and then stays alive until it is killed. With ``hold`` in the spec it first
starts a statement that keeps its backend busy, and records that backend before the report is written.

The report goes to a file, never to stdout or stderr: those streams carry only what the service itself emits
and are inspected by the parent (U03-T15). The HTTP layer of `main()` is not part of this process; its
start-up in the runtime image is exercised by U03-T39."""
from __future__ import annotations

import asyncio
import json
import os
import sys

from service.app import Runtime
from service.config import ServiceConfig
from service.principal.audit import Diagnostics, configure_framework_logging
from service.tests.support.dbharness import Cluster


async def _run(spec: dict, report: str) -> None:
    cfg = ServiceConfig(database=Cluster().db_config(), activation_dir=spec["root"], listen_host="127.0.0.1",
                        listen_port=8080, logins=tuple(spec["logins"]))
    approved = set(spec["approved"])
    diag = Diagnostics()                   # stderr, exactly as main() constructs it
    rt = Runtime(cfg, approved=lambda: approved, diag=diag)
    booted = await rt.verify_all()
    out = {"pid": os.getpid(), "logins": {}}
    held = None
    for login, m in rt.managers.items():
        entry = {"state": m.state, "reason": m.disabled_reason, "promoted": booted.get(login),
                 "admissible": False, "outcome": None, "backend_pid": None}

        async def op(conn):
            cur = await conn.execute("SELECT session_user::text, pg_backend_pid()")
            return await cur.fetchone()
        try:
            who, pid = await rt.broker.run(m.verified, op, timeout_ms=3000)
            entry.update(admissible=who == login, outcome="admitted", backend_pid=pid)
        except Exception as exc:  # noqa: BLE001 - the class name is the recorded outcome (no message content)
            entry["outcome"] = type(exc).__name__
        if spec.get("hold") and entry["admissible"]:
            started = asyncio.Event()
            box: dict = {}

            async def busy(conn):
                cur = await conn.execute("SELECT pg_backend_pid()")
                box["pid"] = (await cur.fetchone())[0]
                started.set()
                await conn.execute(f"SELECT pg_sleep({float(spec['hold'])})")
                return "done"
            held = asyncio.ensure_future(rt.broker.run(m.verified, busy, timeout_ms=60_000))
            await asyncio.wait_for(started.wait(), 10)
            entry["held_backend_pid"] = box["pid"]
        out["logins"][login] = entry
    tmp = report + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    os.replace(tmp, report)
    await asyncio.Event().wait()           # serve until killed
    del held


def main() -> None:
    configure_framework_logging()          # as main() does before building the runtime
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    asyncio.run(_run(spec, sys.argv[2]))


if __name__ == "__main__":
    main()
