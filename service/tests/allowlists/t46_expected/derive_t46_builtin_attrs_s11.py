"""U03-T46 S11 (S10 independent review finding S10-T46-01): an independent source oracle for the BUILT-IN row fields
that S7 left without an expected value. NOT an accepted allowlist. U03-T46 NOT PASSED. C-PUBLIC-H BLOCKED.

Host-side tool, not a unittest. It reads only:
  * the S7 review package `t46_expected_s7.json` (built-in membership, rendered identity text, type kind and the
    source key/line of every member), bound by SHA-256;
  * PostgreSQL REL_16_16 sources, each bound by SHA-256: the S7 set (pg_proc.dat, pg_type.dat, pg_language.dat,
    system_functions.sql, information_schema.sql, snowball_func.sql.in, plpgsql--1.0.sql), which must hash to the
    values S7 recorded, plus src/include/parser/kwlist.h (keyword categories for identifier quoting).
No database and no observed inventory is read. For each built-in routine it derives kind (prokind), language
(prolang) and SECURITY DEFINER (prosecdef) from the routine's own source entry; for each built-in type its array
attribution ('self' or 'element:<schema>.<element>', element quoted by quote_identifier's rule) from pg_type.dat
(typelem + typsubscript = array_subscript_handler, or the element of an array_type_oid entry) or from the S7
derived label of a SQL-created array type. The reachability, schema-usage and ACL fields follow from the S7
membership class itself (members are exactly the objects whose PUBLIC privilege the sources never revoke).

Usage: python -I derive_t46_builtin_attrs_s11.py --pgsrc DIR --kwlist FILE --s7 FILE --out FILE
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from derive_t46_expected import dat_entries, line_of, strip_sql_comments  # noqa: E402

SCHEMA = "dpt.t46.builtin_attrs.s11.v1"
STATUS = ("REVIEW INPUT (S11) - built-in kind/language/SECURITY DEFINER and type attribution derived from "
          "PostgreSQL REL_16_16 sources and the S7 membership only; NOT an accepted allowlist; U03-T46 NOT PASSED; "
          "C-PUBLIC-H BLOCKED")
DEFAULT = ["PUBLIC(default)"]           # the ACL provenance label of an unrevoked default PUBLIC privilege
SQL_FILES = ("system_functions.sql", "information_schema.sql", "snowball_func.sql.in", "plpgsql--1.0.sql")
PG_FILES = ("pg_proc.dat", "pg_type.dat", "pg_language.dat") + SQL_FILES


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canonical(x) -> str:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def keywords(kwlist: str) -> dict:
    return dict(re.findall(r'PG_KEYWORD\("(\w+)", \w+, (\w+), \w+\)', kwlist))


def quote_identifier(name: str, kw: dict) -> str:
    """ruleutils.c quote_identifier: unquoted only if [a-z_][a-z0-9_]* and not a keyword other than UNRESERVED."""
    safe = bool(re.fullmatch(r"[a-z_][a-z0-9_]*", name)) and kw.get(name, "UNRESERVED_KEYWORD") == "UNRESERVED_KEYWORD"
    return name if safe else '"' + name.replace('"', '""') + '"'


def split_ident(identity: str) -> tuple:
    """'schema.rest' -> (schema, rest); built-in schemas are never quoted."""
    schema, rest = identity.split(".", 1)
    return schema, rest


def blank_literals(text: str) -> str:
    """Blank the contents of '...' literals and $tag$...$tag$ bodies (offsets kept), so that clause keywords are
    searched only in statement text."""
    out, i, n = list(text), 0, len(text)
    while i < n:
        if text[i] == "'":
            j = i + 1
            while j < n and not (text[j] == "'" and not text.startswith("''", j)):
                j += 2 if text.startswith("''", j) else 1
            for k in range(i + 1, min(j, n)):
                if out[k] != "\n":
                    out[k] = " "
            i = j + 1
            continue
        m = re.match(r"\$(\w*)\$", text[i:])
        if m:
            tag = m.group(0)
            j = text.find(tag, i + len(tag))
            j = n if j < 0 else j
            for k in range(i + len(tag), j):
                if out[k] != "\n":
                    out[k] = " "
            i = j + len(tag)
            continue
        i += 1
    return "".join(out)


def sql_header(text: str, line: int) -> tuple:
    """The CREATE statement starting on `line` (comments and literal contents blanked), up to an SQL-standard body
    (BEGIN ATOMIC, whose inner semicolons are not terminators) or the terminating semicolon. Returns (statement
    text, 'BEGIN ATOMIC' / 'RETURN' / '')."""
    clean = blank_literals(strip_sql_comments(text))
    pos = next((m.start(1) for m in re.finditer(r"(?im)^[ \t]*(CREATE)\b", clean)
                if line_of(clean, m.start(1)) == line), None)
    if pos is None:
        raise ValueError(f"no CREATE statement at line {line}")
    m = re.compile(r"(?is)\bBEGIN\s+ATOMIC\b|;").search(clean, pos)
    if m is None:
        raise ValueError(f"unterminated CREATE at line {line}")
    stmt = clean[pos:m.start()]
    body = "BEGIN ATOMIC" if m.group(0) != ";" else ("RETURN" if re.search(r"(?i)\bRETURN\b", stmt) else "")
    return stmt, body


def routine_attrs(prov: dict, procs: dict, texts: dict) -> tuple:
    src, key = prov["source"], prov["key"]
    if src == "pg_proc.dat":
        oid = key.split(":", 1)[1]
        kv = procs[oid]
        return (kv.get("prokind", "f"), kv.get("prolang", "internal"), kv.get("prosecdef", "f") == "t",
                "pg_proc.dat entry fields (defaults prokind=f, prolang=internal, prosecdef=f)")
    head, body = sql_header(texts[src], prov["line"])
    kind = "p" if re.search(r"(?i)\bPROCEDURE\b", head.split("(", 1)[0]) else "f"
    if re.search(r"(?i)\bAGGREGATE\b", head.split("(", 1)[0]):
        kind = "a"
    lm = re.search(r"(?i)\bLANGUAGE\s+'?(\w+)'?", head)
    if lm:
        lang = lm.group(1).lower()
    elif body in ("RETURN", "BEGIN ATOMIC"):
        lang = "sql"                         # an SQL-standard body is LANGUAGE sql
    else:
        raise ValueError(f"no LANGUAGE for {key} at {src}:{prov['line']}")
    return kind, lang, bool(re.search(r"(?i)\bSECURITY\s+DEFINER\b", head)), f"{src} CREATE statement"


def type_attribution(ident: str, prov: dict, types_by_oid: dict, array_of: dict, kw: dict) -> tuple:
    derived, key, src = prov.get("derived"), prov.get("key", ""), prov["source"]
    if src == "pg_type.dat" and derived == "array_type_oid":
        elem = array_of[key.split(":", 1)[1]]
        return f"element:pg_catalog.{quote_identifier(elem, kw)}", "element of the array_type_oid entry"
    if src == "pg_type.dat":
        kv = types_by_oid[key.split(":", 1)[1]]
        if kv.get("typsubscript") == "array_subscript_handler" and kv.get("typelem"):
            return (f"element:pg_catalog.{quote_identifier(kv['typelem'], kw)}",
                    "typelem with typsubscript=array_subscript_handler")
        return "self", "pg_type.dat entry without array subscripting"
    if derived and derived.endswith(" array"):
        schema, name = key.split(":", 1)[1].split(".", 1)
        return f"element:{schema}.{quote_identifier(name[1:], kw)}", f"S7 derived '{derived}'"
    return "self", f"S7 derived '{derived}'"


def derive(pgsrc: pathlib.Path, kwlist: pathlib.Path, s7_path: pathlib.Path) -> dict:
    s7_bytes = s7_path.read_bytes()
    s7 = json.loads(s7_bytes)
    bound = s7["membership_sources"]["postgresql_REL_16_16"]
    raw = {f: (pgsrc / f).read_bytes() for f in PG_FILES}
    bad = {f: sha_bytes(b) for f, b in raw.items() if sha_bytes(b) != bound.get(f)}
    if bad:
        raise SystemExit(f"source hash differs from the S7 binding: {sorted(bad)}")
    texts = {f: raw[f].decode("utf-8") for f in SQL_FILES}
    kw_text = kwlist.read_bytes()
    kw = keywords(kw_text.decode("utf-8"))
    procs = {kv["oid"]: kv for _l, kv in dat_entries(raw["pg_proc.dat"].decode("utf-8")) if "oid" in kv}
    tentries = [kv for _l, kv in dat_entries(raw["pg_type.dat"].decode("utf-8")) if "oid" in kv]
    types_by_oid = {kv["oid"]: kv for kv in tentries}
    array_of = {kv["array_type_oid"]: kv["typname"] for kv in tentries if "array_type_oid" in kv}
    b = s7["builtin"]
    routines, rows_r = {}, []
    for ident, provs in b["routines_reachable_via_public"]:
        kind, lang, secdef, rule = routine_attrs(provs[0], procs, texts)
        routines[ident] = {"kind": kind, "language": lang, "security_definer": secdef,
                           "source": provs[0]["source"], "line": provs[0]["line"], "rule": rule}
        rows_r.append([ident, split_ident(ident)[0], kind, lang, secdef, True, DEFAULT])
    types, rows_t = {}, []
    for ident, typtype, provs in b["types_usable_via_public"]:
        attribution, rule = type_attribution(ident, provs[0], types_by_oid, array_of, kw)
        types[ident] = {"typtype": typtype, "attribution": attribution, "source": provs[0]["source"],
                        "line": provs[0]["line"], "rule": rule}
        rows_t.append([ident, split_ident(ident)[0], typtype, True, DEFAULT, attribution])
    rows_l = [[lg["name"], lg["trusted"], DEFAULT] for lg in b["languages"]]
    content = {"routines": sorted(rows_r), "types": sorted(rows_t), "languages": sorted(rows_l)}
    return {"schema": SCHEMA, "status": STATUS,
            "bindings": {"s7_fixture_sha256": sha_bytes(s7_bytes),
                         "postgresql_REL_16_16": {f: sha_bytes(raw[f]) for f in PG_FILES},
                         "kwlist.h": sha_bytes(kw_text)},
            "routine_attributes": routines, "type_attributes": types,
            "expected_builtin_rows": content, "expected_builtin_rows_sha256": sha_bytes(canonical(content).encode())}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pgsrc", required=True)
    ap.add_argument("--kwlist", required=True)
    ap.add_argument("--s7", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    doc = derive(pathlib.Path(a.pgsrc), pathlib.Path(a.kwlist), pathlib.Path(a.s7))
    pathlib.Path(a.out).write_text(json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
                                   encoding="utf-8", newline="\n")
    c = doc["expected_builtin_rows"]
    print(json.dumps({"routines": len(c["routines"]), "types": len(c["types"]), "languages": len(c["languages"]),
                      "sha256": doc["expected_builtin_rows_sha256"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
