"""M6-PX measured negative controls (planning amendment M6-PX r9 §2.4; AC-M6PX-9 and AC-M6PX-11). Disposable only.

Exactly the 26 measured controls of the amendment: NC-M6PX-1 to 14 (with 8b, 8c, 9b, 11b, 13a and 13b), 18 to 20b, 21, 22
and 22b. Each runs in its own scratch database, dropped afterwards. A control counts only when the evaluation fails,
reports every diagnostic §2.4 names and none of the forbidden ones. The clean measurement passes in the same run.

Method. A control loads 001..008 into its scratch database and applies its mutation right after the named prefix. The
009 values of a control that does not touch 009 are the clean run's. For the four controls that do (8b, 8c, 20, 20b) the
scratch database then receives the grant statements of 009 verbatim: its role statement cannot run a second time in one
cluster, because 009 refuses a pre-existing group role. The run database and the migration files are never changed."""
from __future__ import annotations

import os
import unittest

from psycopg import sql

from service.tests.support import m6px
from service.tests.support.dbharness import APP_DB, GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login

G = GROUP
PROBE = "dpt_m6px_nc_probe"
MEMBER = "nc13"                                              # the scratch role of NC-M6PX-13a and 13b
AS = "dpt.access_scopes"
PROV = "provisional 005/006 not promoted"
F003, F009 = "003_provenance.sql", "009_application_principal.sql"
GRANT_009 = b"GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_catalogue_reader;"
OBS: dict = {}
NC = {  # id: (after prefix, mutation, required diagnostics, forbidden diagnostics)
    "NC01": ("005", "CREATE FUNCTION dpt_guard.nc_extra() RETURNS int LANGUAGE sql AS $$SELECT 1$$", ["cond1:005"], []),
    "NC02": ("006", "DROP FUNCTION dpt_guard.invalidate_assets() CASCADE", ["cond1:006", "cond3:006 dependent count"], []),
    "NC03": ("005", "CREATE FUNCTION dpt_guard.principal_id(integer) RETURNS int LANGUAGE sql AS $$SELECT 1$$",
             ["cond1:005"], []),
    "NC04": ("005", f"GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO {G}", ["cond1/2:005"], []),
    "NC05": ("005", f"GRANT USAGE ON SCHEMA dpt_guard TO {G}", ["cond3:005:G reachable M6"], []),
    "NC06": ("005", "CREATE FUNCTION public.nc6() RETURNS uuid LANGUAGE sql BEGIN ATOMIC SELECT dpt_guard.principal_id(); END",
             ["cond3:005 dependents", "cond3:005 forbidden dependent class pg_proc public.nc6()"],
             ["cond3:005:probe M7 reachable"]),
    "NC07": ("report", None, ["cond4:005:probe raw reporting", "cond4:005:G raw reporting", "cond4:005:L raw reporting"], []),
    "NC08": ("custody", None, [f"custody:{F003} blob", "literal-M6:005:probe raw not empty", "literal-M6:006:G raw not empty"],
             ["cond1:", "cond3:", "cond5:", "literal-M6:009"]),
    "NC08b": ("009", f"GRANT EXECUTE ON FUNCTION dpt_guard.is_curator() TO {G}",
              [f"custody:{F003} blob", "literal-M6:005:probe raw not empty",
               "literal-M6:009:G extra final routine dpt_guard.is_curator()",
               "literal-M6:009:L extra final routine dpt_guard.is_curator()"],
              ["cond1:", "cond3:", "cond5:", "literal-M6:009:G missing", "literal-M6:009:probe"]),
    "NC08c": ("009", None, [f"custody:{F009} blob", "literal-M6:005:probe raw not empty",
                            "literal-M6:009:G missing required routine dpt_guard.principal_id()",
                            "literal-M6:009:G extra final routine dpt_guard.is_curator()",
                            "literal-M6:009:L missing required routine dpt_guard.principal_id()"],
              ["cond1:", "cond3:", "cond5:", "custody:003", "literal-M6:009:probe"]),
    "NC09": ("006", f"GRANT SELECT ON {AS} TO {G}", [f"cond3:006:G M5 table privilege {AS} source direct"],
             ["cond3:006:G M5 column privilege"]),
    "NC09b": ("006", f"GRANT SELECT (id) ON {AS} TO {G}", [f"cond3:006:G M5 column privilege {AS} source direct"],
              ["cond3:006:G M5 table privilege"]),
    "NC10": ("006", f"GRANT USAGE ON SCHEMA dpt TO {G}", ["cond3:006:G usage"], ["cond3:006:G M5"]),
    "NC11": ("005", "CREATE FUNCTION public.nc11() RETURNS uuid LANGUAGE plpgsql SECURITY DEFINER AS "
                    "$$BEGIN RETURN dpt_guard.principal_id(); END$$", ["cond3:005:probe M7 reachable"],
             ["cond3:005 dependents", "cond3:005 forbidden dependent class"]),
    "NC11b": ("005", "CREATE FUNCTION public.nc11b() RETURNS uuid LANGUAGE sql SECURITY DEFINER "
                     "BEGIN ATOMIC SELECT dpt_guard.principal_id(); END",
              ["cond3:005:probe M7 reachable", "cond3:005 dependents",
               "cond3:005 forbidden dependent class pg_proc public.nc11b()"], []),
    "NC12": ("006", f"GRANT INSERT ON {AS} TO PUBLIC",
             [f"cond3:006:probe M5 table privilege {AS} source PUBLIC(explicit)"], ["cond3:006:probe M5 column privilege"]),
    "NC13a": ("006", f"CREATE ROLE {MEMBER} NOLOGIN; GRANT UPDATE ON {AS} TO {MEMBER}; "
                     f"GRANT {MEMBER} TO {G} WITH INHERIT TRUE, SET FALSE",
              [f"cond3:006:G M5 table privilege {AS} source member:{MEMBER}", "cond3:006:G M2 edges"], []),
    "NC13b": ("006", f"CREATE ROLE {MEMBER} NOLOGIN; GRANT UPDATE ON {AS} TO {MEMBER}; "
                     f"GRANT {MEMBER} TO {G} WITH INHERIT FALSE, SET TRUE",
              ["cond3:006:G SET paths", "cond3:006:G M2 edges"], ["cond3:006:G M5"]),
    "NC14": ("006", f"CREATE VIEW public.nc14 AS SELECT * FROM {AS}; GRANT INSERT ON public.nc14 TO {G}",
             ["cond3:006:G M5 table privilege nc14 source direct", f"cond3:006:L M5 table privilege nc14 source member:{G}"],
             []),
    "NC18": ("007", "GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA dpt_guard TO PUBLIC", ["cond5:007:", PROV],
             ["cond1:", "cond3:"]),
    "NC19": ("008", "GRANT EXECUTE ON FUNCTION dpt_guard.serialize_write() TO PUBLIC", ["cond5:008:", PROV],
             ["cond1:", "cond3:", "cond5:007"]),
    "NC20": ("009", f"GRANT EXECUTE ON FUNCTION dpt_guard.is_curator() TO {G}",
             ["cond5:009:G extra final routine dpt_guard.is_curator()", PROV], ["cond5:009:G missing"]),
    "NC20b": ("009", f"REVOKE EXECUTE ON FUNCTION dpt_guard.principal_id() FROM {G}",
              ["cond5:009:G missing required routine dpt_guard.principal_id()", PROV], ["cond5:009:G extra"]),
    "NC21": ("005", "REVOKE SELECT ON pg_catalog.pg_settings FROM PUBLIC",
             ["cond3(b):005:probe system access vs fixture", "cond3(b):006:G system access vs fixture"], []),
    "NC22": ("005", "GRANT REFERENCES (oid) ON pg_catalog.pg_namespace TO PUBLIC",
             ["cond3(b):005:probe system access vs fixture", "cond3(b):006:G system access vs fixture"], []),
    "NC22b": ("005", "GRANT UPDATE (rolname) ON pg_catalog.pg_authid TO PUBLIC",
              ["cond3(b):005:probe system access vs fixture", "cond3(b):006:G system access vs fixture"], []),
}


@requires_db
@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class M6PX_NegativeControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.login = unique_login()
        cls.cl.provision(cls.login)
        cls.roles = {"probe": PROBE, "G": G, "L": cls.login}
        cls.loaded = m6px.load_migrations(MIGRATIONS)
        cls.enterClassContext(m6px.only_member(cls.cl.admin, cls.login))
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(PROBE)))
        cls.addClassCleanup(cls._drop_role, PROBE)
        with cls.cl.admin(APP_DB) as c:
            cls.clean_009 = m6px.measure_prefix(c, "009", cls.roles)
        cls.clean = cls._run("clean", None, None)

    @classmethod
    def tearDownClass(cls):
        evidence("m6px_controls.json", OBS)

    @classmethod
    def _drop_role(cls, name):
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("DROP ROLE IF EXISTS {}").format(sql.Identifier(name)))

    @classmethod
    def _run(cls, nid, after, mutation) -> dict:
        """One scratch database: 001..008 with the mutation after `after`, then 009 where the control needs it."""
        loaded = dict(cls.loaded)
        if nid in ("NC08", "NC08b"):
            loaded[F003] += b"\n-- nc08\n"
        if nid == "NC08c":
            assert loaded[F009].count(GRANT_009) == 1
            loaded[F009] = loaded[F009].replace(GRANT_009, GRANT_009.replace(b"principal_id()", b"is_curator()"))
        records, custody_failures = m6px.custody(loaded)
        rec = {"custody_failures": custody_failures, "condition2_failures": m6px.condition2(loaded)[1],
               "login": cls.login, "prefix": {}}
        name, applied = "dpt_u03_m6px_" + nid.lower(), []
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(name)))
        try:
            with cls.cl.admin(name) as c:
                c.execute("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations (name text PRIMARY KEY, "
                          "sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now())")
                for r in records[:8]:
                    pfx = r["file"][:3]
                    with c.transaction():
                        c.execute(loaded[r["file"]].decode("utf-8"))
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (r["file"], r["loaded_sha256"]))
                    if pfx == after:
                        c.execute(mutation)
                        applied.append(pfx)
                    rec["prefix"][pfx] = m6px.measure_prefix(c, pfx, cls.roles)
                rec["custody_failures"] = custody_failures + m6px.ledger_failures(c, records[:8], "scratch")
                rec["prefix"]["009"] = cls.clean_009
                if after == "009":
                    text = loaded[F009].decode("utf-8")
                    grants = text[text.index("GRANT USAGE ON SCHEMA dpt_guard"):]
                    assert grants.count("GRANT ") == 2
                    c.execute(grants)
                    if mutation:
                        c.execute(mutation)
                    applied.append("009")
                    rec["prefix"]["009"] = m6px.measure_prefix(c, "009", cls.roles)
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute(sql.SQL("DROP DATABASE {} WITH (FORCE)").format(sql.Identifier(name)))
            cls._drop_role(MEMBER)
        if after == "report":                                 # NC-M6PX-7: comparator level, after the measurement
            for label in m6px.LABELS:
                del rec["prefix"]["005"][label]["raw_report"]
            applied.append("report")
        if after == "custody":
            applied.append("custody")
        out = m6px.evaluate(rec)
        out["applied"] = applied
        return out

    def test_clean_measurement_passes_in_the_same_run(self):
        OBS["clean"] = self.clean
        self.assertEqual(self.clean["failures"], [])
        self.assertEqual(self.clean["status_005_006"], m6px.PASS)

    def test_every_measured_control_fails_for_its_named_reason(self):
        self.assertEqual(len(NC), 26)
        OBS["controls"] = {}
        for nid, (after, mutation, required, forbidden) in NC.items():
            with self.subTest(nid):
                out = self._run(nid, after, mutation)
                got = out["failures"]
                OBS["controls"][nid] = dict(out, required=required, forbidden=forbidden)
                self.assertEqual(out["applied"], [after])
                self.assertNotEqual(out["status_005_006"], m6px.PASS)
                self.assertEqual([x for x in required if not any(f.startswith(x) for f in got)], [], got)
                self.assertEqual([f for f in got if any(f.startswith(x) for x in forbidden)], [])


if __name__ == "__main__":
    unittest.main()
