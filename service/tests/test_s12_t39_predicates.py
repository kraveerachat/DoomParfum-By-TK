"""S12 (S11 independent delta review S11-BE-02): the T39 phase-2 oracle can no longer report PASS when a case's
precondition, fault activation, drain or response did not happen. The reviewer's required regressions: a deliberately
unsuccessful stub operation and a non-drained backend must both fail; so must a lock that was never held, a failed
operator step, a broker case whose fault took the wrong branch, and the S11 aggregate verdict path (predicate failures
are part of the verdict). Pure (no Docker): the functions are the ones t39_stack uses on the real stack."""
from __future__ import annotations

import ast
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from service.tests import t39_stack as T  # noqa: E402


def _failed(steps) -> list:
    return [s[0] for s in steps if not s[3]]


GOOD_TL = {
    "db_t10_lock_timeout": [{"lock": "held"}, {"remount": 2, "why": "x"}, {"action": "lockwaiters", "lockwaiters": 1},
                            {"lock": "released"}, {"backends_after_fault": 0, "drain_s": 0.0},
                            {"remount": 3, "why": "y"}],
    "db_t10_acquisition_timeout": [{"db": "paused"}, {"db_paused_observed": True}, {"remount": 2, "why": "x"},
                                   {"db": "unpaused"}, {"backends_after_fault": 0, "drain_s": 0.0},
                                   {"remount": 3, "why": "y"}],
    "db_t17_admission_attribute": [{"action": "createdb", "done": True}, {"action": "rolcreatedb", "rolcreatedb": True},
                                   {"remount": 2, "why": "x"}, {"action": "nocreatedb", "done": True},
                                   {"action": "rolcreatedb", "rolcreatedb": False},
                                   {"backends_after_fault": 0, "drain_s": 0.0}, {"remount": 3, "why": "y"}],
    "db_t37_bootstrap_frozen_db": [{"lock": "held"}, {"remount": 2, "why": "x"},
                                   {"action": "lockwaiters", "lockwaiters": 1}, {"db": "paused during lock wait"},
                                   {"db_paused_observed": True}, {"db": "unpaused"}, {"lock": "holder removed"},
                                   {"backends_after_fault": 0, "drain_s": 0.0}, {"remount": 3, "why": "y"}],
}


def _obs(case, **over):
    base = {"case": case, "verified": True, "op_started": True, "result": "SafeError:temporarily_unavailable",
            "unproven_final": 0, "cancel_outcome": None, "statement_timeout_ms": 3000, "cancel_ack_ms": 1000}
    if case == "rb_t10_statement_timeout":
        base.update(sqlstate="57014", op_elapsed_ms=3004, lease_states=["OPEN", "CLOSED"])
    elif case == "rb_t10_lock_timeout":
        base.update(sqlstate="55P03", op_elapsed_ms=1003, lease_states=["OPEN", "CLOSED"])
    else:
        base.update(cancel_outcome="unacknowledged", lease_states=["OPEN", "CANCEL_REQUESTED", "DISCARDED"],
                    after_deadline_ms=1010, unproven_at_return=1)
    base.update(over)
    return base


def _host(case, **over):
    base = {"backends_after_case": 0, "driver_output_hits": 0}
    if case == "rb_t10_lock_timeout":
        base["lock_held"] = True
    if case == "rb_t10_cancel_ack_unacknowledged":
        base["db_paused_observed"] = True
    base.update(over)
    return base


class S12_OperatorPredicates(unittest.TestCase):
    def test_positive_controls_pass(self):
        for case, tl in GOOD_TL.items():
            with self.subTest(case=case):
                self.assertEqual(_failed(T.operator_predicates(case, tl)), [])

    def test_non_drained_backend_fails(self):
        tl = [dict(e) for e in GOOD_TL["db_t10_lock_timeout"]]
        tl[4] = {"backends_after_fault": 2, "drain_s": 15.0}
        self.assertIn("drain:backends_after_fault", _failed(T.operator_predicates("db_t10_lock_timeout", tl)))

    def test_lock_not_held_fails(self):
        tl = [{"lock": "NOT HELD"}] + GOOD_TL["db_t10_lock_timeout"][1:]
        self.assertIn("precondition:lock_held", _failed(T.operator_predicates("db_t10_lock_timeout", tl)))

    def test_verification_that_never_waited_fails(self):
        tl = [e if "lockwaiters" not in e else {"action": "lockwaiters", "lockwaiters": 0}
              for e in GOOD_TL["db_t37_bootstrap_frozen_db"]]
        self.assertIn("activation:verification_waited_on_lock",
                      _failed(T.operator_predicates("db_t37_bootstrap_frozen_db", tl)))

    def test_unsuccessful_operator_step_fails(self):
        tl = GOOD_TL["db_t17_admission_attribute"][:1] + [{"action": "rolcreatedb", "error": "permission denied"}] + \
            GOOD_TL["db_t17_admission_attribute"][2:]
        failed = _failed(T.operator_predicates("db_t17_admission_attribute", tl))
        self.assertTrue(any(f.startswith("operator[1]:rolcreatedb") for f in failed), failed)
        self.assertIn("precondition:attribute_set_at_reload", failed)

    def test_remount_that_did_not_apply_fails(self):
        tl = [e if e.get("remount") != 2 else {"remount": None, "why": "x"} for e in GOOD_TL["db_t10_acquisition_timeout"]]
        self.assertIn("activation:remount[0]_applied", _failed(T.operator_predicates("db_t10_acquisition_timeout", tl)))

    def test_pause_not_observed_fails(self):
        tl = [e for e in GOOD_TL["db_t10_acquisition_timeout"] if "db_paused_observed" not in e]
        self.assertIn("precondition:db_paused_observed",
                      _failed(T.operator_predicates("db_t10_acquisition_timeout", tl)))


class S12_BrokerPredicates(unittest.TestCase):
    def test_positive_controls_pass(self):
        for case in T.BROKER_CASES:
            with self.subTest(case=case):
                self.assertEqual(_failed(T.broker_predicates(case, _obs(case), _host(case))), [])

    def test_unsuccessful_stub_operation_fails(self):
        """The operation never started (e.g. the driver could not verify the binding): the case fails."""
        for case in T.BROKER_CASES:
            with self.subTest(case=case):
                obs = _obs(case, verified=False, op_started=False, sqlstate=None, op_elapsed_ms=None,
                           lease_states=[], cancel_outcome=None, after_deadline_ms=None)
                failed = _failed(T.broker_predicates(case, obs, _host(case)))
                self.assertIn("precondition:bootstrap_verified", failed)
                self.assertIn("activation:operation_started", failed)

    def test_wrong_branch_fails(self):
        # a lock wait ended by the statement bound, or a statement ended by a lock timeout, is not the intended fault
        self.assertIn("fault:sqlstate", _failed(T.broker_predicates(
            "rb_t10_lock_timeout", _obs("rb_t10_lock_timeout", sqlstate="57014"), _host("rb_t10_lock_timeout"))))
        self.assertIn("fault:ended_by_statement_bound", _failed(T.broker_predicates(
            "rb_t10_statement_timeout", _obs("rb_t10_statement_timeout", op_elapsed_ms=1000),
            _host("rb_t10_statement_timeout"))))
        # a cancellation that WAS acknowledged is not the unacknowledged branch
        c = "rb_t10_cancel_ack_unacknowledged"
        failed = _failed(T.broker_predicates(c, _obs(c, cancel_outcome="query_canceled",
                                                     lease_states=["OPEN", "CANCEL_REQUESTED", "CANCEL_ACKED", "CLOSED"]),
                                             _host(c)))
        self.assertIn("fault:cancel_outcome", failed)
        self.assertIn("lease:never_acked", failed)

    def test_non_drained_backend_and_unreleased_slot_fail(self):
        c = "rb_t10_cancel_ack_unacknowledged"
        failed = _failed(T.broker_predicates(c, _obs(c, unproven_final=1), _host(c, backends_after_case=1)))
        self.assertIn("release:slot_proven_released", failed)
        self.assertIn("drain:backends_after_case", failed)

    def test_fault_not_injected_fails(self):
        c = "rb_t10_cancel_ack_unacknowledged"
        self.assertIn("precondition:db_paused_in_flight",
                      _failed(T.broker_predicates(c, _obs(c), _host(c, db_paused_observed=False))))
        self.assertIn("precondition:lock_held", _failed(T.broker_predicates(
            "rb_t10_lock_timeout", _obs("rb_t10_lock_timeout"), _host("rb_t10_lock_timeout", lock_held=False))))

    def test_driver_output_leak_fails(self):
        c = "rb_t10_statement_timeout"
        self.assertIn("custody:no_secret_in_driver_output",
                      _failed(T.broker_predicates(c, _obs(c), _host(c, driver_output_hits=1))))


class S12_AggregateVerdict(unittest.TestCase):
    def test_predicate_failures_and_broker_cases_are_part_of_the_verdict(self):
        """The aggregate `ok` expression of t39_stack.main requires no predicate failure and all broker cases run."""
        src = open(T.__file__, encoding="utf-8").read()
        tree = ast.parse(src)
        ok_src = None
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "ok":
                ok_src = ast.unparse(node.value)
        self.assertIsNotNone(ok_src)
        self.assertIn("not c['predicate_failures']", ok_src)
        self.assertIn("c['broker_cases_run'] == len(BROKER_CASES)", ok_src)
        self.assertIn("not c['step_failures']", ok_src)

    def test_every_db_and_broker_case_feeds_predicates_into_steps(self):
        src = open(T.__file__, encoding="utf-8").read()
        self.assertIn('"steps": preds + r1["steps"] + r2["steps"]', src)
        self.assertIn("steps = broker_predicates(case, obs, host)", src)


if __name__ == "__main__":
    unittest.main()
