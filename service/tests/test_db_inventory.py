"""U03-T46 mechanism (S2 direction D5) and U03-T11 rows M8 and M10.

T46: the complete inventory of every routine, type and language usable by the application LOGIN L after
migrations 001 to 009, each with the provenance of the privilege (default PUBLIC ACL, explicit PUBLIC grant,
the group G, L itself, ownership), bound to its inputs (database server version, database image reference,
migration names and SHA-256). The deterministic comparison compares the live inventory with the committed
CANDIDATE (`tests/allowlists/t46_candidate.json`) exactly: any addition, removal or provenance change fails.
The candidate is NOT a reviewed allowlist: T46 is NOT passed and C-PUBLIC-H stays BLOCKED until an
independent reviewer accepts it. A negative control proves that an added grant is detected."""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import threading
import time
import unittest

import psycopg

from service.tests.support.dbharness import GROUP, Cluster, evidence, requires_db, unique_login

CANDIDATE = pathlib.Path(__file__).resolve().parent / "allowlists" / "t46_candidate.json"

# Provenance of one ACL: NULL means the built-in default (EXECUTE / USAGE to PUBLIC, plus the owner).
_PROV = """
  ARRAY(SELECT DISTINCT x FROM (
      SELECT CASE WHEN {acl} IS NULL THEN 'PUBLIC(default)' END AS x
      UNION ALL SELECT CASE WHEN {owner} = l.oid THEN 'owner:L' WHEN {owner} = g.oid THEN 'owner:GROUP' END
      UNION ALL SELECT CASE WHEN a.grantee = 0 THEN 'PUBLIC'
                            WHEN a.grantee = l.oid THEN 'L'
                            WHEN a.grantee = g.oid THEN 'GROUP'
                            WHEN pg_has_role(l.oid, a.grantee, 'MEMBER') THEN 'member:' || a.grantee::regrole::text
                            END
        FROM aclexplode({acl}) a WHERE a.privilege_type = '{priv}') s WHERE x IS NOT NULL ORDER BY x)"""

INVENTORY_SQL = {
    "routines": f"""
        SELECT p.oid::regprocedure::text, p.prokind::text, lg.lanname::text, p.prosecdef,
               {_PROV.format(acl='p.proacl', owner='p.proowner', priv='EXECUTE')}
          FROM pg_proc p JOIN pg_language lg ON lg.oid = p.prolang,
               (SELECT oid FROM pg_roles WHERE rolname = %(L)s) l, (SELECT oid FROM pg_roles WHERE rolname = %(G)s) g
         WHERE has_function_privilege(l.oid, p.oid, 'EXECUTE') ORDER BY 1""",
    "types": f"""
        SELECT t.oid::regtype::text, t.typtype::text,
               {_PROV.format(acl='t.typacl', owner='t.typowner', priv='USAGE')}
          FROM pg_type t, (SELECT oid FROM pg_roles WHERE rolname = %(L)s) l,
               (SELECT oid FROM pg_roles WHERE rolname = %(G)s) g
         WHERE has_type_privilege(l.oid, t.oid, 'USAGE') ORDER BY 1""",
    "languages": f"""
        SELECT lg.lanname::text, lg.lanpltrusted,
               {_PROV.format(acl='lg.lanacl', owner='lg.lanowner', priv='USAGE')}
          FROM pg_language lg, (SELECT oid FROM pg_roles WHERE rolname = %(L)s) l,
               (SELECT oid FROM pg_roles WHERE rolname = %(G)s) g
         WHERE has_language_privilege(l.oid, lg.oid, 'USAGE') ORDER BY 1""",
}


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def inventory(conn, login: str) -> dict:
    p = {"L": login, "G": GROUP}
    return {k: [list(r) for r in conn.execute(q, p).fetchall()] for k, q in INVENTORY_SQL.items()}


def binding(conn) -> dict:
    return {"server_version_num": int(conn.execute("SHOW server_version_num").fetchone()[0]),
            "server_version": conn.execute("SHOW server_version").fetchone()[0],
            "database_image": os.environ.get("DPT_DB_IMAGE", "NOT PROVIDED"),
            "migrations": [list(r) for r in conn.execute(
                "SELECT name, sha256 FROM dpt_ops.schema_migrations ORDER BY name").fetchall()]}


def candidate_document(inv: dict, bind: dict) -> dict:
    sources: dict = {}
    for row in inv["routines"]:
        for s in row[4]:
            sources[s] = sources.get(s, 0) + 1
    return {"schema": "dpt.t46.candidate.v1",
            "status": "CANDIDATE - pending independent review; NOT an accepted allowlist; U03-T46 NOT PASSED",
            "binding": bind, "content_sha256": hashlib.sha256(canonical(inv).encode()).hexdigest(),
            "counts": {k: len(v) for k, v in inv.items()}, "routine_provenance_counts": sources, "content": inv}


@requires_db
class T46_Inventory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.secret, cls.oid, _ = cls.cl.provision(cls.L)
        with cls.cl.admin() as c:
            cls.inv = inventory(c, cls.L)
            cls.bind = binding(c)
        cls.doc = candidate_document(cls.inv, cls.bind)
        evidence("t46_candidate_generated.json", cls.doc)

    def test_inventory_is_deterministic_and_login_independent(self):
        other = unique_login()
        self.cl.provision(other)
        with self.cl.admin() as c:
            again = inventory(c, other)
        self.assertEqual(canonical(again), canonical(self.inv))
        self.assertEqual({s for r in self.inv["routines"] for s in r[4]} - {"PUBLIC(default)", "PUBLIC", "GROUP"}, set())
        self.assertEqual([r[0] for r in self.inv["routines"] if "GROUP" in r[4]], ["dpt_guard.principal_id()"])

    def test_deterministic_comparison_with_committed_candidate(self):
        if not CANDIDATE.exists():
            self.fail("no committed candidate: copy the generated evidence into tests/allowlists/ for review")
        committed = json.loads(CANDIDATE.read_text("utf-8"))
        self.assertEqual(committed["binding"]["server_version_num"], self.bind["server_version_num"])
        if committed["binding"]["migrations"] != self.bind["migrations"]:
            # S4: the S3 candidate is preserved unchanged but is bound to the superseded 009 (review R1 changed
            # 009). Its binding no longer matches, so it cannot be compared; the successor comparator is
            # test_db_t46_s4. Only the 009 row may differ; anything else is a failure.
            old, new = dict(committed["binding"]["migrations"]), dict(self.bind["migrations"])
            changed = sorted(k for k in set(old) | set(new) if old.get(k) != new.get(k))
            evidence("t46_comparison.json", {"candidate_sha256": committed["content_sha256"],
                                             "binding_superseded": changed})
            self.assertEqual([k[:3] for k in changed], ["009"])
            self.skipTest("S3 candidate bound to the superseded 009; compared by the S4 successor (test_db_t46_s4)")
        self.assertEqual(committed["binding"]["migrations"], self.bind["migrations"])
        if self.bind["database_image"] != "NOT PROVIDED":
            self.assertEqual(committed["binding"]["database_image"], self.bind["database_image"])
        self.assertEqual(committed["content_sha256"], hashlib.sha256(canonical(committed["content"]).encode()).hexdigest())
        live, ref = self.inv, committed["content"]
        rows = lambda inv, k: {canonical(r) for r in inv[k]}  # noqa: E731
        diff = {k: {"added": sorted(rows(live, k) - rows(ref, k)), "removed": sorted(rows(ref, k) - rows(live, k))}
                for k in live}
        evidence("t46_comparison.json", {"candidate_sha256": committed["content_sha256"],
                                         "live_sha256": self.doc["content_sha256"], "diff": diff})
        self.assertEqual(self.doc["content_sha256"], committed["content_sha256"], diff)

    def test_negative_control_added_grant_is_detected(self):
        with self.cl.admin() as c:
            target = c.execute("SELECT p.oid::regprocedure::text FROM pg_proc p"
                               " WHERE NOT has_function_privilege(%s, p.oid, 'EXECUTE')"
                               " ORDER BY p.oid LIMIT 1", (self.L,)).fetchone()[0]
            with c.transaction(force_rollback=True):
                c.execute(f"GRANT EXECUTE ON FUNCTION {target} TO {GROUP}")
                mutated = inventory(c, self.L)
        self.assertNotEqual(canonical(mutated), canonical(self.inv))
        added = [r for r in mutated["routines"] if r[0] == target]
        self.assertEqual(added[0][4], ["GROUP"])
        with self.cl.admin() as c:                                       # rolled back: unchanged again
            self.assertEqual(canonical(inventory(c, self.L)), canonical(self.inv))
        evidence("t46_negative_control.json", {"granted_then_rolled_back": target, "detected": True})


@requires_db
class T11_M8_M10(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.secret, _, _ = cls.cl.provision(cls.L)

    def test_M8_types_and_languages(self):
        with self.cl.admin() as c:
            inv = inventory(c, self.L)
        langs = {r[0]: (r[1], r[2]) for r in inv["languages"]}
        self.assertEqual({k for k, (trusted, _) in langs.items() if trusted}, {"plpgsql", "sql"})
        for name, (_, prov) in langs.items():
            self.assertEqual(prov, ["PUBLIC(default)"], name)           # defaults only, no explicit grant
        self.assertEqual({s for r in inv["types"] for s in r[2]} - {"PUBLIC(default)", "PUBLIC"}, set())
        evidence("t11_m8.json", {"languages": inv["languages"], "type_count": len(inv["types"]),
                                 "type_provenance": sorted({s for r in inv["types"] for s in r[2]})})

    def test_M10_catalogs_authid_and_activity(self):
        res = {}
        with self.cl.connect_as(self.L, self.secret) as c:
            res["pg_roles_readable"] = c.execute("SELECT count(*) > 0 FROM pg_roles").fetchone()[0]
            res["prosrc_readable"] = c.execute("SELECT count(*) > 0 FROM pg_proc WHERE prosrc IS NOT NULL").fetchone()[0]
            res["pg_policy_readable"] = c.execute("SELECT count(*) >= 0 FROM pg_policy").fetchone()[0]
            res["role_settings_readable"] = c.execute("SELECT count(*) >= 0 FROM pg_db_role_setting").fetchone()[0]
            try:
                c.execute("SELECT rolpassword FROM pg_authid LIMIT 1")
                res["pg_authid"] = "readable"
            except psycopg.errors.InsufficientPrivilege:
                res["pg_authid"] = "refused 42501"
            marker = "dpt_m10_marker_" + hashlib.sha256(os.urandom(8)).hexdigest()[:12]
            ready = threading.Event()

            def other_role_query():
                with self.cl.admin() as a:
                    ready.set()
                    a.execute(f"SELECT pg_sleep(3) /* {marker} */")
            t = threading.Thread(target=other_role_query)
            t.start()
            ready.wait(10)
            seen = None
            for _ in range(40):
                # state, query and backend_type of another role's backend are hidden from L: filter on usename only
                rows = c.execute("SELECT usename::text, query FROM pg_stat_activity WHERE usename = 'postgres'"
                                 " AND pid <> pg_backend_pid()").fetchall()
                if rows:
                    seen = rows
                    if any(r[1] == "<insufficient privilege>" for r in rows):
                        break
                time.sleep(0.05)
            t.join()
            res["other_role_query_text"] = sorted({r[1] for r in (seen or [])})
            res["marker_visible"] = any(marker in (r[1] or "") for r in (seen or []))
        evidence("t11_m10.json", res)
        self.assertTrue(res["pg_roles_readable"] and res["prosrc_readable"])
        self.assertEqual(res["pg_authid"], "refused 42501")
        self.assertFalse(res["marker_visible"])
        self.assertIn("<insufficient privilege>", res["other_role_query_text"])


if __name__ == "__main__":
    unittest.main()
