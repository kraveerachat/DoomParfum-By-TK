# U03 provisioning templates (disposable test database only)

**Status: DISPOSABLE ONLY. Live execution is NOT AUTHORIZED.**

These files are exercised only by the disposable test environment (`service/compose.yaml`) under
IMP-APP-01. Running any of them against a live PostgreSQL server needs separate Owner authorization,
and these gates must be met first:

- **C-PUBLIC-H**: live provisioning is BLOCKED by the raw-credential residuals R-2 and R-3 of U03 r7 §7.6 (E19).
- **C-REVAL**: read-only revalidation of the live database (U03 r7 §7.5; PR-7).
- **PR-8**: PostgreSQL ≥ 16.16.
- **E14**: the `pg_hba` restriction that limits application LOGINs to the DoomParfum database.
- **C-PROV**: the operator ledger, restore quarantine and the W-R7 operator procedure.

| File | Purpose | Used by |
|---|---|---|
| `provision_subject.sql` | Creates one per-subject LOGIN as `NOLOGIN` (generation 1, connection limit 9, SCRAM verifier only). Grants the group `WITH INHERIT TRUE, SET FALSE, ADMIN FALSE`, then adds one `dpt.users` row and one `user_private` scope. | U03-T18 and every DB test |
| `deprovision_subject.sql` | Makes the LOGIN `NOLOGIN`, terminates its backends (operator T2), revokes the group and drops the role. The user row and scope are kept, because data retention is not a U03 decision. | U03-T19 |
| `rollback_009.sql` | Reverses migration 009. It refuses while any member remains, then removes only the group and its two grants. | U03-T19 |

The variables use psql syntax (`:"login"` for the identifier, `:'login'` and `:'verifier'` for
literals). The disposable harness (`service/tests/support/dbharness.py`) renders them as quoted values.
A cleartext secret never appears in SQL: the harness sends only the SCRAM-SHA-256 verifier.

Activation (R7 and R8, U03 r7 §5A) is the operator's procedure, not a script here. In the disposable
tests it is exercised by `service/tests/test_db_iv1.py`, including the measured IV-1 premise.
