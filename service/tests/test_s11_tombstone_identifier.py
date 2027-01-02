"""S11 (S10 consolidated independent review, finding S10-BE-02; SUS-1 r8 §4A AT-16, AT-20 (d), AT-11 (e)): a COMPLETED
tombstone holds only the IDENTIFIER of the session it issued, never a reference to the Session object, and an attempt
lineage holds only identifiers of sessions that revocation may still need. An authorized restart (T2a, T2) resolves
the identifier against the current session authority and revokes the session only if it is still live. Regression:
logout, expiry, restart and serial renewals; a stable identifier; lineage revocation; and no tombstone or lineage
reference to an ended (or any) Session object. Each test was first run against 2aba025 (RED where noted in the S11
report) and then against the corrected source."""
from __future__ import annotations

import dataclasses
import unittest

from service.principal import oidc as O
from service.principal import session as S
from service.tests import test_oidc_transactions as TX


def _session_objects_in(obj, seen=None) -> list:
    """Every Session object reachable from a TxnRecord or Lineage through its dataclass fields and containers."""
    seen = set() if seen is None else seen
    if id(obj) in seen:
        return []
    seen.add(id(obj))
    if isinstance(obj, S.Session):
        return [obj]
    found = []
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        for f in dataclasses.fields(obj):
            found += _session_objects_in(getattr(obj, f.name), seen)
    elif isinstance(obj, (list, tuple, set, frozenset)):
        for x in obj:
            found += _session_objects_in(x, seen)
    elif isinstance(obj, dict):
        for x in obj.values():
            found += _session_objects_in(x, seen)
    return found


def _all_refs(e) -> list:
    refs = []
    for rec in e.tx.records.values():
        refs += _session_objects_in(rec)
    return refs


def _complete(e, txn=None):
    res, h = e.start(txn=txn)
    out = e.callback(h, e.query(res.location))
    assert out.row == "T5", out.row
    return h, e.rec(h)


class S11_BE02_IdentifierOnly(unittest.TestCase):
    def test_completed_tombstone_holds_an_identifier_not_the_session(self):
        """RED at 2aba025: TxnRecord.session kept the full Session (login, subject, actor, deadlines, versions)."""
        e = TX.Env()
        _, rec = _complete(e)
        self.assertEqual(_all_refs(e), [])
        self.assertIsInstance(rec.session_id, str)
        live = e.authority.sessions.by_id(rec.session_id)
        self.assertIsNotNone(live)
        self.assertTrue(live.active)
        self.assertEqual(rec.lineage.session_ids, [rec.session_id])

    def test_identifier_is_opaque_and_stable(self):
        e = TX.Env()
        _, rec = _complete(e)
        s = e.authority.sessions.by_id(rec.session_id)
        sid = s.sid
        self.assertNotIn(sid, (s.verifier.hex(), s.login, s.actor_ref))
        e.clock.advance(1000)
        e.authority.sessions.touch(s, e.clock.now_ms())        # an idle renewal keeps the identifier
        self.assertEqual((s.sid, rec.session_id), (sid, sid))

    def test_logout_leaves_no_reference_and_restart_revokes_nothing(self):
        e = TX.Env()
        h, rec = _complete(e)
        s = e.authority.sessions.by_id(rec.session_id)
        e.authority.revoke_session(s, "logout")
        self.assertFalse(s.active)
        self.assertIsNone(e.authority.sessions.by_id(rec.session_id))   # ended: not resolvable
        self.assertEqual(_all_refs(e), [])
        gen = s.generation
        r2, _ = e.start(txn=h)
        self.assertEqual(r2.row, "T2a")
        self.assertEqual(s.generation, gen)                    # an ended session is not touched again
        self.assertEqual(_all_refs(e), [])

    def test_expiry_leaves_no_reference(self):
        e = TX.Env()
        h, rec = _complete(e)
        s = e.authority.sessions.by_id(rec.session_id)
        # the session reaches its idle expiry while the tombstone (creation + 300 s) is still retained
        s.idle_expiry = e.clock.now_ms()
        e.authority.sessions._expire_due(e.clock.now_ms())
        self.assertEqual((s.active, s.end_reason), (False, "expired"))
        self.assertIsNone(e.authority.sessions.by_id(rec.session_id))
        self.assertEqual(_all_refs(e), [])
        r2, _ = e.start(txn=h)
        self.assertEqual(r2.row, "T2a")
        self.assertEqual(_all_refs(e), [])

    def test_restart_revokes_the_live_session_through_its_identifier(self):
        e = TX.Env()
        h, rec = _complete(e)
        s = e.authority.sessions.by_id(rec.session_id)
        r2, _ = e.start(txn=h)
        self.assertEqual(r2.row, "T2a")
        self.assertFalse(s.active)                             # AT-11 (e) still holds
        self.assertEqual(s.end_reason, "signin_restart")
        self.assertIsNone(e.authority.sessions.by_id(rec.session_id))
        self.assertEqual(rec.state, O.COMPLETED)               # the tombstone itself is unchanged (AT-20 (d))
        self.assertIsInstance(rec.session_id, str)

    def test_serial_renewals_keep_only_live_identifiers(self):
        e = TX.Env()
        h, rec = _complete(e)
        lineage = rec.lineage
        ended = []
        for _ in range(20):
            e.clock.advance(1000)
            prev = e.authority.sessions.by_id(e.rec(h).session_id)
            res, h2 = e.start(txn=h)
            ended.append(prev)
            self.assertEqual(e.callback(h2, e.query(res.location)).row, "T5")
            e.tx.admission._starts._ts.clear()                 # start rate is not under test
            h = h2
        self.assertTrue(all(not s.active for s in ended))
        self.assertLessEqual(len(lineage.session_ids), 1)
        self.assertTrue(all(e.authority.sessions.by_id(i) is not None for i in lineage.session_ids))
        self.assertEqual(_all_refs(e), [])
        self.assertLessEqual(len(e.tx.records), O.MAX_RECORDS)


if __name__ == "__main__":
    unittest.main()
