"""Service side of U03-T36 / T37 (§5A activation records, snapshot states, atomic promotion; I-ROT R-m,
R-n, R-p, R-q). Real read-only mounts in a temporary directory; runs as the non-root test user."""
from __future__ import annotations

import json
import os
import shutil
import stat
import tempfile
import unittest

from service.principal.activation import ActivationManager, scope_digest

LOGIN = "dpta_abcdefghijklmnop"
REFS = ["scope-1", "scope-2"]
SECRET = "S" * 43


def binding(**over):
    b = {"schema": "dpt.binding.v1", "binding_version": 1, "issuer": "https://idp.test/realms/dpt",
         "subject": "synthetic-sub", "actor_ref": "00000000-0000-0000-0000-000000000001", "login": LOGIN,
         "role_oid": 16500, "credential_generation": 1, "scope_refs": REFS, "scope_digest": scope_digest(REFS)}
    b.update(over)
    return b


def activation(**over):
    a = {"schema": "dpt.activation.v1", "record_version": 1, "binding_version": 1, "login": LOGIN,
         "role_oid": 16500, "credential_generation": 1, "scope_digest": scope_digest(REFS), "state": "ACTIVE",
         "marker": {"kind": "initial", "evidence": {"r7_zero_backends": "ledger:r7-1", "r8_probe": "ledger:r8-1",
                                                    "ledger": "ledger:1"}, "recorded_at": "2026-12-04T15:00:00Z"}}
    a.update(over)
    return a


@unittest.skipIf(os.geteuid() == 0 if hasattr(os, "geteuid") else True, "needs a non-root POSIX user (container)")
class T37_Activation(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.dir = os.path.join(self.root, LOGIN)
        os.mkdir(self.dir)
        self.mgr = ActivationManager(self.root, LOGIN)

    def tearDown(self):
        os.chmod(self.dir, 0o700)
        for name in os.listdir(self.dir):
            os.chmod(os.path.join(self.dir, name), 0o600)
        shutil.rmtree(self.root)

    def mount(self, b=None, a=None, secrets=None, raw_activation=None, writable=False):
        os.chmod(self.dir, 0o700)
        for name in os.listdir(self.dir):
            os.chmod(os.path.join(self.dir, name), 0o600)
            os.remove(os.path.join(self.dir, name))
        files = {"binding.json": json.dumps(b if b is not None else binding()).encode()}
        if raw_activation is not None:
            files["activation.json"] = raw_activation
        elif a is not False:
            files["activation.json"] = json.dumps(a if a is not None else activation()).encode()
        for gen, value in (secrets if secrets is not None else {1: SECRET}).items():
            files[f"credential.{gen}"] = value.encode()
        for name, data in files.items():
            path = os.path.join(self.dir, name)
            with open(path, "wb") as fh:
                fh.write(data)
            os.chmod(path, 0o600 if writable else 0o400)
        os.chmod(self.dir, 0o700 if writable else stat.S_IRUSR | stat.S_IXUSR)

    def assertDisabled(self, reason):
        self.mgr.load()
        self.assertEqual((self.mgr.state, self.mgr.disabled_reason), ("DISABLED", reason))
        self.assertIsNone(self.mgr.verified)

    def test_valid_initial_then_promotion(self):
        self.mount()
        self.mgr.load()
        self.assertEqual(self.mgr.state, "UNVERIFIED")
        self.assertIsNone(self.mgr.verified)          # never admitted before verification
        snap = self.mgr.bootstrap_target()
        self.assertTrue(self.mgr.promote(snap.load_seq, True))
        self.assertIs(self.mgr.verified, snap)
        self.assertNotIn(SECRET, repr(snap))

    def test_Rp_superseded_snapshot_never_promoted(self):
        self.mount()
        self.mgr.load()
        first = self.mgr.bootstrap_target()
        self.mount(a=activation(record_version=2))
        self.mgr.load()                               # a reload during bootstrap verification
        self.assertFalse(self.mgr.promote(first.load_seq, True))
        self.assertEqual(self.mgr.state, "UNVERIFIED")
        self.assertTrue(self.mgr.promote(self.mgr.bootstrap_target().load_seq, True))

    def test_failed_bootstrap_disables(self):
        self.mount()
        self.mgr.load()
        self.assertFalse(self.mgr.promote(self.mgr.bootstrap_target().load_seq, False))
        self.assertEqual((self.mgr.state, self.mgr.disabled_reason), ("DISABLED", "bootstrap_failed"))

    def test_disabled_record(self):
        a = activation(state="DISABLED")
        del a["marker"]
        self.mount(a=a)
        self.assertDisabled("disabled_record")

    def test_malformed_or_missing_record_or_marker(self):
        rot = activation(marker={"kind": "rotation", "evidence": {"r7_zero_backends": "x", "r8_probe": "y",
                                                                  "ledger": "z"}, "recorded_at": "2026-12-04T15:00:00Z"})
        cases = {
            "missing_activation": dict(a=False),
            "missing_marker": dict(a={k: v for k, v in activation().items() if k != "marker"}),
            "unknown_kind": dict(a=activation(marker={**activation()["marker"], "kind": "manual"})),
            "rotation_without_r1": dict(a=rot),
            "bad_timestamp": dict(a=activation(marker={**activation()["marker"], "recorded_at": "2026-12-04 15:00"})),
            "extra_key": dict(a={**activation(), "note": "x"}),
            "duplicate_key": dict(raw_activation=b'{"schema":"dpt.activation.v1","schema":"dpt.activation.v1"}'),
            "unknown_state": dict(a=activation(state="PENDING")),
            "bad_binding_digest": dict(b=binding(scope_digest="0" * 64)),
        }
        for name, kw in cases.items():
            with self.subTest(case=name):
                self.mount(**kw)
                self.assertDisabled("format")

    def test_version_and_identity_mismatches(self):
        cases = {
            "binding_version": dict(a=activation(binding_version=2)),
            "role_oid": dict(a=activation(role_oid=16501)),
            "binding_ahead_of_secret": dict(b=binding(credential_generation=2), secrets={2: SECRET}),
            "activation_ahead_of_both": dict(a=activation(credential_generation=3), b=binding(credential_generation=2),
                                             secrets={3: SECRET}),
            "scope_digest": dict(a=activation(scope_digest=scope_digest(["scope-1"]))),
            "login": dict(a=activation(login="dpta_qqqqqqqqqqqqqqqq")),
        }
        for name, kw in cases.items():
            with self.subTest(case=name):
                self.mount(**kw)
                self.assertDisabled("mismatch")

    def test_secret_cases(self):
        self.mount(secrets={})                         # stale remount: no secret for the recorded generation
        self.assertDisabled("format")
        self.mount(a=activation(credential_generation=2), b=binding(credential_generation=2), secrets={1: SECRET})
        self.assertDisabled("format")                  # only the old generation's secret is mounted
        self.mount(secrets={1: "short"})
        self.assertDisabled("secret")

    def test_record_version_rollback_within_process(self):
        self.mount(a=activation(record_version=5))
        self.mgr.load()
        self.assertEqual(self.mgr.state, "UNVERIFIED")
        self.mount(a=activation(record_version=4))     # an older record, same generation/password/OID (r5)
        self.assertDisabled("rollback")

    def test_custody(self):
        self.mount(writable=True)                      # writable directory
        self.assertDisabled("custody")
        for name in ("binding.json", "activation.json", "credential.1"):  # read-only directory, one writable file
            with self.subTest(file=name):
                self.mount()
                path = os.path.join(self.dir, name)
                os.chmod(self.dir, 0o700)
                os.chmod(path, 0o600)
                os.chmod(self.dir, stat.S_IRUSR | stat.S_IXUSR)
                self.assertDisabled("custody")

    def test_stop_connections(self):
        self.mount()
        self.mgr.load()
        self.mgr.promote(self.mgr.bootstrap_target().load_seq, True)
        self.mgr.stop_connections()
        self.assertTrue(self.mgr.stopped)
        self.assertEqual((self.mgr.state, self.mgr.disabled_reason), ("DISABLED", "admission_check_failed"))
        self.assertIsNone(self.mgr.verified)


if __name__ == "__main__":
    unittest.main()
