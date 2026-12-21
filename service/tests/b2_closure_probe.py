"""B-2 dependency-closure probe (Stack ADR r4 §4.6; Post-PR42 consolidated review, B-2 "complete resolved-closure
scan"). Run INSIDE an image, read-only mounted, no network:

    docker run --rm --network none -v <this file>:/probe/b2.py:ro --entrypoint python <image> -B -I /probe/b2.py

It is evidence for the independent B-2 review, not an acceptance. Four parts, one JSON document on stdout, exit 1 on
any failure:

1. Package-file completeness. For every installed distribution, every RECORD path must exist and match its
   RECORD SHA-256 (a missing path is a FAILURE, never skipped), and every file under the site-packages directory
   must be claimed by some RECORD (an unclaimed file is a failure).
2. Reference forms. Every Python source of every distribution (AnyIO and pip included, not excluded) and every
   standard-library module the service loads is scanned for the process-creation forms the contract names:
   AnyIO `run_process`/`open_process`, `subprocess`, `_posixsubprocess`, `os.system`/`popen`/`exec*`/`spawn*`/
   `posix_spawn*`/`fork*`/`forkpty`, `pty`, `multiprocessing`, asyncio `create_subprocess_*`/`subprocess_exec`/
   `subprocess_shell`, and `ctypes.util.find_library` (the E-SUB-1 route).
3. Native modules. Every ELF shared object shipped by a distribution is parsed (no external tool) and its
   undefined dynamic symbols are checked for exec*/fork/vfork/clone/posix_spawn*/system/popen imports.
4. Reachability. The runtime import closure is measured in this process by importing exactly what
   `service.app.main()` imports, through `uvicorn.Config(...).load()` with main()'s fixed arguments. A hit in a
   loaded module is classified by context derived from tokens and the AST (comment/string text, import statement,
   `__main__` block) or else by an exact pin in SITES below (file, form, enclosing qualname, line number and line
   hash), whose gate, if cited, must exist and pass; an unpinned loaded code hit, a pin not observed exactly once,
   an import that fails or a source that cannot be read is a failure. Hits in modules outside the closure are listed as
   `not_loaded`.
"""
from __future__ import annotations

import ast
import base64
import hashlib
import io
import importlib.metadata as md
import json
import os
import re
import struct
import sys
import sysconfig
import tokenize

sys.path.insert(0, "/app")
FORMS = {
    "anyio_process_api": re.compile(r"\b(run_process|open_process)\b"),
    "subprocess_module": re.compile(r"\b_?(posix)?subprocess\b(?!_)"),
    "os_process": re.compile(r"\bos\.(system|popen|exec[lv]p?e?|spawn[lv]p?e?|posix_spawnp?|fork|forkpty)\b"
                             r"|\bfrom\s+os\s+import\s+[^\n]*\b(system|popen|exec[lv]p?e?|spawn[lv]p?e?|posix_spawnp?|fork|forkpty)\b"),
    "pty_module": re.compile(r"\bimport\s+pty\b|\bfrom\s+pty\s+import\b|\bpty\.(spawn|fork)\b"),
    "multiprocessing": re.compile(r"\bmultiprocessing\b"),
    "asyncio_subprocess": re.compile(r"\bcreate_subprocess_(exec|shell)\b|\bsubprocess_(exec|shell)\b"),
    "find_library": re.compile(r"\bfind_library\b"),
    "process_pool": re.compile(r"\bProcessPoolExecutor\b|\bconcurrent\.futures\.process\b"),   # S10 (NB2-03)
}
# S10 (NB2-03) caller check; S11 (S10-B2-01): also every os-level process API named by the os_process form and the
# pty spawners (os.system, os.exec*, os.spawn*, os.fork, os.forkpty), not only the subprocess family
PROCESS_API = re.compile(
    r"\bcreate_subprocess_(exec|shell)\s*\(|\.subprocess_(exec|shell)\s*\(|\bos\.popen\s*\("
    r"|\bsubprocess\.(Popen|run|call|check_call|check_output|getoutput|getstatusoutput)\s*\("
    r"|\b(run|open)_process\s*\(|\bget_subprocess\s*\(|\b_cleanup_tests\s*\(|\bProcessPoolExecutor\s*\("
    r"|\bspawnv_passfds\s*\(|\bposix_spawnp?\s*\(|\bfork_exec\s*\("
    r"|\bos\.(system|exec[lv]p?e?|spawn[lv]p?e?|fork|forkpty)\s*\(|\bpty\.(spawn|fork)\s*\(")
# S12 (S11-B2-01, HIGH): the line regexes above miss ordinary static import syntax that rebinds a named process API:
# `import os as o` + `o.system(...)`, a parenthesised or continued multi-line `from os import (system,)` + `system(...)`,
# `from os import *`. AST resolution of straightforward imports and aliases closes that gap (module-wide and
# scope-insensitive, so it over-reports rather than under-reports); arbitrary dynamic programs (getattr, importlib,
# exec) stay out of scope, as the accepted exclusion contract allows. Every resolved reference is a `code` hit (or
# `main_guard` inside the true body of a main guard) and must therefore be a reviewed, pinned site or the closure
# fails; the no_process_api_callers gate uses the same resolution.
OS_PROC_ATTRS = frozenset({
    "system", "popen", "execl", "execle", "execlp", "execlpe", "execv", "execve", "execvp", "execvpe",
    "spawnl", "spawnle", "spawnlp", "spawnlpe", "spawnv", "spawnve", "spawnvp", "spawnvpe",
    "posix_spawn", "posix_spawnp", "fork", "forkpty"})
PROC_MODULES = {"os": ("os_process", OS_PROC_ATTRS), "posix": ("os_process", OS_PROC_ATTRS),
                "pty": ("pty_module", frozenset({"spawn", "fork"}))}


def _import_target(value):
    """`__import__('os')` / `importlib.import_module('os')` (one constant argument naming a process module) -> 'os'."""
    if isinstance(value, ast.Call) and value.args and isinstance(value.args[0], ast.Constant) \
            and value.args[0].value in PROC_MODULES:
        f = value.func
        if (isinstance(f, ast.Name) and f.id in ("__import__", "import_module")) or \
                (isinstance(f, ast.Attribute) and f.attr == "import_module"):
            return value.args[0].value
    return None


def ast_process_refs(tree) -> list:
    """S12 (S11-B2-01): [(form, line, what)] for every reference to a named process API reached through import
    syntax: an attribute of a module alias (`import os as o; o.system`), a name bound by `from os|posix|pty import`
    (single- or multi-line, with or without `as`; the binding line itself and every later use), and any name of the
    API after a star import from those modules. Pure over the parsed module.

    S13 (S12-B2-01, HIGH): the binding model. A name maps to the SET of every process binding it receives anywhere
    in the module, never to the last one walked: ('mod', m) for a process module, ('api', m, attr) for a process
    API. Sources: import / import-as, from-import (any layout, `as`), and plain single-name assignment or walrus
    whose value is a bound name, `<bound module>.<api>`, `getattr(<bound module>, '<api>')` or
    `__import__`/`import_module('<module>')`, propagated to a fixed point. Scope, order, control flow and later
    rebinding to other values are ignored, so a use is reported when ANY binding makes it a process API (union,
    over-approximation). `getattr(<bound module>, <non-constant>)` cannot be resolved and is reported (fail closed).
    Out of scope, as the accepted exclusion contract allows: attribute/container stores (`self.x = os`), calls
    returning modules, exec/eval and cross-module re-exports (a re-export's own `from os import ...` line is itself a
    reported site that must be a reviewed pin)."""
    bind: dict = {}
    star: set = set()
    refs = []

    def add(name, target) -> bool:
        s = bind.setdefault(name, set())
        if target in s:
            return False
        s.add(target)
        return True

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                top = a.name.split(".")[0]
                if a.asname is None and top in PROC_MODULES:
                    add(top, ("mod", top))               # `import os` / `import os.path` binds `os`
                elif a.asname is not None and a.name in PROC_MODULES:
                    add(a.asname, ("mod", a.name))       # `import os as o` (not `import os.path as p`)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module in PROC_MODULES:
            form, attrs = PROC_MODULES[node.module]
            for a in node.names:
                if a.name == "*":
                    star.add(node.module)
                    refs.append((form, node.lineno, f"from {node.module} import *"))
                elif a.name in attrs:
                    add(a.asname or a.name, ("api", node.module, a.name))
                    refs.append((form, getattr(a, "lineno", node.lineno), f"from {node.module} import {a.name}"))

    def mods(expr):
        return {t[1] for t in bind.get(expr.id, ()) if t[0] == "mod"} if isinstance(expr, ast.Name) else set()

    def value_targets(value) -> set:
        """Process bindings a single assigned value carries (empty when none)."""
        if isinstance(value, ast.Name):
            return set(bind.get(value.id, ()))
        if isinstance(value, ast.Attribute):
            return {("api", m, value.attr) for m in mods(value.value) if value.attr in PROC_MODULES[m][1]}
        m = _import_target(value)
        if m is not None:
            return {("mod", m)}
        if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "getattr" \
                and len(value.args) >= 2 and isinstance(value.args[1], ast.Constant):
            return {("api", m, value.args[1].value) for m in mods(value.args[0])
                    if value.args[1].value in PROC_MODULES[m][1]}
        return set()

    assigns = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            assigns.append((node.targets[0].id, node.value))
        elif isinstance(node, (ast.AnnAssign, ast.NamedExpr)) and isinstance(node.target, ast.Name) \
                and node.value is not None:
            assigns.append((node.target.id, node.value))
    changed = True
    while changed:                                       # fixed point: every binding set only grows, finitely
        changed = False
        for name, value in assigns:
            for target in value_targets(value):
                changed |= add(name, target)

    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            for m in sorted(mods(node.value)):
                if node.attr in PROC_MODULES[m][1]:
                    refs.append((PROC_MODULES[m][0], node.lineno, f"{m}.{node.attr} via {node.value.id}"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "getattr" \
                and len(node.args) >= 2:
            for m in sorted(mods(node.args[0])):
                a = node.args[1]
                if not isinstance(a, ast.Constant) or a.value in PROC_MODULES[m][1]:
                    what = a.value if isinstance(a, ast.Constant) else "<unresolved>"
                    refs.append((PROC_MODULES[m][0], node.lineno, f"getattr({m}, {what})"))
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            for t in sorted(bind.get(node.id, ())):
                if t[0] == "api":
                    refs.append((PROC_MODULES[t[1]][0], node.lineno, f"{t[1]}.{t[2]} via {node.id}"))
            for m in sorted(star):
                if node.id in PROC_MODULES[m][1]:
                    refs.append((PROC_MODULES[m][0], node.lineno, f"{m}.{node.id} via *"))
    return sorted(set(refs))


NATIVE = re.compile(r"^(exec[lv]p?e?|execvpe|fexecve|fork|vfork|_Fork|clone3?|posix_spawnp?|system|popen)$")

SITES: dict = {   # S11: 12 stdlib asyncio pins relocated for CPython 3.14.11 (identical line text and qualname,
                  # derived from the probe's stale/unclassified evidence), one vanished pin removed. S10 (NB2-02/03): every loaded code site, by (dist, file, form, qualname) -> (class, gate, reason,
                  # {(line, sha256(line.strip())[:16])}); discovered with --discover, reviewed site by site
    ('anyio', 'anyio/__init__.py', 'anyio_process_api', '<module>'): [
        ('definition', 'no_process_api_callers', 'AnyIO process API re-export under `if TYPE_CHECKING or not install_lazy_importer()`; lazily imported, module not loaded (gate)',
         frozenset([(83, '98ae76ee7d94a821'), (84, '94748f262d3c014c')])),
    ],
    ('psycopg', 'psycopg/pq/_pq_ctypes.py', 'find_library', '<module>'): [
        ('esub1', None, 'libc lookup at psycopg import; the measured E-SUB-1 route',
         frozenset([(32, '71788fa4c9646732')])),
    ],
    ('psycopg', 'psycopg/pq/misc.py', 'find_library', 'find_libpq_full_path'): [
        ('gated', 'platform_linux', 'win32 / darwin branches of find_libpq_full_path',
         frozenset([(55, '4582e2e7f556aa57'), (59, '93b5859a99baf029')])),
        ('esub1', None, 'libpq lookup at psycopg import (linux branch); the measured E-SUB-1 route',
         frozenset([(74, '52d407a46dae15b1')])),
    ],
    ('psycopg', 'psycopg/pq/misc.py', 'subprocess_module', 'find_libpq_full_path'): [
        ('gated', 'platform_linux', 'darwin pg_config fallback: `import subprocess as sp` and its sp.check_output (line 67)',
         frozenset([(65, '32902ddf5600c477')])),
    ],
    ('stdlib', 'asyncio/__init__.py', 'subprocess_module', '<module>'): [
        ('inert', None, 'star re-export of asyncio.subprocess names at import',
         frozenset([(19, '3070a72858f69aaa')])),
        ('inert', None, 'subprocess.__all__ name re-export at import; creates no process',
         frozenset([(37, '8d9d88d10a1fbaa1')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'asyncio_subprocess', 'BaseEventLoop.subprocess_exec'): [
        ('definition', 'no_process_api_callers', 'event-loop API; process only when called',
         frozenset([(1795, 'f4fae616b6764b91')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'asyncio_subprocess', 'BaseEventLoop.subprocess_shell'): [
        ('definition', 'no_process_api_callers', 'event-loop API; process only when called',
         frozenset([(1759, '80edf4e997d2a908')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'subprocess_module', 'BaseEventLoop._log_subprocess'): [
        ('inert', None, 'constant comparison in a debug-log helper',
         frozenset([(1750, '90d94afb643f617f')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'subprocess_module', 'BaseEventLoop.subprocess_exec'): [
        ('definition', 'no_process_api_callers', 'event-loop API; process only when called',
         frozenset([(1796, '606728d973900a7d'), (1797, 'a1d116df99666491')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'subprocess_module', 'BaseEventLoop.subprocess_shell'): [
        ('definition', 'no_process_api_callers', 'event-loop API; process only when called',
         frozenset([(1760, 'b16bb7c6709540ba'), (1761, '92118b606cd51011'), (1762, 'dc8e66ad6bd99833')])),
    ],
    ('stdlib', 'asyncio/base_events.py', 'subprocess_module', '_format_pipe'): [
        ('inert', None, 'constant comparison in a repr helper',
         frozenset([(81, '248f1729f08d8d0c'), (83, 'f22ca041038b7cce')])),
    ],
    ('stdlib', 'asyncio/base_subprocess.py', 'subprocess_module', 'BaseSubprocessTransport.__init__'): [
        ('definition', 'no_process_api_callers', 'transport constructor; runs only under a subprocess_exec/shell call',
         frozenset([(30, '82fcc01d9d493aea'), (32, '4789c947fd811a5f'), (34, 'eeefbbfe0740e1b2')])),
    ],
    ('stdlib', 'asyncio/events.py', 'asyncio_subprocess', 'AbstractEventLoop.subprocess_exec'): [
        ('definition', 'no_process_api_callers', 'abstract event-loop API signature',
         frozenset([(575, 'a154c6bcee7ecd23')])),
    ],
    ('stdlib', 'asyncio/events.py', 'asyncio_subprocess', 'AbstractEventLoop.subprocess_shell'): [
        ('definition', 'no_process_api_callers', 'abstract event-loop API signature',
         frozenset([(568, '80edf4e997d2a908')])),
    ],
    ('stdlib', 'asyncio/events.py', 'subprocess_module', 'AbstractEventLoop.subprocess_exec'): [
        ('definition', 'no_process_api_callers', 'abstract event-loop API signature',
         frozenset([(576, 'b16bb7c6709540ba'), (577, '92118b606cd51011'), (578, 'dc8e66ad6bd99833')])),
    ],
    ('stdlib', 'asyncio/events.py', 'subprocess_module', 'AbstractEventLoop.subprocess_shell'): [
        ('definition', 'no_process_api_callers', 'abstract event-loop API signature',
         frozenset([(569, 'b16bb7c6709540ba'), (570, '92118b606cd51011'), (571, 'dc8e66ad6bd99833')])),
    ],
    ('stdlib', 'asyncio/subprocess.py', 'asyncio_subprocess', 'create_subprocess_exec'): [
        ('definition', 'no_process_api_callers', 'asyncio API; process only when called',
         frozenset([(219, 'c2812df82a3fab12'), (225, '0ffab7e04fb996e5')])),
    ],
    ('stdlib', 'asyncio/subprocess.py', 'asyncio_subprocess', 'create_subprocess_shell'): [
        ('definition', 'no_process_api_callers', 'asyncio API; process only when called',
         frozenset([(207, '620889f9487bbaf9'), (212, '1a416f04808f9e43')])),
    ],
    ('stdlib', 'asyncio/subprocess.py', 'subprocess_module', '<module>'): [
        ('inert', None, 'PIPE/STDOUT/DEVNULL constant aliases',
         frozenset([(12, '69016f40ce5bf196'), (13, '09524bb7c4aa6992'), (14, '28e3d98fdc23b412')])),
    ],
    ('stdlib', 'asyncio/unix_events.py', 'subprocess_module', '_UnixSubprocessTransport._start'): [
        ('definition', 'no_process_api_callers', 'unix subprocess transport start; runs only under a subprocess_exec/shell call',
         frozenset([(851, '71fc808e5732f090'), (858, 'aaebb56517cf3817')])),
    ],
    ('stdlib', 'concurrent/futures/__init__.py', 'process_pool', '__getattr__'): [
        ('definition', 'no_process_api_callers', 'lazy ProcessPoolExecutor attribute (name stays visible after its plain import); process only when constructed',
         frozenset([(51, '832f42a9e290fdfa'), (55, 'c34c5de7841f62e4')])),
    ],
    # S11 (CPython 3.14.11): the darwin/ios module-level `CDLL(find_library("c"))` site (3.14.10 line 152,
    # b77aa7796de94a5b) no longer exists; 3.14.11 has `ctypes.CDLL(None)` there (no form match). Pin removed.
    ('stdlib', 'ctypes/util.py', 'find_library', 'find_library'): [
        ('gated', 'platform_linux', 'find_library definitions for nt/darwin/aix/emscripten/bsd/sunos branches',
         frozenset([(55, '643c078f81ec6530'), (137, '643c078f81ec6530'), (174, '643c078f81ec6530'), (189, '643c078f81ec6530'), (318, '643c078f81ec6530'), (377, '5dcce3eed2ca78fb')])),
        ('esub1', None, 'linux find_library definition; reached only via the E-SUB-1 route',
         frozenset([(438, '643c078f81ec6530')])),
    ],
    ('stdlib', 'ctypes/util.py', 'find_library', 'test'): [
        ('gated', 'ctypes_util_test_main_only', 'ctypes.util.test(), called only from its __main__ block',
         frozenset([(459, '29556ff8a73a6f72'), (463, '0976d7c94dddfec9'), (464, '155fb283ceb02c9c'), (465, '00b03184177ca92c'), (480, '026a722215d75748'), (485, '1c8aec2b6688490f'), (486, '8ab70038ab0f102a'), (487, '5488a74aedc013dd'), (488, '28dffd4560fd2353'), (492, '6b9afe75dd81fd3f')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', '_findLib_crle'): [
        ('gated', 'platform_linux', 'sunos5 crle branch',
         frozenset([(355, 'b2e48e83433f71a9'), (356, '92118b606cd51011'), (357, 'b44c01abc4cb6d6a')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', '_findLib_gcc'): [
        ('gated', 'esub1_ldconfig_resolves', 'gcc fallback; not reached when ldconfig resolves both E-SUB-1 names',
         frozenset([(236, 'b2e48e83433f71a9'), (237, '92118b606cd51011'), (238, 'c93f7a5497fcb3c9')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', '_findLib_ld'): [
        ('gated', 'esub1_ldconfig_resolves', 'ld fallback; not reached when ldconfig resolves both E-SUB-1 names',
         frozenset([(423, '40bd072b3449623d'), (424, '0f19fdaf13e360d1')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', '_findSoname_ldconfig'): [
        ('esub1', None, 'ldconfig -p: the child process E-SUB-1 measures',
         frozenset([(401, '63286c625e1e528e'), (402, 'e8aa2d225536147a'), (403, 'b44c01abc4cb6d6a'), (404, '92118b606cd51011')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', '_get_soname'): [
        ('gated', 'platform_linux', 'sunos5 dump branch',
         frozenset([(271, 'ccf8777175a4a220'), (272, '92118b606cd51011'), (273, '0b4a3bd05f63b7db')])),
        ('gated', 'esub1_ldconfig_resolves', 'objdump fallback; linux find_library returns at _findSoname_ldconfig for both E-SUB-1 names',
         frozenset([(293, '700df050f08434fa'), (294, '92118b606cd51011'), (295, '0b4a3bd05f63b7db')])),
    ],
    ('stdlib', 'ctypes/util.py', 'subprocess_module', 'find_library'): [
        ('gated', 'platform_linux', 'bsd ldconfig -r branch',
         frozenset([(324, 'fbf288b99252e66f'), (325, '92118b606cd51011'), (326, '0b4a3bd05f63b7db')])),
    ],
    ('stdlib', 'logging/config.py', 'multiprocessing', '_is_queue_like_object'): [
        ('gated', 'no_dictconfig_queue', 'dictConfig queue-handler helper',
         frozenset([(506, '14a967e675840b33')])),
    ],
    ('stdlib', 'multiprocessing/process.py', 'multiprocessing', '_ParentProcess.is_alive'): [
        ('inert', None, '`from multiprocessing.connection import wait` in _ParentProcess methods (a wait primitive)',
         frozenset([(381, '11b36b8164915b58')])),
    ],
    ('stdlib', 'multiprocessing/process.py', 'multiprocessing', '_ParentProcess.join'): [
        ('inert', None, '`from multiprocessing.connection import wait` in _ParentProcess methods (a wait primitive)',
         frozenset([(392, '11b36b8164915b58')])),
    ],
    ('stdlib', 'multiprocessing/util.py', 'multiprocessing', '_cleanup_tests'): [
        ('definition', 'no_process_api_callers', 'test-suite cleanup helper; no loaded caller (gate)',
         frozenset([(607, 'bd7e38b83d6de091'), (611, '83439ade43475705')])),
    ],
    ('stdlib', 'multiprocessing/util.py', 'subprocess_module', '<module>'): [
        ('inert', None, 'imports subprocess._args_from_interpreter_flags, a pure argv helper',
         frozenset([(17, '3daf4e321c5cb09b')])),
    ],
    ('stdlib', 'multiprocessing/util.py', 'subprocess_module', 'spawnv_passfds'): [
        ('definition', 'no_process_api_callers', 'spawn helper; process only when called',
         frozenset([(582, '41839cdf174b9e0a')])),
    ],
    ('stdlib', 'os.py', 'subprocess_module', 'popen'): [
        ('definition', 'no_process_api_callers', 'os.popen; process only when called',
         frozenset([(1032, 'd309dc0ed7b9943c'), (1034, '92118b606cd51011'), (1038, 'd309dc0ed7b9943c'), (1040, 'b16bb7c6709540ba')])),
    ],
    ('stdlib', 'os.py', 'os_process', '<module>'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os builds its process API from the posix C module by star import at import; creates no process',
         frozenset([(55, 'e58b1a2653d666ff')])),
    ],
    ('stdlib', 'os.py', 'os_process', '_execvpe'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): exec helper selects os.execve/os.execv for the exec*p* wrappers; process only when called; no loaded non-defining caller (gate)',
         frozenset([(619, '4644e3a982627f44'), (622, '0a5d5c2713c5f0a2')])),
    ],
    ('stdlib', 'os.py', 'os_process', '_spawnvef'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): spawn helper forks inside the spawn* wrappers; process only when called; no loaded non-defining caller (gate)',
         frozenset([(898, 'e0edf3b3dcaa2eba')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'execl'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.execl wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(572, '9a60ec496c4dd674')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'execle'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.execle wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(580, 'de869c66b7ed0431')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'execlp'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.execlp wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(587, 'f3dff92065c2b3d8')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'execlpe'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.execlpe wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(596, '5934e2c6acc7f76e')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnl'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnl wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(975, '5aea845c6517a792')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnle'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnle wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(986, '92247dcfaead6d16')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnlp'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnlp wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(1003, '7eeb1a9f285e3ac3')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnlpe'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnlpe wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(1014, 'e6fc7fe34aa2b913')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnv'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnv wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(926, '85518bf133494b4a')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnve'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnve wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(936, 'ea72e75be1bb4183')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnvp'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnvp wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(948, 'a87f5a29a36132d2')])),
    ],
    ('stdlib', 'os.py', 'os_process', 'spawnvpe'): [
        ('definition', 'no_process_api_callers', 'S12 (S11-B2-01 AST resolution): os.spawnvpe wrapper body; process only when called; no loaded non-defining caller (gate)',
         frozenset([(958, 'e6c07a773365da9a')])),
    ],
    ('stdlib', 'platform.py', 'subprocess_module', '_Processor.from_subprocess'): [
        ('gated', 'no_platform_spawning_callers', 'platform helpers that spawn; no loaded caller',
         frozenset([(922, '4007e6d2b4b243d5'), (924, 'b44c01abc4cb6d6a'), (928, '49110380096dafc6')])),
    ],
    ('stdlib', 'platform.py', 'subprocess_module', '_syscmd_file'): [
        ('gated', 'no_platform_spawning_callers', 'platform helpers that spawn; no loaded caller',
         frozenset([(755, '55686cb9855e7b1a'), (756, 'b44c01abc4cb6d6a'), (758, '49110380096dafc6')])),
    ],
    ('stdlib', 'platform.py', 'subprocess_module', '_syscmd_ver'): [
        ('gated', 'no_platform_spawning_callers', 'platform helpers that spawn; no loaded caller',
         frozenset([(304, 'b1adb5badc56ba6e'), (305, 'e8aa2d225536147a'), (306, 'b44c01abc4cb6d6a'), (310, 'f7b8c2082e5e651b')])),
    ],
    ('stdlib', 'shutil.py', 'os_process', 'copystat.lookup'): [
        ('gated', 'shutil_copystat_lookup_constant', 'S13 (S12-B2-01 binding model): `getattr(os, name, _nop)` with a non-constant name is unresolved and reported fail-closed; every caller of copystat\'s nested lookup passes a constant non-process os name (stat/utime/chmod/chflags) and lookup never escapes (gate)',
         frozenset([(431, '7416850f94a05062'), (436, 'bc9d0ec529a43dba')])),
    ],
    ('stdlib', 'socketserver.py', 'os_process', 'ForkingMixIn.process_request'): [
        ('gated', 'no_forking_server', 'ForkingMixIn; no loaded user',
         frozenset([(617, '583cc311db6dd26a')])),
    ],
    ('stdlib', 'subprocess.py', 'os_process', 'Popen._posix_spawn'): [
        ('definition', 'no_process_api_callers', 'Popen internals; process only when Popen is called',
         frozenset([(1819, 'c70bd70b3ef0b640')])),
    ],
    ('stdlib', 'subprocess.py', 'subprocess_module', '<module>'): [
        ('definition', 'no_process_api_callers', 'Popen internals; process only when Popen is called',
         frozenset([(106, '966645f1d9abfc94')])),
    ],
    ('stdlib', 'uuid.py', 'subprocess_module', '_get_command_stdout'): [
        ('gated', 'no_uuid1_getnode_callers', 'getnode helpers; no loaded uuid1/getnode caller',
         frozenset([(443, '72f5825e984f06aa'), (444, '92118b606cd51011'), (445, 'b44c01abc4cb6d6a'), (451, '7057e48b687921d5')])),
    ],
    ('uvicorn', 'uvicorn/_subprocess.py', 'multiprocessing', '<module>'): [
        ('gated', 'uvicorn_single_process', 'SpawnProcess import for get_subprocess (multi-process / reload only)',
         frozenset([(12, '5526c8a7af6179b9')])),
        ('inert', None, 'reducer registration and spawn-context object at import; no process (E-SUB-1 measured)',
         frozenset([(17, 'f82e7a910c5c69f2'), (18, 'e7a8e18bf583f6f5')])),
    ],
    ('uvicorn', 'uvicorn/supervisors/basereload.py', 'subprocess_module', '<module>'): [
        ('gated', 'uvicorn_single_process', 'reload supervisor; not used with reload off',
         frozenset([(14, 'dbb3d1c5b9be4c07')])),
    ],
    ('uvicorn', 'uvicorn/supervisors/multiprocess.py', 'multiprocessing', '<module>'): [
        ('gated', 'uvicorn_single_process', 'multi-worker supervisor; not used with workers=1',
         frozenset([(9, '0a3efff29f764123')])),
    ],
    ('uvicorn', 'uvicorn/supervisors/multiprocess.py', 'subprocess_module', '<module>'): [
        ('gated', 'uvicorn_single_process', 'multi-worker supervisor; not used with workers=1',
         frozenset([(13, 'dbb3d1c5b9be4c07')])),
    ],
}

IMPORT_FAILURES: list = []
READ_FAILURES: list = []
ATTRIBUTE_IMPORTS: list = []     # S10 round 2 (NB2-01): `from pkg import name` skips, reported and compared exactly
SERVICE_ROOT = "/app/service"    # S10 round 2 (R2-01): the service's own runtime sources are scanned and gated too
# Every `from pkg import name` of the service runtime files whose name is an attribute (not a submodule) of the
# already-imported parent: reviewed exactly; an unreviewed or vanished entry is a probe failure.
ATTRIBUTE_IMPORTS_REVIEWED = frozenset({
    'authlib.oauth2.rfc7636.create_s256_code_challenge',
    'dataclasses.dataclass',
    'dataclasses.field',
    'fastapi.FastAPI',
    'fastapi.Request',
    'joserfc.jwk.RSAKey',
    'service.config.LIBPQ_VERSION_FLOOR',
    'service.config.SEARCH_PATH',
    'service.config.SERVER_VERSION_FLOOR',
    'service.config.load_config_file',
    'service.principal.activation.ActivationError',
    'service.principal.activation.ActivationManager',
    'service.principal.admission.AuthAdmission',
    'service.principal.admission.ReadAdmission',
    'service.principal.audit.AuditRing',
    'service.principal.audit.Diagnostics',
    'service.principal.audit.configure_framework_logging',
    'service.principal.backchannel.BackChannel',
    'service.principal.backchannel.BackChannelError',
    'service.principal.backchannel.build_tls_context',
    'service.principal.broker.Broker',
    'service.principal.clock.MonotonicClock',
    'service.principal.errors.MAX_ERROR_BYTES',
    'service.principal.errors.STATUS',
    'service.principal.errors.SafeError',
    'service.principal.errors.error_body',
    'service.principal.oidc.AuthTransactions',
    'service.principal.oidc.CallbackControl',
    'service.principal.oidc.REQUEST_DEADLINE_MS',
    'service.principal.oidc.parse_start_body',
    'service.principal.oidc.run_with_deadline',
    'service.principal.primitive.Authority',
    'service.principal.proof.FetchFailure',
    'service.principal.proof.ProofError',
    'service.principal.proof.ProviderCache',
    'service.principal.proof.ProviderConfig',
    'service.principal.proof.parse_token_response',
    'service.principal.proof.validate_proof',
    'service.principal.session.Session',
    'service.principal.session.SessionStore',
    'service.principal.session.verifier_of',
    'service.principal.strict_json.StrictJSONError',
    'service.principal.strict_json.check_closed',
    'service.principal.strict_json.parse_strict',
    'service.principal.strict_json.parse_timestamp',
    'starlette.exceptions.HTTPException',
    'starlette.responses.Response',
})


def service_files() -> list:
    """The service runtime files (S10 round 2): app.py, config.py and principal/*.py under SERVICE_ROOT."""
    import glob
    return [os.path.join(SERVICE_ROOT, "app.py"), os.path.join(SERVICE_ROOT, "config.py"),
            *sorted(glob.glob(os.path.join(SERVICE_ROOT, "principal", "*.py")))]
# Allowed unclaimed site-packages files (exact): CPython's own placeholder, installed by the interpreter.
UNCLAIMED_ALLOWED = {"README.txt"}


def _read(path: str, errors: str = "strict") -> str:
    with open(path, encoding="utf-8", errors=errors) as fh:
        return fh.read()


def site_dirs() -> list:
    return sorted({sysconfig.get_paths()["purelib"], sysconfig.get_paths()["platlib"]})


def completeness() -> dict:
    claimed, missing, mismatch, dists = set(), [], [], {}
    for d in md.distributions():
        name = d.metadata["Name"].lower().replace("_", "-")
        rows = d.files or []
        dists[name] = {"version": d.version, "files": len(rows)}
        if not rows:
            missing.append(f"{name}:RECORD")
        for f in rows:
            p = os.path.realpath(str(d.locate_file(f)))
            claimed.add(p)
            if not os.path.exists(p):
                missing.append(f"{name}:{f}")
                continue
            if f.hash is not None:
                with open(p, "rb") as fh:
                    got = base64.urlsafe_b64encode(hashlib.new(f.hash.mode, fh.read()).digest()).rstrip(b"=").decode()
                if got != f.hash.value:
                    mismatch.append(f"{name}:{f}")
            elif not str(f).endswith(("RECORD", ".pyc")):
                mismatch.append(f"{name}:{f}:unhashed")
    unclaimed = []
    for root in site_dirs():
        for dirpath, _dirs, files in os.walk(root):
            for fn in files:
                p = os.path.realpath(os.path.join(dirpath, fn))
                if p not in claimed:
                    unclaimed.append(os.path.relpath(p, root))
    return {"distributions": dict(sorted(dists.items())), "missing": sorted(missing), "hash_mismatch": sorted(mismatch),
            "unclaimed": sorted(unclaimed)}


def file_owner() -> dict:
    owner = {}
    for d in md.distributions():
        name = d.metadata["Name"].lower().replace("_", "-")
        for f in d.files or []:
            owner[os.path.realpath(str(d.locate_file(f)))] = (name, str(f).replace("\\", "/"))
    return owner


def runtime_imports() -> list:
    """Every absolute import statement (top level AND deferred inside functions) of the runtime files
    app.py, config.py and principal/*.py: the complete set the service code can import."""
    import ast
    files = service_files()
    mods = []
    for f in files:
        for node in ast.walk(ast.parse(_read(f))):
            if isinstance(node, ast.Import):
                mods += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module and node.module != "__future__":
                mods.append(node.module)
                mods += [node.module + "." + a.name for a in node.names]
    return sorted(set(mods))


def runtime_closure() -> set:
    """Import every runtime import, then let uvicorn resolve main()'s fixed protocol/loop/lifespan arguments."""
    import importlib
    failed = []
    for name in runtime_imports():
        parent, _, attr = name.rpartition(".")
        if parent and parent in sys.modules and hasattr(sys.modules[parent], attr) \
                and not isinstance(getattr(sys.modules[parent], attr), type(sys)):
            ATTRIBUTE_IMPORTS.append(name)   # `from pkg import attribute`, not a submodule: reported, compared exactly
            continue
        try:
            importlib.import_module(name)
        except Exception as exc:  # noqa: BLE001 - recorded, and a failure of the probe (S10, NB2-01)
            failed.append(f"{name}:{type(exc).__name__}")
    IMPORT_FAILURES.extend(failed)
    import uvicorn
    import uvicorn.server  # noqa: F401  (uvicorn.run -> Server(config).run())

    async def asgi(scope, receive, send):  # the app object does not change which modules uvicorn loads
        return None
    cfg = uvicorn.Config(asgi, host="127.0.0.1", port=0, http="h11", loop="asyncio", workers=1, lifespan="on",
                         access_log=False, log_config=None, server_header=False, date_header=False)
    cfg.load()
    return {os.path.realpath(m.__file__) for m in list(sys.modules.values())
            if getattr(m, "__file__", None) and os.path.exists(m.__file__)}, cfg


def _code_only(text: str) -> dict:
    """S10 (NB2-02/03): per line, the code text with comments and string-literal contents blanked (tokenize), so
    a match that exists only in a comment, docstring or string table is derived, not asserted, to be `text`."""
    lines = text.splitlines()
    canvas = {i: [" "] * len(l) for i, l in enumerate(lines, 1)}
    skip = {tokenize.COMMENT, tokenize.STRING, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT,
            tokenize.ENCODING, tokenize.ENDMARKER}
    skip |= {getattr(tokenize, n) for n in ("FSTRING_MIDDLE", "TSTRING_MIDDLE") if hasattr(tokenize, n)}
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type in skip or tok.start[0] != tok.end[0]:
            continue
        row = canvas.get(tok.start[0])
        if row is not None:
            row[tok.start[1]:tok.end[1]] = list(tok.string)
    return {i: "".join(c) for i, c in canvas.items()}


def _plain_import(code_line: str, pat) -> bool:
    """S10: a single-line import after which every use of a matched name stays spelled with that name, so the
    form keeps matching it: `import a, b` (no `as`), or `from m import x, y` (no `as`) where the form does not match
    the source module m. `from subprocess import Popen` (a bare `Popen(` would no longer match), any `as` alias,
    a star import, a parenthesised or continued import, or a `;` compound is NOT plain and must be pinned."""
    m = re.fullmatch(r"\s*(?:import\s+(?P<a>[\w., ]+)|from\s+(?P<m>[\w.]+)\s+import\s+(?P<b>[\w, ]+))\s*",
                     code_line)
    if not m or re.search(r"\bas\b", code_line):
        return False
    if m.group("a") is not None:
        return True
    if pat.search(m.group("m")):
        return False
    # S11 (S10-B2-01): `from os import system` matches the form only through the module-qualified spelling; a bare
    # `system(` afterwards would not match it, so such an import is NOT plain (it must be a reviewed, pinned site).
    names = [n.strip() for n in m.group("b").split(",") if n.strip()]
    return all(pat.search(n) or not pat.search(f"from {m.group('m')} import {n}") for n in names)


def _is_main_guard(test) -> bool:
    """S11 (S10-B2-01): exactly `__name__ == "__main__"` (either operand order): one comparison, operator ast.Eq.
    Any other comparison (`!=`, `is`, chained, a compound `and`/`or` test) is not a main guard."""
    if not (isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.Eq)
            and len(test.comparators) == 1):
        return False
    a, b = test.left, test.comparators[0]
    def is_name(x):
        return isinstance(x, ast.Name) and x.id == "__name__"
    def is_main(x):
        return isinstance(x, ast.Constant) and x.value == "__main__"
    return (is_name(a) and is_main(b)) or (is_main(a) and is_name(b))


def _contexts(text: str) -> tuple:
    """Per line: the innermost enclosing def/class qualname ('<module>' at top level) and whether the line lies in
    an `if __name__ == "__main__":` block (never executed when the module is imported)."""
    tree = ast.parse(text)
    spans, main = [], set()

    def walk(node, prefix):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                q = f"{prefix}.{ch.name}" if prefix else ch.name
                spans.append((ch.lineno, ch.end_lineno, q))
                walk(ch, q)
            else:
                if isinstance(ch, ast.If) and _is_main_guard(ch.test) and ch.body:
                    # S11 (S10-B2-01): only the TRUE body is main-only; the `if` line itself (its test runs on
                    # import) and the `else`/`elif` branch (which runs on import) stay ordinary code
                    main.update(range(ch.body[0].lineno, (ch.body[-1].end_lineno or ch.body[-1].lineno) + 1))
                walk(ch, prefix)
    walk(tree, "")

    def qual(ln):
        best = None
        for a, b, q in spans:
            if a <= ln <= b and (best is None or a >= best[0]):
                best = (a, q)
        return best[1] if best else "<module>"
    return qual, main


def scan_text(path: str) -> list:
    """Every line matching a FORM, with its derived context. S10 (NB2-01): an unreadable or undecodable source is
    a recorded failure, never an empty result."""
    try:
        with open(path, "rb") as fh:
            text = fh.read().decode("utf-8")
        code = _code_only(text)
        qual, main = _contexts(text)
    except (OSError, UnicodeDecodeError, SyntaxError, tokenize.TokenError, ValueError) as exc:
        READ_FAILURES.append(f"{path}:{type(exc).__name__}")
        return []
    hits = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for form, pat in FORMS.items():
            if pat.search(line):
                cl = code.get(lineno, "")
                if not pat.search(cl):
                    ctx = "text"
                elif _plain_import(cl, pat):
                    ctx = "import"   # see _plain_import; the imported module's own code is scanned when loaded
                elif lineno in main:
                    ctx = "main_guard"
                else:
                    ctx = "code"
                hits.append((form, lineno, line.strip()[:160], ctx, qual(lineno),
                             hashlib.sha256(line.strip().encode()).hexdigest()[:16]))
    # S12 (S11-B2-01): references the line forms cannot see (aliases, multi-line imports, star imports)
    seen = {(h[0], h[1]) for h in hits if h[3] != "text"}
    lines = text.splitlines()
    for form, lineno, _what in ast_process_refs(ast.parse(text)):
        if (form, lineno) in seen:
            continue
        seen.add((form, lineno))
        line = lines[lineno - 1] if 0 < lineno <= len(lines) else ""
        hits.append((form, lineno, line.strip()[:160], "main_guard" if lineno in main else "code", qual(lineno),
                     hashlib.sha256(line.strip().encode()).hexdigest()[:16]))
    return sorted(hits, key=lambda h: (h[1], h[0]))


def elf_undefined(path: str) -> list:
    """Undefined dynamic symbols of an ELF64 little-endian shared object (SHT_DYNSYM + linked string table)."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] != b"\x7fELF" or data[4] != 2 or data[5] != 1:
        return ["<not ELF64LE>"]
    shoff, = struct.unpack_from("<Q", data, 0x28)
    shentsize, shnum = struct.unpack_from("<HH", data, 0x3A)
    secs = [struct.unpack_from("<IIQQQQIIQQ", data, shoff + i * shentsize) for i in range(shnum)]
    out = []
    for s in secs:
        if s[1] != 11:      # SHT_DYNSYM
            continue
        off, size, link, entsize = s[4], s[5], s[6], s[9]
        stroff = secs[link][4]
        for i in range(1, size // entsize):
            name, _info, _other, shndx = struct.unpack_from("<IBBH", data, off + i * entsize)
            if shndx == 0:
                end = data.index(b"\0", stroff + name)
                out.append(data[stroff + name:end].decode("ascii", "replace").split("@")[0])
    return sorted(set(out))


def _callers(loaded_sources: dict, pattern: str, exclude: tuple) -> list:
    pat, out = re.compile(pattern), []
    for p, (dist, rel) in loaded_sources.items():
        if rel in exclude:
            continue
        for lineno, line in enumerate(_read(p, "replace").splitlines(), 1):
            if pat.search(line) and not line.lstrip().startswith("#"):
                out.append(f"{dist}:{rel}:{lineno}")
    return out


def gates(loaded_sources: dict, cfg) -> dict:
    """Machine-checked evidence for every `gated` class. Each value: {"ok": bool, "detail": ...}."""
    app_src = _read(os.path.join(SERVICE_ROOT, "app.py"))
    g = {}
    g["platform_linux"] = {"ok": sys.platform == "linux", "detail": sys.platform}
    c = _callers(loaded_sources, r"\bdictConfig\b|QueueHandler|QueueListener", ("logging/config.py", "logging/handlers.py",
                                                                             "logging/__init__.py"))
    allowed = {f"uvicorn:uvicorn/config.py:{n}" for n in (398, 402, 413)}   # all under `if log_config is not None`
    g["no_dictconfig_queue"] = {"ok": set(c) <= allowed and cfg.log_config is None and "log_config=None" in app_src,
                                "detail": {"callers": c, "allowed_pinned": sorted(allowed),
                                           "resolved_log_config": cfg.log_config}}
    c = _callers(loaded_sources, r"\bplatform\.(architecture|processor|win32_ver|uname)\(|\.processor\b",
                 ("platform.py",))
    g["no_platform_spawning_callers"] = {"ok": not c, "detail": c}
    c = _callers(loaded_sources, r"Forking(MixIn|TCPServer|UDPServer|UnixStreamServer|UnixDatagramServer)",
                 ("socketserver.py",))
    g["no_forking_server"] = {"ok": not c, "detail": c}
    c = _callers(loaded_sources, r"\buuid1\(|\bgetnode\(|_get_command_stdout", ("uuid.py",))
    allowed = {"pydantic:pydantic/types.py:1201"}                           # UUID1 docstring example
    g["no_uuid1_getnode_callers"] = {"ok": set(c) <= allowed, "detail": {"callers": c, "allowed_pinned": sorted(allowed)}}
    authlib = sorted(m for m in sys.modules if m == "authlib" or m.startswith("authlib."))
    non_authlib = {p: o for p, o in loaded_sources.items() if not o[1].startswith("authlib/")}
    c = _callers(non_authlib, r"\bOAuth2Client\b|\bfetch_token\b|authlib\.integrations", ())
    svc_imports = sorted(m for m in runtime_imports() if m.startswith("authlib"))
    g["authlib_pkce_only"] = {"ok": not c and svc_imports == ["authlib.oauth2.rfc7636",
                                                              "authlib.oauth2.rfc7636.create_s256_code_challenge"],
                              "detail": {"service_authlib_imports": svc_imports, "client_callers": c,
                                         "loaded_by_package_init": [m for m in authlib if "client" in m],
                                         "note": "GHSA-2c3j-qwxw-7hg9 concerns OAuth2Client.fetch_token"}}
    # S10: the linux find_library route stops at _findSoname_ldconfig for the two E-SUB-1 names, so its gcc/ld/objdump
    # fallbacks are not reached (this probe process itself runs the two ldconfig lookups, like the psycopg import)
    import ctypes.util as cu
    found = {n: cu._findSoname_ldconfig(n) for n in ("c", "pq")}
    g["esub1_ldconfig_resolves"] = {"ok": all(found.values()), "detail": found}
    # S10: ctypes.util.test() is called only from that module's `if __name__ == "__main__":` block and by no loaded module
    src = _read(cu.__file__)
    _q, main_lines = _contexts(src)
    calls = [n.lineno for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call)
             and isinstance(n.func, ast.Name) and n.func.id == "test"]
    ext = _callers(loaded_sources, r"\butil\.test\(|from\s+ctypes\.util\s+import[^\n]*\btest\b", ("ctypes/util.py",))
    g["ctypes_util_test_main_only"] = {"ok": bool(calls) and all(c in main_lines for c in calls) and not ext,
                                       "detail": {"calls": calls, "external": ext}}
    # S10 (NB2-03): a `definition` site creates a process only when its API is called; no loaded module outside
    # those defining files calls one, and no process-pool / fork-server / pty module is loaded
    api = PROCESS_API
    defining = {("uvicorn", r) for r in ("uvicorn/_subprocess.py", "uvicorn/supervisors/basereload.py",
                                         "uvicorn/supervisors/multiprocess.py")}
    defining |= {("stdlib", r) for r in ("asyncio/base_events.py", "asyncio/events.py", "asyncio/subprocess.py", "asyncio/unix_events.py",
                "asyncio/base_subprocess.py", "concurrent/futures/__init__.py", "os.py", "subprocess.py",
                "multiprocessing/util.py", "ctypes/util.py", "platform.py", "uuid.py", "socketserver.py",
                "logging/config.py")}
    # S13 (S12-B2-01): the binding model reports `getattr(<os>, <non-constant>)` fail-closed. shutil.copystat's nested
    # lookup(name) is the only such loaded site; it is accepted only while this AST gate proves every lookup call
    # passes one constant non-process os name, lookup never escapes as a value, and the unresolved getattr lines are
    # exactly inside it. The two exact lines are then allowed in no_process_api_callers below; nothing else is.
    sh = [p for p, o in loaded_sources.items() if o == ("stdlib", "shutil.py")]
    sh_detail: dict = {"loaded": bool(sh)}
    sh_ok = False
    if sh:
        sh_text = _read(sh[0])
        sh_tree = ast.parse(sh_text)
        sh_qual, _m = _contexts(sh_text)
        unresolved = sorted({n for _f, n, w in ast_process_refs(sh_tree) if w.endswith("<unresolved>)")})
        funcs = {id(n.func) for n in ast.walk(sh_tree) if isinstance(n, ast.Call)}
        names, escapes = [], []
        for n in ast.walk(sh_tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "lookup":
                a = n.args
                names.append(a[0].value if len(a) == 1 and not n.keywords and isinstance(a[0], ast.Constant)
                             and isinstance(a[0].value, str) else None)
            elif isinstance(n, ast.Name) and n.id == "lookup" and isinstance(n.ctx, ast.Load) and id(n) not in funcs:
                escapes.append(n.lineno)
        defs = sorted(sh_qual(n.lineno) + "|" + ",".join(x.arg for x in n.args.args) for n in ast.walk(sh_tree)
                      if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == "lookup")
        sh_ok = (unresolved == [431, 436] and all(sh_qual(n) == "copystat.lookup" for n in unresolved)
                 and bool(names) and all(isinstance(x, str) and x not in OS_PROC_ATTRS for x in names)
                 and not escapes and defs == ["copystat.lookup|name", "copystat.lookup|name"])
        sh_detail.update({"unresolved_getattr_lines": unresolved, "lookup_names": names, "escapes": escapes,
                          "lookup_defs": defs})
    g["shutil_copystat_lookup_constant"] = {"ok": sh_ok, "detail": sh_detail}
    sh_allowed = {"stdlib:shutil.py:431", "stdlib:shutil.py:436"} if sh_ok else set()
    c = []
    for p, (dist, rel) in loaded_sources.items():
        if (dist, rel) in defining:
            continue
        text = _read(p)
        code = _code_only(text)
        lines = {n for n, line in code.items() if api.search(line)}
        try:                                             # S12 (S11-B2-01): aliased / multi-line / star references
            lines |= {n for _f, n, _w in ast_process_refs(ast.parse(text))}
        except SyntaxError:
            c.append(f"{dist}:{rel}:unparsable")
        c += [f"{dist}:{rel}:{n}" for n in sorted(lines)]   # one entry per line (regex and AST may both hit it)
    banned = sorted(m for m in ("concurrent.futures.process", "multiprocessing.pool", "multiprocessing.popen_fork",
                                "multiprocessing.popen_spawn_posix", "multiprocessing.popen_forkserver",
                                "multiprocessing.forkserver", "pty", "anyio._core._subprocesses") if m in sys.modules)
    allowed_c = sorted(set(c) & sh_allowed)
    c = [x for x in c if x not in sh_allowed]
    g["no_process_api_callers"] = {"ok": not c and not banned, "detail": {"callers": c, "banned_loaded": banned,
                                                                         "allowed_by_gate": allowed_c}}
    single = (cfg.workers == 1 and not cfg.should_reload and "workers=1" in app_src
              and not re.search(r"\breload\s*=", app_src))
    g["uvicorn_single_process"] = {"ok": single, "detail": {"workers": cfg.workers, "reload": cfg.should_reload}}
    return g


def main() -> int:
    failures = []
    comp = completeness()
    comp["unclaimed_allowed"] = sorted(set(comp["unclaimed"]) & UNCLAIMED_ALLOWED)
    comp["unclaimed"] = sorted(set(comp["unclaimed"]) - UNCLAIMED_ALLOWED)
    for k in ("missing", "hash_mismatch", "unclaimed"):
        if comp[k]:
            failures.append(f"completeness:{k}")
    owner = file_owner()
    loaded, cfg = runtime_closure()
    stdlib = os.path.realpath(sysconfig.get_paths()["stdlib"])
    hits, native = [], {}
    sources = {p: o for p, o in owner.items() if p.endswith(".py")}
    for p in sorted(loaded):
        if p.startswith(stdlib + os.sep) and p.endswith(".py") and "site-packages" not in p:
            sources[p] = ("stdlib", os.path.relpath(p, stdlib).replace("\\", "/"))
    for f in service_files():                # S10 round 2 (R2-01): the service's own code, always scanned
        sources[os.path.realpath(f)] = ("service", os.path.relpath(f, SERVICE_ROOT).replace("\\", "/"))
    seen: dict = {}
    gates_used: set = set()
    for p, (dist, rel) in sorted(sources.items(), key=lambda kv: kv[1]):
        for form, lineno, line, ctx, qual, sha in scan_text(p):
            is_loaded = p in loaded or dist == "service"
            key = (dist, rel, form, qual)
            gate_name = None
            if ctx == "text":       # S10: derived from tokens, not asserted
                cls = ("text", "match only inside a comment or string literal (tokenize)")
            elif ctx == "import":
                cls = ("import", "import statement; the imported module's code is scanned when loaded")
            elif ctx == "main_guard":
                cls = ("gated", "inside `if __name__ == \"__main__\":` (AST); never executed when imported")
            else:                   # S10 (NB2-02/03): exact code site: file, form, qualname, line number and hash
                cls = None
                for klass_, gate_, reason_, pins_ in SITES.get(key, ()):
                    if (lineno, sha) in pins_:
                        cls, gate_name = (klass_, reason_), gate_
                if cls is not None and is_loaded:
                    seen[(key, lineno, sha)] = seen.get((key, lineno, sha), 0) + 1
                    if gate_name is not None:
                        gates_used.add(gate_name)
            klass = cls[0] if cls else ("UNCLASSIFIED" if is_loaded else "not_loaded")
            hits.append({"dist": dist, "file": rel, "line": lineno, "form": form, "loaded": is_loaded,
                         "context": ctx, "qualname": qual, "line_sha16": sha, "gate": gate_name,
                         "class": klass, "reason": cls[1] if cls else None, "text": line})
            if klass == "UNCLASSIFIED":
                failures.append(f"unclassified:{dist}:{rel}:{lineno}:{form}:{qual}")
    if "--discover" in sys.argv:
        groups: dict = {}
        for h in hits:
            if h["loaded"] and h["context"] == "code":
                groups.setdefault("|".join((h["dist"], h["file"], h["form"], h["qualname"])), []).append(
                    [h["line"], h["line_sha16"], h["text"]])
        json.dump(groups, sys.stdout, indent=1, sort_keys=True)
        return 0
    # every pinned site must be observed exactly once in the loaded closure (a vanished or moved site is stale)
    expected = {(key, ln, sha) for key, entries in SITES.items() for _c, _g, _r, pins in entries for ln, sha in pins}
    stale = sorted(f"{'|'.join(k)}:{ln}:{sha}:{seen.get((k, ln, sha), 0)}" for (k, ln, sha) in expected
                   if seen.get((k, ln, sha), 0) != 1)
    for p, (dist, rel) in sorted(owner.items(), key=lambda kv: kv[1]):
        if rel.endswith(".so") or ".so." in rel:
            bad = [s for s in elf_undefined(p) if NATIVE.match(s)]
            native[f"{dist}:{rel}"] = {"loaded": p in loaded, "process_symbols": bad}
            if bad:
                failures.append(f"native:{dist}:{rel}:{bad}")     # no native classification exists
    gate = gates({p: o for p, o in sources.items() if p in loaded or o[0] == "service"}, cfg)
    attr = sorted(set(ATTRIBUTE_IMPORTS))
    failures += [f"attribute_import_unreviewed:{n}" for n in attr if n not in ATTRIBUTE_IMPORTS_REVIEWED]
    failures += [f"attribute_import_stale:{n}" for n in sorted(ATTRIBUTE_IMPORTS_REVIEWED - set(attr))]
    failures += [f"gate:{k}" for k, v in gate.items() if not v["ok"]]
    failures += [f"import:{x}" for x in IMPORT_FAILURES] + [f"read:{x}" for x in READ_FAILURES]
    failures += [f"gate_unknown:{g}" for g in sorted(gates_used - set(gate))]   # a cited gate must exist and pass
    if stale:
        failures.append("stale_classification")
    summary = {}
    for h in hits:
        summary[h["class"]] = summary.get(h["class"], 0) + 1
    doc = {"schema": "dpt.b2.closure.s10.v1", "python": sys.version, "completeness": comp,
           "import_failures": IMPORT_FAILURES, "read_failures": READ_FAILURES,
           "runtime_closure_modules": len(loaded), "hit_summary": dict(sorted(summary.items())),
           "loaded_hits": [h for h in hits if h["loaded"]], "not_loaded_hits": [h for h in hits if not h["loaded"]],
           "native": native, "gates": gate, "site_table_size": len(SITES),
           "pinned_sites": sum(len(e[3]) for v in SITES.values() for e in v), "gates_cited": sorted(gates_used),
           "stale_classifications": stale, "attribute_imports": attr, "service_root": SERVICE_ROOT,
           "service_files": [os.path.relpath(f, SERVICE_ROOT).replace("\\", "/") for f in service_files()],
           "failures": failures, "ok": not failures}
    json.dump(doc, sys.stdout, indent=1, sort_keys=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
