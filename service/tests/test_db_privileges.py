"""U03-T11 (G1 M1-M13), T12 (raw-credential refusals and residuals R-1 to R-9), T18 (provisioning dry run),
T43 (catalog inventory oracle) and T46 (routine/type/language enumeration) in the disposable database.
Results are written as evidence; the T46 enumeration is an allowlist CANDIDATE pending review."""
from __future__ import annotations

import hashlib
import json
import unittest

import psycopg
from psycopg import sql

from service.tests.support.dbharness import APP_DB, GROUP, Cluster, evidence, requires_db, unique_login
from service.tests.support.pgwire import scram_verifier

PREDEFINED = ("pg_read_all_data", "pg_write_all_data", "pg_read_all_settings", "pg_read_all_stats",
              "pg_stat_scan_tables", "pg_monitor", "pg_signal_backend", "pg_read_server_files",
              "pg_write_server_files", "pg_execute_server_program", "pg_checkpoint",
              "pg_use_reserved_connections", "pg_create_subscription", "pg_maintain")


def q(c, text, params=None):
    return c.execute(text, params).fetchall()


@requires_db
class G1Privileges(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.secret, cls.oid, cls.actor = cls.cl.provision(cls.L)

    def test_T11_g1_rows(self):
        L, G = self.L, GROUP
        m = {}
        with self.cl.admin() as c:
            p = {"L": L, "G": G}
            m["M1"] = q(c, "SELECT rolname::text, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole, rolreplication,"
                           " rolbypassrls, rolconnlimit FROM pg_roles WHERE rolname IN (%(L)s,%(G)s) ORDER BY rolcanlogin", p)
            m["M1_scram"] = q(c, "SELECT rolpassword LIKE 'SCRAM-SHA-256$%%' FROM pg_authid WHERE rolname=%(L)s", p)[0][0]
            m["M2_direct"] = q(c, "SELECT g.rolname::text, a.inherit_option, a.set_option, a.admin_option FROM pg_auth_members a"
                                  " JOIN pg_roles g ON g.oid=a.roleid JOIN pg_roles r ON r.oid=a.member WHERE r.rolname=%(L)s", p)
            m["M2_group_member_of"] = q(c, "SELECT count(*) FROM pg_auth_members a JOIN pg_roles r ON r.oid=a.member"
                                           " WHERE r.rolname=%(G)s", p)[0][0]
            m["M2_closure"] = q(c, "WITH RECURSIVE x(o) AS (SELECT a.roleid FROM pg_auth_members a JOIN pg_roles r ON"
                                   " r.oid=a.member WHERE r.rolname=%(L)s UNION SELECT a.roleid FROM pg_auth_members a JOIN x"
                                   " ON a.member=x.o) SELECT array_agg(rolname::text) FROM x JOIN pg_roles ON oid=x.o", p)[0][0]
            m["M2_predefined"] = [r for r in PREDEFINED if q(c, "SELECT 1 FROM pg_roles WHERE rolname=%s", (r,))
                                  and q(c, "SELECT pg_has_role(%s, %s, 'MEMBER')", (L, r))[0][0]]
            m["M2_db_owner"] = q(c, "SELECT datdba::regrole::text FROM pg_database WHERE datname=current_database()")[0][0]
            m["M3"] = q(c, "SELECT datname::text, has_database_privilege(%(L)s, datname, 'CONNECT'),"
                           " has_database_privilege(%(L)s, datname, 'TEMPORARY'), has_database_privilege(%(L)s, datname, 'CREATE')"
                           " FROM pg_database ORDER BY datname", p)
            m["M4"] = q(c, "SELECT nspname::text, has_schema_privilege(%(L)s, oid, 'USAGE'), has_schema_privilege(%(L)s, oid, 'CREATE')"
                           " FROM pg_namespace WHERE nspname !~ '^pg_(toast_)?temp_' ORDER BY nspname", p)
            m["M5_relations"] = q(c, "SELECT n.nspname||'.'||c.relname FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace"
                                     " WHERE c.relkind IN ('r','v','m','f','p') AND n.nspname NOT IN ('pg_catalog','information_schema','pg_toast')"
                                     " AND (has_table_privilege(%(L)s, c.oid, 'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,REFERENCES,TRIGGER')"
                                     "  OR has_any_column_privilege(%(L)s, c.oid, 'SELECT,INSERT,UPDATE,REFERENCES'))", p)
            m["M5_sequences"] = q(c, "SELECT c.oid::regclass::text FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace"
                                     " WHERE CASE WHEN c.relkind='S' THEN has_sequence_privilege(%(L)s, c.oid, 'USAGE,SELECT,UPDATE') ELSE false END", p)
            m["M5_user_relations_total"] = q(c, "SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace"
                                                " WHERE c.relkind IN ('r','v','m','f','p','S') AND n.nspname LIKE 'dpt%%'")[0][0]
            m["M6_dpt_guard_exec"] = [r[0] for r in q(c, "SELECT p.oid::regprocedure::text FROM pg_proc p JOIN pg_namespace n"
                                      " ON n.oid=p.pronamespace WHERE n.nspname='dpt_guard' AND has_function_privilege(%(L)s, p.oid, 'EXECUTE')", p)]
            m["M7_definer_exec"] = [r[0] for r in q(c, "SELECT p.oid::regprocedure::text FROM pg_proc p WHERE p.prosecdef"
                                    " AND has_function_privilege(%(L)s, p.oid, 'EXECUTE')", p)]
            m["M9"] = {"large_objects": q(c, "SELECT count(*) FROM pg_largeobject_metadata")[0][0],
                       "lo_compat_privileges": q(c, "SHOW lo_compat_privileges")[0][0]}
            m["M11_owned"] = q(c, "SELECT r.rolname::text, d.classid::regclass::text, count(*) FROM pg_shdepend d JOIN pg_roles r"
                                  " ON r.oid=d.refobjid WHERE d.deptype='o' AND r.rolname IN (%(L)s,%(G)s) GROUP BY 1,2", p)
            m["M11_acl_deps"] = q(c, "SELECT r.rolname::text, d.classid::regclass::text, CASE WHEN d.classid='pg_proc'::regclass"
                                     " THEN d.objid::regprocedure::text WHEN d.classid='pg_namespace'::regclass THEN"
                                     " (SELECT nspname::text FROM pg_namespace WHERE oid=d.objid) ELSE d.objid::text END"
                                     " FROM pg_shdepend d JOIN pg_roles r ON r.oid=d.refobjid WHERE d.deptype='a'"
                                     " AND r.rolname IN (%(L)s,%(G)s) ORDER BY 1,2,3", p)
            m["M12_default_acl"] = q(c, "SELECT count(*) FROM pg_default_acl")[0][0]
            m["M13_policies_naming"] = q(c, "SELECT count(*) FROM pg_policy WHERE polroles && ARRAY[(SELECT oid FROM pg_roles"
                                            " WHERE rolname=%(G)s),(SELECT oid FROM pg_roles WHERE rolname=%(L)s)]", p)[0][0]
            m["M13_forced_rls_tables"] = q(c, "SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace"
                                              " WHERE n.nspname='dpt' AND c.relkind='r' AND c.relrowsecurity AND c.relforcerowsecurity")[0][0]
        evidence("t11_g1_manifest.json", m)
        # M1
        rows = {r[0]: r[1:] for r in m["M1"]}
        self.assertEqual(rows[G], (False, False, False, False, False, False, -1))
        self.assertEqual(rows[L], (True, False, False, False, False, False, 9))
        self.assertTrue(m["M1_scram"])
        # M2
        self.assertEqual(m["M2_direct"], [(G, True, False, False)])
        self.assertEqual((m["M2_group_member_of"], m["M2_closure"], m["M2_predefined"]), (0, [G], []))
        self.assertNotIn(m["M2_db_owner"], (L, G))
        # M3: CONNECT and TEMPORARY through PUBLIC on every database (R-1 / R-2, reported); CREATE nowhere
        for dat, conn_, temp, create in m["M3"]:
            self.assertFalse(create, dat)
        # M4: USAGE exactly as expected, CREATE on no persistent schema
        usage = {n for n, u, _ in m["M4"] if u}
        self.assertEqual(usage, {"dpt_guard", "public", "pg_catalog", "information_schema"})
        self.assertEqual([n for n, _, cr in m["M4"] if cr], [])
        # M5, M6, M7
        self.assertEqual((m["M5_relations"], m["M5_sequences"]), ([], []))
        self.assertGreater(m["M5_user_relations_total"], 0)
        self.assertEqual(m["M6_dpt_guard_exec"], ["dpt_guard.principal_id()"])
        self.assertEqual(m["M7_definer_exec"], ["dpt_guard.principal_id()"])
        # M9, M11, M12, M13
        self.assertEqual(m["M9"]["lo_compat_privileges"], "off")
        self.assertEqual(m["M11_owned"], [])
        self.assertEqual(sorted(x[2] for x in m["M11_acl_deps"]), ["dpt_guard", "dpt_guard.principal_id()"])
        self.assertEqual({x[0] for x in m["M11_acl_deps"]}, {G})
        self.assertEqual((m["M12_default_acl"], m["M13_policies_naming"]), (0, 0))
        self.assertEqual(m["M13_forced_rls_tables"], 47)

    # -- U03-T12 ------------------------------------------------------------------------------------------
    def test_T12_raw_credential(self):
        refusals = {
            "select_dpt_users": "SELECT * FROM dpt.users",
            "select_public_view": "SELECT * FROM dpt_public.perfumes",
            "dpt_guard_other": "SELECT dpt_guard.is_curator()",
            "create_table_public": "CREATE TABLE public.u03_x(x int)",
            "create_in_dpt_guard": "CREATE FUNCTION dpt_guard.u03_x() RETURNS int LANGUAGE sql AS 'select 1'",
            "create_schema": "CREATE SCHEMA u03_x",
            "set_role_group": f"SET ROLE {GROUP}",
            "set_role_runtime": "SET ROLE dpt_runtime",
            "read_server_file": "SELECT pg_read_file('/etc/hostname')",
            "copy_program": "COPY (SELECT 1) TO PROGRAM 'true'",
            "read_pg_authid": "SELECT rolpassword FROM pg_authid",
            "terminate_superuser_backend": None,  # filled below
            "alter_system": "ALTER SYSTEM SET work_mem = '8MB'",
        }
        residuals = {
            "R-2_temp_table": "CREATE TEMP TABLE u03_t(x int); INSERT INTO u03_t VALUES (1)",
            "R-2_temp_function": "CREATE FUNCTION pg_temp.u03_f() RETURNS int LANGUAGE plpgsql AS 'begin return 1; end'",
            "R-3_large_object": "SELECT lo_unlink(lo_from_bytea(0, 'synthetic'))",
            "R-3_large_object_persist": "SELECT lo_from_bytea(0, 'synthetic')",
            "R-4_change_own_password": None,  # filled below (the same secret, a fresh verifier)
            "R-5_role_default": f"ALTER ROLE {self.L} SET default_transaction_read_only = off",
            "R-6_advisory_lock": "SELECT pg_advisory_lock(1900147); SELECT pg_advisory_unlock(1900147)",
            "R-6_listen_notify": "LISTEN u03_c; NOTIFY u03_c",
            "R-7_cpu": "SELECT count(*) FROM generate_series(1, 100000)",
            "R-8_catalog_read": "SELECT prosrc FROM pg_proc WHERE proname = 'principal_id'",
        }
        residuals["R-4_change_own_password"] = sql.SQL("ALTER ROLE {} PASSWORD {}").format(
            sql.Identifier(self.L), sql.Literal(scram_verifier(self.secret)))
        out = {"refusals": {}, "residuals": {}}
        with self.cl.admin() as adm:
            su_pid = adm.execute("SELECT pg_backend_pid()").fetchone()[0]
            refusals["terminate_superuser_backend"] = f"SELECT pg_terminate_backend({su_pid})"
            with self.cl.connect_as(self.L, self.secret) as c:
                c.execute("SET default_transaction_read_only = off")
                no_tx = {"alter_system"}  # cannot run inside a transaction block: tried on its own
                for name, stmt in refusals.items():
                    try:
                        if name not in no_tx:
                            c.execute("BEGIN READ WRITE")
                        c.execute(stmt)
                        out["refusals"][name] = "ACCEPTED"
                    except psycopg.Error as exc:
                        out["refusals"][name] = exc.sqlstate
                    finally:
                        if name not in no_tx:
                            c.execute("ROLLBACK")
                for name, stmt in residuals.items():
                    try:
                        c.execute("BEGIN READ WRITE")
                        c.execute(stmt)
                        c.execute("COMMIT")
                        out["residuals"][name] = "succeeded"
                    except psycopg.Error as exc:
                        c.execute("ROLLBACK")
                        out["residuals"][name] = exc.sqlstate
                with self.cl.connect_as(self.L, self.secret) as other:  # R-9: cancel own role's backend
                    pid = other.execute("SELECT pg_backend_pid()").fetchone()[0]
                    out["residuals"]["R-9_cancel_own_backend"] = c.execute(
                        "SELECT pg_cancel_backend(%s)", (pid,)).fetchone()[0] and "succeeded"
            out["residuals"]["R-1_connect_app_db"] = "succeeded"
            try:
                self.cl.connect_as(self.L, self.secret, dbname="postgres").close()
                out["residuals"]["R-1_connect_other_db"] = "succeeded"
            except psycopg.OperationalError as exc:
                out["residuals"]["R-1_connect_other_db"] = ("refused by pg_hba" if "no pg_hba.conf entry" in str(exc)
                                                            or "rejects connection" in str(exc) else "refused")
            try:
                psycopg.connect(host=self.cl.addr, port=5432, dbname="replication", user=self.L, password=self.secret,
                                sslmode="verify-ca", sslrootcert=self.cl.ca, replication="database").close()
                out["refusals"]["replication"] = "ACCEPTED"
            except psycopg.Error as exc:
                out["refusals"]["replication"] = "refused"
            lo = adm.execute("SELECT count(*) FROM pg_largeobject_metadata WHERE lomowner=%s", (self.oid,)).fetchone()[0]
            out["residuals"]["R-3_persisted_large_objects_owned"] = lo
            adm.execute("SELECT lo_unlink(oid) FROM pg_largeobject_metadata WHERE lomowner=%s", (self.oid,))
            adm.execute(sql.SQL("ALTER ROLE {} RESET ALL").format(sql.Identifier(self.L)))
        evidence("t12_raw_credential.json", out)
        for name, state in out["refusals"].items():
            with self.subTest(refusal=name):
                self.assertIn(state, ("42501", "refused"))  # refused by privilege, not by a side condition
        for name, state in out["residuals"].items():
            if name.startswith("R-1_connect_other_db"):
                self.assertIn(state, ("refused by pg_hba", "succeeded"))  # mitigated here by pg_hba
                continue
            if name == "R-3_persisted_large_objects_owned":
                self.assertEqual(state, 1)  # a persistent write by the raw credential (R-3)
                continue
            with self.subTest(residual=name):
                self.assertEqual(state, "succeeded")

    # -- U03-T18 ------------------------------------------------------------------------------------------
    def test_T18_provisioning_dry_run(self):
        snap_sql = ("SELECT md5(coalesce(string_agg(t::text, ',' ORDER BY t::text), '')) FROM ({}) t")
        with self.cl.admin() as c:
            before = {
                "roles": c.execute("SELECT count(*) FROM pg_roles").fetchone()[0],
                "users": c.execute("SELECT count(*) FROM dpt.users").fetchone()[0],
                "scopes": c.execute("SELECT count(*) FROM dpt.access_scopes").fetchone()[0],
                "users_md5": c.execute(snap_sql.format("SELECT * FROM dpt.users")).fetchone()[0],
                "scopes_md5": c.execute(snap_sql.format("SELECT * FROM dpt.access_scopes")).fetchone()[0],
            }
        login = unique_login()
        self.cl.provision(login, activate=False)
        with self.cl.admin() as c:
            after = {
                "roles": c.execute("SELECT count(*) FROM pg_roles").fetchone()[0],
                "users": c.execute("SELECT count(*) FROM dpt.users").fetchone()[0],
                "scopes": c.execute("SELECT count(*) FROM dpt.access_scopes").fetchone()[0],
                "users_md5": c.execute(snap_sql.format("SELECT * FROM dpt.users WHERE auth_subject<>%s"),
                                       (login,)).fetchone()[0],
                "scopes_md5": c.execute(snap_sql.format(
                    "SELECT s.* FROM dpt.access_scopes s WHERE s.owner_user_id IS DISTINCT FROM"
                    " (SELECT id FROM dpt.users WHERE auth_subject=%s)"), (login,)).fetchone()[0],
                "new_role": c.execute("SELECT rolcanlogin, rolconnlimit FROM pg_roles WHERE rolname=%s", (login,)).fetchone(),
                "new_scope_kind": c.execute("SELECT kind FROM dpt.access_scopes s JOIN dpt.users u ON u.id=s.owner_user_id"
                                            " WHERE u.auth_subject=%s", (login,)).fetchall(),
            }
        evidence("t18_provisioning_dry_run.json", {"before": before, "after": after})
        self.assertEqual(after["roles"], before["roles"] + 1)
        self.assertEqual(after["users"], before["users"] + 1)
        self.assertEqual(after["scopes"], before["scopes"] + 1)
        self.assertEqual((after["users_md5"], after["scopes_md5"]), (before["users_md5"], before["scopes_md5"]))
        self.assertEqual(after["new_role"], (False, 9))  # created NOLOGIN (initial activation is R7/R8)
        self.assertEqual(after["new_scope_kind"], [("user_private",)])

    # -- U03-T43 ------------------------------------------------------------------------------------------
    def test_T43_catalog_inventory(self):
        with self.cl.admin() as c:
            inv = q(c, "SELECT p.oid::regprocedure::text, p.oid::bigint, p.prosecdef, p.proconfig::text, p.proacl::text,"
                       " p.prokind::text FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace"
                       " WHERE n.nspname='dpt_guard' ORDER BY 1")
            procs_other = q(c, "SELECT count(*) FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace"
                               " WHERE n.nspname IN ('dpt','dpt_public','dpt_ops') ")[0][0]
        summary = {"distinct_signatures": len(inv), "security_definer": sum(1 for r in inv if r[2]),
                   "procedures": sum(1 for r in inv if r[5] == "p"), "functions_outside_dpt_guard": procs_other,
                   "static_expectation": {"distinct_signatures": 35, "security_definer": 29, "procedures": 0}}
        evidence("t43_dpt_guard_inventory.json", {"summary": summary, "inventory": inv})
        self.assertEqual(summary["distinct_signatures"], 35)
        self.assertEqual(summary["security_definer"], 29)
        self.assertEqual(summary["procedures"], 0)
        for sig, _, definer, config, *_ in inv:
            if definer:
                self.assertIn("search_path=", config or "", sig)  # every definer has a fixed search_path

    # -- U03-T46 ------------------------------------------------------------------------------------------
    def test_T46_enumeration(self):
        with self.cl.admin() as c:
            p = {"L": self.L, "G": GROUP}
            routines = q(c, """
                SELECT p.oid::regprocedure::text,
                  CASE WHEN p.proowner IN (SELECT oid FROM pg_roles WHERE rolname IN (%(L)s,%(G)s)) THEN 'owner'
                       WHEN p.proacl IS NULL THEN 'PUBLIC(default)'
                       WHEN EXISTS (SELECT 1 FROM aclexplode(p.proacl) a WHERE a.grantee=0 AND a.privilege_type='EXECUTE') THEN 'PUBLIC'
                       WHEN EXISTS (SELECT 1 FROM aclexplode(p.proacl) a JOIN pg_roles r ON r.oid=a.grantee
                                     WHERE r.rolname=%(G)s AND a.privilege_type='EXECUTE') THEN 'group'
                       ELSE 'other' END
                FROM pg_proc p WHERE has_function_privilege(%(L)s, p.oid, 'EXECUTE') ORDER BY 1""", p)
            types = q(c, "SELECT t.oid::regtype::text FROM pg_type t WHERE has_type_privilege(%(L)s, t.oid, 'USAGE')"
                         " ORDER BY 1", p)
            langs = q(c, "SELECT lanname::text, lanpltrusted FROM pg_language WHERE has_language_privilege(%(L)s, oid, 'USAGE')"
                         " ORDER BY 1", p)
        blob = json.dumps({"routines": routines, "types": types, "languages": langs}, sort_keys=True)
        sources = {}
        for _, src in routines:
            sources[src] = sources.get(src, 0) + 1
        evidence("t46_allowlist_candidate.json", {
            "status": "CANDIDATE - review pending (U03-T46: becomes the allowlist once reviewed)",
            "sha256": hashlib.sha256(blob.encode()).hexdigest(), "routine_count": len(routines),
            "routine_sources": sources, "type_count": len(types), "languages": langs,
            "routines": routines, "types": [t[0] for t in types]})
        self.assertEqual(set(sources) - {"PUBLIC(default)", "PUBLIC", "group"}, set())
        self.assertEqual([r for r, s in routines if s == "group"], ["dpt_guard.principal_id()"])
        self.assertEqual([r for r, _ in routines if r.startswith("dpt_guard.")], ["dpt_guard.principal_id()"])
        # M8: USAGE through PUBLIC on every language (default ACL); only the trusted ones are usable for
        # CREATE FUNCTION by a non-superuser. The untrusted rows (c, internal) are recorded in the candidate.
        self.assertEqual({lang for lang, trusted in langs if trusted}, {"plpgsql", "sql"})


if __name__ == "__main__":
    unittest.main()
