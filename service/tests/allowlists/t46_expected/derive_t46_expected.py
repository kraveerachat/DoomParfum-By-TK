"""U03-T46 S7 review package: an exact expected allowlist whose MEMBERSHIP is defined independently of any
observed inventory. NOT an accepted allowlist. U03-T46 NOT PASSED. C-PUBLIC-H BLOCKED.

Host-side tool, not a unittest (the file name does not match ``test_*.py``). Membership comes only from:
  * PostgreSQL REL_16_16 sources (pg_proc.dat, pg_type.dat, pg_language.dat, the catalog header list, and the SQL
    files initdb runs: system_functions.sql, system_views.sql, information_schema.sql, snowball_func.sql.in,
    plpgsql--1.0.sql), each bound by SHA-256;
  * the repository migrations 001-009 (bound to the S4 candidate's migration hashes) and the migration runner's
    ledger table (database/local.py).
Every entry carries its provenance: source file, line, and for project entries the migration prefix.

A fresh, empty disposable PostgreSQL 16.16 server is used ONLY to render identity text for keys the sources name
(an OID from a .dat file, or a schema-qualified signature or type name from a SQL file). Rendering cannot add a
member: a key that does not resolve is reported as unresolved, and no catalog enumeration is ever used.

Usage (disposable only):
  python -I derive_t46_expected.py --pgsrc DIR --repo DIR --container NAME --out FILE [--compare CANDIDATE.json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys

SCHEMA = "dpt.t46.expected.s7.v1"
STATUS = ("REVIEW PACKAGE (S7) - membership defined from upstream sources and migrations, not from an observed "
          "inventory; NOT an accepted allowlist; U03-T46 NOT PASSED; C-PUBLIC-H BLOCKED")
PG_FILES = ["pg_proc.dat", "pg_type.dat", "pg_language.dat", "catalog_meson.build", "system_functions.sql",
            "system_views.sql", "information_schema.sql", "snowball_func.sql.in", "plpgsql--1.0.sql", "initdb.c"]
MIGRATIONS = ["001_identity.sql", "002_catalogue.sql", "003_provenance.sql", "004_associations_media_personal.sql",
              "005_contract_functions.sql", "006_media_and_deferred_contracts.sql",
              "007_security_and_field_contract.sql", "008_coalesced_deferred_validation.sql",
              "009_application_principal.sql"]
GROUP = "dpt_catalogue_reader"
MULTIWORD_TYPE_START = {"double", "character", "bit", "time", "timestamp", "char", "varchar", "national"}


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


# ---------------------------------------------------------------- .dat parsing (Perl-hash syntax, quote-aware)
def dat_entries(text: str):
    i, n, depth, start, inq = 0, len(text), 0, None, False
    while i < n:
        ch = text[i]
        if inq:
            if ch == "\\":
                i += 2
                continue
            if ch == "'":
                inq = False
        elif ch == "'":
            inq = True
        elif ch == "#" and depth == 0:
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0 and start is not None:
                body = text[start + 1:i]
                kv = {m.group(1): m.group(2) for m in re.finditer(r"(\w+)\s*=>\s*'((?:[^'\\]|\\.)*)'", body)}
                yield line_of(text, start), kv
                start = None
        i += 1


# ---------------------------------------------------------------- SQL parsing
def strip_sql_comments(text: str) -> str:
    """Blank out -- and /* */ comments, keeping offsets (so line numbers stay exact)."""
    out, i, n, inq = list(text), 0, len(text), False
    while i < n:
        if inq:
            if text[i] == "'":
                inq = False
            i += 1
            continue
        if text[i] == "'":
            inq = True
            i += 1
            continue
        if text.startswith("--", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            for k in range(i, j):
                out[k] = " "
            i = j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k in range(i, j):
                if out[k] != "\n":
                    out[k] = " "
            i = j
            continue
        i += 1
    return "".join(out)


def balanced(text: str, open_pos: int) -> int:
    depth = 0
    for k in range(open_pos, len(text)):
        if text[k] == "(":
            depth += 1
        elif text[k] == ")":
            depth -= 1
            if depth == 0:
                return k
    raise ValueError("unbalanced parentheses")


def split_top(s: str) -> list[str]:
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return [p.strip() for p in parts]


def input_types(arglist: str) -> list[str]:
    types = []
    for a in split_top(arglist):
        a = re.split(r"\s+DEFAULT\s+|\s*=\s*", a, maxsplit=1, flags=re.I)[0].strip()
        mode = "in"
        m = re.match(r"(IN|OUT|INOUT|VARIADIC)\s+(.*)$", a, re.I | re.S)
        if m:
            mode, a = m.group(1).lower(), m.group(2).strip()
        if mode == "out":
            continue
        toks = a.split()
        if len(toks) >= 2 and toks[0].lower().strip('"') not in MULTIWORD_TYPE_START:
            toks = toks[1:]
        types.append(" ".join(toks))
    return types


def sql_routines(text: str, default_schema: str):
    clean = strip_sql_comments(text)
    for m in re.finditer(r"\bCREATE\s+(?:OR\s+REPLACE\s+)?(FUNCTION|PROCEDURE)\s+([\w.\"]+)\s*\(", clean, re.I):
        name = m.group(2)
        schema, _, base = name.rpartition(".")
        close = balanced(clean, m.end() - 1)
        args = input_types(clean[m.end():close])
        yield line_of(text, m.start()), (schema or default_schema), base, args


def sql_relations(text: str, default_schema: str):
    clean = strip_sql_comments(text)
    pat = (r"\bCREATE\s+(?:OR\s+REPLACE\s+)?(?:(?:TEMP|TEMPORARY|UNLOGGED)\s+)?"
           r"(TABLE|VIEW|MATERIALIZED\s+VIEW|DOMAIN|TYPE)\s+(?:IF\s+NOT\s+EXISTS\s+)?([\w.\"]+)")
    for m in re.finditer(pat, clean, re.I):
        kind = re.sub(r"\s+", " ", m.group(1).upper())
        schema, _, base = m.group(2).rpartition(".")
        yield line_of(text, m.start()), kind, (schema or default_schema), base.strip('"')


def sql_public_revokes(text: str):
    clean = strip_sql_comments(text)
    for m in re.finditer(r"\bREVOKE\s+EXECUTE\s+ON\s+FUNCTION\s+(.*?)\s+FROM\s+(\w+)\s*;", clean, re.I | re.S):
        if m.group(2).lower() != "public":
            continue
        body, k = m.group(1), 0
        while k < len(body):
            op = body.find("(", k)
            if op < 0:
                break
            name = body[k:op].strip().lstrip(",").strip()
            cl = balanced(body, op)
            yield line_of(text, m.start()), name, input_types(body[op + 1:cl])
            k = cl + 1


# ---------------------------------------------------------------- derivation
def derive(pgsrc: pathlib.Path, repo: pathlib.Path) -> dict:
    src = {f: sha(pgsrc / f) for f in PG_FILES}
    read = {f: (pgsrc / f).read_text("utf-8") for f in PG_FILES}
    routines, types = [], []

    for ln, kv in dat_entries(read["pg_proc.dat"]):
        routines.append({"key": "oid:" + kv["oid"], "source": "pg_proc.dat", "line": ln, "name": kv["proname"]})
    sql_files = [("system_functions.sql", "pg_catalog"), ("system_views.sql", "pg_catalog"),
                 ("information_schema.sql", "information_schema"), ("snowball_func.sql.in", "pg_catalog"),
                 ("plpgsql--1.0.sql", "pg_catalog")]
    for f, schema in sql_files:
        for ln, sch, base, args in sql_routines(read[f], schema):
            routines.append({"key": f"sig:{sch}.{base}({', '.join(args)})", "source": f, "line": ln, "name": base})
    revokes = []
    for f, _schema in sql_files:
        for ln, name, args in sql_public_revokes(read[f]):
            qual = name if "." in name else "pg_catalog." + name
            revokes.append({"key": f"sig:{qual}({', '.join(args)})", "source": f, "line": ln})

    for ln, kv in dat_entries(read["pg_type.dat"]):
        types.append({"key": "oid:" + kv["oid"], "source": "pg_type.dat", "line": ln, "name": kv["typname"]})
        if "array_type_oid" in kv:
            types.append({"key": "oid:" + kv["array_type_oid"], "source": "pg_type.dat", "line": ln,
                          "name": "_" + kv["typname"], "derived": "array_type_oid"})
    mb = read["catalog_meson.build"]
    head_start = mb.index("catalog_headers = [")
    head_end = mb.index("]", head_start)
    for m in re.finditer(r"'(pg_\w+)\.h'", mb[head_start:head_end]):
        ln = line_of(mb, head_start + m.start())
        rel = m.group(1)
        for nm, d in ((rel, "catalog rowtype"), ("_" + rel, "catalog rowtype array")):
            types.append({"key": f"name:pg_catalog.{nm}", "source": "catalog_meson.build", "line": ln,
                          "name": nm, "derived": d})
    for f, schema in (("system_views.sql", "pg_catalog"), ("information_schema.sql", "information_schema")):
        for ln, kind, sch, base in sql_relations(read[f], schema):
            for nm, d in ((base, kind.lower()), ("_" + base, kind.lower() + " array")):
                types.append({"key": f"name:{sch}.{nm}", "source": f, "line": ln, "name": nm, "derived": d})

    languages = []
    for ln, kv in dat_entries(read["pg_language.dat"]):
        languages.append({"name": kv["lanname"], "trusted": kv.get("lanpltrusted", "f") == "t",
                          "source": "pg_language.dat", "line": ln})
    m = re.search(r"CREATE\s+TRUSTED\s+LANGUAGE\s+(\w+)", read["plpgsql--1.0.sql"])
    languages.append({"name": m.group(1), "trusted": True, "source": "plpgsql--1.0.sql",
                      "line": line_of(read["plpgsql--1.0.sql"], m.start())})

    mig_dir = repo / "database" / "migrations"
    mig = {f: sha(mig_dir / f) for f in MIGRATIONS}
    project_types, project_routines = [], []
    for f in MIGRATIONS:
        text = (mig_dir / f).read_text("utf-8")
        for ln, kind, sch, base in sql_relations(text, "public"):
            for nm, d in ((base, kind.lower()), ("_" + base, kind.lower() + " array")):
                project_types.append({"key": f"name:{sch}.{nm}", "source": f, "prefix": f[:3], "line": ln,
                                      "name": nm, "derived": d})
        clean = strip_sql_comments(text)
        for g in re.finditer(r"\bGRANT\s+EXECUTE\s+ON\s+FUNCTION\s+([\w.\"]+)\s*\(", clean, re.I):
            close = balanced(clean, g.end() - 1)
            tail = clean[close + 1:clean.find(";", close)]
            grantees = [x.strip().lower() for x in re.sub(r"(?is)^\s*TO\s+", "", tail).split(",")]
            if GROUP in grantees or "public" in grantees:
                project_routines.append({"key": f"sig:{g.group(1)}({', '.join(input_types(clean[g.end():close]))})",
                                         "source": f, "prefix": f[:3], "line": line_of(text, g.start()),
                                         "grantee": GROUP if GROUP in grantees else "public"})
    local = (repo / "database" / "local.py").read_text("utf-8")
    pos = local.index("CREATE TABLE IF NOT EXISTS dpt_ops.schema_migrations")
    for nm, d in (("schema_migrations", "table"), ("_schema_migrations", "table array")):
        project_types.append({"key": f"name:dpt_ops.{nm}", "source": "database/local.py", "prefix": "runner",
                              "line": line_of(local, pos), "name": nm, "derived": d})
    return {"pg_sources": src, "migrations": mig, "local_py_sha256": sha(repo / "database" / "local.py"),
            "routines": routines, "revoked_from_public": revokes, "types": types, "languages": languages,
            "project_types": project_types, "project_routines": project_routines}


# ---------------------------------------------------------------- rendering on a fresh disposable server
def lit(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def render(container: str, keys_r: list[str], keys_t: list[str]) -> tuple[dict, dict, str]:
    rows_r = ",".join(f"({lit(k)})" for k in keys_r)
    rows_t = ",".join(f"({lit(k)})" for k in keys_t)
    sql = f"""SET search_path = '';
SELECT 'v', pg_catalog.current_setting('server_version_num'), pg_catalog.current_setting('server_version');
SELECT 'r', v.k, pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(p.proname) || '('
       || pg_catalog.pg_get_function_identity_arguments(p.oid) || ')', p.oid
  FROM (VALUES {rows_r}) v(k)
  LEFT JOIN pg_catalog.pg_proc p ON p.oid = CASE WHEN v.k LIKE 'oid:%' THEN pg_catalog.substr(v.k, 5)::oid
                                                 ELSE pg_catalog.to_regprocedure(pg_catalog.substr(v.k, 5)) END
  LEFT JOIN pg_catalog.pg_namespace n ON n.oid = p.pronamespace;
SELECT 't', v.k, pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(t.typname), t.typtype, t.oid
  FROM (VALUES {rows_t}) v(k)
  LEFT JOIN pg_catalog.pg_type t ON t.oid = CASE WHEN v.k LIKE 'oid:%' THEN pg_catalog.substr(v.k, 5)::oid
                                                 ELSE pg_catalog.to_regtype(pg_catalog.substr(v.k, 6)) END
  LEFT JOIN pg_catalog.pg_namespace n ON n.oid = t.typnamespace;
"""
    out = subprocess.run(["docker", "exec", "-i", container, "psql", "-X", "-q", "-U", "postgres", "-d", "postgres",
                          "-At", "-F", "\t", "-v", "ON_ERROR_STOP=1"], input=sql.encode(), capture_output=True,
                         check=True).stdout.decode()
    r, t, ver = {}, {}, ""
    for line in out.splitlines():
        f = line.split("\t")
        if f[0] == "v":
            ver = f[1]
        elif f[0] == "r":
            r[f[1]] = (f[2] or None, f[3] or None)
        elif f[0] == "t":
            t[f[1]] = (f[2] or None, f[3] or None)
    return r, t, ver


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pgsrc", required=True, type=pathlib.Path)
    ap.add_argument("--repo", required=True, type=pathlib.Path)
    ap.add_argument("--container", required=True)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--compare", type=pathlib.Path)
    a = ap.parse_args()
    d = derive(a.pgsrc, a.repo)
    builtin_r_keys = sorted({e["key"] for e in d["routines"]} | {e["key"] for e in d["revoked_from_public"]})
    type_keys = sorted({e["key"] for e in d["types"]})
    r, t, ver = render(a.container, builtin_r_keys, type_keys)

    def ident_r(k):
        return r.get(k, (None, None))[0]

    # builtin routines: union by resolved identity; a SQL CREATE OR REPLACE of a .dat routine merges provenance
    by_ident, unresolved = {}, []
    for e in d["routines"]:
        i = ident_r(e["key"])
        if i is None:
            unresolved.append(e)
            continue
        by_ident.setdefault(i, []).append({k: e[k] for k in ("source", "line", "key")})
    revoked = {}
    for e in d["revoked_from_public"]:
        i = ident_r(e["key"])
        if i is None:
            unresolved.append(e)
            continue
        revoked.setdefault(i, []).append({"source": e["source"], "line": e["line"]})
    reach_r = {i: p for i, p in by_ident.items() if i not in revoked}
    by_type, t_unres = {}, []
    for e in d["types"]:
        ident, typtype = t.get(e["key"], (None, None))
        if ident is None:
            t_unres.append(e)
            continue
        by_type.setdefault(ident, {"typtype": typtype, "provenance": []})["provenance"].append(
            {k: e[k] for k in ("source", "line", "key") if k in e} | ({"derived": e["derived"]} if "derived" in e else {}))
    proj_t = {}
    for e in d["project_types"]:
        ident = e["key"][5:]
        sch, _, nm = ident.partition(".")
        ident = f"{sch}.{nm}"
        proj_t.setdefault(ident, []).append({k: e[k] for k in ("source", "prefix", "line", "derived")})
    proj_r = [{k: e[k] for k in ("key", "source", "prefix", "line", "grantee")} for e in d["project_routines"]]
    doc = {
        "schema": SCHEMA, "status": STATUS,
        "server": {"major": 16, "minor": 16, "upstream_tag": "REL_16_16", "render_server_version_num": ver},
        "membership_sources": {"postgresql_REL_16_16": d["pg_sources"], "migrations": d["migrations"],
                               "database/local.py": d["local_py_sha256"]},
        "rendering": "identity text only, from a fresh empty disposable 16.16 server; no catalog enumeration",
        "builtin": {
            "routines_reachable_via_public": [[i, reach_r[i]] for i in sorted(reach_r)],
            "routines_revoked_from_public": [[i, revoked[i]] for i in sorted(revoked)],
            "types_usable_via_public": [[i, by_type[i]["typtype"], by_type[i]["provenance"]] for i in sorted(by_type)],
            "languages": d["languages"],
        },
        "project": {"reachable_routines": proj_r,
                    "types_in_schemas_without_usage": [[i, proj_t[i]] for i in sorted(proj_t)]},
        "unresolved": {"routines": unresolved, "types": t_unres},
        "counts": {"builtin_routine_definitions": len(by_ident), "builtin_routines_reachable": len(reach_r),
                   "builtin_routines_revoked_from_public": len(revoked), "builtin_types": len(by_type),
                   "project_types": len(proj_t), "project_reachable_routines": len(proj_r),
                   "languages": len(d["languages"])},
    }
    a.out.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n", "utf-8", newline="\n")
    summary = {"out_sha256": sha(a.out), "counts": doc["counts"],
               "unresolved": {"routines": len(unresolved), "types": len(t_unres)}}
    if a.compare:
        cand = json.loads(a.compare.read_text("utf-8"))["content"]
        obs_r = {x[0] for x in cand["routines"]}
        exp_r = set(reach_r) | {"dpt_guard.principal_id()" for e in proj_r if e["key"] == "sig:dpt_guard.principal_id()"}
        obs_t = {x[0]: (x[2], x[3]) for x in cand["types"]}
        exp_t = {i: (v["typtype"], True) for i, v in by_type.items()}
        summary["compare_with_candidate"] = {
            "candidate_content_sha256": hashlib.sha256(json.dumps(cand, sort_keys=True, separators=(",", ":"))
                                                       .encode()).hexdigest(),
            "routines": {"expected": len(exp_r), "observed": len(obs_r),
                         "missing": sorted(exp_r - obs_r), "unexpected": sorted(obs_r - exp_r)},
            "builtin_types": {"expected": len(exp_t),
                              "missing": sorted(set(exp_t) - set(obs_t)),
                              "unexpected_builtin": sorted(i for i in obs_t if i.split(".")[0] in
                                                           ("pg_catalog", "information_schema") and i not in exp_t),
                              "flag_or_typtype_differs": sorted(i for i in exp_t if i in obs_t and obs_t[i] != exp_t[i])},
            "project_types": {"expected": len(proj_t),
                              "missing": sorted(set(proj_t) - set(obs_t)),
                              "unexpected": sorted(i for i in obs_t if i.split(".")[0] not in
                                                   ("pg_catalog", "information_schema") and i not in proj_t),
                              "reachable_flag_set": sorted(i for i in proj_t if obs_t.get(i, ("", False))[1])},
            "languages": {"expected": sorted([x["name"], x["trusted"]] for x in d["languages"]),
                          "observed": sorted([x[0], x[1]] for x in cand["languages"])},
        }
    print(json.dumps(summary, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
