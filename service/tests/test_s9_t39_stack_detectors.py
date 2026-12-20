"""S9 (Post-PR42 review finding 6): sensitivity of the T39 running-container log oracle. The stack driver
(`t39_stack.py`) decides each case with the pure function `case_findings`; these controls plant each kind of leak in a
synthetic log window and require that the case fails, and that a clean window of approved DG-1 lines passes.
Synthetic values only; no container is started."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from service.tests.t39_driver import NEEDLES, dg1_closed  # noqa: E402
from service.tests.t39_stack import CASE_CLASSES, case_failed, case_findings  # noqa: E402

HEALTH = json.dumps({"diag": "health", "outcome": "ok"})
COUNTERS = json.dumps({"diag": "counters"})
SECRET = "t39-synthetic-session-" + "Z" * 30


class T39StackDetectors(unittest.TestCase):
    def test_control_clean_periodic_window_passes(self):
        self.assertTrue(dg1_closed(HEALTH))
        f = case_findings(HEALTH + "\n" + COUNTERS + "\n", [SECRET])
        self.assertFalse(case_failed(f), f)
        self.assertEqual(f["new_lines"], 2)

    def test_planted_sensitive_value_fails(self):
        f = case_findings(json.dumps({"diag": "health", "outcome": SECRET}) + "\n", [SECRET])
        self.assertEqual(f["secret_hits"], 1)
        self.assertTrue(case_failed(f))

    def test_sensitive_value_inside_a_non_json_line_fails_twice(self):
        f = case_findings("session=" + SECRET + "\n", [SECRET])
        self.assertEqual(f["secret_hits"], 1)
        self.assertEqual(len(f["non_dg1"]), 1)

    def test_every_static_needle_is_detected(self):
        for needle in NEEDLES:
            f = case_findings("x " + needle + " y\n", [])
            self.assertIn(needle, f["static_hits"], needle)
            self.assertTrue(case_failed(f), needle)

    def test_extra_field_is_not_dg1(self):
        line = json.dumps({"diag": "health", "outcome": "ok", "path": "/x"})
        self.assertFalse(dg1_closed(line))
        self.assertTrue(case_failed(case_findings(line + "\n", [])))

    def test_duplicate_key_is_not_dg1(self):
        line = '{"diag": "health", "outcome": "ok", "outcome": "ok"}'
        self.assertFalse(dg1_closed(line))
        self.assertTrue(case_failed(case_findings(line + "\n", [])))

    def test_lifecycle_event_during_a_case_fails(self):
        line = json.dumps({"diag": "start", "outcome": "ok"})     # approved DG-1 shape, but not periodic
        self.assertTrue(dg1_closed(line))
        f = case_findings(line + "\n", [])
        self.assertEqual(f["non_dg1"], [])
        self.assertEqual(len(f["non_periodic"]), 1)
        self.assertTrue(case_failed(f))

    def test_empty_secret_is_ignored_not_matched_everywhere(self):
        self.assertEqual(case_findings(HEALTH + "\n", ["", SECRET])["secret_hits"], 0)

    def test_case_map_covers_matched_and_issued_session_classes(self):
        classes = {v[0] for v in CASE_CLASSES.values()}
        self.assertTrue(any(c.startswith("AT-08/T7") for c in classes))
        self.assertTrue(any(c.startswith("ISSUED") for c in classes))
        self.assertIn("POSITIVE", classes)
        # S11 (S10-BE-03): 19 S9/S10 cases kept + 10 U03-T42 back-channel cases + 4 operator-driven T10/T17
        # database cases (changed expectation, documented; the full crosswalk is test_s11_t39_crosswalk).
        # S12 (S11-BE-02): + 1 refresh-waiter case + 3 in-stack broker cases (the S11 db_t10_cancel_ack_timeout is
        # renamed db_t37_bootstrap_frozen_db, same count) = 37 (changed expectation, documented).
        self.assertEqual(len(CASE_CLASSES), 37)


if __name__ == "__main__":
    unittest.main()
