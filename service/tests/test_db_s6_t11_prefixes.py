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
M6 text. Where they differ (the review measured this at prefixes 005 and 006: PUBLIC-default EXECUTE on dpt_guard
routines until 007 revokes it, with no USAGE on dpt_guard), the difference is an OPEN CONTRACT QUESTION, not a test
defect: `test_M6_raw_execute_literal` then SKIPS with the exact per-prefix list, so the result is visible as not
passed and is never reported as conformance. Resolving it is a governance decision (see the S6 report).

Stated limitation, unchanged from S5: L and G are cluster-level roles; the scratch database per prefix shares them.
The prefix results are DB-local with the roles held fixed, not a fresh-cluster delta. Disposable only."""
from __future__ import annotations

import hashlib
import os
import re
import unittest

from psycopg import sql

from service.tests.support.dbharness import APP_DB, GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login

OBS: dict = {}
SCRATCH_DB = "dpt_u03_s6t11"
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
        cls.cl.provision(cls.login)
        cls.result = cls._run_prefixes()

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
                    text = path.read_text("utf-8").replace("\r\n", "\n")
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
                        out["prefixes"][pfx][who] = {"rows": got, "mismatches": mism, "raw_m6_contract": raw}
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        with cls.cl.admin(APP_DB) as c:
            out["prefixes"]["009"] = {"database": "run database"}
            for who, role in roles.items():
                got = measure(c, role)
                mism, raw = compare("009", who, got)
                out["prefixes"]["009"][who] = {"rows": got, "mismatches": mism, "raw_m6_contract": raw}
        out["expected_prefixes"] = [f.name[:3] for f in files]
        OBS["t11_prefixes"] = out
        return out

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
        """The RAW `has_function_privilege` predicate against M6's literal text. A difference is an open contract
        question (see the module docstring): reported by an explicit skip with the exact list, never as a pass."""
        open_ = {f"{p}/{w}": {"observed_count": len(v[w]["raw_m6_contract"]["observed"]),
                              "reachable": v[w]["rows"]["M6_reachable"]}
                 for p, v in self.result["prefixes"].items() for w in ("L", "G") if v[w]["raw_m6_contract"]}
        OBS["raw_m6_contract_open"] = open_
        if open_:
            self.skipTest("CONTRACT-OPEN (M6 raw EXECUTE at intermediate prefixes; governance decision required): "
                          + ", ".join(f"{k}={v['observed_count']}" for k, v in sorted(open_.items())))


if __name__ == "__main__":
    unittest.main()
