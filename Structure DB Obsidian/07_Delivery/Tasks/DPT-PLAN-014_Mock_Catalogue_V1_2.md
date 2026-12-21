---
id: DPT-PLAN-014
project: DoomParfum By TK
type: task
status: planning-review-ready
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, frontend, catalogue, mock-only]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-014: Mock Catalogue V1.2 planning

## Current Task

- **Type:** PLANNING, documentation only. Agent: Claude Code (primary development agent).
- **State:** PLANNING REVIEW READY (agent side; receipt written in S3). Draft [#47](https://github.com/kraveerachat/DoomParfum-By-TK/pull/47) remote head is `3056e0d48a7186ae9ffc72790f7a7cab92e6ca5c` (r1, published in S2 under a one-time exception, now expired). Local and unpublished:
  - r2 `32d79a672b54a4931c6fcf1c1b38f034b010fed4`;
  - r3 `7e6fa9b425f187a3469dc0d3739ce238f7d086f2` (the specification checkpoint);
  - the S3 closeout checkpoint.
- **S3 push:** the authorized push of `32d79a6` was not performed, because the Owner's consistency gate failed (R-V12-13, V12-A14, §21); r3 fixes it.
- **Branch:** `plan/dpt-plan-014-mock-catalogue-v1-2`, in its own worktree; target `main`.
- **Starting / base SHA:** `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` (the latest `main`, verified 2026-12-22).
- **PR #45:** OPEN, Ready for Review at `8a4aa0f`, **not merged**, verified 2026-12-22. This plan does not depend on it.
- **Planning PR:** [#47](https://github.com/kraveerachat/DoomParfum-By-TK/pull/47) Draft (base `main`, 7 files, +640 / −0, MERGEABLE at creation). **Implementation:** NOT STARTED (`IMPLEMENTATION_NOT_STARTED=YES`).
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
| S1 | V1.2 planning package | PUBLISHED (Draft #47) | Plan, task note, report, summary and register rows; no runtime claim | `3056e0d48a7186ae9ffc72790f7a7cab92e6ca5c` | [[2026-12-22_DPT-PLAN-014_S1_Summary]] |
| S2 | Publication of S1 and the local D-V12-1 correction (plan r2) | DONE (r2 local) | Preflight verified; #47 opened; plan r2 adds the POST method allow-list, origin and content rules and V12-A17 | `32d79a672b54a4931c6fcf1c1b38f034b010fed4` | [[2026-12-22_DPT-PLAN-014_S2_Summary]] |
| S3 | Correction preflight, r3 reconciliation, planning closeout | DONE (local) | Consistency gate FAIL on `32d79a6`, so no push; r3 reconciles the transport across the plan; receipt written | r3 `7e6fa9b425f187a3469dc0d3739ce238f7d086f2`; closeout SHA reported in the handoff | [[2026-12-22_DPT-PLAN-014_S3_Summary]] |

## Reports

| File | Session | Classification |
|---|---|---|
| [[2026-12-22_DPT-PLAN-014_S1_Report]] | S1 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S1_Summary]] | S1 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S2_Report]] | S2 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S2_Summary]] | S2 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S3_Report]] | S3 | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-014_S3_Summary]] | S3 | PUBLIC_SAFE |

The task's one immutable receipt is [[2026-12-22_030912_DPT-PLAN-014_Mock_Catalogue_V1_2_Planning]] (`planning_review_ready`). The Owner's merge and any post-merge checks are recorded here, append-only, and never in the receipt.

## Owner decisions requested

**Owner direction, 2026-12-22.** Proposed, subject to final review of the published plan; recorded in the #47 description:
- the six recommended choices D-V12-1 to D-V12-6: same-site POST search with the header change documented for review; ID-based detail routes; 48 records; capability-dependent family filter and extras; header search submits to the catalogue; Thai drafts for one consolidated review;
- C12-01 to C12-06 accepted in principle.

These directions do not authorize implementation before the merge. DATA-01, DATA-04 and SEQ-01 are kept separate.

Still open:
- final review of the published plan, including D-V12-1 to D-V12-6 (plan §14) and C12-01 to C12-06 (plan §13);
- authorization of one fast-forward push of r2, r3 and the closeout onto #47, with the description update.

DATA-01, DATA-04 and SEQ-01 stay UNANSWERED. None blocks this plan (plan §19).

## Next action

1. The Owner authorizes one non-forced fast-forward push of the branch head (r2, r3, closeout) onto #47 and the description update. A draft is prepared locally without the obsolete gap statements. After that, final planning review, then Ready for Review.
2. Human merge is Gate P.
3. After merge, an `IMP-WEB-03` intake re-verifies the task ID and base SHA, then follows plan §16.
