"""S11 (S10-BE-03): the U03-T39 negative-population crosswalk is complete and bound to both drivers (pure, no
Docker). The real-container execution itself is t39_stack.py / t39_driver.py, run on the exact image."""
from __future__ import annotations

import ast
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from service.tests import t39_crosswalk as X  # noqa: E402
from service.tests import t39_driver as P1  # noqa: E402
from service.tests import t39_stack as P2  # noqa: E402

S9_S10_PHASE2 = {"boot_sign_in", "m_provider_denial", "m_state_mismatch", "m_iss_mismatch", "m_token_500",
                 "m_invalid_grant", "m_wrong_nonce", "m_wrong_audience", "m_expired_token", "m_unknown_kid",
                 "m_bad_signature", "m_unbound_subject", "m_backchannel_deadline", "m_replay_completed",
                 "m_concurrent_in_exchange", "s_end_and_reuse", "s_at11_start_revokes", "s_at06_fixation_revoked",
                 "s_issuance_cap"}


def _driver_case_names() -> set:
    """Case names the phase-2 DRIVER really defines (parsed from its source, not from CASE_CLASSES)."""
    tree = ast.parse(P2.DRIVER)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "CASES":
            names |= {k.value for k in node.value.keys}
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript):
            t = node.targets[0]
            if isinstance(t.value, ast.Name) and t.value.id == "CASES" and isinstance(t.slice, ast.Constant):
                names.add(t.slice.value)
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "T42_MODES":
            names |= {"bc_" + k.value for k in node.value.keys}
    return names


class S11_T39_Crosswalk(unittest.TestCase):
    def test_every_phase2_case_is_defined_classified_and_crosswalked(self):
        defined = _driver_case_names() | set(P2.DB_CASES) | set(P2.BROKER_CASES)   # S12: + broker cases
        self.assertEqual(defined, set(P2.CASE_CLASSES))
        bound = {c for row in X.CROSSWALK if row[2] in ("phase2", "phase2b") for c in row[3]}
        self.assertEqual(bound, set(P2.CASE_CLASSES))

    def test_every_phase1_class_is_crosswalked(self):
        bound = {c for row in X.CROSSWALK if row[2] == "phase1" for c in row[3]}
        self.assertEqual(bound, set(P1.CASE_CLASSES))

    def test_existing_53_cases_kept(self):
        self.assertLessEqual(S9_S10_PHASE2, set(P2.CASE_CLASSES))
        self.assertEqual(len(P1.CASE_CLASSES), 34)
        self.assertGreaterEqual(len(P1.CASE_CLASSES) + len(P2.CASE_CLASSES), 53)

    def test_t42_named_fault_set_fully_driven(self):
        rows = {r[0] for r in X.CROSSWALK}
        for item in X.T42_NAMED:
            self.assertIn("U03-T42 " + item, rows, item)

    def test_t10_and_t17_driven_or_explicitly_not_driven(self):
        rows = {r[0] for r in X.CROSSWALK}
        nd = {r[0]: r for r in X.NOT_DRIVEN}
        self.assertIn("U03-T17", rows)
        for item in X.T10_NAMED:
            key = "U03-T10 " + item
            self.assertTrue(key in rows or key in nd, item)
            self.assertFalse(key in rows and key in nd, item)
        for key, (_, reason, ask) in nd.items():
            self.assertTrue(reason and ask.startswith("Owner clarification requested"), key)
        # S12 (S11-BE-02): every U03-T10 path is now driven; the one remaining NOT_DRIVEN item is the r5 boundary
        self.assertEqual(set(nd), {"U03-T42 r5 refresh result at D_r - 1 ms, at D_r and after D_r"})

    def test_every_phase2_row_asserts_status_cookie_envelope_and_logs(self):
        for row in X.CROSSWALK:
            if row[2] == "phase2":
                self.assertLessEqual(set(X.P2_ASSERTS), set(row[4]), row[0])
            if row[2] == "phase2b":                                    # S12: broker cases assert the mechanism
                self.assertEqual(set(X.B_ASSERTS), set(row[4]), row[0])
            if row[2] == "phase2" and set(row[3]) <= set(P2.DB_CASES):
                self.assertLessEqual(set(X.DB_PREDICATES), set(row[4]), row[0])

    def test_timing_bounded_rows_match_driver_bounds(self):
        for mode, kind in {k[3:]: v for k, v in ((("bc_" + m), b) for m, b in
                                                 ast.literal_eval(_t42_literal()).items())}.items():
            row = [r for r in X.CROSSWALK if ("bc_" + mode) in r[3]][0]
            self.assertIn("ends_at_D" if kind == "slow" else "fails_fast", row[4], mode)

    def test_budget_of_every_case_fits_the_frozen_limits(self):
        for name, (_cls, s, f) in P2.CASE_CLASSES.items():
            self.assertLessEqual(s, P2.START_RATE - 1, name)
            self.assertLessEqual(f, P2.FAILED_BUDGET - 1, name)


def _t42_literal() -> str:
    tree = ast.parse(P2.DRIVER)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "T42_MODES":
            return ast.unparse(node.value)
    raise AssertionError("T42_MODES missing")


if __name__ == "__main__":
    unittest.main()
