---
id: DPT-PLAN-011-AMENDMENT-M6-PREFIX-EXCEPTION
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-19
revision: r4
tags: [doomparfum, planning-amendment, application, p30-u03, privileges, m6, t11, public-safe]
source_of_truth: "../../README.md"
---

# Post-PR30 U03 Amendment M6-PX: raw M6 exception for migration prefixes 005 and 006 (PROPOSED, r4)

> **PROPOSED. Documentation only. Not effective until it is independently reviewed and the Human Owner merges it.** This is a standalone, separately reviewable docs-only planning amendment (class C, `DEVELOPMENT_WORKFLOW.md` §3.4 and §3.6). It is **not** part of Amendment A1-core, which became effective when the Owner merged PR #41 (merge `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`, 2026-12-15). It is **not** part of the W-R7 proposal either. Until it is effective, the literal raw M6 rule of [[Post_PR30_U03_Application_Principal_Contract_r7]] §7.6 stays the acceptance baseline, and the implementation keeps reporting raw M6 as **CONTRACT-OPEN**. No migration is changed. No privilege, role or database is changed.

## 0. Revision record

| Rev | Commit | Change |
|---|---|---|
| r1 | `6d1ac80` | First proposal: normative exception, five conditions, exact sets, evidence references. |
| r2 | `5f31489` (on top of the main merge `b6408ef`) | No change to the meaning of conditions 1–5 or to S005/S006. Adds: the A1-core merge status in place of the stale "Draft PR #41" wording (§0 header note, §5, §6); a precise definition of *migration custody* by Git blob identity (§3.2), used by the lapse clause; a static source verification of every factual premise against migrations 001–009 (§3.1); a condition-by-condition check matrix (§2.2); acceptance criteria AC-M6PX-1..9 (§2.3); negative controls NC-M6PX-1..8 (§2.4); a dependency analysis (§5.1). |
| r3 | `16fae18` | Addresses the non-author review of r2 at `5f31489` (§8). **Changes meaning, stricter only:** condition 1 states the M6 domain (`dpt_guard`) and names overloads; condition 2 covers dynamic SQL and identifier quoting or case; condition 3 requires database-wide effective M5 and M7 checks, through every privilege path. Binds AC-M6PX-5 to the exact measured dependent fixture (no recount escape). Replaces NC-M6PX-3 and adds negative controls for relation privilege, dependent-schema USAGE, a security-definer wrapper, `PUBLIC` and membership paths, an indirect view path, the source scanner (condition 2) and the comparator (condition 5). *Correction of the r2 row:* r2 said "no change to the meaning of conditions 1–5", but r2 also defined custody by Git blob identity and added acceptance criteria, which made the lapse clause and acceptance stricter. |
| r4 | this revision | Addresses the Post-PR42 consolidated independent technical review of r3 at `16fae18` (verdict ACCEPT-WITH-CHANGES; §9). **Changes meaning:** condition 3 replaces the literal "no privilege on any relation of the database" (which contradicted accepted M5's user-relation boundary and M10's expected catalog reads) by zero table, column and sequence privilege on every **persistent user relation in every schema**, with expected system access and the temporary residual bound **separately**; it adds the exact M2 membership and grant-option closure and a separate **SET-only** role-path check. The dependency condition enumerates **every** `pg_depend` row of every class and type with exact qualified identities and fails closed on an unresolved or forbidden row; AC-M6PX-5 binds the exact 196 trigger tuples including timing, level and events. Custody binds ordered file names, hashes and the loaded bytes, and requires a bounded supported grammar that refuses unclassified dynamic SQL. **Effectivity (§2.1, §5.1):** 005/006 results are PROVISIONAL until condition 5 passes across 007–009 in the same run; the circular "implementation PR merged first" gate is removed. NC-M6PX-9 to 20 are re-specified with expected primary and secondary diagnostics, and NC-M6PX-20b (missing required routine) is added. The relaxation is not widened: still only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005/006. |

## 1. Why this amendment exists

U03 r7 §7.6 row **M6** reads: "In `dpt_guard`: EXECUTE on `principal_id()` only (if granted); none of the other 34 distinct signatures". U03-T11 requires an exact comparison of G and L against every row M1 to M13, *repeated after each migration*, with `PUBLIC`-derived rows reported as inherited.

At migration prefixes **005** and **006** the raw predicate `has_function_privilege(R, oid, 'EXECUTE')` is true for **every** `dpt_guard` routine that exists at that prefix, for both the group G and a LOGIN L. Source of the grant: PostgreSQL's default ACL for new functions (row M12: no `ALTER DEFAULT PRIVILEGES` in 001–009), so `PUBLIC` holds EXECUTE until migration 007 runs `REVOKE ALL ON ALL FUNCTIONS IN SCHEMA dpt_guard FROM PUBLIC`. Missing USAGE on `dpt_guard` blocks ordinary name-based reachability. It neither revokes nor disproves that grant (S6 split independent review, T11). The literal M6 rule therefore fails at 005 and 006. Migrations 001–008 are immutable published history, so the intermediate ACLs cannot be changed without rewriting that history.

The Owner supports preparing a **narrowly scoped explicit exception** for exactly these two intermediate states. The S6 independent review set the conditions: enforceable migration custody, verified lack of reachability, explicit raw reporting and unchanged final exact privileges. This amendment states that exception and nothing else.

## 2. Normative text (effective only on Human Owner merge)

> **Exception M6-PX (prefix states 005 and 006).** For U03-T11 and U03-T46, at migration prefix **005** and at prefix **006** only, and only for the exact routine sets **S005** and **S006** of §3, the raw predicate `has_function_privilege(G, oid, 'EXECUTE')` and `has_function_privilege(L, oid, 'EXECUTE')` may be true where the source of that privilege is PostgreSQL's default `PUBLIC` EXECUTE (the routine's ACL is the default, `proacl IS NULL`), provided that **every** one of the following holds at that prefix, for G and for L:
> 1. **Exact set.** The set of `dpt_guard` routines for which the raw predicate is true equals S005 (at 005) or S006 (at 006) exactly, by `regprocedure` identity. Any additional routine (including another overload of a member's name), any missing routine, or any routine whose ACL is not the default fails. The domain of raw M6 is schema `dpt_guard`; a routine of another schema is not in M6 and is governed, unchanged, by the other G1 rows (M7 and the reachability rows), which this exception does not relax.
> 2. **Provenance.** No migration up to that prefix contains a `GRANT` naming `dpt_guard`, whether written as a statement (in any identifier quoting or letter case) or built by dynamic SQL, and no routine of the set has an explicit ACL.
> 3. **Not reachable.** The role has no USAGE on schema `dpt_guard`, so the reachable M6 predicate (`EXECUTE` and schema USAGE) is empty. Every `pg_depend` row whose referenced object is a routine of the set, of **every** `classid` and every `deptype` *(r4)*, is enumerated with its exact qualified identity (`pg_identify_object`); an unresolved identity fails, and every row must be a trigger, policy, rewrite rule, column default or constraint of a relation on which the role holds no privilege and whose schema it cannot use. A dependent of any other class (for example a function, cast, operator, aggregate, type function or event trigger) fails. All privilege checks are **effective** (`has_*_privilege`, so they include `PUBLIC` and every role-membership path) and **database-wide** *(r4)*: (a) **M5** — the role holds no table, column or sequence privilege on any **persistent user relation in any schema** (every `pg_class` row of kind `r`, `p`, `v`, `m`, `f` or `S` with `relpersistence = 'p'` outside `pg_catalog`, `information_schema` and the `pg_toast`/`pg_temp` families), which also excludes indirect DML paths into a dependent relation through a view, an inheritance or partition parent or a referencing foreign-key action; (b) **expected system access** — the role's effective privileges on relations of `pg_catalog` and `information_schema` equal the PostgreSQL 16.16 defaults recorded in §3 (read access per M10, and the one `PUBLIC`-updatable system view `pg_catalog.pg_settings`); they are reported separately and are never counted as M5; (c) **temporary residual** — `TEMPORARY` and `CONNECT` on the database through the `PUBLIC` default are reported separately and are not M5; (d) **M2** — the role's membership and grant-option closure is exactly the one the run defines (none for the probe role; for G the 009 state, for L exactly G with INHERIT TRUE, SET FALSE, ADMIN FALSE), with no `ADMIN OPTION` and no role granted to others; (e) **SET-only paths** — `pg_has_role(role, r, 'SET')` is false for every role r other than itself (an inherited-privilege predicate cannot substitute for role-switch authority, so this is checked separately); (f) no USAGE on schema `dpt`; and (g) the reachable security-definer set (M7: `prosecdef` routines in any schema that the role can both EXECUTE and reach through schema USAGE) is empty, checked globally and independently of the dependency classes.
> 4. **Raw reporting preserved.** The raw enumeration is still computed and reported in full, per prefix and per role, with its source. The exception is a stated, checked allowance. It is never a silent switch to a reachability-only predicate.
> 5. **Later revocation.** Migration 007 contains `REVOKE ALL ON ALL FUNCTIONS IN SCHEMA dpt_guard FROM PUBLIC`. At prefixes **007** and **008** the raw set is empty for G and L. At **009** and in the final state it is exactly `principal_id()`, as the literal M6 requires.
>
> The exception does not apply at any other prefix, to any other routine, to any other privilege kind (USAGE, CREATE, table, column, sequence, type, language or large-object privileges), or to the final state. Final-state M6, M7 and every other G1 row, U03-T11's exact final comparison and U03-T46's allowlist requirements are unchanged. If migration custody changes (a migration 001–008 is altered, added to, removed or reordered, as defined by the Git blob identities of §3.2), the exception lapses and the literal M6 applies at every prefix.

### 2.1 Test-oracle changes (U03-T11; U03-T46 cross-reference)

| Oracle | Before (r7) | After this amendment is effective |
|---|---|---|
| T11 raw M6 at 001–004 | literal: empty | unchanged: empty |
| T11 raw M6 at 005 | literal: empty (fails: 24) | **PROVISIONAL (M6-PX)** if conditions 1–4 hold with S005, otherwise FAIL; becomes **PASS (M6-PX)** only when condition 5 passes at 007, 008 and 009 in the **same run** *(r4)* |
| T11 raw M6 at 006 | literal: empty (fails: 30) | **PROVISIONAL (M6-PX)** if conditions 1–4 hold with S006, otherwise FAIL; **PASS (M6-PX)** only after condition 5 passes in the same run *(r4)* |
| T11 raw M6 at 007, 008 | literal: empty | unchanged: empty (condition 5) |
| T11 raw M6 at 009 / final | literal: `principal_id()` | unchanged |
| T11 reachable M6, M7 | as r7 | unchanged; additionally required empty at 005/006 (condition 3) |
| T11 report | per prefix | additionally lists S005/S006 by identity, their ACL source and every dependent |
| T46 | allowlist of every routine usable by L after 001–009 | unchanged; it binds the final state. When T46 is repeated per prefix, the 005/006 `dpt_guard` rows are classified under M6-PX and nothing else changes |

Until the merge, the implementation keeps `test_M6_raw_execute_literal` as an explicit CONTRACT-OPEN skip and runs the condition check (`test_S7_M6_prefix_exception_candidate_conditions`) as non-effective evidence only.

*(r4) Effectivity.* The Owner's merge of this planning amendment makes the disposable test rule effective. Condition 5 is then verified on the **exact proposed implementation checkpoint** that carries migration 009, before that implementation is merged. It does not wait for the merge (r3's §5.1 wording made each gate wait for the other). Raw output, exact default provenance, raw zero at 007/008 and the exact intended grant at 009 are always kept.

### 2.2 Condition check matrix

Each condition is checked on the disposable measurement (one fresh disposable PostgreSQL 16.16 cluster per run, prefix by prefix, G and L fixed at cluster level as U03-T11 prescribes), never on a live database.

| Cond. | What is checked | How it is checked | Already covered by the r1 candidate check | Negative control (§2.4) |
|---|---|---|---|---|
| 1 Exact set | raw-true `dpt_guard` routines = S005 / S006 by `regprocedure` identity, for G and L | set equality on identities; every member `proacl IS NULL` | yes (identity equality, default ACL) | NC-1, NC-2, NC-3, NC-4 |
| 2 Provenance | no `GRANT` naming `dpt_guard` in migrations up to the prefix, as a statement or through dynamic SQL; no explicit routine ACL | *(r4)* a tokenizer for a **bounded supported grammar** (statement keywords, quoted and unquoted identifiers folded by PostgreSQL rules, dollar-quoted bodies, comments, literals): every statement must be classified, every dynamic-SQL construct (`EXECUTE`, `format`, `DO`, `PERFORM` of a built string) must match a listed safe form, and any unclassified statement or dynamic form fails closed; plus `proacl IS NULL`. A scanner for one formatting idiom is not acceptable | partly: the r1 scan is a plain text search | NC-4, NC-8, NC-15, NC-16, NC-17 |
| 3 Not reachable | no USAGE on `dpt_guard` or `dpt`; reachable M6 empty; M5 empty on every persistent user relation of every schema; system access equal to the recorded defaults and temporary residual reported separately; exact M2 closure; no SET-only path; global M7 empty; every `pg_depend` row of every class/type resolved and of a permitted class | effective `has_*_privilege` and `pg_has_role(…, 'SET')` predicates; full `pg_depend` enumeration with `pg_identify_object`; dependent class allowlist | partly (r3 probe excluded system schemas without binding them, and its dependency count filtered classes) | NC-5, NC-6, NC-9 to NC-14 |
| 4 Raw reporting | raw set reported in full per prefix and role, with source | report presence and content | partly: the r1 test asserts the sets, not that the T11 report lists them | NC-7 |
| 5 Later revocation | 007 contains the schema-wide revoke; raw set empty at 007 and 008; exactly `principal_id()` at 009 | static scan + measurement | yes | NC-8 (custody), NC-18, NC-19, NC-20 (comparator, custody held constant) |

### 2.3 Acceptance criteria (for the implementation, once this amendment is effective)

- **AC-M6PX-1.** At 005 and 006, for G and L, the raw set equals S005 / S006 exactly, and the SHA-256 of the newline-joined sorted identity list equals the value in §3.
- **AC-M6PX-2.** Every routine of the set has `proacl IS NULL` at that prefix.
- **AC-M6PX-3.** The static scan of condition 2 finds no `GRANT` naming `dpt_guard` in migrations 001 up to the prefix, and no dynamic-SQL format string containing `GRANT`. The scanner passes its own fixtures NC-15 to NC-17 and does **not** fire on the comment and error-message occurrences of the word "grant" in 005 and 006 (§3.1).
- **AC-M6PX-4.** At 005 and 006, for G and L, by effective predicates: reachable M6 is empty; M5 is empty on every persistent user relation of every schema (table, column and sequence privileges); the system-relation privileges equal the recorded PostgreSQL defaults (§3, reported separately, never counted as M5); `TEMPORARY`/`CONNECT` are reported as the `PUBLIC`-default residual; the M2 membership and grant-option closure is exactly the run's defined closure; no SET-only role path exists; M7 is empty globally (no reachable `prosecdef` routine in any schema); and neither role holds USAGE on `dpt_guard` or `dpt`.
- **AC-M6PX-5.** Every `pg_depend` row referencing a routine in the set, of every class and dependency type, resolves to an exact qualified identity and is of a permitted class (trigger, policy, rewrite rule, column default, constraint) on a relation where the role has no privilege. At 005 there are none. At 006 they are **exactly** the fixture of §3: 196 rows, all `pg_trigger` with `deptype = 'n'`, on 47 relations of schema `dpt`, 13 distinct functions; the trigger identity list and *(r4)* the full trigger tuple list (relation, trigger name, timing, level, events, constraint-trigger flag, function) each have the SHA-256 given there. Any other count, class, type or tuple fails. A legitimate change needs a new revision of this amendment; there is no recount allowance.
- **AC-M6PX-6.** The T11 report lists, for 005 and 006 and for each role, the raw set by identity, its ACL source (`default PUBLIC`) and every dependent, and labels the prefix result `PASS (M6-PX)`, never plain `PASS`.
- **AC-M6PX-7.** At 001–004, 007 and 008 the raw set is empty; at 009 and final it is exactly `dpt_guard.principal_id()`.
- **AC-M6PX-8.** The migration custody check of §3.2 passes before any measurement, on the ordered file names, their hashes **and the bytes actually loaded** into the disposable server *(r4)*; if it fails, the run applies the literal M6 at every prefix and reports why.
- **AC-M6PX-10 (r4).** The 005/006 results are reported PROVISIONAL until condition 5 passes at 007, 008 and 009 in the same run; only then are they reported `PASS (M6-PX)`. A run that stops before 009 never reports `PASS (M6-PX)`.
- **AC-M6PX-11 (r4).** Every negative control reports its expected primary diagnostic, and the secondary diagnostic where §2.4 names one; a control that fails for a different reason does not count.
- **AC-M6PX-9.** Every negative control of §2.4 makes the condition check fail, in its own disposable scratch database, and the clean measurement passes in the same run.

`test_M6_raw_execute_literal` changes from a CONTRACT-OPEN skip to an assertion that applies the literal rule at every prefix other than 005/006 and the M6-PX rule at 005/006. Nothing else in U03-T11 or U03-T46 changes.

### 2.4 Negative controls

Each control is applied only in a separate disposable scratch database created for that control. It is never applied to a live database or to the migration files. Each must turn the condition check from PASS to FAIL at the named prefix, for the named reason.

| ID | Mutation (scratch database or scratch fixture only) | Prefix | Expected failure (*r4: primary diagnostic; secondary where named*) |
|---|---|---|---|
| NC-M6PX-1 | create one extra function in `dpt_guard` | 005 | condition 1: extra routine |
| NC-M6PX-2 | drop one routine of S006 | 006 | condition 1: missing routine |
| NC-M6PX-3 | create a second overload in `dpt_guard` of a member's name, for example `dpt_guard.principal_id(integer)`, with the default ACL *(r3: replaces the r2 control "routine in another schema", which cannot test condition 1; finding M6PX-01)* | 005 | condition 1: extra routine by `regprocedure` identity, although its name is a member's |
| NC-M6PX-4 | `GRANT EXECUTE` on one S005 routine to G (explicit ACL) | 005 | conditions 1 and 2: non-default ACL |
| NC-M6PX-5 | `GRANT USAGE ON SCHEMA dpt_guard` to G | 005 | condition 3: schema USAGE, reachable M6 not empty |
| NC-M6PX-6 | create a dependent of a non-permitted class (for example a cast or operator using an S005 routine) | 005 | condition 3: dependent class |
| NC-M6PX-7 | suppress the raw-set listing in the report (comparator-level mutation) | 005 | condition 4: raw reporting missing |
| NC-M6PX-8 | measure against a migration tree whose 001–008 blob identities differ from §3.2 (copy with one byte changed, scratch only) | all | custody lapse: literal M6 applies, 005/006 fail |
| NC-M6PX-9 | `GRANT SELECT` on one dependent relation (for example `dpt.access_scopes`) to G; *(r4)* and a separate column-only control: `GRANT SELECT (id)` on one dependent relation to G | 006 | primary `cond3:M5 table privilege` (column-only run: `cond3:M5 column privilege`); no secondary |
| NC-M6PX-10 | `GRANT USAGE ON SCHEMA dpt` to G, with no relation privilege | 006 | primary `cond3:dependent-schema USAGE`; secondary none (M5 stays empty, isolating the schema rule) |
| NC-M6PX-11 | create in schema `public` a `SECURITY DEFINER` function owned by the migration owner that calls an S005 routine, leaving its default `PUBLIC` EXECUTE; *(r4)* the body is plpgsql (no `pg_depend` row), so the global M7 check is exercised separately from the dependency class | 005 | primary `cond3:M7 reachable definer public.<name>()`; secondary none. A SQL-standard-body variant adds secondary `cond3:forbidden dependent class pg_proc` |
| NC-M6PX-12 | `GRANT INSERT` on one dependent relation to `PUBLIC` | 006 | primary `cond3:M5 table privilege` with source `PUBLIC(explicit)`; secondary none |
| NC-M6PX-13 | (a) create a scratch role with `UPDATE` on one dependent relation and grant G membership in it WITH INHERIT TRUE, SET FALSE; (b) *(r4)* the same role granted WITH INHERIT FALSE, SET TRUE and no direct privilege of G | 006 | (a) primary `cond3:M5 table privilege` via `member:<role>`, secondary `cond3:M2 closure`; (b) primary `cond3:SET-only path <role>`, secondary `cond3:M2 closure` (M5 stays empty: an inherited predicate cannot see it) |
| NC-M6PX-14 | create a view over one dependent relation in a schema G can use, grant G `INSERT` on the view, and *(r4)* make it genuinely usable (auto-updatable, owner holds `INSERT` on the base relation) | 006 | primary `cond3:M5 table privilege` on the view; partition-parent and foreign-key-action paths are covered by the same predicate because any such path needs a privilege on some persistent user relation |
| NC-M6PX-15 | scanner fixture (synthetic text, never a migration file): `GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_runtime;` | fixture | primary `cond2:GRANT naming dpt_guard` (direct statement) |
| NC-M6PX-16 | scanner fixtures: the same statement with `"dpt_guard"` quoted (exact), with unquoted `DPT_Guard` (folds to `dpt_guard`), and *(r4)* a clean control with quoted `"DPT_Guard"` (case-sensitive, a different schema) | fixture | first two: primary `cond2:GRANT naming dpt_guard`; the quoted mixed-case control must pass the scanner (and is caught, if executed, by condition 1/3 measurement) |
| NC-M6PX-17 | scanner fixtures: `DO $$ BEGIN EXECUTE format('GRANT USAGE ON SCHEMA %I TO dpt_runtime', 'dpt_guard'); END $$;`, *(r4)* an `EXECUTE 'GR' \|\| 'ANT …'` concatenation, and one unknown dynamic form (`EXECUTE v_sql` with a variable of unknown content) | fixture | primary `cond2:dynamic GRANT` for the first two; `cond2:unclassified dynamic SQL` for the unknown form (fail closed) |
| NC-M6PX-18 | after prefix 007 (custody unchanged), `GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA dpt_guard TO PUBLIC`, as if the 007 revoke were undone | 007 | primary `cond5:raw set not empty at 007`; secondary `provisional 005/006 not promoted` |
| NC-M6PX-19 | after prefix 008 (custody unchanged), `GRANT EXECUTE` on one 008 routine to `PUBLIC` | 008 | primary `cond5:raw set not empty at 008`; secondary `provisional 005/006 not promoted` |
| NC-M6PX-20 | after prefix 009 (custody unchanged), `GRANT EXECUTE` on one more `dpt_guard` routine to G | 009 | primary `cond5:extra final routine`; secondary `provisional 005/006 not promoted` |
| NC-M6PX-20b | *(r4)* after prefix 009 (custody unchanged), `REVOKE EXECUTE ON FUNCTION dpt_guard.principal_id() FROM` G | 009 | primary `cond5:missing required routine principal_id()`; secondary `provisional 005/006 not promoted` |

NC-M6PX-15 to 17 run against the scanner alone, on synthetic text. The real migrations are the clean fixture: the scanner must pass them, comments and error-message strings included. NC-M6PX-18 to 20b keep the custody check passing, so a failure is attributable to the comparator and not to custody (finding M6PX-03).

## 3. Exact routine sets

Identities as `regprocedure` text, from the migration sources and checked on a disposable PostgreSQL 16.16 server (IMP-APP-01 S7, run t11b). Owner of every routine: the migration owner (`postgres` in the disposable cluster). ACL: default (`proacl IS NULL`) for every routine at both prefixes. Identical for G and L.

**S005 (24 routines; SHA-256 of the newline-joined sorted list `4852c009aab7dea10c94f30947ce3e204f14faef65801fddef7953350c3271c2`):**
`dpt_guard.append_only()`, `dpt_guard.can_read_scope(uuid)`, `dpt_guard.can_write_scope(uuid)`, `dpt_guard.compatible_targets()`, `dpt_guard.identity_guard()`, `dpt_guard.is_curator()`, `dpt_guard.kind_table(text)`, `dpt_guard.matching_hash(uuid,text,jsonb)`, `dpt_guard.matching_inputs_valid(uuid,jsonb,boolean)`, `dpt_guard.materialize_scalar()`, `dpt_guard.member_guard()`, `dpt_guard.observation_guard()`, `dpt_guard.principal_id()`, `dpt_guard.record_allowed(uuid,text)`, `dpt_guard.record_permitted(uuid,text,boolean)`, `dpt_guard.right_allowed(uuid,text)`, `dpt_guard.right_permitted(uuid,text,boolean)`, `dpt_guard.scalar_column(text,text)`, `dpt_guard.selection_audit()`, `dpt_guard.selection_guard()`, `dpt_guard.serialize_write()`, `dpt_guard.staging_capture_guard()`, `dpt_guard.validate_deferred()`, `dpt_guard.validate_model()`.

**S006 (30 routines; SHA-256 `db38f7670d3d0013b983d0aac7e1bd403220684cf1e3bae53040454de82dba6a`):** S005 plus `dpt_guard.asset_use_valid(uuid,text,boolean)`, `dpt_guard.can_use_asset(uuid,text)`, `dpt_guard.check_active_row()`, `dpt_guard.invalidate_assets()`, `dpt_guard.validate_all_deferred()`, `dpt_guard.validate_images()`.

**Dependents observed:** at 005 none. At 006, 196 trigger dependents on 47 relations of schema `dpt`. For each, G and L hold no relation privilege and no USAGE on `dpt`. No other dependent class exists. Policies naming these routines are created in 007, after the revocation.

**Exact dependent fixture (r3, bound by AC-M6PX-5).**
- Run t11b record list (`class|relation|relation-privilege|schema-usage`, one line per dependent, sorted, newline-joined): 196 lines, 47 distinct relations, class `pg_trigger` only, identical for G and L; SHA-256 `0aafa0aa62ab58101b6947fd5810ce83d2e1a7b9e4004e6dbbdfa9e80ef72bd2`.
- Trigger identity list (`relation|trigger name|function regprocedure`, sorted, newline-joined), measured on a disposable PostgreSQL 16.16 cluster after 001–006 (run `m6px-r3`, author-run): 196 lines on 47 relations, 13 distinct functions, all in S006; SHA-256 `9d1f62fc40558b7821c4d14aeb6f5d77b4796feb90b1cc33e16249741694f3ee`.
- *(r4)* Full `pg_depend` enumeration (every `classid` and `deptype`, identities by `pg_identify_object`), run `m6px-r4` (author-run, 2026-12-19, same pinned image, `--network none`): 0 rows at 005; 196 rows at 006, all `classid = pg_trigger`, `deptype = 'n'`, object type `trigger`, 0 unresolved. The r3 trigger identity hash above was reproduced exactly.
- *(r4)* Full trigger tuple list (`relation|trigger name|timing|level|events|C or -|function regprocedure`, events in the order INSERT, DELETE, UPDATE, TRUNCATE joined by `|`, `C` for a constraint trigger; sorted, newline-joined), run `m6px-r4`: 196 lines, no internal trigger, all row-level; SHA-256 `b219ad8d0a670f85d1ea0e0a7766aa6303e14c762cc5625006683dbfdf03ef03`. Distribution: BEFORE INSERT/DELETE/UPDATE 47, BEFORE UPDATE 47, AFTER INSERT/DELETE/UPDATE constraint 47, BEFORE INSERT/UPDATE 29, AFTER INSERT/UPDATE constraint 12, BEFORE DELETE/UPDATE 7, AFTER UPDATE 3, AFTER INSERT/DELETE/UPDATE 2, BEFORE INSERT 1, AFTER INSERT/UPDATE 1.
- *(r4)* Expected system access and residuals for a membership-free probe role at 005 and 006 (run `m6px-r4`), the values condition 3 (b)–(e) binds: `pg_catalog` 126 of 140 relations readable and 1 writable (`pg_settings`, `PUBLIC`-updatable by default); `information_schema` 62 of 69 readable, 0 writable; `TEMPORARY` and `CONNECT` true (database `PUBLIC` default); persistent user relations 48 (47 in `dpt`, plus the runner ledger `dpt_ops.schema_migrations`), privileges on 0; membership none, no role granted to the probe or by it, SET paths none; reachable M7 0 (raw security-definer EXECUTE 17 at 005, 23 at 006, all default ACL); schema USAGE only `information_schema`, `pg_catalog`, `public`. For G and L these are re-measured by U03-T11 itself; this run is not that measurement.

### 3.1 Static source verification (r2, read-only, 2026-12-16)

Every factual premise of §1 and §2 checked against the migration sources at `main` `6c60de3` (001–008) and the implementation branch (009, not merged):

| Migration | `CREATE FUNCTION dpt_guard.*` | `GRANT` naming `dpt_guard` | `REVOKE` affecting `dpt_guard` | `ALTER DEFAULT PRIVILEGES` |
|---|---|---|---|---|
| 001 | 0 | 0 | `REVOKE ALL ON SCHEMA dpt, dpt_guard FROM PUBLIC` (basis of condition 3: no USAGE) | 0 |
| 002–004 | 0 | 0 | none | 0 |
| 005 | 24 (= S005) | 0 | none | 0 |
| 006 | 6 (S006 = S005 + 6) | 0 | none | 0 |
| 007 | 4: `entity_visible`, `matching_visible` created **before** the schema-wide `REVOKE ALL ON ALL FUNCTIONS IN SCHEMA dpt_guard FROM PUBLIC`; `readable_record`, `public_scope` created after it and each revoked from `PUBLIC` individually | 10, to the existing roles `dpt_runtime`, `dpt_writer`, `dpt_curator`, `dpt_anonymous`, `dpt_owner` only | schema-wide revoke + two individual revokes | 0 |
| 008 | 3 (`CREATE OR REPLACE` keeps the ACL of `serialize_write`, `validate_all_deferred`; new `schedule_validation`) | 0 | all three revoked from `PUBLIC` explicitly | 0 |
| 009 (implementation branch) | 0 | `GRANT USAGE ON SCHEMA dpt_guard` and `GRANT EXECUTE ON FUNCTION dpt_guard.principal_id()` to the group G only | none | 0 |

r3 addition (condition 2 scanner scope). The word "grant" occurs in 005 only at line 37 (a comment) and in 006 only at lines 66, 73, 102, 129 and 132 (comments and error-message literals); none is a statement. Dynamic SQL (`EXECUTE format(...)`) occurs in 005 (5 times) and 006 (10 times, including three `DO` blocks); every format string builds `SELECT`, `UPDATE`, `CREATE TRIGGER`, `CREATE CONSTRAINT TRIGGER`, `CREATE INDEX` or `ALTER TABLE … ADD CONSTRAINT`, never `GRANT`. Neither quoted `"dpt_guard"` nor an upper-case spelling occurs in 001–008. 001's `DO` block creates roles only.

Result: conditions 2 and 5 are consistent with the sources. No routine created after 007 keeps the default `PUBLIC` EXECUTE. G is not a member of the 007 grantee roles: 009 states that G is granted membership in no role. This is a static reading by the author. It does not replace the measured evidence of §7 or an independent review.

### 3.2 Migration custody (definition used by the lapse clause)

Custody holds when the files `database/migrations/001_*.sql` … `008_*.sql` are exactly these Git blobs, in this order, and no other file with a prefix 001–008 exists (unchanged since commit `aa59b3d`, 2026-11-11; identical at `31fe9ab` and `6c60de3`):

| File | Git blob |
|---|---|
| `001_identity.sql` | `dfbd5fd9b8eda00a99e119ad5fa1b3c9ab047e63` |
| `002_catalogue.sql` | `95a72fc7de5057877bc6dac31ed98082bc5a6eaf` |
| `003_provenance.sql` | `727a2448130895ea0cae28e496d2ca1afc64d37d` |
| `004_associations_media_personal.sql` | `6e053d9bd4324dcf97891318d9a89159daac99c9` |
| `005_contract_functions.sql` | `94fc4e637f7c5a5486b589f6ca6c3cfec0027419` |
| `006_media_and_deferred_contracts.sql` | `d61932da61eed478e639203f3a93f0ea633f902a` |
| `007_security_and_field_contract.sql` | `acee501166e0af25391c0e48e75c1fd3c8970245` |
| `008_coalesced_deferred_validation.sql` | `1700faafb72a3ce15df06b8f178bf584efc972a6` |

SHA-256 of the newline-joined blob list in this order: `25c6c000b904ece29a9acbf676caf3a4c68562a1d2ee2b35e89d104e3d7a72b2`. Git blob identities do not depend on the checkout's line endings.

*(r4) Loaded bytes.* Custody also requires that the bytes the run actually sends to the server are those blobs: the runner records, per file in order, the file name, the Git blob id of the file read and the SHA-256 of the exact bytes it executed (after the documented CRLF→LF normalization, the only transformation permitted), and the ledger rows it inserted. Any extra, missing, reordered or differently loaded file is a custody failure. A migration later generated or rewritten by tooling is acceptable only if it parses completely under the bounded supported grammar of condition 2; anything outside it (including unclassified dynamic SQL) fails closed.

## 4. Why the security intent is preserved

- **Raw enumeration stays.** The raw predicate is still computed and reported at every prefix. The exception allows two exactly named sets, under conditions a test checks. It does not replace raw M6 with a reachability rule.
- **No path to the routines.** At 005 and 006 neither G nor L can name `dpt_guard` (no USAGE), call any security-definer routine (M7 empty database-wide), read or write any persistent user relation in any schema through any privilege path (M5 empty over every persistent user relation, condition 3, so no direct, view, parent-table or foreign-key path; expected system-catalog access and the temporary residual are bound separately in §3) or use the `dpt` schema that holds the triggers. A trigger function fires only through DML on its relation, and neither role can perform that DML. Measured for a membership-free probe role on the disposable cluster of run `m6px-r3`: at 005 and at 006 the probe holds no role membership and no USAGE on `dpt_guard` or `dpt` (USAGE only on `pg_catalog`, `information_schema` and `public`); raw EXECUTE on every `dpt_guard` routine (24 at 005, 30 at 006, every one with the default ACL), reachable M6 0; raw EXECUTE on every security-definer routine of the database (17 at 005, 23 at 006, default ACL), reachable M7 0; table, column or sequence privilege on 0 of the 47 relations outside the system schemas (M5 empty; r4 run `m6px-r4` re-measured 0 privileges on all 48 persistent user relations of every schema, §3); dependents of `dpt_guard` routines none at 005 and `pg_trigger` 196 at 006, and no other trigger uses a function outside `dpt_guard`.
- **Bounded in time.** Prefixes 005 and 006 are intermediate states inside one migration run, before 007. The raw set is empty from 007 and exactly `principal_id()` at 009. In a real migration sequence G and L do not exist at 005 and 006: G is created by migration 009 (implementation branch, IMP-APP-01) and L by provisioning after it. U03-T11 measures them at every prefix only because its disposable method holds the cluster-level roles fixed. The exception governs that measurement, not a live state.
- **Fails closed on any change.** Any additional routine, explicit ACL, schema USAGE, other dependent class or altered migration fails the condition check, and the literal rule then applies.

If the reviewer finds that any condition cannot be enforced as written, the exception should be rejected and raw M6 stays a blocker. The alternative is a migration-history change under its own authorization.

## 5. Exclusions

This amendment decides nothing on, and grants no authority for:
- A1-1, A1-3, AT-04-M1 (Amendment A1-core, merged via PR #41; unaffected by this amendment);
- A1-2 / W-R7, R-s, T45 and amended T47;
- T46 allowlist acceptance (T46 stays BLOCKED), C-PUBLIC-H (BLOCKED) and C-PROV;
- any migration change, live database access, provisioning or operational authority;
- U03 implementation acceptance, B-1, B-2, B-3, U01 / G-IND and every external gate.

### 5.1 Dependency analysis

| Depends on | Nature | Status |
|---|---|---|
| U03 r7 §7.6 (M6) and U03-T11 / U03-T46 | the rule and the tests it refines | accepted baseline; unchanged outside 005/006 |
| Migrations 001–008 custody (§3.2) | the exception is bound to these exact sources | holds at `6c60de3` |
| Migration 009 (implementation branch) | defines G and the final `principal_id()` grant used by condition 5 | *(r4)* not merged. Not a precondition of effectivity: the Owner's merge of this amendment makes the disposable rule effective, and condition 5 is verified on the exact proposed implementation checkpoint carrying 009 before that implementation's own merge (removes r3's circular gate) |
| Amendment A1-core | none | merged; independent |
| W-R7 successor (A1-2, T45, amended T47) | none; disjoint clauses and tests | PROPOSED separately |
| T46 allowlist decision, C-PUBLIC-H, C-PROV | none; this amendment does not unblock them | T46 BLOCKED, C-PUBLIC-H BLOCKED, C-PROV open |
| Disposable PostgreSQL 16.16 measurement | evidence only | runs only on disposable clusters |

What it unblocks once effective: raw M6 at prefixes 005/006 changes from CONTRACT-OPEN to a checkable PROVISIONAL → PASS (M6-PX) / FAIL. U03 implementation acceptance still needs every other gate. It grants no authority for live credentials, live provisioning or any change to historical migrations.

## 6. Delivery route

Class **C**, its own branch `plan/p30-u03-m6-prefix-exception`, first created from `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`. It now includes the merge of `main` `6c60de3` (commit `b6408ef`). Publication: one docs-only Draft Planning Amendment PR **when the Owner authorizes it** (none is authorized now; `AGENT_CREDENTIAL_REQUIRED`). It is independent of the merged A1-core and of the W-R7 successor, and touches neither's files. Merge order relative to W-R7 is the Owner's choice; neither depends on the other.

## 7. Evidence references (public-safe)

- IMP-APP-01 S7, Scope C commit `17b5e33` (test-only): `service/tests/test_db_s6_t11_prefixes.py`, `test_S7_M6_prefix_exception_candidate_conditions` (PASS as non-effective evidence) and `test_M6_raw_execute_literal` (CONTRACT-OPEN skip, unchanged).
- Disposable run t11b on PostgreSQL 16.16: retained privately. Output SHA-256 `18eb3ea7bb610436654373723c06e5c6d9e8fcf79de865aa8964a7974dc46f28`.
- S6 split independent review, T11 / raw M6 section (held privately; SHA-256 `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c`).
- r2 static source verification (§3.1, §3.2): `git ls-tree` and source scans of migrations 001–008 at `6c60de3` and 009 on the implementation branch, 2026-12-16, author-run, read-only.
- Coverage gap recorded in r2: the r1 candidate check has no M6-PX-specific negative control. Its existing negative control (`test_negative_controls_detect_deviation`) covers the T11 comparator in general (M4 CREATE, M5, M11), not conditions 1–4. NC-M6PX-1..8 are specified here and are implemented only after this amendment is effective, as test-only changes on the IMP-APP-01 branch.
- r3 disposable measurement `m6px-r3` (author-run, PostgreSQL 16.16 pinned image, `--network none`, migrations 001–006 at custody §3.2, a membership-free NOLOGIN probe role standing in for G's `PUBLIC`-only state; removed afterwards): output held privately, SHA-256 `ec0d82dddc9193fefa7a7d76db8f88a5d22b7fcf56d24bcf8a10a29b9e1c5a10`. It is not the U03-T11 measurement and does not replace it.
- *(r4)* Disposable measurement `m6px-r4` (author-run, 2026-12-19, PostgreSQL 16.16 pinned image `ce811508…`, `--network none`, migrations 001–006, membership-free NOLOGIN probe role; container removed): outputs held privately, SHA-256 `6be87d4dda9e0fc4eee5155c486f0748b386a32925b88c1f578f65a813b2c0fa` (005) and `500cbeb68370730c425188cb2694cd7921da36959b8f38224858ba45220b3a93` (006). Non-effective evidence; not the U03-T11 measurement.
- PostgreSQL privilege model and default ACLs: https://www.postgresql.org/docs/16/ddl-priv.html; role membership (INHERIT and SET options): https://www.postgresql.org/docs/16/role-membership.html

## 8. Review dispositions (r2 review)

Review of r2 at `5f314895e26692f3d31d2e9d41d9cec64dee690c`: author-commissioned, non-author model (OpenAI Codex), read-only, from an author-assembled evidence bundle; the reviewer itself verified no file, hash or source. Verdict **REJECT**. It is not an independent human review and not gate approval.

| Finding | Severity | Disposition in r3 |
|---|---|---|
| M6PX-01 NC-3 cannot test condition 1 | BLOCKER | Accepted. Condition 1 states the M6 domain (`dpt_guard`) and names overloads; NC-M6PX-3 replaced by a `dpt_guard` overload |
| M6PX-02 condition 3 oracle incomplete | MAJOR | Accepted. Condition 3 and AC-M6PX-4 require effective, database-wide M5 and M7 and no USAGE on `dpt`; NC-M6PX-9 to 14 added (relation privilege, schema USAGE, security-definer wrapper, `PUBLIC`, membership, view path) |
| M6PX-03 no controls for conditions 2 and 5 | MAJOR | Accepted. Condition 2 covers dynamic SQL and quoting; scanner fixtures NC-M6PX-15 to 17; comparator fixtures NC-M6PX-18 to 20 with custody held constant; §3.1 records the scan of the word "grant" and of every dynamic SQL string |
| M6PX-04 AC-5 recount escape | MAJOR | Accepted. AC-M6PX-5 binds the exact fixture (196 triggers on 47 relations, trigger identity hash in §3); a change needs a new revision |
| M6PX-05 revision-record wording | MINOR | Accepted. The r3 row corrects the r2 statement |

Raw M6 stays **CONTRACT-OPEN** and T46 stays **BLOCKED** until this amendment is independently reviewed and the Owner merges it. Migrations 001–008 are not changed.

## 9. Review dispositions (r3, Post-PR42 consolidated review)

Review of r3 at `16fae18` (document Git LF SHA-256 `1016f292…f830e`): the Post-PR42 consolidated independent technical review, fresh non-author reviewers, held privately. Verdict **ACCEPT-WITH-CHANGES before Owner merge**. It is not gate approval and not an Owner decision.

| Finding | Severity | Disposition in r4 |
|---|---|---|
| Condition 3 / AC-M6PX-4: literal zero privilege on every relation contradicts M5's user-relation boundary and M10; probe excluded system schemas; M2 closure and SET-only path missing | HIGH | Accepted. Condition 3 (a)–(g) and AC-M6PX-4: M5 over every persistent user relation of every schema, system access and the temporary residual bound separately (values in §3), exact M2 closure, separate SET-only check, global M7 kept |
| Dependency evidence incomplete (r3 measure excluded function-class dependents from the count; the test filtered dependency types and omitted identities); custody and scanner too narrow | HIGH | Accepted. Full `pg_depend` enumeration with identities, fail closed on unresolved/forbidden rows; exact 196 tuples with timing, level, events and function (§3, `m6px-r4`); custody binds loaded bytes; bounded supported grammar refusing unclassified dynamic SQL |
| §2.1 / §5.1 effectivity: provisional status missing; circular merge gate | MEDIUM | Accepted. PROVISIONAL until condition 5 passes across 007–009 in the same run (AC-M6PX-10); the planning merge makes the rule effective and condition 5 verifies the exact implementation checkpoint before its merge |
| NC-9 to NC-20 specified but unrun; diagnostics not bound | specification | Re-specified with primary and secondary diagnostics; NC-M6PX-20b added; AC-M6PX-11 requires the named diagnostics. Still **unrun**: they are implemented test-only after this amendment is effective |

Raw M6 stays **CONTRACT-OPEN** until an independent review of r4 and the Owner's ordinary Human merge. T46 stays **BLOCKED** and C-PUBLIC-H **BLOCKED**. Migrations 001–008 are not changed.
