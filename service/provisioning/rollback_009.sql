-- Reverse of migration 009 (U03-T19 rollback rehearsal). DISPOSABLE TEST DATABASE ONLY.
-- Removes only the group, and only after every member LOGIN has been deprovisioned. Objects of
-- migrations 001-008 are not touched.
BEGIN;
DO $$ BEGIN
 IF EXISTS (SELECT FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles g ON g.oid=m.roleid
            WHERE g.rolname='dpt_catalogue_reader') THEN
  RAISE EXCEPTION 'members remain: deprovision every application LOGIN first';
 END IF;
END $$;
REVOKE EXECUTE ON FUNCTION dpt_guard.principal_id() FROM dpt_catalogue_reader;
REVOKE USAGE ON SCHEMA dpt_guard FROM dpt_catalogue_reader;
DROP ROLE dpt_catalogue_reader;
COMMIT;
