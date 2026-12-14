"""U03-T15 sweep (S5; S4 focused delta review, "T15 and T39: complete required error/log inspection after every
negative test").

The negative tests of the route, sign-in, envelope, admission, runtime and S5 modules are run again here, one
class at a time, with support/t15.py capturing everything the code under test emits while EACH test runs
(root-logger records under the production logging configuration, stdout, stderr and Python warnings), and also
around the class fixtures. After every test the capture is scanned: no SQLSTATE, role, LOGIN, subject, token,
cookie, code or credential may appear. The tests' own assertions must pass again as well. Evidence files written
by the re-run tests go to a separate `t15_sweep/` directory so the primary evidence is never overwritten.

Responses are inspected by the tests themselves (U03-T15 HTTP part: test_static_startup, test_oidc_routes); the
running container's streams by U03-T39. Scope stated in support/t15.py (PostgreSQL server log excluded)."""
from __future__ import annotations

import contextlib
import os
import pathlib
import unittest
from unittest import mock

from service.tests.support import t15
from service.tests.support.dbharness import evidence, requires_db
from service.tests.support.ledger import LEDGER

NEGATIVE = [
    "service.tests.test_s4_routes.S4_AT04_APIRoute",
    "service.tests.test_s4_routes.S4_SessionEnd",
    "service.tests.test_s4_routes.S4_CallbackOrdering",
    "service.tests.test_s4_routes.S4_AT08_Causes",
    "service.tests.test_s4_routes.S4_PV14_and_time_sampling",
    "service.tests.test_s5_callback_teardown.S5_CallbackTeardown",
    "service.tests.test_oidc_routes.AT04_Methods",
    "service.tests.test_oidc_routes.AT01_AT14_Start",
    "service.tests.test_oidc_routes.AT08_Callback",
    "service.tests.test_oidc_transactions.Start_T0_T1_T2_T2a",
    "service.tests.test_oidc_transactions.Callback_Rows",
    "service.tests.test_oidc_transactions.AD4_Budget",
    "service.tests.test_error_envelope.Envelope_App",
    "service.tests.test_db_admission.DbAdmission.test_T01_extra_memberships",
    "service.tests.test_db_admission.DbAdmission.test_T02_attributes",
    "service.tests.test_db_admission.DbAdmission.test_T03a_server_refuses_set_role",
    "service.tests.test_db_admission.DbAdmission.test_T03b_misconfigured_options_refused_by_admission",
    "service.tests.test_db_admission.DbAdmission.test_T05_no_binding_or_unverified_opens_no_connection",
    "service.tests.test_db_admission.DbAdmission.test_T10_acquisition_deadline",
    "service.tests.test_db_admission.DbAdmission.test_T10_statement_and_lock_timeouts",
    "service.tests.test_db_admission.DbAdmission.test_T10_cancellation_and_no_late_result",
    "service.tests.test_db_admission.DbAdmission.test_T17_attribute_change_after_admission",
    "service.tests.test_db_admission.DbAdmission.test_role_oid_and_unapproved_member",
    "service.tests.test_db_admission.DbAdmission.test_wrong_ca_and_wrong_host_name",
    "service.tests.test_db_s4_runtime.S4Runtime.test_refusal_stops_binding_and_revokes",
    "service.tests.test_db_s4_runtime.S4Runtime.test_snapshot_superseded_during_admission_is_refused",
    "service.tests.test_db_s4_runtime.S4Runtime.test_g1_negative_controls",
    "service.tests.test_db_s4_runtime.S4Runtime.test_T05_stale_snapshot_refused_before_connect_current_admitted",
    "service.tests.test_db_s4_runtime.S4Runtime.test_T09_limits_refuse_before_any_acquisition",
    "service.tests.test_db_s4_runtime.S4Runtime.test_LO02_revoked_session_never_acquires",
    "service.tests.test_db_s4_runtime.S4Runtime.test_T17_attribute_change_refused_through_runtime_hook",
    "service.tests.test_db_s4_runtime.S4Runtime.test_external_cancellation_of_operation",
    "service.tests.test_db_s4_runtime.S4Runtime.test_external_cancellation_during_acquisition",
    "service.tests.test_db_s4_runtime.S4Runtime.test_late_completion_rejected",
    "service.tests.test_db_s5_runtime.S5Supersession",
    "service.tests.test_db_s5_coverage.S5_T11.test_M2_database_ownership_negatives_for_L_and_G",
]


class _PerTest(unittest.TestResult):
    """Opens a fresh capture at each test start and scans it at each test stop."""

    def __init__(self) -> None:
        super().__init__()
        self.per: dict = {}
        self._cm = None
        self._box = None

    def startTest(self, test) -> None:
        super().startTest(test)
        self._cm = t15.capture()
        self._box = self._cm.__enter__()

    def stopTest(self, test) -> None:
        self._cm.__exit__(None, None, None)
        self.per[test.id()] = {"hits": t15.scan(self._box["text"]), "log_records": len(self._box["log"]),
                               "stdout_bytes": len(self._box["stdout"]), "stderr_bytes": len(self._box["stderr"])}
        super().stopTest(test)


@contextlib.contextmanager
def _ledger_oracle():
    """DbAdmission keeps its approved-LOGIN oracle per class (the LOGINs it provisioned itself), which is exact
    when it runs first in a fresh cluster. Re-run after other database tests, the group already has members those
    tests provisioned, and admission rightly refuses them as `group_members`. For the re-run the oracle is
    widened to the operator's provisioning ledger (support/ledger.py), the oracle the runtime tests use."""
    from service.tests import test_db_admission as adm
    orig = adm.DbAdmission.__dict__["setUpClass"]

    def widened(cls):
        orig.__func__(cls)
        cls.approved |= LEDGER.approved()
    with mock.patch.object(adm.DbAdmission, "setUpClass", classmethod(widened)):
        yield


@requires_db
class T15_Sweep(unittest.TestCase):
    def test_T15_every_negative_test_inspected(self):
        loader = unittest.TestLoader()
        report: dict = {"targets": NEGATIVE, "tests": {}, "fixtures": {}, "failures": [], "skipped": []}
        prev = os.environ.get("DPT_EVIDENCE_DIR")
        if prev:
            sub = pathlib.Path(prev, "t15_sweep")
            sub.mkdir(exist_ok=True)
            os.environ["DPT_EVIDENCE_DIR"] = str(sub)
        try:
            groups: dict = {}
            for name in NEGATIVE:                             # one run per class: its fixtures run once
                groups.setdefault(".".join(name.split(".")[:4]), []).append(name)
            for name, names in groups.items():
                suite = loader.loadTestsFromNames(names)
                result = _PerTest()
                with t15.capture() as whole, _ledger_oracle():  # class fixtures (set-up / tear-down) included
                    suite.run(result)
                report["fixtures"][name] = t15.scan(whole["text"])
                report.setdefault("runs", {})[name] = result.testsRun
                report["tests"].update(result.per)
                report["failures"] += [(t.id(), "failure", tb.strip().splitlines()[-1][:300]) for t, tb in result.failures]
                report["failures"] += [(t.id(), "error", tb.strip().splitlines()[-1][:300]) for t, tb in result.errors]
                report["skipped"] += [(t.id(), why) for t, why in result.skipped]
        finally:
            if prev:
                os.environ["DPT_EVIDENCE_DIR"] = prev
        report["inspected"] = len(report["tests"])
        report["with_hits"] = {k: v["hits"] for k, v in report["tests"].items() if v["hits"]}
        report["fixture_hits"] = {k: v for k, v in report["fixtures"].items() if v}
        evidence("s5_t15_sweep.json", report)
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["with_hits"], {})
        self.assertEqual(report["fixture_hits"], {})
        self.assertGreaterEqual(report["inspected"], 60)


class T15_CaptureControls(unittest.TestCase):
    """Negative controls for the inspection itself: each channel the sweep relies on is shown to be captured and
    each forbidden class is shown to be detected; the production configuration's framework suppression holds."""

    def test_capture_and_scan_detect_each_channel(self):
        import logging
        import sys
        import warnings
        cases = {
            "service_logger": lambda: logging.getLogger("service.principal").warning("refused dpta_abcdefghijklmnopqrst"),
            "stderr": lambda: sys.stderr.write("SQLSTATE 28P01\n"),
            "stdout": lambda: print("synthetic-subject"),
            "warning": lambda: warnings.warn("__Host-dpt-session=" + "A" * 43),
            "exception_record": lambda: logging.getLogger("x").error("boom", exc_info=ValueError("password=x")),
        }
        got = {}
        for name, emit in cases.items():
            with warnings.catch_warnings():
                warnings.simplefilter("always")
                with t15.capture() as cap:
                    emit()
            got[name] = t15.scan(cap["text"])
            self.assertNotEqual(got[name], [], name)
        with t15.capture() as cap:                        # production configuration: framework loggers silent
            logging.getLogger("psycopg").error("connection failed for user dpta_abcdefghijklmnopqrst")
        got["psycopg_suppressed"] = t15.scan(cap["text"])
        self.assertEqual(got["psycopg_suppressed"], [])
        self.assertEqual(t15.scan("plain text", needles=["lit"]), [])
        self.assertEqual(t15.scan("a lit b", needles=["lit"]), ["literal:0"])


if __name__ == "__main__":
    unittest.main()
