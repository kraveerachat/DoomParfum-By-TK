"""E-SUB-1 structured probe (S4, independent review R3; Amendment A1 r2 §3). Standalone: it runs in the TEST
image (from test_static_startup) and in the exact RUNTIME image, mounted read-only, with no network:

    docker run --rm --network none -v <this file>:/probe/esub1.py:ro --entrypoint python <image> -B -I /probe/esub1.py

It wraps subprocess.Popen.__init__ and os.posix_spawn (and audits every other process-creation event) BEFORE
any import, then runs three phases in one fresh process:

  import  : `import psycopg` (PSYCOPG_IMPL=python): the only phase in which a process may be created;
  service : `import service.app`, the PKCE primitive and an OIDC parse;
  serve   : the ASGI lifespan start-up and two requests through the real application (session status, and a
            refused session end), i.e. after the application accepts requests.

For each creation event it records, as structured data: the API, executable, argv, environment, stdin (the
file the child's fd 0 is bound to, resolved from the parent's descriptor), stdout/stderr dispositions, shell,
the find_library name that caused it, and the phase. It then asserts the exact E-SUB-1 set and prints one JSON
document; exit status 1 on any deviation. Proposed (A1 r2), not effective until merged."""
import asyncio
import json
import os
import subprocess
import sys

sys.path.insert(0, "/app")
os.environ["PSYCOPG_IMPL"] = "python"
PHASE = ["import"]
EVENTS = []
OTHER = []
DEVNULL_FDS = set()


def _find_library_name():
    f = sys._getframe(2)
    chain = []
    name = None
    while f is not None:
        chain.append(f"{os.path.basename(f.f_code.co_filename)}:{f.f_code.co_name}")
        if f.f_code.co_name == "find_library" and f.f_code.co_filename.endswith("ctypes/util.py"):
            name = f.f_locals.get("name")
        f = f.f_back
    return name, chain


_popen_init = subprocess.Popen.__init__


def popen_init(self, args, *a, **kw):
    lib, chain = _find_library_name()
    EVENTS.append({"api": "subprocess.Popen", "phase": PHASE[0], "argv": list(args), "positional": len(a),
                   "executable": kw.get("executable"), "env": kw.get("env"), "shell": kw.get("shell", False),
                   "stdin": "DEVNULL" if kw.get("stdin") is subprocess.DEVNULL else repr(kw.get("stdin")),
                   "stdout": "PIPE" if kw.get("stdout") is subprocess.PIPE else repr(kw.get("stdout")),
                   "stderr": "DEVNULL" if kw.get("stderr") is subprocess.DEVNULL else repr(kw.get("stderr")),
                   "find_library": lib, "via_psycopg": any("find_libpq_full_path" in c or c.startswith("_pq_ctypes")
                                                           for c in chain)})
    return _popen_init(self, args, *a, **kw)


_posix_spawn = os.posix_spawn


def posix_spawn(path, argv, env, *, file_actions=None, **kw):
    child_fd0 = None
    for act in file_actions or ():
        if act[0] == os.POSIX_SPAWN_DUP2 and act[2] == 0:
            try:
                child_fd0 = os.readlink(f"/proc/self/fd/{act[1]}")
            except OSError:
                child_fd0 = "unresolved"
        elif act[0] == os.POSIX_SPAWN_OPEN and act[1] == 0:
            child_fd0 = act[2]
    EVENTS.append({"api": "os.posix_spawn", "phase": PHASE[0], "path": path, "argv": list(argv),
                   "env": dict(env), "child_stdin": child_fd0, "extra": sorted(kw)})
    return _posix_spawn(path, argv, env, file_actions=file_actions, **kw)


subprocess.Popen.__init__ = popen_init
os.posix_spawn = posix_spawn


def audit(name, args):
    if name in ("os.exec", "os.fork", "os.forkpty", "os.system", "os.spawn", "pty.spawn", "os.startfile",
                "_posixsubprocess.fork_exec"):
        OTHER.append({"event": name, "phase": PHASE[0]})


sys.addaudithook(audit)

import psycopg  # noqa: E402,F401

PHASE[0] = "service"
import service.app as appmod  # noqa: E402
from service.principal import oidc  # noqa: E402

oidc.pkce_challenge("dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk")
oidc.parse_callback_params(b"code=a&state=b", "https://idp.test/realms/dpt")

PHASE[0] = "serve"


async def serve():
    from service.principal.clock import MonotonicClock
    from service.principal.primitive import Authority
    app = appmod.create_app(Authority(MonotonicClock()), canonical_origin="https://app.test")
    sent = []

    async def life_recv():
        return {"type": "lifespan.startup"} if not sent else {"type": "lifespan.shutdown"}

    async def life_send(m):
        sent.append(m["type"])
    try:
        await asyncio.wait_for(app({"type": "lifespan", "asgi": {"version": "3.0"}}, life_recv, life_send), 2)
    except Exception:  # noqa: BLE001 - lifespan support is optional for this probe; requests follow
        pass
    statuses = []
    for method, path in (("GET", "/v1/session"), ("POST", "/v1/session/end")):
        out = []

        async def recv():
            return {"type": "http.request", "body": b"", "more_body": False}

        async def send(m):
            out.append(m)
        scope = {"type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1", "method": method,
                 "scheme": "https", "path": path, "raw_path": path.encode(), "query_string": b"",
                 "headers": [(b"host", b"app.test")], "client": ("127.0.0.1", 1), "server": ("127.0.0.1", 443)}
        await app(scope, recv, send)
        statuses.append(next((m["status"] for m in out if m["type"] == "http.response.start"), None))
    return statuses


served = asyncio.run(serve())

EXPECTED_ENV = {"LC_ALL": "C", "LANG": "C"}
EXPECTED_ARGV = ["/sbin/ldconfig", "-p"]
failures = []
popen = [e for e in EVENTS if e["api"] == "subprocess.Popen"]
spawn = [e for e in EVENTS if e["api"] == "os.posix_spawn"]


def need(name, ok):
    if not ok:
        failures.append(name)


need("call_bound_two", len(popen) == 2 and len(spawn) == 2)
need("phase_import_only", all(e["phase"] == "import" for e in EVENTS) and not OTHER)
need("find_library_names", sorted(e["find_library"] for e in popen) == ["c", "pq"])
need("via_psycopg_loader", all(e["via_psycopg"] for e in popen))
for e in popen:
    need("popen_argv", e["argv"] == EXPECTED_ARGV and e["positional"] == 0)
    need("popen_executable_default", e["executable"] is None)
    need("popen_env", e["env"] == EXPECTED_ENV)
    need("popen_no_shell", e["shell"] is False)
    need("popen_stdin_devnull", e["stdin"] == "DEVNULL")
    need("popen_stderr_devnull", e["stderr"] == "DEVNULL")
    need("popen_stdout_pipe", e["stdout"] == "PIPE")
for e in spawn:
    need("spawn_path", e["path"] == "/sbin/ldconfig")
    need("spawn_argv", e["argv"] == EXPECTED_ARGV)
    need("spawn_env", e["env"] == EXPECTED_ENV)
    need("spawn_child_stdin_devnull", e["child_stdin"] == "/dev/null")
    need("spawn_extra_options", e["extra"] == ["setsigdef"])
need("served_requests", served == [200, 400])     # status (active false), then a session end refused (no Origin)
result = {"events": EVENTS, "other_events": OTHER, "served_statuses": served, "python": sys.version.split()[0],
          "failures": sorted(set(failures))}
print(json.dumps(result, indent=1, sort_keys=True))
sys.exit(1 if failures else 0)
