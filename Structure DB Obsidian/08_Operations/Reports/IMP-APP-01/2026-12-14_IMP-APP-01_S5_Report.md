---
id: IMP-APP-01-S5-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, implementation, application, p30-u03, remediation, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S5: focused runtime closure and A1 r3

PUBLIC_SAFE. Execution report of session S5.
- Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].
- Summary: [[2026-12-14_IMP-APP-01_S5_Summary]].
- Review record and finding tracker: [[2026-12-14_IMP-APP-01_S4_Focused_Delta_Review_Record]].
- Delta-review handoff: [[2026-12-14_IMP-APP-01_S5_Delta_Review_Handoff]].

Earlier reports are unchanged.

**Verdict carried forward: BLOCKED.** This report is the author's record of corrections and coverage. It closes no finding: author verification is not independent closure.

## 1. Authority and permissions

**Instruction.** Owner instruction "IMP-APP-01 S5: Focused Runtime Closure and A1 r3" (chat, 2026-12-14). It is a provisional workflow instruction, not an authenticated artifact.

**Intake.**
- Lane A, runtime corrections and coverage, is class **A**: the same task, branch and future PR.
- Lane B, the A1 r3 bounded successor, is class **C**, on the existing amendment branch.

**Permissions.**
- Allowed:
  - Git write on the two existing branches only;
  - Obsidian write;
  - implementation within the approved disposable scope;
  - isolated disposable experiments;
  - private evidence retention for IMP-APP-01.
- **Not allowed:** push, PR creation, merge, live database access, production mutation, self-certification, or a split or new scope without the Owner.

**Owner directions applied.**

| Topic | Direction |
|---|---|
| A1-1 | ACCEPT at its A1 r2 wording |
| A1-2 | REQUEST-REVISION |
| A1-3 | ACCEPT the three bodies, byte-identical |
| AT-08 | Keep the uniform 401 |
| AT-04 | 405, exact `Allow`, and the closed `Post30SafeError.v1` envelope with `invalid_request` and a fresh `request_ref`. Recorded through a reviewed, versioned annex; no frozen artifact is overwritten; **not implemented ahead of the merge**. Every other `invalid_request` stays 400 |
| Authlib | 1.9.11 kept, with the PKCE-only boundary. The advisory discrepancy and the attestation limitation are retained |
| T46 | No allowlist acceptance |

## 2. Hash verification

| Item | Expected | Observed |
|---|---|---|
| Approved `main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` | equal |
| Reviewed code / S4 records | `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` / `43357d48b01723fdcb69173aaf546668fa65bc6b` | equal; clean worktree |
| A1 r2 | `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` | equal; clean worktree |
| S4 focused delta review (private, read-only) | 24,397 bytes, SHA-256 `f271df2dc85faaf61c34497682cefcca01396483ad9e24ddbfdc58da988c130a` | equal; checked at session start and again before the record import. Unmodified |

## 3. Commits (local only)

| Commit | Branch | Content |
|---|---|---|
| `92f0d5636fe3083606208b472b4e15a7a78f131a` (parent `43357d4`) | implementation | Lane A code, regressions and coverage modules |
| the S5 records commit (child of `92f0d56`; see `git log`) | implementation | This report, the review record, the handoff, the summary and the logs |
| `d73746f3a7281aed100036a6bffda2c576da0b30` (parent `4d1da2e`) | amendment | A1 r3 and its records |

**Process deviation.** The instruction asked that intended filenames be recorded before any Lane A edit. No such opening record was made: no opening commit, and no transcript entry from before the edits. All files actually changed are listed below, after the fact, and are not claimed as a pre-listed plan.

**Files changed** (`git diff 43357d4 92f0d56`, 18 files):
- Production:
  - `service/app.py`
  - `service/principal/activation.py`
  - `service/principal/broker.py`
  - `service/principal/oidc.py`
  - `service/principal/primitive.py`
- Existing test, changed only for the hook signature: `service/tests/test_db_admission.py` (the `on_refusal` hook now receives the snapshot).
- New tests and support:
  - `test_s5_callback_teardown.py`
  - `test_db_s5_runtime.py`
  - `test_db_s5_coverage.py`
  - `test_db_s5_restart.py`
  - `test_db_t15_sweep.py`
  - `test_db_t46_s5.py`
  - `test_db_wr7_a1r3.py` (EXPERIMENTAL)
  - `support/fence_a1r3.py`
  - `support/t15.py`
  - `support/t36_child.py`
  - `allowlists/t46_expected_surface_s5.json`
- Changed test driver: `t39_driver.py` (per-case log inspection).

Migrations 001–009 are unchanged.

## 4. Lane A: corrections

### 4.1 R1-a: refusals bound to their generation (HIGH)

**Defect (review).** A snapshot could be replaced while its awaited per-connection checks were running. The refusal hook then took only the LOGIN, so it stopped and revoked the **current** successor binding.

**Correction.**
- `Broker._checks` raises `_Superseded` when the snapshot stopped being VERIFIED during the awaited checks. A supersession is not a server refusal, so it never reaches the hook.
- A genuine refusal is bound to the exact snapshot. The hook receives the snapshot, and `Authority.stop_binding(snapshot)` acts only through `ActivationManager.stop_connections_for(snap)`, which checks:
  - the same object;
  - the same `load_seq`;
  - a state other than SUPERSEDED.

  The currency test and the stop happen in one step, with no intervening await.
- A refusal of a retired generation is recorded in `Broker.stale_refusals`, and it changes nothing. The replacing step has already revoked that generation's sessions and leases.

**Tests.** `test_db_s5_runtime.S5Supersession`, with a real PostgreSQL and real rotation:
1. Superseded during the awaited checks: the successor is not stopped.
2. A stale genuine refusal is bound to its generation.
3. A superseded bootstrap refusal does not disable the successor.
4. Two transitions, with both older generations gated.

Negative controls: a refusal of the **current** generation still stops and revokes (T17 and `test_db_admission` are unchanged in substance).

### 4.2 R2: callback teardown (MEDIUM)

**Defect (review).** Cancelling the route handler during its outer wait could leave the exchange child running. A late completion could then issue a session that no response published.

**Correction.**
- A `CallbackControl(live, issued)` is shared by the handler and its child:
  - the child's final compare-and-issue step refuses (T7) once `live` is False;
  - the issuing step records `issued`.
- On every exit without a published result, the handler's `finally`, in one step:
  1. clears `live`;
  2. revokes an already-issued but unpublished session (`signin_unpublished`);
  3. then, shielded, cancels and drains the child and the disconnect watcher within `CALLBACK_DRAIN_MS` = 1000 ms (the r7 acknowledgement bound).

  The child's own `finally` keeps ownership of the AD-4 owner bookkeeping and the exactly-once budget conversion.
- `CancelledError` is no longer swallowed when the handler itself is being cancelled (`current_task().cancelling()`): it propagates. Only a cancellation of the child alone becomes the fixed AT-08 401.

**Tests.** `test_s5_callback_teardown.S5_CallbackTeardown`, 5 tests:
- an enclosing cancellation with the exchange pending (child and watcher drained);
- a late child completion issues nothing;
- a completion before teardown is revoked and not published;
- a disconnect;
- a negative control: a cancellation of the child alone is still the fixed 401.

### 4.3 RED and GREEN (retained states only)

| Area | RED | GREEN |
|---|---|---|
| R2 teardown (new tests against the reviewed code `d2a5adb`) | `s5red-teardown`: failures 2, errors 1. The error was a harness defect: the test patched `CALLBACK_DRAIN_MS`, which does not exist in the reviewed code. The harness was corrected. `s5red-teardown-2`: **failures 3**. Unpublished completion not revoked (`session_active` True). Child still alive after the handler ended. A late completion issued a session (`issue_calls` 1, cancellation swallowed). Log `6b6b42aa…d18d` | `s5green-teardown-2`: 5 OK (`ad34b880…de04`) |
| R1-a supersession (new tests against `d2a5adb`) | `s5red-supersession`: **failures 4**. No stale-refusal record. A supersession reported as refusal `snapshot`. The successor stopped (`SUPERSEDED, SUPERSEDED, SUPERSEDED` instead of `…, VERIFIED`). Log `e9db7bcb…43dc` | `s5green-supersession`: 4 OK (`36107cde…79cf`) |
| Regression with S5 tests mounted on the S5 code | — | `s5reg-mount`: **295 run, OK, 2 skipped** (`1ffe1ca0…f1bb`). See §9 for the incident |

## 5. Coverage (R1-c, R6)

### 5.1 T11 (`test_db_s5_coverage.S5_T11`)

**M2 database ownership negatives.** A scratch database is owned first by L, then by G. In both cases a fresh Runtime bootstrap is refused with `g1_M2`, and the binding becomes DISABLED. The positive control passes before and after. The catalog fingerprint is unchanged, and 0 scratch databases are left.

**G1 upper bound at every migration prefix:**
- Prefixes 001–008 are applied to a scratch database; 009 is checked on the run database.
- At each prefix, the reachable `dpt_guard` EXECUTE set (EXECUTE together with schema USAGE) and the reachable definer set must lie within `{dpt_guard.principal_id()}`. They do.

**Observation P-1.** At prefixes 005 and 006, the `dpt_guard` routines (24 and 30 of them) carry PostgreSQL's PUBLIC-default EXECUTE, which 007 revokes. L has no USAGE on `dpt_guard` at those prefixes, so they are not reachable. This is recorded, not hidden. It is a property of the intermediate migration states, not of the 009 end state.

**Limitation.** The prefix method is database-local. It covers migrations, which are database-local objects. It does not cover cluster-level role provisioning; that is §5.4.

First attempts, retained:
- `s5cov-1`: a test error. `has_sequence_privilege` was called on a TOAST relation; fixed with a CASE guard.
- `s5cov-2`: the raw-EXECUTE assertion found P-1. The assertion was corrected to the reachable set, which is what G1 states, and P-1 is recorded.
- GREEN: `s5cov-3` (`9915b38b…9c6c`).

### 5.2 T36: genuine process restart (`test_db_s5_restart`)

`support/t36_child.py` runs in a **real separate process**:
- production logging (`configure_framework_logging`) and DG-1 diagnostics on stderr;
- `Runtime`, `verify_all`, and one admission per LOGIN;
- an optional held query.

At every boundary the child is killed with SIGKILL. The test then asserts:
- exit code −9;
- the child's backends are gone;
- stdout and stderr contain only DG-1 lines and no T15 matches.

It then starts a new process. Subject B stays admissible throughout.

The boundaries are:
- before R1;
- busy, with a held query (both held backends ended after the kill);
- R1a before R1b;
- after R1b;
- after R2–R4;
- after R5;
- during R6;
- during R6 with the active record out of step (reason mismatch);
- after R6;
- after R7;
- R8a before R8b;
- R8b before R8c (the old secret is refused);
- a stale generation-1 mount (refused with SafeError);
- after R8c;
- the final kill.

Retained runs:
- `s5t36-1`: a wrong test expectation (held length 1, but A and B are both held, so 2).
- GREEN: `s5t36-2` (`28c76b6f…86c6`).

T36 exercises the r7 rotation steps across restart. It does not exercise the W-R7 fence, which is AMENDMENT-DEPENDENT.

### 5.3 T15: after every negative test (`test_db_t15_sweep`)

**Coverage.** Every negative-test class (17 classes, about 36 targets) runs under a capture that does three things:
- applies production logging;
- attaches a root handler at DEBUG;
- redirects stdout and stderr.

Each test is captured separately, and each class is also captured as a whole.

**Check.** `support/t15.py` scans for these needles:
- LOGIN and group names;
- subject;
- SQLSTATE words and codes;
- SCRAM;
- "password";
- cookie;
- 43-character tokens;
- tracebacks.

**Result.** **78 tests inspected, 0 failures, 0 matches.** Fixture output had 0 matches too.

**Controls.** `T15_CaptureControls` provides one negative control per channel (a planted needle is caught) and confirms psycopg suppression.

**Retained runs.**
- `s5t15-1` and `s5t15-2` failed: the sweep ran per test with a per-class approved set, which lacked members provisioned earlier, giving `group_members` refusals. A diagnostic test was used and then deleted. The fix runs per class and widens the oracle from the provisioning ledger.
- GREEN: `s5t15-3` and `s5t15-4` (`6371be68…0f26`).

### 5.4 T46 (`test_db_t46_s5`): BLOCKED

**Expected surface defined independently of observation.** `allowlists/t46_expected_surface_s5.json` is generated from:
- the U03 r7 §7.6 rows;
- the upstream REL_16_16 SQL sources, with these hashes:
  - `system_functions.sql`: `56b935b4…`
  - `system_views.sql`: `1c47b3f1…`
  - `information_schema.sql`: `6680d96b…`

It contains:
- 62 routines revoked from PUBLIC;
- 10 re-grants to predefined roles;
- project-reachable routines and definers equal to `principal_id()`, and reachable types empty;
- languages c, internal, plpgsql and sql, with plpgsql and sql trusted;
- the expected capabilities.

The file states that it is **not** an accepted allowlist.

**Comparison.** The expected set is the catalog enumeration minus the resolved REVOKE list. It is compared in both directions, plus provenance. The observed surface equals the expected surface:
- 3,237 routines and 613 types;
- 112 unreachable project types in the remainder;
- 0 differences.

The observed content hash `153d8c73…76f2` equals the preserved S4 candidate (file `7a8b16c6…`), so no successor candidate is created.

**Negative controls (all detected).**
- an added project routine;
- a dropped REVOKE entry;
- an unexpected capability;
- an unresolvable signature;
- altered provenance.

**Launcher evidence.** `db_launch.json` records that the database container's image ID equals the pinned digest `16.16-trixie@sha256:ce811508…c37a`, read from the launcher, not from an image label.

**Scope split.** DB-local migrations are covered at every prefix (§5.1). Cluster-level role provisioning comes from the operator path (T18) and is not prefix-covered.

**Status.** **T46 BLOCKED; C-PUBLIC-H BLOCKED.** No allowlist is accepted.

### 5.5 T08 and T39

- **T08:** the supersession race is closed by `test_db_s5_runtime`, with real rotation (§4.1). The rotation cases that depend on the fence stay with the r7 rule and are AMENDMENT-DEPENDENT.
- **T39:** `t39_driver.py` diffs `docker logs` after every case, giving per-case matches and non-DG-1 lines. The PASS condition now requires that every case was inspected and that no case failed. Final-pair result in §7.

## 6. Lane B: Amendment A1 r3 (PROPOSED)

**Identity.**
- Branch `plan/p30-u03-amendment-a1`, commit `d73746f3a7281aed100036a6bffda2c576da0b30` (parent `4d1da2e`).
- `Post_PR30_U03_Amendment_A1_r3.md`: 38,085 bytes, Git LF blob SHA-256 `4d0b93366154d1c55224e8636ac45aefbd8ac7a770481a51981c0fc4bfaa92a2`.
- A1 and A1 r2 are unchanged. One additive annex-index entry was made. No frozen or accepted document was edited, and no further speculative revision was created.

**Contents.**
- E-SUB-1 text (A1-1) copied byte-identical from A1 r2.
- A1-3 span copied byte-identical: 1,305 bytes, `f5191083…da21`.
- AT-04-M1 r3 carries the Owner's 405 JSON choice as an express exception.
- A1-2 is replaced by **W-R7 r3, a retirement-anchored fence**:
  - t_V is read after the R5 commit is acknowledged; the startup set comes from the first observation after t_V.
  - Retirement probes run after R5 and again before R8: the earlier secret must give 28P01 and the current secret 28000. A refusal before exchange counts as failure.
  - Classification is identity-free:
    - the pid's `usesysid` row in A;
    - otherwise the pair in L means pending;
    - otherwise exited.
  - The L-then-A order is fixed by execution.
  - Authority and state continuity are checked at every observation:
    - `rolcanlogin` is false;
    - the fence role is a member of exactly the LOGIN, with INHERIT TRUE, SET FALSE and ADMIN FALSE;
    - it has no superuser, createrole, bypassrls or replication attribute;
    - it is not in `pg_signal_backend`.
  - One monotonic deadline D; every loss fails closed.

**Premises.** P0–P8 are argued from REL_16_16 source lines. P8 (`rolcanlogin`) is a liveness premise only.

**Experiment (non-effective).**
- The A1 r2 counterexample is reproduced.
- A1 r3 blocks the same interleaving.
- Retirement-probe semantics hold.
- Continuity fails closed.

Runs:
- `s5a1r3b`: 5/5 OK (log `b1c2009e…69d5`, observations `5c5c0dbf…da01`).
- The failed run `s5a1r3a` (errors 3, probe-database bug in the harness) is retained (`e06d6a04…e3ab`).

The experiment ran again in the final suite (§7).

**Updated deltas.** R-s, T45 and T47 (62 rows). T45 and T47 stay **pending**.

## 7. Final image pair

**Build.** From `git -c core.autocrlf=false archive 92f0d56 service`, an LF-exact export of the committed tree, with the same pinned base as S4.

| Image | Tag | ID |
|---|---|---|
| Runtime | `dpt-u03-svc:s5-runtime` | `sha256:86394fa7b2889ab8c1fe05ed9b22902811868c86a4386adb7826574bcf7d5c9a` |
| Test | `dpt-u03-svc:s5-test` | `sha256:e4f02b677c3795083ec5a714d30562ebb7adfe4d55bfbfbe232e7e64b83f5ec4` |

Every file under `/app/service` was byte-compared with the Git blobs: runtime 16 files, test 67 files, 0 differing.

| Check (S5 pair) | Result | Output SHA-256 |
|---|---|---|
| E-SUB-1 probe, runtime image (no network, probe read-only) | failures []; **byte-identical to S4** | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` |
| E-SUB-1 probe, test image | Byte-identical output | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` |
| T29 containment (runtime, lock mounted) | failures []; `installed_equals_lock` missing [], unexpected []; byte-identical to S4 | `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75` |
| Installed set = lock (test image, lock mounted) | `test_static_startup` 17 OK, including `test_installed_set_equals_lock` | `77bd49b54708a08f1304e1c0f7d754c3d69659a359c32b98f2363132737ac1ba` |
| T39 custody (running runtime container) | PASS. 18 requests, each case's log lines inspected separately (18), 0 per-case failures, 10 asserted negative cases, 0 status mismatches. Log policy json-file 1m×2. Only DG-1 lines, no needle. 0 resources left | `428eca4132e0ae3ac5382a565a6703b61f5cf26257a5bfcb0a40e29f4f5c6b90` |
| Full suite (test image, no mounts), run `s5final` | **304 run, OK, 2 skipped**, 920 s. The skips are by design: (1) the S3 T46 comparator, bound to the superseded 009; (2) the standalone lock test, which needs the mounted lock and passed separately (row above). The run includes the S5 modules, the A1 r2 and A1 r3 experiments (non-effective) and the S3 experimental module. 0 resources left | `be19fdd7dea7f2e7d3bcb3a731c6ac602a26b3b4523621161fafe50793cc176c` |

**H1 (final run, `test_h1_backchannel`).** D = 4000 ms.

- The six deadline cases: the coroutine returned 0–5 ms after D and the worker thread 0.539–5.387 ms after D. The one case with a late result discarded it.
- The oversize, redirect and TLS cases failed fast, within 2–3 ms.
- Stalled send: thread exit D + 4.641 ms; slot free D + 4 ms.
- Two stalled workers: thread exits D + 2.504 and D + 4.701 ms.
- Thread-start failure: slots 2; `start_failures` 1.
- Slot until actual exit: the slot was freed 201 ms after the result, at the thread exit.
- Cancelled slot released D + 5 ms.
- Both workers busy: `no_worker` in 0 ms.
- File descriptors 4 → 4.
- **Strict boundary:** D − 1 ns accepted; exactly D and D + 1 ms rejected (`late_rejected` 1 each).

Measurements SHA-256 `8bc1cdf8f1453a75b90097408e61683e380e89e84313f990bb7634f32de34ffc`. Acceptance stays strict at D. The 250 ms ceiling bounds cleanup only.

## 8. U03-T01 to T47 matrix

Legend:
- **E:** earlier evidence, rerun in the final S5 run.
- **E5:** new or corrected in S5.
- **P:** partial.
- **AD:** amendment-dependent.
- **B:** blocked.

Experimental modules (`test_db_wr7_*`) are kept distinct from accepted-contract tests and are not counted as evidence for any row. Nothing here is acceptance.

| Test | Status | Note |
|---|---|---|
| T01–T04 | E | |
| T05 | E | Stale snapshot refused |
| T06, T07 | E | |
| T08 | E5 / AD | Supersession race closed with real rotation; fence-dependent rotation cases are AD |
| T09, T10 | E | |
| T11 | E5 | M2 negatives for L and G; G1 upper bound at every prefix (DB-local); P-1 recorded |
| T12–T14 | E | |
| T15 | E5 | After every negative test: 78 inspected, 0 matches, channel controls |
| T16 | E | |
| T17 | E5 | Refusal stops only its own generation |
| T18–T27 | E | |
| T28 | E / AD | 405 body per AT-04-M1 r3 is AD |
| T29 | E5 | S5 runtime image, lock mounted |
| T30–T35 | E | |
| T36 | E5 | Genuine process restart at 15 boundaries (r7 steps; fence AD) |
| T37, T38 | E | |
| T39 | E5 | Per-case log inspection on the S5 pair |
| T40, T41 | E5 | Callback teardown (R2) |
| T42 | E | H1 on the S5 pair; B-3 CONDITIONAL |
| T43, T44 | E | |
| T45 | AD | Pending A1 r3; experiment non-effective |
| T46 | B | Expected surface independent and equal; no acceptance |
| T47 | AD | 62 rows mapped in A1 r3 §4.8; pending |

**T01–T47 acceptance is not claimed.**

## 9. Incident: `s5reg-mount` teardown

While `s5reg-mount` was running, the private wrapper script was edited to add the `db_launch.json` record. The shell re-read the changed file and aborted after the suite with `CID: unbound variable`, so the wrapper's teardown did not run.

The suite result itself is complete and valid: 295 run, OK, 2 skipped. The Compose project was taken down by hand at 2026-12-14T11:15:35Z, with the same project name and environment, and 0 `dpt-u03-s5reg-mount` resources remained. The run's `exit.txt` was written by hand and says so.

The wrapper was not edited again while a run was active.

## 10. Validator baselines (R9)

`python database/validate_docs.py` was run in both worktrees. The validator writes only when it finds no errors, so it wrote nothing.

| Tree | Errors | Attribution |
|---|---|---|
| Implementation (S5 records, before commit) | **41** = baseline | 2 inherited stale test-source entries (`database/local.py`, `database/validate_docs.py`), plus 39 pre-existing unresolved JSON wiki targets: Project_Status 11, Agent_Run_Log 14, Change_Log 14. The counts are unchanged from `bd2ee78` and `43357d4` |
| Amendment (A1 r3, `d73746f`) | **35** = baseline | the same 2, plus 33: DPT-PLAN-011 note 5, Agent_Run_Log 14, Change_Log 14 |

There are 0 secret-pattern candidates in either tree. No new unresolved link was introduced, and unrelated historical documentation was not repaired.

## 11. Environment and private evidence

**Private evidence.** It is kept outside Git in the Owner-designated private location; its path is not published. Contents:
- run logs and observations for 21 runs;
- build logs and image IDs;
- final-pair outputs;
- PostgreSQL source copies (C and SQL), with their hashes.

Manifest: 233 files, manifest SHA-256 `d48032a9e7b4209a03c4ecb1d444396903700cba9af4149209b4db33b94d9724`.

**Resources.**
- Only `dpt-u03-<runid>` Compose projects and `dpt-u03-svc:*` image tags were created.
- After every run, 0 containers, volumes and networks remained.
- The web preview, the project database, live credentials and unrelated containers were not touched.

## 12. Blockers (unchanged by this author work)

- The review verdict stays **BLOCKED** until an independent reviewer closes it.
- A1 r3 needs independent review and the Owner's merge before it takes effect. No normative change from it, including the AT-04 annex, is implemented.
- B-1 is BLOCKED; B-2 is CONDITIONAL and not satisfied; B-3 is CONDITIONAL.
- T46 and C-PUBLIC-H are BLOCKED. T45 and T47 are amendment-dependent.
- C-PROV keeps its fence-role item (A1 r3 §4.7).
- U01/G-IND, Q-F, BatchA, C-REVAL, D-KC-C, D-TLS, U05, U06, UP-G1 and LR-08-B are unchanged.
- **LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.**
