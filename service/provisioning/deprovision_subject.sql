-- Deprovision one application LOGIN (rollback rehearsal step before rollback_009.sql).
-- DISPOSABLE TEST DATABASE ONLY. Order: NOLOGIN first (durable disable), the operator's backend fence
-- (T2: terminate any backend of the LOGIN), then the membership and the role.
-- The dpt.users row and its user_private scope are NOT removed: data retention is not a U03 decision.
BEGIN;
ALTER ROLE :"login" NOLOGIN;
SELECT pg_catalog.pg_terminate_backend(a.pid) FROM pg_catalog.pg_stat_activity a WHERE a.usename = :'login';
REVOKE dpt_catalogue_reader FROM :"login";
DROP ROLE :"login";
COMMIT;
