"""U03-T36 (S5): one real service process for the process-restart test (test_db_s5_restart.py).

    python -B -m service.tests.support.t36_child <spec.json> <report.json>

It builds the production runtime object (`service.app.Runtime`, the one `main()` uses) from the read-only mount
named in the spec, runs bootstrap verification (with the start-up G1 self-check) and one admission per binding,
writes its report atomically, and then stays alive until it is killed. With ``hold`` in the spec it first
starts a statement that keeps its backend busy, and records that backend before the report is written.

S7 (S6 split review, T36 "kill and restart a real process at each independently controlled R2 session-revocation,
R3 cancellation and R4 connection-close/discard boundary"): with ``lease_for`` the child issues a session for that
LOGIN, admits and authorizes a lease and runs a held statement under it (as the runtime tests do), and installs the
production reload trigger (SIGHUP -> `Runtime.reload()`, as `main()` does). With ``pause`` = R2, R3 or R4 one hook,
armed only by that reload and only for that lease, freezes the whole process right after the step completes:
R2 after the single-step revocation and before the cancellation dispatch (`Authority._dispatch_revoked`), R3 after
`Broker.cancel` returned (cancel_safe acknowledged or not) and before the close/discard, R4 after `Broker.discard`
returned. It first writes the observed state to ``<report>.pause`` (never to stdout/stderr), then blocks the
process (time.sleep) so the parent's SIGKILL lands exactly at that boundary. Test-support code only.

The report goes to a file, never to stdout or stderr: those streams carry only what the service itself emits
and are inspected by the parent (U03-T15). The HTTP layer of `main()` is not part of this process; its
start-up in the runtime image is exercised by U03-T39."""
from __future__ import annotations

import asyncio
import json
import os
import signal
import sys
import time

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
        if spec.get("hold") and entry["admissible"] and login in spec.get("hold_logins", [login]):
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
    work = await _install_s7(rt, spec, report, out) if spec.get("lease_for") else None
    tmp = report + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    os.replace(tmp, report)
    await asyncio.Event().wait()           # serve until killed
    del held, work


def _write_atomic(path: str, obj: dict) -> None:
    with open(path + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(obj, fh)
    os.replace(path + ".tmp", path)


async def _install_s7(rt, spec: dict, report: str, out: dict):
    """S7: one held lease for `lease_for`, the SIGHUP reload trigger and the single armed pause hook."""
    login, point = spec["lease_for"], spec.get("pause")
    secret, _ = rt.authority.issue_session(login)
    lease = rt.authority.admit(secret)
    out["s7"] = {"lease_authorized": rt.authority.authorize(lease), "pause": point}
    armed = {"on": False}

    async def held(conn):
        await conn.execute(f"SELECT pg_sleep({float(spec['lease_hold'])})")
        return "done"
    work = asyncio.ensure_future(rt.broker.run(rt.managers[login].verified, held, timeout_ms=4900, lease=lease))

    def observe(tag: str, db=None) -> None:
        dbl = [x for x in rt.broker.leases if x.lease_id == lease.id]
        _write_atomic(report + ".pause", {
            "point": tag, "auth_lease_state": lease.state,
            "sessions_active": sum(1 for s in rt.authority.sessions.sessions_of_login(login) if s.active),
            "db_lease_states": list(dbl[0].states) if dbl else None,
            "db_backend_pid": dbl[0].backend_pid if dbl else None,
            "cancel_outcome": getattr(dbl[0], "cancel_outcome", None) if dbl else None})
        time.sleep(3600)                   # freeze the whole process at this boundary until SIGKILL

    if point == "R2":
        orig_dispatch = rt.authority._dispatch_revoked

        def dispatch(leases):
            if armed["on"] and any(getattr(x, "id", None) == lease.id for x in leases):
                observe("R2")
            return orig_dispatch(leases)
        rt.authority._dispatch_revoked = dispatch
    elif point == "R3":
        orig_cancel = rt.broker.cancel

        async def cancel(conn, db, task):
            await orig_cancel(conn, db, task)
            if armed["on"] and db.lease_id == lease.id:
                observe("R3", db)
        rt.broker.cancel = cancel
    elif point == "R4":
        orig_discard = rt.broker.discard

        async def discard(conn, db):
            await orig_discard(conn, db)
            if armed["on"] and getattr(db, "lease_id", None) == lease.id:
                observe("R4", db)
        rt.broker.discard = discard

    def on_hup():
        armed["on"] = True
        asyncio.ensure_future(rt.reload())
    asyncio.get_running_loop().add_signal_handler(signal.SIGHUP, on_hup)
    for _ in range(500):                   # the report is written only once the held statement is running
        dbl = [x for x in rt.broker.leases if x.lease_id == lease.id]
        if dbl and dbl[0].backend_pid and dbl[0].state == "OPEN":
            out["s7"]["db_backend_pid"] = dbl[0].backend_pid
            break
        await asyncio.sleep(0.01)
    return work


def main() -> None:
    configure_framework_logging()          # as main() does before building the runtime
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    asyncio.run(_run(spec, sys.argv[2]))


if __name__ == "__main__":
    main()
