"""U03-T46 S11 delta (S10 independent review finding S10-T46-01): frozen full-row enforcement. Evidence only: T46 is
NOT passed here, nothing here is an accepted allowlist, and C-PUBLIC-H stays BLOCKED.

* Independent built-in oracle: `t46_expected/t46_builtin_attrs_s11.json` (host tool
  `derive_t46_builtin_attrs_s11.py`) derives every built-in row field that S7 left without an expectation (routine
  kind, language and SECURITY DEFINER; type array attribution) from PostgreSQL REL_16_16 sources bound by SHA-256 to
  the S7 package, plus kwlist.h for identifier quoting. It reads no database and no observed inventory.
* Frozen inputs: the S9 candidate `t46_candidate_s9.json` (content SHA-256 94da9411...) is frozen and refused if
  changed. The S11 candidate `t46_candidate_s11.json` holds the expected rows of EVERY prefix (runner, 001 to 009).
  It is built only from the independent sources: built-in rows from the S11 oracle, project rows from the S10
  statement-ordered migration model, languages from the oracle. It is regenerated here and must be byte-equal
  (determinism). Its 009 content must equal the frozen S9 candidate in every field.
* Enforcement: at every prefix the observed inventory equals the frozen S11 rows as whole rows in both directions,
  over all fields (identity, schema, kind, language, SECURITY DEFINER, reachability, ACL provenance; type kind,
  schema usage, ACL provenance, attribution; languages). Observed data never redefines an expectation: the
  comparison has no observed input on the expected side.
* Negative controls: an omitted row, an added row and an altered value in every field of every section are each
  detected. A tampered oracle and a tampered frozen candidate are each refused.

Residual (stated, not closed): built-in identity TEXT is still the S7 rendering of a source key by a fresh 16.16
server; the S11 oracle binds every other field to sources.
"""
from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import unittest

from service.tests import test_db_t46_s9 as s9
from service.tests import test_db_t46_s10 as s10
from service.tests.support.dbharness import Cluster, evidence, requires_db, unique_login
from service.tests.test_db_t46_s4 import canonical, sha

HERE = pathlib.Path(__file__).resolve().parent / "allowlists"
FROZEN_S9 = HERE / "t46_candidate_s9.json"
FROZEN_S9_CONTENT_SHA256 = "94da9411e65aba4d4e2c1b476410c9ebf06abcb5ecdab9a195c5c3a73bf94e33"
ORACLE = HERE / "t46_expected" / "t46_builtin_attrs_s11.json"
CANDIDATE_S11 = HERE / "t46_candidate_s11.json"
SECTIONS = ("routines", "types", "languages")
STATUS = ("CANDIDATE (S11) - frozen expected rows for every prefix, built from the S11 source oracle and the S10 "
          "migration model only; pending independent review and Owner disposition; NOT an accepted allowlist; "
          "U03-T46 NOT PASSED; C-PUBLIC-H BLOCKED")


class Refused(Exception):
    pass


def load_frozen_s9(doc: dict | None = None) -> dict:
    doc = doc if doc is not None else json.loads(FROZEN_S9.read_text("utf-8"))
    if sha(doc["content"]) != FROZEN_S9_CONTENT_SHA256 or doc.get("content_sha256") != FROZEN_S9_CONTENT_SHA256:
        raise Refused("frozen S9 candidate changed")
    return doc


def load_oracle(fx: dict, doc: dict | None = None) -> dict:
    """The S11 built-in oracle, refused unless bound to the S7 package and its sources and internally consistent."""
    doc = doc if doc is not None else json.loads(ORACLE.read_text("utf-8"))
    b = doc["bindings"]
    if b["s7_fixture_sha256"] != hashlib.sha256(s9.S7_FIXTURE.read_bytes()).hexdigest():
        raise Refused("oracle not bound to this S7 package")
    pg = fx["membership_sources"]["postgresql_REL_16_16"]
    if any(pg.get(f) != h for f, h in b["postgresql_REL_16_16"].items()):
        raise Refused("oracle source hashes differ from the S7 bindings")
    if sha(doc["expected_builtin_rows"]) != doc["expected_builtin_rows_sha256"]:
        raise Refused("oracle rows changed")
    rows = doc["expected_builtin_rows"]
    if (sorted(r[0] for r in rows["routines"]) != sorted(r[0] for r in fx["builtin"]["routines_reachable_via_public"])
            or sorted(r[0] for r in rows["types"]) != sorted(t[0] for t in fx["builtin"]["types_usable_via_public"])):
        raise Refused("oracle membership differs from S7")
    if any(r[6] != s9.DEFAULT for r in rows["routines"]) or any(t[4] != s9.DEFAULT for t in rows["types"]):
        raise Refused("oracle ACL label differs from the S9 DEFAULT label")
    return doc


def build_candidate(fx: dict, oracle: dict) -> dict:
    """Expected rows per prefix from independent inputs only (no observed inventory is a parameter)."""
    b = oracle["expected_builtin_rows"]
    project = {}
    for p in s10.PREFIXES:
        e = s10.expected_full(fx, p)
        project[p] = {"routines": sorted(list(r) for r in e["project_routines"].values()),
                      "types": sorted(list(row) for row, _prov in e["project_types"].values())}
    rows = {"builtin": {k: sorted(b[k]) for k in ("routines", "types")}, "languages": sorted(b["languages"]),
            "project_by_prefix": project}
    return {"schema": "dpt.t46.candidate.s11.v1", "status": STATUS,
            "layout": "expected rows of prefix p = builtin + project_by_prefix[p] (routines, types) and languages; "
                      "built-in rows and languages are prefix-invariant by construction (migrations 001-009 do not "
                      "change built-in objects or their PUBLIC privileges)",
            "derived_from": {"oracle_rows_sha256": oracle["expected_builtin_rows_sha256"],
                             "s7_fixture_sha256": oracle["bindings"]["s7_fixture_sha256"],
                             "migrations_lf_sha256": fx["membership_sources"]["migrations"]},
            "rows": rows, "rows_sha256": sha(rows)}


def prefix_rows(cand: dict, p: str) -> dict:
    r = cand["rows"]
    return {"routines": sorted(r["builtin"]["routines"] + r["project_by_prefix"][p]["routines"]),
            "types": sorted(r["builtin"]["types"] + r["project_by_prefix"][p]["types"]),
            "languages": r["languages"]}


def write_candidate(path: pathlib.Path = CANDIDATE_S11) -> str:
    """Writes the S11 candidate from the independent inputs (run in the test image; no database)."""
    doc = build_candidate(s9.load_fixture(), load_oracle(s9.load_fixture()))
    path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return doc["rows_sha256"]


def load_candidate() -> dict:
    doc = json.loads(CANDIDATE_S11.read_text("utf-8"))
    if sha(doc["rows"]) != doc["rows_sha256"]:
        raise Refused("S11 candidate changed")
    return doc


def frozen_compare(expected: dict, observed: dict) -> dict:
    """Whole rows, both directions, every section and field. Keyed by identity only to report a changed row as
    one difference; duplicates count. Empty result = equal."""
    d = {}
    for k in SECTIONS:
        exp = sorted(canonical(r) for r in expected[k])
        obs = sorted(canonical(list(r)) for r in observed[k])
        missing = sorted(set(exp) - set(obs))
        extra = sorted(set(obs) - set(exp))
        if len(exp) != len(set(exp)) or len(obs) != len(set(obs)):
            d[k + "_duplicates"] = [len(exp) - len(set(exp)), len(obs) - len(set(obs))]
        ek = {json.loads(r)[0]: r for r in missing}
        ok = {json.loads(r)[0]: r for r in extra}
        changed = sorted(set(ek) & set(ok))
        if changed:
            d[k + "_changed"] = [[i, json.loads(ek[i]), json.loads(ok[i])] for i in changed]
        if set(ek) - set(ok):
            d[k + "_missing"] = sorted(set(ek) - set(ok))
        if set(ok) - set(ek):
            d[k + "_extra"] = sorted(set(ok) - set(ek))
    return d


# ---------------------------------------------------------------- static (no database)
class T46_S11_FrozenInputs_Static(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = s9.load_fixture()
        cls.frozen = load_frozen_s9()
        cls.oracle = load_oracle(cls.fx)
        cls.cand = load_candidate()

    def test_oracle_agrees_with_frozen_s9_on_every_builtin_field(self):
        c = self.frozen["content"]
        frozen_builtin = {"routines": [r for r in c["routines"] if r[1] in s9.BUILTIN],
                          "types": [t for t in c["types"] if t[1] in s9.BUILTIN], "languages": c["languages"]}
        self.assertEqual(frozen_compare(self.oracle["expected_builtin_rows"], frozen_builtin), {})

    def test_candidate_is_deterministic_from_independent_inputs(self):
        again = build_candidate(self.fx, self.oracle)
        self.assertEqual(again["rows_sha256"], self.cand["rows_sha256"])
        self.assertEqual(canonical(again["rows"]), canonical(self.cand["rows"]))
        self.assertEqual(sha(build_candidate(self.fx, self.oracle)["rows"]), again["rows_sha256"])

    def test_candidate_009_equals_frozen_s9_in_every_field(self):
        self.assertEqual(frozen_compare(prefix_rows(self.cand, "009"), self.frozen["content"]), {})

    def test_candidate_covers_every_prefix(self):
        self.assertEqual(sorted(self.cand["rows"]["project_by_prefix"]), sorted(s10.PREFIXES))
        self.assertTrue(all(r[1] in s9.BUILTIN for k in ("routines", "types") for r in self.cand["rows"]["builtin"][k]))
        self.assertTrue(all(r[1] not in s9.BUILTIN for v in self.cand["rows"]["project_by_prefix"].values()
                            for k in ("routines", "types") for r in v[k]))
        counts = {p: len(v["routines"]) for p, v in self.cand["rows"]["project_by_prefix"].items()}
        self.assertEqual([counts[p] for p in ("runner",) + s9.PREFIXES], [0, 0, 0, 0, 0, 24, 30, 0, 0, 1])

    def test_negative_controls_omitted_added_altered(self):
        base = prefix_rows(self.cand, "009")
        self.assertEqual(frozen_compare(base, base), {})
        hits = {}
        for k in SECTIONS:
            row = base[k][0]
            omitted = copy.deepcopy(base); omitted[k] = omitted[k][1:]
            added = copy.deepcopy(base); added[k] = added[k] + [[row[0] + "_s11_added"] + row[1:]]
            hits[k + ":omitted"] = frozen_compare(base, omitted)
            hits[k + ":added"] = frozen_compare(base, added)
            dup = copy.deepcopy(base); dup[k] = dup[k] + [row]
            hits[k + ":duplicated"] = frozen_compare(base, dup)
            for i in range(1, len(row)):
                alt = copy.deepcopy(base)
                v = alt[k][0][i]
                alt[k][0][i] = (not v if isinstance(v, bool) else ["ALTERED"] if isinstance(v, list)
                                else str(v) + "_altered")
                hits[f"{k}:field{i}"] = frozen_compare(base, alt)
        for name, d in hits.items():
            with self.subTest(control=name):
                self.assertNotEqual(d, {})
        # every built-in field class is individually covered too (not only the first row of each section)
        for k, idx in (("routines", (2, 3, 4, 5, 6)), ("types", (2, 3, 4, 5))):
            row = next(r for r in base[k] if r[1] in s9.BUILTIN and (k != "types" or r[5].startswith("element:")))
            for i in idx:
                alt = copy.deepcopy(base)
                j = alt[k].index(row)
                v = alt[k][j][i]
                alt[k][j][i] = not v if isinstance(v, bool) else ["ALTERED"] if isinstance(v, list) else v + "x"
                with self.subTest(builtin=k, field=i):
                    self.assertNotEqual(frozen_compare(base, alt), {})
        evidence("t46_s11_negative_controls.json", {k: sorted(v) for k, v in hits.items()})

    def test_s10_comparator_gap_is_closed(self):
        """S10-T46-01 reproduced: the S10 comparator accepts an altered built-in kind, language or attribution
        (it checks built-in membership and reachability/ACL only); the S11 frozen comparison rejects each."""
        base = prefix_rows(self.cand, "009")
        exp10 = s10.expected_full(self.fx, "009")
        br = next(i for i, r in enumerate(base["routines"]) if r[1] in s9.BUILTIN)
        bt = next(i for i, t in enumerate(base["types"]) if t[1] in s9.BUILTIN and t[5].startswith("element:"))
        for label, sec, i, f, vals in (("builtin kind", "routines", br, 2, ("w", "a")),
                                       ("builtin language", "routines", br, 3, ("internal", "c")),
                                       ("builtin attribution", "types", bt, 5, ("self",))):
            alt = copy.deepcopy(base)
            alt[sec][i][f] = next(v for v in vals if v != base[sec][i][f])     # a plausible, different value
            with self.subTest(field=label):
                self.assertEqual(s10.compare_full(exp10, alt), {})        # the S10 gap (accepted silently)
                self.assertNotEqual(frozen_compare(base, alt), {})        # closed here

    def test_tampered_inputs_are_refused(self):
        doc = json.loads(ORACLE.read_text("utf-8"))
        t = copy.deepcopy(doc); t["expected_builtin_rows"]["routines"][0][3] = "plpgsql"
        with self.assertRaises(Refused):
            load_oracle(self.fx, t)
        t = copy.deepcopy(doc); t["bindings"]["postgresql_REL_16_16"]["pg_proc.dat"] = "0" * 64
        with self.assertRaises(Refused):
            load_oracle(self.fx, t)
        t = copy.deepcopy(doc); t["expected_builtin_rows"]["routines"] = t["expected_builtin_rows"]["routines"][1:]
        t["expected_builtin_rows_sha256"] = sha(t["expected_builtin_rows"])
        with self.assertRaises(Refused):
            load_oracle(self.fx, t)
        doc9 = json.loads(FROZEN_S9.read_text("utf-8"))
        t = copy.deepcopy(doc9); t["content"]["languages"][0][1] = True
        with self.assertRaises(Refused):
            load_frozen_s9(t)
        t = copy.deepcopy(doc9); t["content"]["types"] = t["content"]["types"][1:]
        t["content_sha256"] = sha(t["content"])                 # a re-hashed edit is still not the frozen content
        with self.assertRaises(Refused):
            load_frozen_s9(t)


# ---------------------------------------------------------------- database (every prefix, every field)
@requires_db
class T46_S11_FrozenFullRow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = s9.load_fixture()
        cls.frozen = load_frozen_s9()
        cls.cand = load_candidate()
        cls.cl = Cluster().ensure()
        cls.L = unique_login()
        cls.cl.provision(cls.L)
        cls.inv = s10.T46_S10_FullRowOracle.prefix_inventories.__func__(cls)
        with cls.cl.admin() as c:
            cls.inv_009_again = s9.inventory(c, cls.L)
        cls.diff = {p: frozen_compare(prefix_rows(cls.cand, p), cls.inv[p]) for p in s10.PREFIXES}
        cls.rec = {"schema": "dpt.t46.s11.frozen_full_row.v1",
                   "status": "EVIDENCE (S11) - U03-T46 NOT PASSED; NOT an accepted allowlist; C-PUBLIC-H BLOCKED",
                   "frozen_s9_content_sha256": FROZEN_S9_CONTENT_SHA256,
                   "candidate_s11_rows_sha256": cls.cand["rows_sha256"],
                   "oracle_rows_sha256": cls.cand["derived_from"]["oracle_rows_sha256"],
                   "per_prefix": {p: {"differences": cls.diff[p],
                                      "observed_sha256": sha({k: sorted(map(list, cls.inv[p][k])) for k in SECTIONS}),
                                      "expected_sha256": sha(prefix_rows(cls.cand, p))} for p in s10.PREFIXES}}

    @classmethod
    def tearDownClass(cls):
        evidence("t46_s11_frozen_full_row.json", getattr(cls, "rec", {}))

    def test_every_prefix_equals_the_frozen_rows_in_every_field(self):
        for p in s10.PREFIXES:
            with self.subTest(prefix=p):
                self.assertEqual(self.diff[p], {}, f"prefix {p}: {canonical(self.diff[p])[:2000]}")

    def test_observed_009_equals_frozen_s9(self):
        self.assertEqual(frozen_compare(self.frozen["content"], self.inv["009"]), {})

    def test_observation_is_deterministic(self):
        a = sha({k: sorted(map(list, self.inv["009"][k])) for k in SECTIONS})
        b = sha({k: sorted(map(list, self.inv_009_again[k])) for k in SECTIONS})
        self.rec["observation_repeat_equal"] = a == b
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
