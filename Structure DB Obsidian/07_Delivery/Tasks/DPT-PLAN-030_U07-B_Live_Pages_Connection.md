---
id: DPT-PLAN-030
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, planning, frontend, live-pages, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-030: live pages, sign-in and honest errors (U07-B)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Programme | BIG-01, frontend workstream |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-030-live-pages-connection`, from `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| PR | None. LOCAL_ONLY |
| State | r1 written, not reviewed. **No building task may start** |
| Production mutation allowed | NO |

ID check on 2027-01-01: no branch, note or PR used `DPT-PLAN-030`. `DPT-PLAN-022` and `-023` were taken by the core workstream on the same day. Agreed with it: core 022 to 029, frontend 030 to 039.

## Goal

One plan for the website's side of the live pages: how a page asks, confirms and is sent, the status of each answer, the 404, sign-in and sign-out, credits, and the build. **In scope:** contract, text for the change of the 404, proposed map change MC-3, tests to be written, proposed words. **Out of scope:** code, the service, UP-G1, real data.

**Why now:** the plan for the read service was merged on 2026-12-26 (#63). Its section 13.1 and the open points FB-01 to FB-17 leave their answers to "the plan of U07-B".

**Dependencies:** for the merge none that is open. For building, sections 2, 12 and 13 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P030-1 to P030-4, the one receipt is written, and the Owner merges.

## Session register

### Session S1: trial and plan r1

State: CLOSED. 2026-12-26 to 2027-01-01. Class B. Starting SHA `eb792e6f834034ffb802c25ed70c209c8b0bb875`.

- **Work:** [[DPT-PLAN-030_Live_Pages_Connection]] r1, [[DPT-PLAN-030_Live_Text_Owner_Table]], request [[DPT-PLAN-030_r1_Review_Request]].
- **Decisions of the Owner or a reviewer:** none. **Proposals of the agent:** the gate (section 3), 404 at the record's own address (6), MC-3 (2), 303 for a missing session (5), the reading of LO-07 (7), no dates for a brand (8).
- **Found:** a page of Next.js cannot send the demanded statuses, a route handler can; then H-1 and H-2 are not needed. SP-04 and LO-07 of SUS-1 contradict each other in one case. READ-1 has no field for a note of changes, which LT-23 promises.
- **Checks:** author's trial, 55 of 55 in the last run, Chrome and Edge. **No acceptance evidence.** Documentation checks: see the report.
- **Not run:** T030-01 to T030-21, T20-W1 to T20-W11, the tests of the website, service and database (no code changed), planning review, security review.
- **Limits:** UP-G1 stays BLOCKED. The sketch lies only on the author's computer.
- **Shared pages not changed here:** project status, backlog and logs, as on the branch of #64, so that the open branches do not collide. The core workstream edits them on that branch and takes over the entry for this task from section "For the shared pages" below.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

## For the shared pages

> **2027-01-01, DPT-PLAN-030 (U07-B, frontend).** Plan r1 is written: live pages through a route handler with the right status, 404 at the record's own address, sign-in relay, proposed map change MC-3. Not reviewed, LOCAL_ONLY. Nothing may be built. UP-G1 stays BLOCKED. #56 stays at 12 of 14: the listening answers, and then the second look, are missing.

Report and summary: [[2027-01-01_DPT-PLAN-030_S1_Report]], [[2027-01-01_DPT-PLAN-030_S1_Summary]]. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 | |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-030/2027-01-01_DPT-PLAN-030_S1_Report.md` | `955c1f6636ca38ed42c8f35217439e7f741b73c38e262734d713bfca6e77b508` | PUBLIC_SAFE |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-030/2027-01-01_DPT-PLAN-030_S1_Summary.md` | `82324eef9971852f194810630596729845f2ee91c022185663c4aefaf464163f` | PUBLIC_SAFE |
