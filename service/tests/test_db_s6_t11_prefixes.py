"""U03-T11 per-prefix exact comparison (S6; independent S5 review, T11 "BLOCKED for exact acceptance").

The review: the S5 test confirmed L and G ownership refusal and a DB-local UPPER BOUND, but it "neither enumerates
and matches M1-M13 for G and L at each prefix nor proves absence of underlying function grants". This test computes,
for BOTH the group G and a provisioned LOGIN L, at EVERY migration prefix 001..009, one value per G1 row M1 to M13 of
U03 r7 §7.6 with the `has_*` functions and the catalogs, and compares each with an EXPECTED value written from the
contract text and the migration sources, never from an observation of this server:

* M1 attributes; M2 memberships with options, recursive closure, database ownership; M3 CONNECT / TEMPORARY / CREATE;
  M4 schema USAGE set and CREATE set; M5 relation, column and sequence privileges; M6 dpt_guard EXECUTE, both the
  REACHABLE predicate (EXECUTE with USAGE on the schema) and the RAW `has_function_privilege` predicate; M7 reachable
  SECURITY DEFINER set; M8 languages with USAGE and the trusted subset (types: U03-T46); M9 large objects and
  `lo_compat_privileges`; M10 `pg_authid` unreadable, `pg_roles` readable; M11 ownership; M12 default ACLs; M13
  policies naming G or L and the FORCE RLS count (expected count derived statically from the migration files).

Both M6 predicates are preserved (the review's instruction). The RAW predicate is compared with the contract's literal
M6 text at every prefix except 005 and 006. There PUBLIC holds PostgreSQL's default EXECUTE on the dpt_guard routines
until 007 revokes it, which was an open contract question until S14. S15: planning amendment M6-PX r9 is effective (the
Owner merged PR #45), so `test_M6_raw_execute_literal` ASSERTS instead of skipping: the literal rule at every other
prefix, and at 005/006 the M6-PX rule of support/m6px.py, conditions 1 to 5 in this same run. The result is labelled
`PASS (M6-PX)`, never plain PASS, and the raw set, its ACL source and every dependent stay in the report. Negative
controls: test_db_s6_t11_m6px_controls.py; the condition-2 classifier: test_m6px_grammar.py. Author-run evidence.

Stated limitation, unchanged from S5: L and G are cluster-level roles; the scratch database per prefix shares them.
The prefix results are DB-local with the roles held fixed, not a fresh-cluster delta. Disposable only."""
from __future__ import annotations

import hashlib
import os
import re
import unittest

from psycopg import sql

from service.tests.support import m6px
from service.tests.support.dbharness import APP_DB, GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login

OBS: dict = {}
SCRATCH_DB = "dpt_u03_s6t11"
PROBE = "dpt_t11_m6px_probe"                             # membership-free NOLOGIN role (M6-PX condition 3)
PRINCIPAL = "dpt_guard.principal_id()"
PREDEFINED = ("pg_read_all_data", "pg_write_all_data", "pg_read_all_settings", "pg_read_all_stats",
              "pg_stat_scan_tables", "pg_monitor", "pg_signal_backend", "pg_read_server_files",
              "pg_write_server_files", "pg_execute_server_program", "pg_checkpoint", "pg_use_reserved_connections",
              "pg_create_subscription", "pg_maintain", "pg_database_owner")

Q = {
    "M1": "SELECT rolsuper, rolcreatedb, rolcreaterole, rolreplication, rolbypassrls, rolcanlogin, rolconnlimit,"
          " coalesce(rolpassword LIKE 'SCRAM-SHA-256$%%', false) FROM pg_authid WHERE rolname = %(R)s",
    "M2_members": "SELECT coalesce(array_agg(g.rolname::text || ':' || a.inherit_option || ':' || a.set_option || ':'"
                  " || a.admin_option ORDER BY 1), '{}') FROM pg_auth_members a JOIN pg_roles g ON g.oid = a.roleid"
                  " JOIN pg_roles m ON m.oid = a.member WHERE m.rolname = %(R)s",
    "M2_closure": "WITH RECURSIVE x(o) AS (SELECT a.roleid FROM pg_auth_members a JOIN pg_roles r ON r.oid=a.member"
                  " WHERE r.rolname=%(R)s UNION SELECT a.roleid FROM pg_auth_members a JOIN x ON a.member=x.o)"
                  " SELECT coalesce(array_agg(rolname::text ORDER BY 1), '{}') FROM x JOIN pg_roles ON oid=x.o",
    "M2_db_owner": "SELECT count(*) FROM pg_database d JOIN pg_roles r ON r.oid = d.datdba WHERE r.rolname = %(R)s",
    "M3": "SELECT has_database_privilege(%(R)s, current_database(), 'CONNECT'),"
          " has_database_privilege(%(R)s, current_database(), 'TEMPORARY'),"
          " has_database_privilege(%(R)s, current_database(), 'CREATE')",
    "M4_usage": "SELECT coalesce(array_agg(nspname::text ORDER BY 1), '{}') FROM pg_namespace"
                " WHERE nspname !~ '^pg_(toast_)?temp_' AND nspname <> 'pg_toast'"
                " AND has_schema_privilege(%(R)s, oid, 'USAGE')",
    "M4_create": "SELECT coalesce(array_agg(nspname::text ORDER BY 1), '{}') FROM pg_namespace"
                 " WHERE nspname !~ '^pg_(toast_)?temp_' AND nspname <> 'pg_toast'"
                 " AND has_schema_privilege(%(R)s, oid, 'CREATE')",
    "M5": "SELECT coalesce(array_agg(c.oid::regclass::text ORDER BY 1), '{}') FROM pg_class c"
          " JOIN pg_namespace n ON n.oid = c.relnamespace WHERE n.nspname NOT IN ('pg_catalog','information_schema',"
          "'pg_toast') AND n.nspname !~ '^pg_(toast_)?temp_' AND CASE WHEN c.relkind = 'S' THEN"
          " has_sequence_privilege(%(R)s, c.oid, 'USAGE,SELECT,UPDATE') WHEN c.relkind IN ('r','v','m','f','p') THEN"
          " has_table_privilege(%(R)s, c.oid, 'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,REFERENCES,TRIGGER')"
          " OR has_any_column_privilege(%(R)s, c.oid, 'SELECT,INSERT,UPDATE,REFERENCES') ELSE false END",
    "M6_raw": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
              " JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'dpt_guard'"
              " AND has_function_privilege(%(R)s, p.oid, 'EXECUTE')",
    "M6_reachable": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
                    " JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'dpt_guard'"
                    " AND has_function_privilege(%(R)s, p.oid, 'EXECUTE') AND has_schema_privilege(%(R)s, n.oid, 'USAGE')",
    "M6_dpt_guard_total": "SELECT count(*) FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace"
                          " WHERE n.nspname = 'dpt_guard'",
    "M7_reachable": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
                    " WHERE p.prosecdef AND has_function_privilege(%(R)s, p.oid, 'EXECUTE')"
                    " AND has_schema_privilege(%(R)s, p.pronamespace, 'USAGE')",
    "M7_raw_count": "SELECT count(*) FROM pg_proc p WHERE p.prosecdef AND has_function_privilege(%(R)s, p.oid, 'EXECUTE')",
    "M8_lang": "SELECT coalesce(array_agg(lanname::text ORDER BY 1), '{}') FROM pg_language"
               " WHERE has_language_privilege(%(R)s, oid, 'USAGE')",
    "M8_lang_trusted": "SELECT coalesce(array_agg(lanname::text ORDER BY 1), '{}') FROM pg_language"
                       " WHERE has_language_privilege(%(R)s, oid, 'USAGE') AND lanpltrusted",
    "M9": "SELECT (SELECT count(*) FROM pg_largeobject_metadata), current_setting('lo_compat_privileges')",
    "M10": "SELECT has_table_privilege(%(R)s, 'pg_catalog.pg_authid', 'SELECT'),"
           " has_table_privilege(%(R)s, 'pg_catalog.pg_roles', 'SELECT')",
    "M11": "SELECT count(*) FROM pg_shdepend d JOIN pg_roles r ON r.oid = d.refobjid WHERE d.deptype = 'o'"
           " AND d.dbid IN (0, (SELECT oid FROM pg_database WHERE datname = current_database())) AND r.rolname = %(R)s",
    "M11_acl_deps": "SELECT coalesce(array_agg(d.classid::regclass::text ORDER BY 1), '{}') FROM pg_shdepend d"
                    " JOIN pg_roles r ON r.oid = d.refobjid WHERE d.deptype = 'a'"
                    " AND d.dbid = (SELECT oid FROM pg_database WHERE datname = current_database()) AND r.rolname = %(R)s",
    "M12": "SELECT count(*) FROM pg_default_acl",
    "M13_policies": "SELECT count(*) FROM pg_policy WHERE polroles && ARRAY[(SELECT oid FROM pg_roles"
                    " WHERE rolname = %(R)s)]",
    "M13_force": "SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace"
                 " WHERE c.relforcerowsecurity AND n.nspname LIKE 'dpt%%'",
}


def static_force_count(upto: str) -> int:
    """Expected FORCE RLS count after prefix `upto`, from the migration SOURCES (S, not the server):
    cumulative `FORCE ROW LEVEL SECURITY` minus `NO FORCE ROW LEVEL SECURITY` statements."""
    n = 0
    for path in sorted(MIGRATIONS.glob("0*.sql")):
        if path.name[:3] > upto:
            break
        text = re.sub(r"--[^\n]*", "", path.read_text("utf-8"))
        n += len(re.findall(r"(?<!NO )FORCE ROW LEVEL SECURITY", text, re.I))
        n -= len(re.findall(r"NO FORCE ROW LEVEL SECURITY", text, re.I))
    return n


def expected(prefix: str, who: str) -> dict:
    """The contract's value of each G1 row at `prefix` for G or L (U03 r7 §7.6; migration 009 grants; the
    provisioning file's CONNECTION LIMIT 9). `None` marks a value recorded but not compared."""
    final = prefix == "009"
    is_l = who == "L"
    return {
        "M1": [False, False, False, False, False, is_l, 9 if is_l else -1, is_l],
        "M2_members": [f"{GROUP}:true:false:false"] if is_l else [],
        "M2_closure": [GROUP] if is_l else [],
        "M2_db_owner": 0,
        "M3": [True, True, False],                 # CONNECT and TEMPORARY through PUBLIC (R-2); no CREATE
        "M4_usage": sorted(["information_schema", "pg_catalog", "public"] + (["dpt_guard"] if final else [])),
        "M4_create": [],
        "M5": [],
        "M6_raw": [PRINCIPAL] if final else [],    # literal M6: no other dpt_guard routine executable
        "M6_reachable": [PRINCIPAL] if final else [],
        "M6_dpt_guard_total": None,
        "M7_reachable": [PRINCIPAL] if final else [],
        "M7_raw_count": None,
        "M8_lang": ["c", "internal", "plpgsql", "sql"],   # PUBLIC default USAGE on every language
        "M8_lang_trusted": ["plpgsql", "sql"],            # only trusted ones let a non-superuser create functions
        "M9": [0, "off"],
        "M10": [False, True],
        "M11": 0,
        "M11_acl_deps": (["pg_namespace", "pg_proc"] if final and not is_l else []),
        "M12": 0,
        "M13_policies": 0,
        "M13_force": static_force_count(prefix),
    }


# ---------------------------------------------------------------------------------------------------- S7 additions
# S7 (S6 split review, T11: "M3 queries the current database, M8 compares languages without type enumeration, M9
# checks an empty inventory and a setting, M10 checks two catalog ACL bits, and M13 counts policy mentions and FORCE
# flags without the two zero-read controls. M7 does not independently check the required fixed search path or return
# binding here."). Expectations are again written from the contract text, PostgreSQL's documented defaults and the
# migration sources, never from an observation of this server.
QX = {
    "M3_cluster": "SELECT coalesce(array_agg(datname::text || ':' || has_database_privilege(%(R)s, oid, 'CONNECT')"
                  " || ':' || has_database_privilege(%(R)s, oid, 'TEMPORARY') || ':'"
                  " || has_database_privilege(%(R)s, oid, 'CREATE') ORDER BY 1), '{}') FROM pg_database",
    "M8_types_without_usage": "SELECT count(*) FROM pg_type WHERE NOT has_type_privilege(%(R)s, oid, 'USAGE')",
    "M6_raw_identity": "SELECT coalesce(array_agg(p.oid::regprocedure::text || '|' || (p.proacl IS NULL)::text"
                       " || '|' || p.prosecdef::text || '|' || pg_get_userbyid(p.proowner) ORDER BY 1), '{}')"
                       " FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'dpt_guard'"
                       " AND has_function_privilege(%(R)s, p.oid, 'EXECUTE')",
    # every object that depends on a raw-executable dpt_guard routine, resolved to the relation it acts on, with the
    # role's privileges on that relation and on its schema: the only invocation paths other than a direct call
    "M6_raw_dependents": "SELECT coalesce(array_agg(x ORDER BY 1), '{}') FROM (SELECT d.classid::regclass::text"
                         " || '|' || coalesce(rel.oid::regclass::text, '-') || '|'"
                         " || coalesce(has_table_privilege(%(R)s, rel.oid, 'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,"
                         "REFERENCES,TRIGGER')::text, '-') || '|'"
                         " || coalesce(has_schema_privilege(%(R)s, rel.relnamespace, 'USAGE')::text, '-') AS x"
                         " FROM pg_depend d JOIN pg_proc p ON d.refclassid = 'pg_proc'::regclass AND d.refobjid = p.oid"
                         " JOIN pg_namespace n ON n.oid = p.pronamespace"
                         " LEFT JOIN pg_trigger tg ON d.classid = 'pg_trigger'::regclass AND tg.oid = d.objid"
                         " LEFT JOIN pg_policy po ON d.classid = 'pg_policy'::regclass AND po.oid = d.objid"
                         " LEFT JOIN pg_rewrite rw ON d.classid = 'pg_rewrite'::regclass AND rw.oid = d.objid"
                         " LEFT JOIN pg_attrdef ad ON d.classid = 'pg_attrdef'::regclass AND ad.oid = d.objid"
                         " LEFT JOIN pg_constraint co ON d.classid = 'pg_constraint'::regclass AND co.oid = d.objid"
                         " LEFT JOIN pg_class rel ON rel.oid = coalesce(tg.tgrelid, po.polrelid, rw.ev_class,"
                         " ad.adrelid, nullif(co.conrelid, 0))"
                         " WHERE n.nspname = 'dpt_guard' AND has_function_privilege(%(R)s, p.oid, 'EXECUTE')"
                         " AND d.classid <> 'pg_namespace'::regclass AND d.deptype IN ('n', 'a')) s",
}
DEPENDENT_CLASSES = ("pg_trigger", "pg_policy", "pg_rewrite", "pg_attrdef", "pg_constraint")


def static_guard_functions(upto: str) -> list:
    """Names of the dpt_guard routines created by migrations 001..`upto` (sources, not the server), one per
    CREATE FUNCTION statement (a signature), sorted."""
    names = []
    for path in sorted(MIGRATIONS.glob("0*.sql")):
        if path.name[:3] > upto:
            break
        text = re.sub(r"--[^\n]*", "", path.read_text("utf-8"))
        names += re.findall(r"CREATE\s+(?:OR\s+REPLACE\s+)?FUNCTION\s+dpt_guard\.([a-z_0-9]+)\s*\(", text, re.I)
    return sorted(names)


def static_public_execute_revoked_by(upto: str) -> bool:
    """True when a migration up to `upto` revokes the PUBLIC default EXECUTE on every dpt_guard function."""
    for path in sorted(MIGRATIONS.glob("0*.sql")):
        if path.name[:3] > upto:
            break
        text = re.sub(r"--[^\n]*", "", path.read_text("utf-8"))
        if re.search(r"REVOKE\s+ALL\s+ON\s+ALL\s+FUNCTIONS\s+IN\s+SCHEMA\s+dpt_guard\s+FROM\s+PUBLIC", text, re.I):
            return True
    return False


def static_guard_grants_before(upto: str) -> int:
    """Number of GRANT statements naming dpt_guard in migrations 001..`upto` (sources)."""
    n = 0
    for path in sorted(MIGRATIONS.glob("0*.sql")):
        if path.name[:3] > upto:
            break
        text = re.sub(r"--[^\n]*", "", path.read_text("utf-8"))
        n += len(re.findall(r"GRANT[^;]*dpt_guard", text, re.I))
    return n


def expected_m3_cluster(dbnames: list) -> list:
    """M3 across the cluster (U03 r7 §7.6 M3 "Cross-database"): PostgreSQL's defaults give PUBLIC CONNECT and
    TEMPORARY on every database, except template0 and template1: initdb (REL_16_16 src/bin/initdb/initdb.c,
    make_template0) runs `REVOKE CREATE,TEMPORARY ON DATABASE template1 FROM public` and the same for template0, so
    both keep CONNECT only; `postgres` and later databases are created by CREATE DATABASE with the default ACL. CREATE
    on none. Restricting L to the DoomParfum database is the pg_hba rule (L), checked separately.
    (S7 correction before acceptance: the first expectation, written from memory, kept TEMPORARY on template1; run
    t11a failed on it and is retained. The source was then read and the expectation corrected from it.)"""
    return sorted(f"{d}:true:{'false' if d in ('template0', 'template1') else 'true'}:false" for d in dbnames)


def measure_extra(c, role: str) -> dict:
    out = {}
    for k, q in QX.items():
        v = c.execute(q, {"R": role}).fetchone()[0]
        out[k] = sorted(v) if isinstance(v, list) else v
    return out


def measure(c, role: str) -> dict:
    out = {}
    for k, q in Q.items():
        row = c.execute(q, {"R": role}).fetchone()
        # array_agg(... ORDER BY 1) orders by the constant 1, not a column: arrays are compared as sorted sets
        out[k] = list(row) if len(row) > 1 else (sorted(row[0]) if isinstance(row[0], list) else row[0])
    return out


def compare(prefix: str, who: str, got: dict) -> tuple:
    exp = expected(prefix, who)
    mism, raw_m6 = {}, None
    for k, v in exp.items():
        if v is None:
            continue
        if got[k] != v:
            if k == "M6_raw":
                raw_m6 = {"expected": v, "observed": got[k]}
            else:
                mism[k] = {"expected": v, "observed": got[k]}
    return mism, raw_m6


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class S6_T11_Prefixes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.login = unique_login()
        cls.secret, cls.oid, cls.actor = cls.cl.provision(cls.login)
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(PROBE)))
        try:
            with m6px.only_member(cls.cl.admin, cls.login) as set_aside:
                cls.result = cls._run_prefixes()
            cls.result["m6px"]["members_of_G_set_aside"] = len(set_aside)
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(PROBE)))

    @classmethod
    def tearDownClass(cls):
        evidence("s6_t11_prefixes.json", OBS)

    @classmethod
    def _run_prefixes(cls) -> dict:
        files = sorted(MIGRATIONS.glob("0*.sql"))
        out: dict = {"method": "per prefix, G and L, every G1 row M1-M13; expectations from the contract and "
                               "the migration sources; DB-local scratch database, cluster roles held fixed",
                     "login": "L (synthetic)", "prefixes": {}}
        roles = {"L": cls.login, "G": GROUP}
        loaded = m6px.load_migrations(MIGRATIONS)            # the exact bytes sent to the server (M6-PX custody)
        records, custody_failures = m6px.custody(loaded)
        grammar_report, grammar_failures = m6px.condition2(loaded)
        px_roles = {"probe": PROBE, "G": GROUP, "L": cls.login}
        px = {"custody": records, "custody_failures": custody_failures, "condition2": grammar_report,
              "condition2_failures": grammar_failures, "login": cls.login, "prefix": {}}
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(SCRATCH_DB)))
        try:
            with cls.cl.admin(SCRATCH_DB) as c:
                c.execute("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations "
                          "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")
                for path in files:
                    if path.name.startswith("009"):
                        break
                    text = loaded[path.name].decode("utf-8")
                    digest = hashlib.sha256(text.encode()).hexdigest()
                    with c.transaction():
                        c.execute("SELECT pg_advisory_xact_lock(1900102)")
                        c.execute(text)
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (path.name, digest))
                    pfx = path.name[:3]
                    out["prefixes"][pfx] = {"migration_sha256": digest}
                    for who, role in roles.items():
                        got = measure(c, role)
                        mism, raw = compare(pfx, who, got)
                        out["prefixes"][pfx][who] = {"rows": got, "mismatches": mism, "raw_m6_contract": raw,
                                                     "extra": measure_extra(c, role)}
                    px["prefix"][pfx] = m6px.measure_prefix(c, pfx, px_roles)      # before the dynamic controls
                    if pfx == "008":
                        px["custody_failures"] += m6px.ledger_failures(c, records[:8], "scratch")
                        out["controls_008"] = cls._dynamic_controls(c)
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        with cls.cl.admin(APP_DB) as c:
            out["prefixes"]["009"] = {"database": "run database"}
            for who, role in roles.items():
                got = measure(c, role)
                mism, raw = compare("009", who, got)
                out["prefixes"]["009"][who] = {"rows": got, "mismatches": mism, "raw_m6_contract": raw,
                                               "extra": measure_extra(c, role)}
            px["custody_failures"] += m6px.ledger_failures(c, records, "run")
            px["prefix"]["009"] = m6px.measure_prefix(c, "009", px_roles)
            px["server_version_num"] = c.execute("SHOW server_version_num").fetchone()[0]
            out["principal_id_config"] = c.execute(
                "SELECT proconfig FROM pg_proc WHERE oid = 'dpt_guard.principal_id()'::regprocedure").fetchone()[0]
        with cls.cl.connect_as(cls.login, cls.secret) as lc:                 # M7 return binding, as L itself
            out["principal_id_as_L"] = str(lc.execute("SELECT dpt_guard.principal_id()").fetchone()[0])
        try:                                                                  # M3: the pg_hba restriction (L)
            cls.cl.connect_as(cls.login, cls.secret, "postgres").close()
            out["L_connect_postgres"] = "accepted"
        except Exception as exc:  # noqa: BLE001 - the class name is the recorded outcome
            out["L_connect_postgres"] = "refused:" + type(exc).__name__
        out["expected_prefixes"] = [f.name[:3] for f in files]
        px.update(m6px.evaluate(px))
        out["m6px"] = px
        OBS["t11_prefixes"] = out
        return out

    @classmethod
    def _dynamic_controls(cls, c) -> dict:
        """S7: actual-access controls in the scratch database at prefix 008, as L via SET ROLE (pg_hba admits L only
        to the DoomParfum database). Each outcome is the SQLSTATE or the observed value. The database is dropped."""
        out = {}

        def as_l(q, args=None):
            try:
                c.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(cls.login)))
                try:
                    return ["ok", c.execute(q, args).fetchone()[0]]
                finally:
                    c.execute("RESET ROLE")
            except Exception as exc:  # noqa: BLE001 - the SQLSTATE is the recorded outcome
                c.execute("RESET ROLE")
                return ["refused", getattr(exc, "sqlstate", None) or type(exc).__name__]
        # M9: another role's large object is not readable; L can create its own (G3 residual R-3)
        lo = c.execute("SELECT lo_from_bytea(0, 'x'::bytea)").fetchone()[0]
        out["M9_read_others_lo"] = as_l("SELECT lo_get(%s)", (lo,))
        out["M9_create_own_lo"] = as_l("SELECT lo_unlink(lo_create(0))")
        # M10: pg_authid not readable; another role's query text hidden in pg_stat_activity
        out["M10_read_pg_authid"] = as_l("SELECT count(*) FROM pg_catalog.pg_authid")
        with cls.cl.admin(SCRATCH_DB) as other:
            other.execute("SELECT 1")
            other_pid = other.execute("SELECT pg_backend_pid()").fetchone()[0]
            out["M10_other_query_text"] = as_l("SELECT query FROM pg_stat_activity WHERE pid = %s", (other_pid,))
        # M13: two independent zero-read controls on a FORCE RLS table holding a row
        c.execute("INSERT INTO dpt.users(auth_subject) VALUES ('t11-zero-read-control')")
        out["M13_table_force_rls"] = c.execute(
            "SELECT relrowsecurity AND relforcerowsecurity FROM pg_class WHERE oid = 'dpt.users'::regclass").fetchone()[0]
        out["M13_rows_present"] = c.execute("SELECT count(*) FROM dpt.users").fetchone()[0]
        out["M13_no_privilege"] = as_l("SELECT count(*) FROM dpt.users")
        c.execute(sql.SQL("GRANT USAGE ON SCHEMA dpt TO {g}; GRANT SELECT ON dpt.users TO {g}").format(
            g=sql.Identifier(GROUP)))
        out["M13_rls_with_privilege"] = as_l("SELECT count(*) FROM dpt.users")
        return out

    # ----------------------------------------------------------------------------------------------- S7 tests
    def test_S7_M3_every_database(self):
        bad = {}
        for p, v in self.result["prefixes"].items():
            for w in ("L", "G"):
                got = v[w]["extra"]["M3_cluster"]
                exp = expected_m3_cluster([x.split(":")[0] for x in got])
                if got != exp:
                    bad[f"{p}/{w}"] = {"expected": exp, "observed": got}
        OBS["s7_m3_cluster_mismatches"] = bad
        self.assertEqual(bad, {})

    def test_S7_M3_pg_hba_restricts_L(self):
        self.assertTrue(self.result["L_connect_postgres"].startswith("refused"), self.result["L_connect_postgres"])

    def test_S7_M7_fixed_search_path_and_return_binding(self):
        cfg = [x.replace(" ", "") for x in (self.result["principal_id_config"] or [])]
        self.assertEqual(cfg, ["search_path=pg_catalog,dpt,pg_temp"])          # 005 source text
        self.assertEqual(self.result["principal_id_as_L"], str(self.actor))     # the caller's own user ID

    def test_S7_M8_every_type_usable(self):
        """M8: USAGE on every type through PUBLIC (defaults; no type or domain REVOKE in 001-009)."""
        for name in sorted(MIGRATIONS.glob("0*.sql")):
            self.assertIsNone(re.search(r"REVOKE[^;]*ON\s+(TYPE|DOMAIN)", name.read_text("utf-8"), re.I), name)
        bad = {f"{p}/{w}": v[w]["extra"]["M8_types_without_usage"] for p, v in self.result["prefixes"].items()
               for w in ("L", "G") if v[w]["extra"]["M8_types_without_usage"] != 0}
        self.assertEqual(bad, {})

    def test_S7_dynamic_M9_M10_M13(self):
        k = self.result["controls_008"]
        OBS["s7_dynamic_controls"] = k
        self.assertEqual(k["M9_read_others_lo"], ["refused", "42501"])
        self.assertEqual(k["M9_create_own_lo"][0], "ok")                     # residual R-3 exists, as stated
        self.assertEqual(k["M10_read_pg_authid"], ["refused", "42501"])
        self.assertEqual(k["M10_other_query_text"], ["ok", "<insufficient privilege>"])
        self.assertTrue(k["M13_table_force_rls"])
        self.assertGreater(k["M13_rows_present"], 0)
        self.assertEqual(k["M13_no_privilege"], ["refused", "42501"])        # control 1: no table privilege
        self.assertEqual(k["M13_rls_with_privilege"], ["ok", 0])             # control 2: FORCE RLS, no policy

    def test_S7_M6_prefix_exception_candidate_conditions(self):
        """The S7 candidate check of the raw-M6 prefix exception, kept unchanged as a second, source-derived reading. The
        effective rule is the stricter M6-PX r9 check in `test_M6_raw_execute_literal` (S15). Conditions, each from the sources: (1) at 005 and 006 the raw set is exactly the dpt_guard routines the
        migrations created so far, every one with the default ACL (proacl NULL: owner + PUBLIC EXECUTE), as no
        GRANT names dpt_guard before 007; (2) none is reachable: no schema USAGE (M4), and every dependent object is
        a trigger, policy, rule, default or constraint of a relation on which the role has no privilege and whose
        schema it cannot use; no other dependent class exists; (3) 007 revokes the PUBLIC default (source) and the
        raw set is empty at 007 and 008 and exactly principal_id() at 009, for G and L."""
        cond = {}
        for p in ("005", "006"):
            names = static_guard_functions(p)
            self.assertEqual(static_guard_grants_before(p), 0, p)
            for w in ("L", "G"):
                v = self.result["prefixes"][p][w]
                ident = v["extra"]["M6_raw_identity"]
                got_names = sorted(x.split("(")[0].split(".")[-1] for x in ident)
                self.assertEqual(got_names, names, (p, w))
                self.assertTrue(all(x.split("|")[1] == "true" for x in ident), (p, w))     # default ACL only
                self.assertEqual(v["rows"]["M6_reachable"], [], (p, w))
                self.assertNotIn("dpt_guard", v["rows"]["M4_usage"], (p, w))
                deps = v["extra"]["M6_raw_dependents"]
                for d in deps:
                    cls_, rel, tpriv, susage = d.split("|")
                    self.assertIn(cls_, DEPENDENT_CLASSES, (p, w, d))
                    self.assertNotEqual(rel, "-", (p, w, d))
                    self.assertEqual((tpriv, susage), ("false", "false"), (p, w, d))
                cond[f"{p}/{w}"] = {"raw_count": len(ident), "identities": ident, "dependents": deps,
                                    "static_names": len(names)}
        self.assertFalse(static_public_execute_revoked_by("006"))
        self.assertTrue(static_public_execute_revoked_by("007"))
        for p in ("007", "008"):
            for w in ("L", "G"):
                self.assertEqual(self.result["prefixes"][p][w]["rows"]["M6_raw"], [], (p, w))
        for w in ("L", "G"):
            self.assertEqual(self.result["prefixes"]["009"][w]["rows"]["M6_raw"], [PRINCIPAL], w)
        OBS["s7_m6_prefix_exception_candidate"] = cond

    def test_every_prefix_and_both_roles_measured(self):
        self.assertEqual(sorted(self.result["prefixes"]), self.result["expected_prefixes"])
        for pfx, v in self.result["prefixes"].items():
            self.assertIn("L", v, pfx)
            self.assertIn("G", v, pfx)

    def test_exact_G1_rows_except_raw_M6(self):
        """Every compared row, for G and L, at every prefix, equals the contract's value (raw M6 is separate)."""
        bad = {f"{p}/{w}": v[w]["mismatches"] for p, v in self.result["prefixes"].items() for w in ("L", "G")
               if v[w]["mismatches"]}
        OBS["exact_mismatches"] = bad
        self.assertEqual(bad, {})

    def test_negative_controls_detect_deviation(self):
        """The comparison detects a deviation: (1) the comparator on a mutated measurement; (2) a real measurement
        in a separate scratch database where G is given CREATE on schema `public` and a table privilege. The
        scratch database is dropped; the run database is not touched."""
        base = self.result["prefixes"]["009"]["L"]["rows"]
        for k, v in (("M3", [True, True, True]), ("M5", ["dpt.x"]), ("M2_closure", [GROUP, "pg_monitor"]),
                     ("M10", [True, True]), ("M12", 1)):
            mism, _ = compare("009", "L", dict(base, **{k: v}))
            self.assertIn(k, mism, k)
        name = SCRATCH_DB + "n"
        with self.cl.admin("postgres") as c:
            c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(name)))
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(name)))
        try:
            with self.cl.admin(name) as c:
                clean, _ = compare("001", "G", measure(c, GROUP))
                c.execute(sql.SQL("GRANT CREATE ON SCHEMA public TO {}").format(sql.Identifier(GROUP)))
                c.execute("CREATE TABLE public.t11_ctl(x int)")
                c.execute(sql.SQL("GRANT SELECT ON public.t11_ctl TO {}").format(sql.Identifier(GROUP)))
                dirty, _ = compare("001", "G", measure(c, GROUP))
        finally:
            with self.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (name,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(name)))
        OBS["negative_control"] = {"clean": clean, "dirty_rows": sorted(dirty)}
        self.assertEqual(clean, {})
        self.assertIn("M4_create", dirty)
        self.assertIn("M5", dirty)
        self.assertIn("M11_acl_deps", dirty)

    def test_M6_raw_execute_literal(self):
        """The RAW `has_function_privilege` predicate: M6's literal text at every prefix other than 005 and 006, and the
        effective M6-PX rule (conditions 1 to 5, one run) at 005 and 006. Any deviation fails; nothing is skipped."""
        px = self.result["m6px"]
        literal = {f"{p}/{w}": v[w]["raw_m6_contract"] for p, v in self.result["prefixes"].items() for w in ("L", "G")
                   if p not in ("005", "006") and v[w]["raw_m6_contract"]}
        OBS["raw_m6"] = {"literal_deviations": literal, "rule": px["rule"], "status_005_006": px["status_005_006"],
                         "failures": px["failures"]}
        self.assertEqual(px["server_version_num"], "160016")
        self.assertEqual(literal, {})
        self.assertEqual(px["failures"], [])
        self.assertEqual((px["rule"], px["status_005_006"]), ("M6-PX", m6px.PASS))

    def test_M6PX_report_keeps_the_raw_result(self):
        """AC-M6PX-6 and condition 4: at 005/006 the report names every raw routine, its ACL source and dependent; the
        literal difference is still recorded for both roles, so the allowance is never a silent switch."""
        px = self.result["m6px"]["prefix"]
        for p, count, dependents in (("005", 24, 0), ("006", 30, 196)):
            for w in ("G", "L"):
                report = px[p][w]["raw_report"]
                self.assertEqual(len(report), count, (p, w))
                self.assertEqual({x["acl_source"] for x in report}, {"default PUBLIC"}, (p, w))
                self.assertEqual(sorted(self.result["prefixes"][p][w]["raw_m6_contract"]["observed"]),
                                 [x["routine"] for x in report], (p, w))
            self.assertEqual(len(px[p]["objects"]["depend_rows"]), dependents, p)


if __name__ == "__main__":
    unittest.main()
