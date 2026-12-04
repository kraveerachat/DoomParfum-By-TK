-- U03 r7 PR-6 provisioning template (U03-T18). DISPOSABLE TEST DATABASE ONLY.
-- Live execution is NOT AUTHORIZED: C-PUBLIC-H BLOCKS live provisioning, and C-REVAL, C-PROV and the
-- pg_hba restriction (E14) are prerequisites. See README.md in this directory.
--
-- Variables (psql syntax; the disposable harness renders them as quoted literals/identifiers):
--   :"login"     per-subject LOGIN name, dpta_[a-z2-7]{16,32}
--   :'login'     the same name as a literal (dpt.users.auth_subject = session_user)
--   :'verifier'  SCRAM-SHA-256 verifier computed by the operator's tooling; never a cleartext password
--
-- The LOGIN is created NOLOGIN with credential generation 1 and an activation record DISABLED. The first
-- activation is the operator's R7 and R8 (§5A initial activation; W-R7 with t_N = this creation).
BEGIN;
CREATE ROLE :"login" NOLOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION INHERIT
  CONNECTION LIMIT 9 PASSWORD :'verifier';
GRANT dpt_catalogue_reader TO :"login" WITH INHERIT TRUE, SET FALSE, ADMIN FALSE;
INSERT INTO dpt.users(auth_subject) VALUES (:'login');
INSERT INTO dpt.access_scopes(kind, owner_user_id)
  SELECT 'user_private', u.id FROM dpt.users u WHERE u.auth_subject = :'login';
COMMIT;
