---
id: DPT-PLAN-015
project: DoomParfum By TK
type: task
status: planning-ready-for-owner-review
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015: real-data readiness planning

## Current Task

- **State:** S1 complete 2026-12-22. Ready for Owner review.
- Type: PLANNING, documentation only. Agent: Claude Code.
- ID check: no `DPT-PLAN-015` branch, commit, note or PR existed.
- Branch `plan/dpt-plan-015-real-data-readiness`, own worktree, starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`. LOCAL_ONLY / NOT_PUSHED. PR NOT CREATED.
- Production mutation allowed: NO.

## Goal / Why

Show the Owner exactly what separates the mock catalogue from the first real record, and prepare the three open decisions.

## In Scope

A reconciled unit map, a register for the five existing candidates, a decision brief, PR states and a transition roadmap.

## Out of Scope / Do-not-touch

Data acquisition, database access, acceptance of claims or rights, answers to decision rows, U01 and U03 records, the frozen packets, `web/`, `service/`, `database/`, existing receipts, open PRs.

## Dependencies

PR #47 merged. DPT-GATE-012 (U01) and IMP-APP-01 (U03) are read, not changed.

## Acceptance Criteria + Evidence Needed

P15-1 to P15-5 in [[DPT-PLAN-015_Real_Data_Readiness_Plan]] §6. Author check done; Owner review pending.

## Task Map

C1 unit map · C2 register · C3 brief · D1 PR states · D2 roadmap. All written.

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Write the package | CLOSED | Ready for Owner review | the commit that contains this note | [[2026-12-22_DPT-PLAN-015_S1_Report]] |

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-22_DPT-PLAN-015_S1_Report]] | S1 | `4d0cdc4ec8e59b2b7bead5099bee12ab4915a2b2a95ace885dcdf5140d930bfb` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S1_Summary]] | S1 | `d869a4ef98fde25240a4deef52328610cc9bb112ad3adae8d809d50561ee62f7` | PUBLIC_SAFE |

## Handoff

Next action: the Owner reviews the three documents. Open: DATA-01, DATA-04, SEQ-01 (PENDING, inside U01 BatchA); publication not authorized.

## Publication event (2026-12-22, S2)

Supersedes the `NOT_PUSHED` and `PR NOT CREATED` entries above for state only.

- The Owner authorized one publication of this exact checkpoint. The authorization is used and has expired.
- Published head `04195db15b215a852227a8f54bcf6d5b32d7212b`, Draft [#49](https://github.com/kraveerachat/DoomParfum-By-TK/pull/49), base `main` `fd8404e`, MERGEABLE at creation. Remote head and Draft state verified after creation.
- Preflight: scope, `git diff --check`, scan of all newly exposed commits (0 secrets, 0 private paths), 33 inherited validator diagnostics, and migrations, receipts and test evidence identical to `main`.
- This entry is LOCAL_ONLY. It is a successor of the published head and must not be pushed without a new authorization.
- Next: Owner planning review. DATA-01, DATA-04 and SEQ-01 stay pending.
