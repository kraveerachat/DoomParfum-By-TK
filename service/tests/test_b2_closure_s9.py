"""B-2 closure scan (S9; Post-PR42 consolidated review B-2; Stack ADR r4 §4.6): the probe
`tests/b2_closure_probe.py` passes in this image, and its negative controls show that each failure class is
detected. Evidence for the independent B-2 review only; B-2 is NOT accepted here.

S10 (Codex S10 B-2 review NB2-01..03): classification is per code site (file, form, enclosing qualname, line
number and line hash), not per file; import and read failures fail the probe; `definition` sites are backed by a
caller gate. The controls below mutate a real allowed file and show that an added or changed call fails.

The probe runs in a fresh interpreter (`-I`) so the measured import closure is the service's, not this test
runner's."""
from __future__ import annotations

import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

PROBE = pathlib.Path(__file__).resolve().parent / "b2_closure_probe.py"


def run_probe(prelude: str = "") -> dict:
    code = ("import importlib.util,sys\n"
            f"spec=importlib.util.spec_from_file_location('b2probe', {str(PROBE)!r})\n"
            "m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)\n"
            f"{prelude}\n"
            "sys.exit(m.main())\n")
    out = subprocess.run([sys.executable, "-B", "-I", "-c", code], capture_output=True, text=True, timeout=300)
    doc = json.loads(out.stdout)
    doc["_rc"] = out.returncode
    return doc


def load_probe():
    import importlib.util
    spec = importlib.util.spec_from_file_location("b2probe_local", str(PROBE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class B2_ClosureScan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not pathlib.Path("/app/service/app.py").exists():
            raise unittest.SkipTest("runs inside the service image only")
        cls.doc = run_probe()

    def test_probe_passes(self):
        self.assertEqual(self.doc["failures"], [])
        self.assertEqual(self.doc["_rc"], 0)
        self.assertTrue(self.doc["ok"])

    def test_completeness_is_exact(self):
        c = self.doc["completeness"]
        self.assertEqual((c["missing"], c["hash_mismatch"], c["unclaimed"]), ([], [], []))
        self.assertLessEqual(set(c["unclaimed_allowed"]), {"README.txt"})

    def test_esub1_exception_is_exact(self):
        esub = sorted({(h["dist"], h["file"], h["qualname"]) for h in self.doc["loaded_hits"] if h["class"] == "esub1"})
        self.assertEqual(esub, [("psycopg", "psycopg/pq/_pq_ctypes.py", "<module>"),
                                ("psycopg", "psycopg/pq/misc.py", "find_libpq_full_path"),
                                ("stdlib", "ctypes/util.py", "_findSoname_ldconfig"),
                                ("stdlib", "ctypes/util.py", "find_library")])

    def test_no_import_or_read_failure_and_every_pin_observed(self):
        self.assertEqual((self.doc["import_failures"], self.doc["read_failures"]), ([], []))
        self.assertEqual(self.doc["stale_classifications"], [])
        self.assertEqual(self.doc["pinned_sites"],
                         sum(1 for h in self.doc["loaded_hits"] if h["context"] == "code"))

    def test_every_cited_gate_exists_and_passes(self):
        cited = {h["gate"] for h in self.doc["loaded_hits"] if h["gate"]}
        self.assertEqual(cited, set(self.doc["gates_cited"]))
        self.assertTrue(cited and all(self.doc["gates"][g]["ok"] for g in cited))

    def test_no_loaded_anyio_process_caller_outside_anyio(self):
        callers = [h for h in self.doc["loaded_hits"] if h["form"] == "anyio_process_api" and h["dist"] != "anyio"]
        self.assertEqual(callers, [])

    def test_native_modules_import_no_process_symbols(self):
        self.assertTrue(self.doc["native"])
        self.assertEqual({k: v["process_symbols"] for k, v in self.doc["native"].items() if v["process_symbols"]}, {})

    def test_every_gate_ok(self):
        self.assertEqual({k for k, v in self.doc["gates"].items() if not v["ok"]}, set())

    # ---------------------------------------------------------------- negative controls
    def test_control_unpinned_loaded_site_fails(self):
        d = run_probe("del m.SITES[('psycopg', 'psycopg/pq/misc.py', 'subprocess_module', 'find_libpq_full_path')]")
        self.assertEqual(d["_rc"], 1)
        self.assertIn("unclassified:psycopg:psycopg/pq/misc.py:65:subprocess_module:find_libpq_full_path",
                      d["failures"])

    def test_control_stale_pin_fails(self):
        d = run_probe("m.SITES[('x', 'x.py', 'subprocess_module', 'f')] = "
                      "[('text', None, 'bogus', frozenset({(1, '0' * 16)}))]")
        self.assertEqual(d["_rc"], 1)
        self.assertIn("stale_classification", d["failures"])

    # S10 (NB2-02): a real allowed file, mutated on a temporary copy, scanned by the probe's own scan_text
    _MUTATE = ("import pathlib, tempfile\n"
               "_orig = m.scan_text\n"
               "def _scan(p, _o=_orig):\n"
               "    if not p.endswith('/ctypes/util.py'):\n"
               "        return _o(p)\n"
               "    lines = pathlib.Path(p).read_text(encoding='utf-8').splitlines(keepends=True)\n"
               "    MUTATION\n"
               "    t = pathlib.Path(tempfile.mkdtemp(), 'util.py'); t.write_text(''.join(lines), encoding='utf-8')\n"
               "    return _o(str(t))\n"
               "m.scan_text = _scan\n")

    def test_control_changed_call_in_allowed_function_fails(self):
        # same line number, same function, different command: the line hash no longer matches its pin
        mut = ("i = next(n for n, l in enumerate(lines) if \"subprocess.Popen(['/sbin/ldconfig', '-p'],\" in l); "
               "lines[i] = lines[i].replace(\"'/sbin/ldconfig'\", \"'/bin/sh'\")")
        d = run_probe(self._MUTATE.replace("MUTATION", mut))
        self.assertEqual(d["_rc"], 1)
        self.assertTrue(any(f.startswith("unclassified:stdlib:ctypes/util.py:") and f.endswith("_findSoname_ldconfig")
                            for f in d["failures"]), d["failures"])
        self.assertIn("stale_classification", d["failures"])

    def test_control_added_call_in_allowed_file_fails(self):
        # a new function appended to an allowed file: file-level allowance would have hidden it (S9)
        mut = "lines.append('\\ndef _added():\\n    return subprocess.Popen([\"/bin/sh\"])\\n')"
        d = run_probe(self._MUTATE.replace("MUTATION", mut))
        self.assertEqual(d["_rc"], 1)
        self.assertTrue(any(f.startswith("unclassified:stdlib:ctypes/util.py:") and f.endswith(":_added")
                            for f in d["failures"]), d["failures"])

    def test_control_read_failure_fails(self):
        d = run_probe(self._MUTATE.replace("MUTATION", "lines.append('\\nx = (\\n')"))   # untokenizable source
        self.assertEqual(d["_rc"], 1)
        self.assertTrue(any(f.startswith("read:") for f in d["failures"]), d["failures"])

    def test_control_import_failure_fails(self):
        d = run_probe("_ri = m.runtime_imports\nm.runtime_imports = lambda: _ri() + ['service.no_such_module_s10']")
        self.assertEqual(d["_rc"], 1)
        self.assertIn("import:service.no_such_module_s10:ModuleNotFoundError", d["failures"])

    def test_control_unknown_gate_fails(self):
        d = run_probe("k = ('stdlib', 'socketserver.py', 'os_process', 'ForkingMixIn.process_request')\n"
                      "m.SITES[k] = [(c, 'no_such_gate', r, p) for c, _g, r, p in m.SITES[k]]")
        self.assertEqual(d["_rc"], 1)
        self.assertIn("gate_unknown:no_such_gate", d["failures"])

    def test_control_aliasing_import_is_not_plain(self):
        m = load_probe()
        sub = m.FORMS["subprocess_module"]
        self.assertTrue(m._plain_import("import subprocess", sub))
        for line in ("from subprocess import Popen", "import subprocess as sp", "from .subprocess import *",
                     "from subprocess import (Popen,", "import subprocess; subprocess.Popen(['x'])"):
            with self.subTest(line=line):
                self.assertFalse(m._plain_import(line, sub))

    def test_control_process_api_caller_gate(self):
        m = load_probe()
        tmp = pathlib.Path(tempfile.mkdtemp(), "caller.py")
        tmp.write_text("import asyncio\nasync def f():\n    await asyncio.create_subprocess_exec('x')\n",
                       encoding="utf-8")

        class Cfg:
            workers, should_reload, log_config = 1, False, None
        g = m.gates({str(tmp): ("service", "service/caller.py")}, Cfg())["no_process_api_callers"]
        self.assertFalse(g["ok"])
        self.assertEqual(g["detail"]["callers"], ["service:service/caller.py:3"])

    def test_control_gate_fails(self):
        d = run_probe("import types\nns = types.SimpleNamespace(**{k: getattr(sys, k) for k in dir(sys) "
                      "if not k.startswith('__')})\nns.platform = 'darwin'\nm.sys = ns")
        self.assertIn("gate:platform_linux", d["failures"])

    def test_control_completeness_missing_and_mismatch(self):
        m = load_probe()
        tmp = tempfile.mkdtemp()
        real = pathlib.Path(tmp, "present.py")
        real.write_bytes(b"x = 1\n")

        class H:
            mode, value = "sha256", "AAAA"

        class F(str):
            hash = None

        f_missing, f_bad = F("absent.py"), F("present.py")
        f_bad.hash = H()

        class D:
            metadata = {"Name": "fake-dist"}
            version = "0"
            files = [f_missing, f_bad]

            def locate_file(self, f):
                return pathlib.Path(tmp, f)
        from unittest import mock
        with mock.patch.object(m.md, "distributions", return_value=[D()]), \
                mock.patch.object(m, "site_dirs", return_value=[tmp]):
            pathlib.Path(tmp, "stray.py").write_bytes(b"")
            c = m.completeness()
        self.assertEqual(c["missing"], ["fake-dist:absent.py"])
        self.assertEqual(c["hash_mismatch"], ["fake-dist:present.py"])
        self.assertEqual(c["unclaimed"], ["stray.py"])

    def test_control_native_symbol_detection(self):
        m = load_probe()
        import _posixsubprocess
        import os
        import sysconfig
        libpython = os.path.join(sysconfig.get_config_var("LIBDIR"), sysconfig.get_config_var("INSTSONAME"))
        for f in (libpython, _posixsubprocess.__file__):     # both import fork/exec*: the reader must see them
            with self.subTest(f=f):
                self.assertTrue({"fork", "execve"} <= {s for s in m.elf_undefined(f) if m.NATIVE.match(s)})

    def test_control_uvicorn_multi_process_gate(self):
        m = load_probe()

        class Cfg:
            workers, should_reload, log_config = 2, False, None
        self.assertFalse(m.gates({}, Cfg())["uvicorn_single_process"]["ok"])



class B2_S10Round2_ServiceSourcesAndAttributeImports(unittest.TestCase):
    """S10 round 2 (R2-01, NB2-01): end-to-end main() controls on a copy of the service tree. RED at 6bf55a6: the
    service's own files were never scanned or gated, and attribute-import skips were neither reported nor pinned."""

    @classmethod
    def setUpClass(cls):
        if not pathlib.Path("/app/service/app.py").exists():
            raise unittest.SkipTest("runs inside the service image only")
        cls.tmp = tempfile.mkdtemp()
        root = os.path.join(cls.tmp, "service")
        shutil.copytree("/app/service", root, ignore=shutil.ignore_patterns("__pycache__", "tests"))
        with open(os.path.join(root, "principal", "x_s10_mutant.py"), "w", encoding="utf-8") as fh:
            fh.write("import subprocess\n\n\ndef spawn():\n    return subprocess.run([\"true\"])\n")
        cls.doc = run_probe(f"m.SERVICE_ROOT = {root!r}\n"
                            "m.ATTRIBUTE_IMPORTS_REVIEWED = (m.ATTRIBUTE_IMPORTS_REVIEWED - {'fastapi.FastAPI'})"
                            " | {'fastapi.NotImported'}")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(getattr(cls, "tmp", ""), ignore_errors=True)

    def test_service_side_process_call_fails_closed(self):
        f = self.doc["failures"]
        self.assertTrue(any(x.startswith("unclassified:service:principal/x_s10_mutant.py:") for x in f), f)
        self.assertIn("gate:no_process_api_callers", f)
        self.assertNotEqual(self.doc["_rc"], 0)

    def test_attribute_imports_are_compared_exactly(self):
        f = self.doc["failures"]
        self.assertIn("attribute_import_unreviewed:fastapi.FastAPI", f)
        self.assertIn("attribute_import_stale:fastapi.NotImported", f)

    def test_unmutated_service_files_are_scanned_and_attribute_list_is_pinned(self):
        clean = B2_ClosureScan.doc if hasattr(B2_ClosureScan, "doc") else run_probe()
        self.assertIn("app.py", clean["service_files"])
        self.assertIn("principal/broker.py", clean["service_files"])
        self.assertEqual(clean["service_root"], "/app/service")
        self.assertEqual(clean["attribute_imports"], sorted(load_probe().ATTRIBUTE_IMPORTS_REVIEWED))
        self.assertFalse([x for x in clean["failures"] if x.startswith("attribute_import")])

if __name__ == "__main__":
    unittest.main()
