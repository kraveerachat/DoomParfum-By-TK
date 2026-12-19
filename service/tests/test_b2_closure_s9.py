"""B-2 closure scan (S9; Post-PR42 consolidated review B-2; Stack ADR r4 §4.6): the probe
`tests/b2_closure_probe.py` passes in this image, and its negative controls show that each failure class is
detected. Evidence for the independent B-2 review only; B-2 is NOT accepted here.

The probe runs in a fresh interpreter (`-I`) so the measured import closure is the service's, not this test
runner's."""
from __future__ import annotations

import json
import pathlib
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
        esub = sorted({(h["dist"], h["file"]) for h in self.doc["loaded_hits"] if h["class"] == "esub1"})
        self.assertEqual(esub, [("psycopg", "psycopg/pq/_pq_ctypes.py"), ("psycopg", "psycopg/pq/misc.py"),
                                ("stdlib", "ctypes/util.py")])

    def test_no_loaded_anyio_process_caller_outside_anyio(self):
        callers = [h for h in self.doc["loaded_hits"] if h["form"] == "anyio_process_api" and h["dist"] != "anyio"]
        self.assertEqual(callers, [])

    def test_native_modules_import_no_process_symbols(self):
        self.assertTrue(self.doc["native"])
        self.assertEqual({k: v["process_symbols"] for k, v in self.doc["native"].items() if v["process_symbols"]}, {})

    def test_every_gate_ok(self):
        self.assertEqual({k for k, v in self.doc["gates"].items() if not v["ok"]}, set())

    # ---------------------------------------------------------------- negative controls
    def test_control_unclassified_loaded_hit_fails(self):
        d = run_probe("del m.CLASSIFIED[('psycopg', 'psycopg/pq/misc.py', 'subprocess_module')]")
        self.assertEqual(d["_rc"], 1)
        self.assertTrue(any(f.startswith("unclassified:psycopg:psycopg/pq/misc.py") for f in d["failures"]))

    def test_control_stale_classification_fails(self):
        d = run_probe("m.CLASSIFIED[('x', 'x.py', 'subprocess_module')] = ('text', 'bogus')")
        self.assertIn("stale_classification", d["failures"])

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


if __name__ == "__main__":
    unittest.main()
