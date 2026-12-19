---
id: IMP-APP-01-S3-T46-PACKET
project: DoomParfum By TK
type: review_packet
status: final
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, privileges, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# U03-T46 candidate: reviewer-facing binding and classification (D5)

PUBLIC_SAFE. Owner direction D5 (S3). **U03-T46 is NOT PASSED.** The candidate stays a CANDIDATE pending independent review, and **C-PUBLIC-H stays BLOCKED**. This packet binds the candidate to exact identities and classifies it for the reviewer. It is not a review, it accepts nothing, and the author cannot accept its own work. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Report: [[2026-12-06_IMP-APP-01_S3_Report]].

## 1. Binding

| Item | Value | S3 verification |
|---|---|---|
| Candidate file | `service/tests/allowlists/t46_candidate.json`, schema `dpt.t46.candidate.v1` | file SHA-256 on Git LF bytes `6c8757337d5f5b0f37ca2ea19250612af3be009e680073fe328b4a0130c5ef31` (unchanged since S2) |
| Content hash (`content_sha256`) | `9e902bade94cb0c49cd85432e11b02a3971fd06c80bf7dc415e37f84c3c1d73b` | recomputed from the content; equal. The live inventory generated in S3 run `s3db2` from a fresh disposable database gave the same hash (`test_deterministic_comparison_with_committed_candidate`: candidate = live) |
| Database image | `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` | equal to `service/compose.yaml` |
| Server version | `16.16 (Debian 16.16-1.pgdg13+1)`, `160016` | from the candidate; re-observed in the S3 runs |
| Migrations 001–009 | nine SHA-256 values recorded in the candidate's `binding.migrations` | every value equals `git show HEAD:database/migrations/<file> | sha256sum`; 001–008 are also byte-identical to `main` `31fe9ab` (`git diff 31fe9ab HEAD -- database/migrations/` shows 009 only) |
| Status string in the file | "CANDIDATE - pending independent review; NOT an accepted allowlist; U03-T46 NOT PASSED" | unchanged |
| Negative control | `test_negative_control_added_grant_is_detected`: `lo_import(text)` granted, then rolled back; detected | S3 run `s3db2`: detected |

## 2. Counts

- Routines **3237**: `pg_catalog` 3225, `information_schema` 11, `dpt_guard` 1.
- Routines by kind: `f` 3065, `a` 157, `w` 15. By language: `internal` 3086, `c` 89, `sql` 62.
- Types **725**: by typtype `b` 417, `c` 260, `p` 26, `d` 10, `m` 6, `r` 6. Languages **4**.
- **Provenance of EXECUTE:** `PUBLIC(default)` 3236; `GROUP` 1, namely `dpt_guard.principal_id()`, the only SECURITY DEFINER routine reachable.

## 3. Classification for the reviewer

Each routine executable by the group through `PUBLIC` is sorted into an **attention category** where it touches a surface that U03 r7 §7.6 (M8 to M10, R-1 to R-9) names, or that C-PUBLIC-H must decide. The categories are the author's proposal for review. They are **not** a disposition, and none is marked acceptable or unacceptable here.

| Category | Count | Members (built-in signatures; public PostgreSQL 16.16 catalogue names) |
|---|---|---|
| C04 session configuration (set_config/current_setting) | 3 | `current_setting(text)`; `current_setting(text,boolean)`; `set_config(text,text,boolean)` |
| C08 caller-SQL execution via XML helpers (RLS still applies) | 14 | `cursor_to_xml(refcursor,integer,boolean,boolean,text)`; `cursor_to_xmlschema(refcursor,boolean,boolean,text)`; `database_to_xml(boolean,boolean,text)`; `database_to_xml_and_xmlschema(boolean,boolean,text)`; `database_to_xmlschema(boolean,boolean,text)`; `query_to_xml(text,boolean,boolean,text)`; `query_to_xml_and_xmlschema(text,boolean,boolean,text)`; `query_to_xmlschema(text,boolean,boolean,text)`; `schema_to_xml(name,boolean,boolean,text)`; `schema_to_xml_and_xmlschema(name,boolean,boolean,text)`; `schema_to_xmlschema(name,boolean,boolean,text)`; `table_to_xml(regclass,boolean,boolean,text)`; `table_to_xml_and_xmlschema(regclass,boolean,boolean,text)`; `table_to_xmlschema(regclass,boolean,boolean,text)` |
| C16 privilege introspection | 87 | 87 signatures; first: `has_any_column_privilege(name,oid,text)`; `has_any_column_privilege(name,text,text)`; `has_any_column_privilege(oid,oid,text)`; `has_any_column_privilege(oid,text)`; `has_any_column_privilege(oid,text,text)`; `has_any_column_privilege(text,text)` … |
| C11 server and client introspection | 17 | `inet_client_addr()`; `inet_client_port()`; `inet_server_addr()`; `inet_server_port()`; `pg_backend_pid()`; `pg_blocking_pids(integer)`; `pg_conf_load_time()`; `pg_control_checkpoint()`; `pg_control_init()`; `pg_control_recovery()`; `pg_control_system()`; `pg_is_in_recovery()`; `pg_jit_available()`; `pg_postmaster_start_time()`; `pg_safe_snapshot_blocking_pids(integer)`; `pg_trigger_depth()`; `version()` |
| C01 large-object create/read/write (C-PUBLIC-H) | 17 | `lo_close(integer)`; `lo_creat(integer)`; `lo_create(oid)`; `lo_from_bytea(oid,bytea)`; `lo_get(oid)`; `lo_get(oid,bigint,integer)`; `lo_lseek(integer,integer,integer)`; `lo_lseek64(integer,bigint,integer)`; `lo_open(oid,integer)`; `lo_put(oid,bigint,bytea)`; `lo_tell(integer)`; `lo_tell64(integer)`; `lo_truncate(integer,integer)`; `lo_truncate64(integer,bigint)`; `lo_unlink(oid)`; `loread(integer,integer)`; `lowrite(integer,bytea)` |
| C02 advisory locks | 21 | `pg_advisory_lock(bigint)`; `pg_advisory_lock(integer,integer)`; `pg_advisory_lock_shared(bigint)`; `pg_advisory_lock_shared(integer,integer)`; `pg_advisory_unlock(bigint)`; `pg_advisory_unlock(integer,integer)`; `pg_advisory_unlock_all()`; `pg_advisory_unlock_shared(bigint)`; `pg_advisory_unlock_shared(integer,integer)`; `pg_advisory_xact_lock(bigint)`; `pg_advisory_xact_lock(integer,integer)`; `pg_advisory_xact_lock_shared(bigint)`; `pg_advisory_xact_lock_shared(integer,integer)`; `pg_try_advisory_lock(bigint)`; `pg_try_advisory_lock(integer,integer)`; `pg_try_advisory_lock_shared(bigint)`; `pg_try_advisory_lock_shared(integer,integer)`; `pg_try_advisory_xact_lock(bigint)`; `pg_try_advisory_xact_lock(integer,integer)`; `pg_try_advisory_xact_lock_shared(bigint)`; `pg_try_advisory_xact_lock_shared(integer,integer)` |
| C06 backend signalling (internal role check) | 2 | `pg_cancel_backend(integer)`; `pg_terminate_backend(integer,bigint)` |
| C15 object size | 13 | `pg_column_size("any")`; `pg_database_size(name)`; `pg_database_size(oid)`; `pg_indexes_size(regclass)`; `pg_relation_size(regclass)`; `pg_relation_size(regclass,text)`; `pg_size_bytes(text)`; `pg_size_pretty(bigint)`; `pg_size_pretty(numeric)`; `pg_table_size(regclass)`; `pg_tablespace_size(name)`; `pg_tablespace_size(oid)`; `pg_total_relation_size(regclass)` |
| C10 replication slots / WAL (internal REPLICATION check) | 26 | `pg_copy_logical_replication_slot(name,name)`; `pg_copy_logical_replication_slot(name,name,boolean)`; `pg_copy_logical_replication_slot(name,name,boolean,name)`; `pg_copy_physical_replication_slot(name,name)`; `pg_copy_physical_replication_slot(name,name,boolean)`; `pg_create_logical_replication_slot(name,name,boolean,boolean)`; `pg_create_physical_replication_slot(name,boolean,boolean)`; `pg_current_wal_flush_lsn()`; `pg_current_wal_insert_lsn()`; `pg_current_wal_lsn()`; `pg_drop_replication_slot(name)`; `pg_get_wal_replay_pause_state()`; `pg_get_wal_resource_managers()`; `pg_is_wal_replay_paused()`; `pg_last_wal_receive_lsn()`; `pg_last_wal_replay_lsn()`; `pg_logical_emit_message(boolean,text,bytea)`; `pg_logical_emit_message(boolean,text,text)`; `pg_logical_slot_get_binary_changes(name,pg_lsn,integer,text[])`; `pg_logical_slot_get_changes(name,pg_lsn,integer,text[])`; `pg_logical_slot_peek_binary_changes(name,pg_lsn,integer,text[])`; `pg_logical_slot_peek_changes(name,pg_lsn,integer,text[])`; `pg_replication_slot_advance(name,pg_lsn)`; `pg_wal_lsn_diff(pg_lsn,pg_lsn)`; `pg_walfile_name(pg_lsn)`; `pg_walfile_name_offset(pg_lsn)` |
| C09 snapshot export / visibility | 6 | `pg_current_snapshot()`; `pg_export_snapshot()`; `pg_snapshot_xip(pg_snapshot)`; `pg_snapshot_xmax(pg_snapshot)`; `pg_snapshot_xmin(pg_snapshot)`; `pg_visible_in_snapshot(xid8,pg_snapshot)` |
| C14 transaction id / commit timestamp | 17 | `pg_current_xact_id()`; `pg_current_xact_id_if_assigned()`; `pg_xact_commit_timestamp(xid)`; `pg_xact_commit_timestamp_origin(xid)`; `pg_xact_status(xid8)`; `txid_current()`; `txid_current_if_assigned()`; `txid_current_snapshot()`; `txid_snapshot_in(cstring)`; `txid_snapshot_out(txid_snapshot)`; `txid_snapshot_recv(internal)`; `txid_snapshot_send(txid_snapshot)`; `txid_snapshot_xip(txid_snapshot)`; `txid_snapshot_xmax(txid_snapshot)`; `txid_snapshot_xmin(txid_snapshot)`; `txid_status(bigint)`; `txid_visible_in_snapshot(bigint,txid_snapshot)` |
| C12 catalog definition disclosure | 31 | `pg_get_catalog_foreign_keys()`; `pg_get_constraintdef(oid)`; `pg_get_constraintdef(oid,boolean)`; `pg_get_expr(pg_node_tree,oid)`; `pg_get_expr(pg_node_tree,oid,boolean)`; `pg_get_function_arguments(oid)`; `pg_get_function_identity_arguments(oid)`; `pg_get_function_result(oid)`; `pg_get_functiondef(oid)`; `pg_get_indexdef(oid)`; `pg_get_indexdef(oid,integer,boolean)`; `pg_get_keywords()`; `pg_get_object_address(text,text[],text[])`; `pg_get_partition_constraintdef(oid)`; `pg_get_partkeydef(oid)`; `pg_get_publication_tables(text[])`; `pg_get_replica_identity_index(regclass)`; `pg_get_ruledef(oid)`; `pg_get_ruledef(oid,boolean)`; `pg_get_serial_sequence(text,text)`; `pg_get_statisticsobjdef(oid)`; `pg_get_statisticsobjdef_columns(oid)`; `pg_get_statisticsobjdef_expressions(oid)`; `pg_get_triggerdef(oid)`; `pg_get_triggerdef(oid,boolean)`; `pg_get_userbyid(oid)`; `pg_get_viewdef(oid)`; `pg_get_viewdef(oid,boolean)`; `pg_get_viewdef(oid,integer)`; `pg_get_viewdef(text)`; `pg_get_viewdef(text,boolean)` |
| C05 notify / listen channels | 2 | `pg_listening_channels()`; `pg_notify(text,text)` |
| C07 legacy server-file functions (internal superuser check) | 2 | `pg_read_file_old(text,bigint,bigint)`; `pg_rotate_logfile_old()` |
| C03 sleep / delay | 3 | `pg_sleep(double precision)`; `pg_sleep_for(interval)`; `pg_sleep_until(timestamp with time zone)` |
| C13 activity / statistics views backing functions | 110 | 110 signatures; first: `pg_stat_clear_snapshot()`; `pg_stat_force_next_flush()`; `pg_stat_get_activity(integer)`; `pg_stat_get_analyze_count(oid)`; `pg_stat_get_archiver()`; `pg_stat_get_autoanalyze_count(oid)` … |
| Remainder (no attention category) | 2866 | by language {'internal': 2718, 'sql': 59, 'c': 89}; by kind {'f': 2694, 'a': 157, 'w': 15}; DoomParfum routine: ['dpt_guard.principal_id()'] |

Sum check: the attention categories hold 371 routines and the remainder 2866, so 3237 in total.

## 4. Questions the reviewer must answer (not answered here)

1. Is the default `PUBLIC` EXECUTE surface of the 371 attention routines acceptable for C-PUBLIC-H, category by category? In particular C01 (large objects, R-3), C02 (advisory locks, R-6 and the migrations' lock key), C03 (sleep, R-7), C04 (`set_config`, R-5), C05 (notify, R-6), C08 (caller-SQL XML helpers; RLS applies) and C12/C13/C16 (disclosure, R-8).
2. Should any category be revoked from `PUBLIC` at the database level? That would be a migration decision outside U03 and outside this branch.
3. Is `dpt_guard.principal_id()` the only intended GROUP grant? It is the only one present.

## 5. Not claimed

No PASS for T46. No acceptance of the candidate as an allowlist. No change to any grant. C-PUBLIC-H BLOCKED.
