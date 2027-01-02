"""S12 (S11 independent delta review finding S11-B2-01, HIGH): the B-2 closure scanner classifies ordinary static
import syntax that rebinds a named process API (Stack ADR r4 §4.6, U03-T20 closure exclusion): an aliased module
(`import os as os_alias` + `os_alias.system(...)`) and a parenthesised multi-line `from os import (system,)` + bare
`system(...)` are the reviewer's two reproduced negatives; equivalent forms (continuation lines, `as` inside the
parentheses, star import, posix and pty aliases, function-local imports) are covered too. Benign uses of the same
modules (os.path, getpid, environ) must stay clean, so nothing is exempted by over-broad matching either.

Inert text fixtures only: they are written to temporary files and scanned exactly as loaded sources are; nothing is
executed. The S11 main-guard and named-caller tests (test_s11_b2_scanner) are kept unchanged. B-2 is NOT accepted by
author evidence; the exact-image closure (b2_closure_probe) is re-run separately."""
from __future__ import annotations

import ast
import importlib.util
import pathlib
import tempfile
import textwrap
import unittest

PROBE = pathlib.Path(__file__).resolve().parent / "b2_closure_probe.py"


def load_probe():
    spec = importlib.util.spec_from_file_location("b2probe_s12", str(PROBE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = load_probe()


def hits(src: str, forms=("os_process", "pty_module")) -> dict:
    """{line: context} of every process-API hit of a fixture (scanned as a loaded source would be)."""
    p = pathlib.Path(tempfile.mkdtemp(), "fixture.py")
    p.write_text(textwrap.dedent(src), encoding="utf-8")
    return {ln: ctx for form, ln, _t, ctx, _q, _h in M.scan_text(str(p)) if form in forms}


def gate_callers(src: str) -> list:
    """Lines the no_process_api_callers gate would report for this source (regex caller check + S12 resolution)."""
    text = textwrap.dedent(src)
    code = M._code_only(text)
    out = [n for n, line in sorted(code.items()) if M.PROCESS_API.search(line)]
    refs = getattr(M, "ast_process_refs", None)
    if refs is not None:
        out += [n for _f, n, _w in refs(ast.parse(text))]
    return sorted(set(out))


class S12_B2_ReviewerNegatives(unittest.TestCase):
    """The two inert fixtures the reviewer supplied to scan_text (both returned hits=[] at ac0a4e3)."""

    def test_aliased_os_module_system_call(self):
        h = hits('''\
            import os as os_alias
            os_alias.system('fixture')
            ''')
        self.assertEqual(h.get(2), "code", h)
        self.assertEqual(gate_callers('''\
            import os as os_alias
            os_alias.system('fixture')
            '''), [2])

    def test_multiline_parenthesised_from_import_then_bare_call(self):
        src = '''\
            from os import (
                system,
            )
            system('fixture')
            '''
        h = hits(src)
        self.assertEqual((h.get(2), h.get(4)), ("code", "code"), h)
        self.assertEqual(gate_callers(src), [2, 4])


class S12_B2_EquivalentForms(unittest.TestCase):
    def test_alias_inside_parentheses(self):
        h = hits('''\
            from os import (
                getpid,
                system as run_it,
            )
            run_it('fixture')
            ''')
        self.assertEqual((h.get(3), h.get(5)), ("code", "code"), h)

    def test_backslash_continued_from_import(self):
        h = hits('''\
            from os import \\
                system
            system('fixture')
            ''')
        self.assertEqual(h.get(3), "code", h)

    def test_every_os_level_api_through_an_alias(self):
        for api in ("system", "popen", "execv", "execvpe", "spawnlp", "posix_spawn", "posix_spawnp", "fork",
                    "forkpty"):
            with self.subTest(api=api):
                h = hits(f'''\
                    import os as o
                    o.{api}('fixture')
                    ''')
                self.assertEqual(h.get(2), "code", h)

    def test_star_import(self):
        h = hits('''\
            from os import *
            system('fixture')
            ''')
        self.assertEqual((h.get(1), h.get(2)), ("code", "code"), h)

    def test_posix_module_alias(self):
        h = hits('''\
            import posix as px
            px.system('fixture')
            ''')
        self.assertEqual(h.get(2), "code", h)

    def test_pty_alias_and_multiline_import(self):
        self.assertEqual(hits('''\
            import pty as p
            p.spawn('fixture')
            ''').get(2), "code")
        h = hits('''\
            from pty import (
                spawn,
            )
            spawn('fixture')
            ''')
        self.assertEqual((h.get(2), h.get(4)), ("code", "code"), h)

    def test_function_local_alias(self):
        h = hits('''\
            def f():
                import os as q
                return q.system('fixture')
            ''')
        self.assertEqual(h.get(3), "code", h)

    def test_alias_use_in_main_guard_true_body_is_main_guard(self):
        """The S11 main-guard semantics apply to resolved references too (true body only)."""
        h = hits('''\
            import os as o
            if __name__ == "__main__":
                o.system('fixture')
            else:
                o.system('fixture')
            ''')
        self.assertEqual((h.get(3), h.get(5)), ("main_guard", "code"), h)


class S12_B2_GateResolution(unittest.TestCase):
    """The real no_process_api_callers gate (image only: gates() reads the service sources under /app/service)."""

    class Cfg:
        workers, should_reload, log_config = 1, False, None

    def gate(self, src: str) -> dict:
        tmp = pathlib.Path(tempfile.mkdtemp(), "caller.py")
        tmp.write_text(textwrap.dedent(src), encoding="utf-8")
        return M.gates({str(tmp): ("service", "service/caller.py")}, self.Cfg())["no_process_api_callers"]

    def test_aliased_caller_fails_the_gate(self):
        g = self.gate('''\
            import os as os_alias
            def f():
                os_alias.system('fixture')
            ''')
        self.assertFalse(g["ok"])
        self.assertEqual(g["detail"]["callers"], ["service:service/caller.py:3"])

    def test_multiline_from_import_caller_fails_the_gate_once_per_line(self):
        g = self.gate('''\
            from os import (
                system,
            )
            system('fixture')
            ''')
        self.assertFalse(g["ok"])
        self.assertEqual(g["detail"]["callers"], ["service:service/caller.py:2", "service:service/caller.py:4"])

    def test_benign_alias_passes_the_gate(self):
        g = self.gate('''\
            import os as o
            def f():
                return o.path.join('a', o.getcwd())
            ''')
        self.assertEqual(g["detail"]["callers"], [])


class S12_B2_BenignStaysClean(unittest.TestCase):
    """Positive controls: the same modules used without a process API produce no hit (no false classification)."""

    def test_aliased_os_benign_attributes(self):
        self.assertEqual(hits('''\
            import os as o
            o.path.join('a', 'b')
            o.getpid()
            o.environ.get('X')
            ''', forms=tuple(M.FORMS)), {})

    def test_multiline_from_os_benign_names(self):
        self.assertEqual(hits('''\
            from os import (
                path,
                getpid,
            )
            path.join('a')
            ''', forms=tuple(M.FORMS)), {})

    def test_os_path_alias_is_not_os(self):
        self.assertEqual(hits('''\
            import os.path as osp
            osp.join('a', 'b')
            ''', forms=tuple(M.FORMS)), {})

    def test_text_mentions_are_not_code(self):
        h = hits('''\
            # os_alias.system('fixture') in a comment
            DOC = "from os import (system,)"
            ''')
        self.assertTrue(all(c == "text" for c in h.values()), h)


if __name__ == "__main__":
    unittest.main()
