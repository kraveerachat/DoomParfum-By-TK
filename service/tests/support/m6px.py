"""M6-PX effective rule for U03-T11 raw M6 (planning amendment M6-PX r9, effective with the Owner's merge of PR #45).

Test-only. The amendment is `Post_PR30_U03_Amendment_M6_Prefix_Exception` (vault, 06_Engineering); section numbers
below are its sections. It allows the raw `has_function_privilege` predicate to be true at migration prefixes 005 and
006 only, for the exact routine sets S005 and S006 only, through PostgreSQL's default PUBLIC EXECUTE only, and only
while conditions 1 to 5 hold in one run. Everything else keeps the literal M6.

This module is the measurement of the independently reproduced r8/r9 runner, moved from its own container onto the
harness connection: the same SQL, the same constants and the same diagnostics. Differences, all stated:
* roles are named by label (`probe`, `G`, `L`) in the diagnostics, because L is a random synthetic LOGIN here;
* condition 2 (`support/m6px_grammar.py`, the r9 classifier, byte for byte) is evaluated in the same run;
* failures are returned as a list instead of a module global.

Fail closed: `evaluate` returns every failed assertion; a missing measurement is a failure, never a pass."""
from __future__ import annotations

import contextlib
import hashlib
import pathlib

from psycopg import sql

from service.tests.support import m6px_grammar as grammar

CUSTODY = {  # §3.2, plus the 009 blob of the implementation checkpoint
    "001_identity.sql": "dfbd5fd9b8eda00a99e119ad5fa1b3c9ab047e63",
    "002_catalogue.sql": "95a72fc7de5057877bc6dac31ed98082bc5a6eaf",
    "003_provenance.sql": "727a2448130895ea0cae28e496d2ca1afc64d37d",
    "004_associations_media_personal.sql": "6e053d9bd4324dcf97891318d9a89159daac99c9",
    "005_contract_functions.sql": "94fc4e637f7c5a5486b589f6ca6c3cfec0027419",
    "006_media_and_deferred_contracts.sql": "d61932da61eed478e639203f3a93f0ea633f902a",
    "007_security_and_field_contract.sql": "acee501166e0af25391c0e48e75c1fd3c8970245",
    "008_coalesced_deferred_validation.sql": "1700faafb72a3ce15df06b8f178bf584efc972a6",
    "009_application_principal.sql": "951babad2e10dc2b4fccbe9381f2b86f4d1c690f",
}
H_BLOBS = "25c6c000b904ece29a9acbf676caf3a4c68562a1d2ee2b35e89d104e3d7a72b2"      # 001..008, each id followed by LF
H_SET = {"005": "4852c009aab7dea10c94f30947ce3e204f14faef65801fddef7953350c3271c2",   # §3, S005 (24)
         "006": "db38f7670d3d0013b983d0aac7e1bd403220684cf1e3bae53040454de82dba6a"}   # §3, S006 (30)
H_TRIG_ID = "9d1f62fc40558b7821c4d14aeb6f5d77b4796feb90b1cc33e16249741694f3ee"
H_TRIG_TUPLE = "b219ad8d0a670f85d1ea0e0a7766aa6303e14c762cc5625006683dbfdf03ef03"
H_SYS = "e2db2f1f5f1788de05272afaf35bdf3c6ccea683cde29258a7315209b62c3424"        # companion fixture note
N_SYS = 189
SYS_FILE = pathlib.Path(__file__).resolve().parents[1] / "allowlists" / "m6px_system_access_r7.txt"
GROUP = "dpt_catalogue_reader"
PRINCIPAL = "dpt_guard.principal_id()"
LABELS = ("probe", "G", "L")
EARLY = ("001", "002", "003", "004")
PASS = "PASS (M6-PX)"
NOT_PROMOTED = "provisional 005/006 not promoted: condition 5 failed in this run"

Q_RAW = """SELECT p.oid::regprocedure::text, (p.proacl IS NULL)::text,
       has_function_privilege(%(r)s, p.oid, 'EXECUTE')::text,
       (has_function_privilege(%(r)s, p.oid, 'EXECUTE') AND has_schema_privilege(%(r)s, p.pronamespace, 'USAGE'))::text
  FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'dpt_guard'
 ORDER BY p.oid::regprocedure::text"""
Q_DEP = """SELECT d.classid::regclass::text, d.deptype::text, coalesce(i.type, '?'), coalesce(i.identity, '?'),
       d.refobjid::regprocedure::text
  FROM pg_depend d JOIN pg_proc p ON d.refclassid = 'pg_proc'::regclass AND d.refobjid = p.oid
  JOIN pg_namespace n ON n.oid = p.pronamespace
  LEFT JOIN LATERAL pg_identify_object(d.classid, d.objid, d.objsubid) i ON true
 WHERE n.nspname = 'dpt_guard' ORDER BY 4, 5, 1"""
Q_TRIG = """SELECT t.tgrelid::regclass::text, t.tgname::text,
       CASE WHEN t.tgtype & 2 > 0 THEN 'BEFORE' WHEN t.tgtype & 64 > 0 THEN 'INSTEAD OF' ELSE 'AFTER' END,
       CASE WHEN t.tgtype & 1 > 0 THEN 'ROW' ELSE 'STATEMENT' END,
       concat_ws('|', CASE WHEN t.tgtype & 4 > 0 THEN 'INSERT' END, CASE WHEN t.tgtype & 8 > 0 THEN 'DELETE' END,
                 CASE WHEN t.tgtype & 16 > 0 THEN 'UPDATE' END, CASE WHEN t.tgtype & 32 > 0 THEN 'TRUNCATE' END),
       CASE WHEN t.tgconstraint <> 0 THEN 'C' ELSE '-' END, t.tgisinternal::text, t.tgfoid::regprocedure::text
  FROM pg_trigger t JOIN pg_proc p ON p.oid = t.tgfoid JOIN pg_namespace n ON n.oid = p.pronamespace
 WHERE n.nspname = 'dpt_guard' ORDER BY 1, 2"""
Q_M5 = """SELECT c.oid::regclass::text, c.relkind::text,
       (CASE WHEN c.relkind = 'S' THEN has_sequence_privilege(%(r)s, c.oid, 'USAGE, SELECT, UPDATE')
             ELSE has_table_privilege(%(r)s, c.oid, 'SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER') END)::text,
       (c.relkind <> 'S' AND has_any_column_privilege(%(r)s, c.oid, 'SELECT, INSERT, UPDATE, REFERENCES'))::text
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
 WHERE c.relpersistence = 'p' AND c.relkind IN ('r','p','v','m','f','S')
   AND n.nspname NOT IN ('pg_catalog','information_schema') AND n.nspname !~ '^pg_(toast|temp)'
 ORDER BY 1"""
Q_M5SRC = """SELECT c.oid::regclass::text, x.lvl,
       CASE WHEN x.grantee = 0 THEN 'PUBLIC(explicit)' WHEN x.grantee = r.oid THEN 'direct'
            ELSE 'member:' || x.grantee::regrole::text END
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
 CROSS JOIN (SELECT oid FROM pg_roles WHERE rolname = %(r)s) r
 CROSS JOIN LATERAL (SELECT 'table'::text AS lvl, a.grantee FROM aclexplode(c.relacl) a
                     UNION ALL SELECT 'column', a.grantee FROM pg_attribute att, aclexplode(att.attacl) a
                      WHERE att.attrelid = c.oid AND att.attacl IS NOT NULL) x
 WHERE c.relpersistence = 'p' AND c.relkind IN ('r','p','v','m','f','S')
   AND n.nspname NOT IN ('pg_catalog','information_schema') AND n.nspname !~ '^pg_(toast|temp)'
   AND CASE WHEN x.grantee = 0 THEN true WHEN x.grantee = r.oid THEN true ELSE pg_has_role(r.oid, x.grantee, 'USAGE') END
 GROUP BY 1, 2, 3 ORDER BY 1, 2, 3"""
PRIVS = ("SELECT", "INSERT", "UPDATE", "DELETE", "TRUNCATE", "REFERENCES", "TRIGGER")
COLPRIVS = ("INSERT", "UPDATE", "REFERENCES")
Q_SYS = ("SELECT quote_ident(n.nspname) || '.' || quote_ident(c.relname), c.relkind::text, "
         + ", ".join(f"has_table_privilege(%(r)s, c.oid, '{p}')::text" for p in PRIVS)
         + ", has_any_column_privilege(%(r)s, c.oid, 'SELECT')::text,"
         + "".join(f" has_any_column_privilege(%(r)s, c.oid, '{p}')::text," for p in COLPRIVS)
         + " coalesce((SELECT string_agg(DISTINCT a.privilege_type, ',' ORDER BY a.privilege_type)"
           "  FROM aclexplode(c.relacl) a WHERE a.grantee = 0), '')"
           " FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace"
           " WHERE n.nspname IN ('pg_catalog','information_schema') AND c.relkind IN ('r','p','v','m','f') ORDER BY 1")
Q_M7 = """SELECT p.oid::regprocedure::text,
       (has_function_privilege(%(r)s, p.oid, 'EXECUTE') AND has_schema_privilege(%(r)s, p.pronamespace, 'USAGE'))::text
  FROM pg_proc p WHERE p.prosecdef AND has_function_privilege(%(r)s, p.oid, 'EXECUTE') ORDER BY 1"""
Q_M2 = """SELECT m.member::regrole::text, m.roleid::regrole::text, m.admin_option::text, m.inherit_option::text,
       m.set_option::text
  FROM pg_auth_members m WHERE m.member = %(r)s::regrole OR m.roleid = %(r)s::regrole ORDER BY 1, 2"""
Q_PATHS = """SELECT 'SET', r.rolname::text FROM pg_roles r WHERE r.rolname <> %(r)s AND pg_has_role(%(r)s, r.oid, 'SET')
 UNION ALL SELECT 'USAGE', r.rolname::text FROM pg_roles r WHERE r.rolname <> %(r)s AND pg_has_role(%(r)s, r.oid, 'USAGE')
 ORDER BY 1, 2"""
Q_USAGE = """SELECT 'schema', nspname::text FROM pg_namespace WHERE has_schema_privilege(%(r)s, oid, 'USAGE')
 UNION ALL SELECT 'database', 'TEMPORARY=' || has_database_privilege(%(r)s, current_database(), 'TEMPORARY')::text
 UNION ALL SELECT 'database', 'CONNECT=' || has_database_privilege(%(r)s, current_database(), 'CONNECT')::text
 ORDER BY 1, 2"""
WANT_USAGE = ["database|CONNECT=true", "database|TEMPORARY=true", "schema|information_schema", "schema|pg_catalog",
              "schema|public"]


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def canon(rows) -> tuple:
    lines = sorted(rows)
    return lines, sha("\n".join(lines))


def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def system_access_fixture() -> list:
    """The companion fixture's line list; its count, order and hash are asserted before any use (AC-M6PX-12)."""
    text = SYS_FILE.read_bytes().decode("utf-8").replace("\r\n", "\n")
    lines = text.removesuffix("\n").split("\n")
    ordered, digest = canon(lines)
    if len(lines) != N_SYS or len(set(lines)) != N_SYS or ordered != lines or digest != H_SYS:
        raise RuntimeError(f"system-access fixture custody: {len(lines)} lines, sha256 {digest}")
    return lines


# ------------------------------------------------------------------------------------------------- custody, condition 2
def load_migrations(directory: pathlib.Path) -> dict:
    """Ordered {file name: LF-normalised bytes}: exactly the bytes a run may send to the server."""
    return {p.name: p.read_bytes().replace(b"\r\n", b"\n") for p in sorted(pathlib.Path(directory).glob("*.sql"))}


def custody(loaded: dict) -> tuple:
    """§3.2 and AC-M6PX-8: (records, failures) for the ordered names, blob ids and loaded bytes."""
    failures, records = [], []
    prefixes = [n[:3] for n in loaded]
    if prefixes != [f"{i:03d}" for i in range(1, 10)]:
        failures.append(f"custody:prefixes {prefixes}")
    for name, data in loaded.items():
        blob = blob_id(data)
        records.append({"file": name, "blob": blob, "loaded_sha256": hashlib.sha256(data).hexdigest()})
        if CUSTODY.get(name) != blob:
            failures.append(f"custody:{name} blob {blob} != {CUSTODY.get(name)}")
    if not failures and sha("".join(r["blob"] + "\n" for r in records[:8])) != H_BLOBS:
        failures.append("custody:blob-list hash")
    return records, failures


def ledger_failures(c, records: list, where: str) -> list:
    """The ledger rows the run inserted, read back and compared with the loaded bytes."""
    rows = [list(r) for r in c.execute("SELECT name, sha256 FROM dpt_ops.schema_migrations ORDER BY name").fetchall()]
    return [] if rows == [[r["file"], r["loaded_sha256"]] for r in records] else [f"custody:{where} ledger differs"]


def condition2(loaded: dict) -> tuple:
    """§2.5 over every loaded migration: (report, failures). Up to 006 no GRANT may name dpt_guard; no file may hold an
    unclassified item; every pinned %s site must be present."""
    report, failures, seen = {}, [], set()
    for name, data in loaded.items():
        s = grammar.Scan()
        s.file(name, data.decode("utf-8"))
        grants = [f for f in s.findings if f.startswith("cond2:GRANT naming dpt_guard")]
        other = [f for f in s.findings
                 if not f.startswith(("cond2:GRANT naming dpt_guard", "cond2:REVOKE naming dpt_guard"))]
        report[name] = {"statements": len(s.statements), "dynamic_f1": len(s.dynamic), "grants_naming_dpt_guard": len(grants)}
        failures += [f"{f} [{name}]" for f in other]
        if name[:3] <= "006":
            failures += [f"{f} [{name}]" for f in grants]
        seen |= {tuple(x.split("|")[:4]) + (int(x.split("|")[4]),) for x in s.s_sites}
    failures += [f"cond2:stale %s pin {k[0]}" for k in sorted(grammar.PINNED_S_KEYS - seen)]
    return report, failures


# ------------------------------------------------------------------------------------------------- measurement
def _q(c, query: str, role: str | None = None) -> list:
    text = query if role is None else query.replace("%(r)s", sql.Literal(role).as_string(c))
    return [list(r) for r in c.execute(text).fetchall()]


def raw_ids(c, role: str) -> list:
    return sorted(r[0] for r in _q(c, Q_RAW, role) if r[2] == "true")


def measure_role(c, role: str) -> dict:
    """Every per-role value of conditions 1, 3 and 4 at the current prefix."""
    rec: dict = {}
    raw = _q(c, Q_RAW, role)
    rec["raw_ids"], rec["raw_ids_sha256"] = canon(r[0] for r in raw if r[2] == "true")
    rec["raw_nondefault_acl"] = [r[0] for r in raw if r[2] == "true" and r[1] != "true"]
    rec["reachable_m6"] = [r[0] for r in raw if r[3] == "true"]
    rec["raw_report"] = [{"routine": r[0], "acl_source": "default PUBLIC" if r[1] == "true" else "explicit ACL"}
                         for r in raw if r[2] == "true"]
    m5 = _q(c, Q_M5, role)
    rec["m5_relations"] = len(m5)
    rec["m5_table"] = sorted(r[0] for r in m5 if r[2] == "true")
    rec["m5_column_only"] = sorted(r[0] for r in m5 if r[3] == "true" and r[2] != "true")
    rec["m5_sources"] = {}
    if rec["m5_table"] or rec["m5_column_only"]:
        for rel, lvl, src in _q(c, Q_M5SRC, role):
            rec["m5_sources"].setdefault(f"{rel}|{lvl}", []).append(src)

    def column_field(r) -> str:
        field = "colSELECT" if r[9] == "true" else "-"
        for k, p in enumerate(COLPRIVS):                     # held on a column without the table privilege
            if r[10 + k] == "true" and r[2 + PRIVS.index(p)] != "true":
                field += "+col" + p
        return field
    rec["system_access"], rec["system_access_sha256"] = canon(
        "|".join([r[0], ",".join(p for p, v in zip(PRIVS, r[2:9]) if v == "true"), column_field(r), "PUBLIC:" + r[13]])
        for r in _q(c, Q_SYS, role) if "true" in r[2:13])
    m7 = _q(c, Q_M7, role)
    rec["m7_raw_definer"] = len(m7)
    rec["m7_reachable"] = sorted(r[0] for r in m7 if r[1] == "true")
    rec["m2_edges"] = ["|".join(r) for r in _q(c, Q_M2, role)]
    paths = _q(c, Q_PATHS, role)
    rec["set_paths"] = sorted(r[1] for r in paths if r[0] == "SET")
    rec["usage_paths"] = sorted(r[1] for r in paths if r[0] == "USAGE")
    rec["usage"] = ["|".join(r) for r in _q(c, Q_USAGE, role)]
    return rec


def measure_objects(c) -> dict:
    """AC-M6PX-5: every pg_depend row on a dpt_guard routine and the exact trigger tuples."""
    dep, trig = _q(c, Q_DEP), _q(c, Q_TRIG)
    out = {"depend_rows": dep, "depend_sha256": canon("|".join(r) for r in dep)[1]}
    out["trigger_identity_sha256"] = canon("|".join([r[0], r[1], r[7]]) for r in trig)[1]
    out["trigger_tuple_sha256"] = canon("|".join([*r[:6], r[7]]) for r in trig)[1]
    out["trigger_internal"] = [r[1] for r in trig if r[6] == "true"]
    return out


def measure_prefix(c, prefix: str, roles: dict) -> dict:
    """One prefix for every role. 001..004 need the raw set only (AC-M6PX-7)."""
    if prefix in EARLY:
        return {label: {"raw_ids": raw_ids(c, role)} for label, role in roles.items()}
    out = {label: measure_role(c, role) for label, role in roles.items()}
    if prefix in ("005", "006"):
        out["objects"] = measure_objects(c)
    return out


# ------------------------------------------------------------------------------------------------- evaluation
def evaluate(rec: dict) -> dict:
    """Conditions 1 to 5 on one run's record. Returns {"rule", "status_005_006", "failures"}.

    `rec`: custody_failures, condition2_failures, prefix{pfx: {label: measurement, "objects"}}, login (L's role name)."""
    failures = list(rec["custody_failures"])
    if failures:                                              # AC-M6PX-8: a lapse applies the literal M6 everywhere
        _literal(rec, failures)
        return {"rule": "literal (custody lapse)", "status_005_006": "FAIL (literal M6; custody lapse)",
                "failures": failures}
    P = rec["prefix"]
    missing = [f"not measured:{p}:{r}" for p in [f"{i:03d}" for i in range(1, 10)] for r in LABELS
               if r not in P.get(p, {})]
    if missing:
        return {"rule": "M6-PX", "status_005_006": "FAIL (incomplete run)", "failures": missing}
    failures += rec["condition2_failures"]
    for pfx in ("005", "006"):
        _conditions_1_3_4(pfx, P[pfx], rec["login"], failures)
    held = not failures                                       # conditions 1 to 4
    for pfx in EARLY:
        for r in LABELS:
            if P[pfx][r]["raw_ids"]:
                failures.append(f"AC7:{pfx}:{r} raw not empty {P[pfx][r]['raw_ids']}")
    before = len(failures)
    for pfx in ("007", "008"):
        for r in LABELS:
            if P[pfx][r]["raw_ids"]:
                failures.append(f"cond5:{pfx}:{r} raw set not empty at {pfx} {P[pfx][r]['raw_ids']}")
    _final("cond5", P["009"], failures)
    if len(failures) > before:
        failures.append(NOT_PROMOTED)
    status = PASS if not failures else "PROVISIONAL, not promoted" if held else "FAIL"
    return {"rule": "M6-PX", "status_005_006": status, "failures": failures}


def _final(tag: str, final: dict, failures: list) -> None:
    for r in LABELS:
        want, got = set() if r == "probe" else {PRINCIPAL}, set(final[r]["raw_ids"])
        failures += [f"{tag}:009:{r} extra final routine {x}" for x in sorted(got - want)]
        failures += [f"{tag}:009:{r} missing required routine {x}" for x in sorted(want - got)]


def _literal(rec: dict, failures: list) -> None:
    P = rec["prefix"]
    for pfx in [f"{i:03d}" for i in range(1, 9)]:
        for r in LABELS:
            if r not in P.get(pfx, {}):
                failures.append(f"literal-M6:{pfx}:{r} not measured")
            elif P[pfx][r]["raw_ids"]:
                failures.append(f"literal-M6:{pfx}:{r} raw not empty ({len(P[pfx][r]['raw_ids'])})")
    if all(r in P.get("009", {}) for r in LABELS):
        _final("literal-M6", P["009"], failures)
    else:
        failures.append("literal-M6:009 not measured")


def _conditions_1_3_4(pfx: str, m_all: dict, login: str, failures: list) -> None:
    def check(ok: bool, what: str) -> None:
        if not ok:
            failures.append(what)
    fixture = system_access_fixture()
    for r in LABELS:
        m = m_all[r]
        check(m["raw_ids_sha256"] == H_SET[pfx], f"cond1:{pfx}:{r} raw set hash {m['raw_ids_sha256']}")
        check(m["raw_nondefault_acl"] == [], f"cond1/2:{pfx}:{r} non-default ACL {m['raw_nondefault_acl']}")
        check(m["reachable_m6"] == [], f"cond3:{pfx}:{r} reachable M6 {m['reachable_m6']}")
        for kind, rels, level in (("table", m["m5_table"], "table"), ("column", m["m5_column_only"], "column")):
            for rel in rels:
                src = ",".join(sorted(m["m5_sources"].get(f"{rel}|{level}", ["unknown"])))
                check(False, f"cond3:{pfx}:{r} M5 {kind} privilege {rel} source {src}")
        rr = m.get("raw_report")
        check(isinstance(rr, list) and rr != [] and [x["routine"] for x in rr] == m["raw_ids"]
              and all(x["acl_source"] == "default PUBLIC" for x in rr), f"cond4:{pfx}:{r} raw reporting missing or wrong")
        check(m["m7_reachable"] == [], f"cond3:{pfx}:{r} M7 reachable {m['m7_reachable']}")
        check(m["usage"] == WANT_USAGE, f"cond3:{pfx}:{r} usage {m['usage']}")
        lost, extra = sorted(set(fixture) - set(m["system_access"])), sorted(set(m["system_access"]) - set(fixture))
        check(not lost and not extra and len(m["system_access"]) == N_SYS and m["system_access_sha256"] == H_SYS,
              f"cond3(b):{pfx}:{r} system access vs fixture: missing {lost[:5]} extra {extra[:5]}")
    edge = [f"{login}|{GROUP}|false|true|false"]               # member|role|ADMIN|INHERIT|SET (contract r7 §7.6 M2)
    for r, edges, usage_paths in (("probe", [], []), ("G", edge, []), ("L", edge, [GROUP])):
        m = m_all[r]
        check(m["m2_edges"] == edges, f"cond3:{pfx}:{r} M2 edges {m['m2_edges']}")
        check(m["set_paths"] == [], f"cond3:{pfx}:{r} SET paths {m['set_paths']}")
        check(m["usage_paths"] == usage_paths, f"cond3:{pfx}:{r} USAGE paths {m['usage_paths']}")
    objs = m_all["objects"]
    dep = objs["depend_rows"]
    if pfx == "005":
        check(dep == [], f"cond3:005 dependents {len(dep)}")
        for row in dep:
            check(False, f"cond3:005 forbidden dependent class {row[0]} {row[3]}")
    else:
        check(len(dep) == 196, f"cond3:006 dependent count {len(dep)}")
        check(all(x[0] == "pg_trigger" and x[1] == "n" and x[2] == "trigger" and x[3] != "?" for x in dep),
              "cond3:006 dependent class/type/identity")
        check(objs["trigger_identity_sha256"] == H_TRIG_ID, f"AC5:trigger identity hash {objs['trigger_identity_sha256']}")
        check(objs["trigger_tuple_sha256"] == H_TRIG_TUPLE, f"AC5:trigger tuple hash {objs['trigger_tuple_sha256']}")
        check(objs["trigger_internal"] == [], "AC5:internal triggers")


# ------------------------------------------------------------------------------------------------- cluster roles
@contextlib.contextmanager
def only_member(admin, login: str):
    """Hold G at the contract's M2 shape (its only member is L) for the duration of a measurement.

    A fresh cluster needs nothing. In a full regression, finished test classes leave their synthetic LOGINs as members
    of G; those memberships are revoked here and granted again with the same options afterwards, and the restored rows
    are compared. Yields the list of set-aside members so that the report shows whether the cluster was fresh."""
    query = ("SELECT m.member::regrole::text, m.grantor::regrole::text, m.inherit_option, m.set_option, m.admin_option"
             " FROM pg_auth_members m WHERE m.roleid = %s::regrole ORDER BY 1")
    with admin("postgres") as c:
        before = c.execute(query, (GROUP,)).fetchall()
        others = [r for r in before if r[0] != login]
        if any(r[1] != "postgres" for r in others):
            raise RuntimeError("unexpected grantor of a G membership")
        for r in others:
            c.execute(sql.SQL("REVOKE {} FROM {}").format(sql.Identifier(GROUP), sql.Identifier(r[0])))
    try:
        yield [r[0] for r in others]
    finally:
        with admin("postgres") as c:
            for name, _, inherit, set_, admin_ in others:
                c.execute(sql.SQL("GRANT {} TO {} WITH INHERIT {}, SET {}, ADMIN {}").format(
                    sql.Identifier(GROUP), sql.Identifier(name), *(sql.SQL("TRUE" if x else "FALSE")
                                                                   for x in (inherit, set_, admin_))))
            if c.execute(query, (GROUP,)).fetchall() != before:
                raise RuntimeError("the G memberships were not restored")
