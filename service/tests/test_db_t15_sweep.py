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

# S6 (independent S5 review, T15 "the selected list omits negative suites ... and the sweep does not itself scan
# every actual response"): the swept population is no longer hand-picked. It is EVERY unittest.TestCase class of
# every `service.tests.test_*` module, minus the explicit exclusions below, each with its reason. A new test class
# is therefore swept by default, and T15_Population fails on an exclusion that names no existing class. The S5
# list (NEGATIVE, kept below for the record) is a subset of the derived population (asserted).
EXCLUDED = {
    "service.tests.test_db_t15_sweep.T15_Sweep": "the sweep itself",
    "service.tests.test_db_t15_sweep.T15_CaptureControls": "controls of the capture (emit forbidden text on purpose)",
    "service.tests.test_db_t15_sweep.T15_Population": "structural check of this population",
    "service.tests.test_db_zz_rollback.T19Rollback": "destructive migration rollback of the run database; must run "
                                                     "last; no service code path",
    "service.tests.test_db_wr7_amendment.WR7_AmendmentValidation": "non-effective W-R7 experiment (amendment-"
                                                                  "dependent; T45/T47 pending); test-support code",
    "service.tests.test_db_wr7_a1r2.A1r2_Classification": "non-effective W-R7 experiment (pure classification)",
    "service.tests.test_db_wr7_a1r2.A1r2_Validation": "non-effective W-R7 experiment",
    "service.tests.test_db_wr7_a1r3.A1r3_Classification": "non-effective W-R7 experiment (pure classification)",
    "service.tests.test_db_wr7_a1r3.A1r3_Validation": "non-effective W-R7 experiment",
    "service.tests.test_db_t46_s4.T46_Successor": "catalog inventory comparison (T46, BLOCKED); queries only, no "
                                                 "service code path emits",
    "service.tests.test_db_t46_s5.T46_ExpectedSurface": "catalog inventory comparison (T46, BLOCKED); queries only",
    "service.tests.test_db_inventory.T46_Inventory": "catalog inventory comparison; queries only",
    "service.tests.test_db_s5_restart.T36_ProcessRestart": "runs the service in separate processes killed with "
                                                           "SIGKILL: their streams are not visible to an in-process "
                                                           "capture (residual; process streams are U03-T39's scope; "
                                                           "their actual-process evidence is T36's own run record, "
                                                           "s5_t36_process_restart.json, and the T39 driver's container logs)",
    "service.tests.test_t47_traceability.T47_Traceability": "static traceability table; executes no service code",
    "service.tests.test_static_startup.T20_StaticImports": "static source inspection in subprocess probes; no "
                                                          "service request or refusal path",
}


def derived_population(loader=None) -> list:
    """Every TestCase class id of every `service.tests.test_*` module, sorted."""
    import importlib
    import inspect
    loader = loader or unittest.TestLoader()
    here = pathlib.Path(__file__).parent
    out = []
    for path in sorted(here.glob("test_*.py")):
        mod = importlib.import_module(f"service.tests.{path.stem}")
        for name, obj in vars(mod).items():
            if (inspect.isclass(obj) and issubclass(obj, unittest.TestCase) and obj.__module__ == mod.__name__
                    and loader.getTestCaseNames(obj)):
                out.append(f"{mod.__name__}.{name}")
    return sorted(out)


def swept_population() -> list:
    return [c for c in derived_population() if c not in EXCLUDED]


# S5 hand-picked list, retained for the record and asserted to be covered by the derived population.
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


_RESPONSES: list = []   # every ASGI response message U03Service emits while a swept test runs (S6)


@contextlib.contextmanager
def _response_tap():
    """S6: records every message the ASGI application sends, whoever calls it (TestClient-free in-process calls,
    the tests' own send collectors, the integrated stack). The application's behaviour is unchanged."""
    from service import app as appmod
    orig = appmod.U03Service.__call__

    async def tapped(self, scope, receive, send):
        cur: dict = {"path": scope.get("path"), "method": scope.get("method")}

        async def tap_send(msg):
            if msg["type"] == "http.response.start":
                cur["status"], cur["headers"], cur["body"] = msg.get("status"), list(msg.get("headers", ())), b""
                _RESPONSES.append(cur)
            elif msg["type"] == "http.response.body":
                cur["body"] = cur.get("body", b"") + msg.get("body", b"")
            await send(msg)
        return await orig(self, scope, receive, tap_send)
    with mock.patch.object(appmod.U03Service, "__call__", tapped):
        yield


# S7 (S6 split review, T15): the oracle is tied to an INDEPENDENT statement of the accepted behaviour, not to the
# implementation's own tables. AT-04 path operations and their single permitted method (U03 r7 AT-04; the 405 +
# Allow + invalid_request rendering is AT-04-M1 r3, PROPOSED in Draft PR #41 and NOT effective until the Human
# Owner merges it: 405 responses are therefore counted separately in the report, `at04_405_responses`).
AT04_PERMITTED = {"/v1/auth/start/en": b"POST", "/v1/auth/start/th": b"POST", "/v1/auth/callback": b"GET"}
PRIVACY_HEADERS = {b"cache-control": b"no-store", b"referrer-policy": b"no-referrer",
                   b"content-type": b"application/json"}
AT04_EFFECTIVITY = "AT-04-M1 r3 PROPOSED (Draft PR #41, not merged): 405 accepted only on the exact AT-04 paths"
_SEEN_REFS: set = set()     # request_ref freshness across the whole sweep (S7)


class DuplicateKey(ValueError):
    pass


def _strict_object(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise DuplicateKey("duplicate key")
    return dict(pairs)


def response_violations(responses: list, seen_refs: set | None = None) -> list:
    """S6 response oracle for U03-T15, tightened in S7. Every error response (status >= 400) must be:
    - exactly the frozen `Post30SafeError.v1` envelope: the four fields in order, every value a string, no duplicate
      key (a duplicate is rejected by the parser, before any field comparison), a fixed message for a known code;
    - a well-formed request_ref that is FRESH: never seen before in this sweep;
    - the status of the frozen table, or 405 only for a wrong method on an exact AT-04 path, with `invalid_request`
      and exactly one `Allow` equal to that path's single permitted method;
    - carrying exactly one each of the privacy/content headers (`Cache-Control: no-store`,
      `Referrer-Policy: no-referrer`, `Content-Type: application/json`), an exact Content-Length, no Set-Cookie
      and no forbidden class in any header.
    Success responses legitimately carry the session cookie and are out of scope."""
    import json
    import re
    from service.principal.errors import FIELDS, MESSAGES, STATUS
    seen_refs = _SEEN_REFS if seen_refs is None else seen_refs
    out = []
    for r in responses:
        status = r.get("status")
        if status is None or status < 400:
            continue
        path, method = str(r.get("path")), r.get("method")
        where = f"{method} {path[:40]} {status}"
        hdrs = r.get("headers", [])
        raw_body = r.get("body", b"")
        if any(k == b"set-cookie" for k, _ in hdrs):
            out.append(where + ": Set-Cookie on an error")
        for name, value in PRIVACY_HEADERS.items():
            got = [v for k, v in hdrs if k == name]
            if got != [value]:
                out.append(where + f": header {name.decode()} is {got!r}, expected exactly [{value!r}]")
        clen = [v for k, v in hdrs if k == b"content-length"]
        if clen != [str(len(raw_body)).encode()]:
            out.append(where + ": Content-Length is not exactly the body length")
        htext = "\n".join(k.decode("latin-1") + ": " + v.decode("latin-1") for k, v in hdrs)
        if t15.scan(htext):
            out.append(where + f": header hit {t15.scan(htext)}")
        try:
            body = json.loads(raw_body, object_pairs_hook=_strict_object)
        except DuplicateKey:
            out.append(where + ": duplicate key in the JSON envelope")
            continue
        except ValueError:
            out.append(where + ": body is not the JSON envelope")
            continue
        if not isinstance(body, dict) or tuple(body) != FIELDS or body.get("schema") != "post30.error.v1":
            out.append(where + ": not exactly the envelope fields")
            continue
        if not all(isinstance(v, str) for v in body.values()):
            out.append(where + ": an envelope value is not a string")
            continue
        code = body["code"]
        allow = [v for k, v in hdrs if k == b"allow"]
        if code not in MESSAGES or body["message"] != MESSAGES[code]:
            out.append(where + ": unknown code or non-fixed message")
        elif status == 405:
            permitted = AT04_PERMITTED.get(path)
            if permitted is None:
                out.append(where + ": 405 outside the exact AT-04 paths")
            elif code != "invalid_request":
                out.append(where + ": 405 without invalid_request")
            elif str(method).encode() == permitted:
                out.append(where + ": 405 for the permitted method")
            elif allow != [permitted]:
                out.append(where + f": Allow is {allow!r}, expected exactly [{permitted!r}]")
        elif STATUS[code] != status:
            out.append(where + f": status {status} not the frozen mapping of {code}")
        if status != 405 and allow:
            out.append(where + ": Allow outside the AT-04 405")
        ref = body.get("request_ref")
        if not re.fullmatch(r"[A-Za-z0-9_-]{22}", ref):
            out.append(where + ": malformed request_ref")
        elif ref in seen_refs:
            out.append(where + ": request_ref reused (not fresh)")
        else:
            seen_refs.add(ref)
    return out


class _PerTest(unittest.TestResult):
    """Opens a fresh capture at each test start and scans it at each test stop; S6: also checks every error
    response the application sent during the test (response oracle)."""

    def __init__(self) -> None:
        super().__init__()
        self.per: dict = {}
        self._cm = None
        self._box = None

    def startTest(self, test) -> None:
        super().startTest(test)
        _RESPONSES.clear()
        self._cm = t15.capture()
        self._box = self._cm.__enter__()

    def stopTest(self, test) -> None:
        self._cm.__exit__(None, None, None)
        errors = [r for r in _RESPONSES if (r.get("status") or 0) >= 400]
        self.per[test.id()] = {"hits": t15.scan(self._box["text"]), "log_records": len(self._box["log"]),
                               "stdout_bytes": len(self._box["stdout"]), "stderr_bytes": len(self._box["stderr"]),
                               "responses": len(_RESPONSES), "error_responses": len(errors),
                               "at04_405_responses": sum(1 for r in errors if r.get("status") == 405),
                               "response_violations": response_violations(_RESPONSES)}
        _RESPONSES.clear()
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
        targets = swept_population()
        report: dict = {"population": "every TestCase class of service.tests.test_* minus EXCLUDED (S6)",
                        "targets": targets, "excluded": EXCLUDED, "tests": {}, "fixtures": {}, "failures": [],
                        "skipped": []}
        prev = os.environ.get("DPT_EVIDENCE_DIR")
        if prev:
            sub = pathlib.Path(prev, "t15_sweep")
            sub.mkdir(exist_ok=True)
            os.environ["DPT_EVIDENCE_DIR"] = str(sub)
        _SEEN_REFS.clear()
        report["at04_effectivity"] = AT04_EFFECTIVITY
        try:
            groups: dict = {}
            for name in targets:                              # one run per class: its fixtures run once
                groups.setdefault(".".join(name.split(".")[:4]), []).append(name)
            for name, names in groups.items():
                suite = loader.loadTestsFromNames(names)
                result = _PerTest()
                with t15.capture() as whole, _ledger_oracle(), _response_tap():  # class fixtures included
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
        report["response_violations"] = {k: v["response_violations"] for k, v in report["tests"].items()
                                         if v["response_violations"]}
        report["error_responses_checked"] = sum(v["error_responses"] for v in report["tests"].values())
        report["responses_seen"] = sum(v["responses"] for v in report["tests"].values())
        report["at04_405_responses"] = sum(v.get("at04_405_responses", 0) for v in report["tests"].values())
        report["distinct_request_refs"] = len(_SEEN_REFS)
        report["classes_run"] = sorted(report.get("runs", {}))
        evidence("s6_t15_sweep.json", report)
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["with_hits"], {})
        self.assertEqual(report["fixture_hits"], {})
        self.assertEqual(report["response_violations"], {})
        self.assertEqual(sorted({".".join(t.split(".")[:4]) for t in report["tests"]}), sorted(targets))
        self.assertGreater(report["error_responses_checked"], 0)


class T15_Population(unittest.TestCase):
    """S6: the swept population is derived, not selected; exclusions are explicit and current."""

    def test_population_is_derived_and_exclusions_are_current(self):
        pop = derived_population()
        stale = sorted(set(EXCLUDED) - set(pop))
        self.assertEqual(stale, [], "an exclusion names no existing test class")
        swept = swept_population()
        self.assertTrue(set(NEGATIVE_CLASSES()) <= set(swept), sorted(set(NEGATIVE_CLASSES()) - set(swept)))
        for must in ("service.tests.test_oidc_proof.FullProof", "service.tests.test_h1_backchannel.H1Demonstration",
                     "service.tests.test_s6_callback_publication.S6_PublicationBoundary"):
            self.assertIn(must, swept)
        for name, why in EXCLUDED.items():
            self.assertTrue(why.strip(), name)

    def test_response_oracle_detects_each_violation(self):
        """Negative controls for the S6 response oracle, extended in S7: exact AT-04 405 paths/methods/Allow,
        duplicate keys, non-string values, request_ref freshness, privacy headers and Content-Length."""
        import json as _j
        from service.principal.errors import error_body

        def resp(status, code, *, path="/v1/session", method="GET", extra=(), drop=(), body=None, ref=None):
            payload = error_body(code)
            if ref is not None:
                payload["request_ref"] = ref
            raw = body if body is not None else _j.dumps(payload, separators=(",", ":")).encode()
            hdrs = [(b"cache-control", b"no-store"), (b"referrer-policy", b"no-referrer"),
                    (b"content-type", b"application/json"), (b"content-length", str(len(raw)).encode())]
            hdrs = [h for h in hdrs if h[0] not in drop] + list(extra)
            return {"status": status, "path": path, "method": method, "headers": hdrs, "body": raw}

        def ok(r):
            self.assertEqual(response_violations([r], set()), [], r)

        def bad(r):
            self.assertNotEqual(response_violations([r], set()), [], r)
        good = resp(401, "authentication_required")
        ok(good)
        bad(dict(good, headers=good["headers"] + [(b"set-cookie", b"__Host-dpt-session=x")]))
        bad(resp(401, "authentication_required",
                 body=_j.dumps({**error_body("authentication_required"), "detail": "x"}).encode()))
        bad(dict(good, status=403))
        bad(dict(good, headers=good["headers"] + [(b"x-debug", b"SQLSTATE 28P01")]))
        # S7 privacy headers and Content-Length
        bad(resp(401, "authentication_required", drop=(b"cache-control",)))
        bad(resp(401, "authentication_required", drop=(b"referrer-policy",)))
        bad(resp(401, "authentication_required", extra=[(b"cache-control", b"no-store")]))   # duplicated
        bad(dict(good, headers=[h for h in good["headers"] if h[0] != b"content-length"]
                 + [(b"content-length", b"1")]))
        # S7 duplicate keys (rejected before field comparison) and non-string values
        dup = (b'{"schema":"post30.error.v1","code":"authentication_required","message":"x",'
               b'"request_ref":"AAAAAAAAAAAAAAAAAAAAAA","code":"authentication_required"}')
        self.assertIn("duplicate key", " ".join(response_violations([resp(401, "authentication_required",
                                                                          body=dup)], set())))
        nonstr = {**error_body("authentication_required"), "request_ref": 12345}
        bad(resp(401, "authentication_required", body=_j.dumps(nonstr).encode()))
        # S7 request_ref freshness: the same ref twice in one sweep
        seen: set = set()
        r1 = resp(401, "authentication_required", ref="B" * 22)
        self.assertEqual(response_violations([r1], seen), [])
        self.assertIn("request_ref reused", " ".join(response_violations([r1], seen)))
        # S7 exact AT-04: 405 only for a wrong method on the three paths, with exactly one exact Allow
        for path, permitted, wrong in (("/v1/auth/callback", b"GET", "POST"),
                                       ("/v1/auth/start/en", b"POST", "GET"), ("/v1/auth/start/th", b"POST", "PUT")):
            ok(resp(405, "invalid_request", path=path, method=wrong, extra=[(b"allow", permitted)]))
            bad(resp(405, "invalid_request", path=path, method=wrong))                                 # no Allow
            bad(resp(405, "invalid_request", path=path, method=wrong, extra=[(b"allow", b"GET, POST")]))
            bad(resp(405, "invalid_request", path=path, method=wrong,
                     extra=[(b"allow", permitted), (b"allow", permitted)]))                              # two Allow
            bad(resp(405, "invalid_request", path=path, method=permitted.decode(), extra=[(b"allow", permitted)]))
            bad(resp(405, "authentication_required", path=path, method=wrong, extra=[(b"allow", permitted)]))
        bad(resp(405, "invalid_request", path="/v1/session", method="POST", extra=[(b"allow", b"GET")]))
        bad(resp(405, "invalid_request", path="/v1/auth/callback/x", method="POST", extra=[(b"allow", b"GET")]))
        bad(resp(401, "authentication_required", extra=[(b"allow", b"GET")]))                    # Allow off 405


def NEGATIVE_CLASSES() -> list:
    return sorted({".".join(n.split(".")[:4]) for n in NEGATIVE})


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
