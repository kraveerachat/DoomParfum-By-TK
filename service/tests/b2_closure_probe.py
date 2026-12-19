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
   loaded module must carry an explicit classification (CLASSIFIED below); an unclassified loaded hit, or a
   classification that no longer matches a hit, is a failure. Hits in modules outside the closure are listed as
   `not_loaded`.
"""
from __future__ import annotations

import base64
import hashlib
import importlib.metadata as md
import json
import os
import re
import struct
import sys
import sysconfig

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
}
NATIVE = re.compile(r"^(exec[lv]p?e?|execvpe|fexecve|fork|vfork|_Fork|clone3?|posix_spawnp?|system|popen)$")
STDLIB_DEFINITIONS = ("os", "subprocess", "pty", "multiprocessing", "asyncio", "concurrent.futures.process",
                      "ctypes", "_posixsubprocess")

# (distribution or "stdlib", file, form) -> (class, reason). Classes:
#   definition - the API's own definition or re-export (callers are scanned separately: any other loaded caller
#                of an AnyIO process API would be an unclassified hit and fail);
#   esub1      - the exact E-SUB-1 exception: ctypes.util.find_library('c') and ('pq') from the psycopg.pq import,
#                each running the fixed '/sbin/ldconfig -p' (measured separately by esub1_probe.py);
#   gated      - a branch the service cannot take; the gate is machine-checked in GATES below;
#   text       - a comment, docstring, string table or build variable, not code that creates a process.
CLASSIFIED: dict = {
    ("anyio", "anyio/__init__.py", "anyio_process_api"): ("definition", "re-export of run_process/open_process; "
                                                          "never called (U03-T20 service scan; caller scan here)"),
    ("psycopg", "psycopg/pq/_pq_ctypes.py", "find_library"): ("esub1", "find_library('c') at psycopg.pq import"),
    ("psycopg", "psycopg/pq/misc.py", "find_library"): ("esub1", "find_libpq_full_path(): find_library('pq') on "
                                                        "linux; the win32/darwin names are platform-gated"),
    ("psycopg", "psycopg/pq/misc.py", "subprocess_module"): ("gated", "pg_config fallback only under "
                                                             "sys.platform == 'darwin' (GATE platform_linux)"),
    ("stdlib", "ctypes/util.py", "find_library"): ("esub1", "the E-SUB-1 route itself: _findSoname_ldconfig runs "
                                                   "the fixed '/sbin/ldconfig -p'"),
    ("stdlib", "_compat_pickle.py", "multiprocessing"): ("text", "pickle name-mapping string table"),
    ("stdlib", "_compat_pickle.py", "subprocess_module"): ("text", "pickle name-mapping string table"),
    ("stdlib", "_sysconfigdata__linux_x86_64-linux-gnu.py", "subprocess_module"): ("text", "build variable strings"),
    ("stdlib", "logging/__init__.py", "multiprocessing"): ("text", "comments and a sys.modules lookup (no import)"),
    ("stdlib", "logging/config.py", "multiprocessing"): ("gated", "QueueHandler dictConfig branch; the service "
                                                         "passes log_config=None and never calls dictConfig with "
                                                         "a queue (GATE no_dictconfig_queue)"),
    ("stdlib", "logging/handlers.py", "multiprocessing"): ("text", "docstring"),
    ("stdlib", "platform.py", "os_process"): ("text", "comment"),
    ("stdlib", "platform.py", "subprocess_module"): ("gated", "_syscmd_ver (win32-family only), _syscmd_file "
                                                     "(architecture()), _Processor.from_subprocess (uname "
                                                     ".processor); GATE no_platform_spawning_callers"),
    ("stdlib", "socketserver.py", "os_process"): ("gated", "ForkingMixIn; GATE no_forking_server"),
    ("stdlib", "socketserver.py", "subprocess_module"): ("text", "ForkingMixIn docstring"),
    ("stdlib", "threading.py", "multiprocessing"): ("text", "comment"),
    ("stdlib", "uuid.py", "multiprocessing"): ("text", "docstrings"),
    ("stdlib", "uuid.py", "subprocess_module"): ("gated", "_get_command_stdout for getnode() fallbacks; GATE "
                                                 "no_uuid1_getnode_callers"),
    ("uvicorn", "uvicorn/_subprocess.py", "multiprocessing"): ("gated", "spawn context for workers>1 or reload; "
                                                               "GATE uvicorn_single_process"),
    ("uvicorn", "uvicorn/_subprocess.py", "subprocess_module"): ("text", "comment"),
    ("uvicorn", "uvicorn/supervisors/basereload.py", "subprocess_module"): ("gated", "reload supervisor; GATE "
                                                                            "uvicorn_single_process"),
    ("uvicorn", "uvicorn/supervisors/multiprocess.py", "multiprocessing"): ("gated", "workers supervisor; GATE "
                                                                            "uvicorn_single_process"),
    ("uvicorn", "uvicorn/supervisors/multiprocess.py", "subprocess_module"): ("gated", "workers supervisor; GATE "
                                                                              "uvicorn_single_process"),
}
# Allowed unclaimed site-packages files (exact): CPython's own placeholder, installed by the interpreter.
UNCLAIMED_ALLOWED = {"README.txt"}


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
    import glob
    files = ["/app/service/app.py", "/app/service/config.py", *sorted(glob.glob("/app/service/principal/*.py"))]
    mods = []
    for f in files:
        for node in ast.walk(ast.parse(open(f, encoding="utf-8").read())):
            if isinstance(node, ast.Import):
                mods += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module and node.module != "__future__":
                mods.append(node.module)
                mods += [node.module + "." + a.name for a in node.names]
    return sorted(set(mods))


def runtime_closure() -> set:
    """Import every runtime import, then let uvicorn resolve main()'s fixed protocol/loop/lifespan arguments."""
    import importlib
    for name in runtime_imports():
        try:
            importlib.import_module(name)
        except ModuleNotFoundError:
            pass            # `from pkg import attribute` (not a submodule)
    import uvicorn
    import uvicorn.server  # noqa: F401  (uvicorn.run -> Server(config).run())

    async def asgi(scope, receive, send):  # the app object does not change which modules uvicorn loads
        return None
    cfg = uvicorn.Config(asgi, host="127.0.0.1", port=0, http="h11", loop="asyncio", workers=1, lifespan="on",
                         access_log=False, log_config=None, server_header=False, date_header=False)
    cfg.load()
    return {os.path.realpath(m.__file__) for m in list(sys.modules.values())
            if getattr(m, "__file__", None) and os.path.exists(m.__file__)}, cfg


def scan_text(path: str) -> list:
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return []
    hits = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for form, pat in FORMS.items():
            if pat.search(line):
                hits.append((form, lineno, line.strip()[:160]))
    return hits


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
        for lineno, line in enumerate(open(p, encoding="utf-8", errors="replace").read().splitlines(), 1):
            if pat.search(line) and not line.lstrip().startswith("#"):
                out.append(f"{dist}:{rel}:{lineno}")
    return out


def gates(loaded_sources: dict, cfg) -> dict:
    """Machine-checked evidence for every `gated` class. Each value: {"ok": bool, "detail": ...}."""
    app_src = open("/app/service/app.py", encoding="utf-8").read()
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
    hits, native, used = [], {}, set()
    sources = {p: o for p, o in owner.items() if p.endswith(".py")}
    for p in sorted(loaded):
        if p.startswith(stdlib + os.sep) and p.endswith(".py") and "site-packages" not in p:
            sources[p] = ("stdlib", os.path.relpath(p, stdlib).replace("\\", "/"))
    for p, (dist, rel) in sorted(sources.items(), key=lambda kv: kv[1]):
        for form, lineno, line in scan_text(p):
            is_loaded = p in loaded
            key = (dist, rel, form)
            cls = CLASSIFIED.get(key)
            if dist == "stdlib" and cls is None:
                mod = rel[:-3].replace("/", ".").removesuffix(".__init__")
                if any(mod == d or mod.startswith(d + ".") for d in STDLIB_DEFINITIONS) and form != "find_library":
                    cls = ("definition", "standard-library definition of the API itself")
            if cls is not None:
                used.add(key)
            klass = cls[0] if cls else ("UNCLASSIFIED" if is_loaded else "not_loaded")
            hits.append({"dist": dist, "file": rel, "line": lineno, "form": form, "loaded": is_loaded,
                         "class": klass, "reason": cls[1] if cls else None, "text": line})
            if klass == "UNCLASSIFIED":
                failures.append(f"unclassified:{dist}:{rel}:{lineno}:{form}")
    for p, (dist, rel) in sorted(owner.items(), key=lambda kv: kv[1]):
        if rel.endswith(".so") or ".so." in rel:
            bad = [s for s in elf_undefined(p) if NATIVE.match(s)]
            native[f"{dist}:{rel}"] = {"loaded": p in loaded, "process_symbols": bad}
            if bad:
                key = (dist, rel, "native")
                if key in CLASSIFIED:
                    used.add(key)
                else:
                    failures.append(f"native:{dist}:{rel}:{bad}")
    gate = gates({p: o for p, o in sources.items() if p in loaded}, cfg)
    failures += [f"gate:{k}" for k, v in gate.items() if not v["ok"]]
    stale = sorted("|".join(k) for k in CLASSIFIED if k not in used)
    if stale:
        failures.append("stale_classification")
    summary = {}
    for h in hits:
        summary[h["class"]] = summary.get(h["class"], 0) + 1
    doc = {"schema": "dpt.b2.closure.s9.v1", "python": sys.version, "completeness": comp,
           "runtime_closure_modules": len(loaded), "hit_summary": dict(sorted(summary.items())),
           "loaded_hits": [h for h in hits if h["loaded"]], "not_loaded_hits": [h for h in hits if not h["loaded"]],
           "native": native, "gates": gate, "classification_table_size": len(CLASSIFIED),
           "stale_classifications": stale, "failures": failures, "ok": not failures}
    json.dump(doc, sys.stdout, indent=1, sort_keys=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
