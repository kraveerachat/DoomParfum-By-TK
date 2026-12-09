-- IMP-APP-01 (U03 r7 §7.3). Additive only; migrations 001-008 are unchanged.
-- One NOLOGIN group role for application reading. It is granted membership in no role, owns nothing,
-- holds no table, view, column, sequence or dpt_public privilege, and matches no row-security policy
-- (every read policy of 007 names dpt_runtime/dpt_curator only), so it reads zero rows (G1 M5, M13).
-- Per-subject LOGIN roles are provisioning (PR-6), not part of this migration; they are granted this
-- group WITH INHERIT TRUE, SET FALSE, ADMIN FALSE (PostgreSQL 16 grant options).
-- No function is created here, so no SECURITY DEFINER function is added (§7.3 hygiene).
-- A pre-existing role of that name is never adopted (S4, independent review R1): whatever its attributes,
-- memberships, members, ownership, privileges or settings, it is unintended state, so the migration fails
-- and nothing is changed (the runner applies each file in one transaction). No silent repair.
DO $$ BEGIN
 IF EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname='dpt_catalogue_reader') THEN
  RAISE EXCEPTION 'dpt_catalogue_reader already exists: pre-existing role state is not adopted';
 END IF;
END $$;
CREATE ROLE dpt_catalogue_reader NOLOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
-- Needed by the U03 per-connection admission check "principal_id() returns the bound actor" (§7.4).
GRANT USAGE ON SCHEMA dpt_guard TO dpt_catalogue_reader;
GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_catalogue_reader;
