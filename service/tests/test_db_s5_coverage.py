"""S5 (S4 focused delta review, Medium "T11 M2 coverage"; T11 rows of the remaining acceptance coverage).

* M2 database ownership, separately from upward membership: a database owned by the LOGIN and, separately, one
  owned by the group G each refuse the start-up G1 self-check with ``g1_M2``; the positive control is admitted
  before and after, and the catalog fingerprint of the run database is unchanged.
* G1 at the migration prefixes (U03 r7 U03-T11 "repeated after each migration"): after each prefix 001..008,
  applied to a disposable scratch database of this run, and after 001..009 (the run database), the effective
  privileges of L and G are computed with the ``has_*`` functions and must stay within the G1 upper bound:
  no database or schema CREATE, no USAGE on dpt/dpt_public/dpt_ops, no relation or sequence privilege, no
  reachable dpt_guard routine and no reachable SECURITY DEFINER routine other than dpt_guard.principal_id()
  (reachable = EXECUTE together with USAGE on the routine's schema; the raw EXECUTE set is recorded too),
  no ownership, no ACL dependency outside the approved two, no policy and no default ACL naming L or G.

Stated limitation (the review's T46 prefix point applies here as well): L and G are cluster-level roles. The
scratch database shares the roles that this run's provisioning and migration 009 created; the prefix results
are DB-local, with the roles held fixed. They are not a fresh-cluster privilege delta. Disposable only."""
from __future__ import annotations

import asyncio
import hashlib
import os
import shutil
import tempfile
import unittest

from psycopg import sql

from service.app import Runtime
from service.config import ServiceConfig
from service.tests.support.dbharness import (APP_DB, GROUP, MIGRATIONS, Cluster, catalog_fingerprint, evidence,
                                              requires_db, unique_login)
from service.tests.support.ledger import LEDGER
from service.tests.test_db_integrated import Mount

OBS: dict = {}
SCRATCH_DB = "dpt_u03_s5g1"
ALLOWED_EXEC = ["dpt_guard.principal_id()"]

PREFIX_SQL = {
    "db_create": "SELECT has_database_privilege(%(L)s, current_database(), 'CREATE')",
    "schema_create": "SELECT coalesce(array_agg(nspname::text ORDER BY nspname), '{}') FROM pg_namespace"
                     " WHERE nspname !~ '^pg_(toast_)?temp_' AND nspname <> 'pg_toast'"
                     " AND has_schema_privilege(%(L)s, oid, 'CREATE')",
    "usage_forbidden": "SELECT coalesce(array_agg(nspname::text ORDER BY nspname), '{}') FROM pg_namespace"
                       " WHERE nspname IN ('dpt','dpt_public','dpt_ops') AND has_schema_privilege(%(L)s, oid, 'USAGE')",
    "usage": "SELECT coalesce(array_agg(nspname::text ORDER BY nspname), '{}') FROM pg_namespace"
             " WHERE nspname !~ '^pg_(toast_)?temp_' AND has_schema_privilege(%(L)s, oid, 'USAGE')",
    "relations": "SELECT coalesce(array_agg(c.oid::regclass::text ORDER BY 1), '{}') FROM pg_class c"
                 " JOIN pg_namespace n ON n.oid=c.relnamespace WHERE c.relkind IN ('r','v','m','f','p')"
                 " AND n.nspname NOT IN ('pg_catalog','information_schema','pg_toast')"
                 " AND (has_table_privilege(%(L)s, c.oid, 'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,REFERENCES,TRIGGER')"
                 "  OR has_any_column_privilege(%(L)s, c.oid, 'SELECT,INSERT,UPDATE,REFERENCES'))",
    "sequences": "SELECT coalesce(array_agg(c.oid::regclass::text ORDER BY 1), '{}') FROM pg_class c"
                 " WHERE CASE WHEN c.relkind='S' THEN has_sequence_privilege(%(L)s, c.oid, 'USAGE,SELECT,UPDATE') ELSE false END",
    "dpt_guard_exec": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
                      " JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname='dpt_guard'"
                      " AND has_function_privilege(%(L)s, p.oid, 'EXECUTE')",
    "definer_exec_raw": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
                        " WHERE p.prosecdef AND has_function_privilege(%(L)s, p.oid, 'EXECUTE')",
    "definer_reachable": "SELECT coalesce(array_agg(p.oid::regprocedure::text ORDER BY 1), '{}') FROM pg_proc p"
                         " WHERE p.prosecdef AND has_function_privilege(%(L)s, p.oid, 'EXECUTE')"
                         " AND has_schema_privilege(%(L)s, p.pronamespace, 'USAGE')",
    "owned": "SELECT count(*) FROM pg_shdepend d JOIN pg_roles r ON r.oid=d.refobjid WHERE d.deptype='o'"
             " AND d.dbid IN (0, (SELECT oid FROM pg_database WHERE datname=current_database()))"
             " AND r.rolname IN (%(L)s,%(G)s)",
    "acl_deps": "SELECT coalesce(array_agg(r.rolname::text || ':' || d.classid::regclass::text ORDER BY 1), '{}')"
                " FROM pg_shdepend d JOIN pg_roles r ON r.oid=d.refobjid WHERE d.deptype='a'"
                " AND d.dbid = (SELECT oid FROM pg_database WHERE datname=current_database())"
                " AND r.rolname IN (%(L)s,%(G)s)",
    "default_acl_naming": "SELECT count(*) FROM pg_default_acl a, aclexplode(a.defaclacl) e"
                          " WHERE e.grantee IN ((SELECT oid FROM pg_roles WHERE rolname=%(L)s),"
                          " (SELECT oid FROM pg_roles WHERE rolname=%(G)s))",
    "policies_naming": "SELECT count(*) FROM pg_policy WHERE polroles && ARRAY[(SELECT oid FROM pg_roles"
                       " WHERE rolname=%(G)s),(SELECT oid FROM pg_roles WHERE rolname=%(L)s)]",
    "closure": "WITH RECURSIVE x(o) AS (SELECT a.roleid FROM pg_auth_members a JOIN pg_roles r ON r.oid=a.member"
               " WHERE r.rolname=%(L)s UNION SELECT a.roleid FROM pg_auth_members a JOIN x ON a.member=x.o)"
               " SELECT coalesce(array_agg(rolname::text ORDER BY 1), '{}') FROM x JOIN pg_roles ON oid=x.o",
}


def g1_rows(c, login: str) -> dict:
    p = {"L": login, "G": GROUP}
    return {k: c.execute(q, p).fetchone()[0] for k, q in PREFIX_SQL.items()}


def g1_violations(rows: dict) -> list:
    out = []
    if rows["db_create"]:
        out.append("database CREATE")
    for k in ("schema_create", "usage_forbidden", "relations", "sequences"):
        if rows[k]:
            out.append(f"{k}: {rows[k]}")
    # EXECUTE is reachable only with USAGE on the routine's schema. The raw dpt_guard EXECUTE set is recorded:
    # at prefixes 005-006 the dpt_guard routines carry the PUBLIC default EXECUTE until 007 revokes it, while the
    # LOGIN has no USAGE on dpt_guard there (observation P-1, reported, not hidden).
    reachable = rows["dpt_guard_exec"] if "dpt_guard" in rows["usage"] else []
    rows["dpt_guard_exec_reachable"] = reachable
    for k, v in (("dpt_guard_exec_reachable", reachable), ("definer_reachable", rows["definer_reachable"])):
        if not set(v) <= set(ALLOWED_EXEC):
            out.append(f"{k}: {v}")
    if rows["owned"]:
        out.append(f"ownership: {rows['owned']}")
    if not set(rows["acl_deps"]) <= {f"{GROUP}:pg_namespace", f"{GROUP}:pg_proc"}:
        out.append(f"acl_deps: {rows['acl_deps']}")
    if rows["default_acl_naming"] or rows["policies_naming"]:
        out.append("default ACL or policy naming L/G")
    if rows["closure"] != [GROUP]:
        out.append(f"closure: {rows['closure']}")
    return out


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class S5_T11(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.tmp = tempfile.mkdtemp(prefix="dpt-u03-s5cov-")
        cls.root = os.path.join(cls.tmp, "mount")
        os.mkdir(cls.root)

    @classmethod
    def tearDownClass(cls):
        for d in os.listdir(cls.root):
            os.chmod(os.path.join(cls.root, d), 0o700)
            for f in os.listdir(os.path.join(cls.root, d)):
                os.chmod(os.path.join(cls.root, d, f), 0o600)
        shutil.rmtree(cls.tmp)
        evidence("s5_t11_coverage.json", OBS)

    def subject(self, name: str):
        login = unique_login()
        secret, oid, actor = self.cl.provision(login)
        m = Mount(self.root, login, oid, actor, f"synthetic-{name}")
        m.write(binding_version=1, generation=1, state="ACTIVE", secrets={1: secret})
        return login, secret, m

    def boot(self, login: str):
        cfg = ServiceConfig(database=self.cl.db_config(), activation_dir=self.root, listen_host="127.0.0.1",
                            listen_port=8080, logins=(login,))
        rt = Runtime(cfg, approved=LEDGER.approved)                    # a fresh process start-up
        ok = asyncio.run(rt.verify_all())[login]
        reason = rt.broker.refusals[-1][1] if rt.broker.refusals else None
        return ok, reason, rt.managers[login].state

    # ------------------------------------------------------------------------------- M2 database ownership
    def test_M2_database_ownership_negatives_for_L_and_G(self):
        e, _, _ = self.subject("m2own")
        with self.cl.admin() as adm:
            fp_before = catalog_fingerprint(adm)
        res = {"positive_before": self.boot(e)}
        self.assertEqual(res["positive_before"][0], True, res)
        for who, role in (("L", e), ("G", GROUP)):
            name = f"dpt_u03_s5own_{who.lower()}"
            with self.cl.admin("postgres") as adm:
                adm.execute(sql.SQL("CREATE DATABASE {} OWNER {}").format(sql.Identifier(name), sql.Identifier(role)))
            try:
                ok, reason, state = self.boot(e)
                with self.cl.admin() as adm:                          # M3 on the run database is unaffected
                    m3 = adm.execute("SELECT has_database_privilege(%s, current_database(), 'CREATE')",
                                     (e,)).fetchone()[0]
                res[f"owner_{who}"] = {"bootstrap_ok": ok, "reason": reason, "state": state,
                                       "run_db_create_privilege": m3}
            finally:
                with self.cl.admin("postgres") as adm:
                    adm.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(name)))
            self.assertFalse(ok, who)
            self.assertEqual(reason, "g1_M2", res)
            self.assertNotEqual(state, "VERIFIED", who)
            self.assertFalse(m3, who)
        res["positive_after"] = self.boot(e)
        with self.cl.admin() as adm:
            fp_after = catalog_fingerprint(adm)
            left = adm.execute("SELECT count(*) FROM pg_database WHERE datname LIKE 'dpt\\_u03\\_s5own\\_%%'").fetchone()[0]
        res["catalog_unchanged"] = fp_after["sha256"] == fp_before["sha256"]
        res["scratch_databases_left"] = left
        OBS["m2_database_ownership"] = res
        self.assertEqual(res["positive_after"][0], True, res)
        self.assertTrue(res["catalog_unchanged"])
        self.assertEqual(left, 0)

    # ------------------------------------------------------------------------------- G1 at migration prefixes
    def test_G1_upper_bound_at_every_migration_prefix(self):
        e, _, _ = self.subject("g1pfx")
        files = sorted(MIGRATIONS.glob("0*.sql"))
        out: dict = {"method": "DB-local scratch database per run; cluster-level L and G held fixed "
                               "(not a fresh-cluster delta)", "prefixes": {}}
        with self.cl.admin("postgres") as c:
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(SCRATCH_DB)))
        try:
            with self.cl.admin(SCRATCH_DB) as c:
                c.execute("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations "
                          "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")
                for path in files:
                    if path.name.startswith("009"):
                        break           # 009 creates the cluster-wide group role: its prefix is the run database
                    text = path.read_text("utf-8").replace("\r\n", "\n")
                    digest = hashlib.sha256(text.encode()).hexdigest()
                    with c.transaction():
                        c.execute("SELECT pg_advisory_xact_lock(1900102)")
                        c.execute(text)
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (path.name, digest))
                    rows = g1_rows(c, e)
                    out["prefixes"][path.name[:3]] = {"migration_sha256": digest, "rows": rows,
                                                      "violations": g1_violations(rows)}
        finally:
            with self.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        with self.cl.admin(APP_DB) as c:
            rows = g1_rows(c, e)
            migs = c.execute("SELECT name FROM dpt_ops.schema_migrations ORDER BY name").fetchall()
        out["prefixes"]["009"] = {"database": "run database", "migrations": [m[0] for m in migs], "rows": rows,
                                  "violations": g1_violations(rows)}
        OBS["g1_prefixes"] = out
        self.assertEqual(sorted(out["prefixes"]), [f.name[:3] for f in files])
        for k, v in out["prefixes"].items():
            self.assertEqual(v["violations"], [], k)
        # the final prefix carries exactly the approved surface (U03-T11 equality is test_db_privileges)
        self.assertEqual(out["prefixes"]["009"]["rows"]["dpt_guard_exec"], ALLOWED_EXEC)
        out["P1_unreachable_raw_execute"] = {k: len(v["rows"]["dpt_guard_exec"]) for k, v in out["prefixes"].items()
                                             if v["rows"]["dpt_guard_exec"] and not v["rows"]["dpt_guard_exec_reachable"]}
        self.assertEqual(out["prefixes"]["009"]["rows"]["definer_reachable"], ALLOWED_EXEC)


if __name__ == "__main__":
    unittest.main()
