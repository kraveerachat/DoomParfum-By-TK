"""U03-T47 I-ROT: named service-side tests for the rows that no other test runs as its own case (R-c, R-m, R-q).
The other I-ROT rows are mapped in test_t47_traceability.py to their existing tests (the server-side rows run in
the disposable database: test_db_rotation, test_db_integrated, test_db_admission; the activation rows in
test_activation). Deterministic: ManualClock and the publication primitive's synthetic emitter."""
from __future__ import annotations

import unittest

from service.principal import primitive as P
from service.principal.errors import SafeError
from service.tests import test_primitive as TP


class T47_IROT(TP.Base):
    def test_Rc_R2_revoke_while_lease_before_emit_body(self):
        """R-c: R2 `revoke` while a lease is held before `emit_body` → the P-2 outcome; no handoff under the old
        credential generation."""
        lease, handle, em = self.pipeline(2)                       # emit_start accepted, body not yet emitted
        self.mgr.bump(credential_generation=1)                     # the rotation's generation change (R1 (b))
        self.auth.revoke_login(self.mgr.login, "rotation")         # R2: single-step revocation
        self.assertEqual((lease.state, lease.record.state), (P.INVALIDATED, P.R_INVALIDATED))
        r = self.auth.emit_body(lease, em, b"{}")
        self.assertFalse(r.enqueued)                               # no handoff
        self.assertEqual(lease.state, P.INVALIDATED)
        self.assertFalse(self.s.active)

    def test_Rm_in_flight_admission_across_reload(self):
        """R-m: a request admitted under snapshot v while a reload installs v + 1: the snapshot becomes
        UNVERIFIED and the binding's sessions are revoked in one step; the in-flight lease fails V at its next
        step; no new admission or issuance until v + 1 is VERIFIED."""
        lease, handle, em = self.pipeline(1)                       # admitted and reserved under v
        self.auth.reload_binding(self.mgr.login)                   # v + 1 installed, UNVERIFIED
        self.assertEqual(self.mgr.state, "UNVERIFIED")
        self.assertFalse(self.s.active)                            # revoked in the reload step
        r = self.auth.emit_start(lease, em, {"handle": handle})
        self.assertFalse(r.enqueued)
        self.assertEqual(lease.state, P.INVALIDATED)
        with self.assertRaises(SafeError):
            self.auth.issue_session(self.mgr.login)                # no issuance while UNVERIFIED
        with self.assertRaises(SafeError):
            self.auth.admit(self.secret)                           # the revoked session admits nothing
        self.mgr.verify_now()                                      # v + 1 promoted
        secret, s = self.auth.issue_session(self.mgr.login)
        self.assertTrue(s.active)
        self.assertEqual(self.auth.authorize(self.auth.admit(secret)), P.AUTHORIZED)

    def test_Rq_bootstrap_gives_no_authority(self):
        """R-q: while the current snapshot is UNVERIFIED (bootstrap connection open, or checks passed but not yet
        promoted) an admission and a session issuance are both refused; after promotion both work."""
        self.mgr.load()                                            # bootstrap of the new snapshot in progress
        with self.assertRaises(SafeError):
            self.auth.issue_session(self.mgr.login)
        with self.assertRaises(SafeError):
            self.auth.admit(self.secret)
        # "checks passed, before the promotion step": the state is still UNVERIFIED.
        self.assertEqual(self.mgr.state, "UNVERIFIED")
        with self.assertRaises(SafeError):
            self.auth.issue_session(self.mgr.login)
        self.mgr.verify_now()                                      # the promotion step
        secret, s = self.auth.issue_session(self.mgr.login)
        self.assertEqual(self.auth.authorize(self.auth.admit(secret)), P.AUTHORIZED)


if __name__ == "__main__":
    unittest.main()
