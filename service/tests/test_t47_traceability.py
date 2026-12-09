"""U03-T47 traceability: every row of the U03 r7 §5E tables I-PUB (P-1 to P-15), I-ROT (R-a to R-r), I-AUTH
(A-1 to A-20) and I-ADM (F-1 to F-8), 61 rows, mapped to the test(s) that run it. The first test of each row is
its primary case. The check fails if a row is missing, a row is unknown, or a mapped test does not exist.

Only ACCEPTED-contract tests are mapped. The experimental modules test_db_wr7_amendment (the S2 ``d3_s2`` rule and
the proposed Amendment A1) and test_db_wr7_a1r2 (the proposed A1 r2 fence) are never evidence for a row here; R-s
(the 62nd row) exists only if A1 r2 becomes effective.

S4 (independent review R6): R-e, R-l, R-m and R-q are mapped first to cases that run through the production runtime
object (`service.app.Runtime`) or the disposable server itself; the earlier in-process cases stay as secondary."""
from __future__ import annotations

import importlib
import unittest

EXPECTED = {
    "I-PUB": [f"P-{i}" for i in range(1, 16)],
    "I-ROT": [f"R-{c}" for c in "abcdefghijklmnopqr"],
    "I-AUTH": [f"A-{i}" for i in range(1, 21)],
    "I-ADM": [f"F-{i}" for i in range(1, 9)],
}

PUB = "test_primitive.T47_IPUB."
AUTH = "test_t47_iauth.T47_IAUTH."
IROT = "test_t47_irot.T47_IROT."
ROT = "test_db_rotation.T45_Procedure."
INT = "test_db_integrated.Integrated."
RT = "test_db_s4_runtime.S4Runtime."
IV1 = "test_db_iv1.IV1."
ACT = "test_activation.T37_Activation."
ADM = "test_db_admission.DbAdmission."
UNITS = "test_units.T47_IADM."

ROWS = {
    **{f"P-{i}": [f"{PUB}test_P{i}"] for i in range(1, 16)},
    "R-a": [f"{ROT}test_b_rotation_fence_terminates_survivor", f"{INT}test_T36_restart_at_every_boundary"],
    "R-b": [f"{INT}test_T36_restart_at_every_boundary", f"{ACT}test_disabled_record"],
    "R-c": [f"{IROT}test_Rc_R2_revoke_while_lease_before_emit_body"],
    "R-d": [f"{INT}test_T36_restart_at_every_boundary", f"{ROT}test_b_rotation_fence_terminates_survivor"],
    "R-e": [f"{IV1}test_1_nologin_refuses_in_progress_authentication", f"{ROT}test_b_rotation_fence_terminates_survivor"],
    "R-f": [f"{INT}test_T36_restart_at_every_boundary"],
    "R-g": [f"{ADM}test_role_oid_and_unapproved_member"],
    "R-h": [f"{ROT}test_c_ambiguous_R8_returns_to_nologin", f"{ROT}test_g_R8_bound_exceeded",
            f"{ROT}test_e_unverifiable_facts_fail_closed"],
    "R-i": [f"{ACT}test_record_version_rollback_within_process", f"{ACT}test_version_and_identity_mismatches",
            f"{ROT}test_f_version_change_without_R5_refused"],
    "R-j": [f"{ROT}test_h_restore_quarantine"],
    "R-k": [f"{ROT}test_c_ambiguous_R8_returns_to_nologin"],
    "R-l": [f"{ROT}test_b_rotation_fence_terminates_survivor", f"{INT}test_T08g_other_subject_unaffected_through_R1_to_R8",
            f"{IV1}test_1_nologin_refuses_in_progress_authentication"],
    "R-m": [f"{RT}test_reload_only_changed_binding_and_cancels_its_work",
            f"{RT}test_snapshot_superseded_during_admission_is_refused",
            f"{IROT}test_Rm_in_flight_admission_across_reload"],
    "R-n": [f"{ACT}test_failed_bootstrap_disables", f"{ADM}test_bootstrap_promotes_only_current_snapshot"],
    "R-o": [f"{ROT}test_d_interrupted_R8_repeated_fence", f"{ROT}test_i_interrupted_initial_R8"],
    "R-p": [f"{ACT}test_Rp_superseded_snapshot_never_promoted", f"{ADM}test_bootstrap_promotes_only_current_snapshot"],
    "R-q": [f"{RT}test_Rq_no_authority_until_reload_bootstrap_promotes", f"{IROT}test_Rq_bootstrap_gives_no_authority",
            f"{ADM}test_bootstrap_promotes_only_current_snapshot"],
    "R-r": ["test_db_rotation.RR_Boundary.test_Rr_three_anchor_kinds", f"{ROT}test_a_initial_activation",
            f"{ROT}test_d_interrupted_R8_repeated_fence"],
    "A-1": [f"{AUTH}test_A01_supersession_during_exchange"],
    "A-2": [f"{AUTH}test_A02_completed_then_start_with_cookie"],
    "A-3": [f"{AUTH}test_A03_expiry_during_exchange"],
    "A-4": [f"{AUTH}test_A04_own_binding_change"],
    "A-5": [f"{AUTH}test_A05_other_subject_binding_change"],
    "A-6": [f"{AUTH}test_A06_refresh_removes_kid"],
    "A-7": [f"{AUTH}test_A07_two_completions_one_lineage"],
    "A-8": [f"{AUTH}test_A08_cap_two_lineages_together"],
    "A-9": [f"{AUTH}test_A09_clearing_header_applied_last"],
    "A-10": [f"{AUTH}test_A10_two_first_starts_cookie_two_kept"],
    "A-11": [f"{AUTH}test_A11_replay_after_completed"],
    "A-12": [f"{AUTH}test_A12_late_callback_superseded_while_pending"],
    "A-13": [f"{AUTH}test_A13_non_owner_during_exchange"],
    "A-14": [f"{AUTH}test_A14_budget_refusal_at_admission"],
    "A-15": [f"{AUTH}test_A15_same_kid_new_key_material"],
    "A-16": [f"{AUTH}test_A16_request_deadline_during_exchange"],
    "A-17": [f"{AUTH}test_A17_restored_tombstone_cookie_with_live_attempt"],
    "A-18": [f"{AUTH}test_A18_session_cookie_on_every_callback_row"],
    "A-19": [f"{AUTH}test_A19_accepted_starts_end_the_session"],
    "A-20": [f"{AUTH}test_A20_refused_starts_change_nothing"],
    "F-1": [f"{UNITS}test_F1_F2_F3", "test_oidc_transactions.AD4_Budget.test_outstanding_counts_toward_budget"],
    "F-2": [f"{UNITS}test_F1_F2_F3"],
    "F-3": [f"{UNITS}test_F1_F2_F3"],
    "F-4": [f"{UNITS}test_F4_F6_F7_F8", "test_oidc_transactions.AD4_Budget.test_cancellation_converts_exactly_once",
            f"{AUTH}test_A16_request_deadline_during_exchange"],
    "F-5": [f"{AUTH}test_A16_request_deadline_during_exchange",
            "test_h1_backchannel.H1Demonstration.test_31_slot_held_until_thread_returns",
            "test_h1_backchannel.H1Demonstration.test_15_late_response_discarded"],
    "F-6": [f"{UNITS}test_F4_F6_F7_F8"],
    "F-7": [f"{UNITS}test_F4_F6_F7_F8"],
    "F-8": [f"{UNITS}test_F4_F6_F7_F8"],
}


def resolve(test_id: str):
    mod, cls, meth = test_id.split(".")
    m = importlib.import_module(f"service.tests.{mod}")
    return getattr(getattr(m, cls), meth)


class T47_Traceability(unittest.TestCase):
    def test_every_row_mapped_once(self):
        expected = [r for rows in EXPECTED.values() for r in rows]
        self.assertEqual(len(expected), 61)
        self.assertEqual((len(EXPECTED["I-PUB"]), len(EXPECTED["I-ROT"]), len(EXPECTED["I-AUTH"]),
                          len(EXPECTED["I-ADM"])), (15, 18, 20, 8))
        self.assertEqual(sorted(ROWS), sorted(expected))                     # no row missing, none unknown
        self.assertTrue(all(ROWS[r] for r in expected))

    def test_every_mapped_test_exists(self):
        for row, tests in ROWS.items():
            for t in tests:
                with self.subTest(row=row, test=t):
                    self.assertTrue(callable(resolve(t)), t)

    def test_no_experimental_evidence(self):
        for row, tests in ROWS.items():
            self.assertFalse(any(t.startswith(("test_db_wr7_amendment", "test_db_wr7_a1r2")) for t in tests), row)


if __name__ == "__main__":
    unittest.main()
