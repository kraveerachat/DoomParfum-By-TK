---
id: IMP-APP-01-S7-T46-ALLOWLIST-REVIEW-PACKAGE
project: DoomParfum By TK
type: review_package
status: ready-for-independent-and-owner-review
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, imp-app-01, p30-u03, t46, allowlist, provenance, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# U03-T46: exact allowlist review package with independently defined membership (IMP-APP-01 S7)

PUBLIC_SAFE. **This is a review package, not an allowlist decision.**
- U03-T46: **NOT PASSED**.
- T46: **BLOCKED**.
- C-PUBLIC-H: **BLOCKED**.

The package defines every entry's membership from upstream PostgreSQL sources and the repository migrations. It does not take membership from an observed inventory. The observed candidate is compared afterwards. **Equality with the observed candidate is evidence, not approval:** only an independent review and an Owner disposition can accept an allowlist.

## 1. What the S6 review asked for

The S6 split review found the following:
- **Membership:** "Both concrete built-in populations use the observed catalog, so zero differences cannot ratify their membership."
- **Requested:** compare with independently bound exact routine, type and language identities and effective provenance; preserve the two predicate populations; and review at the required prefixes.

## 2. Bound inputs (preserved, unchanged)

| Input | Identity |
|---|---|
| Canonical inventory (S4 candidate, unchanged) | content SHA-256 `153d8c734ec29269121a03aa2b1e055e2001c7caf7578692bc306f2e7c1576f2`; file `service/tests/allowlists/t46_candidate_s4.json` SHA-256 `7a8b16c6c1692e56ff536f8af30b6d076e02ecedd4ecfae8bff24b242ba5dd30` |
| Populations | 3 237 routines; 725 types with underlying USAGE (613 reachable, 112 in schemas without USAGE); 4 languages |
| Database image | `postgres:16.16-trixie`: OCI index `ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`; linux/amd64 manifest `e8a7960781a4aeb21928aa4565124f0e469bd27e0bcc4321d8b9102145312f84`; config `a026aff735540e5492c2ac4a782edd7dffa9b3b816dbda710d63b7a84f2c9b82`. The rendering server's container recorded the same manifest descriptor `e8a79607…2f84` |
| OCI chain limitation (from the review, kept as stated) | The S6 verifier compares the layer **count** (13) with the config `diff_ids`; it does **not** recompute uncompressed per-layer diff IDs. Its report checksum `3058c7c7…9a53` is not an OCI digest |
| Migrations 001–009 | the nine SHA-256 values in the candidate's `binding.migrations`; the package's `membership_sources.migrations` equals them (9 of 9) |

## 3. Membership sources (PostgreSQL REL_16_16, fetched read-only; SHA-256)

| File | SHA-256 | Defines |
|---|---|---|
| `src/include/catalog/pg_proc.dat` | `a96a25488c7d6606385d06545bac8c969e355cfc2fdf2b7a5d1d1d0420f851b5` | 3 282 built-in routines by OID |
| `src/backend/catalog/system_functions.sql` | `56b935b41d653a9dd7282b7d0871b37a4ecccd72bbfe03e79a89e05e0131347c` | 76 `CREATE OR REPLACE` redefinitions (they merge with `.dat` entries) and 56 `REVOKE EXECUTE … FROM public` |
| `src/backend/catalog/system_views.sql` | `1c47b3f1172e7ff8a0736d6747cd4487a3e970cc8f437705b1484baf2aae29e0` | system-view row types and their arrays; 6 `REVOKE EXECUTE … FROM PUBLIC` |
| `src/backend/catalog/information_schema.sql` | `6680d96b4619788df3ca4ad5b4b0c5e946ecb68ea1e80e3782b4f0e1f3c0c5b2` | 11 routines; views, tables and domains with their arrays |
| `src/backend/snowball/snowball_func.sql.in` | `626ec907ce8c344d2cb70f0878a095955729e6cc9ddf5b6554e44c9cf3da5eb6` | 2 routines |
| `src/pl/plpgsql/src/plpgsql--1.0.sql` | `f4e7e05438808ac0da0b3801397d16e36102969af7e2ffc982def5b7524fb557` | 3 routines; the trusted language `plpgsql` |
| `src/include/catalog/pg_type.dat` | `209dc20843c2e0220dfc55950ec841796eec9c3839e08eaf67f78b2f47919217` | 113 types plus 80 array types by OID |
| `src/include/catalog/meson.build` | `d94649756c491deb39ab523a3de3e2d3a0c388c18124a2ebf3427f95e48f2fb2` | the 64 system catalogs (each a row type and its array) |
| `src/include/catalog/pg_language.dat` | `823cc005b56d590e4ce747189ea0afea1ea327f3b0611f3bca8e967308b2d7bf` | `internal`, `c`, `sql` |
| `src/bin/initdb/initdb.c` | `4da5bfa19aae3fb511af35e3a5430d3a26095e362991698a48a0234c13f50c75` | which SQL files initdb runs (checked by reading; it is not parsed for members) |

Project membership comes from migrations 001–009, and from `database/local.py` for the migration runner's ledger table `dpt_ops.schema_migrations`.

## 4. Method

1. **Parse.** The tool `service/tests/allowlists/t46_expected/derive_t46_expected.py` parses the files above. Each entry records its source file, line, key (an OID or a schema-qualified signature or type name) and, for project entries, the migration **prefix**.
2. **Render, never enumerate.** A **fresh, empty** disposable PostgreSQL 16.16 server (pinned image, `--network none`, removed afterwards) is used only to print identity text for the keys the sources name. That covers `pg_get_function_identity_arguments`, `quote_ident` and `to_regprocedure`/`to_regtype` resolution. No catalog enumeration is used. A key that does not resolve is reported; **0 were unresolved**.
3. **Merge.** Entries that resolve to the same identity merge their provenance. Examples: a `.dat` routine redefined in `system_functions.sql`, and the four bootstrap catalog row types named both by `pg_type.dat` and by the catalog list.
4. **The two predicate populations stay separate:**
   - **built-in reachable through PUBLIC:** all built-in routine definitions minus those whose EXECUTE upstream revokes from PUBLIC;
   - **project:** the routines the migrations grant to G (`dpt_catalogue_reader`) or to PUBLIC, and the types in schemas without USAGE.
5. **Compare** with the candidate content (`153d8c73…`), in both directions.

## 5. Result (author run, disposable)

| Population | From sources | Observed (candidate) | Missing | Unexpected |
|---|---|---|---|---|
| Built-in routine definitions | 3 298 (3 282 `.dat` + 16 created by initdb SQL) | — | — | — |
| Built-in routines revoked from PUBLIC | 62 (56 `system_functions.sql`, 6 `system_views.sql`) | — | — | — |
| Built-in routines reachable through PUBLIC | 3 236 | 3 236 | 0 | 0 |
| Project reachable routines | 1: `dpt_guard.principal_id()`, granted to G at `009_application_principal.sql` line 19 | 1 | 0 | 0 |
| Built-in types (pg_catalog, information_schema), reachable | 613 | 613 (typtype and reachability flag equal) | 0 | 0 |
| Project types in schemas without USAGE | 112: dpt 104 (47 tables and 5 domains, each with its array); dpt_public 4 (2 views); dpt_ops 4 (`validation_pending` at 008; the runner ledger) | 112, none flagged reachable | 0 | 0 |
| Languages | `c` and `internal` untrusted, `plpgsql` and `sql` trusted | the same | 0 | 0 |

**Output:**
- `t46_expected_s7.json`: 710 153 bytes, SHA-256 `d10600c61ee005f9ccce3bd607167326759e0ff2f4640a2d74b4ec88b38c2336`, generator SHA-256 `a777cff00070e79c5cc07ffcb7e2d3545f0b46277f9bbaca44f5437cfbb91f60`.
- Summary and render evidence are held privately with the IMP-APP-01 S7 evidence.

**The full suite on the S7b images** (run `s7bfinal`) also re-ran the S5 expected-surface comparator. It found no differences and kept observed content `153d8c73…`, with 3 237 routines, 613 types and 62 revocations resolved.

## 6. What this package does and does not show

**Shows:**
- the membership of every entry in `153d8c73…` has a named upstream or migration source, with its line;
- no observed entry lacks a source;
- no source-defined entry is missing.

**Does not show:**
- that the surface is **acceptable**. Acceptability is a privilege-policy decision: for example, whether the 3 236 built-in routines and the 613 built-in types reachable through the PUBLIC default are an acceptable surface for L;
- anything at prefixes other than 009 for the built-in sets. The built-in membership does not depend on the migrations, but the per-prefix project evidence stays with T11, and the raw M6 counts at 005 and 006 stay with the M6-PX planning amendment;
- cluster role provisioning (T18).

**Limits:**
- rendering used a server, so identity *text* depends on the 16.16 formatting functions;
- the source parse is the author's, and the reviewer should re-derive it;
- the OCI layer limitation in §2 stands.

## 7. Decisions requested (not made here)

1. **Independent review:** re-derive the membership from the same sources and confirm or refute §5.
2. **Owner disposition of T46:** accept, narrow or reject the exact allowlist. Narrowing (for example revoking PUBLIC EXECUTE on further built-ins) would be a privilege change under its own governance.
3. **C-PUBLIC-H:** stays **BLOCKED** until (2).
