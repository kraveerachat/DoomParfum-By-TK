"""A1-core test-oracle LOW residuals (S9; Post-PR42 consolidated review, "A1-core test evidence"):
* size boundaries bound independently to the frozen U03 r7 §6 limits (literal values from the contract table, not
  read back from the implementation), at exactly the limit and one byte over;
* value snapshots of mutable state (a deep value rendering, so an in-place mutation of a held object is seen,
  which an identity-keyed `dict(...)` copy cannot show);
* explicit admission, query-parser, lookup (`classify`) and provider-hook spies on a valid-shaped matched
  callback, contrasting a malformed transaction cookie with the well-formed one: admission and the (side-effect
  free) query parser run in both; the transaction lookup and the provider hook run only with the usable cookie,
  and the malformed case converts exactly one slot to a failure.
Claims are limited to these assertions."""
from __future__ import annotations

import asyncio
import contextlib
import json
import unittest
from unittest import mock

from service import app as appmod
from service.principal import oidc as O
from service.principal.errors import STATUS
from service.tests import test_oidc_routes as R

# U03 r7 §6 admission table (frozen): request target <= 2048 B; headers <= 16384 B; cookie <= 4096 B.
FROZEN_TARGET, FROZEN_HEADERS, FROZEN_COOKIE = 2048, 16384, 4096


def value_snapshot(obj, depth=0):
    """A deep value rendering of state: dicts and objects by their contents, recursively (bounded)."""
    if depth > 6:
        return repr(obj)
    if isinstance(obj, (str, bytes, int, float, bool, type(None))):
        return obj
    if isinstance(obj, dict):
        return tuple(sorted((repr(k), value_snapshot(v, depth + 1)) for k, v in obj.items()))
    if isinstance(obj, (list, tuple, set, frozenset)):
        items = [value_snapshot(v, depth + 1) for v in obj]
        return tuple(sorted(items, key=repr)) if isinstance(obj, (set, frozenset)) else tuple(items)
    if hasattr(obj, "__dict__"):
        return (type(obj).__name__, value_snapshot(vars(obj), depth + 1))
    if hasattr(obj, "__slots__"):
        return (type(obj).__name__, tuple((s, value_snapshot(getattr(obj, s, None), depth + 1))
                                          for s in obj.__slots__))
    return repr(obj)


def state_values(e):
    a = e.authority
    return value_snapshot({"tx_rows": e.tx.rows, "outstanding": e.tx.admission.outstanding,
                           "failures": e.tx.admission.failures, "records": e.tx.records,
                           "sessions": a.sessions._by_verifier, "audit": list(a.audit._ring),
                           "bindings": a.bindings, "leases": a.leases, "auth_records": a.records,
                           "epochs": a.epochs, "refusals": a.confirm_refusals})


def status_of(app, method, path, headers=(), query=b""):
    return asyncio.run(R.acall(app, method, path, headers, query=query))[0]


class S9_FrozenSizeBoundaries(unittest.TestCase):
    def test_implementation_constants_equal_the_frozen_contract(self):
        self.assertEqual((appmod.MAX_TARGET, appmod.MAX_HEADERS, appmod.MAX_COOKIE),
                         (FROZEN_TARGET, FROZEN_HEADERS, FROZEN_COOKIE))

    def test_target_boundary(self):
        e = R.Env()
        base = "/v1/x"
        at = base + "a" * (FROZEN_TARGET - len(base))
        self.assertEqual(len(at.encode()), FROZEN_TARGET)
        self.assertEqual(status_of(e.app, "GET", at), STATUS["unavailable"])        # passed size, then not a route
        self.assertEqual(status_of(e.app, "GET", at + "a"), STATUS["invalid_request"])

    def test_header_boundary(self):
        e = R.Env()

        def hdrs(total):
            pad = total - (len(b"x-pad") + 4)
            return [(b"x-pad", b"p" * pad)]
        self.assertEqual(sum(len(k) + len(v) + 4 for k, v in hdrs(FROZEN_HEADERS)), FROZEN_HEADERS)
        self.assertNotEqual(status_of(e.app, "GET", "/v1/session", hdrs(FROZEN_HEADERS)), STATUS["invalid_request"])
        self.assertEqual(status_of(e.app, "GET", "/v1/session", hdrs(FROZEN_HEADERS + 1)), STATUS["invalid_request"])

    def test_cookie_boundary(self):
        e = R.Env()

        def ck(n):
            return [(b"cookie", b"a=" + b"c" * (n - 2))]
        self.assertNotEqual(status_of(e.app, "GET", "/v1/session", ck(FROZEN_COOKIE)), STATUS["invalid_request"])
        self.assertEqual(status_of(e.app, "GET", "/v1/session", ck(FROZEN_COOKIE + 1)), STATUS["invalid_request"])


class S9_ValueSnapshots(unittest.TestCase):
    def test_value_snapshot_sees_in_place_mutation_that_identity_copy_misses(self):
        e = R.Env()
        e.sign_in()
        rec = next(iter(e.tx.records.values()))
        identity_before, values_before = dict(e.tx.records), state_values(e)
        old = rec.state
        rec.state = "MUTATED-IN-PLACE"
        try:
            self.assertEqual(dict(e.tx.records), identity_before)       # the identity copy cannot see it
            self.assertNotEqual(state_values(e), values_before)          # the value snapshot does
        finally:
            rec.state = old

    def test_405_leaves_state_values_unchanged(self):
        e = R.Env()
        txn, q = e.sign_in()
        before = state_values(e)
        status, _h, _b = asyncio.run(R.acall(e.app, "POST", "/v1/auth/callback",
                                             [(b"cookie", b"__Host-dpt-txn=" + txn.encode())], query=q))
        self.assertEqual(status, 405)
        self.assertEqual(state_values(e), before)


class S9_QueryParserAndAdmissionSpies(unittest.TestCase):
    @contextlib.contextmanager
    def spies(self, e):
        calls = []

        def spy(name, real):
            def wrapper(*a, **k):
                calls.append(name)
                return real(*a, **k)
            return wrapper

        async def aspy_discovery(*a, _real=e.tx.cache.ensure_discovery, **k):
            calls.append("provider.ensure_discovery")
            return await _real(*a, **k)
        with mock.patch.object(O, "parse_callback_params", spy("parse_callback_params", O.parse_callback_params)), \
                mock.patch.object(e.tx.admission, "admit_callback", spy("admit_callback", e.tx.admission.admit_callback)), \
                mock.patch.object(e.tx, "classify", spy("classify", e.tx.classify)), \
                mock.patch.object(e.tx.cache, "ensure_discovery", aspy_discovery):
            yield calls

    def run_callback(self, e, cookie, q):
        hdrs = [(b"cookie", cookie)]
        return asyncio.run(R.acall(e.app, "GET", "/v1/auth/callback", hdrs, query=q))

    def test_malformed_cookie_is_admitted_but_never_reaches_lookup_or_provider(self):
        e = R.Env()
        txn, q = e.sign_in()                                               # a valid-shaped, matched callback
        dup = b"__Host-dpt-txn=" + txn.encode() + b"; __Host-dpt-txn=" + txn.encode()
        failures_before = e.tx.admission.failures
        with self.spies(e) as calls:
            status, _h, body = self.run_callback(e, dup, q)
        self.assertEqual(calls, ["admit_callback", "parse_callback_params"])  # admitted; no lookup, no provider
        self.assertNotEqual(status, 200)
        self.assertEqual(json.loads(body)["schema"], "post30.error.v1")      # the closed public envelope
        self.assertEqual(e.tx.admission.failures, failures_before + 1)      # exactly one slot converted
        self.assertEqual(e.tx.admission.outstanding, 0)

    def test_control_well_formed_cookie_reaches_the_query_parser(self):
        e = R.Env()
        txn, q = e.sign_in()
        with self.spies(e) as calls:
            status, _h, _b = self.run_callback(e, b"__Host-dpt-txn=" + txn.encode(), q)
        self.assertEqual(calls[:3], ["admit_callback", "parse_callback_params", "classify"])
        self.assertIn("provider.ensure_discovery", calls)                     # the matched transaction proceeds
        self.assertEqual(e.tx.admission.outstanding, 0)


if __name__ == "__main__":
    unittest.main()
