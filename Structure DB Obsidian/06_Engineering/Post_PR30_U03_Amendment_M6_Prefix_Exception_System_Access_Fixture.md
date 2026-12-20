---
id: DPT-PLAN-011-AMENDMENT-M6-PREFIX-EXCEPTION-SYSTEM-ACCESS-FIXTURE
project: DoomParfum By TK
type: planning_amendment_fixture
status: proposed
owner: human-owner
updated: 2026-12-20
revision: r7
tags: [doomparfum, planning-amendment, application, p30-u03, privileges, m6, t11, fixture, public-safe]
source_of_truth: "../../README.md"
---

# M6-PX r5 fixture: expected system access (condition 3 (b))

> **PROPOSED, part of [[Post_PR30_U03_Amendment_M6_Prefix_Exception]] r5. Not effective until that amendment is independently reviewed and the Human Owner merges it.** Author-measured on a disposable PostgreSQL 16.16 cluster (run `m6px-r5`, 2026-12-20, pinned image `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`, `--network none`). Not independently reproduced.

**Domain.** Every `pg_class` row of kind `r`, `p`, `v`, `m` or `f` in schemas `pg_catalog` and `information_schema` (140 and 69 relations) on which the role holds **any** effective privilege: a table privilege (`has_table_privilege` for each of SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER) or column-level SELECT (`has_any_column_privilege`). *(r7, S10-M6-02)* The domain also includes a relation on which the role holds a **column-only** `INSERT`, `UPDATE` or `REFERENCES` privilege (`has_any_column_privilege` true while `has_table_privilege` for that type is false).

**Line format.** `schema.relation|table privileges|column SELECT|PUBLIC ACL`. Fields:
- The qualified name is built with `quote_ident`.
- Table privileges are those held, in the order listed above, joined by `,`, or empty.
- Column SELECT is `colSELECT` or `-`. *(r7)* It is followed by `+colINSERT`, `+colUPDATE` and `+colREFERENCES`, in that order, for each column-only privilege of that type. PostgreSQL 16.16 grants none of them by default, so no line below carries one, and the 189 lines and their SHA-256 are unchanged from r5 (run `m6px-r7`).
- PUBLIC ACL is `PUBLIC:` followed by the privilege types granted to `PUBLIC` in the relation's ACL (`aclexplode`, grantee 0), sorted and joined by `,`.

**Hash convention.** The lines are sorted (code-point order) and joined by LF with no trailing LF. The SHA-256 of that text is `e2db2f1f5f1788de05272afaf35bdf3c6ccea683cde29258a7315209b62c3424`. Relations with no privilege at all are omitted.

**Binding.** The expected value is identical for the membership-free probe role, for G (`dpt_catalogue_reader`, created by migration 009) and for L (G's only member: INHERIT TRUE, SET FALSE, ADMIN FALSE), at prefixes 005 and 006. The measured lists were equal at both prefixes for all three roles.

Comparison is by exact line set. A missing line, an extra line or a changed privilege fails, and the report shows the line diff. A count is never compared alone.

**Summary.** 189 lines:
- 187 are `SELECT` with column SELECT and `PUBLIC:SELECT`.
- 1 is `pg_catalog.pg_settings` with `SELECT,UPDATE` (`PUBLIC:SELECT,UPDATE`).
- 1 is `pg_catalog.pg_subscription` with column-level SELECT only.

r4's counts (pg_catalog 126 of 140 readable, information_schema 62 of 69) counted table-level SELECT. They are consistent with this list, but they did not show the column-only `pg_subscription` row.

```text
information_schema.administrable_role_authorizations|SELECT|colSELECT|PUBLIC:SELECT
information_schema.applicable_roles|SELECT|colSELECT|PUBLIC:SELECT
information_schema.attributes|SELECT|colSELECT|PUBLIC:SELECT
information_schema.character_sets|SELECT|colSELECT|PUBLIC:SELECT
information_schema.check_constraint_routine_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.check_constraints|SELECT|colSELECT|PUBLIC:SELECT
information_schema.collation_character_set_applicability|SELECT|colSELECT|PUBLIC:SELECT
information_schema.collations|SELECT|colSELECT|PUBLIC:SELECT
information_schema.column_column_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.column_domain_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.column_options|SELECT|colSELECT|PUBLIC:SELECT
information_schema.column_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.column_udt_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.columns|SELECT|colSELECT|PUBLIC:SELECT
information_schema.constraint_column_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.constraint_table_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.data_type_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.domain_constraints|SELECT|colSELECT|PUBLIC:SELECT
information_schema.domain_udt_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.domains|SELECT|colSELECT|PUBLIC:SELECT
information_schema.element_types|SELECT|colSELECT|PUBLIC:SELECT
information_schema.enabled_roles|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_data_wrapper_options|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_data_wrappers|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_server_options|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_servers|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_table_options|SELECT|colSELECT|PUBLIC:SELECT
information_schema.foreign_tables|SELECT|colSELECT|PUBLIC:SELECT
information_schema.information_schema_catalog_name|SELECT|colSELECT|PUBLIC:SELECT
information_schema.key_column_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.parameters|SELECT|colSELECT|PUBLIC:SELECT
information_schema.referential_constraints|SELECT|colSELECT|PUBLIC:SELECT
information_schema.role_column_grants|SELECT|colSELECT|PUBLIC:SELECT
information_schema.role_routine_grants|SELECT|colSELECT|PUBLIC:SELECT
information_schema.role_table_grants|SELECT|colSELECT|PUBLIC:SELECT
information_schema.role_udt_grants|SELECT|colSELECT|PUBLIC:SELECT
information_schema.role_usage_grants|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routine_column_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routine_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routine_routine_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routine_sequence_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routine_table_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.routines|SELECT|colSELECT|PUBLIC:SELECT
information_schema.schemata|SELECT|colSELECT|PUBLIC:SELECT
information_schema.sequences|SELECT|colSELECT|PUBLIC:SELECT
information_schema.sql_features|SELECT|colSELECT|PUBLIC:SELECT
information_schema.sql_implementation_info|SELECT|colSELECT|PUBLIC:SELECT
information_schema.sql_sizing|SELECT|colSELECT|PUBLIC:SELECT
information_schema.table_constraints|SELECT|colSELECT|PUBLIC:SELECT
information_schema.table_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.tables|SELECT|colSELECT|PUBLIC:SELECT
information_schema.triggered_update_columns|SELECT|colSELECT|PUBLIC:SELECT
information_schema.triggers|SELECT|colSELECT|PUBLIC:SELECT
information_schema.udt_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.usage_privileges|SELECT|colSELECT|PUBLIC:SELECT
information_schema.user_defined_types|SELECT|colSELECT|PUBLIC:SELECT
information_schema.user_mapping_options|SELECT|colSELECT|PUBLIC:SELECT
information_schema.user_mappings|SELECT|colSELECT|PUBLIC:SELECT
information_schema.view_column_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.view_routine_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.view_table_usage|SELECT|colSELECT|PUBLIC:SELECT
information_schema.views|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_aggregate|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_amop|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_amproc|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_am|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_attrdef|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_attribute|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_auth_members|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_available_extension_versions|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_available_extensions|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_cast|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_class|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_collation|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_constraint|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_conversion|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_cursors|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_database|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_db_role_setting|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_default_acl|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_depend|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_description|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_enum|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_event_trigger|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_extension|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_foreign_data_wrapper|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_foreign_server|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_foreign_table|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_group|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_index|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_inherits|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_init_privs|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_language|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_largeobject_metadata|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_locks|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_matviews|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_namespace|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_opclass|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_operator|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_opfamily|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_parameter_acl|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_partitioned_table|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_policies|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_policy|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_prepared_statements|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_prepared_xacts|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_proc|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_publication_namespace|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_publication_rel|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_publication_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_publication|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_range|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_replication_origin|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_replication_slots|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_rewrite|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_roles|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_rules|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_seclabels|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_seclabel|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_sequences|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_sequence|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_settings|SELECT,UPDATE|colSELECT|PUBLIC:SELECT,UPDATE
pg_catalog.pg_shdepend|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_shdescription|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_shseclabel|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_activity|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_all_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_all_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_archiver|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_bgwriter|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_database_conflicts|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_database|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_gssapi|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_io|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_analyze|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_basebackup|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_cluster|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_copy|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_create_index|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_progress_vacuum|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_recovery_prefetch|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_replication_slots|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_replication|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_slru|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_ssl|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_subscription_stats|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_subscription|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_sys_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_sys_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_user_functions|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_user_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_user_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_wal_receiver|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_wal|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_xact_all_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_xact_sys_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_xact_user_functions|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stat_xact_user_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_all_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_all_sequences|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_all_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_sys_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_sys_sequences|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_sys_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_user_indexes|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_user_sequences|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statio_user_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_statistic_ext|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stats_ext_exprs|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stats_ext|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_stats|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_subscription_rel|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_subscription||colSELECT|PUBLIC:
pg_catalog.pg_tablespace|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_tables|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_timezone_abbrevs|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_timezone_names|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_transform|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_trigger|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_ts_config_map|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_ts_config|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_ts_dict|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_ts_parser|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_ts_template|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_type|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_user_mappings|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_user|SELECT|colSELECT|PUBLIC:SELECT
pg_catalog.pg_views|SELECT|colSELECT|PUBLIC:SELECT
```
