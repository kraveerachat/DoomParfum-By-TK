"""U03-T46 successor comparator (IMP-APP-01 S4, independent review R5). CANDIDATE mechanism only: T46 is NOT
passed, the successor candidate is NOT a reviewed allowlist, and C-PUBLIC-H stays BLOCKED whatever a future
disposable allowlist decision says. The S3 candidate (`allowlists/t46_candidate.json`) is preserved unchanged
and is verified here by its hashes; the successor (`allowlists/t46_candidate_s4.json`) is separately bound.

What the successor adds (review R5):
* mandatory binding: the database image reference (the compose-pinned digest, passed to the test container
  as DPT_DB_IMAGE; absence FAILS), the full `version()` string, server_version_num, every migration name and
  SHA-256 as recorded by the runner;
* qualified identities: every routine is `schema.name(identity arguments)` and every type `schema.typname`,
  built explicitly (pg_catalog is always implicitly searched, so regprocedure/regtype output would leave
  built-ins unqualified); argument types are rendered with an empty search_path;
* provenance and effective privilege: each usable routine, type and language carries the sources that grant it
  (built-in default ACL, explicit PUBLIC, the LOGIN, the group, a role the LOGIN is a member of, ownership),
  and every effective privilege must be explained by at least one source;
* classification of the PUBLIC remainder against U03 r7 §7.6 (M6, M7, M8): namespace access (USAGE on the
  routine's schema) decides reachability; project routines reachable by the LOGIN must be exactly
  {dpt_guard.principal_id()} (M6), reachable SECURITY DEFINER routines likewise (M7), trusted languages
  {plpgsql, sql} by default only (M8); built-in catalog routines and types are classified, not accepted;
* denied capabilities, asserted and recorded (database CREATE, schema CREATE and USAGE, table and sequence
  privileges, predefined-role memberships) and the PUBLIC-default capabilities that remain (TEMPORARY, CONNECT);
* migration-prefix inventories: the LOGIN's inventory after each prefix 001..008 (a disposable scratch database
  of this run, removed afterwards) and after 001..009 (the run database), with the exact 008 → 009 delta;
* negative controls: a missing entry, an altered provenance, an unexpected privilege (namespace), an
  unexplained entry and every tampered binding field are each detected.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import pathlib
import unittest

from psycopg import sql

from service.tests.support.dbharness import GROUP, MIGRATIONS, Cluster, evidence, requires_db, unique_login

HERE = pathlib.Path(__file__).resolve().parent / "allowlists"
S3_CANDIDATE = HERE / "t46_candidate.json"
S3_FILE_SHA256 = "6c8757337d5f5b0f37ca2ea19250612af3be009e680073fe328b4a0130c5ef31"
S3_CONTENT_SHA256 = "9e902bade94cb0c49cd85432e11b02a3971fd06c80bf7dc415e37f84c3c1d73b"
S4_CANDIDATE = HERE / "t46_candidate_s4.json"
SCRATCH_DB = "dpt_u03_t46s4"
PROJECT_SCHEMAS = ("dpt", "dpt_public", "dpt_ops", "dpt_guard", "public")

_SRC = """
  ARRAY(SELECT DISTINCT x FROM (
      SELECT CASE WHEN {acl} IS NULL THEN 'PUBLIC(default)' END AS x
      UNION ALL SELECT CASE WHEN {owner} = l.oid THEN 'owner:L' WHEN {owner} = g.oid THEN 'owner:GROUP' END
      UNION ALL SELECT CASE WHEN a.grantee = 0 THEN 'PUBLIC(explicit)'
                            WHEN a.grantee = l.oid THEN 'L'
                            WHEN a.grantee = g.oid THEN 'GROUP'
                            WHEN pg_catalog.pg_has_role(l.oid, a.grantee, 'USAGE')
                                 THEN 'member:' || a.grantee::pg_catalog.regrole::text END
        FROM pg_catalog.aclexplode({acl}) a WHERE a.privilege_type = '{priv}') s WHERE x IS NOT NULL ORDER BY x)"""
_ROLES = ("(SELECT oid FROM pg_catalog.pg_roles WHERE rolname = %(L)s) l,"
          " (SELECT oid FROM pg_catalog.pg_roles WHERE rolname = %(G)s) g")
QUALIFIED_SQL = {
    "routines": f"""
        SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(p.proname) || '('
                 || pg_catalog.pg_get_function_identity_arguments(p.oid) || ')', n.nspname::text, p.prokind::text, lg.lanname::text, p.prosecdef,
               pg_catalog.has_schema_privilege(l.oid, n.oid, 'USAGE'),
               {_SRC.format(acl='p.proacl', owner='p.proowner', priv='EXECUTE')}
          FROM pg_catalog.pg_proc p JOIN pg_catalog.pg_namespace n ON n.oid = p.pronamespace
          JOIN pg_catalog.pg_language lg ON lg.oid = p.prolang, {_ROLES}
         WHERE pg_catalog.has_function_privilege(l.oid, p.oid, 'EXECUTE') ORDER BY 1""",
    "types": f"""
        SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(t.typname), n.nspname::text,
               t.typtype::text,
               pg_catalog.has_schema_privilege(l.oid, n.oid, 'USAGE'),
               {_SRC.format(acl='t.typacl', owner='t.typowner', priv='USAGE')}
          FROM pg_catalog.pg_type t JOIN pg_catalog.pg_namespace n ON n.oid = t.typnamespace, {_ROLES}
         WHERE pg_catalog.has_type_privilege(l.oid, t.oid, 'USAGE') ORDER BY 1""",
    "languages": f"""
        SELECT lg.lanname::text, lg.lanpltrusted,
               {_SRC.format(acl='lg.lanacl', owner='lg.lanowner', priv='USAGE')}
          FROM pg_catalog.pg_language lg, {_ROLES}
         WHERE pg_catalog.has_language_privilege(l.oid, lg.oid, 'USAGE') ORDER BY 1""",
}
CAPABILITIES_SQL = """
SELECT pg_catalog.has_database_privilege(%(L)s, pg_catalog.current_database(), 'CONNECT'),
       pg_catalog.has_database_privilege(%(L)s, pg_catalog.current_database(), 'TEMPORARY'),
       pg_catalog.has_database_privilege(%(L)s, pg_catalog.current_database(), 'CREATE'),
       (SELECT coalesce(array_agg(n.nspname::text ORDER BY 1), '{}') FROM pg_catalog.pg_namespace n
         WHERE n.nspname NOT LIKE 'pg\\_temp\\_%%' AND n.nspname NOT LIKE 'pg\\_toast\\_temp\\_%%'
           AND pg_catalog.has_schema_privilege(%(L)s, n.oid, 'CREATE')),
       (SELECT coalesce(array_agg(n.nspname::text ORDER BY 1), '{}') FROM pg_catalog.pg_namespace n
         WHERE pg_catalog.has_schema_privilege(%(L)s, n.oid, 'USAGE')),
       (SELECT count(*) FROM pg_catalog.pg_class c JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
         WHERE n.nspname NOT IN ('pg_catalog', 'information_schema') AND n.nspname NOT LIKE 'pg\\_%%'
           AND c.relkind IN ('r', 'p', 'v', 'm', 'f', 'S')
           AND CASE WHEN c.relkind = 'S' THEN pg_catalog.has_sequence_privilege(%(L)s, c.oid, 'USAGE, SELECT, UPDATE')
                    ELSE pg_catalog.has_table_privilege(%(L)s, c.oid, 'SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER')
                         OR pg_catalog.has_any_column_privilege(%(L)s, c.oid, 'SELECT, INSERT, UPDATE, REFERENCES') END),
       (SELECT coalesce(array_agg(r.rolname::text ORDER BY 1), '{}') FROM pg_catalog.pg_roles r
         WHERE r.rolname <> %(L)s AND pg_catalog.pg_has_role(%(L)s, r.oid, 'MEMBER'))"""


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def sha(obj) -> str:
    return hashlib.sha256(canonical(obj).encode()).hexdigest()


def qualified_inventory(conn, login: str) -> dict:
    p = {"L": login, "G": GROUP}
    with conn.transaction():
        conn.execute("SET LOCAL search_path = ''")
        return {k: [list(r) for r in conn.execute(q, p).fetchall()] for k, q in QUALIFIED_SQL.items()}


def capabilities(conn, login: str) -> dict:
    connect, temp, create_db, create_ns, usage_ns, rel_privs, memberships = conn.execute(
        CAPABILITIES_SQL, {"L": login}).fetchone()
    return {"connect": connect, "temporary": temp, "create_database": create_db, "create_schemas": list(create_ns),
            "usage_schemas": list(usage_ns), "relation_privileges": rel_privs, "member_of": list(memberships)}


def classify(inv: dict, caps: dict) -> dict:
    """Classification against U03 r7 §7.6. Returns {"classes": counts, "failures": [...]} (empty = consistent
    with M6, M7, M8 and the denied set; NOT an acceptance)."""
    failures, classes = [], {}

    def put(cls):
        classes[cls] = classes.get(cls, 0) + 1
    for ident, nsp, kind, lang, secdef, usage, src in inv["routines"]:
        if not src:
            failures.append(f"unexplained routine {ident}")
        if nsp in ("pg_catalog", "information_schema"):
            put("routine:builtin_catalog:" + ("+".join(src) or "none"))
        elif nsp in PROJECT_SCHEMAS:
            put("routine:project:" + ("reachable" if usage else "unreachable_namespace"))
            if usage and ident != "dpt_guard.principal_id()":
                failures.append(f"M6: reachable project routine {ident}")
        else:
            put("routine:other_schema")
            failures.append(f"routine in an unexpected schema {ident}")
        if secdef and usage and ident != "dpt_guard.principal_id()":
            failures.append(f"M7: reachable SECURITY DEFINER {ident}")
    reachable_project = sorted(r[0] for r in inv["routines"] if r[1] in PROJECT_SCHEMAS and r[5])
    if reachable_project != ["dpt_guard.principal_id()"]:
        failures.append(f"M6: reachable project set {reachable_project}")
    for ident, nsp, typtype, usage, src in inv["types"]:
        if not src:
            failures.append(f"unexplained type {ident}")
        put("type:" + ("builtin_catalog" if nsp in ("pg_catalog", "information_schema") else
                       ("project:" + ("reachable" if usage else "unreachable_namespace")))
            + ":" + "+".join(src))
        if nsp not in ("pg_catalog", "information_schema") and usage and src != ["PUBLIC(default)"]:
            failures.append(f"type with a non-default grant {ident}")
    langs = {r[0]: (r[1], r[2]) for r in inv["languages"]}
    if {k for k, (trusted, _) in langs.items() if trusted} != {"plpgsql", "sql"}:
        failures.append(f"M8: trusted languages {sorted(langs)}")
    for name, (_, src) in langs.items():
        put("language:" + name + ":" + "+".join(src))
        if src != ["PUBLIC(default)"]:
            failures.append(f"M8: language {name} provenance {src}")
    if caps["create_database"] or caps["create_schemas"] or caps["relation_privileges"]:
        failures.append("denied capability present")
    if set(caps["usage_schemas"]) & {"dpt", "dpt_public", "dpt_ops"} or "dpt_guard" not in caps["usage_schemas"]:
        failures.append(f"namespace usage {caps['usage_schemas']}")
    if caps["member_of"] != [GROUP]:
        failures.append(f"memberships {caps['member_of']}")
    return {"classes": dict(sorted(classes.items())), "failures": failures}


def binding_of(conn) -> dict:
    image = os.environ.get("DPT_DB_IMAGE")
    if not image or "@sha256:" not in image:
        raise AssertionError("database image binding missing or not digest-pinned (DPT_DB_IMAGE)")
    return {"database_image": image, "server_version_full": conn.execute("SELECT version()").fetchone()[0],
            "server_version_num": int(conn.execute("SHOW server_version_num").fetchone()[0]),
            "migrations": [list(r) for r in conn.execute(
                "SELECT name, sha256 FROM dpt_ops.schema_migrations ORDER BY name").fetchall()],
            "identity_rendering": "search_path=''"}


def compare(candidate: dict, live: dict) -> list:
    """Every binding field and the content must match exactly. Returns the differing fields."""
    diffs = [k for k in ("database_image", "server_version_full", "server_version_num", "migrations",
                         "identity_rendering") if candidate["binding"].get(k) != live["binding"].get(k)]
    if candidate.get("content_sha256") != sha(candidate.get("content")):
        diffs.append("candidate_content_hash")
    for k in ("content_sha256", "prefix_sha256", "capabilities"):
        if candidate.get(k) != live.get(k):
            diffs.append(k)
    return diffs


@requires_db
class T46_Successor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.cl.provision(cls.L)
        with cls.cl.admin() as c:
            cls.bind = binding_of(c)
            cls.inv = qualified_inventory(c, cls.L)
            cls.caps = capabilities(c, cls.L)
        cls.cls = classify(cls.inv, cls.caps)
        cls.prefix = cls.prefix_inventories()
        cls.doc = {"schema": "dpt.t46.candidate.v2",
                   "status": "CANDIDATE (S4 successor) - pending independent review; NOT an accepted allowlist; "
                             "U03-T46 NOT PASSED; C-PUBLIC-H BLOCKED",
                   "predecessor": {"file": "t46_candidate.json", "file_sha256": S3_FILE_SHA256,
                                   "content_sha256": S3_CONTENT_SHA256, "state": "preserved, superseded binding"},
                   "binding": cls.bind, "content_sha256": sha(cls.inv),
                   "counts": {k: len(v) for k, v in cls.inv.items()},
                   "prefix_sha256": {k: v["inventory_sha256"] for k, v in cls.prefix.items()},
                   "prefix_delta_008_to_009": cls.delta_008_009(),
                   "capabilities": cls.caps, "classification": cls.cls["classes"],
                   "classification_failures": cls.cls["failures"], "content": cls.inv}
        evidence("t46_s4_candidate_generated.json", cls.doc)

    @classmethod
    def prefix_inventories(cls) -> dict:
        out = {}
        files = sorted(MIGRATIONS.glob("0*.sql"))
        with cls.cl.admin("postgres") as c:
            c.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(SCRATCH_DB)))
        try:
            with cls.cl.admin(SCRATCH_DB) as c:
                c.execute("CREATE SCHEMA dpt_ops; CREATE TABLE dpt_ops.schema_migrations "
                          "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")
                for path in files:
                    if path.name.startswith("009"):
                        break       # 009 creates the cluster-wide group role: its prefix is the run database
                    text = path.read_text("utf-8").replace("\r\n", "\n")
                    digest = hashlib.sha256(text.encode()).hexdigest()
                    with c.transaction():
                        c.execute("SELECT pg_advisory_xact_lock(1900101)")
                        c.execute(text)
                        c.execute("INSERT INTO dpt_ops.schema_migrations(name, sha256) VALUES (%s, %s)",
                                  (path.name, digest))
                    inv = qualified_inventory(c, cls.L)
                    out[path.name[:3]] = {"migration_sha256": digest, "inventory_sha256": sha(inv),
                                          "project_rows": [r for r in inv["routines"] if r[1] in PROJECT_SCHEMAS and r[5]],
                                          "_inv": inv}
        finally:
            with cls.cl.admin("postgres") as c:
                c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s", (SCRATCH_DB,))
                c.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(SCRATCH_DB)))
        out["009"] = {"migration_sha256": dict(cls.bind["migrations"]).get(
                          next(p.name for p in files if p.name.startswith("009"))),
                      "inventory_sha256": sha(cls.inv),
                      "project_rows": [r for r in cls.inv["routines"] if r[1] in PROJECT_SCHEMAS and r[5]],
                      "_inv": cls.inv}
        return out

    @classmethod
    def delta_008_009(cls) -> dict:
        before, after = cls.prefix["008"]["_inv"], cls.prefix["009"]["_inv"]
        rows = lambda inv, k: {canonical(r) for r in inv[k]}  # noqa: E731
        return {k: {"added": sorted(rows(after, k) - rows(before, k)), "removed": sorted(rows(before, k) - rows(after, k))}
                for k in after}

    @classmethod
    def tearDownClass(cls):
        for v in getattr(cls, "prefix", {}).values():
            v.pop("_inv", None)

    # -------------------------------------------------------------------------------------------------- tests
    def test_predecessor_preserved(self):
        data = S3_CANDIDATE.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), S3_FILE_SHA256)
        self.assertEqual(sha(json.loads(data)["content"]), S3_CONTENT_SHA256)

    def test_binding_is_mandatory_and_complete(self):
        self.assertIn("@sha256:", self.bind["database_image"])
        self.assertTrue(self.bind["server_version_full"].startswith("PostgreSQL 16.16 "))
        self.assertEqual([m[0][:3] for m in self.bind["migrations"]], [f"00{i}" for i in range(1, 10)])
        with mock_env("DPT_DB_IMAGE", None), self.cl.admin() as c:
            with self.assertRaises(AssertionError):
                binding_of(c)
        with mock_env("DPT_DB_IMAGE", "postgres:16.16-trixie"), self.cl.admin() as c:   # a tag only: refused
            with self.assertRaises(AssertionError):
                binding_of(c)

    def test_identities_are_qualified(self):
        for kind in ("routines", "types"):
            bad = [r[0] for r in self.inv[kind] if not r[0].startswith(r[1] + ".") and not r[0].startswith('"')]
            self.assertEqual(bad, [], kind)
            self.assertEqual(len({r[0] for r in self.inv[kind]}), len(self.inv[kind]), kind)   # unique identities

    def test_classification_consistent_with_M6_M7_M8(self):
        self.assertEqual(self.cls["failures"], [], self.cls)
        self.assertEqual(self.caps["member_of"], [GROUP])
        self.assertTrue(self.caps["connect"])
        evidence("t46_s4_public_remainder.json", {"classes": self.cls["classes"], "capabilities": self.caps})

    def test_prefix_inventories_and_009_delta(self):
        self.assertEqual(sorted(self.prefix), [f"00{i}" for i in range(1, 10)])
        for p, v in self.prefix.items():
            if p != "009":
                self.assertEqual(v["project_rows"], [], p)        # before 009 the LOGIN reaches no project routine
        delta = self.delta_008_009()
        added = [json.loads(x)[0] for x in delta["routines"]["added"]]
        self.assertIn("dpt_guard.principal_id()", added)
        self.assertEqual([x for x in added if x != "dpt_guard.principal_id()"], [], delta["routines"])
        self.assertEqual(delta["routines"]["removed"], [])
        self.assertEqual((delta["languages"]["added"], delta["languages"]["removed"]), ([], []))
        evidence("t46_s4_prefixes.json", {"prefix_sha256": {k: v["inventory_sha256"] for k, v in self.prefix.items()},
                                         "migration_sha256": {k: v["migration_sha256"] for k, v in self.prefix.items()},
                                         "delta_008_009": delta})

    def test_comparison_with_successor_candidate(self):
        if not S4_CANDIDATE.exists():
            self.fail("no committed successor candidate: copy t46_s4_candidate_generated.json for review")
        committed = json.loads(S4_CANDIDATE.read_text("utf-8"))
        diffs = compare(committed, self.doc)
        evidence("t46_s4_comparison.json", {"candidate_sha256": committed.get("content_sha256"),
                                            "live_sha256": self.doc["content_sha256"], "differing": diffs})
        self.assertEqual(diffs, [])

    def test_negative_controls(self):
        res = {}
        with self.cl.admin() as c:
            with c.transaction(force_rollback=True):
                c.execute(f"REVOKE EXECUTE ON FUNCTION dpt_guard.principal_id() FROM {GROUP}")
                inv = qualified_inventory(c, self.L)
                grp = [r for r in inv["routines"] if r[0] == "dpt_guard.principal_id()"]
                res["missing_entry"] = sha(inv) != sha(self.inv) and (not grp or "GROUP" not in grp[0][6])
            with c.transaction(force_rollback=True):
                c.execute(f"GRANT EXECUTE ON FUNCTION pg_catalog.lower(text) TO {GROUP}")
                inv = qualified_inventory(c, self.L)
                row = [r for r in inv["routines"] if r[0] == "pg_catalog.lower(text)"][0]
                res["altered_provenance"] = sha(inv) != sha(self.inv) and "GROUP" in row[6]
            with c.transaction(force_rollback=True):
                c.execute(f"GRANT USAGE ON SCHEMA dpt_public TO {GROUP}")
                inv = qualified_inventory(c, self.L)
                fails = classify(inv, capabilities(c, self.L))["failures"]
                res["unexpected_namespace_privilege"] = any(f.startswith("M6") or f.startswith("namespace") for f in fails)
            with c.transaction(force_rollback=True):
                c.execute(f"GRANT CREATE ON SCHEMA dpt_guard TO {GROUP}")
                res["denied_capability"] = bool(classify(qualified_inventory(c, self.L),
                                                         capabilities(c, self.L))["failures"])
        bad = copy.deepcopy(self.inv)
        bad["routines"][0][6] = []
        res["unexplained_entry"] = any(f.startswith("unexplained") for f in classify(bad, self.caps)["failures"])
        tampered = {}
        for field, value in (("database_image", "postgres:16.16-trixie@sha256:" + "0" * 64),
                             ("server_version_full", "PostgreSQL 16.17"), ("server_version_num", 160017),
                             ("migrations", self.bind["migrations"][:-1]), ("identity_rendering", "default")):
            live = copy.deepcopy(self.doc)
            live["binding"][field] = value
            tampered[field] = compare(self.doc, live) == [field]
        res["tampered_binding_detected"] = tampered
        cand = copy.deepcopy(self.doc)
        cand["content"]["routines"].pop()
        res["candidate_content_tamper"] = "candidate_content_hash" in compare(cand, self.doc)
        evidence("t46_s4_negative_controls.json", res)
        self.assertTrue(all(v is True for k, v in res.items() if k != "tampered_binding_detected"), res)
        self.assertTrue(all(tampered.values()), res)
        with self.cl.admin() as c:                                         # all rolled back
            self.assertEqual(sha(qualified_inventory(c, self.L)), sha(self.inv))


class mock_env:
    def __init__(self, name, value):
        self.name, self.value = name, value

    def __enter__(self):
        self.old = os.environ.get(self.name)
        if self.value is None:
            os.environ.pop(self.name, None)
        else:
            os.environ[self.name] = self.value

    def __exit__(self, *exc):
        if self.old is None:
            os.environ.pop(self.name, None)
        else:
            os.environ[self.name] = self.old


if __name__ == "__main__":
    unittest.main()
