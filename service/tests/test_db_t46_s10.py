"""U03-T46 S10 delta (Codex S10 T46 review: S9-N1..S9-N4 and the T46-1 / T46-2 residuals). Builds on the S9 prefix
oracle (`test_db_t46_s9.py`, unchanged) and closes its lossy points. Evidence only: T46 is NOT passed here,
nothing here is an accepted allowlist, and C-PUBLIC-H stays BLOCKED.

* S9-N1 (project routine identity): the expectation is now a complete row per routine signature, derived from a
  dollar-quote-aware, statement-ordered parse of the migrations: qualified identity with argument names and
  types (defaults removed), kind, language, SECURITY DEFINER, schema reachability and EXECUTE provenance. `OR
  REPLACE` keeps privileges but takes the new language / security attributes (008 makes serialize_write SECURITY
  DEFINER). Observed rows are compared as whole rows, both directions, at every prefix.
* S9-N2 (fixture binding): the tamper controls go through the real `load_fixture()` and record its refusal.
* S9-N3 (row-complete evidence): for every prefix the canonical expected and observed rows are retained with
  their SHA-256 (`t46_s10_prefix_rows.json`), so the comparison can be redone from the artifact alone.
* S9-N4 (provenance): built-in rows carry their S7 source references; project type rows carry the source file,
  line and prefix, and their type kind and array attribution are derived from the fixture's `derived` label and
  compared. The server and cluster identity are bound (server_version_num must equal the S7 rendering server).
* Runner prefix: the ledger table the runner creates before 001 is a real prefix with its own inventory.
* Language ACL drift: a rolled-back REVOKE/GRANT on a language must change the language row's provenance.
* Provisioning binding: the login's memberships and capabilities at 009 are retained, and its membership is
  exactly the group. Role attributes (M1/M2) and the residual set R-1..R-9 remain asserted by U03-T11 / T12
  (`test_db_privileges.py`), not here.

Residual (not closed here, for the disposition packet): built-in routine identities are compared as identity
text rendered by a fresh 16.16 server (S7), not re-derived from upstream signatures; built-in kind and language
are retained but have no independent expectation.
"""
from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import platform
import re
import tempfile
import unittest
from unittest import mock

from psycopg import sql

from service.tests import test_db_t46_s9 as s9
from service.tests.support.dbharness import GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login
from service.tests.test_db_t46_s4 import canonical, capabilities, sha

PREFIXES = ("runner",) + s9.PREFIXES
SCRATCH_DB = "dpt_u03_t46s10"
_TYPE_KIND = {"table": "c", "view": "c", "domain": "d"}
_TYPE_ALIASES = {"int": "integer", "int4": "integer", "int8": "bigint", "int2": "smallint", "bool": "boolean",
                 "float8": "double precision", "float4": "real", "varchar": "character varying",
                 "timestamptz": "timestamp with time zone", "timestamp": "timestamp without time zone"}


# ---------------------------------------------------------------- statement-ordered source model (S9-N1)
def statements(text: str) -> list:
    """Split SQL text into statements outside comments, quotes and dollar quotes. Each item is (code, full):
    `code` has dollar-quoted bodies and string contents blanked, `full` is the statement text."""
    out, i, start, n = [], 0, 0, len(text)
    code = []
    while i < n:
        ch = text[i]
        if text.startswith("--", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if ch == "'":
            j = i + 1
            while j < n:
                if text[j] == "'" and text.startswith("''", j):
                    j += 2
                    continue
                if text[j] == "'":
                    break
                j += 1
            code.append("''")
            i = j + 1
            continue
        m = re.match(r"\$([A-Za-z_][A-Za-z_0-9]*)?\$", text[i:])
        if m:
            tag = m.group(0)
            j = text.find(tag, i + len(tag))
            if j < 0:
                raise ValueError("unterminated dollar quote")
            code.append(" $BODY$ ")
            i = j + len(tag)
            continue
        if ch == ";":
            out.append(("".join(code).strip(), text[start:i + 1].strip()))
            code, start = [], i + 1
            i += 1
            continue
        code.append(ch)
        i += 1
    if "".join(code).strip():
        out.append(("".join(code).strip(), text[start:].strip()))
    return out


def _split_top(text: str) -> list:
    parts, depth, cur = [], 0, []
    for ch in text:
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


def identity_args(params: str) -> str:
    """Identity arguments as PostgreSQL renders them: `name type`, defaults removed, IN mode implicit."""
    out = []
    for p in _split_top(params):
        p = re.split(r"\s+DEFAULT\s+|\s*=\s*", p, maxsplit=1, flags=re.I)[0].strip()
        words = p.split()
        if words and words[0].upper() in ("IN", "OUT", "INOUT", "VARIADIC"):
            raise ValueError(f"argument mode not modelled: {p}")
        name, typ = words[0].lower(), " ".join(words[1:]).lower()
        out.append(f"{name} {_TYPE_ALIASES.get(typ, typ)}")
    return ", ".join(out)


_CREATE = re.compile(r"CREATE\s+(?P<orr>OR\s+REPLACE\s+)?(?P<kind>FUNCTION|PROCEDURE)\s+(?P<s>[a-z_0-9]+)\."
                     r"(?P<n>[a-z_0-9]+)\s*\((?P<params>[^)]*)\)", re.I)


def _param_types(params: str) -> tuple:
    """Argument types of a CREATE parameter list, as identity_args renders them (S10 round 2: signature-exact)."""
    return tuple(a.split(" ", 1)[1] for a in identity_args(params).split(", ")) if params.strip() else ()


def _target_sigs(fn_list: str) -> list:
    """GRANT/REVOKE ... ON FUNCTION targets as (schema, name, (arg, ...)), arguments lower-cased (S10 round 2)."""
    return [(m.group(1).lower(), m.group(2).lower(), tuple(a.lower() for a in _split_top(m.group(3))))
            for m in re.finditer(r"([a-z_0-9]+)\.([a-z_0-9]+)\s*\(([^)]*)\)", fn_list, re.I)]


def _matches(target: tuple, f: dict) -> bool:
    """A target argument is a type, optionally preceded by a parameter name; matched against the routine's types."""
    s, n, args = target
    if (f["schema"], f["name"]) != (s, n) or len(args) != len(f["types"]):
        return False
    for a, t in zip(args, f["types"]):
        cands = {_TYPE_ALIASES.get(a, a)}
        if " " in a:
            rest = a.split(" ", 1)[1]
            cands.add(_TYPE_ALIASES.get(rest, rest))
        if t not in cands:
            return False
    return True


def project_routine_rows(upto: str) -> dict:
    """{identity: row} at prefix `upto` (sources only). Row = [identity, schema, kind, language, secdef,
    schema_usage, provenance]; only routines with EXECUTE for PUBLIC or the group are listed (the raw set)."""
    srcs = [(path.name, path.read_text("utf-8").replace("\r\n", "\n")) for path in sorted(MIGRATIONS.glob("0*.sql"))]
    return project_from_sources(srcs, upto)


def project_from_sources(srcs: list, upto: str) -> dict:
    """The projection of project_routine_rows over explicit (file name, LF text) sources (S10 round 2: testable)."""
    fns, usage = {}, {"public": {"public"}}
    for name, text in srcs:
        if name[:3] > upto:
            break
        for code, _full in statements(text):
            m = _CREATE.match(code)
            if m:
                s, n = m.group("s").lower(), m.group("n").lower()
                if s not in s9.PROJECT_SCHEMAS:
                    continue
                ident = f"{s}.{n}({identity_args(m.group('params'))})"
                lang = re.search(r"\bLANGUAGE\s+([a-z_0-9]+)", code, re.I)
                attrs = {"kind": "p" if m.group("kind").upper() == "PROCEDURE" else "f",
                         "lang": lang.group(1).lower() if lang else None,
                         "secdef": bool(re.search(r"\bSECURITY\s+DEFINER\b", code, re.I))}
                if ident in fns:
                    if not m.group("orr"):
                        raise AssertionError(f"duplicate CREATE without OR REPLACE: {ident}")
                    fns[ident].update(attrs)                # OR REPLACE: privileges kept, attributes replaced
                else:
                    fns[ident] = dict(attrs, schema=s, name=n, types=_param_types(m.group("params")),
                                      public=True, group=False)
                continue
            for st in s9._STMT.finditer(code + ";"):
                _apply_privilege(st, fns, usage)
    rows = {}
    for ident, f in fns.items():
        if f["public"] or f["group"]:
            prov = sorted((["GROUP"] if f["group"] else []) + (s9.DEFAULT if f["public"] else []))
            rows[ident] = [ident, f["schema"], f["kind"], f["lang"], f["secdef"], bool(usage.get(f["schema"])), prov]
    return rows


RUNNER_DDL = ("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations "
              "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")


def _apply_privilege(m, fns: dict, usage: dict) -> None:
    if m.group("revall"):
        who = s9._roles(m.group("rf"))
        for sch in s9._schemas(m.group("rs")):
            for f in fns.values():
                if f["schema"] == sch:
                    f["public"] = f["public"] and "public" not in who
                    f["group"] = f["group"] and GROUP not in who
    elif m.group("revfn") or m.group("grantfn"):
        grant = bool(m.group("grantfn"))
        targets = _target_sigs(m.group("gl") if grant else m.group("rl"))
        who = s9._roles(m.group("gt") if grant else m.group("rff"))
        for t in targets:                       # S10 round 2 (S9-N1): exactly the named signature, never overloads
            hit = [f for f in fns.values() if _matches(t, f)]
            if len(hit) != 1:
                raise AssertionError(f"privilege target {t} matches {len(hit)} routines (must be exactly one)")
            if "public" in who:
                hit[0]["public"] = grant
            if GROUP in who:
                hit[0]["group"] = grant
    elif m.group("usage"):
        for sch in s9._schemas(m.group("us")):
            usage.setdefault(sch, set()).update(r for r in s9._roles(m.group("ut")) if r in ("public", GROUP))
    elif m.group("revusage"):
        for sch in s9._schemas(m.group("rus")):
            usage.setdefault(sch, set()).difference_update(s9._roles(m.group("ruf")))


def _prefix_key(prefix: str) -> str:
    return s9._order(prefix)


def project_type_rows(fx: dict, prefix: str) -> dict:
    """{identity: (row, provenance)} for project types present at `prefix`, row = [identity, schema, typtype,
    schema_usage, acl_provenance, attribution] derived from the fixture's `derived` label (S9-N4)."""
    out = {}
    for ident, srcs in fx["project"]["types_in_schemas_without_usage"]:
        (src,) = srcs
        if s9._order(src["prefix"]) > _prefix_key(prefix):
            continue
        schema, name = ident.split(".", 1)
        derived = src["derived"]
        if derived.endswith(" array"):
            kind, attribution = "b", f"element:{schema}.{name[1:]}"
        else:
            kind, attribution = _TYPE_KIND[derived], "self"
        out[ident] = ([ident, schema, kind, False, s9.DEFAULT, attribution],
                      {"source": src["source"], "line": src["line"], "prefix": src["prefix"], "derived": derived})
    return out


def expected_full(fx: dict, prefix: str) -> dict:
    key = _prefix_key(prefix)
    return {"project_routines": project_routine_rows(key), "project_types": project_type_rows(fx, prefix),
            "builtin_routines": {r[0]: r[1] for r in fx["builtin"]["routines_reachable_via_public"]},
            "builtin_types": {(t[0], t[1]): t[2] for t in fx["builtin"]["types_usable_via_public"]},
            "languages": {lg["name"]: [lg["name"], lg["trusted"], s9.DEFAULT] for lg in fx["builtin"]["languages"]}}


def compare_full(exp: dict, inv: dict) -> dict:
    """Whole-row comparison (both directions) of project routines, project types and languages; built-in
    membership and rows as in S9. Empty result = equal."""
    d = {}
    obs_r = {r[0]: r for r in inv["routines"] if r[1] in s9.PROJECT_SCHEMAS}
    exp_r = exp["project_routines"]
    d["project_routine_missing"] = sorted(set(exp_r) - set(obs_r))
    d["project_routine_extra"] = sorted(set(obs_r) - set(exp_r))
    d["project_routine_row_differs"] = sorted([k, exp_r[k], obs_r[k]] for k in set(exp_r) & set(obs_r)
                                              if list(obs_r[k]) != exp_r[k])
    obs_t = {t[0]: t for t in inv["types"] if t[1] in s9.PROJECT_SCHEMAS}
    exp_t = {k: v[0] for k, v in exp["project_types"].items()}
    d["project_type_missing"] = sorted(set(exp_t) - set(obs_t))
    d["project_type_extra"] = sorted(set(obs_t) - set(exp_t))
    d["project_type_row_differs"] = sorted([k, exp_t[k], obs_t[k]] for k in set(exp_t) & set(obs_t)
                                           if list(obs_t[k]) != exp_t[k])
    obs_l = {r[0]: list(r) for r in inv["languages"]}
    d["language_missing"] = sorted(set(exp["languages"]) - set(obs_l))
    d["language_extra"] = sorted(set(obs_l) - set(exp["languages"]))
    d["language_row_differs"] = sorted([k, exp["languages"][k], obs_l[k]]
                                       for k in set(obs_l) & set(exp["languages"]) if obs_l[k] != exp["languages"][k])
    obs_b = {r[0]: r for r in inv["routines"] if r[1] in s9.BUILTIN}
    d["builtin_routine_missing"] = sorted(set(exp["builtin_routines"]) - set(obs_b))
    d["builtin_routine_extra"] = sorted(set(obs_b) - set(exp["builtin_routines"]))
    d["builtin_routine_bad_row"] = sorted(k for k, r in obs_b.items() if not r[5] or r[6] != s9.DEFAULT or r[4])
    obs_bt = {(t[0], t[2]): t for t in inv["types"] if t[1] in s9.BUILTIN}
    d["builtin_type_missing"] = sorted(map(list, set(exp["builtin_types"]) - set(obs_bt)))
    d["builtin_type_extra"] = sorted(map(list, set(obs_bt) - set(exp["builtin_types"])))
    d["builtin_type_bad_row"] = sorted(t[0] for t in obs_bt.values() if not t[3] or t[4] != s9.DEFAULT)
    d["other_schema_rows"] = sorted(r[0] for r in inv["routines"] + inv["types"]
                                    if r[1] not in s9.BUILTIN + s9.PROJECT_SCHEMAS)
    return {k: v for k, v in d.items() if v}


def retained_rows(exp: dict, inv: dict) -> dict:
    """Canonical expected and observed rows for one prefix, each with its SHA-256 (S9-N3)."""
    e = {"project_routines": sorted(exp["project_routines"].values()),
         "project_types": sorted([row, prov] for row, prov in exp["project_types"].values()),
         "builtin_routines": sorted([k, v] for k, v in exp["builtin_routines"].items()),
         "builtin_types": sorted([list(k), v] for k, v in exp["builtin_types"].items()),
         "languages": sorted(exp["languages"].values())}
    o = {k: sorted(inv[k]) for k in ("routines", "types", "languages")}
    return {"expected": e, "expected_sha256": sha(e), "observed": o, "observed_sha256": sha(o)}


def rebuild(r: dict) -> tuple:
    """compare_full inputs from one serialized retained-rows entry (S10 round 2, R2-1)."""
    e = r["expected"]
    exp = {"project_routines": {row[0]: row for row in e["project_routines"]},
           "project_types": {row[0]: (row, prov) for row, prov in e["project_types"]},
           "builtin_routines": {k: v for k, v in e["builtin_routines"]},
           "builtin_types": {tuple(k): v for k, v in e["builtin_types"]},
           "languages": {row[0]: row for row in e["languages"]}}
    inv = {k: [list(x) for x in r["observed"][k]] for k in ("routines", "types", "languages")}
    return exp, inv


# ---------------------------------------------------------------- static (no database)
class T46_S10_SourceModel_Static(unittest.TestCase):
    def setUp(self):
        self.assertEqual(len(sorted(MIGRATIONS.glob("0*.sql"))), 9, "migrations 001..009 must be present")

    def test_statement_splitter_respects_quotes(self):
        text = ("CREATE FUNCTION a.b(x text) RETURNS text LANGUAGE sql AS $f$ SELECT ';' $f$; -- c;\n"
                "GRANT EXECUTE ON FUNCTION a.b(text) TO g; SELECT 'it''s;';")
        st = statements(text)
        self.assertEqual(len(st), 3)
        self.assertIn("$BODY$", st[0][0])
        self.assertNotIn("SELECT ';'", st[0][0])

    def test_identity_args(self):
        self.assertEqual(identity_args("asset uuid,operation text,require_active boolean DEFAULT true"),
                         "asset uuid, operation text, require_active boolean")
        self.assertEqual(identity_args(""), "")
        with self.assertRaises(ValueError):
            identity_args("OUT x integer")

    def test_full_model_agrees_with_s9_counts(self):
        for p in s9.PREFIXES:
            with self.subTest(prefix=p):
                rows = project_routine_rows(p)
                old = s9.project_routines_expected(p)
                self.assertEqual(collections.Counter((r[1], k.split(".", 1)[1].split("(")[0]) for k, r in rows.items()),
                                 old["raw"])

    def test_or_replace_takes_new_attributes(self):
        self.assertFalse(project_routine_rows("006")["dpt_guard.serialize_write()"][4])   # 005: not SECURITY DEFINER
        self.assertNotIn("dpt_guard.serialize_write()", project_routine_rows("009"))      # 007 revoked, never granted
        (row,) = project_routine_rows("009").values()
        self.assertEqual(row, ["dpt_guard.principal_id()", "dpt_guard", "f", "sql", True, True, ["GROUP"]])

    def test_privilege_targets_are_signature_exact(self):
        """S10 round 2 (S9-N1): granting one of two same-name overloads grants only that one. RED at 6bf55a6: the
        name-only model (s9._names) granted both."""
        src = [("001_x.sql",
                "CREATE FUNCTION dpt_guard.f(a integer) RETURNS int LANGUAGE sql AS $$SELECT 1$$;\n"
                "CREATE FUNCTION dpt_guard.f(a text) RETURNS int LANGUAGE sql AS $$SELECT 2$$;\n"
                "REVOKE ALL ON ALL FUNCTIONS IN SCHEMA dpt_guard FROM PUBLIC;\n"
                f"GRANT EXECUTE ON FUNCTION dpt_guard.f(integer) TO {GROUP};\n")]
        rows = project_from_sources(src, "001")
        self.assertEqual(sorted(rows), ["dpt_guard.f(a integer)"])
        self.assertEqual(rows["dpt_guard.f(a integer)"][6], ["GROUP"])
        self.assertEqual(len(s9._names("dpt_guard.f(integer)")), 1)           # the old model kept only the name
        with self.assertRaises(AssertionError):                               # an unknown target fails closed
            project_from_sources([(src[0][0], src[0][1] + f"GRANT EXECUTE ON FUNCTION dpt_guard.f(uuid) TO {GROUP};\n")],
                                 "001")

    def test_runner_source_is_bound(self):
        """S10 round 2 (R2-2): the runner provenance claims database/local.py; its LF bytes must equal the fixture's
        recorded hash, and the cited construct must be the DDL this oracle executes as the runner prefix."""
        import ast
        local = MIGRATIONS.parent / "local.py"
        self.assertTrue(local.exists(), "database/local.py must be mounted (fail closed)")
        fx = s9.load_fixture()
        text = local.read_text("utf-8").replace("\r\n", "\n")
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), fx["membership_sources"]["database/local.py"])
        lines = {src["line"] for _i, srcs in fx["project"]["types_in_schemas_without_usage"] for src in srcs
                 if src["prefix"] == "runner"}
        self.assertEqual(len(lines), 1)
        (line,) = lines
        consts = [n.value for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Constant)
                  and isinstance(n.value, str) and n.lineno == line]
        norm = lambda q: " ".join(q.replace("IF NOT EXISTS ", "").split())
        self.assertIn(norm(RUNNER_DDL), [norm(c) for c in consts])

    def test_runner_prefix(self):
        fx = s9.load_fixture()
        e = expected_full(fx, "runner")
        self.assertEqual(sorted(e["project_types"]), ["dpt_ops._schema_migrations", "dpt_ops.schema_migrations"])
        self.assertEqual(e["project_routines"], {})
        self.assertEqual(len(expected_full(fx, "001")["project_types"]), 28)

    def test_fixture_tamper_is_refused_by_the_real_loader(self):
        """S9-N2: each tamper goes through load_fixture() (the real path), which must raise."""
        fx = json.loads(s9.S7_FIXTURE.read_text("utf-8"))

        def through_loader(doc):
            path = pathlib.Path(tempfile.mkdtemp(), "t46_expected_s7.json")
            path.write_text(json.dumps(doc), encoding="utf-8")
            with mock.patch.object(s9, "S7_FIXTURE", path):
                return s9.load_fixture()
        self.assertEqual(through_loader(fx)["schema"], fx["schema"])      # the untampered copy loads: positive control
        tampers = {
            "migration_hash": (lambda f: f["membership_sources"]["migrations"].__setitem__(
                "005_contract_functions.sql", "0" * 64), "S7 fixture is not bound to these migrations"),
            "status": (lambda f: f.__setitem__("status", "ACCEPTED"), "S7 fixture status changed"),
            "unresolved": (lambda f: f["unresolved"]["routines"].append("x"), "S7 fixture has unresolved keys"),
        }
        refused = {}
        for name, (mutate, message) in tampers.items():
            with self.subTest(tamper=name):
                bad = json.loads(json.dumps(fx))
                mutate(bad)
                with self.assertRaises(AssertionError) as cm:
                    through_loader(bad)
                self.assertEqual(str(cm.exception), message)
                refused[name] = str(cm.exception)
        self.assertEqual(sorted(refused), sorted(tampers))
        evidence("t46_s10_fixture_tamper.json", {"schema": "dpt.t46.s10.fixture_tamper.v1", "refused": refused})


# ---------------------------------------------------------------- against a disposable server
@requires_db
class T46_S10_FullRowOracle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = s9.load_fixture()
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.cl.provision(cls.L)
        with cls.cl.admin() as c:
            cls.server = {
                "server_version_num": c.execute("SHOW server_version_num").fetchone()[0],
                "server_version": c.execute("SHOW server_version").fetchone()[0],
                "system_identifier": str(c.execute("SELECT system_identifier FROM pg_control_system()").fetchone()[0]),
                "version": c.execute("SELECT version()").fetchone()[0]}
            cls.binding = {"capabilities_009": capabilities(c, cls.L)}
        cls.inv = cls.prefix_inventories()
        cls.exp = {p: expected_full(cls.fx, p) for p in PREFIXES}
        cls.diff = {p: compare_full(cls.exp[p], cls.inv[p]) for p in PREFIXES}
        here = pathlib.Path(__file__).resolve()
        cls.rows = {p: retained_rows(cls.exp[p], cls.inv[p]) for p in PREFIXES}
        cls.rec = {"schema": "dpt.t46.s10.full_row_oracle.v1",
                   "status": "EVIDENCE (S10) - U03-T46 NOT PASSED; NOT an accepted allowlist; C-PUBLIC-H BLOCKED",
                   "provenance": {"server": cls.server, "fixture_render_server": cls.fx["server"],
                                  "s7_fixture_sha256": hashlib.sha256(s9.S7_FIXTURE.read_bytes()).hexdigest(),
                                  "migrations_lf_sha256": cls.fx["membership_sources"]["migrations"],
                                  "test_module_sha256": hashlib.sha256(here.read_bytes()).hexdigest(),
                                  "s9_module_sha256": hashlib.sha256(pathlib.Path(s9.__file__).read_bytes()).hexdigest(),
                                  "python": platform.python_version(), "machine": platform.machine()},
                   "provisioning_binding": cls.binding,
                   "per_prefix": {p: {"differences": cls.diff[p],
                                      "expected_sha256": cls.rows[p]["expected_sha256"],
                                      "observed_sha256": cls.rows[p]["observed_sha256"]} for p in PREFIXES},
                   "rows_file": "t46_s10_prefix_rows.json", "controls": {}}

    @classmethod
    def tearDownClass(cls):
        evidence("t46_s10_full_row_oracle.json", getattr(cls, "rec", {}))
        if getattr(cls, "rows", None):
            doc = {"schema": "dpt.t46.s10.prefix_rows.v1", "prefixes": cls.rows}
            doc["sha256"] = sha(cls.rows)
            evidence("t46_s10_prefix_rows.json", doc)

    @classmethod
    def prefix_inventories(cls) -> dict:
        out = {}
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(SCRATCH_DB)))
        try:
            with cls.cl.admin(SCRATCH_DB) as c:
                c.execute(RUNNER_DDL)
                out["runner"] = s9.inventory(c, cls.L)
                for path in sorted(MIGRATIONS.glob("0*.sql")):
                    if path.name.startswith("009"):
                        break
                    text = path.read_text("utf-8").replace("\r\n", "\n")
                    with c.transaction():
                        c.execute("SELECT pg_advisory_xact_lock(1900101)")
                        c.execute(text)
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (path.name, hashlib.sha256(text.encode()).hexdigest()))
                    out[path.name[:3]] = s9.inventory(c, cls.L)
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        with cls.cl.admin() as c:
            out["009"] = s9.inventory(c, cls.L)
        return out

    def test_server_identity_is_bound(self):
        self.assertEqual(self.server["server_version_num"], self.fx["server"]["render_server_version_num"])
        self.assertTrue(self.server["system_identifier"].isdigit())

    def test_every_prefix_equals_the_full_row_expectation(self):
        for p in PREFIXES:
            with self.subTest(prefix=p):
                self.assertEqual(self.diff[p], {}, f"prefix {p}: {canonical(self.diff[p])[:2000]}")

    def test_retained_rows_reproduce_the_comparison(self):
        """S10 round 2 (R2-1): the comparison is rebuilt from the SERIALIZED artifact only (every section), equals
        the in-run comparison, and the artifact's root hash is checked; omitting or altering any retained section
        makes the rebuilt comparison non-empty."""
        doc = json.loads(json.dumps({"schema": "dpt.t46.s10.prefix_rows.v1", "prefixes": self.rows,
                                     "sha256": sha(self.rows)}))
        self.assertEqual(sha(doc["prefixes"]), doc["sha256"])
        for p in PREFIXES:
            with self.subTest(prefix=p):
                r = doc["prefixes"][p]
                self.assertEqual(sha(r["expected"]), r["expected_sha256"])
                self.assertEqual(sha(r["observed"]), r["observed_sha256"])
                exp, inv = rebuild(r)
                self.assertEqual(compare_full(exp, inv), {})
                self.assertEqual(compare_full(exp, inv), self.diff[p])
        r = doc["prefixes"]["009"]
        for side, section in (("expected", "project_routines"), ("expected", "project_types"),
                              ("expected", "builtin_routines"), ("expected", "builtin_types"),
                              ("expected", "languages"), ("observed", "routines"), ("observed", "types"),
                              ("observed", "languages")):
            with self.subTest(omitted=f"{side}.{section}"):
                cut = json.loads(json.dumps(r))
                cut[side][section] = cut[side][section][1:]          # one retained row dropped
                self.assertNotEqual(compare_full(*rebuild(cut)), {})

    def test_raw_and_reachable_at_005_006_009(self):
        raw = {p: [r for r in self.inv[p]["routines"] if r[1] in s9.PROJECT_SCHEMAS] for p in ("005", "006", "009")}
        self.assertEqual((len(raw["005"]), len(raw["006"]), len(raw["009"])), (24, 30, 1))
        self.assertEqual([r for r in raw["005"] + raw["006"] if r[5]], [])
        self.assertEqual(raw["009"][0][5], True)

    def test_provisioning_binding(self):
        self.assertEqual(self.binding["capabilities_009"]["member_of"], [GROUP])

    # ------------------------------------------------------------ negative controls
    def _detects(self, name, prefix, mutate_inv=None, mutate_exp=None):
        import copy
        exp, inv = copy.deepcopy(self.exp[prefix]), copy.deepcopy(self.inv[prefix])
        if mutate_inv:
            mutate_inv(inv)
        if mutate_exp:
            mutate_exp(exp)
        found = compare_full(exp, inv)
        self.rec["controls"][name] = sorted(found)
        self.assertTrue(found, f"control {name} not detected")
        return found

    def test_negative_controls_full_row(self):
        def first_project(i):
            return next(r for r in i["routines"] if r[1] == "dpt_guard")

        def overload_substitution(i):                 # same schema, name and count; different signature
            r = first_project(i)
            r[0] = r[0].split("(")[0] + "(substituted uuid)"

        f = self._detects("overload_substitution", "005", overload_substitution)
        self.assertEqual(sorted(f), ["project_routine_extra", "project_routine_missing"])
        for name, col, value in (("secdef_flip", 4, None), ("language_change", 3, "plpgsql_x"),
                                 ("kind_change", 2, "p"), ("provenance_change", 6, ["PUBLIC(explicit)"])):
            def mutate(i, col=col, value=value):
                r = first_project(i)
                r[col] = (not r[col]) if value is None else value
            self.assertEqual(sorted(self._detects(name, "005", mutate)), ["project_routine_row_differs"], name)
        self.assertIn("project_type_row_differs", self._detects(
            "project_type_attribution", "009",
            lambda i: next(t for t in i["types"] if t[1] == "dpt" and t[5] != "self").__setitem__(5, "self")))
        self.assertIn("project_type_missing", self._detects(
            "runner_type_dropped", "runner",
            lambda i: i.__setitem__("types", [t for t in i["types"] if t[1] != "dpt_ops"])))
        self.assertIn("language_row_differs", self._detects(
            "language_acl_provenance", "009", lambda i: i["languages"][0].__setitem__(2, ["L"])))
        self.assertIn("builtin_routine_bad_row", self._detects(
            "builtin_secdef", "009",
            lambda i: next(r for r in i["routines"] if r[1] == "pg_catalog").__setitem__(4, True)))

    def test_language_acl_drift_on_the_server(self):
        """Rolled back: REVOKE USAGE ON LANGUAGE sql FROM PUBLIC and GRANT it to L changes the observed language
        row's provenance, and the full-row comparison reports it. Nothing persists."""
        with self.cl.admin() as c:
            try:
                with c.transaction():
                    c.execute("REVOKE USAGE ON LANGUAGE sql FROM PUBLIC")
                    c.execute(sql.SQL("GRANT USAGE ON LANGUAGE sql TO {}").format(sql.Identifier(self.L)))
                    inv = s9.inventory(c, self.L)
                    row = {r[0]: r for r in inv["languages"]}["sql"]
                    self.assertEqual(row[2], ["L"])
                    found = compare_full(self.exp["009"], inv)
                    self.assertIn("language_row_differs", found)
                    self.rec["controls"]["language_acl_drift_server"] = {"observed": row[2],
                                                                         "detected": sorted(found)}
                    raise s9._Rollback
            except s9._Rollback:
                pass
            acl = c.execute("SELECT lanacl FROM pg_language WHERE lanname = 'sql'").fetchone()[0]
            self.assertIsNone(acl)


if __name__ == "__main__":
    unittest.main()
