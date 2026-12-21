"""S13 (S12 independent review finding S12-B2-01, HIGH): the B-2 closure scanner's import and symbol-binding model.

At S12 `ast_process_refs` kept ONE binding per name for the whole module (the last one walked): a name bound to a
process module in one place and to another module elsewhere (a main-guard re-import, a second function, a sibling
`from` import, an assignment) lost the earlier binding, and a process-API use through it was not reported. The
reviewer's counterexample: `import os as p`, a guarded `import pty as p`, then `p.system('fixture')` at module level;
only the guarded import line was returned, so the closure and the no_process_api_callers gate both passed.

S13 binding model (the invariant these tests pin): a name maps to the SET of every process binding it receives
anywhere in the module (import, import-as, from-import incl. multi-line and `as`, star import, a plain assignment
`x = <bound name>` / `x = <module>.<api>` / `x = getattr(<module>, '<api>')` / `x = __import__('<module>')`,
propagated to a fixed point), scope- and order-insensitive; a use is reported when ANY binding makes it a process
API (union, over-approximating). An unresolvable attribute access on a bound process module
(`getattr(<module>, <non-constant>)`) is reported too: unresolved means fail closed, never silently clean.

Independently derived fixtures (not copied from the reviewer's output): the reviewer's main-guard collision, the
two-function collision, sibling from-import / module-alias collisions, assignment and getattr rebinding, the
reverse binding order and the else branch. Negative controls: the same names bound only to benign targets stay
clean. Inert text fixtures only; nothing is executed. The S11/S12 scanner tests stay unchanged. B-2 is NOT accepted
by author evidence; the exact-image closure is re-run separately."""
from __future__ import annotations

import ast
import importlib.util
import pathlib
import tempfile
import textwrap
import unittest

PROBE = pathlib.Path(__file__).resolve().parent / "b2_closure_probe.py"


def load_probe():
    spec = importlib.util.spec_from_file_location("b2probe_s13", str(PROBE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = load_probe()


def hits(src: str, forms=("os_process", "pty_module")) -> dict:
    """{line: context} of every hit of the given forms (scanned as a loaded source would be)."""
    p = pathlib.Path(tempfile.mkdtemp(), "fixture.py")
    p.write_text(textwrap.dedent(src), encoding="utf-8")
    return {ln: ctx for form, ln, _t, ctx, _q, _h in M.scan_text(str(p)) if form in forms}


def refs(src: str) -> set:
    """{(form, line)} resolved by the AST binding model alone."""
    return {(f, n) for f, n, _w in M.ast_process_refs(ast.parse(textwrap.dedent(src)))}


class Cfg:
    workers, should_reload, log_config = 1, False, None


def gate(src: str) -> dict:
    tmp = pathlib.Path(tempfile.mkdtemp(), "caller.py")
    tmp.write_text(textwrap.dedent(src), encoding="utf-8")
    return M.gates({str(tmp): ("service", "service/caller.py")}, Cfg())["no_process_api_callers"]


REVIEWER = '''\
    import os as p
    if __name__ == "__main__":
        import pty as p
    p.system('fixture')
    '''


class S13_B2_ReviewerCounterexample(unittest.TestCase):
    def test_module_level_use_after_guarded_rebinding_is_a_code_hit(self):
        self.assertEqual(hits(REVIEWER, forms=("os_process",)).get(4), "code")
        self.assertIn(("os_process", 4), refs(REVIEWER))

    def test_gate_rejects_it(self):
        g = gate(REVIEWER)
        self.assertFalse(g["ok"])
        self.assertIn("service:service/caller.py:4", g["detail"]["callers"])

    def test_reverse_order_and_else_branch(self):
        src = '''\
            if __name__ == "__main__":
                import pty as p
            else:
                import os as p
            p.system('fixture')
            p.spawn('fixture')
            '''
        r = refs(src)
        self.assertIn(("os_process", 5), r)
        self.assertIn(("pty_module", 6), r)


class S13_B2_CollisionClass(unittest.TestCase):
    def test_two_function_collision(self):
        src = '''\
            def a():
                import os as p
                return p.system('fixture')
            def b():
                import pty as p
                return p.spawn('fixture')
            '''
        r = refs(src)
        self.assertIn(("os_process", 3), r)
        self.assertIn(("pty_module", 6), r)
        g = gate(src)
        self.assertEqual(g["detail"]["callers"], ["service:service/caller.py:3", "service:service/caller.py:6"])

    def test_function_alias_then_benign_module_alias_elsewhere(self):
        """A later binding to a non-process module must not hide the process binding."""
        src = '''\
            def a():
                import os as p
                return p.fork()
            import json as p
            p.dumps({})
            '''
        self.assertIn(("os_process", 3), refs(src))

    def test_sibling_from_import_collision(self):
        src = '''\
            from os import system as run
            def g():
                from pty import spawn as run
                return run('fixture')
            run('fixture')
            '''
        r = refs(src)
        for ln in (4, 5):
            with self.subTest(line=ln):
                self.assertIn(("os_process", ln), r)
                self.assertIn(("pty_module", ln), r)

    def test_module_alias_and_name_alias_share_a_name(self):
        src = '''\
            import os as x
            def h():
                from pty import fork as x
                return x()
            x.execv('/bin/true', ['true'])
            '''
        r = refs(src)
        self.assertIn(("pty_module", 4), r)
        self.assertIn(("os_process", 5), r)

    def test_posix_and_os_collision(self):
        src = '''\
            import posix as m
            def f():
                import pty as m
            m.posix_spawn('/bin/true', ['true'], {})
            '''
        self.assertIn(("os_process", 4), refs(src))


class S13_B2_AssignmentAndDynamicRebinding(unittest.TestCase):
    def test_module_assigned_to_another_name(self):
        src = '''\
            import os
            q = os
            q.system('fixture')
            '''
        self.assertEqual(hits(src, forms=("os_process",)).get(3), "code")

    def test_api_assigned_to_a_name(self):
        src = '''\
            import os as o
            run = o.popen
            run('fixture')
            '''
        r = refs(src)
        self.assertIn(("os_process", 2), r)
        self.assertIn(("os_process", 3), r)

    def test_chained_assignment_reaches_fixed_point(self):
        src = '''\
            c = b
            b = a
            import os as a
            c.fork()
            '''
        self.assertIn(("os_process", 4), refs(src))

    def test_getattr_constant_and_unresolved(self):
        src = '''\
            import os as o
            f = getattr(o, 'system')
            f('fixture')
            name = 'sys' + 'tem'
            getattr(o, name)('fixture')
            '''
        r = refs(src)
        for ln in (2, 3, 5):
            with self.subTest(line=ln):
                self.assertIn(("os_process", ln), r)

    def test_dunder_import_constant_module(self):
        src = '''\
            p = __import__('pty')
            p.spawn('fixture')
            '''
        self.assertIn(("pty_module", 2), refs(src))

    def test_walrus_binding(self):
        src = '''\
            import os
            if (z := os):
                z.forkpty()
            '''
        self.assertIn(("os_process", 3), refs(src))


class S13_B2_NegativeControls(unittest.TestCase):
    """The same names bound only to benign targets stay clean; benign getattr constants stay clean."""

    def test_benign_collisions_stay_clean(self):
        self.assertEqual(refs('''\
            import json as p
            def f():
                import re as p
                return p.compile('x')
            p.dumps({})
            '''), set())

    def test_os_alias_benign_attributes_with_rebinding(self):
        self.assertEqual(refs('''\
            import os as p
            def f():
                import pty as p
                return p.openpty()
            p.getpid()
            q = p
            q.path.join('a', 'b')
            getattr(p, 'environ')
            '''), set())

    def test_non_process_dunder_import(self):
        self.assertEqual(refs('''\
            j = __import__('json')
            j.dumps({})
            '''), set())

    def test_benign_gate_passes(self):
        g = gate('''\
            import os as p
            def f():
                import pty as p
                return p.openpty()
            p.getcwd()
            ''')
        self.assertEqual(g["detail"]["callers"], [])



# S14: the second lookup body is now the exact CPython 3.14.11 body (it was `fn = …; return fn`), because the S14
# gate (S13-B2-02) accepts only the two exact lookup definitions; the getattr lines stay at 431 and 436.
SHUTIL_SHAPE = """\
import os
def copystat(src, dst, *, follow_symlinks=True):
    def _nop(*args, ns=None, follow_symlinks=None):
        pass
    follow = follow_symlinks
    if follow:
        def lookup(name):
            return getattr(os, name, _nop)
    else:
        # use the real function only if it exists
        # *and* it supports follow_symlinks
        def lookup(name):
            fn = getattr(os, name, _nop)
            if fn in os.supports_follow_symlinks:
                return fn
            return _nop
    st = lookup("stat")(src)
    lookup("utime")(dst)
    lookup(%s)(dst)
"""


def shutil_gates(arg: str = '"chmod"', pad: int = 0, extra: str = "") -> dict:
    """gates() over a shutil-shaped stdlib source whose unresolved getattr lines sit at 431 and 436 (as in the
    pinned CPython 3.14.11 shutil.py), with the third lookup argument and an optional extra tail varied."""
    body = SHUTIL_SHAPE % arg + extra
    lines = body.splitlines()
    first = next(i for i, l in enumerate(lines) if "getattr(os, name" in l)      # line index of the 1st getattr
    text = "\n" * (431 - 1 - first) + body
    tmp = pathlib.Path(tempfile.mkdtemp(), "shutil.py")
    tmp.write_text(text, encoding="utf-8")
    g = M.gates({str(tmp): ("stdlib", "shutil.py")}, Cfg())
    return g


class S13_B2_ShutilLookupGate(unittest.TestCase):
    """The one loaded unresolved site (shutil.copystat.lookup) is accepted only through its machine-checked gate."""

    def test_constant_non_process_names_pass_and_lines_are_allowed_exactly(self):
        g = shutil_gates()
        self.assertTrue(g["shutil_copystat_lookup_constant"]["ok"], g["shutil_copystat_lookup_constant"])
        n = g["no_process_api_callers"]
        self.assertEqual(n["detail"]["callers"], [])
        self.assertEqual(n["detail"]["allowed_by_gate"], ["stdlib:shutil.py:431", "stdlib:shutil.py:436"])

    def test_process_name_through_lookup_fails(self):
        g = shutil_gates('"system"')
        self.assertFalse(g["shutil_copystat_lookup_constant"]["ok"])
        self.assertFalse(g["no_process_api_callers"]["ok"])
        self.assertIn("stdlib:shutil.py:431", g["no_process_api_callers"]["detail"]["callers"])

    def test_non_constant_name_fails(self):
        self.assertFalse(shutil_gates("name_var")["shutil_copystat_lookup_constant"]["ok"])

    def test_escaping_lookup_fails(self):
        g = shutil_gates(extra="    leaked = lookup\n")
        self.assertFalse(g["shutil_copystat_lookup_constant"]["ok"])
        self.assertFalse(g["no_process_api_callers"]["ok"])

    def test_not_loaded_is_not_ok(self):
        g = M.gates({}, Cfg())
        self.assertFalse(g["shutil_copystat_lookup_constant"]["ok"])
        self.assertEqual(g["no_process_api_callers"]["detail"]["allowed_by_gate"], [])



class S13_B2_WholeProbeControls(unittest.TestCase):
    """Image only: the exact-image closure fails when the shutil pin is removed or its gate cannot hold."""

    @classmethod
    def setUpClass(cls):
        if not pathlib.Path("/app/service/app.py").exists():
            raise unittest.SkipTest("runs inside the service image only")
        from service.tests.test_b2_closure_s9 import run_probe
        cls.run_probe = staticmethod(run_probe)

    def test_shutil_pin_removed_fails(self):
        d = self.run_probe("del m.SITES[('stdlib', 'shutil.py', 'os_process', 'copystat.lookup')]")
        self.assertEqual(d["_rc"], 1)
        self.assertIn("unclassified:stdlib:shutil.py:431:os_process:copystat.lookup", d["failures"])
        self.assertIn("unclassified:stdlib:shutil.py:436:os_process:copystat.lookup", d["failures"])

    def test_gate_broken_fails(self):
        # treat chmod as a process API: the gate no longer holds, so its pin and the caller gate both fail
        d = self.run_probe("m.OS_PROC_ATTRS = m.OS_PROC_ATTRS | {'chmod'}")
        self.assertEqual(d["_rc"], 1)
        self.assertFalse(d["gates"]["shutil_copystat_lookup_constant"]["ok"])
        self.assertIn("gate:no_process_api_callers", d["failures"])


if __name__ == "__main__":
    unittest.main()
