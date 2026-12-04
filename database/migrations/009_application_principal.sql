-- IMP-APP-01 (U03 r7 §7.3). Additive only; migrations 001-008 are unchanged.
-- One NOLOGIN group role for application reading. It is granted membership in no role, owns nothing,
-- holds no table, view, column, sequence or dpt_public privilege, and matches no row-security policy
-- (every read policy of 007 names dpt_runtime/dpt_curator only), so it reads zero rows (G1 M5, M13).
-- Per-subject LOGIN roles are provisioning (PR-6), not part of this migration; they are granted this
-- group WITH INHERIT TRUE, SET FALSE, ADMIN FALSE (PostgreSQL 16 grant options).
-- No function is created here, so no SECURITY DEFINER function is added (§7.3 hygiene).
DO $$ BEGIN
 IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname='dpt_catalogue_reader') THEN
  CREATE ROLE dpt_catalogue_reader NOLOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
 END IF;
END $$;
-- An existing role of that name must already have exactly the required attributes (no silent repair).
DO $$ BEGIN
 IF EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname='dpt_catalogue_reader'
            AND (rolcanlogin OR rolsuper OR rolbypassrls OR rolcreatedb OR rolcreaterole OR rolreplication)) THEN
  RAISE EXCEPTION 'dpt_catalogue_reader exists with unexpected attributes';
 END IF;
 IF EXISTS (SELECT FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles g ON g.oid=m.member
            WHERE g.rolname='dpt_catalogue_reader') THEN
  RAISE EXCEPTION 'dpt_catalogue_reader must not be a member of any role';
 END IF;
END $$;
-- Needed by the U03 per-connection admission check "principal_id() returns the bound actor" (§7.4).
GRANT USAGE ON SCHEMA dpt_guard TO dpt_catalogue_reader;
GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_catalogue_reader;
