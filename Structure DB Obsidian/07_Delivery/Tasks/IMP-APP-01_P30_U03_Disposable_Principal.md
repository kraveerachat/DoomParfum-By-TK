---
id: IMP-APP-01
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-16
requirements: []
planning_pr: 39
implementation_pr: null
tags: [doomparfum, implementation, application, p30-u03, principal, disposable, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 — P30-U03 disposable application principal

## Current Task

- **State (2026-12-15, S7):** S7 COMPLETE as a session: the Owner-instructed remaining W-R7 work and implementation closure after the S6 split independent review.
  - Scope A: PR #41 OPEN and Draft, **not merged**, so the integration stays PENDING; nothing changed.
  - Scope B: A1 r4 PROPOSED, against OD-W7-1 (a) and OD-W7-2 (i). W-R7 **BLOCKED** on PB-1 to PB-3.
  - Raw M6: the docs-only M6-PX proposal on `plan/p30-u03-m6-prefix-exception`. The raw rule stays the baseline.
  - Scope C:
    - the C1 deadline fixed with one absolute cutoff;
    - T11, T15, T36 (R2, R3 and R4 separately) and T39 addressed;
    - a `test_signature` flaky-oracle incident, fixed test-only;
    - final S7b pair: full suite 330 OK, 3 skipped; T39 PASS;
    - the T46 source-defined review package prepared.
  - **Verdict still BLOCKED** until independent closure. T46 and C-PUBLIC-H BLOCKED; T45, T47 and interrupted R8 amendment-dependent; B-2 not satisfied; B-3 CONDITIONAL.
  - LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.
- **State (2026-12-15, S6, historical):** S6 COMPLETE as a session. It is the Owner-instructed split delivery and focused closure after the S5 focused independent delta review (R1-a CLOSED by that review).
  - Scope A: the standalone docs-only A1-core on `plan/p30-u03-a1-core`, PROPOSED.
  - Scope B: W-R7 **BLOCKED**, with Owner decisions OD-W7-1 and OD-W7-2 requested.
  - Scope C:
    - R2 publication bound to the ASGI send outcome;
    - T11, T15 and T39 remediated;
    - T36 open;
    - T46 BLOCKED, with the descriptor chain verified.
  - **Verdict still BLOCKED** until independent closure. C-PUBLIC-H BLOCKED; T45 and T47 amendment-dependent; B-2 not satisfied; B-3 CONDITIONAL.
  - LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.
- **State (2026-12-14, historical):** S5 COMPLETE as a session. It is the author's finding-driven remediation of the S4 focused independent delta review (R1-a generation-bound refusal, R2 callback teardown), with coverage for T08, T11, T15, T36 (genuine process restart) and T39, plus the bounded successor amendment A1 r3 (PROPOSED).
  - **Verdict still BLOCKED** until independent closure.
  - T46 and C-PUBLIC-H BLOCKED; T45 and T47 amendment-dependent.
  - B-2 not satisfied; B-3 CONDITIONAL.
  - LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.
- **State (2026-12-09, historical):** S4 COMPLETE as a session: the author's targeted remediation of the S3 consolidated independent review, plus the bounded successor amendment A1 r2 (PROPOSED). **Verdict still BLOCKED** until independent closure. Implementation BLOCKED; B-2 not satisfied; B-3 CONDITIONAL; T46 and C-PUBLIC-H BLOCKED.
- **Previous state:** S3 COMPLETE as a session (2026-12-06): frozen error envelope conformed; T08 (g), T36, T45 and T47 closed; the docs-only Amendment A1 prepared on its own branch (PROPOSED). **ACCEPTANCE PENDING:** non-author review, Owner dispositions on A1 (E-SUB-1, W-R7 A1, success schemas), T46 review. S2 COMPLETE (2026-12-05). S1 COMPLETE (2026-12-04). LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED. Agent: Claude Code (`claude-opus-5-5`). Open items are the Owner decisions in "Handoff / Next Action".
- **Owner instruction:** "DoomParfum By TK — Part 2 Implementation Kickoff: P30-U03", chat, 2026-12-04 (Asia/Bangkok; exact time not supplied). A chat instruction is a provisional workflow instruction, not an authenticated artifact. It authorizes, bounded: **B-1** disposable U03 implementation, **B-2** dependency/digest/lock/advisory/usage re-verification, **B-3** isolated H1 demonstration (conditional on B-2). Git write: local task branch and checkpoints only. Push, PR creation, live database access, production mutation, merge: **NO**.
- **Task ID:** `IMP-APP-01` (Owner-proposed). Collision check 2026-12-04: no occurrence of `IMP-APP` in any file on `origin/main`, no branch and no PR with that ID or with `u03`/`principal` in its name. Allocated to this scope.
- **Branch / worktree:** `feat/p30-u03-disposable-principal`, worktree `.local/worktrees/imp-app-01-u03-principal`.
- **Starting SHA:** `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` = `origin/main` = the Owner's TARGET_MAIN_SHA (verified 2026-12-04 after `git fetch`).
- **Approved plan:** PR #39 (DPT-PLAN-011 Part 1), merged.

## Approved-plan binding (verified 2026-12-04, read-only)

| Item | Verified value |
|---|---|
| PR #39 | MERGED 2026-12-04T15:05:34Z; head `c56033e4c037062b6717e4764e3aeebaef3c22f1` (= APPROVED_PLAN_SHA, reviewed head preserved); merge commit `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| PR #40 | MERGED 2026-12-04T15:05:21Z; head `25b4bdd61f3bf79026af99d5e733df09b6563807` (reviewed head preserved); merge commit `4cff8ed901fb3d8630fa9273e4fce5e4df534860` (parent of `31fe9ab`) |
| Planning receipt | `08_Operations/Receipts/2026-12-04_201625_DPT-PLAN-011_Part1_APP_Decisions_Planning.md` present on `main`; not modified |
| U03 r7 | [[Post_PR30_U03_Application_Principal_Contract_r7]] Git LF SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` **MATCH** |
| SUS-1 r8 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` **MATCH** |
| Stack ADR r4 | [[Post_PR30_Backend_Stack_ADR_r4]] `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` **MATCH** |
| Owner Decision Register r9 §19 | [[Post_PR30_Owner_Decision_Register]] (`7474afa3…5def`): A-1, A-4 ACCEPT-DESIGN; APP-03 ACCEPT-DESIGN SEPARATE-UI-SERVER; §19.10 gates retained |

None of these accepted documents is changed by this task.

## Goal / Why

Implement the U03-owned boundaries of POST30-U03-CONTRACT-1 r7 in a disposable, synthetic-only environment, and produce the B-2 and B-3 evidence the contract and the stack ADR require.

## In Scope (U03 r7 §3; exact file manifest below)

`service/principal/`, `service/app.py`, `service/config.py`, `service/tests/`, `service/provisioning/`, `service/pyproject.toml`, `service/requirements.lock`, `service/Dockerfile`, `service/compose.yaml`, `database/migrations/009_application_principal.sql`, and this task's canonical records.

**Planned file manifest (recorded before writing; additions are recorded in the session register):**

| Path | Purpose |
|---|---|
| `service/pyproject.toml` | Project metadata and the exact ADR r4 direct pins |
| `service/requirements.lock` | Hash-pinned closure (`--require-hashes --no-deps`) |
| `service/Dockerfile` | `runtime` and `test` targets on the pinned base digest; libpq5 17.12 (L2) |
| `service/compose.yaml` | Disposable test topology (isolated internal network); separate from `web/compose.yaml` |
| `service/app.py`, `service/config.py` | ASGI app with U03 routes only; strict configuration and start-up guards |
| `service/principal/*.py` | clock, errors, strict JSON parser, audit ring and diagnostics, admission, session authority, lease/publication primitive, activation snapshot, binding, connection broker, back-channel client (H1), start-up guards |
| `service/tests/*.py` | stdlib `unittest` suites (no test-only dependency is added to the lock), disposable-database harness, synthetic TLS fault-injecting issuer, H1 demonstration |
| `service/provisioning/*` | Operator runbook and dry-run SQL for the disposable database only (never executed against a live environment) |
| `database/migrations/009_application_principal.sql` | Additive role boundary (§7.3) |

## Out of Scope / Do-not-touch

Migrations 001–008; `web/`, `matching_math/`, ETL, image tooling and other database code; existing containers, volumes, networks and the web preview; other worktrees; Scope C; PR #8; every live database, real Keycloak, real subject, real credential or real data; U01, U04, U05, U06, U07 completion; C-PUBLIC-H, C-REVAL, D-KC-C, D-TLS, C-PROV, UP-G1 and every U01 gate.

## Dependencies

B-3 is conditional on B-2. B-1 parts proceed only where their prerequisite conditions are satisfied (Owner instruction §4).

## Acceptance Criteria + Evidence Needed

U03 r7 §9 tests (U03-T01 to T47) and the reused P30-SEC and APP03 service-side tests, each with exact command and result, or marked NOT RUN with the reason. IV-1 at U03-T45 and IV-2 at U03-T40/APP03-T78 case 3 where applicable.

## Session Register

### Session S1 — baseline, B-2, B-3, B-1 (2026-12-04)

#### Plan / Why / Scope
Baseline verification; task allocation; B-2 re-verification and lock; B-3 H1 demonstration; B-1 implementation of the U03-owned boundaries with TDD in the disposable environment.

#### Expected changes / Expected evidence
The manifest above; test logs per suite; B-2 evidence (PyPI, OSV, repository advisories, image digests, in-image checks); H1 timing measurements.

#### Dependencies / Do-not-touch
As above. Docker Desktop was stopped at session start and was started by this session under the Owner's container authorization; only resources named `dpt-u03-*` are created and removed.

#### Work performed / Results
Full detail, coverage table and evidence hashes: [[2026-12-04_IMP-APP-01_S1_Report]].

- **Baseline:** PR #39 and PR #40 are MERGED with their heads preserved; `main` = `31fe9ab`; the accepted-document hashes match. No accepted document or receipt was changed.
- **B-2: VERIFIED WITH CONDITIONS.**
  - Lock `service/requirements.lock` (20 distributions, hash-pinned, SHA-256 `b2cbb9af…94b6d9`); both image digests match; non-FIPS verified; libpq 17.12 pure-Python; AnyIO exclusion holds.
  - **Condition:** Authlib 1.9.10 has four advisories published 2026-12-02, all fixed in 1.9.11. Authlib is never imported (start-up guard) and all OIDC work is held; the pin is the Owner's decision.
  - **Observation:** psycopg's libpq lookup runs `/sbin/ldconfig -p` (fixed argv, no shell) at import, which conflicts with the literal wording of ADR §4.6. Owner decision.
- **B-3: H1 DEMONSTRATED.** 19/19 tests; deadline returns ≤ 5.3 ms after D = 4000 ms; worker budget 2 with fail-fast; late results discarded; no fd leak. H1a was not needed.
- **B-1: implemented** (see the report §6):
  - the U03 HTTP surface (status and end only; OIDC routes held);
  - the authority (sessions, leases, publication records, V, O-PUB);
  - admission, activation, start-up guards and the audit ring;
  - migration 009 and the §7.4 broker;
  - the disposable compose environment and provisioning templates (disposable only).
- **Tests:** 121 run, 120 passed, 1 skipped, 0 failed (log SHA-256 `9d8f1996…1046f`). By status:

  | Status | Tests |
  |---|---|
  | PASS | T01–T05, T09–T14, T16–T19, T27, T34, T35, T43 and the in-process rows |
  | PARTIAL | T08, T15, T28, T37, T42, T45, T47 |
  | NOT RUN | T24, T36, T39, T40, T41 |
  | Candidate only | T46 |

- **IV-1: executed at T45.**
  - `NOLOGIN` refuses an in-flight authentication.
  - An in-flight authentication is not listed in `pg_stat_activity` until it is established.
  - The timeout is enforced.
  - **Finding:** an in-flight authentication keeps the `authentication_timeout` in force when its backend started (6 s → reload 2 s ended at 6.0 s), which affects W-R7 (ii). Referred to C-PROV / the Owner; the contract is unchanged.
- **IV-2: not executed** (held with OIDC).
- **Exact files written** (the pre-write manifest above named directories for `principal/`, `tests/` and `provisioning/`; exact names are recorded here):
  - `service/principal/{__init__,activation,admission,audit,backchannel,broker,clock,errors,primitive,session,startup,strict_json}.py`
  - `service/tests/{__init__,test_activation,test_db_admission,test_db_iv1,test_db_privileges,test_db_zz_rollback,test_h1_backchannel,test_primitive,test_static_startup,test_units}.py`
  - `service/tests/support/{__init__,dbharness,fakes,issuer,pgwire,pki}.py`
  - `service/provisioning/{README.md,provision_subject.sql,deprovision_subject.sql,rollback_009.sql}`
  - plus `service/{app.py,config.py,Dockerfile,compose.yaml,pyproject.toml,requirements.lock}` and `database/migrations/009_application_principal.sql`

  The planned separate `binding` module was not created; binding records are parsed in `activation.py`.
- **Environment:** Docker Desktop was started by this session. Only `dpt-u03-*` resources were created; every run ended with 0 containers, 0 volumes and 0 networks left. Existing containers were not touched. `doomparfum-web` was observed as `Exited (255)` after the engine start; this is recorded, not repaired. At 16:19Z it was running again: started at 16:16:16Z, restart policy `no`, not by this session. The intermittent BuildKit "parent snapshot does not exist" error was handled by rebuilding (no prune).

### Session S2 — U03 implementation completion (2026-12-05) — COMPLETE (session); ACCEPTANCE PENDING

#### Plan / Why / Scope
Owner instruction "IMP-APP-01 S2: U03 Implementation Completion" (chat, 2026-12-05; a provisional workflow instruction). Intake class **A** (continuation: same task, branch and future PR). It gives directions on the five S1 findings: D1 Authlib 1.9.11 targeted update, conditional on verification; D2 the psycopg initialization subprocess, a bounded exception *candidate*; D3 IV-1 / W-R7, keeping rotation fail-closed; D4 apply the accepted U03 r7 §5 timeouts; D5 the T46 inventory, prepared for review. It authorizes completing the U03 remainder: OIDC sign-in, the remaining tests, the T46 mechanism, private evidence retention and delivery preparation. Push, PR creation, merge, live database access and production mutation: **NO**.

#### Expected changes / Expected evidence (exact intended filenames, recorded before writing)
- **New source:** `service/principal/oidc.py` (authentication transactions, AT-01 to AT-20) and `service/principal/proof.py` (proof validation PV-01 to PV-27, provider cache).
- **New test support:** `service/tests/support/oidc_issuer.py` (synthetic TLS issuer) and `service/tests/support/operator.py` (simulated R1–R8 operator; disposable only).
- **New tests:** `service/tests/test_oidc_proof.py`, `test_oidc_transactions.py`, `test_oidc_routes.py`, `test_db_rotation.py`, `test_db_inventory.py`; `runtime_containment.py` (T29, mounted read-only into the runtime image); `t39_driver.py` (T39); `allowlists/t46_candidate.json` (CANDIDATE, not reviewed).
- **Modified:** `service/{app.py,config.py,Dockerfile,compose.yaml,pyproject.toml,requirements.lock}`; `service/principal/{audit,backchannel,broker,errors,primitive,startup}.py`; `service/tests/{test_static_startup,test_h1_backchannel,test_db_admission,test_db_privileges,test_units}.py`; `service/tests/support/{dbharness,issuer,pki}.py`.
- **Records:** this note, the S2 report and summary, an S2 PR-description draft, an S2 review handoff, `Agent_Run_Log`, `Change_Log` and `Project_Status`.
- **Evidence:** per-suite logs; advisory and release evidence for Authlib 1.9.11; subprocess audit-hook evidence; IV-1 / W-R7 measurements; the T46 candidate with its input binding.

The S1 limitation (a directory-level rather than file-level manifest for `principal/`, `tests/` and `provisioning/`) is preserved as recorded. Any file added beyond this list is recorded at the checkpoint.

#### Dependencies / Do-not-touch
Unchanged from S1: migrations 001–008; `web/`, `matching_math/`, ETL and media tooling; existing containers, volumes, networks and the preview; accepted contracts and receipts; U04 to U07; every live system. Only `dpt-u03-*` resources are created and removed.

#### Actual work and results (S2 close)
Full report: [[2026-12-05_IMP-APP-01_S2_Report]]; summary: [[2026-12-05_IMP-APP-01_S2_Summary]].

**D1–D5**

| Direction | Outcome | Classification |
|---|---|---|
| D1 | Authlib 1.9.11 applied; the four advisories do not reach the accepted usage; exact `authlib.oauth2.rfc7636` allowlist enforced at start-up. The Sigstore signature was not cryptographically verified. | Implementation-time patch update; the ADR text pin is a docs follow-up |
| D2 | Two import-time `/sbin/ldconfig -p` spawns, zero after import. Bounded exception E-SUB-1 proposed for ADR §4.6. | Material bounded amendment; **open**; B-2 not fully satisfied |
| D3 | Bound B = max(t_N + V_N, L + V_max) enforced in the disposable operator. The premise test shows the naive rule establishes an old-secret authentication and D3 refuses it. | Implementation-time (operator/tests) + docs-only W-R7 (ii) amendment before C-PROV |
| D4 | Timeouts 500 / ≤ 3000 capped / 1000 / 2000 / 5000 / 1000 ms applied and verified. | Accepted values applied |
| D5 | T46 candidate (3237 / 725 / 4, with provenance and binding); deterministic comparison; negative control. | **CANDIDATE**; T46 NOT passed; C-PUBLIC-H BLOCKED |

**Status**
- **B-1:** implemented, ACCEPTANCE PENDING.
- **B-2:** VERIFIED WITH CONDITIONS (D2 open).
- **B-3:** H1 DEMONSTRATED (20 tests; strict acceptance at D, distinct from the measured ≤ 250 ms worker completion; no H1a handoff needed).

**Tests**
- Final disposable full suite (`dpt-u03-s2full2`): 187 run, 186 passed, 1 skipped, 0 failed (log SHA-256 `4e3b6fdf…bb0`).
- First full run (`dpt-u03-s2full1`): 2 failures and 1 error, all test defects (M10 filter, diff helper, operator reload-detection order). Fixed; preserved in the report §6.
- Mutation controls: 6/6 killed.
- T29 PASS and T39 PASS on the final runtime image.
- IV-2 executed.

**Matrix:** T01–T47 is in the report §5. PARTIAL: T08 (g), T36 (integrated restarts), T45 (three cases), T47 (row mapping). CANDIDATE: T46.

**Files:** beyond the pre-write manifest, `principal/session.py` and `principal/activation.py` were modified. Listed but unchanged: `Dockerfile`, `principal/{audit,errors}.py`, `tests/{test_db_privileges,test_units}.py`, `tests/support/{dbharness,issuer,pki}.py`.

**Private retention:** the S1 originals (11, hashes matched) and 85 S2 files are in the Owner's private vault, with verified SHA-256 manifests (path not recorded here).

**Environment:** only `dpt-u03-*` resources were used; 0 were left after every run. The preview was observed running and healthy; recorded only. The S1 images are kept.

### Session S3 — implementation closure and bounded amendment preparation (2026-12-06) — COMPLETE (session); ACCEPTANCE PENDING

#### Plan / Why / Scope
Owner instruction "IMP-APP-01 S3: Implementation Closure and Bounded Amendment Preparation" (chat, 2026-12-06; a provisional workflow instruction). Intake: the implementation work is class **A** (continuation: same task, branch and future PR). The D2/D3 normative corrections are class **C**: a separate docs-only Planning Amendment worktree from verified `main` (no push, no PR). Scope:

- frozen `Post30SafeError.v1` conformance;
- AT-08 and the success-schema dispositions;
- T08 (g), T36, T45 (remaining), T47 (one-to-one, all four tables);
- D1 record, D2 configuration check, D3 bound justification against actual PostgreSQL 16.16 behaviour, D5 T46 binding and review packet;
- the consolidated review handoff.

Push, PR creation, merge, live database access and production mutation: **NO**.

#### Starting state (verified)
HEAD `934b82171005f924c758f5a589bbe25140444011`, clean worktree, ancestor `31fe9ab` = `origin/main`. U03 r7, SUS-1 r8, ADR r4, register r9 and the frozen first-slice ADR (`5f5efb9e…10e5`) match on Git LF bytes. Docker Desktop was stopped; this session started it. `doomparfum-web` was observed `Exited (255)` right after the engine start; recorded only, not touched.

#### Expected changes (exact intended filenames, recorded before writing)
Implementation branch:
- **Modified source:** `service/principal/errors.py`, `service/app.py`.
- **Modified test support / tests:** `service/tests/support/operator.py`, `service/tests/test_db_rotation.py`, `service/tests/test_oidc_routes.py`, `service/tests/test_static_startup.py`.
- **New tests:**
  - `service/tests/test_error_envelope.py`;
  - `service/tests/test_db_integrated.py` (T08 (g), T36);
  - `service/tests/test_db_wr7_amendment.py` (EXPERIMENTAL amendment validation, kept apart from accepted-contract tests);
  - `service/tests/test_t47_iauth.py`, `service/tests/test_t47_irot.py`, `service/tests/test_t47_traceability.py`.
- **Records:**
  - this note, `00_Home/Project_Status.md`, `08_Operations/Agent_Run_Log.md`, `08_Operations/Change_Log.md`;
  - in `08_Operations/Reports/IMP-APP-01/`: `2026-12-06_IMP-APP-01_S3_Report.md`, `2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff.md`, `2026-12-06_IMP-APP-01_PR_Description_Draft_S3.md`, `2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record.md`, `2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet.md`;
  - `08_Operations/Summaries/IMP-APP-01/2026-12-06_IMP-APP-01_S3_Summary.md`.

Amendment worktree (`plan/p30-u03-amendment-a1`, from `31fe9ab`, worktree `.local/worktrees/p30-u03-amendment-a1`; workstream DPT-PLAN-011 reused; collision check: no such local or remote branch, no open PR other than #8):
- `06_Engineering/Post_PR30_U03_Amendment_A1.md`;
- `07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md` (session appended);
- `08_Operations/Reports/DPT-PLAN-011/2026-12-06_DPT-PLAN-011_Amendment_A1_PR_Description_Draft.md`;
- `08_Operations/Change_Log.md` and `08_Operations/Agent_Run_Log.md`.

Any file beyond these lists will be recorded at the checkpoint, not claimed as pre-listed.

#### S2 manifest reconciliation (recorded now; not claimed as pre-listed)
- S2 modified `service/principal/session.py` and `service/principal/activation.py`, which were outside the S2 pre-write file list. Both lie inside the directory boundary that S1 authorized (`service/principal/`, task note "In Scope"). They are therefore within the authorized surface, but they were **not** listed in advance at file level.
- The S2 list named `service/Dockerfile`, `service/principal/{audit,errors}.py`, `service/tests/{test_db_privileges,test_units}.py` and `service/tests/support/{dbharness,issuer,pki}.py`, which S2 did not change. Listing more than was changed is not a boundary issue.

#### Dependencies / Do-not-touch
Unchanged from S1/S2. Migrations 001–009 stay unchanged (009 is not edited in S3), as do `web/`, `matching_math/`, ETL, media tooling, accepted contracts, frozen artifacts, receipts, every earlier report, other worktrees, existing containers, volumes, networks and the preview, and every live system. Only `dpt-u03-*` resources are created and removed.

#### Actual work and results (S3 close)
Full report: [[2026-12-06_IMP-APP-01_S3_Report]]; summary: [[2026-12-06_IMP-APP-01_S3_Summary]]; consolidated non-author review handoff: [[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]]; PR body draft: [[2026-12-06_IMP-APP-01_PR_Description_Draft_S3]].

- **Error envelope.** The S2 failure body did not conform to the frozen `Post30SafeError.v1`. The implementation was corrected and the envelope was not amended: exact fields, eight codes and messages, the frozen status mapping, a fresh 22-character `request_ref`, at most 512 B.
- **AT-08.** A compatible clarification (one 401 body whatever the cause; five causes tested). The localized views are U07's.
- **Success bodies.** PROVISIONAL, proposed in A1-3.
- **D1–D5:**

  | Direction | Outcome |
  |---|---|
  | D1 | additive record [[2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record]]; Sigstore not verified; the lock check passes in both images |
  | D2 | no supported configuration avoids the subprocess, so the exception E-SUB-1 is needed (A1-1); B-2 stays conditional |
  | D3 | PostgreSQL 16.16 source: normal path bounded; gaps (a) reduction in flight and (b) lock wait + full `post_auth_delay` reproduced; the S2 bound is withdrawn; A1-2 startup-set drain, fail-closed; experimental 8/8 |
  | D4 | retained |
  | D5 | T46 bound, packet [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]]; **not passed; C-PUBLIC-H BLOCKED** |

- **Closed tests.** T08 (g) and T36 (integrated); T45 cases f to i (accepted rule only); T47 one-to-one, 61 rows, checked by `test_t47_traceability`.
- **H1-1 to H1-7.** Rechecked: thread return − D 1.282 to 5.045 ms; acceptance strict at D; the 250 ms bound covers containment only.
- **Tests:**

  | Run | Result |
  |---|---|
  | Final `s3full2` | 236 run, 235 passed, 1 skipped, 0 failed (log `e811416c…d45a`) |
  | T29 | PASS |
  | T39 | PASS |
  | Mutations | 6/6 killed |
  | Experimental `s3wr7a` | 8/8 |

  Failing runs were preserved with their causes (report §4 and §7):
  - `s3a1it1`: premise falsified;
  - `s3db2`: harness defect and T36 approved-set defect;
  - `s3full1`: cross-module approved-set defect, fixed by seeding from the existing group members.
- **Files.** Exactly the pre-listed S3 manifest; nothing outside it.
- **Private retention.** 227 files plus a verified manifest (`5770bba1…798f`) in the Owner's private vault; path not recorded here.
- **Amendment A1.** Branch `plan/p30-u03-amendment-a1`, local commit `080706f` (5 files, docs only, PROPOSED).
- **Environment.** Only `dpt-u03-*` resources were used, and 0 were left after every run. The preview was not touched.

### Session S4 — targeted remediation of the S3 independent review (2026-12-09) — COMPLETE (as a session; verdict BLOCKED)

#### Plan / Why / Scope
Owner instruction "IMP-APP-01 S4: Targeted Remediation of Independent Review Findings" (chat, 2026-12-09; a provisional workflow instruction, not an authenticated artifact). Intake: implementation corrections are class **A** (same task, branch and future PR). The normative revisions are class **C** on the existing amendment branch `plan/p30-u03-amendment-a1` (one bounded successor revision; the reviewed `080706f` is preserved). Controlling input: the S3 consolidated independent review, verified before any edit (24653 bytes, SHA-256 `02c0ea2f1ef98631af6a0079c40d553487990585fcd9e9389d998bba0503c503`; held privately, sanitized record to follow). Review verdict: **BLOCKED** until independent closure. Owner dispositions recorded in this session: D1 retain Authlib 1.9.11; A1-1 conditional in principle; A1-2 REQUEST-REVISION; A1-3 accept the three reviewed bodies subject to the effective amendment; AT-08 confirmed (uniform 401, no timing-equivalence claim); AT-04 405 + exact `Allow` retained, method-rejection body/status policy routed through the amendment; D4 retained; T46 REQUEST-REVISION (no allowlist acceptance). Push, PR creation, merge, live database access and production mutation: **NO**.

#### Starting state (verified 2026-12-09)
`origin/main` = `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` (fetched; the stale local `main` ref was not used). Implementation worktree clean at `bd2ee78bee5565cad9179e2eccc246d1dbbbac65` (records), with code `13716b948ed267b36648f5acc31b799ca396ec29` an ancestor. Amendment worktree clean at `080706fae43e6d8e87eda3d575423e951b2eaf17`.

#### Expected changes (exact intended filenames, recorded before writing)
Implementation branch:
- **Modified source:** `service/app.py`, `service/principal/primitive.py`, `service/principal/activation.py`, `service/principal/broker.py`, `service/principal/oidc.py`, `service/principal/proof.py`, `service/principal/backchannel.py`, `database/migrations/009_application_principal.sql` (candidate migration of this task; adoption of a pre-existing role is refused).
- **Modified tests / support:** `service/tests/support/dbharness.py`, `service/tests/support/operator.py`, `service/tests/runtime_containment.py`, `service/tests/t39_driver.py`, `service/tests/test_static_startup.py`, `service/tests/test_h1_backchannel.py`, `service/tests/test_oidc_routes.py`, `service/tests/test_oidc_transactions.py`, `service/tests/test_oidc_proof.py`, `service/tests/test_error_envelope.py`, `service/tests/test_db_integrated.py`, `service/tests/test_db_rotation.py`, `service/tests/test_db_inventory.py`, `service/tests/test_db_wr7_amendment.py` (EXPERIMENTAL, non-effective), `service/tests/test_t47_irot.py`, `service/tests/test_t47_traceability.py`, `service/tests/test_units.py`, `service/tests/test_activation.py`, `service/tests/test_primitive.py`, `service/tests/test_db_admission.py`.
- **New tests / support:** `service/tests/test_s4_routes.py` (R2 route-level regressions), `service/tests/test_db_s4_runtime.py` (R1 runtime reload / refusal / G1 startup on the production-shaped path), `service/tests/support/ledger.py` (independent provisioning ledger, R6), `service/tests/allowlists/t46_candidate_s4.json` (separately bound successor candidate; the original stays unchanged).
- **Records:** this note, `00_Home/Project_Status.md`, `08_Operations/Agent_Run_Log.md`, `08_Operations/Change_Log.md`; in `08_Operations/Reports/IMP-APP-01/`: `2026-12-09_IMP-APP-01_S3_Independent_Review_Record.md` (sanitized import + finding tracker), `2026-12-09_IMP-APP-01_S4_Report.md`, `2026-12-09_IMP-APP-01_S4_Delta_Review_Handoff.md`, `2026-12-09_IMP-APP-01_PR_Description_Draft_S4.md`, `2026-12-09_IMP-APP-01_T46_Successor_Candidate_Packet.md`; `08_Operations/Summaries/IMP-APP-01/2026-12-09_IMP-APP-01_S4_Summary.md`.

Amendment branch (`plan/p30-u03-amendment-a1`):
- new `06_Engineering/Post_PR30_U03_Amendment_A1_r2.md` (successor; `Post_PR30_U03_Amendment_A1.md` unchanged);
- `07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md` (session appended);
- new `08_Operations/Reports/DPT-PLAN-011/2026-12-09_DPT-PLAN-011_Amendment_A1_r2_PR_Description_Draft.md`;
- `08_Operations/Change_Log.md`, `08_Operations/Agent_Run_Log.md`.

Any file beyond these lists will be recorded at the checkpoint, not claimed as pre-listed.

#### Finding-to-file mapping (review IDs as in the original)
| Finding | Files |
|---|---|
| R1 runtime reload, snapshot currency, refusal wiring | `app.py`, `primitive.py`, `activation.py`, `broker.py`; tests `test_db_s4_runtime.py`, `test_activation.py`, `test_primitive.py` |
| R1 cancellation, late completion, cleanup disposition | `broker.py`; tests `test_db_s4_runtime.py`, `test_db_admission.py` |
| R1 startup G1 (M1–M7), pre-existing role adoption | `broker.py`, `app.py`, `009_application_principal.sql`; tests `test_db_s4_runtime.py` |
| R2 APIRoute routing, session-end Origin + LO-02 clearing | `app.py`; tests `test_s4_routes.py`, `test_oidc_routes.py`, `test_error_envelope.py` |
| R2 callback AD-4 accounting, T11 before parse, T8→T9, disconnect | `app.py`, `oidc.py`; tests `test_s4_routes.py`, `test_oidc_transactions.py` |
| R2 PV-14 absent access token, claim-time sampling | `proof.py`, `oidc.py`; tests `test_oidc_proof.py` |
| R3 E-SUB-1 structured assertions, final-image lock | `test_static_startup.py`, `runtime_containment.py` |
| R4 W-R7 / A1-2 | amendment `Post_PR30_U03_Amendment_A1_r2.md`; experimental `support/operator.py`, `test_db_wr7_amendment.py` |
| R5 T46 comparator and successor candidate | `test_db_inventory.py`, `support/dbharness.py`, `allowlists/t46_candidate_s4.json` |
| R6 R-e, R-l, R-m, R-q, T05, T09, T17, T36, T45, T47, independent ledger | `support/ledger.py`, `test_db_integrated.py`, `test_db_rotation.py`, `test_t47_irot.py`, `test_t47_traceability.py`, `test_db_s4_runtime.py` |
| R7 H1 worker lifetime, start failure, stalled send | `backchannel.py`; tests `test_h1_backchannel.py` |
| R8 merge order | records only |
| R9 records, validator baselines | records only |

#### Actual work (S4)
- **Code checkpoints (local):** `ed35f192837124d04b20e00084a689b98268b1b5` (R1, R2, R3, R5, R6, R7) → `1eae6b9c03167b2786d73879c40275df8d806683` (G1 controls leave no catalog residue; T19 regression found in `s4db3`) → `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` (U03-T09 limits test; the mis-named revocation test renamed to LO-02).
- **Files beyond the opening list** (recorded, not pre-listed): `tests/esub1_probe.py`, `tests/support/fence_a1r2.py`, `tests/test_db_wr7_a1r2.py`, `tests/test_db_t46_s4.py`, `tests/allowlists/t46_candidate_s4.json`. Listed but not modified: `test_activation.py`, `test_primitive.py`, `test_oidc_routes.py`, `test_db_rotation.py`, `test_t47_irot.py`, `support/operator.py`.
- **Amendment:** `Post_PR30_U03_Amendment_A1_r2` (amendment branch) on `plan/p30-u03-amendment-a1` (A1 `080706f` unchanged), PROPOSED; nothing normative from it implemented.
- **Final image pair** (LF-exact export of `d2a5adb`, byte-compared with Git): runtime `sha256:7ca8a74935455614756d6729baa4ebb6a9c66c362ed314947d0db00f25ab74c5`, test `sha256:1fe1a34a8466fd3e95785fa566a74af9524354f9b4a2598ed67600697ba35c17`.

#### Tests and evidence (exact)
- Final full suite on the test image, no mounts: 281 run, OK, 2 skipped (run `s4final2`).
- E-SUB-1 probe: identical output in both images (`9b9fd143…1cda`). Installed set = lock in both. T29 OK (`8de019ae…ad75`). T39 PASS, 10 asserted negative cases (`40e9383c…fd2c`).
- RED/GREEN retained: R2 routes `red2` → `green2`; offline `off1` → `off2` (255 OK, 57 skipped); H1 `r7red2` → `r7green3` (24 OK); T10 `s4db1`/`s4t10a` → `s4t10b`/`s4t10c`; T19 residue `s4db3` → `s4rt5`; T09 mapping → `s4rt7`. Hashes in the S4 report §6.
- A1 r2 experiment (non-effective): `s4a1r2a` 5/5 OK; repeated in `s4db3`.
- Validator (read-only replay): main 2, S3 records 41, A1 35; S4: 41 (implementation records: the same 2 inherited plus 39 pre-existing JSON wiki targets as at `bd2ee78`) and 35 (A1 r2: the same 2 plus 33 as at `080706f`); 0 secret-pattern candidates.

#### Failures and corrections found in S4 (author)
- The T10 test assumed a 1 ms acknowledgement bound simulates non-acknowledgement. It does not: the statement timeout is capped at the remaining deadline, so the server can end the query within 1 ms. The test now uses an operation that outlives the bound.
- The M3 G1 control left an explicit default database ACL (T19 `database_acl`).
- The S4 test named T09 tested LO-02, not the U03-T09 limits.
- A first image build from `git archive` honoured `core.autocrlf` (CRLF files) and was discarded.

#### Environment
Only `dpt-u03-<runid>` projects and `dpt-u03-svc:*` tags were used; 0 containers, volumes and networks were left after each run. Preview, project database, live credentials and unrelated containers were untouched.

#### Remaining / next action
See Handoff (S4).

### Session S5 — focused runtime closure and A1 r3 (2026-12-14) — COMPLETE (as a session; verdict BLOCKED)

#### Plan / Why / Scope
- **Instruction:** Owner instruction "IMP-APP-01 S5: Focused Runtime Closure and A1 r3" (chat, 2026-12-14; provisional, not an authenticated artifact). Finding-driven remediation of the S4 focused independent delta review (Codex; original 24,397 bytes, SHA-256 `f271df2d…130a`, held privately, unmodified).
- **Lane A (class A):** R1-a generation-bound refusal; R2 callback teardown; coverage T08, T11, T15, T36 (genuine process restart) and T39.
- **Lane B (class C):** the single bounded successor A1 r3 on the amendment branch.
- **Owner directions:**
  - A1-1 ACCEPT (r2 wording).
  - A1-2 REQUEST-REVISION.
  - A1-3 ACCEPT (byte-identical).
  - AT-08 uniform 401 kept.
  - AT-04: 405, exact `Allow` and the closed JSON `invalid_request` envelope, through a versioned annex; not implemented ahead of the merge.
  - Authlib 1.9.11, PKCE-only, kept.
  - T46: no allowlist acceptance.
- **Not allowed:** push, PR, merge, live DB, production.

#### Starting state (verified 2026-12-14)
- `main` `31fe9ab`.
- Implementation: code `d2a5adb`, records `43357d4`, clean.
- Amendment: A1 r2 `4d1da2e`, clean.
- Review hash checked twice.

#### Expected changes
**Process deviation:** no intended-filename record was made before the Lane A edits. The actual files are listed in the S5 report §3, after the fact.

#### Actual work (S5)
- **Code checkpoint (local):** `92f0d5636fe3083606208b472b4e15a7a78f131a` (parent `43357d4`), 18 files.
- **R1-a:**
  - the refusal hook and `Authority.stop_binding` take the snapshot and act only when it is current (`ActivationManager.stop_connections_for`);
  - a snapshot superseded during the awaited checks raises `_Superseded`;
  - stale refusals are recorded in `Broker.stale_refusals` and stop nothing.
- **R2:**
  - `CallbackControl(live, issued)`;
  - every unpublished exit clears `live` and revokes an issued, unpublished session;
  - shielded, bounded drain of the child and the watcher;
  - an enclosing cancellation propagates.
- **Coverage:**
  - `test_db_s5_runtime` (T08, T17);
  - `test_s5_callback_teardown` (T40/T41);
  - `test_db_s5_coverage` (T11: M2 negatives for L and G; G1 upper bound at every migration prefix; observation P-1);
  - `test_db_s5_restart` with `support/t36_child.py` (T36: real process, SIGKILL at 15 boundaries);
  - `test_db_t15_sweep` with `support/t15.py` (T15: 78 negative tests inspected, 0 matches);
  - per-case T39 inspection;
  - `test_db_t46_s5` with the independent expected surface (T46 BLOCKED).
- **Experimental (kept distinct):** `support/fence_a1r3.py`, `test_db_wr7_a1r3.py`.
- **Amendment:** `Post_PR30_U03_Amendment_A1_r3` (amendment branch), commit `d73746f3a7281aed100036a6bffda2c576da0b30`, blob `4d0b9336…92a2`, PROPOSED. Nothing normative from it is implemented.
- **Final image pair** (LF-exact export of `92f0d56`, byte-compared with Git): runtime `sha256:86394fa7b2889ab8c1fe05ed9b22902811868c86a4386adb7826574bcf7d5c9a`, test `sha256:e4f02b677c3795083ec5a714d30562ebb7adfe4d55bfbfbe232e7e64b83f5ec4`.

#### Tests and evidence (exact)
- RED against `d2a5adb` → GREEN:
  - R2 `s5red-teardown-2` (failures 3) → `s5green-teardown-2` (5 OK);
  - R1-a `s5red-supersession` (failures 4) → `s5green-supersession` (4 OK).
- Regression with mounts: `s5reg-mount`, 295 run, OK, 2 skipped.
- Final full suite: 304 run, OK, 2 skipped (run `s5final`, `be19fdd7…176c`).
- E-SUB-1: identical in both S5 images and to S4 (`9b9fd143…7cda`).
- T29: OK (`8de019ae…ad75`).
- Installed set = lock: 17 OK.
- T39: PASS, 18 requests, per-case inspection (18), 0 per-case failures (`428eca41…6b90`).
- H1: strict rejection at D.
- A1 r3 experiment (non-effective):
  - `s5a1r3b` 5/5;
  - the failed run `s5a1r3a` is retained.
- Validator: implementation 41, amendment 35 (both at baseline); 0 secret-pattern candidates.

#### Failures and corrections found in S5 (author)
- The first RED teardown run errored on a harness patch of a constant absent from the reviewed code. The harness was corrected.
- T11:
  - `has_sequence_privilege` on a TOAST relation (CASE guard);
  - the raw-EXECUTE assertion found P-1 (PUBLIC-default EXECUTE on `dpt_guard` at 005–006, unreachable). The assertion was corrected to the reachable set, as G1 states.
- T36: wrong expectation of the held count.
- T15: the per-test approved set lacked earlier provisioned members. The sweep now runs per class, with the ledger-widened oracle.
- `s5reg-mount`: the private wrapper was edited during the run, so teardown was skipped. Teardown was done by hand, and 0 resources remained.

#### Environment
- Only `dpt-u03-<runid>` projects and `dpt-u03-svc:*` tags were used.
- 0 containers, volumes and networks remained after each run.
- The preview, the project database, live credentials and unrelated containers were untouched.

#### Remaining / next action
See Handoff (S5).

### Session S6 — split amendment delivery and focused closure (2026-12-14/15) — COMPLETE (as a session; verdict BLOCKED)

**Instruction:** the Owner's "IMP-APP-01 S6: Split Amendment Delivery and Focused Closure" (chat; a provisional workflow instruction).
- **Authorized:** local Git, one new docs branch, Obsidian, implementation in the accepted disposable scope, disposable tests, private evidence.
- **Not authorized:** push, PR, merge, live database, production mutation, any live procedure.

**Start:** `780f58a` (this branch), `d73746f` (amendment branch); origin `main` verified at `31fe9ab`. Intended filenames were recorded privately before the first edit in each worktree, with errata 1 and 2 also recorded before their edits.

**Review import:** the S5 focused independent delta review (29,762 bytes, `440242c8…589c`, verified twice, unmodified) → [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]]. R1-a is CLOSED by the review, and every other blocker is preserved.

**Scope A (`plan/p30-u03-a1-core`, `d21dcb8`):** A1-core carries A1-1, A1-3 and AT-04-M1 r3, each byte-equal to A1 r3, plus IDX-1. It adds 4 files and modifies 4, append-only, on `31fe9ab`; the validator shows 0 new errors. The split is recorded in that branch's PR Workstream Index. PROPOSED.

**Scope B (`plan/p30-u03-amendment-a1`, `8e7cf88`):** W-R7 BLOCKED, based on REL_16_16 sources and disposable experiments E1–E7. The record requests Owner decisions OD-W7-1 (R8 trust boundary, with a compare-and-set R8) and OD-W7-2 (recovery order, with a two-role resolution). A1, A1 r2 and A1 r3 are unchanged.

**Scope C code:**
- `82683c0`:
  - R2: publication is bound to the completed ASGI send, and the unpublished issued session is revoked in the outermost `finally`;
  - the disconnect drain is bounded;
  - T11 per-prefix G/L;
  - T15 derived population and response oracle;
  - T39 persisted-log predicate and 16 cases.
- `7b8eb85`: test-only T26 lock cleanup (incident in the report §9.1).

**Evidence (author):**
- C1: RED on the S5 code (9 run, 7 failures) → GREEN (9 OK). No-DB regression: 213 OK, 1 skip.
- T11 `s6t11c`: 4 run, OK, 1 skip (CONTRACT-OPEN raw M6).
- T15 `s6t15a`: 271 tests, 136 error responses, 0 violations.
- T39 on S6b: PASS (34 cases, 25 asserted).
- T46: OCI descriptor chain verified (index `ce811508…c37a` → amd64 manifest `e8a79607…2f84` → config `a026aff7…2b82`).
- S6b pair: runtime `02a2e856…2fd7`, test `68ad7f77…a0a1`. E-SUB-1 `9b9fd143…7cda` (identical). T29 OK. Static startup 17 OK.
- Full suite `s6bfinal`: 319 run, OK, 3 skipped, 1,054.5 s.
- H1 strict at D.
- The first full run `s6final` (1 error, T26) is retained.

**Failures and corrections (author):**
- T11 first run: unsorted `array_agg` (fixed in `measure()`).
- Launcher v2 peer authentication (v3 uses `docker exec -u postgres`).
- E1 quoting (re-run separately; the original kept).
- A1-core IDX-1 wording: three cells, not two (amended before publication).
- T26 isolation exposed by the derived T15 population (`7b8eb85`).

**Environment:** only `dpt-u03-<runid>` projects and `dpt-u03-svc:*` tags were used, with 0 resources left after each run. Each run had its own read-only launcher copy, and none was edited during a run. No preview, project database, live credential or unrelated resource was touched.

#### Remaining / next action
See Handoff (S6).

### Session S7 — remaining W-R7 and implementation closure (2026-12-15) — COMPLETE (as a session; verdict BLOCKED)

**Instruction:** the Owner's "IMP-APP-01 S7: Remaining W-R7 and Implementation Closure" (chat, 2026-12-15), mode TARGETED REMEDIATION.
- **Authorized:** local Git, Obsidian, disposable tests, private evidence.
- **Not authorized:** push, PR, merge, live database, production mutation, self-certification.
- **Owner selections:** OD-W7-1 (a) and OD-W7-2 (i), for design and disposable validation only.

**Start:**
- Scope B `8e7cf88`;
- Scope C code `82683c0`, image source `7b8eb85`, records `f09936d`;
- remote `main` `31fe9ab`;
- PR #41 OPEN and Draft, not merged.

Intended filenames were recorded privately before any edit, with errata 1 (the T39 path) and 2 (`test_oidc_proof.py`) each recorded before its edit.

**Work and evidence:** [[2026-12-15_IMP-APP-01_S7_Report]] (summary [[2026-12-15_IMP-APP-01_S7_Summary]]).
- **Review import:** [[2026-12-15_IMP-APP-01_S6_Split_Independent_Review_Record]].
- **C1 (`1e28c09`):** one absolute cleanup cutoff.
  - RED `c1-red2` on the S6 code: 0.704 s and 0.953 s against 0.55 s.
  - GREEN `c1-green`: 0.402 s, child alive, 0 issuance.
  - No-DB regression: 217 OK, 1 skipped.
- **T15, T36, T39 (`3089b9c`) and T11 (`17b5e33`):** test-only. The failed `t11a` (a wrong `template1` expectation) is retained, then corrected from `initdb.c`.
- **Incident:** the first final run `s7final` had 1 FAIL in `test_signature`, a pre-existing flaky tamper, about 1 in 256. A probe found 6 of 1 600 no-op tampers, all verified. The test-only fix is `d558839`; the GREEN control found 0 of 1 600.
- **Final S7b pair** from `d558839`: runtime `f2a62717…`, test `65738d57…`.
  - `s7bfinal`: **330 run, OK, 3 skipped**, log `66b1baa2…c199`.
  - Parity exact (16 and 70 files).
  - E-SUB-1 `9b9fd143…` and T29 `8de019ae…`, identical to S6.
  - Static start-up with lock: 17 OK.
  - T39 PASS.
- **T46:** [[2026-12-15_IMP-APP-01_S7_T46_Allowlist_Review_Package]], fixture `1cb9289` (not part of the images). Source-defined membership equals `153d8c73…`. Equality is not approval; T46 and C-PUBLIC-H stay BLOCKED.
- **Scope B:** A1 r4 `26de430`, disposable `wr7-exp2` E-a to E-e. W-R7 BLOCKED.
- **M6-PX:** `6d1ac80`.

**Handoff:** [[2026-12-15_IMP-APP-01_S7_Review_Handoff]].

**Deviations:**
- The intended `test_s6_callback_publication.py` tightening was not made; the new C1 module covers the bound.
- `07_Delivery/Backlog.md` was not changed: it has no IMP-APP-01 row, and S3 to S6 never used one.
- `test_oidc_proof.py` was edited under erratum 2.

**Environment:** only `dpt-u03-*` projects and tags, plus one `--network none` render container, were used. 0 resources were left. Each run used its own read-only launcher copy, and none was edited during a run. No live database, credential, push, PR or merge.

#### Remaining / next action
See Handoff (S7).

### Session S8 — post-A1-core integration, conformance and successor images (2026-12-16) — COMPLETE (as a session; verdict BLOCKED)

**Instruction:** the Owner's "Integrated Development Continuation: Post-PR42" (chat, 2026-12-16), topic B, mode INTEGRATED_DEVELOPMENT. Class **A** (continuation; same branch, no PR).
- **Authorized:** local Git, Obsidian, disposable tests and images, private evidence, non-author review preparation.
- **Not authorized:** push, PR, merge, live database or Keycloak, real users or credentials, production mutation, migrations 001–008, W-R7 or M6-PX semantics. Previous one-time publication exceptions have expired (`AGENT_CREDENTIAL_REQUIRED`).

**Start:** branch head `11d5d96` (S7 records), clean. Remote `main` `6c60de3` = the PR #41 merge (A1-core **effective**). PR #42 OPEN, Draft, head `ebab200`.

**Plan and expected evidence:** integrate `main`; A1-core conformance by targeted TDD (fix only genuine defects); completion matrix; successor images with parity, E-SUB-1, T29, static start-up, full disposable suite and T39; non-author review preparation. **Do not touch:** migrations 001–008, W-R7 and M6-PX semantics, T46 allowlist, other workstreams.

**Work and evidence:** [[2026-12-16_IMP-APP-01_S8_Report]] (summary [[2026-12-16_IMP-APP-01_S8_Summary]]).
- **B1 merge `cd7e980`:** log-only conflicts, both sides kept, 0 lines lost; no `service/` or `database/` change.
- **B2 `e8a0452`:** new `test_a1_core_conformance.py` (9 tests); comment and docstring updates only in `app.py` and `test_error_envelope.py`. The implementation already conformed; **no behaviour defect**. RED: the first run had 6 subtest failures from a **test-input defect** (a body on a non-auth path correctly gives the structural 400), retained. GREEN 9 OK. Mutation controls M1–M3 each detected.
- **B2 strengthening `b844061` (`b84406117c142d08c5e3937d23c47b40d8e8a595`), test file only:** fixes review findings R-02 to R-05. Recording spies prove that nothing is parsed before a 405 or a structural 400. The same malformed inputs are observed under the right method. Test-local literal oracles replace production values. Oversized aggregate headers and `content-encoding` are added. Mutation controls: the new tests kill 8 of 8 seeded mutants; the `e8a0452` tests kill 1 of 8.
- **B3:** completion matrix (report §5). No defect; no implementable item outside the contract-blocked set.
- **B4:** S8 pair from `e8a0452`: runtime `071c5b52…955a`, test `a4a54570…632d`. Parity 16 and 73 files. E-SUB-1 `9b9fd143…` and T29 `8de019ae…`, both byte-identical to S7. Static start-up 17 OK. Full suite `s8final`: 339 OK (skipped = 3), exit 0.
- **B4 successor pair (s8b, from `b844061`):** runtime `91a42abf…f015`, test `087ec2be…79d3`. The runtime differs from S8 only by its build attestation: platform manifest, config and 11 layers are equal. Parity: 16 and 73 files. E-SUB-1 and T29 are byte-identical to S8. Static start-up 17 OK; A1-core 9 OK. Full suite `s8bfinal`: **339 OK (skipped = 3), exit 0**, 0 resources left. T39 running container: PASS (34 cases, no failure, no sensitive value, 0 left).
- **Review:** OpenAI Codex (`gpt-5.6-sol`, read-only) reviewed `e8a0452` from an author-assembled bundle. Verdict **REJECT** on the proof, not on the implementation: R-01 MAJOR, R-02 MAJOR, R-03 MAJOR, R-04 MINOR, R-05 MINOR. R-02 to R-05 are fixed in `b844061`. R-01 (the A1-core header still says PROPOSED) gets no change, because the merged A1-core file may not be modified. Author-commissioned, non-author model; not an independent review, not B-2. `b844061` and s8b are unreviewed; see [[2026-12-16_IMP-APP-01_S8_Review_Handoff]].

**Deviations:**
- The first conformance run failed on a test-input defect; it is retained as evidence.
- The review-driven strengthening added a second code checkpoint and a second image pair (s8b) in the same session.
- No source behaviour was changed.

**Environment:** only `dpt-u03-*` projects, containers and tags. At the end: 0 `dpt-u03` containers, networks or volumes; image tags are kept as evidence. No live database, credential, push, PR or merge.

#### Remaining / next action
See Handoff (S8).

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-04_IMP-APP-01_S1_Report]] | S1 | recorded in the S1 records commit | PUBLIC_SAFE |
| [[2026-12-04_IMP-APP-01_S1_Summary]] | S1 | recorded in the S1 records commit | PUBLIC_SAFE |
| [[2026-12-04_IMP-APP-01_PR_Description_Draft]] | S1 | recorded in the S1 records commit | PUBLIC_SAFE (draft, unpublished) |
| [[2026-12-04_IMP-APP-01_Independent_Review_Handoff]] | S1 | recorded in the S1 records commit | PUBLIC_SAFE (review not commissioned) |
| [[2026-12-05_IMP-APP-01_S2_Report]] | S2 | recorded in the S2 records commit | PUBLIC_SAFE |
| [[2026-12-05_IMP-APP-01_S2_Summary]] | S2 | recorded in the S2 records commit | PUBLIC_SAFE |
| [[2026-12-05_IMP-APP-01_PR_Description_Draft_S2]] | S2 | recorded in the S2 records commit | PUBLIC_SAFE (draft, unpublished; supersedes the S1 draft for publication) |
| [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]] | S2 | recorded in the S2 records commit | PUBLIC_SAFE (review not commissioned) |
| [[2026-12-06_IMP-APP-01_S3_Report]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE |
| [[2026-12-06_IMP-APP-01_S3_Summary]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE |
| [[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE (review not commissioned; supersedes the S1/S2 handoffs for commissioning) |
| [[2026-12-06_IMP-APP-01_PR_Description_Draft_S3]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE (draft, unpublished; supersedes the S2 draft for publication) |
| [[2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE |
| [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]] | S3 | recorded in the S3 records commit | PUBLIC_SAFE (candidate; not reviewed) |
| [[2026-12-09_IMP-APP-01_S3_Independent_Review_Record]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE (sanitized import of the S3 review; the original is held privately) |
| [[2026-12-09_IMP-APP-01_S4_Report]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE |
| [[2026-12-09_IMP-APP-01_S4_Summary]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE |
| [[2026-12-09_IMP-APP-01_S4_Delta_Review_Handoff]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE (delta review not commissioned) |
| [[2026-12-09_IMP-APP-01_PR_Description_Draft_S4]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE (draft, unpublished; supersedes the S3 draft) |
| [[2026-12-09_IMP-APP-01_T46_Successor_Candidate_Packet]] | S4 | recorded in the S4 records commit | PUBLIC_SAFE (candidate; not reviewed) |
| [[2026-12-14_IMP-APP-01_S4_Focused_Delta_Review_Record]] | S5 | recorded in the S5 records commit | PUBLIC_SAFE (sanitized import and finding tracker of the S4 focused delta review; the original is held privately) |
| [[2026-12-14_IMP-APP-01_S5_Report]] | S5 | recorded in the S5 records commit | PUBLIC_SAFE |
| [[2026-12-14_IMP-APP-01_S5_Summary]] | S5 | recorded in the S5 records commit | PUBLIC_SAFE |
| [[2026-12-14_IMP-APP-01_S5_Delta_Review_Handoff]] | S5 | recorded in the S5 records commit | PUBLIC_SAFE (delta review not commissioned) |
| [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]] | S6 | recorded in the S6 records commit | PUBLIC_SAFE (sanitized import and finding tracker of the S5 focused delta review; the original is held privately) |
| [[2026-12-14_IMP-APP-01_S6_Report]] | S6 | recorded in the S6 records commit | PUBLIC_SAFE |
| [[2026-12-14_IMP-APP-01_S6_Summary]] | S6 | recorded in the S6 records commit | PUBLIC_SAFE |
| [[2026-12-14_IMP-APP-01_S6_Review_Handoff]] | S6 | recorded in the S6 records commit | PUBLIC_SAFE (delta review not commissioned) |
| [[2026-12-15_IMP-APP-01_S6_Split_Independent_Review_Record]] | S7 | recorded in the S7 records commit | PUBLIC_SAFE (sanitized tracker of the S6 split review; the original is held privately) |
| [[2026-12-15_IMP-APP-01_S7_Report]] | S7 | recorded in the S7 records commit | PUBLIC_SAFE |
| [[2026-12-15_IMP-APP-01_S7_Summary]] | S7 | recorded in the S7 records commit | PUBLIC_SAFE |
| [[2026-12-15_IMP-APP-01_S7_Review_Handoff]] | S7 | recorded in the S7 records commit | PUBLIC_SAFE (review not commissioned) |
| [[2026-12-15_IMP-APP-01_S7_T46_Allowlist_Review_Package]] | S7 | recorded in the S7 records commit | PUBLIC_SAFE (review package; not an allowlist decision) |
| [[2026-12-16_IMP-APP-01_S8_Report]] | S8 | recorded in the S8 records commit | PUBLIC_SAFE |
| [[2026-12-16_IMP-APP-01_S8_Summary]] | S8 | recorded in the S8 records commit | PUBLIC_SAFE |
| [[2026-12-16_IMP-APP-01_S8_Review_Handoff]] | S8 | recorded in the S8 records commit | PUBLIC_SAFE (review not commissioned) |

## Latest Git Checkpoint / SHA

Branch `feat/p30-u03-disposable-principal`: `0dde7f0` (task note) → `4707e2d` (primitive, H1, lock) → `3943488` (migration 009, broker, DB tests) → `debefcb` (activation tests) → the S1 records commit (`f4d4adc`, then `7c64ac6`) → `0459555` (S2 opening) → `c9b7045` (S2 code) → `934b821` (S2 records) → `23251d3` (S3 opening) → **`13716b9`** (S3 code; `13716b948ed267b36648f5acc31b799ca396ec29`) → the S3 records commit (`bd2ee78`) → `685bc5b` (S4 opening) → `ed35f19` → `1eae6b9` → **`d2a5adb`** (S4 code; `d2a5adb45eb7d82709cc56cc41b9ae677707ade5`) → the S4 records commit (`43357d4`) → **`92f0d56`** (S5 code; `92f0d5636fe3083606208b472b4e15a7a78f131a`) → the S5 records commit (`780f58a`) → **`82683c0`** (S6 code; `82683c05bb0c87edd9c89bb8db73ba483b588d88`) → **`7b8eb85`** (S6 test-only fix; `7b8eb851c5ed0c20722aa6e57aff88304a122d81`) → the S6 records commit (this note; see `git log`). Nothing is pushed. Separate amendment branch `plan/p30-u03-amendment-a1`: `080706f` (A1, parent `31fe9ab`) → `4d1da2e` (A1 r2) → `d73746f` (A1 r3) → `8e7cf88` (W-R7 S6 status and Owner decision), not pushed. Separate A1-core branch `plan/p30-u03-a1-core`: `d21dcb8` (parent `31fe9ab`), not pushed. *(S7)* Then `1e28c09` (C1) → `3089b9c` (T15, T36, T39) → `17b5e33` (T11) → `d558839` (test fix; S7b image source) → `1cb9289` (T46 fixture) → the S7 records commit (see `git log`), not pushed. Amendment branch: `26de430` (A1 r4), not pushed. New M6-PX branch `plan/p30-u03-m6-prefix-exception`: `6d1ac80` (parent `31fe9ab`), not pushed. A1-core is now published as Draft PR #41 (head `d21dcb8`, not merged). *(S8)* The Owner merged PR #41 on 2026-12-15 (`6c60de3`). Then `cd7e980` (merge of `main` `6c60de3`) → **`e8a0452`** (A1-core conformance; S8 image source; `e8a04529201ea45fa2a4898ce9e61802812234da`) → **`b844061`** (review-driven test strengthening; s8b image source; `b84406117c142d08c5e3937d23c47b40d8e8a595`) → the S8 records commit (see `git log`), not pushed. The W-R7 successor branch `plan/p30-u03-wr7-standalone` (r8 `bf7e9bc`, records `8539032`) and the M6-PX branch (`b6408ef` merge, `5f31489` r2, `16fae18` r3, records `d6cb227`) are recorded under DPT-PLAN-011.

## Handoff / Next Action

ACCEPTANCE PENDING. No receipt has been written (one immutable receipt per task, written only at acceptance).

*(S8, 2026-12-16; supersedes the S7 list below, which stays as history.)* Open items, in the shortest delivery order:

1. **Review:** commission an independent review of `b844061` and the s8b image pair ([[2026-12-16_IMP-APP-01_S8_Review_Handoff]]). It is also the B-2 image-bound review.
2. **Owner decisions:** OD-W7-3 to OD-W7-7 (W-R7 successor r8); M6-PX r3; the T46 allowlist disposition. C-PUBLIC-H stays BLOCKED until then.
3. **After the W-R7 successor is effective:** T45, the amended T47 (62 rows) and the interrupted-R8 restart cases on this branch. **After M6-PX is effective:** NC-M6PX-1..20 and the raw M6 assertion.
4. Then an implementation review and acceptance-image binding (B-2), and the single final receipt at acceptance.
5. Publication: a publishing identity under `DEVELOPMENT_WORKFLOW.md` §5.6, or a fresh bounded Owner exception, for the Draft PRs.

*(S7, 2026-12-15; supersedes the S6 list below, which stays as history.)* Open items, in the shortest delivery order:

1. **A1-core:** the Owner reviews and merges Draft PR #41. Then the Scope A integration (instruction §9), and the rebase of the amendment branch to drop A1-1, A1-3, AT-04-M1 and IDX-1.
2. **S7 review:** commission the independent review ([[2026-12-15_IMP-APP-01_S7_Review_Handoff]]) of the S7 Scope C code, A1 r4 and M6-PX.
3. **Owner decisions:**
   - PB-1, PB-2 and PB-3 (W-R7; C-PROV);
   - M6-PX (raw M6);
   - the T46 allowlist disposition, on the review package. C-PUBLIC-H stays BLOCKED until then.
4. **After the amendments are effective:** AT-04-M1 conformance, T45, the amended T47, and the interrupted-R8 restart cases. Then an implementation review and acceptance-image binding (B-2).
5. Publication authorization for the Draft PRs.


*(S6, 2026-12-15; supersedes the S5 list below, which stays as history.)* Open items, in the shortest delivery order:

1. An exact-scope independent review of A1-core (its handoff is on `plan/p30-u03-a1-core`), then the Owner's publication authorization and merge. After the merge, rebase the amendment branch and drop its copies of A1-1, A1-3 and AT-04-M1 r3.
2. The Owner's decisions OD-W7-1 and OD-W7-2 (W-R7 status record on the amendment branch). Then a bounded W-R7 revision and its independent review. A1-2 stays BLOCKED until then.
3. Commission the independent delta review of the S6 code ([[2026-12-14_IMP-APP-01_S6_Review_Handoff]]). Also: T36 separate restart boundaries, and the raw-M6 contract reading under ordinary governance.
4. After the amendments are effective: AT-04-M1 conformance, T45, the amended T47, and the interrupted-R8 restart cases. Then an implementation review.
5. T46: an independently bound exact built-in membership, then the allowlist disposition. T46 and C-PUBLIC-H stay BLOCKED.
6. Publication authorization for the Draft PRs.

*(S5, 2026-12-14; historical.)* Open items, in the shortest delivery order:

1. Commission the independent delta review ([[2026-12-14_IMP-APP-01_S5_Delta_Review_Handoff]]) of A1 r3 and of the S5 code. The verdict stays BLOCKED until then.
2. The Owner's disposition and merge of A1 r3, or of a separately delivered A1-1 / A1-3 / AT-04-M1 r3 if the Owner chooses that split. No split is made without the Owner.
3. Once the amendment takes effect, align the implementation with it: AT-04-M1 r3 conformance, W-R7 r3 in production, T45 and the 62-row T47. Then an independent review of the implementation.
4. T46 and C-PUBLIC-H stay BLOCKED; no allowlist is accepted.
5. Publication authorization for the Draft PRs.

*(S4, 2026-12-09; historical.)* Open items:

1. Commission the independent delta review ([[2026-12-09_IMP-APP-01_S4_Delta_Review_Handoff]]) of the S4 code and of A1 r2. The review verdict stays BLOCKED until then; author verification is not closure.
2. After that review, the Owner's dispositions on A1 r2 (A1-1, A1-2 with the C-PROV fence-role item, A1-3, AT-04-M1) and a publication decision for the amendment Draft PR, then the Owner's merge.
3. After the amendment is effective: integrate it, then the authorized disposable verification the review lists (genuine T36 process restart, complete T45 and the 62-row T47, the AT-04-M1 body policy if adopted).
4. T46 successor candidate review ([[2026-12-09_IMP-APP-01_T46_Successor_Candidate_Packet]]); C-PUBLIC-H stays BLOCKED regardless.
5. Publication authorization for the implementation Draft PR ([[2026-12-09_IMP-APP-01_PR_Description_Draft_S4]]), after the amendment.

*(S3, 2026-12-06; historical.)* Open items:

1. Commission the non-author review ([[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]]): the branch and Amendment A1. The author cannot accept its own work.
2. Owner dispositions on Amendment A1: A1-1 E-SUB-1 (then B-2); A1-2 W-R7 (A1) with W fixed at C-PROV; A1-3 the success-schema names. AT-08 and D1 are notes only.
3. T46 candidate review; C-PUBLIC-H stays BLOCKED until then.
4. Publication authorization for the implementation Draft PR ([[2026-12-06_IMP-APP-01_PR_Description_Draft_S3]]) and, separately, for the amendment Draft PR.

*(S2, 2026-12-05; historical.)* Open items:

1. Commission the independent review ([[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]]); the author must not review.
2. Owner decision D2: ADR r4 §4.6 exception E-SUB-1 (docs-only amendment).
3. Owner decision D3: the W-R7 (ii) amendment, which C-PROV must adopt before any live use.
4. T46 candidate review; C-PUBLIC-H stays BLOCKED until then.
5. The provisional names (success schemas, the callback failure status) and the error-envelope conformance question.
6. Close the PARTIAL tests (T08 (g), T36 integrated restarts, T45 remaining cases, T47 row mapping) in a later session on this branch.
7. A separate publication authorization for the Draft PR ([[2026-12-05_IMP-APP-01_PR_Description_Draft_S2]]).

*(S1 list, historical)* Owner decisions needed:

1. The Authlib pin (1.9.10 → 1.9.11?) before any OIDC work.
2. The psycopg `ldconfig` subprocess against ADR §4.6.
3. The IV-1 finding on W-R7 (ii) (C-PROV).
4. The statement and lock timeouts (3 s and 1 s reused from the read profile).
5. Review of the T46 allowlist candidate.

Then:

- commission the independent review ([[2026-12-04_IMP-APP-01_Independent_Review_Handoff]]);
- give a separate publication authorization for the Draft PR ([[2026-12-04_IMP-APP-01_PR_Description_Draft]]);
- continue in later sessions on the same branch: the OIDC part, T36, T39 and the integrated rotation cases.

No later roadmap unit is eligible: U04 needs U01 and U02; U05 and U08 need U04.

## Session S9 (2026-12-19): independent review remediation

**Authority:** Owner instruction "DoomParfum By TK — Integrated Development S9: Independent Review Remediation" (Topics A, B, E, G, H). **Classification:** B (defect and evidence remediation inside the accepted contracts; same task, branch and future PR).

**Start:** `10e633e` (S8 records on `b844061`).

**Input:** the Post-PR42 consolidated independent technical review, held privately and unchanged. Backend BLOCKED; B-2 and T46 INSUFFICIENT EVIDENCE.

**Work:**
- `54be518df114482fda6a95ddb5b4bed571cfcc04` fixes findings 1–5: AD-4 admission order, broker absolute deadline, PH-8/PH-10 on expiry, AT-16 terminal retention, exact M7 value. RED on `10e633e`: 14 failures, 3 errors. Also in this commit:
  - S9 tests;
  - the T46 per-prefix oracle and candidate;
  - B-2 probes `b2_closure_probe.py` and `fips_probe.py`;
  - T39 stack driver.
- `4bee6a820b6cecc6c665e5bf2c812f45a0d780ac` (test-only): T39 driver fixes and log-oracle controls.

**Final images `s9b`** (source `4bee6a8`, 92 files, 0 CR):
- runtime `sha256:b5d8952476234c256d5a10957ca4216c2a68bf7918406a7a40a9cfd1874c89c0`;
- test `sha256:0cbc6b577b6221cece5ee6197abfbe256b9d10e439ea06872b3150bb04c01cb9`;
- the runtime platform manifest `bd559184…5e87483` is identical to `s9a` (`54be518`).

**Evidence (s9b):**
- full suite 406 OK, skipped = 3;
- parity 16/16 runtime and 84/84 test;
- E-SUB-1 and T29 unchanged and passing;
- static start-up with the lock 17 OK; A1-core 9 OK; mutation 8/8;
- FIPS `non_fips`; B-2 closure `ok`;
- T39 phase 1 PASS and phase 2 PASS.

B3 was re-verified on 2026-12-19. No pin changed, and the Owner pin decisions are raised in the report §6.4.

**T46:** all prefixes equal the independent expectation, and 10/10 controls are detected. Candidate `t46_candidate_s9.json`, content SHA-256 `94da9411e65aba4d4e2c1b476410c9ebf06abcb5ecdab9a195c5c3a73bf94e33`. **Not accepted.**

**Gates:** U03 acceptance BLOCKED. B-2 and B-3 not promoted. T46 and C-PUBLIC-H BLOCKED. W-R7 and raw M6 contract-blocked. U05–U07 not authorized. Migrations 001–008, the lock and the Dockerfile unchanged.

**Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.

**Records:** [[2026-12-19_IMP-APP-01_S9_Report]] (with the per-finding reconciliation and roadmap), [[2026-12-19_IMP-APP-01_S9_Review_Handoff]], [[2026-12-19_IMP-APP-01_S9_Summary]], [[2026-12-19_S9_Publication_Authorization_Packet]].

**Next action:**
1. Independent delta review at `4bee6a8` with the `s9b` images.
2. Owner pin decisions.
3. Decision PUB-S9 (publication).

## Session S10 (2026-12-20): integrated continuation

**Authority:** Owner instruction "DoomParfum By TK — S10 Integrated Continuation" (§1–§4, §7–§11). **Classification:** B: delta-review remediation inside the accepted contracts, on the same task, branch and future PR.

**Start:** records `e4dd574` on code `4bee6a8`. `main` `6c60de3`. Original review preserved: 51,166 bytes, `7a59248d…d7fb`.

**Reviews:** two rounds by fresh Codex sessions, read-only and bundle-based. They are author-commissioned non-author reviews: **NOT independent closure**, and the independent-review blocker is retained.
- Round 1 on S9: IMP, B-2 and T46 REJECT; PR #42 ACCEPT.
- Round 2 on the successors: all REJECT.

**Work:**
- `241102423296b11a3f8b08f9a61d0f716b13394f`: broker `_start_before`, `_within`, `_close_late`; T39 provenance; B-2 site pins (114), gates and image identity; T46 full-row oracle (`test_db_t46_s10.py`).
- `6bf55a6870532ed4ae5e6532b070c5a727d1ee79` (test-only): T39 phase-1 provenance.
- `2aba0256e94812acbf2b06638dcbe0bbbda3272c`, after round 2:
  - factory start (no operation object before the `now < D` check);
  - abandoned-task tracking;
  - T39 provenance bound to `git ls-tree` of the commit and to containers started by image id;
  - B-2 scans the service sources and pins the attribute imports;
  - T46 reproduced from the serialized artifact, with signature-exact targets and runner DDL bound to `database/local.py`;
  - compose mounts `database/local.py` read-only.
- The only runtime file changed in S10 is `service/principal/broker.py`.

**Images `s10b`** (from `2aba025`, 95 files, 0 CR): runtime `sha256:3437ae6dd276a29aef026c0c9e7d59c8f8b85c78a4033a20585f0a919b1b539a`, test `sha256:7c123cfbd07f62782642f1e34d9c2ad695a5d683b0f1ca2796d14a5546223c5b`; parity 16/16 and 87/87.

**Evidence (s10b):**
- fail-closed check runner (commit-bound tree, mounted-input hashes): AGGREGATE PASS; negative control s10vpy AGGREGATE FAIL, exit 1;
- mutation 8/8;
- full suite 452 OK, skipped = 4; T39 phase 1 PASS (34 responses, image ids retained); T39 phase 2 PASS (19 cases, 308 values, 0 hits, provenance bound to `2aba025`).

**Dependencies:** decision matrix. No pin changed. The variants s10vpy, s10val and s10vboth were run; the combined variant ran 440 tests with only the B-2 fail-closed failures.

**T46:** NOT PASSED and not accepted; the disposition packet is in the report.

**Gates:**
- U03 acceptance BLOCKED.
- B-2 and B-3 not promoted.
- T46 NOT PASSED; C-PUBLIC-H BLOCKED; C-PROV unchanged.
- Raw M6 CONTRACT-OPEN; W-R7 BLOCKED.
- U05–U07 not authorized.
- Migrations 001–008 unchanged.

**Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.

**Records:** [[2026-12-20_IMP-APP-01_S10_Report]] (per-finding reconciliation, dependency matrix, T46 packet, S9 errata), [[2026-12-20_IMP-APP-01_S10_Summary]], [[2026-12-20_S10_Publication_Authorization_Packet]] (PUB-S10; supersedes PUB-S9).

**Next action:**
1. PUB-S10 decision.
2. Independent delta review at `2aba025` with the `s10b` images, and of W-R7 r11 and M6-PX r6.
3. Owner pin decisions (dependency matrix).
4. The T46 disposition.

### 2026-12-20 — IMP-APP-01: PUB-S10 publication event (records only)

**Status:** published as Draft; not reviewed by a qualified independent reviewer; not merged.

**Event:** Draft PR #43 created 2026-12-19T20:26:52Z (UTC) from `feat/p30-u03-disposable-principal` at `0239cfb80bb4d5286239f35545280e8f0c492c02` (new branch; 40 commits, 143 files, +160,178 / −0).

Same operation: PR #42 updated to `e4d2d90`; Draft PR #44 (W-R7) at `bca729af`; Draft PR #45 (M6-PX) at `bca980ad`.

Authority: fresh one-time Owner exception PUB-S10 for account `kraveerachat`, the four branches and exact SHAs only; it expired when this operation ended. Pre-push checks: identity, exact local SHA, ancestry from `main` `6c60de3` (PR #42: fast-forward from `ebab200`), append-only diff (0 removed lines), migrations 001–008 and receipts untouched, validator at baseline with 0 secret candidates, `git diff --check` clean, full-history secret and privacy scan of every newly exposed commit clean (only the public owner login and labelled synthetic test values matched). Post-push: every remote head equals the authorized SHA; every PR is OPEN and Draft, base `main` `6c60de3`, MERGEABLE/CLEAN, no auto-merge, no review; each PR's changed-file list equals the local diff to `main`. `main` and PR #8 unchanged. No merge, no Ready for Review, no privilege change. This records commit is LOCAL_ONLY and is not covered by the exception.

**Blockers (unchanged):** U03 acceptance BLOCKED; independent review not closed (S10 Codex rounds are not independent; round 2 all REJECT); B-2 not satisfied; T46 NOT PASSED; C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; W-R7 BLOCKED.

**Next action:**
1. Qualified independent delta review of PR #43 at `2aba025`/`0239cfb` with the `s10b` images.
2. Owner pin decisions and the T46 disposition.
3. No later commit is pushed without a new authorization.

## Session S11 (2026-12-20): integrated technical remediation and integration

**Authority:** Owner instruction "DoomParfum By TK — S11 Integrated Technical Remediation and Integration". Same task, branch and Draft PR #43.

**Status:** IN PROGRESS → author work complete; **U03 acceptance BLOCKED**.

**Review:** the S10 consolidated independent technical review of `2aba025` (held privately; `28dc24b6…7c2e`). Its verdicts: backend REJECT, B-2 REJECT, B-3 ACCEPT-WITH-CHANGES, T46 ACCEPT-WITH-CHANGES as candidate. Sanitized record and ledger: [[2026-12-20_IMP-APP-01_S10_Consolidated_Review_Record]].

**Work (local commits):**
- `8707609` S10-BE-01;
- `5ea01fa` S10-BE-02;
- `12d7600` S10-BE-03;
- `9e6bcdb` S10-B2-01;
- `8c0afc4` dependencies per Owner direction (CPython 3.14.11, Authlib 1.9.12);
- `cc1ef73` S10-T46-01;
- `5fe7069` T47 tests for identifier-only tombstones;
- `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94` merge of `origin/main` `fdd6c41`.

**Evidence (author-run, final images `s11b` from `ac0a4e3`):**
- full regression 499: OK, 4 skipped (explained), 0 failures;
- checks AGGREGATE PASS; parity exact; mutation 8/8;
- T39 phase 1 PASS (34) and phase 2 PASS (33);
- H1 within bounds.

Details: [[2026-12-20_IMP-APP-01_S11_Report]].

**Owner directions recorded:**
- CPython 3.14.11 and Authlib 1.9.12 adopted;
- AnyIO 4.16.0 kept on condition;
- PG test image kept;
- Keycloak ≥ 26.8.3 as the commissioning minimum, digest-pinned at commissioning (**not commissioned**);
- T46 retained and corrected, acceptance deferred.

**Blockers:**
- independent exact-SHA re-review of S11 ([[2026-12-20_IMP-APP-01_S11_Review_Handoff]]);
- W-R7 (PB-1..3) for T45 and the amended T47;
- the T46 formal gate and C-PUBLIC-H;
- raw M6 (M6-PX r7);
- B-2 and B-3 promotion.

**Git:** `LOCAL_ONLY` / `NOT_PUSHED`; Draft PR #43 at `0239cfb8`; `AGENT_CREDENTIAL_REQUIRED`. Request: [[2026-12-20_S11_Publication_Authorization_Packet]].

**Next action:**
1. Owner decision PUB-S11.
2. Owner-commissioned independent re-review at the exact SHAs.
3. Owner disposition OD-T46-S11.

### 2026-12-20 — IMP-APP-01: PUB-S11 publication event (records only)

**Status:** published as Draft; not reviewed by a qualified independent reviewer; not merged.

**Event:** Draft PR #43 updated by fast-forward push `0239cfb..7a5cf77c7f88c445437dd273d04b730ec32439f3` (code checkpoint `ac0a4e3`; 10 new commits; PR now 50 commits, 158 files, +284,825 / −0); title and body updated to the S11 head, evidence and blockers (update 2026-12-20T10:04:05Z UTC).

Same operation: Draft PR #43 (IMP-APP-01) updated to `7a5cf77`; Draft PR #44 (W-R7) to `be05a98`; Draft PR #45 (M6-PX) to `007478e`; new Draft docs PR #46 (PR #42 post-merge records) at `cf186b4`.

Authority: fresh one-time Owner exception PUB-S11 for account `kraveerachat`, the four branches and exact SHAs only; it expired when this operation ended. Pre-push checks: identity, exact local and remote SHAs, `main` = `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` (PR #42 merge verified, 2026-12-19T20:56:58Z), ancestry from `main` and fast-forward eligibility for #43–#45, scope and changed files of every newly exposed commit, secret and privacy scan of all newly exposed patches and commit messages (0 hits), migrations 001–008 and receipts unchanged, existing PRs reused and no duplicate docs PR. Post-push: every remote head equals the authorized SHA; PRs #43–#46 are OPEN and Draft, base `main` `fdd6c41`, MERGEABLE/CLEAN, no auto-merge, no review; each PR's changed-file list equals the local diff to `main` (158 / 14 / 13 / 4). CI: no workflow is configured in the repository (0 runs, 0 check runs, 0 statuses on each head). `main` and PR #8 unchanged. No merge, no Ready for Review, no privilege change. This records commit is LOCAL_ONLY and is not covered by the exception.

**Blockers (unchanged):** U03 acceptance BLOCKED; independent review not closed (S11 corrections unreviewed); B-2/B-3 not promoted; T46 corrected, NOT accepted (OD-T46-S11 pending); C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; W-R7 BLOCKED.

**Next action:**
1. Owner commissions the exact-SHA independent re-review per `2026-12-20_IMP-APP-01_S11_Review_Handoff`.
2. Owner decision OD-T46-S11.
3. No later commit is pushed without a new authorization.

## Session S12 (2026-12-20): targeted remediation and acceptance readiness

**Authority:** Owner instruction "DoomParfum By TK — S12 Targeted Remediation and Acceptance Readiness". Same task, branch and Draft PR #43; continuation of the W-R7 (#44) and M6-PX (#45) amendments. No new task and no new PR.

**Status:** IN PROGRESS → author work complete; **U03 acceptance BLOCKED**.

**Review:** the S11 consolidated independent delta review (held privately; `49c22ebb…e11e2`, 51,949 bytes, 233 lines). Sanitized record and ledger: [[2026-12-20_IMP-APP-01_S11_Consolidated_Review_Record]]. S10-BE-02 and S10-T46-01 were resolved independently and are not reopened.

**Work (local commits):**
- `9ea3d82` S11-BE-01 (proven disposal; synchronous check and reserve; default limit 9);
- `6a89927` S11-BE-02 (three in-flight broker faults, refresh waiters, explicit predicates, full envelopes);
- `805bbff` S11-B2-01 (AST resolution of aliased and multi-line process-API imports);
- `20a0870` pins for the 16 stdlib `os.py` definition sites made visible by `805bbff`;
- `825a7b4` two DB test doubles of `_acquire` forward every argument (test-only);
- `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96` the T39 bootstrap lock wait is observed by a watcher started before the reload (test-only).

**Evidence (author-run, final images `s12d` from `8e01a0c`):**
- full regression 546: OK, 4 skipped (explained), 0 failures;
- checks AGGREGATE PASS (12 checks); parity exact; mutation 8/8;
- T39 phase 1 PASS (34) and phase 2 PASS (37);
- H1 within bounds;
- superseded attempts kept: s12a closure FAIL, s12b full regression FAIL, s12c T39 phase 2 FAIL, each corrected by the next commit.

Details: [[2026-12-20_IMP-APP-01_S12_Report]]. Readiness: [[2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness]].

**Owner decisions recorded:** OD-T46-S11(a), the candidate is review input only (T46 not accepted; C-PUBLIC-H not PASS). No dependency changes; CPython 3.14.11, Authlib 1.9.12, conditional AnyIO 4.16.0, the PG image digest and Keycloak ≥ 26.8.3 preserved.

**Related amendments (local):** W-R7 r13 `e2560089` with records `b7aa2a99` (`2026-12-20_DPT-PLAN-011_WR7_r13_Report` (on its own branch)); M6-PX r8 `3eb3f46` with records `69a610e` (`2026-12-20_DPT-PLAN-011_M6PX_r8_Report` (on its own branch)).

**Blockers:**
- independent exact-SHA review of S12 ([[2026-12-20_IMP-APP-01_S12_Review_Handoff]]) and access gaps A1–A4;
- W-R7 (PB-1..3) for T45 and the amended T47;
- the T46 formal gate and C-PUBLIC-H;
- raw M6 (M6-PX r8);
- B-2 promotion and B-3 (INSUFFICIENT EVIDENCE).

**Git:** `LOCAL_ONLY` / `NOT_PUSHED`; Draft PR #43 at `7a5cf77c`; `AGENT_CREDENTIAL_REQUIRED`. Request: [[2026-12-20_S12_Publication_Authorization_Packet]].

**Next action:**
1. Owner decision PUB-S12.
2. Owner closes access gaps A1–A4 and commissions the exact-SHA independent review of S12.
3. PR #46 remains for the Owner's records-only merge decision.

### 2026-12-20 — IMP-APP-01: PUB-S12 publication event (records only)

**Status:** published as Draft; not reviewed by a qualified independent reviewer; not merged.

**Event:** Draft PR #43 updated by fast-forward push `7a5cf77..4adbfa48abb3fe469a323eda1bb3884852824e08` (code checkpoint `8e01a0c`; 8 new commits; PR now 58 commits, 168 files, +286,866 / −0); title and body updated to the S12 head, evidence and blockers (update 2026-12-20T14:30:59Z UTC).

Same operation: Draft PR #43 (IMP-APP-01) updated to `4adbfa4`; Draft PR #44 (W-R7) to `b7aa2a9`; Draft PR #45 (M6-PX) to `69a610e`.

Authority: fresh one-time Owner exception PUB-S12 (option (a)) for account `kraveerachat`, the three branches and exact SHAs only; it expired when this operation ended. Pre-push checks: identity, exact local and remote SHAs, `main` = `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`, ancestry from `main` and fast-forward eligibility for #43–#45, scope and changed files of every newly exposed commit (8 / 3 / 3), secret and privacy scan of all newly exposed patches and commit messages (0 hits), migrations 001–008 and receipts unchanged, existing PRs reused (one PR per branch) and no new PR. Push: one non-forced push of the three exact SHAs (2026-12-20T14:29Z UTC); titles and bodies updated (2026-12-20T14:31Z UTC). Post-push: every remote head equals the authorized SHA; PRs #43–#45 are OPEN and Draft, base `main` `fdd6c41`, MERGEABLE/CLEAN, no auto-merge, no review; each PR's changed-file list equals the local diff to `main` (168 / 16 / 15); each PR body equals the prepared text. CI: no workflow is configured in the repository (0 runs, 0 check runs, 0 statuses on each head). `main`, PR #8 and PR #46 (still `cf186b4`) unchanged. No merge, no Ready for Review, no privilege change, no private evidence published. This records commit is LOCAL_ONLY and is not covered by the exception.

**Blockers (unchanged):** U03 acceptance BLOCKED; S12 corrections not independently reviewed; B-2 not promoted; B-3 INSUFFICIENT EVIDENCE; T46 review input only, NOT formally accepted; C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; W-R7 BLOCKED (PB-1..3 unresolved).

**Next action:**
1. Owner closes access gaps A1–A4 and commissions the exact-SHA independent review per `2026-12-20_IMP-APP-01_S12_Review_Handoff` (code `8e01a0c`, images s12d).
2. PR #46 remains for the Owner's records-only merge decision.
3. No later commit is pushed without a new authorization.

## Session S13 (2026-12-21): root-cause remediation and acceptance closure

**Authority:** Owner instruction "DoomParfum By TK — S13 Root-Cause Remediation and Acceptance Closure". Same task, branch and Draft PR #43; continuation of the W-R7 (#44) and M6-PX (#45) amendments. No new task and no new PR.

**Status:** IN PROGRESS → author work complete; **U03 acceptance BLOCKED**.

**Starting point:** local `0245209` (PUB-S12 records; published head `4adbfa48`).

**Review:** the S12 consolidated independent runtime verification and delta review (held privately; `8d58ec55…c55c7`, 49,895 bytes). Its 185-file evidence manifest was rehashed with 0 mismatches. Sanitized record and ledger: [[2026-12-21_IMP-APP-01_S12_Independent_Review_Record]]. The independently resolved findings are not reopened.

**Work (local commits):**
- `5224bf0` S12-BE-01 (cleanup ownership from the lifecycle; broker-owned disposal and drain);
- `eeaad1e` S12-B2-01 (set-union binding scanner; the shutil `copystat.lookup` pin with its AST gate);
- `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`, the T39 teardown with `docker rm -fv` (harness only).

**Evidence (author-run, fresh, final images `s13a` from `d3301de`):**
- full regression 578: OK, 4 skipped (explained), 0 failures;
- checks 13/13; parity 16/102; mutation 8/8;
- T39 phase 1 PASS (34) and phase 2 PASS (37);
- H1 within bounds;
- the T46 modules pass, with the frozen row byte-equal to S12.

Details: [[2026-12-21_IMP-APP-01_S13_Report]].

**Owner decisions recorded:**
- B-3 is accepted at the s12d / `8e01a0c` binding; s13a needs successor verification (DR-S13-1).
- No dependency changes.
- **Pending:** OD-T42-S13. See [[2026-12-21_IMP-APP-01_S13_Decision_Records]].

**PR #46:** not merged; not modified. Its local `c20b5e7` stays local (DR-S13-4).

**Related amendments (local):**
- W-R7 r14 `2adcda7`, records `248f517` (`2026-12-21_DPT-PLAN-011_WR7_r14_Report`, on its own branch);
- M6-PX r9 `c8203ed`, records `7a39324` (`2026-12-21_DPT-PLAN-011_M6PX_r9_Report`, on its own branch).

**Blockers:**
- the successor independent review of S13 ([[2026-12-21_IMP-APP-01_S13_Successor_Review_Handoff]]);
- B-2 acceptance and B-3 at s13a;
- OD-T42-S13;
- W-R7 (PB-1..3) for T45 and the amended T47;
- raw M6 (M6-PX r9);
- the T46 formal gate and C-PUBLIC-H.

**Git:** `LOCAL_ONLY` / `NOT_PUSHED`; Draft PR #43 at `4adbfa48`; `AGENT_CREDENTIAL_REQUIRED`. Request: [[2026-12-21_S13_Publication_Authorization_Packet]].

**Next action:**
1. Owner decision PUB-S13.
2. Owner decisions OD-T42-S13 and B-3 at s13a.
3. Owner commissions a fresh successor reviewer.

### 2026-12-21 — IMP-APP-01: PUB-S13 publication event (records only)

**Status:** published as Draft; not reviewed by a qualified independent reviewer; not merged.

**Event:** Draft PR #43 updated by fast-forward push `4adbfa4..fad585680d246bfc56516bf2d0f40347397c900d` (code checkpoint `d3301de`; 5 new commits; PR now 63 commits, 176 files, +288,363 / −0); title and body updated to S13, with the evidence classes and the OD-T42-S13 decision matrix.

Same operation: Draft PR #43 (IMP-APP-01) updated to `fad5856`; Draft PR #44 (W-R7) to `248f517`; Draft PR #45 (M6-PX) to `7a39324`.

Authority: fresh one-time Owner exception PUB-S13 (option (a)) for account `kraveerachat`, the three branches and exact SHAs only; it expired when this operation ended. Pre-push checks: identity, exact local and remote SHAs (remote #43 `4adbfa48`, #44 `b7aa2a99`, #45 `69a610ee` as expected), `main` = `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`, ancestry from `main` and fast-forward eligibility for #43–#45, scope and changed files of every newly exposed commit (5 / 4 / 3), secret and privacy scan of the newly exposed diffs (0 hits), validators at baseline (44 / 35 / 35), `git diff --check` clean, migrations 001–008, receipts and accepted normative documents unchanged, existing PRs reused and no new PR. Push: three non-forced fast-forward pushes of the exact SHAs; titles and bodies updated to S13, W-R7 r14 and M6-PX r9 (completed by 2026-12-21T12:16:35Z UTC). Post-push: every remote head equals the authorized SHA; PRs #43–#45 are OPEN and Draft, base `main` `fdd6c41`, MERGEABLE/CLEAN, no auto-merge; each PR's changed-file list equals the local diff to `main` (176 / 18 / 17); each PR body equals the prepared text. CI: none configured (0 checks on each head). `main`, PR #8 and PR #46 (still `cf186b4`) unchanged. No merge, no Ready for Review, no privilege change, no private evidence published, no Docker volume cleanup. This records commit is LOCAL_ONLY and is not covered by the exception.

**Blockers (unchanged):** U03 acceptance BLOCKED; S13 corrections awaiting successor review; B-2 not formally accepted; B-3 accepted for the S12 binding only, s13a pending successor verification and an Owner decision; OD-T42-S13 pending (not selected); T46 review input only, NOT formally accepted; C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; W-R7 BLOCKED (PB-1..3).

**Next action:**
1. Owner decisions OD-T42-S13 and B-3 at s13a.
2. Owner commissions a fresh successor review per `2026-12-21_IMP-APP-01_S13_Successor_Review_Handoff` (code `d3301de`, images s13a).
3. PR #46 remains for the Owner's records-only merge decision.
4. No later commit is pushed without a new authorization.

### 2026-12-21 — IMP-APP-01 S14: targeted remediation (B-2) and the S14 consolidated closeout

**Status:** author work complete; LOCAL_ONLY; the corrections await successor review; U03 BLOCKED.

**Verified first:**
- the private S13 consolidated review (41,431 bytes, `cdb1928b…6b11`) and its manifest (196 of 196 entries);
- the remote heads `main` `fdd6c41`, #43 `fad5856`, #44 `248f517` and #45 `7a39324`;
- the PUB-S13 records commits preserved (`1c11609`, `32bb2c7`, `6e38fb3`).

**Owner decisions recorded** ([[2026-12-21_IMP-APP-01_S14_Decision_Records]]):
- DR-S14-1: B-3, image-bound to s13a / `d3301de`;
- DR-S14-2: OD-T42-S13 (a), with the clarified envelope. T42 needs no amendment; a possible T39 stimulus clarification is identified, not made;
- DR-S14-3: provenance, with no strict fresh-lead or G-IND claim.

**B-2 (`821ff4181d0bb243342110834106f555e2abaa49`, test tree only):**
- S13-B2-01 and S13-B2-02 are fixed with a fail-closed recursive expression resolver and a stricter shutil gate; 2 `os.py` pins are appended (134 / 63);
- RED: 18 of 27 fail on the `d3301de` tree. GREEN: 106 OK; s14b baked 82 + 24 OK;
- closure ok on both images; full regression **605 OK** (4 explained skips); T46 frozen row byte-equal;
- volumes 153 / 153; mutation, T39 and H1 not re-run (no service, harness or runtime change).

**Images:** s14b (from `821ff41`, cached build, nothing fetched) has the s13a runtime platform manifest, config and layers. Only the attestation, and so the OCI index, differs. B-3 is not carried to s14b.

**Workstreams A and C (other branches):**
- M6-PX closeout and receipt `8a4aa0f` (#45): PLANNING_REVIEW_READY;
- W-R7 r15 `27e144b` + `87be1cc` (#44).

**Records:**
- [[2026-12-21_IMP-APP-01_S14_Report]] and [[2026-12-21_IMP-APP-01_S14_Summary]];
- [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]];
- [[2026-12-21_IMP-APP-01_S14_Successor_Review_Handoff]];
- [[2026-12-21_S14_Publication_Authorization_Packet]].

**Blockers:**
- U03 acceptance BLOCKED;
- B-2 not formally accepted;
- W-R7 BLOCKED (PB-1..3);
- raw M6 CONTRACT-OPEN;
- formal T39, T46 and C-PUBLIC-H BLOCKED;
- U05–U07 not authorized.

**Next action:**
1. Owner decision PUB-S14.
2. The Owner's #45 merge (independent of #43 and #44).
3. Owner commissioning, or not, of a successor review limited to S14.
4. No commit is pushed without a new authorization.

### 2026-12-22 — IMP-APP-01: PUB-S14 publication event (records only)

**Status:** published as Draft. The S14 correction is not yet reviewed by a qualified independent reviewer; nothing is merged.

**Event:** Draft PR #43 updated by a fast-forward push, `fad5856..84513e7ef962001418c2ba54960de347e9da0197`: the B-2 correction `821ff41` and 3 new commits. The PR now has 66 commits, 183 files, +289,820 / −0. The title and body were updated to S14, with the evidence classes, the scanner counterexamples and controls, and the full s13a and s14b image bindings.

**Consolidated successor-review handoff:** prepared locally in this commit, [[2026-12-22_IMP-APP-01_S14_Consolidated_Successor_Review_Handoff]]. It is not published.

Same operation: Draft PR #43 (IMP-APP-01) updated to `84513e7`; Draft PR #44 (W-R7) to `87be1cc`; PR #45 (M6-PX) to `8a4aa0f` and marked Ready for Review.

**Authority:** a fresh one-time Owner exception, PUB-S14 option (a). It covers the account `kraveerachat`, the three branches and the exact SHAs only. For #45 the Owner chose merge-preparation option (i), with Ready for Review allowed only once every planning-readiness requirement is verified. The exception expired when this operation ended.

**Pre-push checks:**
- the publishing identity;
- remote heads #43 `fad5856`, #44 `248f517`, #45 `7a39324`, all as expected;
- `main` = `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`;
- fast-forward eligibility: 3 / 3 / 2 new commits, no merges;
- the path scope of every newly exposed commit;
- the secret and privacy scan of the newly exposed added lines: 0 hits. The one pattern match is a synthetic `class C:` fixture string in a test;
- migrations 001–008 and the existing receipts unchanged; `git diff --check` clean;
- `validate_docs.py` reports 44 / 35 / 57 diagnostics. **These are not clean results.** Every diagnostic was traced to `main`: an unresolved wiki link whose text is on `main` and in no added line, or one of 2 stale-evidence diagnostics that `main` itself produces. For #45, an untouched `main` checkout with only Project_Status, Decision_Log and Backlog in the validator's scope reproduced exactly the 22 extra diagnostics.

**#45 readiness, verified:**
- the r9 normative and fixture blobs (`9cad72ed…` / `0de4fb23…`) are identical at `c8203ed`, `7a39324` and `8a4aa0f`;
- since r9 there are records-only insertions: +714 / −0;
- exactly one new receipt, with FINAL_REVIEW_SHA `c8203ed` and every §4.6 minimum field;
- the sanitized review record contains no agent ID or private location;
- the Owner decisions and the checklist are present, and every Planning PR template section is in the live body;
- no unresolved planning blocker.

**Push:** one atomic, non-forced fast-forward push of the exact SHAs. Titles and bodies were then updated, and #45 was marked Ready for Review at 2026-12-21T18:23:02Z UTC.

**Post-push:**
- every remote head equals the authorized SHA;
- #43 and #44 are OPEN and Draft; #45 is OPEN and Ready for Review;
- base `main` `fdd6c41`, MERGEABLE/CLEAN, no auto-merge, not merged;
- each PR's changed-file list equals the local diff to `main`: 183 / 20 / 25;
- each live body equals the prepared text.

**Not done:** no merge, no new PR, no privilege change, no private evidence published, no Docker volume cleanup. `main`, PR #8 and PR #46 (still `cf186b4`) are unchanged.

This records commit is LOCAL_ONLY and is not covered by the exception.

**Blockers:** U03 acceptance BLOCKED; B-2 awaits successor review; B-3 bound to s13a only (s14b not extended); formal T39 (including the D_r reading), T46 and C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN until the #45 merge and the T11/T46 integration; W-R7 BLOCKED (PB-1..3).

**Next action:**
1. Owner merge decision on #45 at `8a4aa0f`.
2. Owner commissions the successor review of the S14 changes per the consolidated handoff.
3. No later commit is pushed without a new authorization.

### 2026-12-22 — IMP-APP-01: status reconciliation and functional checkpoint (records only)

**Status:** Draft; PR #45 not yet merged (Ready for Review at `8a4aa0f`, verified unauthenticated); `main` unchanged at `fdd6c41`. Not reviewed; not merged.

**Checkpoint (author-run; not independent acceptance):** the `service/` tree is identical (`5e934af8`) at `821ff41`, `84513e7` and `a9e808e`, so the S14 full regression (605 OK, 4 explained skips) still applies to the published head. A consolidated offline re-check on the exact s14b images (`--network none`, read-only) matched S14 exactly: scanner suites 82 OK; S9 closure 24 OK; closure probe ok on both images (671 modules, 246 loaded / 178 not-loaded, 134 pins / 63 keys, 0 failures, 0 stale; runtime output byte-equal to test output). The private evidence folder has 6 entries in its own SHA256SUMS. Mutation, T39 and H1 were not re-run (no service, harness or runtime change).

**Status reconciliation:** the `main` Project_Status still ends at 2026-12-16 (PR #42 Draft). The PR #42 merge (`fdd6c41`) is recorded only on Draft #46, and S10–S14 and PUB-S10 to PUB-S14 only on the unmerged #43–#45 branches. A single docs-only status reconciliation is proposed after the #45 merge.

**Blockers (unchanged):** U03 BLOCKED; B-2 awaits successor review; B-3 bound to s13a; formal T39, T46 and C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; W-R7 BLOCKED (PB-1..3).

**Next action:** Owner merge of #45 at `8a4aa0f`. This records commit is LOCAL_ONLY.

## Session S15 (2026-12-22): `main` integration and M6-PX in U03-T11

**State:** CLOSED. COMPLETE as a session; U03 BLOCKED. Agent: Claude Code (author). Starting SHA `c48ae02`. Intake class A (authorized continuation).

- **Plan and scope:** the Owner's consolidated instruction of 2026-12-22, IMP-APP-01 part, and the merge of PR #45. Merge `main`; integrate the effective M6-PX rule in the tests.
- **Do not touch:** migrations, service code, images, dependencies, receipts, T46, W-R7.
- **Expected evidence:** clean run, 26 controls, 73 fixtures, T11 without a skip, full regression.
- **Work, evidence, tests not run:** [[2026-12-22_IMP-APP-01_S15_Report]].
- **Checkpoints:** merge `2364ee5e770033ece648d7dd25abd36417d6098f`; tests `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`; records on top. LOCAL_ONLY.
- **Decisions:** none.
- **Security and privacy:** test code only. The repository names no private location.

**Gate state**

| Gate | State |
|---|---|
| Raw M6 at 005 / 006 in T11 | `PASS (M6-PX)`, author-verified; independent verification pending. Supersedes CONTRACT-OPEN for T11 only |
| B-2 | Awaits the successor review (S14 fix, unchanged) |
| B-3 | Accepted for s13a only; not extended to s14b |
| Formal T39, T46, C-PUBLIC-H | BLOCKED |
| C-PROV | Open |
| W-R7, T45, amended T47 | BLOCKED (PB-1 to PB-3) |
| U03 acceptance | BLOCKED |

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-22_IMP-APP-01_S15_Report]] | S15 | `3cf11e778e4858752ad9993ae355c111c0a0ee7d152aa9f2e341bd6e047a12dd` | PUBLIC_SAFE |
| [[2026-12-22_IMP-APP-01_S15_Successor_Review_Handoff]] | S15 | `d1cc050b863d24015820da406a90062081a492cea5605eeb4cf34624c2c67548` | PUBLIC_SAFE |
| [[2026-12-22_IMP-APP-01_S15_Summary]] | S15 | `822f7388ded70a905722b6431ebd1ee3ddbeb6870227f7e3fa67739493a73aa3` | PUBLIC_SAFE |

**Next action:** the Owner commissions one independent review with [[2026-12-22_IMP-APP-01_S15_Successor_Review_Handoff]]. Publication needs a new authorization.

## Session S16 (2026-12-25): `main` integration and one review request

**State:** CLOSED. COMPLETE as a session; U03 BLOCKED. Agent: Claude Code (author). Starting SHA `1f2642e09300c6bbb2034e8d63e2afb9a90c5c65`. Class A, part of a sprint (§4.8).

- **Work:** `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` taken in at `01f39bb7f997d84236abcc5cf8bd08ba72e845e1`; four shared files conflicted, both sides kept in full. Review request [[2026-12-25_IMP-APP-01_S16_Consolidated_Review_Handoff]] at `03c5975735438ff3bf065ccc0af363c0938c5d73`, SHA-256 `240bf72fba8592e366c7ced34e9ff64077d56a4fb58d0a8e87ec227f8e34110b`. It joins the open questions of S14 and S15 for #43 and #44; both older handoffs are unchanged.
- **Unchanged:** `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872` (equal to `2b78464`), migrations 001 to 009, contract, amendments, receipts. The gate table of S15 stays valid.
- **Checks:** validator tests 27 of 27; documentation validator 44/43 messages, known from before, not a clean result; privacy scan 0 hits.
- **Not run:** service tests, because the tested code is byte for byte that of the full run of S15; T39, H1, any security assessment.
- **Decisions:** none by a reviewer. The Owner ordered the sprint.
- **For the Owner:** W-R7 and C-PROV wait for each other as written (part P of the request). The author's reading only.
- **Next action:** the Owner sends the request to ChatGPT. Then own runs by a person (part C).

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `38ecea41399922709c76ee9ec4c5fc40bed42529`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S31_Report.md` | `9695390e625c6b0185a79b7f61600e43a2c24581e3c0cad61ea26510aeea54b7` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S31_Summary.md` | `97af9bfdf4b4c7cea17634fc68995385857eefb071c71798e4b4a11c6087294c` |

## Session S17 (2026-12-25): state in five classes, way to development acceptance

**State:** CLOSED. COMPLETE as a session; U03 BLOCKED. Agent: Claude Code (author). Starting SHA `a917c26f093c088ec3a65484a0e3f7e0d0dff1e2`. Class A, part of a sprint (§4.8).

- **Publication event:** #43 moved from `1f2642e` to `a917c26` by one Owner authorization, now ended. Published 2026-12-24T19:31:53Z, read back 19:32:17Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S16.
- **Work:** records only. **No finding needed a code change.** `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872` and migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287` are unchanged.
- **Not run:** service tests, because the tested code is byte for byte that of the full run of S15; T39, T46, H1, any security assessment.
- **Decisions:** DIR-25 (Human Owner): separate development from operation where the order blocks legitimate development, and keep every requirement. It accepts nothing here. None by a reviewer.

| Class | What belongs to it |
|---|---|
| **1. Accepted by an independent reviewer** | The code at `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`, technically (S13); image s13a for B-3 |
| **2. Finished and checked by the author only** | B-2 correction `821ff4181d0bb243342110834106f555e2abaa49`; M6-PX in T11 `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`; full run of S15 (614 tests, 611 pass, 3 skipped); images s14b; list for T46 |
| **3. Waits for an independent confirmation** | Reading review of both, then own runs (B-2 closure, 26 controls of T11); formal T39; T46; B-3 for s14b; the runbook |
| **4. Needed for operation** | W-R7 with PB-1 to PB-3, T45 and the amended T47; C-PUBLIC-H; C-PROV; the other live conditions |
| **5. Really blocks development** | Class 3, and the merged texts, which accept U03 only as a whole |

**Proposed answer to class 5:** `Post_PR30_U03_Amendment_Acceptance_Stages.md`, branch `plan/p30-u03-acceptance-stages`, commit `eb0ec509912bb031a1afdcb61fcf7d01aa1fe471`. It accepts U03 in two steps and clarifies one clause of T39. **It is not reviewed and not in force. Until its merge U03 is accepted only as a whole.**

**Conditions for the merge of this PR, if that amendment is merged (stage D):**

| No. | Condition | Who |
|---|---|---|
| M1 | The amendment is reviewed, accepted by the Owner and merged | Reviewer, Owner |
| M2 | B-2 correction: reading review and own run | Reviewer; a person with Docker |
| M3 | M6-PX in T11: reading review and own run | The same |
| M4 | Formal T39 with the clarified clause | An independent runner |
| M5 | T46: the list is reviewed for security | Security reviewer |
| M6 | B-3 for s14b, or the acceptance names s13a | Owner |
| M7 | Review of the runbook and templates in `service/provisioning` | Reviewer |
| M8 | One overall independent verdict on a throw-away database, no open HIGH finding against the code, the one receipt | Reviewer; then Owner merge |

Class 4 stays necessary for every real use, before and after that merge. The known HIGH finding about the window rule of r7 stays open.

- **Next action:** the Owner sends the one review request, `2026-12-25_Core_Sprint_Consolidated_Review_Request.md` (branch of #50, commit `fd1b55c6c876a0a126ab3a600563b5fbb07aca2d`). It replaces the message of S16; the questions of S16 are still used in it.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `b2f3c7390e9978475c9e6e295c228204496d0da3`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Report.md` | `8964380f7eaa7ab97ef2c7fd09c0aeab812156db689173a05d0f7dde5d9815c8` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Summary.md` | `1461cf69f42c87e72c0e2151c4aaa7450acf7bb6cbba508faba309c072250036` |

The overview logs are updated on the branch of the record task only.

## Session S18 (2026-12-25): one inventory of the missing evidence

**State:** CLOSED. COMPLETE as a session; U03 BLOCKED. Agent: Claude Code (author). Starting SHA `30599e7c8f2ee5a1ae7aee24d86fa1cfbe4e99b2`. Class A, part of a sprint (§4.8).

- **Publication event:** [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) moved from `a917c26` to `30599e7` by one Owner authorization, now ended. Read back 2026-12-25T02:45:44Z: Draft, not merged. This replaces "LOCAL_ONLY" for S17.
- **Work:** [[2026-12-25_IMP-APP-01_S18_Technical_Evidence_Inventory]] at `a8b1be89918ee5997ee5561a2fdb27799c0971d5`, SHA-256 `e7134c568dda4aad4ac0d668a65cdf1e8dbeefc90dc83296531cbc6052353978`: what is missing for stage D (E1 to E10) and for operation (W1 to W6), the exact versions, who may do it, the answer form. It takes the place of the table M1 to M8 of S17 as the working list.
- **Independent reviewer decision, on the amendment and not on this code:** the two steps for U03 are ACCEPT AS PLANNING (ChatGPT, 2026-12-25). Not in force before the Owner's merge of #59. **The technical review of this code stays INCOMPLETE.**
- **Checks (author):** `test_static_startup` on the image s14b-test with the lock file mounted read-only, no network: 17 of 17, among them `test_installed_set_equals_lock`, which is skipped in the normal run. `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872` and migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287` are unchanged. Documentation validator 44/43 messages, the same numbers as in S16, not a clean result.
- **Not run:** `test_expected_listing_is_git_ls_tree_of_the_commit` (needs the packages outside the image); the full service tests, because the code is unchanged since S15; T39, T46, H1, any security assessment.
- **Open question for the reviewer:** the operator files say "disposable only" and do not mention the known fault of the window rule. Section 3 of the inventory. Nothing was changed.
- **Decisions:** none by the Owner or a reviewer on this code.
- **Next action:** the Owner names a technical reviewer (S1-R).

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-011, branch `plan/p30-u03-acceptance-stages` (Draft [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59)). Commit `19e67e9d0ea1666489130976f86e0066d074d057`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S3_Report.md` | `628849a3b9b6c42e09fbfbc2f7f37bb5966cfa29e0ee5241d1f3ee8771a95d0f` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S3_Summary.md` | `08e231dcc32ee49f1082dcc5e95d3b34fe1b89b6577b71aef6db15dc8e13181c` |

The dated log row is on the branch of the record task only.

## Session S19 (2026-12-25): `main` with #50 taken in, reviewer commands tried

**State:** CLOSED. COMPLETE as a session; U03 BLOCKED. Agent: Claude Code (author). Starting SHA `f3a74b3bb98d83a29c33318426e70127f87689f1`. Class A, part of a sprint (§4.8).

- **Publication event:** [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) moved from `30599e7` to `f3a74b3` by one Owner authorization ("Publish all three"), now ended. Pushed from 2026-12-25T04:24:21Z, read back 04:24:55Z: Draft, not merged. This replaces "LOCAL_ONLY" for S18.
- **Work:** `main` `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f` taken in at `9c69d512b6e2ca2af77a9db7e53dc39c21c81166`. Conflicts in Backlog, Agent_Run_Log and Change_Log; every line of both sides is kept. `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872` and migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287` are unchanged.
- **Commands for the technical reviewer, tried from a fresh public clone** at `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`: E2 106 of 106, scanner without a failure on both images; E3 8 of 8 and 11 of 11. **Author's run. No independent evidence. E2 and E3 stay open.**
- **Fault found, not corrected:** the start command in the comment of `service/compose.yaml` ends when the one-shot `pki` container ends, so the tests never start. Working order: `up -d --wait db`, `run --rm --no-deps tests`, `down -v`. The file is part of the version under review; correct it with the answer to section 3 of the inventory, before the T39 run.
- **Human Owner decision, in DPT-PLAN-011:** S1-P, the two steps for U03, accepted as planning. In force with the merge of #59. It accepts nothing on this branch.
- **Checks:** validator tests 27 of 27; documentation validator 44/43 messages, the same numbers as in S18, not a clean result; `git diff --check` clean.
- **Not run:** the full service tests (code unchanged since S15), T39, T46, H1, any security assessment.
- **Open:** E1 to E10 and W1 to W6 of [[2026-12-25_IMP-APP-01_S18_Technical_Evidence_Inventory]]; the known HIGH finding. ChatGPT's reading, the author's tests or another Claude session cannot close them.
- **Next action:** the Owner names a technical reviewer (S1-R).

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-011, branch `plan/p30-u03-acceptance-stages` ([#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59)). Commit `a717d9b0b842d94e6b3bd4efb3631aa5bd18ee24`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S4_Report.md` | `920a9c9ced843b084eba6aa6156a1dc57165073a747e9130c0e731f23066777e` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S4_Summary.md` | `987411f54fab8d795870891f6fae08ea43a772c75afde38d58d6aa943d2f84cc` |

The dated log row is on the branch of the record task only.
