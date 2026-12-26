---
id: IMP-APP-01-S7-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, application, p30-u03, remediation, w-r7, t46, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S7: remaining W-R7 and implementation closure

PUBLIC_SAFE. This report covers the author's work. **Author verification is not independent closure.** The verdict stays **BLOCKED**. Everything in S7 is local: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

## 1. Authority and permissions

**Instruction:** the Owner's "IMP-APP-01 S7: Remaining W-R7 and Implementation Closure" (chat, 2026-12-15), mode TARGETED REMEDIATION.

| Kind | Items |
|---|---|
| Authorized | local Git, Obsidian, disposable test operations, private evidence retention (IMP-APP-01 only) |
| Not authorized | push, PR creation, merge, live database access, production mutation, self-certification |
| Owner selections | OD-W7-1 (a) "Operator superuser compare-and-set" and OD-W7-2 (i) "Preserve recovery order with separate sweep and final fence". Both authorize successor design and isolated disposable validation only |

## 2. Review binding and Scope A state

| Item | Value |
|---|---|
| Imported review | S6 split independent review, held privately, 29 541 bytes, SHA-256 `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c` (re-verified in S7) |
| Sanitized tracker | [[2026-12-15_IMP-APP-01_S6_Split_Independent_Review_Record]] |
| Intended filenames | recorded privately **before** any edit; erratum 1 (the T39 driver path) and erratum 2 (`test_oidc_proof.py`, §7) were each recorded before their edit |
| Remote `main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` (verified with `git ls-remote`) |
| Scope A, PR #41 | OPEN, Draft, head `d21dcb8809c99448b6864014f5799801d72f27e5`, `mergedAt` null (verified with `gh pr view`). **Not merged**, so the Scope A integration (instruction §9) stays **PENDING**. No Scope A file was changed in S7 |

## 3. Scopes and outcomes

| Scope | Branch (local) | Commits | Outcome |
|---|---|---|---|
| B: W-R7 successor | `plan/p30-u03-amendment-a1` | `26de43031445a7324e855320add3819daa852577` | A1 r4 PROPOSED, not effective; **W-R7 BLOCKED** (PB-1 to PB-3) |
| Raw M6 exception | `plan/p30-u03-m6-prefix-exception` (new, from `main` `31fe9ab`) | `6d1ac808b6445f29afdbd18f92bafba5c77dfc03` | M6-PX PROPOSED, docs-only, a separate route outside Scope A; no PR |
| C: implementation | `feat/p30-u03-disposable-principal` | `1e28c09` fix; `3089b9c`, `17b5e33`, `d558839` tests; `1cb9289` T46 fixture; then this records commit | C1 deadline fixed; T11, T15, T36 and T39 gaps addressed; T46 package prepared; final images green |

## 4. Scope B: W-R7 successor (A1 r4)

**What A1 r4 proposes** (`Post_PR30_U03_Amendment_A1_r4` (on `plan/p30-u03-amendment-a1`), blob SHA-256 `d35617684b1a98792478a8a9d4174c4106ffe0cc70e0ca285faa7d73039e08a7`, 35 861 bytes):
- **Guarded transactions.** Each role change, signal and the R8 (a) transition runs in one guarded transaction: `SHARE ROW EXCLUSIVE` on `pg_authid` and `pg_auth_members` first, at `READ COMMITTED`, with the checks as later statements, all under one epoch record. The epoch record holds:
  - the incarnation;
  - the role row `xmin` chain t_N → R5 → R8;
  - the verifier hash;
  - the membership and administrative-boundary digests;
  - the run.
- **R8 (a) as a compare-and-set,** with checks C-1 to C-10, including the accepted zero-backend condition.
- **Signal binding.** Signals are bound by `SET ROLE` to the LOGIN, which withdraws the fence role.
- **Two separate jobs.**
  - The **recovery sweep** uses a t_N-anchored startup set. New premise P9: the `rolcanlogin` view is read inside the startup transaction (`miscinit.c` 790, 797, 851; `postinit.c` 862, 916, 1241). It gives the pre-R5 sweep positive startup evidence.
  - The **final fence** keeps the A1 r3 t_V anchor.
- **Bounds and failure handling:** phase deadlines D_S and D_F; failure handling F-1 to F-5, including an explicit `NOLOGIN` after any failure; the recovery case table; and exact deltas to R1, R4, R5, R7, R8, the restart table, E18, R-l, R-r, R-s, U03-T45 and U03-T47 (62 rows).

**Disposable experiments** (run `wr7-exp2`, exit 0; script `f87f9071…6443`, log `788e88f0…3dca`):

| Experiment | Observed |
|---|---|
| E-a | The xmin chain holds, and an out-of-procedure toggle makes the compare-and-set refuse |
| E-b | While the lock is held, authentication still works (0.008 s); another subject's `ALTER ROLE` gets `55P03` |
| E-c | A regrant is visible through (`oid`, `xmin`); a transient extra membership is **not** visible |
| E-d | Under `SET ROLE` to the LOGIN, signalling another subject fails with `42501` |
| E-e | A session that ran `SET ROLE` to the LOGIN under a transient membership survives the revoke and is attributed to its own role |

**The earlier attempt `wr7-exp1`** failed on a script defect (a helper returned tuples). It is retained.

**W-R7 stays BLOCKED** on three properties:
- **PB-1:** uninterrupted authority between checks; a reverted transient change leaves no trace (E-c, E-e).
- **PB-2:** an authenticated primary endpoint, and restore and failover control (C-PROV).
- **PB-3:** other-subject availability across the upstream window between the signal check and `kill()`.

**Handoff:** `2026-12-15_DPT-PLAN-011_A1_r4_Review_Handoff` (on `plan/p30-u03-amendment-a1`).

## 5. Scope C1: request deadline (review finding C1, medium)

**Change** (`service/app.py`, commit `1e28c09`):
- One absolute monotonic cutoff is set when the deadline is set, as cutoff = D + drain.
- The cancel wait and the anomaly fallback wait only for the time left to that cutoff.
- The `finally` block fixes the drain cutoff once, as `min(cutoff, now + drain)`, and passes it to `_drain_callback`, which waits only for the time remaining.

**Preserved:** strict rejection at D, the ASGI handoff, session ownership of the callback, the disconnect bound closed in S6, generation-specific refusal and other-session isolation. Non-cooperative cancellation is **not** treated as cleanup: the child may still be alive at return. Issuance stays prevented, and the record stays `FAILED`.

**Regression** `service/tests/test_s7_deadline_cutoff.py`: D = 100 ms, drain = 300 ms, bound 0.55 s, and a stubborn child that ignores cancellation for 1.5 s.

| Run | Result | Log SHA-256 |
|---|---|---|
| `c1-red` (S6 code) | hung: on the old code a `TypeError` in `_drain_callback` left the stubborn task un-released; kept as aborted evidence; the test now releases its task in `finally` | `b730691d…9936` |
| `c1-red2` (S6 code) | **RED:** 2 FAIL, 1 ERROR; the no-disconnect path returned at 0.704 s and the anomaly path at 0.953 s, against 0.55 s | `9ce514a7…1c3f` |
| `c1-green` (fix) | **GREEN:** 4 OK; handler returns at 0.402 s with the child still alive; 0 issuance calls; record `FAILED`; failures 1, outstanding 0; cooperative control 0.101 s | `69ae7a2a…0050` |
| `c1-nodb-regress` (fix, mounted) | 217 run, OK, 1 skipped | `35f65560…b222` |

The intended tightening of `test_s6_callback_publication.py` was not made. The new module covers the bound.

## 6. Scope C2: T11, T15, T36, T39 (test-only)

| Item | Change | Evidence |
|---|---|---|
| **T11** (`test_db_s6_t11_prefixes.py`, `17b5e33`) | <ul><li>M3: every database, plus `pg_hba` restricting L.</li><li>M7: fixed search path and return binding.</li><li>M8: every type usable.</li><li>Dynamic M9, M10 and M13 controls.</li><li>The M6 prefix-exception conditions measured.</li></ul> | <ul><li>`t11a` FAILED. The M3 expectation for `template1` was written from memory; after reading `initdb.c` (REL_16_16, `4da5bfa1…0c75`) it was corrected to: only `template0` and `template1` CONNECT. Retained.</li><li>`t11b`: 10 run, OK, 1 skip (the raw-M6 CONTRACT-OPEN case).</li><li>In `s7bfinal`: 0 exact mismatches, 0 M3 cluster mismatches.</li><li>Dynamic controls: another role's large object refused (`42501`); own large object allowed; `pg_authid` refused (`42501`); another session's query text shows `<insufficient privilege>`; M13 without privilege refused (`42501`); with privilege and FORCE RLS, 0 rows.</li></ul> |
| **Raw M6** | The literal raw rule is kept as the acceptance baseline. The raw skip stays, with counts 005/G 24, 005/L 24, 006/G 30, 006/L 30, all with 0 reachable | Candidate conditions measured: identities (S005 24 routines, S006 30); 0 trigger dependents at 005 and 196 at 006; all revoked by 007. Routed to `Post_PR30_U03_Amendment_M6_Prefix_Exception` (on `plan/p30-u03-m6-prefix-exception`) (blob `faf6f291…83c7`, 11 206 bytes; validator 35 errors, all pre-existing; 0 secret candidates). Migrations 001–009 are unchanged |
| **T15** (`test_db_t15_sweep.py`, `3089b9c`) | <ul><li>Exact AT-04 paths, methods and `Allow`.</li><li>Fresh string `request_ref`.</li><li>Duplicate-key rejection and a closed object.</li><li>Required privacy headers and exact `Content-Length`.</li><li>No `Allow` outside 405.</li><li>AT-04 effectivity stated.</li><li>T36 cross-reference added.</li></ul> | <ul><li>`t15-controls`: 3 OK.</li><li>In `s7bfinal`: 53 classes, 281 tests, 222 responses, 139 error responses checked, 22 AT-04 405 responses, 139 distinct references, 0 violations, 0 hits, 15 documented exclusions, 1 skip (raw M6).</li></ul> |
| **T36** (`test_db_s5_restart.py`, `support/t36_child.py`, `3089b9c`) | A real child is paused separately at R2 (revocation dispatch), R3 (`broker.cancel`) and R4 (`broker.discard`) while a statement is held. Then: SIGKILL, an operator T2 sweep, restart, and exact state assertions | <ul><li>`t36a`: 2 OK.</li><li>In `s7bfinal`, at each boundary: exit −9, DG-1 only; LOGIN A `NOLOGIN` with 0 backends after the sweep; after restart A is `DISABLED` and not admissible, and B is admissible.</li><li>R2: auth lease `INVALIDATED`, 0 sessions, sweep terminated 1.</li><li>R3: `CANCEL_ACKED` (`query_canceled`).</li><li>R4: closed.</li><li>Interrupted R8 stays **AMENDMENT-DEPENDENT** (W-R7).</li></ul> |
| **T39** (`service/tests/t39_driver.py`, `3089b9c`) | <ul><li>Closed DG-1 shape and values.</li><li>A case-to-class map over 34 cases.</li><li>Required classes AT-01, AT-04, AT-08, AT-14, ADM-6, LO-01, LO-02 and PATH.</li><li>In-image suite existence checks.</li><li>A start-up baseline taken after the count helper.</li></ul> | **PASS** on the S7b pair (§8): 34 cases, map 34, 25 status assertions, 0 mismatches, 0 missing suites, 0 uncovered classes, only DG-1 lines, persisted log readable and equal to the streams, 0 leftovers |

## 7. Incident: `test_signature` in the first final run

- **Run `s7final`** (unmounted S7 test image from `17b5e33`, image `a7df0db4…`): **330 run, 1 FAIL, 3 skipped**, 1 079.8 s, exit 1. Log `3c10407e346585061417e045f1433df99dce45a01970df5a360bc05a6a9be1c2`. Retained.
- **Failure:** `test_oidc_proof.PV_Parsing.test_signature`, line 149, "ProofError not raised". The file was unchanged since `ed35f19` (S4).
- **Cause, a pre-existing test-oracle defect:** the tamper `s[:-2] + "AA"` is a no-op when the random RS256 signature already ends in `AA`.
  - Probe (S7 test image, no network): 1 600 tokens; 6 no-op tampers, all 6 verified; 0 changed tampers verified. Output `34fab85b…7e3e`.
  - The product code (`proof.py`) is not implicated.
- **Correction** (test-only, `d558839`, erratum 2 recorded first): flip one bit of a decoded signature byte, and assert that the forged token differs.
  - GREEN control: 1 600 tokens, 0 equal to the original, 0 verified; the old tamper would have been a no-op 10 times in the same sample. Output `db339dac…2f61`.
  - The module alone: 18 OK.

## 8. Final image pair (S7b) and final evidence

| Item | Value |
|---|---|
| Source | `git -c core.autocrlf=false archive d5588397e9d13e7ee5b4a157442590488229ea66 service`; 78 files, 0 with CR |
| Runtime image | `dpt-u03-svc:s7b-runtime` = `sha256:f2a62717e4204e21f15ef727f4d59322781b9d2ef6d080e355abaad99a79dadf` |
| Test image | `dpt-u03-svc:s7b-test` = `sha256:65738d57c323ba4cfa15c2594f085c8b3e17195d127549401e953970b3e96b99` |
| Superseded S7 pair (retained) | runtime `sha256:054d89106deac1f2b475c1739cd027a4c3ea329b25bc815a862fefbbe53452d5`; test `sha256:a7df0db4658b171d663cba8b46b8a3e34200d3f6fa2935df2088f946ca505e77` |
| Byte parity | runtime 16 files and test 70 files equal the commit's Git blob IDs; 0 differ |
| Full suite `s7bfinal` (unmounted S7b test image) | **330 run, OK, 3 skipped**, 1 063.6 s, exit 0, 0 resources left. Log `66b1baa25b8edb330378b1db66c9eb44e096d966c4db6e83e56134419c04c199`. Launch record `ed39c0ff…0ef8`: server 16.16, manifest descriptor `e8a79607…2f84`. Skips, the same three as S6b: the S3 comparator on the superseded 009; raw M6 CONTRACT-OPEN; the mountless installed-set case |
| E-SUB-1 probe, both images | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda`, no failures, identical to S4 to S6 |
| T29 containment (runtime, lock mounted) | `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75`; installed = lock; no failures |
| Static start-up, lock mounted (test image) | 17 OK, log `67f755f2…27d7` |
| T39 (S7b pair) | PASS, `t39_running_container.json` `8f008e04…a279` |
| Launchers | each run used its own read-only copy of the template (`e3dabea7…e587`); none was edited during a run |
| Not part of the images | `1cb9289` adds the T46 fixture under `service/tests/allowlists/t46_expected/`. No test reads it, and the images are bound to `d558839` |

## 9. T46 (BLOCKED): review package

[[2026-12-15_IMP-APP-01_S7_T46_Allowlist_Review_Package]]:
- **Membership is defined from sources,** not observed: PostgreSQL REL_16_16 `.dat` and initdb SQL files, plus migrations 001–009. Identity text was rendered on a fresh empty server; there was no catalog enumeration and 0 keys were unresolved.
- **Result:**
  - 3 298 built-in routine definitions, 62 revoked from PUBLIC, 3 236 reachable;
  - 1 project routine (`principal_id()`, 009 line 19);
  - 613 built-in types and 112 project types;
  - 4 languages.
- **Comparison:** equal to candidate `153d8c73…` in both directions. **Equality is not approval.**
- **Preserved:** the inventory `153d8c73…`, the populations 3237 / 725 / 613 / 112 / 4, and the OCI descriptors (index `ce811508…`, manifest `e8a79607…`, config `a026aff7…`).
- **Recorded:** the review's OCI layer limitation.
- **Status:** T46 and C-PUBLIC-H stay **BLOCKED**.

## 10. Validator baselines

| Tree | Errors | Notes |
|---|---|---|
| Scope B (A1 r4) | 35 | the 2 baseline errors plus 33 pre-existing JSON wiki targets; identical to S6; 0 secret candidates |
| M6 branch | 35 | the same 35; 0 secret candidates |
| Scope C records (this commit's tree) | 41 | the 2 baseline errors plus 39 pre-existing JSON wiki targets (Project_Status 11, Agent_Run_Log 14, Change_Log 14); identical in count and classes to the S6 final; 0 secret candidates. Links to files on other local branches are written as plain names, not wiki links |

## 11. Environment and private evidence

- Only `dpt-u03-<runid>` compose projects, `dpt-u03-svc:*` tags and one `dpt-u03-s7t46-render` container (`--network none`) were used. 0 resources were left.
- The PostgreSQL REL_16_16 source files were fetched read-only from the upstream repository.
- No live database, credential, push, PR, merge, install or settings change.
- Private evidence (IMP-APP-01 S7) holds the runs, probes, launchers, sources, T46 render evidence and a SHA-256 manifest. Its location is not recorded publicly.

## 12. Blockers (unchanged by this author work)

| Item | Status |
|---|---|
| Implementation verdict | **BLOCKED** until independent closure |
| W-R7 / A1-2 | BLOCKED (PB-1 to PB-3) |
| T45, amended T47, interrupted R8 | AMENDMENT-DEPENDENT |
| T46, C-PUBLIC-H | BLOCKED |
| Raw M6 | CONTRACT-OPEN; the M6-PX proposal awaits review and an Owner decision |
| B-1 | BLOCKED |
| B-2 | CONDITIONAL, not satisfied: A1-core is not effective |
| B-3 | CONDITIONAL |
| C-PROV, U01 / G-IND, Q-F, BatchA | Open |
| Scope A integration | PENDING (PR #41 not merged) |
