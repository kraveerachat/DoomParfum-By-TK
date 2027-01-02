"""M6-PX condition 2 (planning amendment M6-PX r9 §2.5; AC-M6PX-3 and AC-M6PX-11). Offline: no database.

The classifier `support/m6px_grammar.py` is the independently accepted r9 classifier, byte for byte; its hash is pinned
here, so any edit needs a new amendment revision. The 73 scanner fixtures NC-M6PX-15 to 17f are inert text."""
from __future__ import annotations

import hashlib
import pathlib
import unittest

from service.tests.support import m6px, m6px_grammar
from service.tests.support.dbharness import MIGRATIONS

CLASSIFIER_SHA256 = "1fd0c273d8e5afe245e1152e995b035f06786f63aa9c77e938127d81596acb9e"     # amendment §7, r9
STATEMENTS = {"001": 34, "002": 24, "003": 46, "004": 118, "005": 242, "006": 172, "007": 464, "008": 32, "009": 7}
GRANTS = {"007": 10, "009": 2}                                                                # §2.5, §3.1


class M6PX_Grammar(unittest.TestCase):
    def test_classifier_is_the_accepted_r9_file(self):
        data = pathlib.Path(m6px_grammar.__file__).read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(hashlib.sha256(data).hexdigest(), CLASSIFIER_SHA256)

    def test_migrations_are_in_custody_and_fully_classified(self):
        loaded = m6px.load_migrations(MIGRATIONS)
        self.assertEqual(m6px.custody(loaded)[1], [])
        report, failures = m6px.condition2(loaded)
        self.assertEqual(failures, [])
        self.assertEqual({n[:3]: r["statements"] for n, r in report.items()}, STATEMENTS)
        self.assertEqual({n[:3]: r["grants_naming_dpt_guard"] for n, r in report.items()
                          if r["grants_naming_dpt_guard"]}, GRANTS)

    def test_every_fixture_gives_exactly_its_diagnostics(self):
        self.assertEqual(len(m6px_grammar.FIXTURES), 73)
        for name, (text, want) in m6px_grammar.FIXTURES.items():
            with self.subTest(name):
                s = m6px_grammar.Scan()
                s.file(name, text)
                self.assertEqual(sorted({f.split("|")[0] for f in s.findings}), sorted(want))

    def test_a_changed_pinned_statement_fails_closed(self):
        name, old, new, finding, stale = m6px_grammar.PIN_MUTATION
        loaded = m6px.load_migrations(MIGRATIONS)
        text = loaded[name].decode()
        self.assertGreaterEqual(text.count(old), 1)
        failures = m6px.condition2(dict(loaded, **{name: text.replace(old, new, 1).encode()}))[1]
        self.assertEqual(failures, [f"{finding[0]} [{name}]", f"cond2:{stale.replace(': ', ' ')}"])

    def test_custody_detects_every_kind_of_change(self):
        loaded = m6px.load_migrations(MIGRATIONS)
        names = list(loaded)
        changed = dict(loaded, **{names[2]: loaded[names[2]] + b"\n-- x\n"})
        self.assertTrue(m6px.custody(changed)[1][0].startswith("custody:003_provenance.sql blob"))
        for mutated in ({n: loaded[n] for n in names[:-1]}, dict(loaded, **{"010_x.sql": b"SELECT 1;"}),
                        {n: loaded[n] for n in [names[1], names[0], *names[2:]]}):
            self.assertTrue(m6px.custody(mutated)[1][0].startswith("custody:prefixes"))

    def test_an_incomplete_run_never_passes(self):
        """AC-M6PX-10: a run that stops before 009 cannot report PASS (M6-PX)."""
        out = m6px.evaluate({"custody_failures": [], "condition2_failures": [], "prefix": {}, "login": "x"})
        self.assertNotEqual(out["status_005_006"], m6px.PASS)
        self.assertIn("not measured:009:L", out["failures"])


if __name__ == "__main__":
    unittest.main()
