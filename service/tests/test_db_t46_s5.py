"""U03-T46 (S5; S4 focused delta review, T46 section): comparison of the LOGIN's effective surface with an
INDEPENDENTLY DEFINED expected surface (`allowlists/t46_expected_surface_s5.json`). That file is written from the
contract (U03 r7 §7.6) and the upstream PostgreSQL REL_16_16 catalog sources (named with their SHA-256): built-in
routines and types are usable through the PUBLIC default except the routines whose EXECUTE upstream revokes from
PUBLIC. It is not derived from an observed inventory.

T46 is NOT passed here and C-PUBLIC-H stays BLOCKED: the expected surface and the bound S4 candidate (canonical
inventory 153d8c73…, preserved unchanged) both await the independent review and the Owner's review of the
effective privilege/provenance set. What this test adds: (1) every observed routine, type and language and every
capability is explained by the expected surface, and every expected entry is observed (both directions);
(2) negative controls show the comparator detects a missing, an extra and an altered entry; (3) the bound S4
candidate file is unchanged.

Scope (stated): the run database with all migrations applied; L and G are cluster-level roles (provisioning and
migration 009), so the DB-local prefix inventories of test_db_t46_s4 hold the roles fixed and are not a
fresh-cluster delta. The database image identity in the test container is a harness input; its binding to the
launched server is the launcher evidence the S5 host wrapper records outside the container (db_launch.json)."""
from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import unittest

from service.tests.support.dbharness import GROUP, Cluster, evidence, requires_db, unique_login
from service.tests.test_db_t46_s4 import S4_CANDIDATE, capabilities, qualified_inventory, sha

HERE = pathlib.Path(__file__).resolve().parent / "allowlists"
EXPECTED = HERE / "t46_expected_surface_s5.json"
S4_FILE_SHA256 = "7a8b16c6c1692e56ff536f8af30b6d076e02ecedd4ecfae8bff24b242ba5dd30"
S4_CONTENT_SHA256 = "153d8c734ec29269121a03aa2b1e055e2001c7caf7578692bc306f2e7c1576f2"
BUILTIN = ("pg_catalog", "information_schema")

CATALOG_ROUTINES = """
SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(p.proname) || '('
         || pg_catalog.pg_get_function_identity_arguments(p.oid) || ')'
  FROM pg_catalog.pg_proc p JOIN pg_catalog.pg_namespace n ON n.oid = p.pronamespace
 WHERE n.nspname IN ('pg_catalog', 'information_schema')"""
CATALOG_TYPES = """
SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(t.typname)
  FROM pg_catalog.pg_type t JOIN pg_catalog.pg_namespace n ON n.oid = t.typnamespace
 WHERE n.nspname IN ('pg_catalog', 'information_schema')"""
RESOLVE = """
SELECT pg_catalog.quote_ident(n.nspname) || '.' || pg_catalog.quote_ident(p.proname) || '('
         || pg_catalog.pg_get_function_identity_arguments(p.oid) || ')'
  FROM pg_catalog.pg_proc p JOIN pg_catalog.pg_namespace n ON n.oid = p.pronamespace
 WHERE p.oid = pg_catalog.to_regprocedure(%s)"""


def expected_sets(conn, exp: dict) -> dict:
    """The expected surface, made concrete on this server: catalog enumeration (not privilege functions) of the
    built-in schemas, minus the upstream REVOKE list resolved to identities."""
    with conn.transaction():
        conn.execute("SET LOCAL search_path = ''")
        all_routines = {r[0] for r in conn.execute(CATALOG_ROUTINES)}
        all_types = {r[0] for r in conn.execute(CATALOG_TYPES)}
        revoked, unresolved = set(), []
        for item in exp["builtin"]["revoked_from_public"]:
            row = conn.execute(RESOLVE, ("pg_catalog." + item["signature"],)).fetchone()
            if row is None:
                unresolved.append(item["signature"])
            else:
                revoked.add(row[0])
    return {"routines": (all_routines - revoked) | set(exp["project"]["reachable_routines"]),
            "types": all_types | set(exp["project"]["reachable_types"]),
            "revoked": revoked, "unresolved": unresolved}


def compare(exp: dict, concrete: dict, inv: dict, caps: dict) -> dict:
    """Both directions. Only REACHABLE entries count (EXECUTE/USAGE together with USAGE on the schema); the
    unreachable project remainder is reported separately."""
    obs_r = {r[0] for r in inv["routines"] if r[5]}
    obs_t = {r[0] for r in inv["types"] if r[3]}
    d = {"routines_unexpected": sorted(obs_r - concrete["routines"]),
         "routines_missing": sorted(concrete["routines"] - obs_r),
         "types_unexpected": sorted(obs_t - concrete["types"]),
         "types_missing": sorted(concrete["types"] - obs_t)}
    prov_bad = []
    for ident, nsp, _k, _l, secdef, usage, src in inv["routines"]:
        if not usage:
            continue
        want = exp["project"]["principal_id_provenance"] if nsp not in BUILTIN else exp["builtin"]["provenance"]
        if src != want:
            prov_bad.append([ident, src])
        if secdef and ident not in exp["project"]["reachable_security_definer"]:
            prov_bad.append([ident, "security definer"])
    for ident, nsp, _t, usage, src in inv["types"]:
        if usage and src != exp["builtin"]["provenance"]:
            prov_bad.append([ident, src])
    d["provenance_unexpected"] = prov_bad
    langs = {r[0]: (r[1], r[2]) for r in inv["languages"]}
    d["languages"] = [] if (sorted(langs) == exp["languages"]["usable"]
                            and sorted(k for k, v in langs.items() if v[0]) == exp["languages"]["trusted"]
                            and all(v[1] == exp["languages"]["provenance"] for v in langs.values())) else [sorted(langs)]
    want_caps = exp["capabilities"]
    d["capabilities"] = sorted(k for k in want_caps
                               if (sorted(caps[k]) if isinstance(caps[k], list) else caps[k]) != want_caps[k])
    d["unresolved_upstream"] = concrete["unresolved"]
    return {k: v for k, v in d.items() if v}


@requires_db
class T46_ExpectedSurface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.cl.provision(cls.L)
        cls.exp = json.loads(EXPECTED.read_text("utf-8"))
        with cls.cl.admin() as c:
            cls.inv = qualified_inventory(c, cls.L)
            cls.caps = capabilities(c, cls.L)
            cls.concrete = expected_sets(c, cls.exp)
            cls.version = c.execute("SHOW server_version_num").fetchone()[0]
        cls.result = compare(cls.exp, cls.concrete, cls.inv, cls.caps)
        cls.rec = {"expected_file_sha256": hashlib.sha256(EXPECTED.read_bytes()).hexdigest(),
                   "server_version_num": cls.version, "observed_content_sha256": sha(cls.inv),
                   "expected_counts": {"routines": len(cls.concrete["routines"]), "types": len(cls.concrete["types"]),
                                       "revoked_resolved": len(cls.concrete["revoked"])},
                   "observed_reachable_counts": {"routines": sum(1 for r in cls.inv["routines"] if r[5]),
                                                 "types": sum(1 for r in cls.inv["types"] if r[3])},
                   "unreachable_project_remainder": {
                       "routines": sum(1 for r in cls.inv["routines"] if not r[5]),
                       "types": sum(1 for r in cls.inv["types"] if not r[3])},
                   "differences": cls.result, "controls": {}}

    @classmethod
    def tearDownClass(cls):
        evidence("s5_t46_expected_surface.json", getattr(cls, "rec", {}))

    def test_expected_file_is_independent_and_bound_to_its_sources(self):
        self.assertEqual(self.exp["server"], {"major": 16, "minor": 16, "upstream_tag": "REL_16_16"})
        self.assertEqual(self.version, "160016")
        self.assertIn("NOT an accepted allowlist", self.exp["status"])
        self.assertIn("C-PUBLIC-H BLOCKED", self.exp["status"])
        self.assertEqual(len(self.exp["builtin"]["revoked_from_public"]), 62)
        self.assertEqual(self.concrete["unresolved"], [])

    def test_observed_surface_equals_expected_surface(self):
        self.assertEqual(self.result, {})

    def test_bound_s4_candidate_preserved(self):
        raw = S4_CANDIDATE.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), S4_FILE_SHA256)
        self.assertEqual(json.loads(raw)["content_sha256"], S4_CONTENT_SHA256)

    def test_negative_controls(self):
        controls = {}
        # (a) the expected surface loses one revoked routine: the comparator reports it as missing from L's set
        e = copy.deepcopy(self.exp)
        dropped = e["builtin"]["revoked_from_public"].pop(0)
        with self.cl.admin() as c:
            controls["revoke_entry_dropped"] = sorted(compare(e, expected_sets(c, e), self.inv, self.caps))
        # (b) an extra reachable project routine in the observation
        inv = copy.deepcopy(self.inv)
        inv["routines"].append(["dpt_guard.extra()", "dpt_guard", "f", "sql", False, True, ["PUBLIC(default)"]])
        controls["extra_project_routine"] = sorted(compare(self.exp, self.concrete, inv, self.caps))
        # (c) altered provenance of principal_id()
        inv = copy.deepcopy(self.inv)
        for r in inv["routines"]:
            if r[0] == "dpt_guard.principal_id()":
                r[6] = ["PUBLIC(explicit)"]
        controls["altered_provenance"] = sorted(compare(self.exp, self.concrete, inv, self.caps))
        # (d) an unexpected capability (schema USAGE on dpt)
        caps = copy.deepcopy(self.caps)
        caps["usage_schemas"] = caps["usage_schemas"] + ["dpt"]
        controls["unexpected_capability"] = sorted(compare(self.exp, self.concrete, self.inv, caps))
        # (e) an unresolvable upstream signature
        e = copy.deepcopy(self.exp)
        e["builtin"]["revoked_from_public"].append({"signature": "pg_no_such_function(text)", "source": "control"})
        with self.cl.admin() as c:
            controls["unresolvable_signature"] = sorted(compare(e, expected_sets(c, e), self.inv, self.caps))
        type(self).rec["controls"] = {"dropped": dropped["signature"], **controls}
        self.assertEqual(controls["revoke_entry_dropped"], ["routines_missing"])
        self.assertEqual(controls["extra_project_routine"], ["provenance_unexpected", "routines_unexpected"])
        self.assertEqual(controls["altered_provenance"], ["provenance_unexpected"])
        self.assertEqual(controls["unexpected_capability"], ["capabilities"])
        self.assertEqual(controls["unresolvable_signature"], ["unresolved_upstream"])


if __name__ == "__main__":
    unittest.main()
