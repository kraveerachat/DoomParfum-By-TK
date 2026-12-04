---
id: IMP-APP-01
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-04
requirements: []
planning_pr: 39
implementation_pr: null
tags: [doomparfum, implementation, application, p30-u03, principal, disposable, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 — P30-U03 disposable application principal

## Current Task

- **State:** IN PROGRESS (S1, 2026-12-04). Agent: Claude Code (`claude-opus-5-5`).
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
*(Appended at the session checkpoint.)*

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| *(added at the S1 checkpoint)* | | | |

## Latest Git Checkpoint / SHA

Starting SHA `31fe9ab`; no checkpoint yet.

## Handoff / Next Action

S1 in progress.
