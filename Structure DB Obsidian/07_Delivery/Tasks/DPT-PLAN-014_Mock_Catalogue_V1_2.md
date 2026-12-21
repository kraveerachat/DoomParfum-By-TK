---
id: DPT-PLAN-014
project: DoomParfum By TK
type: task
status: ready-for-review
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, frontend, catalogue, mock-only]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-014: Mock Catalogue V1.2 planning

## Current Task

- **Type:** PLANNING, documentation only. Agent: Claude Code (primary development agent).
- **State:** READY FOR REVIEW (local only). Session S1, 2026-12-22 Asia/Bangkok.
- **Branch:** `plan/dpt-plan-014-mock-catalogue-v1-2`, in its own worktree; target `main`.
- **Starting / base SHA:** `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` (the latest `main`, verified 2026-12-22).
- **PR #45:** OPEN, Ready for Review at `8a4aa0f`, **not merged**, verified 2026-12-22. This plan does not depend on it.
- **Planning PR:** NOT CREATED; no publication authority. **Implementation:** NOT STARTED (`IMPLEMENTATION_NOT_STARTED=YES`).
- **Governing request:** the Owner's "Mock Catalogue V1.2 Planning" brief of 2026-12-22, which approves local drafting of this planning package. Gate P applies.
- **Production mutation allowed:** NO.

## Goal / scope

Plan a reusable, demonstrable perfume catalogue built from synthetic data, on the accepted POST30-READ-1 read contract and the SUS-1 r8 UI-server boundary, with:
- search, filters, sorting and paging;
- detail pages with the note pyramid;
- honest field states and image placeholders;
- English and Thai.

Also plan:
- the fixture-to-backend migration;
- a separate real-data readiness lane;
- a summary of the open DATA-01, DATA-04 and SEQ-01 choices.

Plan: [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]]. Proposed implementation task: `IMP-WEB-03`, not allocated until its intake.

## Safety / do-not-touch

Untouched:
- `web/`, `database/` and `service/`; migrations 001–008; existing receipts and reports;
- U01, U03, M6-PX and W-R7 records, Project_Status;
- PRs #8 and #43 to #46.

Not done:
- feature implementation, external data fetching, live database access;
- authentication commissioning;
- dependency changes, publication, merges, production changes.

No claim that U03 or any deferred independent review is complete.

## Session Register

| Session | Purpose | State | Result | Checkpoint | Evidence |
|---|---|---|---|---|---|
| S1 | V1.2 planning package | READY FOR REVIEW (local) | Plan, task note, report, summary and register rows; no runtime claim | Reported in [[2026-12-22_DPT-PLAN-014_S1_Report]] and the final handoff (a commit cannot contain its own SHA) | [[2026-12-22_DPT-PLAN-014_S1_Summary]] |

## Reports

| File | Session | Classification |
|---|---|---|
| [[2026-12-22_DPT-PLAN-014_S1_Report]] | S1 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S1_Summary]] | S1 | PUBLIC_SAFE |

No receipt yet. A planning task's one receipt is written at closeout, after the Owner's decision.

## Owner decisions requested

- D-V12-1 to D-V12-6 (plan §14).
- Acceptance of the V1.1 behaviour changes C12-01 to C12-06 (plan §13).

DATA-01, DATA-04 and SEQ-01 stay UNANSWERED. None blocks this plan (plan §19).

## Next action

1. The Owner reviews the plan locally and decides whether to authorize one push of `plan/dpt-plan-014-mock-catalogue-v1-2` and one Draft planning PR.
2. Human merge is Gate P.
3. After merge, an `IMP-WEB-03` intake re-verifies the task ID and base SHA, then follows plan §16.
