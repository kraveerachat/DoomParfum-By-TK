"""S11 (S10 independent review finding S10-B2-01, HIGH): the B-2 scanner's main-guard context and process-API caller
check have no false negatives for the reviewed shapes. Static fixtures only (written to temporary files and scanned
exactly as loaded sources are); no process is created. Evidence for the independent B-2 review; B-2 NOT accepted."""
from __future__ import annotations

import importlib.util
import pathlib
import tempfile
import textwrap
import unittest

PROBE = pathlib.Path(__file__).resolve().parent / "b2_closure_probe.py"


def load_probe():
    spec = importlib.util.spec_from_file_location("b2probe_s11", str(PROBE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = load_probe()


def ctx_of(src: str) -> dict:
    """{line number: context} of every os_process hit of a fixture."""
    p = pathlib.Path(tempfile.mkdtemp(), "fixture.py")
    p.write_text(textwrap.dedent(src), encoding="utf-8")
    return {ln: ctx for form, ln, _t, ctx, _q, _h in M.scan_text(str(p)) if form == "os_process"}


class S11_B2_MainGuardPolarity(unittest.TestCase):
    def test_inequality_body_is_code_not_main_guard(self):
        c = ctx_of('''\
            import os
            if __name__ != "__main__":
                os.system("x")
            ''')
        self.assertEqual(c, {3: "code"})

    def test_equality_else_branch_is_code(self):
        c = ctx_of('''\
            import os
            if __name__ == "__main__":
                pass
            else:
                os.system("x")
            ''')
        self.assertEqual(c, {5: "code"})

    def test_equality_elif_branch_is_code(self):
        c = ctx_of('''\
            import os
            if __name__ == "__main__":
                pass
            elif True:
                os.system("x")
            ''')
        self.assertEqual(c, {5: "code"})

    def test_valid_equality_guard_body_is_main_guard(self):
        c = ctx_of('''\
            import os
            if __name__ == "__main__":
                os.system("x")
            ''')
        self.assertEqual(c, {3: "main_guard"})

    def test_reversed_operands_guard_body_is_main_guard(self):
        c = ctx_of('''\
            import os
            if "__main__" == __name__:
                os.system("x")
            ''')
        self.assertEqual(c, {3: "main_guard"})

    def test_nested_branches_inside_guard_body_are_main_guard(self):
        c = ctx_of('''\
            import os
            if __name__ == "__main__":
                if os.environ.get("A"):
                    os.system("a")
                else:
                    os.system("b")
            ''')
        self.assertEqual(c, {4: "main_guard", 6: "main_guard"})

    def test_guard_nested_in_function_body_only(self):
        c = ctx_of('''\
            import os
            def f():
                if __name__ == "__main__":
                    os.system("a")
                os.system("b")
            ''')
        self.assertEqual(c, {4: "main_guard", 5: "code"})

    def test_call_in_guard_test_line_is_code(self):
        c = ctx_of('''\
            import os
            if __name__ == "__main__" or os.system("x"):
                pass
            ''')
        self.assertEqual(c, {2: "code"})

    def test_compound_and_is_comparisons_are_not_guards(self):
        for test in ('__name__ == "__main__" and True', '__name__ is "__main__"',
                     '__name__ == "__main__" == __name__', '__name__ != "__main__"'):
            with self.subTest(test=test):
                c = ctx_of(f'import os\nif {test}:\n    os.system("x")\n')
                self.assertEqual(c, {3: "code"})


class S11_B2_ProcessCallers(unittest.TestCase):
    NAMED = ("os.system('x')", "os.popen('x')", "os.execv('/x', [])", "os.execvpe('x', [], {})",
             "os.execl('/x')", "os.spawnlp(0, 'x')", "os.spawnv(0, '/x', [])", "os.fork()", "os.forkpty()",
             "os.posix_spawn('/x', [], {})", "os.posix_spawnp('x', [], {})", "pty.spawn('x')", "pty.fork()",
             "subprocess.run(['x'])", "subprocess.Popen(['x'])", "asyncio.create_subprocess_exec('x')",
             "loop.subprocess_shell('x')", "anyio.run_process(['x'])", "ProcessPoolExecutor()")

    def test_every_named_process_api_call_is_a_caller(self):
        for call in self.NAMED:
            with self.subTest(call=call):
                self.assertTrue(M.PROCESS_API.search(call))

    def test_non_calls_and_lookalikes_are_not_callers(self):
        for text in ("os.register_at_fork(after_in_child=f)", "os.system", "x = 'system'", "my_os.systematic()",
                     "os.forked()", "fork = 1"):
            with self.subTest(text=text):
                self.assertFalse(M.PROCESS_API.search(text))

    def test_os_system_caller_fails_the_gate(self):
        tmp = pathlib.Path(tempfile.mkdtemp(), "caller.py")
        tmp.write_text("import os\ndef f():\n    os.system('x')\n", encoding="utf-8")

        class Cfg:
            workers, should_reload, log_config = 1, False, None
        g = M.gates({str(tmp): ("service", "service/caller.py")}, Cfg())["no_process_api_callers"]
        self.assertFalse(g["ok"])
        self.assertEqual(g["detail"]["callers"], ["service:service/caller.py:3"])

    def test_from_os_import_system_is_not_a_plain_import(self):
        pat = M.FORMS["os_process"]
        self.assertFalse(M._plain_import("from os import system", pat))
        self.assertFalse(M._plain_import("from os import path, fork", pat))
        self.assertTrue(M._plain_import("import os", pat) or not pat.search("import os"))
        c = ctx_of("from os import system\nsystem('x')\n")
        # the import must be a reviewed site; the bare call cannot hide. S12 (S11-B2-01): the AST resolution now also
        # reports the bare call on line 2 (strictly stronger than the S11 expectation {1: "code"}).
        self.assertEqual(c, {1: "code", 2: "code"})


if __name__ == "__main__":
    unittest.main()
