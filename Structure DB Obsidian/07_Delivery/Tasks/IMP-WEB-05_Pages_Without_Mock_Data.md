---
id: IMP-WEB-05
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-24
planning_pr: 55
tags: [doomparfum, implementation, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: pages without mock data (U07-A)

## Current Task

- **State:** IN PROGRESS, session S1, 2026-12-24.
- Type: IMPLEMENTATION, class B (§3.6). Agent: Claude Code (author). Not an independent acceptance.
- ID check: no `IMP-WEB-05` branch, PR or task note existed in any ref.
- Branch `feat/imp-web-05-pages-without-mock-data`, worktree `.local/worktrees/imp-web-05-pages-without-mock-data`. LOCAL_ONLY.
- Starting SHA `c90600ff07617132afad9e1c05c135057b57896c` (merge of #55 by the Owner, 2026-12-24, equal to remote `main`). Starting `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338`.
- Approved plan: [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]] r3, SHA-256 `5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75` (checked on `main`). Start: [[DPT-PLAN-016_Implementation_Entry_Point]].
- Production mutation allowed: NO.

## Goal / Why

A local preview of the website without invented and without real perfumes, in English and Thai, beside the accepted V1.2 demo.

## In Scope

`web/` within section 11 of the plan; U7A-01 to U7A-14; WEB-01; the two missing tests of V1.2; this task's records.

## Out of Scope / Do-not-touch

Real data, a live or public build, sign-in, new design or texts, dependencies, `database/`, the V1.2 demo, evidence and receipt, PR #54 and its worktree.
