---
id: DPT-PLAN-011-AMENDMENT-M6-PREFIX-EXCEPTION
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-21
revision: r9
tags: [doomparfum, planning-amendment, application, p30-u03, privileges, m6, t11, public-safe]
source_of_truth: "../../README.md"
---

# Post-PR30 U03 Amendment M6-PX: raw M6 exception for migration prefixes 005 and 006 (PROPOSED, r9)

> **PROPOSED. Documentation only. Not effective until it is independently reviewed and the Human Owner merges it.** This is a standalone, separately reviewable docs-only planning amendment (class C, `DEVELOPMENT_WORKFLOW.md` §3.4 and §3.6). It is **not** part of Amendment A1-core, which became effective when the Owner merged PR #41 (merge `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`, 2026-12-15). It is **not** part of the W-R7 proposal either. Until it is effective, the literal raw M6 rule of [[Post_PR30_U03_Application_Principal_Contract_r7]] §7.6 stays the acceptance baseline, and the implementation keeps reporting raw M6 as **CONTRACT-OPEN**. No migration is changed. No privilege, role or database is changed.

## 0. Revision record

| Rev | Commit | Change |
|---|---|---|
| r1 | `6d1ac80` | First proposal: normative exception, five conditions, exact sets, evidence references. |
| r2 | `5f31489` (on top of the main merge `b6408ef`) | No change to the meaning of conditions 1–5 or to S005/S006. Adds: the A1-core merge status in place of the stale "Draft PR #41" wording (§0 header note, §5, §6); a precise definition of *migration custody* by Git blob identity (§3.2), used by the lapse clause; a static source verification of every factual premise against migrations 001–009 (§3.1); a condition-by-condition check matrix (§2.2); acceptance criteria AC-M6PX-1..9 (§2.3); negative controls NC-M6PX-1..8 (§2.4); a dependency analysis (§5.1). |
| r3 | `16fae18` | Addresses the non-author review of r2 at `5f31489` (§8). **Changes meaning, stricter only:** condition 1 states the M6 domain (`dpt_guard`) and names overloads; condition 2 covers dynamic SQL and identifier quoting or case; condition 3 requires database-wide effective M5 and M7 checks, through every privilege path. Binds AC-M6PX-5 to the exact measured dependent fixture (no recount escape). Replaces NC-M6PX-3 and adds negative controls for relation privilege, dependent-schema USAGE, a security-definer wrapper, `PUBLIC` and membership paths, an indirect view path, the source scanner (condition 2) and the comparator (condition 5). *Correction of the r2 row:* r2 said "no change to the meaning of conditions 1–5", but r2 also defined custody by Git blob identity and added acceptance criteria, which made the lapse clause and acceptance stricter. |
| r4 | `7a724b2`, `b8e8f2b` | Addresses the Post-PR42 consolidated independent technical review of r3 at `16fae18` (verdict ACCEPT-WITH-CHANGES; §9). **Changes meaning:** condition 3 replaces the literal "no privilege on any relation of the database" (which contradicted accepted M5's user-relation boundary and M10's expected catalog reads) by zero table, column and sequence privilege on every **persistent user relation in every schema**, with expected system access and the temporary residual bound **separately**; it adds the exact M2 membership and grant-option closure and a separate **SET-only** role-path check. The dependency condition enumerates **every** `pg_depend` row of every class and type with exact qualified identities and fails closed on an unresolved or forbidden row; AC-M6PX-5 binds the exact 196 trigger tuples including timing, level and events. Custody binds ordered file names, hashes and the loaded bytes, and requires a bounded supported grammar that refuses unclassified dynamic SQL. **Effectivity (§2.1, §5.1):** 005/006 results are PROVISIONAL until condition 5 passes across 007–009 in the same run; the circular "implementation PR merged first" gate is removed. NC-M6PX-9 to 20 are re-specified with expected primary and secondary diagnostics, and NC-M6PX-20b (missing required routine) is added. The relaxation is not widened: still only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005/006. |
| r5 | `8f41dd2` | Addresses the S10 author-commissioned non-author delta review of r4 (verdict REJECT; §10). The relaxation is not widened: still only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005/006. **Changes meaning, consistency and strictness only:**
- Condition 3 (d) replaces r4's internally unsatisfiable M2 wording ("no role granted to others", which L → G necessarily violates) by the exact `pg_auth_members` edges of contract r7 §7.6 M2.
- Condition 3 (b) and AC-M6PX-4 bind system access to an exact line-set fixture ([[Post_PR30_U03_Amendment_M6_Prefix_Exception_System_Access_Fixture]]), not to counts.
- New §2.5 defines the bounded condition-2 grammar: a closed statement-class list, body rules, the one executable dynamic form F1 and its allowed classes, and the forbidden tokens.
- AC-M6PX-3 requires full classification with fail-closed behaviour. NC-M6PX-17's expected diagnostics follow the grammar, and NC-M6PX-17b adds nine fixtures.
- AC-M6PX-12 states the fail-closed measurement-runner requirements. §3.2 states its hash convention.
- New author-run evidence: `m6px-r5` measures probe, G and L at 005–009 with hard assertions, and `m6px-r5-grammar` runs the classifier over 001–009 and the fixtures. |
| r6 | `25fe844` | Addresses the S10 round-2 author-commissioned non-author delta review of r5 (verdict REJECT; §12). The relaxation is not widened. **Changes strictness and evidence only:**
- §2.5 F1 must consume the whole `EXECUTE` expression: the balanced `format(…)` call must be followed by `;`, `INTO`, `USING` or the end of the body. Trailing concatenation fails closed.
- §2.5 parses every `format` specifier exactly. Every `%s` site must be one of four pinned sites (P-1 to P-4, five placeholders), each bound to its statement, literal and argument text by SHA-256 and to a stated closed value domain. Any other `%s` fails closed. r5's claim that measurement covers `%s` is withdrawn as false.
- AC-M6PX-3 and AC-M6PX-11 require exact diagnostic sets. NC-M6PX-17b's expected sets are corrected, and NC-M6PX-17c adds ten fixtures.
- AC-M6PX-12: system access is compared with the companion fixture's exact line set, with its 189 lines and SHA-256 asserted separately, never with the run's own probe. NC-M6PX-21 shows the difference.
- New author-run evidence: `m6px-r6`, `m6px-r6-grammar` and the negative-control run `m6px-r6-nc`. |
| r7 | `029fad1` | Addresses the S10 consolidated independent technical review of r6 at `25fe844` (records `bca980a`; verdict ACCEPT-WITH-CHANGES before planning merge; §13). The relaxation is not widened. **Changes strictness, oracle completeness and evidence only:**
- §2.5 classifies every statement inside a routine or `DO` body with a bounded statement grammar. A nested direct `GRANT`/`REVOKE` is shaped like a top-level one, so a nested `GRANT` naming `dpt_guard` fails. An unknown body statement fails closed, and a nested `CREATE ROLE` may carry only negative attributes. A SQL-executing builtin is recognized also as a quoted identifier (S10-M6-01).
- Condition 3 (b) and AC-M6PX-4: the system-access line carries column-only `INSERT`, `UPDATE` and `REFERENCES` as well as column `SELECT`. The fixture's 189 lines and SHA-256 are unchanged, because PostgreSQL 16.16 grants none of them by default (S10-M6-02).
- The measured diagnostics are made exact (S10-M6-03):
  - NC-M6PX-7 is executed at comparator level.
  - A custody failure applies the literal M6 at every prefix and reports why (AC-M6PX-8), instead of stopping.
  - M5 table and column-only privileges are distinct, each with its source (`direct`, `PUBLIC(explicit)`, `member:<role>`).
  - Condition 5 names the extra or missing final routine, and every condition-5 failure also reports "provisional 005/006 not promoted".
  - Raw at 001–004 (AC-M6PX-7) is asserted in the same run.
  - Every control has a forbidden-diagnostic list, which enforces "secondary none".
- r6's count "27 fixtures" is corrected to 26 fixtures plus one pin-mutation control. r7 has 39 fixtures plus that control.
- New author-run evidence: `m6px-r7`, `m6px-r7-grammar`, the negative-control run `m6px-r7-nc`, and RED runs against the unchanged r6 tools. |
| r8 | `3eb3f46` | Addresses the S11 consolidated independent delta review of r7 at `029fad1` (records `007478e`; verdict ACCEPT-WITH-CHANGES; §14). The relaxation is not widened. **Changes strictness, oracle completeness and evidence only:**
- §2.5 lexing recognizes PostgreSQL Unicode-escaped identifiers and strings (`U&"…"`, `U&'…'`, with an optional `UESCAPE`) and decodes them before any comparison. An invalid escape, an invalid `UESCAPE` character or an unterminated form fails closed (`cond2:lex`). So a `U&` spelling of `dpt_guard` in a top-level or nested `GRANT`, or of a SQL-executing builtin, is caught (S11-M6-01).
- §2.5 F1: the literal is checked for SQL-executing builtins in any spelling (`cond2:SQL-executing builtin in dynamic form`). A `%I` placeholder whose next token is `(` builds a call from an identifier and fails `cond2:identifier-constructed call in dynamic form` (S11-M6-01). No real migration has that shape.
- AC-M6PX-8: under a custody lapse the literal M6 also evaluates the final predicate at 009: exactly `dpt_guard.principal_id()` for G and L, none for the probe (`literal-M6:009:<role> extra final routine` or `missing required routine`). New controls NC-M6PX-8b and 8c reach it (S11-M6-02).
- §2.4: NC-M6PX-11b is a separate control for the SQL-standard-body `SECURITY DEFINER` variant of NC-M6PX-11, with a class-named secondary diagnostic. NC-M6PX-6's dependent-class diagnostic names its class. The measured inventory is stated exactly: **26 distinct measured controls** (S11-M6-02).
- NC-M6PX-17e adds 19 scanner fixtures (16 negative, 3 clean); 58 in total.
- New author-run evidence: `m6px-r8-grammar`, `m6px-r8`, the negative-control run `m6px-r8-nc`, and RED runs against the unchanged r7 tools. |
| r9 | this revision | Addresses the S12 consolidated independent runtime verification and delta review of r8 at `3eb3f46` (records `69a610e`; verdict ACCEPT-WITH-CHANGES; §15). The relaxation is not widened. **Changes the condition-2 grammar's strictness and evidence only** (S12-M6-01):
- §2.5 lexing: block comments nest, and the main lexer and the `UESCAPE` look-ahead now share one depth-aware comment scanner. A nested comment between a `U&` token and its `UESCAPE` clause can no longer end the comment early and hide the escape character. An unterminated nested comment fails `cond2:lex`.
- §2.5 F1: a `%I` placeholder is now marked without surrounding whitespace, so identifier characters next to it stay part of the same token. Any identifier or quoted identifier that contains a `%I` placeholder (as a prefix, suffix or infix, or after a schema qualifier), followed by `(` after any comments, fails `cond2:identifier-constructed call in dynamic form`. The name is built from an argument, so the grammar refuses it instead of guessing the name.
- NC-M6PX-17f adds 15 scanner fixtures (12 negative, 3 clean): 73 in total, the 58 earlier ones unchanged.
- New author-run evidence: `m6px-r9-grammar`, a RED run of the unchanged r8 classifier, a measurement `m6px-r9-measure` and the negative-control run `m6px-r9-nc` with the unchanged r8 runners. Migrations 001–009 and the measurement runners are unchanged. |

## 1. Why this amendment exists

U03 r7 §7.6 row **M6** reads: "In `dpt_guard`: EXECUTE on `principal_id()` only (if granted); none of the other 34 distinct signatures". U03-T11 requires an exact comparison of G and L against every row M1 to M13, *repeated after each migration*, with `PUBLIC`-derived rows reported as inherited.

At migration prefixes **005** and **006** the raw predicate `has_function_privilege(R, oid, 'EXECUTE')` is true for **every** `dpt_guard` routine that exists at that prefix, for both the group G and a LOGIN L. Source of the grant: PostgreSQL's default ACL for new functions (row M12: no `ALTER DEFAULT PRIVILEGES` in 001–009), so `PUBLIC` holds EXECUTE until migration 007 runs `REVOKE ALL ON ALL FUNCTIONS IN SCHEMA dpt_guard FROM PUBLIC`. Missing USAGE on `dpt_guard` blocks ordinary name-based reachability. It neither revokes nor disproves that grant (S6 split independent review, T11). The literal M6 rule therefore fails at 005 and 006. Migrations 001–008 are immutable published history, so the intermediate ACLs cannot be changed without rewriting that history.

The Owner supports preparing a **narrowly scoped explicit exception** for exactly these two intermediate states. The S6 independent review set the conditions: enforceable migration custody, verified lack of reachability, explicit raw reporting and unchanged final exact privileges. This amendment states that exception and nothing else.

## 2. Normative text (effective only on Human Owner merge)

> **Exception M6-PX (prefix states 005 and 006).** For U03-T11 and U03-T46, at migration prefix **005** and at prefix **006** only, and only for the exact routine sets **S005** and **S006** of §3, the raw predicate `has_function_privilege(G, oid, 'EXECUTE')` and `has_function_privilege(L, oid, 'EXECUTE')` may be true where the source of that privilege is PostgreSQL's default `PUBLIC` EXECUTE (the routine's ACL is the default, `proacl IS NULL`), provided that **every** one of the following holds at that prefix, for G and for L:
> 1. **Exact set.** The set of `dpt_guard` routines for which the raw predicate is true equals S005 (at 005) or S006 (at 006) exactly, by `regprocedure` identity. Any additional routine (including another overload of a member's name), any missing routine, or any routine whose ACL is not the default fails. The domain of raw M6 is schema `dpt_guard`; a routine of another schema is not in M6 and is governed, unchanged, by the other G1 rows (M7 and the reachability rows), which this exception does not relax.
> 2. **Provenance.** No migration up to that prefix contains a `GRANT` naming `dpt_guard`, whether written as a statement (in any identifier quoting or letter case) or built by dynamic SQL, and no routine of the set has an explicit ACL.
> 3. **Not reachable.** The role has no USAGE on schema `dpt_guard`, so the reachable M6 predicate (`EXECUTE` and schema USAGE) is empty. Every `pg_depend` row whose referenced object is a routine of the set, of **every** `classid` and every `deptype` *(r4)*, is enumerated with its exact qualified identity (`pg_identify_object`); an unresolved identity fails, and every row must be a trigger, policy, rewrite rule, column default or constraint of a relation on which the role holds no privilege and whose schema it cannot use. A dependent of any other class (for example a function, cast, operator, aggregate, type function or event trigger) fails. All privilege checks are **effective** (`has_*_privilege`, so they include `PUBLIC` and every role-membership path) and **database-wide** *(r4)*: (a) **M5** — the role holds no table, column or sequence privilege on any **persistent user relation in any schema** (every `pg_class` row of kind `r`, `p`, `v`, `m`, `f` or `S` with `relpersistence = 'p'` outside `pg_catalog`, `information_schema` and the `pg_toast`/`pg_temp` families), which also excludes indirect DML paths into a dependent relation through a view, an inheritance or partition parent or a referencing foreign-key action; (b) **expected system access** — the role's effective privileges on relations of `pg_catalog` and `information_schema` equal, as an exact line set, the fixture [[Post_PR30_U03_Amendment_M6_Prefix_Exception_System_Access_Fixture]] *(r5)* (the PostgreSQL 16.16 defaults: read access per M10, the one `PUBLIC`-updatable system view `pg_catalog.pg_settings`, and column-level SELECT only on `pg_catalog.pg_subscription`); a missing, extra or changed line fails and counts are never compared alone; they are reported separately and are never counted as M5; (c) **temporary residual** — `TEMPORARY` and `CONNECT` on the database through the `PUBLIC` default are reported separately and are not M5; (d) **M2** *(r5)* — the `pg_auth_members` rows in which the role appears as member or as granted role are exactly: for the membership-free probe role, none; for G and for L, the single row `member = L, roleid = G, admin_option = false, inherit_option = true, set_option = false` (contract r7 §7.6 M2: "L → exactly one membership, in G, INHERIT TRUE, SET FALSE, ADMIN FALSE; G → member of nothing"). So G is a member of no role, L is a member of G only, the one permitted inverse edge is G granted to L, and neither holds ADMIN OPTION on any role; the recursive closure (`pg_has_role(role, r, 'USAGE')`, r ≠ role) is empty for the probe and for G and exactly {G} for L; (e) **SET-only paths** — `pg_has_role(role, r, 'SET')` is false for every role r other than itself (an inherited-privilege predicate cannot substitute for role-switch authority, so this is checked separately); (f) no USAGE on schema `dpt`; and (g) the reachable security-definer set (M7: `prosecdef` routines in any schema that the role can both EXECUTE and reach through schema USAGE) is empty, checked globally and independently of the dependency classes.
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
| 2 Provenance | no `GRANT` naming `dpt_guard` in migrations up to the prefix, as a statement or through dynamic SQL; no explicit routine ACL | *(r5)* the classifier of §2.5: every top-level statement in the closed class list, every routine or `DO` body dollar-quoted `plpgsql`/`sql` and scanned, every dynamic-SQL site of form F1 with an allowed class and no forbidden token, no SQL-executing builtin; anything else fails closed; plus `proacl IS NULL`. *(r4 wording, superseded: a tokenizer for a bounded supported grammar; a scanner for one formatting idiom is not acceptable.)* | partly: the r1 scan is a plain text search | NC-4, NC-8, NC-15, NC-16, NC-17 |
| 3 Not reachable | no USAGE on `dpt_guard` or `dpt`; reachable M6 empty; M5 empty on every persistent user relation of every schema; system access equal to the recorded defaults and temporary residual reported separately; exact M2 closure; no SET-only path; global M7 empty; every `pg_depend` row of every class/type resolved and of a permitted class | effective `has_*_privilege` and `pg_has_role(…, 'SET')` predicates; full `pg_depend` enumeration with `pg_identify_object`; dependent class allowlist | partly (r3 probe excluded system schemas without binding them, and its dependency count filtered classes) | NC-5, NC-6, NC-9 to NC-14 |
| 4 Raw reporting | raw set reported in full per prefix and role, with source | report presence and content | partly: the r1 test asserts the sets, not that the T11 report lists them | NC-7 |
| 5 Later revocation | 007 contains the schema-wide revoke; raw set empty at 007 and 008; exactly `principal_id()` at 009 | static scan + measurement | yes | NC-8 (custody), NC-18, NC-19, NC-20 (comparator, custody held constant) |

### 2.3 Acceptance criteria (for the implementation, once this amendment is effective)

- **AC-M6PX-1.** At 005 and 006, for G and L, the raw set equals S005 / S006 exactly, and the SHA-256 of the sorted identity list joined by LF without a trailing LF *(r5: stated convention)* equals the value in §3.
- **AC-M6PX-2.** Every routine of the set has `proacl IS NULL` at that prefix.
- **AC-M6PX-3** *(r5, replaces r4)*. The condition-2 classifier of §2.5 classifies **every** statement of migrations 001 up to the prefix, every routine and `DO` body and every dynamic-SQL site, with no unclassified item; it finds no `GRANT` naming `dpt_guard` (any quoting or letter case) and no forbidden token in an F1 literal. Any unclassified statement, body or dynamic form (including concatenated text, a variable, a non-literal first `format` argument, a literal with several statements and a SQL-executing builtin) fails closed. *(r6)* So does an F1 call whose expression continues after the closing parenthesis of `format`, an invalid `format` specifier, and any `%s` site that is not one of the pinned sites P-1 to P-4 of §2.5 with all four hashes equal; a pin that no longer matches any site also fails. The classifier passes its own fixtures NC-M6PX-15 to 17c, each with **exactly** the named diagnostic set (no missing and no extra diagnostic) and does **not** fire on the comment and error-message occurrences of the word "grant" in 005 and 006 (§3.1). A format-string-only scanner does not satisfy this criterion. *(r7, S10-M6-01)* Inside every routine and `DO` body, every statement is classified by the body grammar of §2.5:
  - A nested direct `GRANT` or `REVOKE` is checked exactly like a top-level one.
  - An unknown body statement fails `cond2:unclassified body statement`.
  - A nested `CREATE ROLE` with any attribute other than the negative ones fails.
  - A SQL-executing builtin fails also when written as a quoted identifier.
  - The classifier passes NC-M6PX-17d with exact diagnostic sets, and the pin-mutation control.
  - *(r8, S11-M6-01)* A Unicode-escaped identifier or string (`U&"…"`, `U&'…'`, optional `UESCAPE`) is decoded before every comparison, so it is compared exactly like its plain spelling. An escape the lexer cannot decode fails closed.
  - *(r8, S11-M6-01)* An F1 literal that names a SQL-executing builtin, in any spelling, fails `cond2:SQL-executing builtin in dynamic form`. An F1 literal in which the token after a `%I` placeholder is `(` fails `cond2:identifier-constructed call in dynamic form`, because the call target would be built from an argument.
  - *(r8)* The classifier passes NC-M6PX-17e with exact diagnostic sets: 58 fixtures in total, the 39 earlier ones unchanged.
  - *(r9, S12-M6-01)* Comments are skipped the same way everywhere, nested to any depth, including between a `U&` token and its `UESCAPE` clause; an unterminated nested comment fails `cond2:lex`. An F1 literal in which an identifier or quoted identifier that contains a `%I` placeholder (prefix, suffix, infix or qualified) is followed by `(` fails `cond2:identifier-constructed call in dynamic form`.
  - *(r9)* The classifier passes NC-M6PX-17f with exact diagnostic sets: 73 fixtures in total, the 58 earlier ones unchanged.
- **AC-M6PX-4.** At 005 and 006, for G and L, by effective predicates: reachable M6 is empty; M5 is empty on every persistent user relation of every schema (table, column and sequence privileges); the system-relation privileges equal the exact line set of [[Post_PR30_U03_Amendment_M6_Prefix_Exception_System_Access_Fixture]] *(r5; r7: the line also carries column-only `INSERT`, `UPDATE` and `REFERENCES`, S10-M6-02)* (reported separately, never counted as M5); `TEMPORARY`/`CONNECT` are reported as the `PUBLIC`-default residual; the `pg_auth_members` edges are exactly those of condition 3 (d) *(r5)*; no SET-only role path exists; M7 is empty globally (no reachable `prosecdef` routine in any schema); and neither role holds USAGE on `dpt_guard` or `dpt`.
- **AC-M6PX-5.** Every `pg_depend` row referencing a routine in the set, of every class and dependency type, resolves to an exact qualified identity and is of a permitted class (trigger, policy, rewrite rule, column default, constraint) on a relation where the role has no privilege. At 005 there are none. At 006 they are **exactly** the fixture of §3: 196 rows, all `pg_trigger` with `deptype = 'n'`, on 47 relations of schema `dpt`, 13 distinct functions; the trigger identity list and *(r4)* the full trigger tuple list (relation, trigger name, timing, level, events, constraint-trigger flag, function) each have the SHA-256 given there. Any other count, class, type or tuple fails. A legitimate change needs a new revision of this amendment; there is no recount allowance.
- **AC-M6PX-6.** The T11 report lists, for 005 and 006 and for each role, the raw set by identity, its ACL source (`default PUBLIC`) and every dependent, and labels the prefix result `PASS (M6-PX)`, never plain `PASS`.
- **AC-M6PX-7.** At 001–004, 007 and 008 the raw set is empty; at 009 and final it is exactly `dpt_guard.principal_id()`. *(r7)* All of these prefixes are asserted in the same run as 005 and 006.
- **AC-M6PX-8.** The migration custody check of §3.2 passes before any measurement, on the ordered file names, their hashes **and the bytes actually loaded** into the disposable server *(r4)*; if it fails, the run applies the literal M6 at every prefix and reports why. *(r7, S10-M6-03)* The runner does not stop on a custody failure. It records the custody failures, sets the rule to "literal (custody lapse)", measures every prefix, and fails every prefix whose raw set is not empty under the literal rule (`literal-M6:<prefix>:<role> raw not empty`). 005 and 006 can then never pass. Only a prefix set that is not one file per 001–009 is refused as not measurable. *(r8, S11-M6-02)* Under the literal rule the run also evaluates the final 009 predicate for every role: G and L must hold exactly `dpt_guard.principal_id()` and the probe nothing. A deviation fails `literal-M6:009:<role> extra final routine <identity>` or `literal-M6:009:<role> missing required routine <identity>`, and a 009 that cannot be measured fails `literal-M6:009:<role> not measured`.
- **AC-M6PX-10 (r4).** The 005/006 results are reported PROVISIONAL until condition 5 passes at 007, 008 and 009 in the same run; only then are they reported `PASS (M6-PX)`. A run that stops before 009 never reports `PASS (M6-PX)`. *(r7)* When conditions 1 to 4 hold at 005 and 006 but condition 5 fails, the run reports the secondary diagnostic "provisional 005/006 not promoted" and labels 005/006 `PROVISIONAL, not promoted`.
- **AC-M6PX-11 (r4; r6 exact sets).** Every negative control reports its expected primary diagnostic, and the secondary diagnostic where §2.4 names one; a control that fails for a different reason does not count. *(r6)* For the scanner fixtures (NC-M6PX-15 to 17c) the reported diagnostic set must **equal** the set §2.4 names. For a measured control, every diagnostic §2.4 names must be reported, and a run that stops on an apply error instead does not count. *(r7)* Where §2.4 says "secondary none", the control also lists the diagnostics that must **not** appear, and a control that reports one of them does not count. *(r8, S11-M6-02)* The measured inventory is exactly the 26 controls listed in §2.4 (NC-M6PX-1 to 14 with 8b, 8c, 9b, 11b, 13a and 13b, 18 to 20b, 21, 22 and 22b). The scanner fixtures are counted separately.
- **AC-M6PX-12 (r5).** The measurement runner fails closed. Specifically:
  - It stops on the first error.
  - It requires exactly one file per prefix 001–009, verifies each Git blob id against §3.2 before loading, and loads only the LF-normalised bytes it hashed.
  - It reads back and compares the ledger rows.
  - It orders every query by explicit columns and builds and hashes the exact canonical lists of AC-M6PX-1 and 5 and of the system-access fixture.
  - It asserts every expected set, count, identity, edge and hash, and rejects unresolved or forbidden rows.
  - *(r6)* It loads the companion fixture's line list, asserts its 189 lines, their order and its SHA-256 `e2db2f1f…3424` before any measurement, and compares each role's system-access list at 005 and 006 with that line set, reporting missing and extra lines. The run's own probe is never the oracle.
  - It removes its container.
  - *(r7)* It reports the raw set per prefix and role with its ACL source and asserts that report (condition 4).
  - *(r7)* It reports M5 table and column-only privileges separately, with their source.
  - *(r7)* It asserts raw at 001–004 in the same run.
  - *(r7)* It applies the literal-M6 fallback on a custody failure.
  - A run that does not hold every assertion reports FAIL with the failed assertions listed. A hash or count is never reported as reproduced unless it was compared.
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
| NC-M6PX-6 | create a dependent of a non-permitted class (for example a cast or operator using an S005 routine) | 005 | condition 3: dependent class *(r8: exact primary `cond3:005 forbidden dependent class pg_proc public.nc6()`, the class and identity of the dependent; M7 forbidden, since the function is not `SECURITY DEFINER`)* |
| NC-M6PX-7 | suppress the raw-set listing in the report (comparator-level mutation) *(r7: executed; the runner's raw report is removed at 005 after measurement, before the comparison)* | 005 | condition 4: raw reporting missing *(r7: `cond4:005:<role> raw reporting missing or wrong` for every role)* |
| NC-M6PX-8 | measure against a migration tree whose 001–008 blob identities differ from §3.2 (copy with one byte changed, scratch only) | all | custody lapse: literal M6 applies, 005/006 fail *(r7: primary `custody:003_provenance.sql blob`; secondary `literal-M6:005:<role> raw not empty` and `literal-M6:006:<role> raw not empty`; forbidden: any condition-1 or condition-3 diagnostic, since the M6-PX rule is not applied; r8: also any condition-5 or `literal-M6:009` diagnostic, since 009 is unchanged)* |
| NC-M6PX-8b | *(r8, S11-M6-02)* custody lapse as NC-M6PX-8 (one byte of 003 changed), plus, after 009, `GRANT EXECUTE ON FUNCTION dpt_guard.is_curator()` to G | all | primary `custody:003_provenance.sql blob`; secondary `literal-M6:005/006:<role> raw not empty` and `literal-M6:009:<role> extra final routine dpt_guard.is_curator()` for G and L. This shows that the literal fallback evaluates the 009 predicate |
| NC-M6PX-8c | *(r8, S11-M6-02)* a copy of 009 whose grant names `dpt_guard.is_curator()` instead of `principal_id()` (scratch tree only) | all | primary `custody:009_application_principal.sql blob`; secondary `literal-M6:009:<role> missing required routine dpt_guard.principal_id()` and `extra final routine dpt_guard.is_curator()` for G and L |
| NC-M6PX-9 | `GRANT SELECT` on one dependent relation (for example `dpt.access_scopes`) to G; *(r4)* and a separate column-only control: `GRANT SELECT (id)` on one dependent relation to G | 006 | primary `cond3:M5 table privilege` (column-only run: `cond3:M5 column privilege`); no secondary *(r7: each with `source direct`; the other M5 kind is forbidden)* |
| NC-M6PX-10 | `GRANT USAGE ON SCHEMA dpt` to G, with no relation privilege | 006 | primary `cond3:dependent-schema USAGE`; secondary none (M5 stays empty, isolating the schema rule) |
| NC-M6PX-11 | create in schema `public` a `SECURITY DEFINER` function owned by the migration owner that calls an S005 routine, leaving its default `PUBLIC` EXECUTE; *(r4)* the body is plpgsql (no `pg_depend` row), so the global M7 check is exercised separately from the dependency class | 005 | primary `cond3:M7 reachable definer public.<name>()`; secondary none. A SQL-standard-body variant adds secondary `cond3:forbidden dependent class pg_proc` *(r8: that variant is the separate control NC-M6PX-11b; NC-M6PX-11 itself forbids the dependent-class diagnostic)* |
| NC-M6PX-11b | *(r8, S11-M6-02)* `CREATE FUNCTION public.nc11b() RETURNS uuid LANGUAGE sql SECURITY DEFINER BEGIN ATOMIC SELECT dpt_guard.principal_id(); END`, default `PUBLIC` EXECUTE | 005 | primary `cond3:005:<role> M7 reachable definer`; secondary `cond3:005 forbidden dependent class pg_proc public.nc11b()` and the dependent-count diagnostic, since a SQL-standard body records a `pg_depend` row |
| NC-M6PX-12 | `GRANT INSERT` on one dependent relation to `PUBLIC` | 006 | primary `cond3:M5 table privilege` with source `PUBLIC(explicit)`; secondary none *(r7: the source is reported; column-only M5 forbidden)* |
| NC-M6PX-13 | (a) create a scratch role with `UPDATE` on one dependent relation and grant G membership in it WITH INHERIT TRUE, SET FALSE; (b) *(r4)* the same role granted WITH INHERIT FALSE, SET TRUE and no direct privilege of G | 006 | (a) primary `cond3:M5 table privilege` via `member:<role>` *(r7: reported as `source member:nc13`)*, secondary `cond3:M2 closure`; (b) primary `cond3:SET-only path <role>`, secondary `cond3:M2 closure` (M5 stays empty: an inherited predicate cannot see it) |
| NC-M6PX-14 | create a view over one dependent relation in a schema G can use, grant G `INSERT` on the view, and *(r4)* make it genuinely usable (auto-updatable, owner holds `INSERT` on the base relation) | 006 | primary `cond3:M5 table privilege` on the view; partition-parent and foreign-key-action paths are covered by the same predicate because any such path needs a privilege on some persistent user relation |
| NC-M6PX-15 | scanner fixture (synthetic text, never a migration file): `GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_runtime;` | fixture | primary `cond2:GRANT naming dpt_guard` (direct statement) |
| NC-M6PX-16 | scanner fixtures: the same statement with `"dpt_guard"` quoted (exact), with unquoted `DPT_Guard` (folds to `dpt_guard`), and *(r4)* a clean control with quoted `"DPT_Guard"` (case-sensitive, a different schema) | fixture | first two: primary `cond2:GRANT naming dpt_guard`; the quoted mixed-case control must pass the scanner (and is caught, if executed, by condition 1/3 measurement) |
| NC-M6PX-17 | scanner fixtures: `DO $$ BEGIN EXECUTE format('GRANT USAGE ON SCHEMA %I TO dpt_runtime', 'dpt_guard'); END $$;`, *(r4)* an `EXECUTE 'GR' \|\| 'ANT …'` concatenation, and one unknown dynamic form (`EXECUTE v_sql` with a variable of unknown content) | fixture | *(r5, per §2.5)* the format fixture: primary `cond2:unclassified dynamic form` (a leading `GRANT` is not an F1 class); the concatenation and the variable: primary `cond2:unclassified dynamic SQL` (fail closed before any token test). r4's `cond2:dynamic GRANT` remains the diagnostic for a `GRANT` token inside an otherwise classified F1 literal (NC-M6PX-17b (a)) |
| NC-M6PX-17b | *(r5)* scanner fixtures: (a) `EXECUTE format('SELECT 1; GRANT USAGE ON SCHEMA dpt_guard TO x')`; (b) `EXECUTE format(f \|\| ' USAGE …')` (non-literal first argument); (c) `ALTER DEFAULT PRIVILEGES IN SCHEMA dpt_guard GRANT EXECUTE ON FUNCTIONS TO x`; (d) `GRANT dpt_runtime TO dpt_catalogue_reader`; (e) `SELECT query_to_xml('GRANT …', true, true, '')`; (f) a routine body in single quotes; (g) a routine in `plpython3u`; (h) `ALTER FUNCTION dpt_guard.principal_id() OWNER TO x`; (i) `SET ROLE dpt_runtime` | fixture | (a) primary `cond2:dynamic literal with several statements`, secondary `cond2:dynamic GRANT`; (b) `cond2:unclassified dynamic SQL`; (c), (h), (i) `cond2:unclassified statement`; (d) `cond2:role membership grant/revoke`; (e) `cond2:SQL-executing builtin`; (f) `cond2:routine body not dollar-quoted`; (g) `cond2:routine language`. *(r6, exact sets)* (a) is {`cond2:dynamic literal with several statements`, `cond2:dynamic GRANT`, `cond2:dynamic form naming dpt_guard`}; (f) is {`cond2:routine body not dollar-quoted`, `cond2:routine body count`}; each other item is the one diagnostic named |
| NC-M6PX-17c | *(r6)* scanner fixtures: (k) `EXECUTE format('SELECT 1') \|\| '; GRANT USAGE ON SCHEMA dpt_guard TO x'` (trailing concatenation); (l) `EXECUTE format('SELECT 1; %s', v)` with `v` holding a `GRANT`; (m) `EXECUTE format('SELECT %s', v)`; (n) `%1$s`; (o) `%-5s`; (p) `%d`; (q) an unclosed `format(`; (r) the literal of P-2 in a statement other than the pinned one; (s) a clean F1 followed by `INTO` and `USING`; (t) a clean F1 containing `%%` | fixture | (k), (q) {`cond2:unclassified dynamic SQL`}; (l) {`cond2:dynamic literal with several statements`, `cond2:unpinned %s site`}; (m), (n), (o), (r) {`cond2:unpinned %s site`}; (p) {`cond2:dynamic literal format spec`}; (s), (t) none (clean controls) |
| NC-M6PX-18 | after prefix 007 (custody unchanged), `GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA dpt_guard TO PUBLIC`, as if the 007 revoke were undone | 007 | primary `cond5:raw set not empty at 007`; secondary `provisional 005/006 not promoted` *(r7: both asserted)* |
| NC-M6PX-19 | after prefix 008 (custody unchanged), `GRANT EXECUTE` on one 008 routine to `PUBLIC` | 008 | primary `cond5:raw set not empty at 008`; secondary `provisional 005/006 not promoted` *(r7: both asserted)* |
| NC-M6PX-20 | after prefix 009 (custody unchanged), `GRANT EXECUTE` on one more `dpt_guard` routine to G | 009 | primary `cond5:extra final routine` *(r7: named, `dpt_guard.is_curator()`)*; secondary `provisional 005/006 not promoted`; *(r7)* `missing` forbidden |
| NC-M6PX-20b | *(r4)* after prefix 009 (custody unchanged), `REVOKE EXECUTE ON FUNCTION dpt_guard.principal_id() FROM` G | 009 | primary `cond5:missing required routine principal_id()`; secondary `provisional 005/006 not promoted`; *(r7)* `extra` forbidden |
| NC-M6PX-21 | *(r6)* after prefix 005, `REVOKE SELECT ON pg_catalog.pg_settings FROM PUBLIC`: a system-access change that is equal for every role and prefix | 005 | primary `cond3(b): system access differs from the fixture` at 005 and 006 for every role. r5's runner compared each role with its own 005 probe and would have passed this |
| NC-M6PX-17d | *(r7, S10-M6-01)* scanner fixtures: (u) a nested direct `GRANT USAGE ON SCHEMA dpt_guard` in a `DO` body; (v) a nested `GRANT EXECUTE ON FUNCTION "dpt_guard".principal_id()` in a plpgsql function; (w) the same inside `IF … THEN`, with `DPT_GUARD` unquoted; (x) a nested `GRANT` in a `LANGUAGE sql` body; (y) a nested membership `GRANT`; (z) `SELECT "query_to_xml"(…)`; (aa) `PERFORM pg_catalog."query_to_xml"(…)` in a body; (ab) a nested `SET ROLE`; (ac) a nested `ALTER DEFAULT PRIVILEGES … GRANT EXECUTE`; (ad) a nested `CALL`; (ae) a nested `CREATE ROLE … IN ROLE`; (af) clean: `RAISE NOTICE` text and a comment containing "grant … dpt_guard"; (ag) clean: the 001 pattern `IF NOT EXISTS … THEN CREATE ROLE x NOLOGIN NOSUPERUSER NOBYPASSRLS` | fixture | exact sets: (u) to (x) {`cond2:GRANT naming dpt_guard`}; (y) {`cond2:role membership grant/revoke`}; (z), (aa) {`cond2:SQL-executing builtin`}; (ab) to (ad) {`cond2:unclassified body statement`}; (ae) {`cond2:nested CREATE ROLE option`}; (af), (ag) none |
| NC-M6PX-17e | *(r8, S11-M6-01)* scanner fixtures NC17ah to NC17az: (ah) a top-level `GRANT … ON FUNCTION U&"dpt\005fguard".principal_id()`; (ai) a nested `GRANT` in a `DO` body with lower-case `u&"\0064pt_guard"`; (aj) the same with a custom `UESCAPE '!'`; (ak) a 6-digit `\+00005f` escape; (al) a `U&` spelling of `query_to_xml` called in `SELECT`; (am) the same with a custom `UESCAPE`; (an) to (aq) F1 literals that call `query_to_xml` plain, as a quoted identifier, as a `U&` identifier, and with the whole format string written as `U&'…'`; (ar) `format('SELECT %I(…)', 'query_to_xml', …)`; (as) `format('SELECT pg_catalog.%1$I (…)', v, …)`; (at) to (aw) an invalid escape, an invalid `UESCAPE` character (`+`), code point zero and a lone surrogate; clean: (ax) a `U&` spelling of another schema, (ay) a doubled escape character, (az) an F1 literal whose `%I` arguments are identifiers that are not called (one of them the text `query_to_xml`) | fixture | exact sets: (ah) to (ak) {`cond2:GRANT naming dpt_guard`}; (al), (am) {`cond2:SQL-executing builtin`}; (an) to (aq) {`cond2:SQL-executing builtin in dynamic form`}; (ar), (as) {`cond2:identifier-constructed call in dynamic form`}; (at) to (aw) {`cond2:lex`}; (ax) to (az) none |
| NC-M6PX-17f | *(r9, S12-M6-01)* scanner fixtures NC17ba to NC17bo. Nested comments before `UESCAPE`: (ba) a top-level `GRANT USAGE ON SCHEMA U&"dpt!005fguard" /* a /* b */ c */ UESCAPE '!'`; (bb) the same in a `DO` body; (bc) a `U&` spelling of `query_to_xml` with a custom escape after a nested comment, called in `SELECT`; (bd) three levels of nested comment and a line comment before `UESCAPE`; (be) an unterminated nested comment before `UESCAPE`; (bf) an F1 literal that calls a `U&` spelling of `query_to_xml` with a nested comment before `UESCAPE`. `%I` adjacency in F1: (bg) `%I_xml(…)` with argument `'query_to'`; (bh) `query_to_%I(…)`; (bi) positional infix `query%1$I_xml (…)`; (bj) quoted `"%I_xml"(…)`; (bk) `%I /* c /* d */ */ (…)`; (bl) `pg_catalog.%I_xml(…)`. Clean: (bm) an F1 literal with `%I_v` and `%I_id` that are not called; (bn) a `U&` spelling of another schema after a nested comment; (bo) a `GRANT` naming `dpt_guard` entirely inside a nested comment | fixture | exact sets: (ba), (bb), (bd) {`cond2:GRANT naming dpt_guard`}; (bc) {`cond2:SQL-executing builtin`}; (be) {`cond2:lex`}; (bf) {`cond2:SQL-executing builtin in dynamic form`}; (bg) to (bl) {`cond2:identifier-constructed call in dynamic form`}; (bm) to (bo) none |
| NC-M6PX-22 | *(r7, S10-M6-02)* after prefix 005, `GRANT REFERENCES (oid) ON pg_catalog.pg_namespace TO PUBLIC`: a column-only system privilege on an already readable relation; variant 22b: `GRANT UPDATE (rolname) ON pg_catalog.pg_authid TO PUBLIC`, on a relation with no default access | 005 | primary `cond3(b): system access differs from the fixture` at 005 and 006 for every role. r6's line had column `SELECT` only and would have passed both (RED run) |

NC-M6PX-15 to 17f run against the scanner alone, on synthetic text. *(r6)* NC-M6PX-2 drops a routine that no later migration references (with its dependent triggers), so that migrations 007 to 009 still load; dropping a routine that 007 grants on stops the run at an apply error, which AC-M6PX-11 does not count. The real migrations are the clean fixture: the scanner must pass them, comments and error-message strings included. NC-M6PX-18 to 20b keep the custody check passing, so a failure is attributable to the comparator and not to custody (finding M6PX-03).


### 2.5 Condition-2 bounded grammar (r5; r6 complete F1 and pinned `%s`)

The classifier reads migrations 001 up to the prefix after CRLF→LF normalisation. Its rules:

**Lexing.** It tokenises by PostgreSQL lexical rules:
- `--` and nested `/* */` comments;
- `'…'` literals with `''`;
- `"…"` identifiers with `""`, kept exact;
- unquoted identifiers folded to lower case;
- dollar-quoted strings with optional tags;
- positional parameters, numbers and operators.

An `E'…'` string, an unterminated token or an unknown character fails closed. Statements are split on `;` outside quoted text.

*(r9, S12-M6-01)* **Comments.** A block comment nests: each `/*` inside it opens a further level, and it ends only at the `*/` that closes the outermost level. One comment scanner is used wherever the lexer skips comments, including the look-ahead from a `U&` token to its `UESCAPE` clause. r8's look-ahead stopped at the first `*/`, so a nested comment could hide the escape character, and the token was then decoded with the default escape. An unterminated block comment, at any depth, fails `cond2:lex`.

*(r8, S11-M6-01)* **Unicode escapes.** `U&"…"` identifiers and `U&'…'` strings are recognized, with an optional `UESCAPE '<c>'` after them (comments and whitespace may come between). The escape character, `\` by default, introduces `XXXX` or `+XXXXXX` hexadecimal code points; a doubled escape character is the character itself; UTF-16 surrogate pairs are combined. The decoded text replaces the token, so `U&"\0064pt_guard"` is the identifier `dpt_guard` (kept exact, as for any quoted identifier). An invalid code point (including zero), a lone surrogate, an escape character that is a hexadecimal digit, `+`, a quote or whitespace, or a truncated escape fails `cond2:lex`.

**Statement classes (closed list).** A statement must begin with one of these keyword sequences, longest match first:
- `ALTER POLICY`, `ALTER TABLE`;
- `CREATE CONSTRAINT TRIGGER`, `CREATE DOMAIN`, `CREATE [OR REPLACE] FUNCTION`, `CREATE [UNIQUE] INDEX`, `CREATE POLICY`, `CREATE ROLE`, `CREATE SCHEMA`, `CREATE TABLE`, `CREATE TRIGGER`, `CREATE [OR REPLACE] VIEW`;
- `COMMENT ON`, `DO`, `GRANT`, `INSERT INTO`, `REVOKE`, `SELECT`, `BEGIN`, `COMMIT`.

Anything else fails `cond2:unclassified statement`. That covers, for example, `ALTER DEFAULT PRIVILEGES`, `ALTER FUNCTION … OWNER`, `ALTER ROLE`, `SET ROLE`, `SET SESSION AUTHORIZATION`, `CREATE EXTENSION`, `CREATE LANGUAGE`, `PREPARE` and `EXECUTE`.

**`GRANT`/`REVOKE`.** Each must be a privilege statement with an `ON` clause. Its privilege words, excluding parenthesised column lists, must come from `SELECT INSERT UPDATE DELETE TRUNCATE REFERENCES TRIGGER USAGE EXECUTE CREATE ALL PRIVILEGES CONNECT TEMPORARY TEMP`. A role-membership `GRANT`/`REVOKE` fails. A `GRANT` whose `ON` clause names `dpt_guard` (unquoted in any letter case, or quoted exactly `"dpt_guard"`) up to the prefix fails condition 2.

**Bodies.** Every `CREATE … FUNCTION` and `DO` body must be one dollar-quoted string in `plpgsql` or `sql`. It is lexed and scanned as code, and a nested dollar string inside it fails. A dollar string outside a body fails.

*(r7, S10-M6-01)* **Body statements.** Every statement of a body, split on `;`, is classified after its plpgsql control prefixes are removed. The prefixes are:
- `<<label>>`, `DECLARE`, `BEGIN`, `EXCEPTION`, `ELSE`, `LOOP`;
- `IF`, `ELSIF` or `WHEN` … `THEN`, scanned at parenthesis depth 0 and outside `CASE … END` expressions;
- `FOR`, `FOREACH` or `WHILE` … `LOOP`;
- `CASE` … `WHEN` as a statement.

The remainder must be one of the following; anything else fails `cond2:unclassified body statement`:
- `END [IF|LOOP|CASE|label]`.
- In the `DECLARE` section, a declaration (a name followed by a type).
- `SELECT`, `PERFORM`, `INSERT INTO`, `UPDATE`, `DELETE FROM`, `WITH`, `RETURN`, `RAISE`, `EXECUTE`, `NULL`, `CONTINUE`, `EXIT`, `GET DIAGNOSTICS` or `ASSERT`. `EXECUTE` is further limited by the dynamic-SQL rule below.
- A plpgsql assignment (`target`, optionally followed by `.field` parts and one subscript, then `:= expr`).
- `GRANT` or `REVOKE`, checked exactly as at top level, so a nested `GRANT` naming `dpt_guard` fails `cond2:GRANT naming dpt_guard`.
- `CREATE ROLE <name>` with only `NOLOGIN`, `NOSUPERUSER`, `NOBYPASSRLS`, `NOCREATEDB`, `NOCREATEROLE`, `NOREPLICATION`, `INHERIT` or `NOINHERIT`. Any other clause (for example `IN ROLE`, `ROLE`, `ADMIN`, `LOGIN`, `SUPERUSER`, `PASSWORD`) fails `cond2:nested CREATE ROLE option`.

In a body, `EXECUTE` followed by `ON` is the privilege word of a nested `GRANT`/`REVOKE`, not dynamic SQL; that statement is classified by the rule above.

**Dynamic SQL.** Inside a body, every `EXECUTE` must be one of two forms; anything else fails `cond2:unclassified dynamic SQL`:
- `EXECUTE FUNCTION`/`PROCEDURE`: the static trigger clause.
- **F1**, `EXECUTE format('<one string literal>' [, args…])`. *(r6)* The parenthesis that opens `format` must have a matching close, and the token after it must be `;`, `INTO`, `USING` or the end of the body; anything else (for example `|| '…'`) fails `cond2:unclassified dynamic SQL`. Every `%` in the literal must start a PostgreSQL format specifier, `%[n$][-][width]` followed by `s`, `I` or `L`, or be `%%`; anything else fails `cond2:dynamic literal format spec`. The literal is lexed with `%I`, `%L` and `%s` replaced by neutral tokens, and it must satisfy all of the following:
  - It is one statement.
  - It begins with `SELECT`, `UPDATE`, `CREATE TRIGGER`, `CREATE CONSTRAINT TRIGGER`, `CREATE INDEX` or `ALTER TABLE … ADD`; otherwise it fails `cond2:unclassified dynamic form`.
  - It contains none of `GRANT REVOKE OWNER ROLE AUTHORIZATION DEFINER PRIVILEGES POLICY DO FUNCTION PROCEDURE LANGUAGE EXTENSION COPY EXECUTE`. The one exception is `EXECUTE FUNCTION` in the two trigger classes.
  - Outside the trigger classes it does not name `dpt_guard`.
  - *(r8, S11-M6-01)* It names no SQL-executing builtin (the list below, in any spelling); otherwise it fails `cond2:SQL-executing builtin in dynamic form`.
  - *(r8, S11-M6-01)* No `%I` placeholder (positional or not) has `(` as its next token. Such a literal builds the name of a called routine from an argument, which the static grammar cannot bound, so it fails `cond2:identifier-constructed call in dynamic form`. No migration 001–009 has this shape.
  - *(r9, S12-M6-01)* The `%I` placeholder is marked in the lexed literal **without** surrounding whitespace, so adjacent identifier characters stay part of one token. Any identifier or quoted identifier that contains the marker, at the start, the end, in the middle or after a schema qualifier, and whose next token (after comments) is `(`, fails `cond2:identifier-constructed call in dynamic form`. r8 padded the marker, so `%I_xml(…)` read as a placeholder followed by an uncalled identifier, and the literal passed even though the argument `'query_to'` makes the call `query_to_xml(…)`. Where a marker sits next to identifier characters that are not called, for example `dpt.%I_v`, nothing is reported. No migration 001–009 has a marked identifier in call position.

**Other executing calls.** `format(…)` outside F1 is an expression (F2). Its text can reach the server only through `EXECUTE`, which F1 limits. A call to a SQL-executing builtin (`query_to_xml*`, `cursor_to_xml*`, `dblink*`, `lo_import`, `lo_export`, `pg_read_file`, `pg_read_binary_file`) fails anywhere. *(r7, S10-M6-01)* This holds whether the name is unquoted or a quoted identifier (compared case-insensitively, which rejects conservatively). *(r8)* It also holds for a `U&` spelling, after decoding, and inside an F1 literal.

*(r6, replaces r5's "Residual, stated")* **Pinned `%s` sites.** A `%s` argument is inserted without quoting, so the static grammar must bound it. r5 claimed that measured conditions 1 and 3 cover it. That claim was false: a generated `GRANT USAGE ON SCHEMA dpt_guard TO` an unrelated role changes no S005/S006 ACL and no privilege of G or L. r6 therefore admits a `%s` site only if it is one of the four sites below. Each is pinned by the SHA-256 of the canonical token list of its whole top-level statement (which freezes every assignment of the argument variables), of the literal and of the argument tokens, and by its placeholder count. Any other site fails `cond2:unpinned %s site`. A pin with no matching site is stale and fails. A change to a pinned statement needs a new revision of this amendment.

| Pin | Site | Placeholders | Argument and closed value domain |
|---|---|---|---|
| P-1 | 005 statement 19 (`materialize_scalar`) | 1 | `typ`, set only by `CASE col WHEN … THEN` one of `'smallint'`, `'numeric(8,3)'`, `'uuid'` `ELSE 'text' END`: four type names |
| P-2 | 005 statement 20 (selection count) | 1 | `expected`, set only by a `CASE` giving `' AND role='\|\|quote_literal(…)`, `' AND category='\|\|quote_literal(…)` or `''`: two fixed predicate shapes with a `quote_literal`-escaped value |
| P-3 | 006 statement 7 (`d_targets` trigger) | 1 | `cols`, set only by `string_agg(quote_literal(a.attname),',')` over `pg_attribute`: a list of `quote_literal`-escaped trigger arguments |
| P-4 | 006 statement 17 (foreign-key index) | 2 | `f.conrelid::regclass` (regclass output, identifier-quoted by PostgreSQL) and `cols`, set only by `string_agg(quote_ident(a.attname),',' ORDER BY k.ord)`: identifiers only |

The four statement, literal and argument hashes are kept with the classifier in the private evidence (`m6px-r6-grammar`). They are reproduced by the classifier from the custody bytes of §3.2, not copied from this text.

*Author-run check (`m6px-r5-grammar`, non-effective; superseded for F1 and `%s` by `m6px-r6-grammar`).* The prototype classifier classified every statement of 001–009 with no unclassified item.
- **Classes observed:** `ALTER POLICY`, `ALTER TABLE`, `CREATE CONSTRAINT TRIGGER`, `CREATE DOMAIN`, `CREATE FUNCTION`, `CREATE OR REPLACE FUNCTION`, `CREATE INDEX`, `CREATE UNIQUE INDEX`, `CREATE POLICY`, `CREATE ROLE`, `CREATE SCHEMA`, `CREATE TABLE`, `CREATE TRIGGER`, `CREATE VIEW`, `DO`, `GRANT`, `INSERT INTO`, `REVOKE`.
- **F1 sites:** 5 in 005, 10 in 006, 1 in 007 and 1 in 008, of the classes `SELECT`, `UPDATE`, `CREATE TRIGGER`, `CREATE CONSTRAINT TRIGGER`, `CREATE INDEX` and `ALTER TABLE … ADD`. There is one F2 site, in 006.
- **`GRANT` naming `dpt_guard`:** 0 in 001–006, 10 in 007 (after the prefixes), 2 in 009.
- **Fixtures:** all of NC-M6PX-15 to 17b gave their named primary diagnostic. The quoted mixed-case control passed.

*(r6) Author-run check `m6px-r6-grammar` (non-effective).* Every statement of 001–009 is classified, and every F1 call is complete. The `%s` sites found are exactly P-1 to P-4, five placeholders, and no pin is stale. All 27 fixtures of NC-M6PX-15 to 17c give exactly their named diagnostic sets. A copy of the migrations with one type constant of P-1 changed fails, with `cond2:unpinned %s site` and a stale-pin failure. *(r7 correction: "27 fixtures" was 26 fixtures plus that one pin-mutation control.)*

*(r7) Author-run check `m6px-r7-grammar` (non-effective).* Every statement of 001–009 is classified, including every body statement; per-file statement counts now include body statements (001: 34, 002: 24, 003: 46, 004: 118, 005: 242, 006: 172, 007: 464, 008: 32, 009: 7). The F1 sites, the `%s` sites (exactly P-1 to P-4, five placeholders, none stale) and the `GRANT` naming `dpt_guard` counts (0 in 001–006, 10 in 007, 2 in 009) are unchanged. 39 of 39 fixtures (NC-M6PX-15 to 17d) give exactly their diagnostic sets. The pin-mutation control, now built into the classifier, fails with exactly `cond2:unpinned %s site` at 005 statement 19 and one stale pin. RED: the unchanged r6 classifier misses all 11 new negative fixtures of NC-M6PX-17d (for example it reports nothing for a nested direct `GRANT` naming `dpt_guard` or for a quoted `query_to_xml`), and passes the two clean ones.

*(r8) Author-run check `m6px-r8-grammar` (non-effective).* 58 of 58 fixtures (NC-M6PX-15 to 17e) give exactly their diagnostic sets, and the pin-mutation control holds. For the real migrations, the classes, the dynamic sites, the `%s` pins, the pin control and the results of all 39 r7 fixtures are byte-equal to `m6px-r7-grammar`. The per-file statement counts are unchanged. RED: the unchanged r7 classifier misses all 16 new negative fixtures (15 give no diagnostic; NC17aq gives only the generic `cond2:unclassified dynamic SQL`) and passes the three clean ones.

*(r9) Author-run check `m6px-r9-grammar` (non-effective).* 73 of 73 fixtures (NC-M6PX-15 to 17f) give exactly their diagnostic sets, and the pin-mutation control holds. For the real migrations, the per-file findings, statement classes, statement counts, dynamic sites and `%s` pins are equal to `m6px-r8-grammar`, and so are the results of all 58 r8 fixtures. RED: the unchanged r8 classifier gets 10 of the 15 new fixtures wrong: (ba) to (bd), (bf), (bg), (bi), (bj) and (bl) give no diagnostic, and (be) gives `cond2:GRANT naming dpt_guard` instead of `cond2:lex`. It already catches (bh) and (bk), and it passes the three clean ones.

The implementation of this classifier, once the amendment is effective, is a test-only change on the IMP-APP-01 branch.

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
- *(r5)* Disposable measurement `m6px-r5` (author-run, 2026-12-20, same pinned image, `--network none`, fail-closed runner per AC-M6PX-12). It applied all nine migrations after custody (§3.2, plus the 009 blob of the implementation checkpoint `6bf55a6`): 009 in the run database, and 001–008 in a scratch database of the same cluster, with G and L held fixed at cluster level as U03-T11 prescribes. It measured three roles: a membership-free probe; G, created by 009; and a synthetic NOLOGIN stand-in for L with the single edge of condition 3 (d). Every assertion held:
  - S005 and S006 identity hashes as above, for all three roles; every member with the default ACL; reachable M6 empty.
  - M5 0 on 48 persistent user relations; reachable M7 0 (raw security-definer EXECUTE 17 at 005, 23 at 006).
  - Schema USAGE only `information_schema`, `pg_catalog` and `public`; `TEMPORARY` and `CONNECT` true.
  - M2 edges exactly as condition 3 (d); no SET path for any role; USAGE path {G} for L only.
  - System access equal for all three roles at 005 and 006: 189 lines, SHA-256 `e2db2f1f5f1788de05272afaf35bdf3c6ccea683cde29258a7315209b62c3424`, listed in [[Post_PR30_U03_Amendment_M6_Prefix_Exception_System_Access_Fixture]].
  - Dependents: 0 at 005; 196 at 006, all `pg_trigger`/`n`/`trigger`, none unresolved. Both trigger hashes reproduced exactly.
  - Raw set empty at 007 and 008 for all three roles; at 009 exactly `dpt_guard.principal_id()` for G and L, and empty for the probe.

  This is still not the U03-T11 measurement.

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

SHA-256 of the blob list in this order, each id followed by LF *(r5: stated convention; the r2–r4 value already used it, and `m6px-r5` failed closed until the runner used it)*: `25c6c000b904ece29a9acbf676caf3a4c68562a1d2ee2b35e89d104e3d7a72b2`. Git blob identities do not depend on the checkout's line endings.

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

Class **C**, its own branch `plan/p30-u03-m6-prefix-exception`, first created from `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`. It now includes the merge of `main` `6c60de3` (commit `b6408ef`). Publication: one docs-only Draft Planning Amendment PR **when the Owner authorizes it** (none is authorized now; `AGENT_CREDENTIAL_REQUIRED`). *(r7)* Published as Draft PR #45 under the one-time PUB-S10 exception (r6 records head `bca980a`; publication verified; the exception has expired). r7 continues on the same branch and PR (OD-M6PX-3); pushing r7 needs a fresh bounded authorization. *(r8)* r7 was published under PUB-S11 (records `007478e`; the exception has expired). r8 continues on the same branch and PR; pushing it needs a fresh bounded authorization (PUB-S12). *(r9)* r8 was published under PUB-S12 (records `69a610e`; the exception has expired). r9 continues on the same branch and PR; pushing it needs a fresh bounded authorization (PUB-S13). It is independent of the merged A1-core and of the W-R7 successor, and touches neither's files. Merge order relative to W-R7 is the Owner's choice; neither depends on the other.

## 7. Evidence references (public-safe)

- IMP-APP-01 S7, Scope C commit `17b5e33` (test-only): `service/tests/test_db_s6_t11_prefixes.py`, `test_S7_M6_prefix_exception_candidate_conditions` (PASS as non-effective evidence) and `test_M6_raw_execute_literal` (CONTRACT-OPEN skip, unchanged).
- Disposable run t11b on PostgreSQL 16.16: retained privately. Output SHA-256 `18eb3ea7bb610436654373723c06e5c6d9e8fcf79de865aa8964a7974dc46f28`.
- S6 split independent review, T11 / raw M6 section (held privately; SHA-256 `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c`).
- r2 static source verification (§3.1, §3.2): `git ls-tree` and source scans of migrations 001–008 at `6c60de3` and 009 on the implementation branch, 2026-12-16, author-run, read-only.
- Coverage gap recorded in r2: the r1 candidate check has no M6-PX-specific negative control. Its existing negative control (`test_negative_controls_detect_deviation`) covers the T11 comparator in general (M4 CREATE, M5, M11), not conditions 1–4. NC-M6PX-1..8 are specified here and are implemented only after this amendment is effective, as test-only changes on the IMP-APP-01 branch.
- r3 disposable measurement `m6px-r3` (author-run, PostgreSQL 16.16 pinned image, `--network none`, migrations 001–006 at custody §3.2, a membership-free NOLOGIN probe role standing in for G's `PUBLIC`-only state; removed afterwards): output held privately, SHA-256 `ec0d82dddc9193fefa7a7d76db8f88a5d22b7fcf56d24bcf8a10a29b9e1c5a10`. It is not the U03-T11 measurement and does not replace it.
- *(r4)* Disposable measurement `m6px-r4` (author-run, 2026-12-19, PostgreSQL 16.16 pinned image `ce811508…`, `--network none`, migrations 001–006, membership-free NOLOGIN probe role; container removed): outputs held privately, SHA-256 `6be87d4dda9e0fc4eee5155c486f0748b386a32925b88c1f578f65a813b2c0fa` (005) and `500cbeb68370730c425188cb2694cd7921da36959b8f38224858ba45220b3a93` (006). Non-effective evidence; not the U03-T11 measurement.
- *(r5)* Disposable measurement `m6px-r5` (author-run, 2026-12-20): launcher and outputs held privately. Measurement output SHA-256 `46c0f1bcd5382b1e0e31d04104e16fb780dc837d0d42d599f8a4fca9e7a7f2bf`, launcher SHA-256 `be0a4d8839411250890191e6ba7f5e29c133a672559dbbc56f972fe7ff79420a`. Three earlier attempts on the same day are kept, not overwritten:
  - one stopped at the custody blob-list hash, before the convention was applied;
  - one stopped when `CREATE DATABASE` ran inside a transaction;
  - one passed but recorded system relations without their schema, and was superseded for the fixture only.
- *(r5)* Grammar check `m6px-r5-grammar` (author-run): output SHA-256 `aba571ffb37ca9b086bcd64bdefa5d74ea5dbd7b62b54b28a42704f50cff712f`, classifier SHA-256 `95ec44f63f9ac2bd2bb588a5e7f5baec333a6ffea0fb97e0d435718539c48136`.
- *(r6)* Measurement `m6px-r6` (author-run, 2026-12-20, same image and isolation): output SHA-256 `47259d2dfb078fc814facbb797e985945de72f2f7a67c74919d58b436a664f39`, launcher SHA-256 `2b4ad13f5470ce9cbad2f7ceacc197be01eb3a97d19590b5647b7076519b83de`. All assertions held. The system-access lists of the probe, G and L at 005 and 006 equal the fixture's 189 lines.
- *(r6)* Grammar check `m6px-r6-grammar`: output SHA-256 `b8dd9c2c360ffefceff1ab72200878ba47a0767431182cb02433baabe90f971f`, classifier SHA-256 `ceb04287fac8cf8dad2293495fa3fcb5857687da78e4381b0959f02070db2230`, pin-mutation output SHA-256 `35c7e446a9593580359842aae3cda379acba9b5848e710aee2ace0d489457122`.
- *(r6)* Negative-control run `m6px-r6-nc` (author-run, disposable, one scratch cluster per control; each control injected into the unchanged r6 launcher): NC-M6PX-1 to 6, 8, 9 (and the column-only 9b), 10 to 14 (13 (a) and (b)), 18 to 20b and the new NC-M6PX-21. 19 of 20 failed with every expected diagnostic. NC-M6PX-2 did not count: its first wrapper dropped `dpt_guard.can_use_asset(uuid,text)`, which 007 grants on, so the run stopped at an apply error. That is fail-closed, but it is the wrong diagnostic under AC-M6PX-11. The corrected wrapper drops `dpt_guard.invalidate_assets()` with its three triggers. Its rerun `m6px-r6-nc-b` failed with `cond1:006` and `cond3:006 dependent count`, as expected. Results SHA-256 `88ad4aa21774c17fb8706c6c5fac9e5a2981042651da3819e3f7f23839816ccf` (first run, wrapper `bfb59dc2…103b`) and `f484b5d28f27c010889c2d6f8ad01ca4dddb242b1ab6927ce0ab09980b083e61` (NC-M6PX-2 rerun, wrapper `9b6af334…cb23`). NC-M6PX-7 (report-level suppression) needs the T11 report and was not run. No container was left.
- *(r7)* Grammar check `m6px-r7-grammar` (author-run, 2026-12-20, non-effective):
  - output SHA-256 `39a4855d2ef72ebc49ca0ca68fd1083a0f6586f9b967c6467d50c25ddbfdb1aa`; classifier SHA-256 `d2167e1e5a79eec3cd4b4c238d7540e7868507d96a6ceab89846056e372d7dee`;
  - all 39 fixtures (NC-M6PX-15 to 17d) give exactly their named diagnostic sets;
  - the pin-mutation control holds;
  - every body statement of 001–009 is classified (counts in §2.5).
- *(r7)* RED for S10-M6-01: the unchanged r6 classifier misses all 11 new NC-M6PX-17d negatives. Output SHA-256 `b379d10ae9eea8e5b45ca02c522735aef390520e3b080a94912d012b047bcb8b`; RED launcher SHA-256 `a8660876450a300ac5b52e2bfa8ef2b2358adb6c3fce293fa34d2ddfe20ada02`.
- *(r7)* Measurement `m6px-r7` (author-run, 2026-12-20, PostgreSQL 16.16 pinned image `ce811508…`, `--network none`, disposable, container removed):
  - output SHA-256 `f3c4107b29b72c6067bf555c11e51e3c12249a9ac4c3ca122feaea63633b0be3`; launcher SHA-256 `5a82453fde93e066096360db41ba7a3961818c2a36f9fa25e7a08ca210b95171`;
  - status `PASS (M6-PX)`, with conditions 1 to 5 in one run: raw empty at 001–004, 007 and 008; exactly `dpt_guard.principal_id()` at 009;
  - S005 and S006 hashes as in §3; trigger identity `9d1f62fc…`; tuple `b219ad8d…`; dependency hash `f639b737…`;
  - the system-access lists of the probe, G and L at 005 and 006 equal the fixture's 189 lines (`e2db2f1f…`), now including the column-only INSERT, UPDATE and REFERENCES classes;
  - 48 persistent user relations, with no M5 privilege.
- *(r7)* RED for S10-M6-02: the unchanged r6 measurement with NC-M6PX-22 and 22b injected **passes** (rc 0, `ok` true), which shows the gap. Output SHA-256 `1a8e607e5cdb58fe365cf3bee2ca55665b4b1670c6d85f788f9099fc9bdf5339`.
- *(r7)* Negative-control run `m6px-r7-nc` (author-run, disposable, one scratch cluster per control, each injected into the unchanged r7 measurement):
  - **23 controls**: NC-M6PX-1 to 14 (9b, 13a, 13b), 18 to 20b, 21, 22 and 22b. The scanner fixtures are counted under the grammar check;
  - result SHA-256 `376bb57d49bf9ed81e8a6a3d871ddbc80dc467e437cf898f929532427fe0ea14`; runner v1 SHA-256 `5ee8aae9e010ced575f12923353c90977d69bafecc8fb2218b548cc1d37b9f2b`;
  - 22 of 23 failed with every expected diagnostic and no forbidden one, including NC-M6PX-7 (raw report suppressed, now executed) and NC-M6PX-8 (custody lapse with the literal-M6 fallback diagnostics).
  - **NC-M6PX-14 did not count in that run.** The measurement did fail with `cond3:006:dpt_catalogue_reader M5 table privilege nc14 source direct`, but the runner's expected literal named `public.nc14`. `regclass` text leaves out the schema of a relation visible on the search path.
  - Runner v2 (SHA-256 `1618e2dfb9259aad3d506c44ba1d4659f7b1124a85f3593f05bdf310dafafe03`) corrects only that literal and adds the L consequence (`source member:dpt_catalogue_reader`). NC-M6PX-14 rerun `m6px-r7-nc-v2`: passed. Result SHA-256 `7f39ed2f84b1058dc3b004f01a210b3590f01968cc22d6b9d285688c611a1bb3`.
  - **Total: 23 of 23**, with the v1 failure of NC-M6PX-14 kept.
  - **Limitation:** relation names in M5 diagnostics are search-path-dependent `regclass` text. The search path is fixed within a run. A successor may schema-qualify them.
- *(r8)* Grammar check `m6px-r8-grammar` (author-run, 2026-12-20, non-effective):
  - output SHA-256 `2d5e3895ee14b9939b636207c1e91431c2126f24641608de0ce4af827f4a9591`; classifier SHA-256 `8cdf0e42ed15ce083d8323012b62ae372939bc38e93b9cda4ad4c861b004e71d`;
  - all 58 fixtures (NC-M6PX-15 to 17e) give exactly their named diagnostic sets, and the pin-mutation control holds;
  - for 001–009 the classes, dynamic sites, `%s` pins, pin control, per-file counts and the 39 r7 fixture results are byte-equal to `m6px-r7-grammar`.
- *(r8)* RED for S11-M6-01: the unchanged r7 classifier on the 19 NC-M6PX-17e fixtures misses all 16 negatives (15 give no diagnostic; NC17aq gives only `cond2:unclassified dynamic SQL`) and passes the 3 clean ones. Output SHA-256 `fb02ed72478181d7ce6f92e924896fddbad9c9b1a3c6b31d9843140b20343cf5`; RED launcher SHA-256 `eaf96ed25c210ad00c9f4a81a484da37a2a51cf6335e900e435242207085237f`.
- *(r8)* Measurement `m6px-r8` (author-run, 2026-12-20, PostgreSQL 16.16 pinned image `ce811508…`, `--network none`, disposable, container removed):
  - output SHA-256 `cd88c4274a1be7f3fc92aee80d817bbbfd6adfecdd2bb462e84a523d059414e5`; launcher SHA-256 `b77446b5b37daa693c845223ed2206602e58fecde4baa6d306bea582ebaed6be`;
  - status `PASS (M6-PX)` with conditions 1 to 5 in one run; custody of 001–009 verified on the loaded bytes; raw sets empty at 001–004 in the same run; S005 raw identities `4852c009…` and S006 `db38f767…` for all three roles; trigger identity `9d1f62fc…`, trigger tuple `b219ad8d…` and dependency `f639b737…` at 006; system access of 189 lines equal to the fixture (`e2db2f1f…`); M5 privileged and column-only sets empty over the 48 persistent user relations at 005 and 006; 0 failures, 0 custody failures, no container left.
- *(r8)* RED for S11-M6-02: NC-M6PX-8b, 8c, 11b and 6 injected into the unchanged r7 measurement: 0 of 4 count. r7 never reports `literal-M6:009`, and it has no class-named dependent diagnostic. Result SHA-256 `23d0de0774a2df700cdf7a8e0789356a5d828fb1ff18d6303197f800a488ea62`.
- *(r8)* Negative-control run `m6px-r8-nc` (author-run, disposable, one scratch cluster per control, each injected into the unchanged r8 measurement):
  - **26 controls**: NC-M6PX-1 to 14 (8b, 8c, 9b, 11b, 13a, 13b), 18 to 20b, 21, 22 and 22b. The scanner fixtures are counted under the grammar check;
  - result SHA-256 `29b1bd024199dc0a4862af1538fa09970dd45480ab50b996917a12d8b8824226`; runner SHA-256 `a324d08e2507c1fea6bde9ef8bfa7ae7098ea51367e5758a1bbf4079badca1fb`;
  - **26 of 26 controls count** in one run (rc 0): each reports every diagnostic §2.4 names, and none of its forbidden diagnostics; no apply-error stop; no scratch container left. There was no failed attempt.
- *(r9)* Grammar check `m6px-r9-grammar` (author-run, 2026-12-21, non-effective; migrations at the last commit that touched them, `ed35f19`):
  - output SHA-256 `b7cd2c02742712902788f9a09b535db5ca8fe54fc4cc7b9f5e6b6e65b32b8541`; classifier SHA-256 `1fd0c273d8e5afe245e1152e995b035f06786f63aa9c77e938127d81596acb9e`;
  - 73 of 73 fixtures (NC-M6PX-15 to 17f) give exactly their named diagnostic sets; the pin-mutation control holds;
  - for 001–009 the per-file findings, classes, counts, dynamic sites and `%s` pins, and the 58 r8 fixture results, are equal to `m6px-r8-grammar`.
- *(r9)* RED for S12-M6-01: the unchanged r8 classifier on the 15 NC-M6PX-17f fixtures gets 10 wrong (see §2.5); it already catches (bh) and (bk) and passes the 3 clean ones. Output SHA-256 `6524bfc8be807219d7b3ca932494b1e2f9aff3edf785cec69ee80c04457ebb91`; RED launcher SHA-256 `f645974f3db54d49068cfbac8a2516f38b906a18f579785625d1a02b4f97be7c`.
- *(r9)* Measurement `m6px-r9-measure` (author-run, 2026-12-21, with the unchanged r8 runner SHA-256 `b77446b5…aebed6be`; PostgreSQL 16.16 pinned image `ce811508…`, `--network none`, disposable): output SHA-256 `d21babdc184151b0ff7b109de02aea6a6b1edfaea9b21898dcc052244c82782f`. Status `PASS (M6-PX)`, 0 failures, 0 custody failures, no container left. The output equals `m6px-r8` in every field except the disposable server's `system_identifier`. This is a regression check: r9 does not change the measurement.
- *(r9)* Negative-control run `m6px-r9-nc` (author-run, 2026-12-21, unchanged r8 runner SHA-256 `a324d08e…badca1fb`): **26 of 26 controls count** (rc 0); result SHA-256 `29b1bd024199dc0a4862af1538fa09970dd45480ab50b996917a12d8b8824226`, byte-equal to `m6px-r8-nc` and to the result that the S12 reviewer's own run reproduced. The anonymous volumes of the disposable containers were removed after the run, by their exact identities.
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

## 10. Review dispositions (r4, S10 delta review)

Review of r4 at `224cd18` (records), document at `b8e8f2b`. The reviewer was author-commissioned and non-author (OpenAI Codex); the review was read-only and bundle-based. That reviewer verified no file, hash or run, so this is **not** independent closure and not gate approval. Verdict: **REJECT** pending R4-01 to R4-03 and replacement of the fail-open retained evidence.

| Finding | Severity | Disposition in r5 |
|---|---|---|
| R4-01 M2 rule unsatisfiable for G and L ("no role granted to others" contradicts L → G) | HIGH | Accepted. Condition 3 (d) and AC-M6PX-4 bind the exact `pg_auth_members` edges of contract r7 §7.6 M2 (G member of nothing; L only in G with INHERIT TRUE, SET FALSE, ADMIN FALSE; the one inverse edge named). `m6px-r5` measured G and L under it |
| R4-02 retained r4 measurement fail-open; custody not actually checked | HIGH | Accepted. New fail-closed runner (AC-M6PX-12) with blob-id custody, loaded-byte hashes, ledger comparison and hard assertions. The r4 statements that custody "passed" are corrected: r4's run did not check custody. `m6px-r5` replaces it as evidence, and the r4 outputs stay as historical records only |
| R4-03 grammar not bounded; AC-3 contradicts it | HIGH | Accepted. §2.5 defines the grammar and AC-M6PX-3 requires full classification with fail-closed behaviour. NC-M6PX-17 diagnostics follow the grammar, and NC-M6PX-17b is added. The prototype ran over 001–009 and the fixtures (author-run) |
| R4-04 system access reduced to counts | MEDIUM | Accepted. Exact sorted line-set fixture with hash (the companion fixture note); comparison by line set |
| R4-05 `ORDER BY 1::text`; documented hashes never built by the r4 launcher | MEDIUM | Accepted. Explicit order columns. The canonical lists are built and hashed by the runner, and the S005, S006 and trigger hashes were reproduced by comparison in `m6px-r5`. Hash conventions are stated (routine, trigger and fixture lists: LF-joined, no trailing LF; custody list: each id followed by LF) |

Raw M6 stays **CONTRACT-OPEN** until an independent review of r5 and the Owner's ordinary Human merge. T46 stays **BLOCKED**, C-PUBLIC-H **BLOCKED** and C-PROV open. Migrations 001–008 are not changed.

## 11. Owner decision matrix (r5; r6 updates OD-M6PX-1)

| Decision | Options | Author recommendation | Consequence if not taken |
|---|---|---|---|
| OD-M6PX-1: independent review of r6 *(r6: was r5)* | (a) a fresh independent reviewer (not the author, not an author-commissioned model) at the exact r6 commit, with the private `m6px-r5` and `m6px-r6` evidence made available; (b) no review | (a). Scope: the r4→r6 delta (§0 r5 and r6 rows, condition 3 (b)/(d), §2.5 with the `%s` pins, AC-3/4/11/12, NC-2/17/17b/17c/21, §3 r5 bullet, §3.2 convention, the fixture note) | r5 cannot take effect; raw M6 stays CONTRACT-OPEN and U03-T11 keeps the explicit skip |
| OD-M6PX-2: planning merge, after the review | (a) ordinary Human merge of the docs-only Draft Planning Amendment PR; (b) reject the exception and authorize a migration-history change under its own plan | (a) if the review finds every condition enforceable as written (R4-01 and R4-03 were the reasons it could not be decided at r4); otherwise (b) | as OD-M6PX-1 |
| OD-M6PX-3: publication | (a) an authorized agent identity or a fresh bounded exception, to push this branch and open one Draft Planning Amendment PR; (b) keep local | (a). The S10 consolidated publication packet carries the exact SHAs | the review must use a bundle, not a PR diff |

None of these decisions is taken here. Recommended order: OD-M6PX-3 (or a bundle), then OD-M6PX-1, then OD-M6PX-2.

**Owner directions of 2026-12-20 (r7; recorded).**
- **OD-M6PX-1.** The S10 consolidated independent technical review of r6 is recorded as completed, with its limitations: it reviewed r6 at `25fe844` with records `bca980a` and confirmed findings from normative text and retained scripts. Its verdict was ACCEPT-WITH-CHANGES before the planning merge. A successor independent review of r7 at its exact SHA is required.
- **OD-M6PX-2.** Proceed toward (a), the ordinary Human merge of the docs-only planning amendment, **conditional** on the corrections of S10-M6-01 to S10-M6-03 (this revision) being accepted by that successor review. (b), a migration-history rewrite, is not pursued. Migrations 001–008 stay immutable.
- **OD-M6PX-3.** The publication of PR #45 (Draft, r6 records `bca980a`, under PUB-S10) is recorded as verified. r7 continues on PR #45; no duplicate PR.

Raw M6 stays **CONTRACT-OPEN** until the amendment is effective; U03-T11 keeps its explicit skip.

## 12. Review dispositions (r5, S10 round-2 delta review)

Review of r5 at `8f41dd2`. The reviewer was author-commissioned and non-author (OpenAI Codex), read-only and bundle-based, and verified no file, hash or run. This is **not** independent closure. Verdict: **REJECT**. On the r4 findings it judged R4-01 and R4-05 closed, R4-02 and R4-04 partially closed and R4-03 not closed. The new findings below carry the remaining parts.

| Finding | Severity | Disposition in r6 |
|---|---|---|
| R2-01 `%s` unbounded; the measurement claim false | HIGH | Accepted. The claim is withdrawn. The `%s` sites are pinned (P-1 to P-4) with closed value domains and statement, literal and argument hashes; any other site fails (§2.5, AC-M6PX-3, NC-M6PX-17c (l) to (o), (r)). The placeholder count is stated as five at four sites |
| R2-02 F1 does not consume the whole `EXECUTE` expression | HIGH | Accepted. A balanced `format(…)` must end at `;`, `INTO`, `USING` or the end of the body (§2.5). The exact trailing-concatenation fixture is NC-M6PX-17c (k) |
| R2-03 system access compared with the run's own probe | MEDIUM | Accepted. The runner compares each role with the fixture line set and asserts its 189 lines and fixed hash (AC-M6PX-12). NC-M6PX-21 is a change equal for every role, which r5's oracle would have passed |
| R2-04 fixtures pass when the primary code merely appears | LOW | Accepted. Exact diagnostic sets (AC-M6PX-3, AC-M6PX-11). NC-M6PX-17b (a) and (f) corrected to their full sets |

The relaxation is unchanged: only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005 and 006. Raw M6 stays **CONTRACT-OPEN** until an independent review and the Owner's ordinary Human merge. T46 stays **BLOCKED**, C-PUBLIC-H **BLOCKED** and C-PROV open. Migrations 001–008 are not changed. r6 is not re-reviewed in this session.

## 13. Review dispositions (r6, S10 consolidated independent technical review)

The review of r6 at `25fe844` (records `bca980a`) was Owner-commissioned: a fresh, isolated, non-author Codex AI review. It is held privately; 55,524 bytes, SHA-256 `28dc24b66b97bf48a5ce2020c55226540322ada453d373e7f32e2b61360a7c2e`. Verdict: **ACCEPT-WITH-CHANGES before planning merge**. Raw M6 stays CONTRACT-OPEN and the exception is not effective.

The reviewer ran no fresh disposable PostgreSQL; it reconciled the retained values and confirmed them exactly. It judged R4-01, R4-05 and the Round-2 F1 corrections resolved, M6-3 effectivity closed in design, and R4-02, R4-03 and R4-04 partial, carried by the findings below.

| Finding | Severity | Disposition in r7 (author claim; not independently verified) |
|---|---|---|
| S10-M6-01: nested body statements not classified (direct `GRANT`, quoted SQL-executing builtins) | HIGH | Accepted. §2.5 adds body statements: every body statement is classified after its control prefixes are removed, or is rejected. Nested direct `GRANT` uses the same shape check as top-level statements, nested `CREATE ROLE` has a bounded option set, and quoted builtin identifiers are recognized (AC-M6PX-3). NC-M6PX-17d (u) to (ag). RED on r6 (11 of 11 missed); GREEN on r7 (39 of 39) (§7) |
| S10-M6-02: column-only INSERT, UPDATE and REFERENCES on system relations escaped the fixture | HIGH | Accepted. The system-access line set covers all effective column privilege types, as `+colINSERT`, `+colUPDATE` and `+colREFERENCES` for column-only grants (AC-M6PX-4 and 12; fixture note r7). The fixture's 189 lines are unchanged. NC-M6PX-22 and 22b: RED on r6 (passes), GREEN on r7 (both rejected) (§7) |
| S10-M6-03: incomplete control diagnostics | MEDIUM | Accepted:<br>• NC-M6PX-7 is executed at comparator level;<br>• NC-M6PX-8 requires the literal-M6 fallback (AC-M6PX-8);<br>• NC-M6PX-9 and 9b separate table and column-only M5;<br>• NC-M6PX-12, 13 and 14 report the privilege source;<br>• NC-M6PX-18 to 20b require the secondary `provisional 005/006 not promoted` (AC-M6PX-10), and NC-M6PX-20 and 20b name the routine and forbid the opposite diagnostic;<br>• raw is asserted at 001–004 in the same run (AC-M6PX-7);<br>• each control has a forbidden list (AC-M6PX-11).<br>Full run: 23 of 23 (§7) |

**Owner directions of 2026-12-20 (recorded in §11):**
- OD-M6PX-1: the completed review is recorded with its limitations, and a successor review is required.
- OD-M6PX-2: proceed toward (a), the normal Human merge of the bounded planning exception, on condition that these corrections are verified.
- OD-M6PX-3: the verified PUB-S10 publication of Draft PR #45 is recorded, and r7 continues there.

**Unchanged:**
- The relaxation: only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005 and 006.
- Migrations 001–008.
- Raw M6 is **CONTRACT-OPEN** until an independent review of r7 and the Owner's ordinary Human merge.
- T46 and C-PUBLIC-H stay **BLOCKED**; C-PROV stays open.

r7 has not been independently reviewed.

## 14. Review dispositions (r7, S11 consolidated independent delta review)

The review of r7 at `029fad1` (records `007478e`) was Owner-commissioned: a continuing non-author parent with three fresh isolated non-author Codex AI child reviews. It is held privately; 51,949 bytes, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2`. Verdict: **ACCEPT-WITH-CHANGES**; #45 stays Draft for bounded corrections. Raw M6 stays CONTRACT-OPEN and the exception is not effective.

The reviewer re-ran the r7 classifier in memory over the exact migrations (39 of 39 fixtures and the pin control, output equal to the retained one). It verified S10-M6-02 in source and retained evidence and reconciled the 23 distinct measured controls (24 executions, NC-M6PX-14 twice). It ran no fresh disposable PostgreSQL.

| Finding | Severity | Disposition in r8 (author claim; not independently verified) |
|---|---|---|
| S11-M6-01: `U&` Unicode-escaped identifiers and SQL-executing builtins inside F1 literals were not detected (any-quoting and fails-anywhere contract) | HIGH | Accepted. §2.5 decodes `U&"…"` and `U&'…'` (optional `UESCAPE`) before every comparison and fails closed on an undecodable form; an F1 literal is checked for SQL-executing builtins in any spelling; a `%I` placeholder followed by `(` fails (AC-M6PX-3). NC-M6PX-17e (ah) to (az). RED on r7 (16 of 16 missed); GREEN on r8 (58 of 58) (§7) |
| S11-M6-02: the literal fallback excluded the 009 final predicate; the NC11 SQL-standard-body variant was unexecuted and the planned control count was ambiguous | MEDIUM | Accepted. AC-M6PX-8 evaluates the literal final predicate at 009 under a custody lapse; NC-M6PX-8b and 8c reach it. NC-M6PX-11b is a separate control with a class-named secondary diagnostic, NC-M6PX-6 names the dependent's class, and NC-M6PX-11 forbids it. The measured inventory is exactly 26 distinct controls (AC-M6PX-11). The 26-control run counts 26 of 26 (§7) |

**Owner directions (unchanged; §11):**
- OD-M6PX-1: a successor independent review of r8 at its exact SHA is required.
- OD-M6PX-2: proceed toward (a), the normal Human merge of the bounded planning exception, on condition that the corrections are verified; no migration-history rewrite.
- OD-M6PX-3: the PUB-S11 publication of Draft PR #45 (`007478e`) is recorded; r8 continues there.

**Unchanged:**
- The relaxation: only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005 and 006.
- Migrations 001–008.
- Raw M6 is **CONTRACT-OPEN** until an independent review of r8 and the Owner's ordinary Human merge.
- T46 and C-PUBLIC-H stay **BLOCKED**; C-PROV stays open.

*(r9 note)* S11-M6-01 is now PARTIAL, and S11-M6-02 is RESOLVED, according to the S12 review (§15). Neither is reopened.

## 15. Review dispositions (r8, S12 consolidated independent runtime verification and delta review)

The review of r8 at `3eb3f46` (records `69a610e`) was Owner-commissioned and independent of the author. It is held privately; 49,895 bytes, SHA-256 `8d58ec55280d8cf564c18944ba7f1a07a509ee8240deccc0108b6c11209d55c7`. Verdict on M6-PX r8: **ACCEPT-WITH-CHANGES**; #45 stays Draft for two bounded grammar corrections. Raw M6 stays CONTRACT-OPEN and the exception is not effective.

The reviewer re-ran the r8 classifier in memory (58 of 58 and the pin control) and the exact r7 classifier (42 of 58: the 39 original fixtures and the 3 clean ones). It replayed all 26 retained measured outputs and ran the launcher itself: 26 of 26, result SHA-256 `29b1bd…4226`.

| Finding | Severity | Disposition in r9 (author claim; not independently verified) |
|---|---|---|
| S11-M6-02 (literal 009 fallback, NC-M6PX-11b, control inventory) | — | **RESOLVED** by the S12 review with independent grammar and PostgreSQL evidence. Not reopened; the r9 negative-control run reproduces the same result byte for byte |
| S11-M6-01 (`U&` and F1 builtins) | — | The S12 review found it **PARTIAL**: the 16 r8 negatives are corrected, and the two remaining bypasses are recorded as S12-M6-01 |
| S12-M6-01 (1): the `UESCAPE` look-ahead skips a comment to the first `*/`, unlike the nesting main lexer, so a nested comment before `UESCAPE` hides a custom escape character (no findings for `dpt_guard` in a top-level `GRANT`, or for `query_to_xml` directly and in F1) | HIGH | Accepted. §2.5 **Comments**: one depth-aware comment scanner is shared by the main lexer and the `UESCAPE` look-ahead, and an unterminated nested comment fails `cond2:lex` (AC-M6PX-3). NC-M6PX-17f (ba) to (bf), with (bn) and (bo) as clean controls. RED on r8 (all 6 wrong); GREEN on r9 (§7) |
| S12-M6-01 (2): the padded `%I` marker loses identifier adjacency, so `format('SELECT %I_xml(%L, …)', 'query_to', …)` gives no finding although it builds `query_to_xml(…)` | HIGH | Accepted, by refusing rather than reconstructing the name. §2.5 F1: the marker is unpadded, and any identifier or quoted identifier containing it in call position fails `cond2:identifier-constructed call in dynamic form` (AC-M6PX-3). NC-M6PX-17f (bg) to (bl), with (bm) as the clean control. RED on r8 (4 of 6 wrong; (bh) and (bk) were already caught); GREEN on r9 (§7) |

### 15.1 Readiness assessment (author, r9)

| Item | State |
|---|---|
| Condition-2 grammar (§2.5) | r9 corrects both S12-M6-01 bypasses; 73 of 73 fixtures; the real migrations are classified exactly as under r8. **Needs an independent review at r9's exact SHA**, which is OD-M6PX-1 |
| Measurement and measured controls (conditions 1, 3, 4 and 5; AC-M6PX-1, 2, 4 to 8, 10 to 12) | unchanged since r8; S11-M6-02 independently RESOLVED; r9 re-runs: measurement equal to r8 apart from `system_identifier`, and 26 of 26 controls byte-equal |
| Migrations 001–008, 009 and the receipts | unchanged (last commit touching migrations `ed35f19`; 009 blob `951babad…`); no new 009 semantics |
| Effectivity | **not effective**. Requires: an independent review of r9; then the Owner's ordinary Human merge of the planning amendment (OD-M6PX-2 (a)); then the test-only classifier and the T11/T46 effective rule on the IMP-APP-01 branch, with condition 5 in the same run before implementation acceptance |
| Raw M6 | **CONTRACT-OPEN** |

**Owner directions (unchanged; §11):**
- OD-M6PX-1: a successor independent review of r9 at its exact SHA is required.
- OD-M6PX-2: proceed toward (a), the normal Human merge of the bounded planning exception, on condition that the corrections are verified; no migration-history rewrite.
- OD-M6PX-3: the PUB-S12 publication of Draft PR #45 (`69a610e`) is recorded; r9 continues there.

**Unchanged:**
- The relaxation: only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005 and 006.
- Migrations 001–008.
- Raw M6 is **CONTRACT-OPEN** until an independent review of r9 and the Owner's ordinary Human merge.
- T46 and C-PUBLIC-H stay **BLOCKED**; C-PROV stays open.

r9 has not been independently reviewed.
