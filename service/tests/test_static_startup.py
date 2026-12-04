"""U03-T15 (HTTP part), T20, T21, T22, T23, T26, T28 (U03 routes) and the B-2 usage scans."""
from __future__ import annotations

import ast
import asyncio
import importlib.metadata as md
import json
import os
import pathlib
import re
import subprocess
import sys
import unittest
from unittest import mock

from service import app as appmod
from service.principal import startup
from service.principal.clock import ManualClock
from service.principal.primitive import Authority
from service.tests.support.fakes import StubManager

SERVICE = pathlib.Path(__file__).resolve().parents[1]
RUNTIME_FILES = [SERVICE / "app.py", SERVICE / "config.py", *sorted((SERVICE / "principal").glob("*.py"))]
LOCK_MODULES = {"fastapi", "pydantic", "uvicorn", "psycopg", "joserfc", "cryptography", "anyio", "starlette"}
FORBIDDEN = {"web", "authlib", "subprocess", "matching_math", "database", "multiprocessing", "pty"}


def imports_of(path: pathlib.Path) -> set:
    tree = ast.parse(path.read_text("utf-8"))
    mods = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            mods.add(node.module.split(".")[0])
    return mods


class T20_StaticImports(unittest.TestCase):
    def test_runtime_imports(self):
        for f in RUNTIME_FILES:
            mods = imports_of(f)
            with self.subTest(file=f.name):
                self.assertFalse(mods & FORBIDDEN, mods & FORBIDDEN)
                unknown = {m for m in mods if m not in sys.stdlib_module_names and m not in LOCK_MODULES and m != "service"}
                self.assertEqual(unknown, set())
                src = f.read_text("utf-8")
                self.assertIsNone(re.search(r"\b(run_process|open_process|create_subprocess_\w+|os\.system|os\.popen)\b", src))
                self.assertNotIn("service.tests", src)

    def test_closure_never_calls_anyio_process_api(self):
        """B-2 (ADR r4 §4.6 (a)): only AnyIO itself references run_process/open_process."""
        pat = re.compile(r"\b(run_process|open_process)\b")
        offenders = []
        for d in md.distributions():
            name = d.metadata["Name"].lower()
            if name in ("anyio", "pip"):
                continue
            for f in d.files or []:
                if str(f).endswith(".py"):
                    text = pathlib.Path(d.locate_file(f)).read_text("utf-8", "replace")
                    if pat.search(text):
                        offenders.append(f"{name}:{f}")
        self.assertEqual(offenders, [])

    def test_installed_set_equals_lock(self):
        lock = (SERVICE / "requirements.lock")
        if not lock.exists():
            self.skipTest("the lock file is not copied into the image; compared at build (pip check)")
        pins = dict(re.findall(r"^([a-z0-9_.-]+)==([^ ]+) ", lock.read_text(), re.M))
        installed = {d.metadata["Name"].lower().replace("_", "-"): d.version for d in md.distributions()}
        installed.pop("pip", None)
        self.assertEqual(installed, {k.replace("_", "-"): v for k, v in pins.items()})

    def test_psycopg_libpq_discovery_spawns_ldconfig(self):
        """B-2 observation recorded for the Owner: psycopg's pure-Python libpq loading runs the stdlib
        `ctypes.util.find_library('pq')`, which executes '/sbin/ldconfig -p' (fixed argv, no shell)."""
        code = ("import subprocess,sys\ncalls=[]\no=subprocess.Popen.__init__\n"
                "def s(self,*a,**k):\n calls.append(list(a[0]) if a else k.get('args'))\n return o(self,*a,**k)\n"
                "subprocess.Popen.__init__=s\nimport psycopg\nprint(calls)")
        out = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60,
                             env={**os.environ, "PSYCOPG_IMPL": "python"})
        self.assertEqual(out.stdout.strip(), "[['/sbin/ldconfig', '-p'], ['/sbin/ldconfig', '-p']]")


class T21_T22_T23_T26_Startup(unittest.TestCase):
    def test_T21_telemetry(self):
        app = appmod.build_fastapi()
        self.assertFalse(app._native_telemetry.enabled())
        self.assertEqual(md.version("opentelemetry-api"), "1.45.2")
        with self.assertRaises(ImportError):
            __import__("opentelemetry.sdk")
        for var in ("FASTAPI_OTEL_AUTO_CONFIGURE", "OTEL_EXPORTER_OTLP_ENDPOINT"):
            with self.subTest(var=var), mock.patch.dict(os.environ, {var: "x"}):
                with self.assertRaises(startup.StartupRefused):
                    startup.check_telemetry()
        startup.check_telemetry()

    def test_T22_native_windows_refused(self):
        with mock.patch.object(startup.sys, "platform", "win32"):
            with self.assertRaises(startup.StartupRefused) as cm:
                startup.check_platform()
        self.assertIn("Linux container", str(cm.exception))
        startup.check_platform()  # the Linux container passes

    def test_T23_libpq(self):
        import psycopg
        self.assertEqual(psycopg.pq.__impl__, "python")
        self.assertGreaterEqual(psycopg.pq.version(), 170000)
        startup.check_libpq()
        with mock.patch.dict(os.environ, {"PSYCOPG_IMPL": "binary"}):
            with self.assertRaises(startup.StartupRefused):
                startup.check_libpq()
        with mock.patch.object(psycopg.pq, "version", return_value=160004):
            with self.assertRaises(startup.StartupRefused):
                startup.check_libpq()

    def test_T26_single_instance(self):
        path = f"/tmp/dpt-test-{os.getpid()}.lock"
        startup.acquire_single_instance_lock(path)
        out = subprocess.run([sys.executable, "-B", "-c",
                              "import sys; sys.path.insert(0,'/app');"
                              "from service.principal import startup as s\n"
                              f"try:\n s.acquire_single_instance_lock({path!r}); print('acquired')\n"
                              "except s.StartupRefused: print('refused')"],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.stdout.strip(), "refused")
        for w in (0, 2, 4):
            with self.assertRaises(startup.StartupRefused):
                startup.check_workers(w)
        with mock.patch.dict(os.environ, {"WEB_CONCURRENCY": "2"}):
            with self.assertRaises(startup.StartupRefused):
                startup.check_workers(1)

    def test_authlib_not_imported_by_service(self):
        self.assertNotIn("authlib", sys.modules)


def call(app, method, path, headers=(), query=b""):
    sent = []

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(msg):
        sent.append(msg)
    scope = {"type": "http", "method": method, "path": path, "raw_path": path.encode(), "query_string": query,
             "headers": [(k.lower(), v) for k, v in headers]}
    asyncio.run(app(scope, receive, send))
    start = sent[0]
    return start["status"], dict(start["headers"]), json.loads(sent[1]["body"])


class T28_HTTPAdmission(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock(1_000_000)
        self.auth = Authority(self.clock)
        self.mgr = StubManager()
        self.auth.register_binding(self.mgr)
        self.app = appmod.create_app(self.auth)
        self.secret, _ = self.auth.issue_session(self.mgr.login)
        self.cookie = (b"cookie", b"__Host-dpt-session=" + self.secret.encode())

    def test_status_and_end(self):
        code, hdrs, body = call(self.app, "GET", "/v1/session", [self.cookie])
        self.assertEqual((code, body), (200, {"schema": "Post30SessionStatus.v1", "active": True}))
        self.assertEqual(hdrs[b"cache-control"], b"no-store")
        code, _, body = call(self.app, "POST", "/v1/session/end", [self.cookie])
        self.assertEqual(code, 200)
        code, _, body = call(self.app, "GET", "/v1/session", [self.cookie])
        self.assertFalse(body["active"])
        code, _, body = call(self.app, "POST", "/v1/session/end", [self.cookie])
        self.assertEqual((code, body["code"]), (401, "authentication_required"))

    def test_method_allowlist_and_unknown_routes(self):
        for m, p in (("POST", "/v1/session"), ("HEAD", "/v1/session"), ("PUT", "/v1/session/end"),
                     ("GET", "/v1/session/end"), ("GET", "/v1/catalogue"), ("OPTIONS", "/v1/session")):
            with self.subTest(m=m, p=p):
                code, _, body = call(self.app, m, p, [self.cookie])
                self.assertEqual((code, body), (404, {"schema": "Post30SafeError.v1", "code": "unavailable"}))

    def test_size_caps_boundaries(self):
        ok_target = "/v1/session"
        self.assertEqual(call(self.app, "GET", ok_target, [self.cookie])[0], 200)
        long_path = "/" + "a" * 2048
        self.assertEqual(call(self.app, "GET", long_path)[0], 400)            # target > 2048
        filler = (b"x-pad", b"a" * (16384 - 4 - 5 - len(self.cookie[0]) - len(self.cookie[1]) - 4))
        self.assertEqual(call(self.app, "GET", ok_target, [self.cookie, filler])[0], 200)  # exactly 16384
        filler2 = (b"x-pad", filler[1] + b"a")
        self.assertEqual(call(self.app, "GET", ok_target, [self.cookie, filler2])[0], 400)  # 16385
        big = (b"cookie", b"a=" + b"b" * 4095)
        self.assertEqual(call(self.app, "GET", ok_target, [big])[0], 400)     # cookie > 4096
        dup = (b"cookie", self.cookie[1] + b"; " + self.cookie[1])
        self.assertEqual(call(self.app, "GET", ok_target, [dup])[0], 400)     # duplicate session cookie
        for h in ((b"content-length", b"5"), (b"transfer-encoding", b"chunked"), (b"content-encoding", b"gzip")):
            with self.subTest(h=h):
                self.assertEqual(call(self.app, "POST", "/v1/session/end", [self.cookie, h])[0], 400)

    def test_T15_no_secret_or_identity_in_responses(self):
        observed = []
        for m, p, h in (("GET", "/v1/session", [self.cookie]), ("POST", "/v1/session/end", [(b"cookie", b"__Host-dpt-session=zzz")]),
                        ("GET", "/" + "a" * 3000, []), ("GET", "/v1/session", [(b"cookie", b"\xff\xfe")])):
            code, hdrs, body = call(self.app, m, p, h)
            observed.append(json.dumps([code, {k.decode(): v.decode() for k, v in hdrs.items()}, body]))
        blob = " ".join(observed)
        for needle in (self.secret, self.mgr.login, self.mgr.snapshot.subject, "SQLSTATE", "Traceback", "dpt_"):
            self.assertNotIn(needle, blob)


if __name__ == "__main__":
    unittest.main()
