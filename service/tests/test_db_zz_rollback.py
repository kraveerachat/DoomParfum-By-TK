"""U03-T19 rollback rehearsal (runs last: module name sorts after every other DB module).
Deprovision every application LOGIN, run the reverse of 009, compare the catalog fingerprint of the
001-008 objects with the one captured just before 009 was applied, then re-apply 009 and compare with
the post-009 state (without members). Disposable database only."""
from __future__ import annotations

import pathlib
import unittest

import psycopg
from psycopg import sql

from service.tests.support.dbharness import GROUP, Cluster, catalog_fingerprint, evidence, requires_db

ROLLBACK = pathlib.Path("/app/service/provisioning/rollback_009.sql")


@requires_db
class T19Rollback(unittest.TestCase):
    def test_T19_reverse_migration(self):
        cl = Cluster().ensure()
        self.assertIsNotNone(Cluster.fingerprint_before_009)
        with cl.admin() as c:
            logins = sorted({r[0] for r in c.execute(
                "SELECT r.rolname::text FROM pg_auth_members m JOIN pg_roles r ON r.oid=m.member"
                " JOIN pg_roles g ON g.oid=m.roleid WHERE g.rolname=%s"
                " UNION SELECT rolname::text FROM pg_roles WHERE rolname LIKE 'dpta\\_%%'", (GROUP,))})
            for helper in ("u03_mid_role", "u03_other_role"):  # test-only helper roles of U03-T01
                if c.execute("SELECT 1 FROM pg_roles WHERE rolname=%s", (helper,)).fetchone():
                    c.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(helper)))
        refused_with_members = False
        if logins:
            with cl.admin() as c:
                try:
                    c.execute(ROLLBACK.read_text())
                except psycopg.Error:
                    refused_with_members = True
        for login in logins:
            cl.run_script("deprovision_subject.sql", login=login)
        with cl.admin() as c:
            after_009 = catalog_fingerprint(c)  # 001-009 with no member
            c.execute(ROLLBACK.read_text())
            c.execute("DELETE FROM dpt_ops.schema_migrations WHERE name LIKE '009%%'")
            rolled_back = catalog_fingerprint(c)
            group_left = c.execute("SELECT count(*) FROM pg_roles WHERE rolname=%s", (GROUP,)).fetchone()[0]
            cl.migrate(c)  # re-apply 009 through the same runner
            reapplied = catalog_fingerprint(c)
        before = Cluster.fingerprint_before_009
        diff = sorted(k for k in before["json"] if before["json"][k] != rolled_back["json"].get(k))
        evidence("t19_rollback.json", {
            "deprovisioned_logins": len(logins), "rollback_refused_while_members_remained": refused_with_members,
            "fingerprint_before_009": before["sha256"], "fingerprint_after_009_no_members": after_009["sha256"],
            "fingerprint_after_rollback": rolled_back["sha256"], "fingerprint_after_reapply": reapplied["sha256"],
            "differing_sections_after_rollback": diff})
        self.assertTrue(refused_with_members or not logins)
        self.assertEqual(group_left, 0)
        self.assertEqual(diff, [])
        self.assertEqual(rolled_back["sha256"], before["sha256"])
        self.assertEqual(reapplied["sha256"], after_009["sha256"])


if __name__ == "__main__":
    unittest.main()
