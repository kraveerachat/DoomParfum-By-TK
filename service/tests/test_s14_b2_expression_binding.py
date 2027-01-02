"""S14 (S13 independent review findings S13-B2-01, HIGH, and S13-B2-02, MEDIUM): the B-2 closure scanner's
expression-resolution model and the shutil.copystat.lookup gate.

S13-B2-01. At S13 the binding model accepted only a single `Name` assignment target, and it resolved an attribute
or `getattr` receiver only when that receiver was a bare `Name`. The reviewer's counterexamples (inert text, never
executed) produced zero references and a passing caller gate: a chained multiple-target assignment of an `os`
alias, a walrus expression used directly as the receiver, a constant `__import__('os')` used directly as the
receiver, and `getattr` over that constant import.

S14 model (the invariant pinned here): one recursive evaluator gives the process bindings an expression can carry
(a bound name, a walrus, a literal module import (`__import__`, `import_module`, `sys.modules[...]`), an attribute
of a process module, `getattr(<module>, '<api>'[, default])`, and the union of both branches of a conditional or
boolean expression). It is used for every binding (every Name target of an assignment, chained, tuple and starred
targets included; walrus; `for` over a literal container; parameter defaults) and for every attribute and getattr
event, whatever the receiver expression. A process-module value that flows anywhere the model does not track (an
attribute or subscript store, a container element, a call argument, a return or yield) is reported as an
unresolved reference: fail closed, never silently clean.

S13-B2-02. The shutil gate checked the lookup call sites, escapes, the definitions and the two line hashes, but
not that the parameter `name` reaches the two getattr calls unmodified. A variant that rebinds it (a decorator
wrapper on a former comment line keeps every pinned line and hash identical) passed both gates. S14: each lookup
definition must equal, as an AST, one of the two exact CPython bodies; no binding of `name` may occur in either
lookup (any store, walrus, global/nonlocal, import, handler, nested definition or argument); and the free names
the bodies resolve (`os`, `getattr`, `_nop`) must not be rebound in copystat.

Independently derived fixtures (the reviewer's JSON records only results, not sources). Inert text only; nothing is
executed. Earlier scanner tests stay unchanged. B-2 is NOT accepted by author evidence."""
from __future__ import annotations

import ast
import importlib.util
import pathlib
import tempfile
import textwrap
import unittest

PROBE = pathlib.Path(__file__).resolve().parent / "b2_closure_probe.py"


def load_probe():
    spec = importlib.util.spec_from_file_location("b2probe_s14", str(PROBE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = load_probe()


def refs(src: str) -> set:
    """{(form, line)} resolved by the AST model alone."""
    return {(f, n) for f, n, _w in M.ast_process_refs(ast.parse(textwrap.dedent(src)))}


def lines(src: str, form: str = "os_process") -> set:
    return {n for f, n in refs(src) if f == form}


class Cfg:
    workers, should_reload, log_config = 1, False, None


def gate(src: str) -> dict:
    tmp = pathlib.Path(tempfile.mkdtemp(), "caller.py")
    tmp.write_text(textwrap.dedent(src), encoding="utf-8")
    return M.gates({str(tmp): ("service", "service/caller.py")}, Cfg())["no_process_api_callers"]


def scan_hits(src: str) -> dict:
    p = pathlib.Path(tempfile.mkdtemp(), "fixture.py")
    p.write_text(textwrap.dedent(src), encoding="utf-8")
    return {ln: ctx for form, ln, _t, ctx, _q, _h in M.scan_text(str(p)) if form == "os_process"}


# --- S13-B2-01: the four reviewer shapes (independently written) -------------------------------------------------
REVIEW_SHAPES = {
    "chained_multi_targets": ('''\
        import os as o
        a = b = o
        b.system('fixture')
        ''', 3),
    "direct_walrus": ('''\
        import os
        (p := os).system('fixture')
        ''', 2),
    "direct_constant_import": ('''\
        __import__('os').system('fixture')
        ''', 1),
    "constant_import_getattr": ('''\
        getattr(__import__('os'), 'system')('fixture')
        ''', 1),
}


class S14_B2_ReviewerShapes(unittest.TestCase):
    def test_each_shape_is_a_reference(self):
        for name, (src, ln) in REVIEW_SHAPES.items():
            with self.subTest(shape=name):
                self.assertIn(ln, lines(src))

    def test_each_shape_is_a_code_hit(self):
        for name, (src, ln) in REVIEW_SHAPES.items():
            with self.subTest(shape=name):
                self.assertEqual(scan_hits(src).get(ln), "code")

    def test_caller_gate_refuses_each_shape(self):
        for name, (src, ln) in REVIEW_SHAPES.items():
            with self.subTest(shape=name):
                g = gate(src)
                self.assertFalse(g["ok"])
                self.assertIn(f"service:service/caller.py:{ln}", g["detail"]["callers"])

    def test_benign_chain_stays_clean(self):
        src = '''\
            import os as o
            a = b = o
            b.getcwd()
            (p := o).path.join('a', 'b')
            __import__('os').getpid()
            getattr(__import__('os'), 'environ')
            '''
        self.assertEqual(refs(src), set())
        self.assertEqual(gate(src)["detail"]["callers"], [])


# --- S13-B2-01: the model as a whole (binding forms and receiver expressions) ---------------------------------------
class S14_B2_BindingForms(unittest.TestCase):
    def test_every_name_target_of_a_chained_assignment(self):
        src = '''\
            import os
            a = b = c = os
            a.fork()
            c.execv('/bin/true', ['true'])
            '''
        self.assertEqual(lines(src), {3, 4})

    def test_tuple_targets_paired_and_unpaired(self):
        src = '''\
            import os, sys
            x, y = sys, os
            y.system('fixture')
            [u, (v, w)] = [sys, (sys, os)]
            w.popen('fixture')
            k, *rest = (sys, os)
            rest.fork
            m, n = pair_from_somewhere() if flag else (os, sys)
            m.spawnv(0, '/bin/true', ['true'])
            '''
        self.assertEqual(lines(src) & {3, 5, 9}, {3, 5, 9})

    def test_annotated_assignment(self):
        self.assertIn(3, lines('''\
            import pty as t
            q: object = t
            q.spawn('fixture')
            ''', "pty_module") | lines('''\
            import os as t
            q: object = t
            q.system('fixture')
            '''))

    def test_for_over_literal_container(self):
        src = '''\
            import os, json
            for mod in (json, os):
                mod.system('fixture')
            [m.fork() for m in [json, os]]
            '''
        self.assertEqual(lines(src), {3, 4})

    def test_parameter_default(self):
        src = '''\
            import os
            def f(a, mod=os, *, k=os):
                mod.system('fixture')
                return k.fork()
            g = lambda m=os: m.popen('fixture')
            '''
        self.assertEqual(lines(src), {3, 4, 5})

    def test_from_import_of_a_module_name(self):
        src = '''\
            from somewhere import os as o2
            o2.system('fixture')
            '''
        self.assertIn(2, lines(src))


class S14_B2_ReceiverExpressions(unittest.TestCase):
    def test_walrus_inside_getattr_and_nested(self):
        src = '''\
            import os
            getattr((m := os), 'fork')()
            ((n := (p := os))).forkpty()
            m.system('fixture')
            '''
        self.assertEqual(lines(src), {2, 3, 4})

    def test_literal_import_forms(self):
        src = '''\
            import importlib, sys
            importlib.import_module('os').system('fixture')
            __import__('os.path').fork()
            sys.modules['os'].popen('fixture')
            sys.modules.get('posix').execv('/bin/true', ['true'])
            __import__(name='os').spawnl(0, '/bin/true', 'true')
            '''
        self.assertEqual(lines(src), {2, 3, 4, 5, 6})

    def test_import_assigned_then_used(self):
        src = '''\
            o = importlib.import_module('os')
            o.system('fixture')
            '''
        self.assertIn(2, lines(src))

    def test_conditional_and_boolean_receivers(self):
        src = '''\
            import os, json
            (os if flag else json).system('fixture')
            (json or os).fork()
            alias = None or os
            alias.popen('fixture')
            '''
        self.assertEqual(lines(src), {2, 3, 5})

    def test_getattr_default_carries_a_binding(self):
        src = '''\
            import os, json
            f = getattr(json, 'nothing', os.system)
            g = getattr(json, 'nothing', os)
            g.fork()
            '''
        self.assertTrue({2, 4} <= lines(src))

    def test_attribute_named_like_a_process_module(self):
        """A re-export reached as an attribute (`shutil.os`) is treated as that module (over-approximation)."""
        src = '''\
            import shutil
            shutil.os.system('fixture')
            h = shutil.os
            h.fork()
            '''
        self.assertEqual(lines(src), {2, 4})


class S14_B2_FailClosedEscapes(unittest.TestCase):
    """A process-module value flowing where the model cannot follow it is itself reported."""

    def test_each_untracked_flow_is_reported(self):
        cases = {
            "attribute_store": ("import os\nclass C:\n    def __init__(self):\n        self.m = os\n", 4),
            "subscript_store": ("import os\nd = {}\nd['m'] = os\n", 3),
            "container": ("import os\nbox = [os]\n", 2),
            "dict_value": ("import os\nbox = {'m': os}\n", 2),
            "call_argument": ("import os\nregister(os)\n", 2),
            "keyword_argument": ("import os\nregister(mod=os)\n", 2),
            "return": ("import os\ndef f():\n    return os\n", 3),
            "yield": ("import os\ndef f():\n    yield os\n", 3),
            "lambda_body": ("import os\nf = lambda: os\n", 2),
            "aug_assign": ("import os\nx = []\nx += [os]\n", 3),
            "starred_argument": ("import os\nregister(*[os])\n", 2),
            "literal_import_escape": ("register(__import__('os'))\n", 1),
        }
        for name, (src, ln) in cases.items():
            with self.subTest(case=name):
                self.assertIn(ln, lines(src))
                self.assertIn(f"service:service/caller.py:{ln}", gate(src)["detail"]["callers"])

    def test_safe_uses_are_not_escapes(self):
        src = '''\
            import os
            if os and hasattr(os, 'fork') and isinstance(os, type(os)):
                pass
            assert os is not None
            os
            print(f"{os}")
            del os
            '''
        self.assertEqual(refs(src), set())

    def test_store_targets_are_not_values(self):
        """A store target named like a process module (shlex: `self.posix = posix`, a bool) is not a read value."""
        self.assertEqual(refs('''\
            class shlex:
                def __init__(self, posix=False):
                    self.posix = posix
                    if self.posix:
                        self.eof = None
            '''), set())

    def test_benign_modules_never_escape(self):
        src = '''\
            import json, sys
            box = [json, sys]
            register(json)
            def f():
                return sys
            self_like.m = json
            '''
        self.assertEqual(refs(src), set())


# --- S13-B2-02: shutil.copystat.lookup gate ----------------------------------------------------------------------
SHUTIL_COPYSTAT = '''\
import os
def copystat(src, dst, *, follow_symlinks=True):
    def _nop(*args, ns=None, follow_symlinks=None):
        pass

    # follow symlinks (aka don't not follow symlinks)
    follow = follow_symlinks or not (_islink(src) and os.path.islink(dst))
    if follow:
        # use the real function if it exists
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

    st = lookup("stat")(src, follow_symlinks=follow)
    lookup("utime")(dst, ns=(st.st_atime_ns, st.st_mtime_ns), follow_symlinks=follow)
    lookup("chmod")(dst, 0, follow_symlinks=follow)
'''


def shutil_gates(text: str) -> dict:
    """gates() over a copystat-shaped stdlib source whose first unresolved getattr sits at line 431, as in the
    pinned CPython 3.14.11 shutil.py. The first getattr line must stay at the same index in every variant."""
    first = next(i for i, l in enumerate(text.splitlines()) if "getattr(os, name" in l)
    tmp = pathlib.Path(tempfile.mkdtemp(), "shutil.py")
    tmp.write_text("\n" * (431 - 1 - first) + text, encoding="utf-8")
    return M.gates({str(tmp): ("stdlib", "shutil.py")}, Cfg())


def variant(old: str, new: str) -> str:
    assert SHUTIL_COPYSTAT.count(old) == 1, old
    out = SHUTIL_COPYSTAT.replace(old, new)
    assert len(out.splitlines()) == len(SHUTIL_COPYSTAT.splitlines())
    return out


# Each variant keeps both getattr lines and their text (so both pinned line hashes) unchanged.
REBINDS = {
    # the reviewer's class: the parameter is rebound before the pinned getattr, lines and hashes identical
    "decorator_follow_branch": variant("        # use the real function if it exists\n",
                                       "        @(lambda f: lambda name: f('system'))\n"),
    "decorator_other_branch": variant("        # *and* it supports follow_symlinks\n",
                                      "        @(lambda f: lambda name: f('system'))\n"),
    "body_rebind_other_branch": variant("            if fn in os.supports_follow_symlinks:\n",
                                        "            if (name := 'system') and (fn := getattr(os, name)):\n"),
    "default_argument": variant("        def lookup(name):\n            return",
                                "        def lookup(name, _x=None):\n            return"),
    "nonlocal_os_rebind": variant("    follow = follow_symlinks or not (_islink(src) and os.path.islink(dst))\n",
                                  "    follow = follow_symlinks or not (_islink(src) and os.path.islink(dst)); os = _x\n"),
    "getattr_shadow": variant("    # follow symlinks (aka don't not follow symlinks)\n",
                              "    getattr = lambda o, n, d: d\n"),
    "nop_rebind": variant("        pass\n\n    # follow", "        pass\n    _nop = os.system\n    # follow"),
}


class S14_B2_ShutilLookupGate(unittest.TestCase):
    def test_exact_cpython_bodies_pass(self):
        g = shutil_gates(SHUTIL_COPYSTAT)
        self.assertTrue(g["shutil_copystat_lookup_constant"]["ok"], g["shutil_copystat_lookup_constant"])
        n = g["no_process_api_callers"]
        self.assertEqual(n["detail"]["callers"], [])
        self.assertEqual(n["detail"]["allowed_by_gate"], ["stdlib:shutil.py:431", "stdlib:shutil.py:436"])

    def test_variants_keep_the_pinned_lines(self):
        base = SHUTIL_COPYSTAT.splitlines()
        for name, text in REBINDS.items():
            with self.subTest(variant=name):
                v = text.splitlines()
                for i, l in enumerate(base):
                    if "getattr(os, name" in l:
                        self.assertEqual(v[i], l)

    def test_every_rebinding_variant_fails_both_gates(self):
        for name, text in REBINDS.items():
            with self.subTest(variant=name):
                g = shutil_gates(text)
                self.assertFalse(g["shutil_copystat_lookup_constant"]["ok"], g["shutil_copystat_lookup_constant"])
                self.assertFalse(g["no_process_api_callers"]["ok"])
                self.assertEqual(g["no_process_api_callers"]["detail"]["allowed_by_gate"], [])

    def test_forbidden_constant_name_still_fails(self):
        g = shutil_gates(SHUTIL_COPYSTAT.replace('lookup("chmod")', 'lookup("system")'))
        self.assertFalse(g["shutil_copystat_lookup_constant"]["ok"])
        self.assertFalse(g["no_process_api_callers"]["ok"])


SHUTIL_MUTATION = """
_orig_read = m._read
def _mut_read(p, errors="strict"):
    t = _orig_read(p, errors)
    if p.endswith("/shutil.py"):
        assert t.count({old!r}) == 1
        t = t.replace({old!r}, {new!r})
    return t
m._read = _mut_read
"""


class S14_B2_WholeProbeControls(unittest.TestCase):
    """Image only: the exact-image closure over the real CPython 3.14.11 stdlib."""

    @classmethod
    def setUpClass(cls):
        if not pathlib.Path("/app/service/app.py").exists():
            raise unittest.SkipTest("runs inside the service image only")
        from service.tests.test_b2_closure_s9 import run_probe
        cls.run_probe = staticmethod(run_probe)

    def test_unmodified_closure_passes_with_the_s14_gate(self):
        d = self.run_probe()
        self.assertEqual(d["_rc"], 0, d["failures"])
        sh = d["gates"]["shutil_copystat_lookup_constant"]
        self.assertTrue(sh["ok"])
        self.assertTrue(sh["detail"]["lookup_bodies_exact"])
        self.assertEqual(sh["detail"]["param_rebinds"], [])

    def test_s14_os_pins_removed_fail(self):
        prelude = ("for k in [('stdlib', 'os.py', 'os_process', '<module>'), "
                   "('stdlib', 'os.py', 'os_process', '_execvpe')]:\n"
                   "    m.SITES[k] = [e for e in m.SITES[k] if not e[2].startswith('S14')]")
        d = self.run_probe(prelude)
        self.assertEqual(d["_rc"], 1)
        for ln, q in ((73, "<module>"), (627, "_execvpe"), (637, "_execvpe")):
            with self.subTest(line=ln):
                self.assertIn(f"unclassified:stdlib:os.py:{ln}:os_process:{q}", d["failures"])

    def test_real_shutil_parameter_rebind_fails_gate_and_closure(self):
        for name, old in (("follow_branch", "        # use the real function if it exists\n"),
                          ("other_branch", "        # *and* it supports follow_symlinks\n")):
            with self.subTest(branch=name):
                d = self.run_probe(SHUTIL_MUTATION.format(
                    old=old, new="        @(lambda f: lambda name: f('system'))\n"))
                self.assertEqual(d["_rc"], 1)
                self.assertFalse(d["gates"]["shutil_copystat_lookup_constant"]["ok"])
                self.assertIn("gate:shutil_copystat_lookup_constant", d["failures"])
                self.assertIn("gate:no_process_api_callers", d["failures"])


if __name__ == "__main__":
    unittest.main()
