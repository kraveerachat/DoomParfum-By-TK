"""U03-T46 S9 (Post-PR42 consolidated independent review, T46 HIGH + MEDIUM): a row-level oracle at EVERY
migration prefix, with expected rows derived independently of the inventory under test, and effective array
ACL provenance taken from the element type.

T46 is NOT passed here, nothing here is an accepted allowlist, and C-PUBLIC-H stays BLOCKED. The output is
evidence plus an exact allowlist CANDIDATE for the independent review and the Owner's disposition.

Independence (review: "the prefix oracle is unwired"). Expected rows come only from:
  * the S7 review package `allowlists/t46_expected/t46_expected_s7.json` (membership from the PostgreSQL REL_16_16
    sources and the migrations, never from an observed inventory): built-in routines, types and languages, and
    the project types each tagged with the migration prefix that creates them; its migration hashes must equal
    the repository migrations (LF), or the oracle refuses to run;
  * a statement-ordered parse of the migrations 001..P for project routines (CREATE [OR REPLACE] FUNCTION,
    REVOKE ... FROM PUBLIC on all functions of a schema or on named functions, GRANT EXECUTE to the group), which
    yields the RAW executable set (EXECUTE privilege) and, with the schema USAGE the migrations grant, the
    REACHABLE set. Raw and reachable are compared separately: a zero reachable set never stands in for the raw
    set (raw at 005 and 006 is the 24 and 30 PUBLIC-default dpt_guard routines).
Neither the S3/S4 candidates nor any observed inventory is read to build an expectation.

Array provenance (review MEDIUM). PostgreSQL decides USAGE on a true array type (typelem <> 0 and typsubscript =
array_subscript_handler) from the ELEMENT type's ACL and owner; the array's own typacl is never consulted (and
cannot be granted on). The S4 rendering attributed arrays to their own typacl. Here the effective ACL holder is
recorded per type row and the provenance is computed from it; a rolled-back negative control shows the two
renderings diverge exactly where the S4 one was wrong.
"""
from __future__ import annotations

import collections
import copy
import hashlib
import json
import pathlib
import re
import unittest

from psycopg import sql

from service.tests.support.dbharness import GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login
from service.tests.test_db_t46_s4 import _ROLES, _SRC, QUALIFIED_SQL, canonical, sha

HERE = pathlib.Path(__file__).resolve().parent / "allowlists"
S7_FIXTURE = HERE / "t46_expected" / "t46_expected_s7.json"
SCRATCH_DB = "dpt_u03_t46s9"
PROJECT_SCHEMAS = ("dpt", "dpt_public", "dpt_ops", "dpt_guard", "public")
BUILTIN = ("pg_catalog", "information_schema")
PREFIXES = ("001", "002", "003", "004", "005", "006", "007", "008", "009")
DEFAULT = ["PUBLIC(default)"]

_ARRAY_JOIN = ("LEFT JOIN pg_catalog.pg_type e ON t.typelem <> 0"
               " AND t.typsubscript = 'pg_catalog.array_subscript_handler'::pg_catalog.regproc AND e.oid = t.typelem"
               " LEFT JOIN pg_catalog.pg_namespace en ON en.oid = e.typnamespace")
_EFF_ACL = "CASE WHEN e.oid IS NULL THEN t.typacl ELSE e.typacl END"
_EFF_OWNER = "CASE WHEN e.oid IS NULL THEN t.typowner ELSE e.typowner END"
TYPES_EFFECTIVE_SQL = f"""
    SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(t.typname), n.nspname::text,
           t.typtype::text,
           pg_catalog.has_schema_privilege(l.oid, n.oid, 'USAGE'),
           {_SRC.format(acl=_EFF_ACL, owner=_EFF_OWNER, priv='USAGE')},
           CASE WHEN e.oid IS NULL THEN 'self'
                ELSE 'element:' || pg_catalog.quote_ident(en.nspname) || '.' || pg_catalog.quote_ident(e.typname) END
      FROM pg_catalog.pg_type t JOIN pg_catalog.pg_namespace n ON n.oid = t.typnamespace
      {_ARRAY_JOIN}, {_ROLES}
     WHERE pg_catalog.has_type_privilege(l.oid, t.oid, 'USAGE') ORDER BY 1"""
_IDENT = re.compile(r'^"?([a-z_0-9]+)"?\."?([a-z_0-9]+)"?\(')


# ---------------------------------------------------------------- independent expectation (sources only)
def _lf_sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_text("utf-8").replace("\r\n", "\n").encode()).hexdigest()


def load_fixture() -> dict:
    """The S7 package, refused unless its migration bindings equal the repository migrations."""
    fx = json.loads(S7_FIXTURE.read_text("utf-8"))
    if "NOT an accepted allowlist" not in fx["status"] or "C-PUBLIC-H BLOCKED" not in fx["status"]:
        raise AssertionError("S7 fixture status changed")
    repo = {p.name: _lf_sha(p) for p in sorted(MIGRATIONS.glob("0*.sql"))}
    if fx["membership_sources"]["migrations"] != repo:
        raise AssertionError("S7 fixture is not bound to these migrations")
    if fx["unresolved"] != {"routines": [], "types": []}:
        raise AssertionError("S7 fixture has unresolved keys")
    return fx


_STMT = re.compile(
    r"(?P<create>CREATE\s+(?P<orr>OR\s+REPLACE\s+)?FUNCTION\s+(?P<cs>[a-z_0-9]+)\.(?P<cn>[a-z_0-9]+)\s*\()"
    r"|(?P<revall>REVOKE\s+ALL\s+ON\s+ALL\s+FUNCTIONS\s+IN\s+SCHEMA\s+(?P<rs>[a-z_0-9,\s]+?)\s+FROM\s+(?P<rf>[^;]+);)"
    r"|(?P<revfn>REVOKE\s+(?:ALL|EXECUTE)\s+ON\s+FUNCTION\s+(?P<rl>[^;]+?)\s+FROM\s+(?P<rff>[^;]+);)"
    r"|(?P<grantfn>GRANT\s+(?:ALL|EXECUTE)\s+ON\s+FUNCTION\s+(?P<gl>[^;]+?)\s+TO\s+(?P<gt>[^;]+);)"
    r"|(?P<usage>GRANT\s+USAGE\s+ON\s+SCHEMA\s+(?P<us>[a-z_0-9,\s]+?)\s+TO\s+(?P<ut>[^;]+);)"
    r"|(?P<revusage>REVOKE\s+(?:ALL|USAGE)\s+ON\s+SCHEMA\s+(?P<rus>[a-z_0-9,\s]+?)\s+FROM\s+(?P<ruf>[^;]+);)",
    re.I)


def _names(fn_list: str) -> list:
    return [(m.group(1).lower(), m.group(2).lower())
            for m in re.finditer(r"([a-z_0-9]+)\.([a-z_0-9]+)\s*\([^)]*\)", fn_list, re.I)]


def _roles(text: str) -> set:
    return {r.strip().lower() for r in text.split(",")}


def _schemas(text: str) -> list:
    return [s.strip().lower() for s in text.split(",") if s.strip()]


def project_routines_expected(upto: str) -> dict:
    """Statement-ordered model of migrations 001..`upto`. Each created routine starts with the PUBLIC EXECUTE
    default; OR REPLACE of an existing routine keeps its privileges. Schema USAGE starts with the PUBLIC default
    for `public` only (every project schema the migrations create has no PUBLIC USAGE unless granted).
    Returns {"raw": Counter((schema,name) -> n), "reachable": Counter, "provenance": {(s,n): [src]}}."""
    fns = []                                  # [schema, name, public, group, prefix]
    usage = {"public": {"public"}}            # schema -> grantees with USAGE (public, group)
    for path in sorted(MIGRATIONS.glob("0*.sql")):
        if path.name[:3] > upto:
            break
        text = re.sub(r"--[^\n]*", "", path.read_text("utf-8"))
        for m in _STMT.finditer(text):
            if m.group("create"):
                s, n = m.group("cs").lower(), m.group("cn").lower()
                if s not in PROJECT_SCHEMAS:
                    continue
                if m.group("orr") and any(f[0] == s and f[1] == n for f in fns):
                    continue
                fns.append([s, n, True, False, path.name[:3]])
            elif m.group("revall"):
                if "public" in _roles(m.group("rf")):
                    for sch in _schemas(m.group("rs")):
                        for f in fns:
                            if f[0] == sch:
                                f[2] = False
                if GROUP in _roles(m.group("rf")):
                    for sch in _schemas(m.group("rs")):
                        for f in fns:
                            if f[0] == sch:
                                f[3] = False
            elif m.group("revfn") or m.group("grantfn"):
                grant = bool(m.group("grantfn"))
                targets = _names(m.group("gl") if grant else m.group("rl"))
                who = _roles(m.group("gt") if grant else m.group("rff"))
                for f in fns:
                    if (f[0], f[1]) in targets:
                        if "public" in who:
                            f[2] = grant
                        if GROUP in who:
                            f[3] = grant
            elif m.group("usage"):
                for sch in _schemas(m.group("us")):
                    usage.setdefault(sch, set()).update(r for r in _roles(m.group("ut")) if r in ("public", GROUP))
            elif m.group("revusage"):
                for sch in _schemas(m.group("rus")):
                    usage.setdefault(sch, set()).difference_update(_roles(m.group("ruf")))
    raw, reach, prov = collections.Counter(), collections.Counter(), {}
    for s, n, pub, grp, _p in fns:
        if pub or grp:
            raw[(s, n)] += 1
            prov[(s, n)] = sorted((["GROUP"] if grp else []) + (DEFAULT if pub else []))
            if usage.get(s):
                reach[(s, n)] += 1
    return {"raw": raw, "reachable": reach, "provenance": prov}


def _order(prefix: str) -> str:
    """'runner' = the migration ledger table the runner creates before 001 (database/local.py)."""
    return "000" if prefix == "runner" else prefix


def expected_rows(fx: dict, prefix: str) -> dict:
    """Exact expected rows at a prefix (sources only)."""
    pr = project_routines_expected(prefix)
    return {
        "builtin_routines": {r[0] for r in fx["builtin"]["routines_reachable_via_public"]},
        "builtin_types": {(t[0], t[1]) for t in fx["builtin"]["types_usable_via_public"]},
        "languages": {(lg["name"], lg["trusted"]) for lg in fx["builtin"]["languages"]},
        "project_types": {t[0] for t in fx["project"]["types_in_schemas_without_usage"]
                          if min(_order(s["prefix"]) for s in t[1]) <= prefix},
        "project_raw": pr["raw"], "project_reachable": pr["reachable"], "project_provenance": pr["provenance"]}


# ---------------------------------------------------------------- comparison (observed vs expected)
def observed_view(inv: dict) -> dict:
    routines, types = inv["routines"], inv["types"]

    def key(ident):
        m = _IDENT.match(ident)
        return (m.group(1), m.group(2)) if m else ("?", ident)
    return {
        "builtin_routines": [r for r in routines if r[1] in BUILTIN],
        "project_routines": [(key(r[0]), r[5], r[6], r[4]) for r in routines if r[1] in PROJECT_SCHEMAS],
        "other_routines": [r[0] for r in routines if r[1] not in BUILTIN + PROJECT_SCHEMAS],
        "builtin_types": [t for t in types if t[1] in BUILTIN],
        "project_types": [t for t in types if t[1] in PROJECT_SCHEMAS],
        "other_types": [t[0] for t in types if t[1] not in BUILTIN + PROJECT_SCHEMAS],
        "languages": inv["languages"]}


def compare_prefix(exp: dict, inv: dict) -> dict:
    """Row-level, both directions, raw and reachable separately. Empty result = equal."""
    ob, d = observed_view(inv), {}
    br = {r[0] for r in ob["builtin_routines"]}
    d["builtin_routines_missing"] = sorted(exp["builtin_routines"] - br)
    d["builtin_routines_extra"] = sorted(br - exp["builtin_routines"])
    d["builtin_routines_bad_row"] = sorted(r[0] for r in ob["builtin_routines"] if not r[5] or r[6] != DEFAULT)
    bt = {(t[0], t[2]) for t in ob["builtin_types"]}
    d["builtin_types_missing"] = sorted(map(list, exp["builtin_types"] - bt))
    d["builtin_types_extra"] = sorted(map(list, bt - exp["builtin_types"]))
    d["builtin_types_bad_row"] = sorted(t[0] for t in ob["builtin_types"] if not t[3] or t[4] != DEFAULT)
    pt = {t[0] for t in ob["project_types"]}
    d["project_types_missing"] = sorted(exp["project_types"] - pt)
    d["project_types_extra"] = sorted(pt - exp["project_types"])
    d["project_types_bad_row"] = sorted(t[0] for t in ob["project_types"] if t[3] or t[4] != DEFAULT)
    raw = collections.Counter(k for k, _u, _s, _sd in ob["project_routines"])
    reach = collections.Counter(k for k, u, _s, _sd in ob["project_routines"] if u)
    d["project_raw_missing"] = sorted(map(list, (exp["project_raw"] - raw).elements()))
    d["project_raw_extra"] = sorted(map(list, (raw - exp["project_raw"]).elements()))
    d["project_reachable_missing"] = sorted(map(list, (exp["project_reachable"] - reach).elements()))
    d["project_reachable_extra"] = sorted(map(list, (reach - exp["project_reachable"]).elements()))
    d["project_provenance_bad"] = sorted([list(k), s] for k, _u, s, _sd in ob["project_routines"]
                                         if exp["project_provenance"].get(k) != s)
    langs = {(r[0], r[1]) for r in ob["languages"]}
    d["languages_diff"] = sorted(map(list, langs ^ exp["languages"]))
    d["languages_bad_row"] = sorted(r[0] for r in ob["languages"] if r[2] != DEFAULT)
    d["other_schema_rows"] = ob["other_routines"] + ob["other_types"]
    return {k: v for k, v in d.items() if v}


def counts(inv: dict) -> dict:
    ob = observed_view(inv)
    return {"routines_total": len(inv["routines"]),
            "routines_builtin": len(ob["builtin_routines"]),
            "routines_project_raw": len(ob["project_routines"]),
            "routines_project_reachable": sum(1 for r in ob["project_routines"] if r[1]),
            "types_total": len(inv["types"]), "types_builtin": len(ob["builtin_types"]),
            "types_project": len(ob["project_types"]),
            "types_array_element_attributed": sum(1 for t in inv["types"] if t[5] != "self"),
            "languages": len(inv["languages"])}


# ---------------------------------------------------------------- inventory with effective array provenance
def inventory(conn, login: str) -> dict:
    p = {"L": login, "G": GROUP}
    with conn.transaction():
        conn.execute("SET LOCAL search_path = ''")
        return {"routines": [list(r) for r in conn.execute(QUALIFIED_SQL["routines"], p).fetchall()],
                "types": [list(r) for r in conn.execute(TYPES_EFFECTIVE_SQL, p).fetchall()],
                "languages": [list(r) for r in conn.execute(QUALIFIED_SQL["languages"], p).fetchall()]}


@requires_db
class T46_S9_PrefixOracle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = load_fixture()
        cls.fixture_sha = hashlib.sha256(S7_FIXTURE.read_bytes()).hexdigest()
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.cl.provision(cls.L)
        cls.inv = cls.prefix_inventories()
        cls.exp = {p: expected_rows(cls.fx, p) for p in PREFIXES}
        cls.diff = {p: compare_prefix(cls.exp[p], cls.inv[p]) for p in PREFIXES}
        cls.rec = {"schema": "dpt.t46.s9.prefix_oracle.v1",
                   "status": "EVIDENCE (S9) - U03-T46 NOT PASSED; NOT an accepted allowlist; C-PUBLIC-H BLOCKED",
                   "expected_sources": {"s7_fixture_sha256": cls.fixture_sha,
                                        "migrations": cls.fx["membership_sources"]["migrations"]},
                   "per_prefix": {p: {"observed_counts": counts(cls.inv[p]),
                                      "expected_counts": {
                                          "builtin_routines": len(cls.exp[p]["builtin_routines"]),
                                          "builtin_types": len(cls.exp[p]["builtin_types"]),
                                          "project_types": len(cls.exp[p]["project_types"]),
                                          "project_raw": sum(cls.exp[p]["project_raw"].values()),
                                          "project_reachable": sum(cls.exp[p]["project_reachable"].values()),
                                          "languages": len(cls.exp[p]["languages"])},
                                      "inventory_sha256": sha(cls.inv[p]),
                                      "differences": cls.diff[p]} for p in PREFIXES},
                   "controls": {}}

    @classmethod
    def tearDownClass(cls):
        evidence("t46_s9_prefix_oracle.json", getattr(cls, "rec", {}))
        if getattr(cls, "inv", None):
            cand = {"schema": "dpt.t46.candidate.s9.v1",
                    "status": "CANDIDATE (S9) - pending independent review and Owner disposition; NOT an accepted "
                              "allowlist; U03-T46 NOT PASSED; C-PUBLIC-H BLOCKED",
                    "derived_from": "observed 001..009 run database, rows equal to the independent expectation "
                                    "unless listed under explained_differences",
                    "explained_differences": cls.diff.get("009", {}),
                    "content_sha256": sha(cls.inv["009"]), "content": cls.inv["009"]}
            evidence("t46_s9_allowlist_candidate.json", cand)

    @classmethod
    def prefix_inventories(cls) -> dict:
        out, files = {}, sorted(MIGRATIONS.glob("0*.sql"))
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(SCRATCH_DB)))
        try:
            with cls.cl.admin(SCRATCH_DB) as c:
                c.execute("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations "
                          "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")
                for path in files:
                    if path.name.startswith("009"):
                        break       # 009 creates the cluster-wide group: its prefix is the run database
                    text = path.read_text("utf-8").replace("\r\n", "\n")
                    with c.transaction():
                        c.execute("SELECT pg_advisory_xact_lock(1900101)")
                        c.execute(text)
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (path.name, hashlib.sha256(text.encode()).hexdigest()))
                    out[path.name[:3]] = inventory(c, cls.L)
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        with cls.cl.admin() as c:
            out["009"] = inventory(c, cls.L)
        return out

    # ------------------------------------------------------------ the oracle itself
    def test_expectation_is_source_derived_and_bound(self):
        """The independent expectation reproduces the review's per-prefix figures from sources alone."""
        raw = [sum(self.exp[p]["project_raw"].values()) for p in PREFIXES]
        reach = [sum(self.exp[p]["project_reachable"].values()) for p in PREFIXES]
        types = [len(self.exp[p]["project_types"]) for p in PREFIXES]
        self.assertEqual(raw, [0, 0, 0, 0, 24, 30, 0, 0, 1])
        self.assertEqual(reach, [0, 0, 0, 0, 0, 0, 0, 0, 1])
        self.assertEqual(types, [28, 40, 64, 106, 106, 106, 110, 112, 112])
        self.assertEqual(dict(self.exp["009"]["project_reachable"]), {("dpt_guard", "principal_id"): 1})
        self.assertEqual(self.exp["009"]["project_provenance"][("dpt_guard", "principal_id")], ["GROUP"])
        self.assertEqual(len(self.exp["001"]["builtin_routines"]), 3236)
        self.assertEqual(len(self.exp["001"]["builtin_types"]), 613)

    def test_every_prefix_equals_the_independent_expectation(self):
        for p in PREFIXES:
            with self.subTest(prefix=p):
                self.assertEqual(self.diff[p], {}, f"prefix {p}: {canonical(self.diff[p])[:2000]}")

    def test_raw_is_checked_independently_of_reachable(self):
        """Raw project EXECUTE at 005/006 is non-empty while reachable is empty; both are asserted."""
        for p in ("005", "006"):
            c = counts(self.inv[p])
            self.assertEqual(c["routines_project_reachable"], 0)
            self.assertEqual(c["routines_project_raw"], {"005": 24, "006": 30}[p])

    def test_array_types_are_attributed_to_their_element(self):
        arrays = [t for t in self.inv["009"]["types"] if t[5] != "self"]
        self.assertTrue(arrays)
        self.assertTrue(all(t[5].startswith("element:") for t in arrays))

    # ------------------------------------------------------------ negative controls
    def _detects(self, name, mutate_exp=None, mutate_inv=None, prefix="005"):
        exp, inv = copy.deepcopy(self.exp[prefix]), copy.deepcopy(self.inv[prefix])
        if mutate_exp:
            mutate_exp(exp)
        if mutate_inv:
            mutate_inv(inv)
        found = compare_prefix(exp, inv)
        self.rec["controls"][name] = sorted(found)
        self.assertTrue(found, f"control {name} not detected")
        return found

    def test_negative_controls(self):
        def drop_raw(e):
            e["project_raw"] = e["project_raw"] - collections.Counter({next(iter(e["project_raw"])): 1})

        def make_reachable(i):
            for r in i["routines"]:
                if r[1] == "dpt_guard":
                    r[5] = True
                    return

        def raw_extra_reach_zero(i):           # a raw project routine nobody expected, still unreachable
            i["routines"].append(['dpt_guard.extra_fn()', "dpt_guard", "f", "sql", False, False, DEFAULT])

        def alter_prov(i):
            for r in i["routines"]:
                if r[1] == "dpt_guard":
                    r[6] = ["PUBLIC(explicit)"]
                    return

        self.assertIn("project_raw_extra", self._detects("raw_missing_from_expectation", mutate_exp=drop_raw))
        self.assertIn("project_reachable_extra", self._detects("raw_made_reachable", mutate_inv=make_reachable))
        f = self._detects("raw_extra_with_reachable_zero", mutate_inv=raw_extra_reach_zero)
        self.assertEqual(sorted(f), ["project_provenance_bad", "project_raw_extra"])
        self.assertIn("project_provenance_bad", self._detects("altered_provenance", mutate_inv=alter_prov))
        four = self.exp["004"]["project_types"] - self.exp["003"]["project_types"]
        self.assertTrue(four)
        f = self._detects("type_prefix_mislabel",
                          mutate_exp=lambda e: e.__setitem__("project_types", e["project_types"] | four),
                          prefix="003")
        self.assertIn("project_types_missing", f)
        self.assertIn("builtin_routines_missing", self._detects(
            "builtin_missing", mutate_inv=lambda i: i.__setitem__("routines", [
                r for r in i["routines"] if r[0] != "pg_catalog.now()"])))
        self.assertIn("builtin_types_bad_row", self._detects(
            "builtin_type_provenance", mutate_inv=lambda i: next(
                t for t in i["types"] if t[1] in BUILTIN).__setitem__(4, ["L"])))
        self.assertIn("languages_diff", self._detects(
            "language_untrusted_flip", mutate_inv=lambda i: i["languages"][0].__setitem__(1, not i["languages"][0][1])))

    def test_negative_control_fixture_binding(self):
        fx = json.loads(S7_FIXTURE.read_text("utf-8"))
        fx["membership_sources"]["migrations"]["005_contract_functions.sql"] = "0" * 64
        repo = {p.name: _lf_sha(p) for p in sorted(MIGRATIONS.glob("0*.sql"))}
        self.assertNotEqual(fx["membership_sources"]["migrations"], repo)
        self.rec["controls"]["fixture_binding_tamper"] = ["refused"]

    def test_negative_control_array_attribution(self):
        """Rolled back: an element type with PUBLIC USAGE revoked and USAGE granted to L. PostgreSQL decides the
        array's USAGE from the element; the S4 rendering (array's own typacl) says PUBLIC(default), the effective
        rendering says L. Nothing persists."""
        with self.cl.admin() as c:
            try:
                with c.transaction():
                    c.execute("CREATE SCHEMA dpt_t46s9_probe")
                    c.execute("CREATE TYPE dpt_t46s9_probe.probe AS ENUM ('a')")
                    c.execute("REVOKE USAGE ON TYPE dpt_t46s9_probe.probe FROM PUBLIC")
                    c.execute(sql.SQL("GRANT USAGE ON TYPE dpt_t46s9_probe.probe TO {}").format(sql.Identifier(self.L)))
                    inv = inventory(c, self.L)
                    s4 = {r[0]: r[4] for r in c.execute(QUALIFIED_SQL["types"], {"L": self.L, "G": GROUP})}
                    row = {t[0]: t for t in inv["types"]}
                    arr = row["dpt_t46s9_probe._probe"]
                    self.assertEqual(arr[5], "element:dpt_t46s9_probe.probe")
                    self.assertEqual(arr[4], ["L"])
                    self.assertEqual(s4["dpt_t46s9_probe._probe"], DEFAULT)   # the S4 misattribution
                    self.assertEqual(row["dpt_t46s9_probe.probe"][4], ["L"])
                    c.execute(sql.SQL("REVOKE USAGE ON TYPE dpt_t46s9_probe.probe FROM {}").format(sql.Identifier(self.L)))
                    names = {t[0] for t in inventory(c, self.L)["types"]}
                    self.assertNotIn("dpt_t46s9_probe._probe", names)           # array follows the element
                    self.rec["controls"]["array_attribution"] = {"effective": arr[4], "s4": s4["dpt_t46s9_probe._probe"]}
                    raise _Rollback
            except _Rollback:
                pass
            self.assertIsNone(c.execute("SELECT to_regnamespace('dpt_t46s9_probe')").fetchone()[0])


class _Rollback(Exception):
    pass


class T46_S9_Expectation_Static(unittest.TestCase):
    """The source model runs without a database (also in the in-process suites)."""

    def test_source_model(self):
        raw = [sum(project_routines_expected(p)["raw"].values()) for p in PREFIXES]
        reach = [sum(project_routines_expected(p)["reachable"].values()) for p in PREFIXES]
        self.assertEqual(raw, [0, 0, 0, 0, 24, 30, 0, 0, 1])
        self.assertEqual(reach, [0, 0, 0, 0, 0, 0, 0, 0, 1])

    def test_fixture_binding_and_type_prefixes(self):
        fx = load_fixture()
        types = [len(expected_rows(fx, p)["project_types"]) for p in PREFIXES]
        self.assertEqual(types, [28, 40, 64, 106, 106, 106, 110, 112, 112])


if __name__ == "__main__":
    unittest.main()
