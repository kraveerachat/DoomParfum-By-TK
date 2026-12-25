---
id: DPT-PLAN-020
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, planning, service, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-020: read service for name and brand (U06, first part)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-020-read-service`, from `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| PR | NOT CREATED. Everything is LOCAL_ONLY |
| State | r2 written, **not reviewed.** Nothing is in force. **No building task may start** |
| Production mutation allowed | NO |

ID check on 2026-12-26: no branch, commit, note or PR used `DPT-PLAN-020` or `IMP-READ-02`.

## Goal

One plan for the service that answers the website for name and brand: requests, order of the steps, page handles, refusals, and how a finished answer is handed over. **In scope:** contract and the tests to be written. **Out of scope:** code, the U03 candidate in #43, the pages (U07-B), real data, notes, a permission.

**Why it is needed:** DPT-PLAN-017, section 8, and DPT-PLAN-019, section 13, leave decisions to "the plan of U06". SUS-1 r8 called the controlled handing over "not demonstrated".

**Dependencies:** for the merge none that is open. For building, section 14 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P20-1 and P20-2, the one receipt is written, and the Owner merges. The security review of sections 4, 5, 8 and 10 is needed before building starts.

## Session register

### Session S1: plan r1 and r2

State: CLOSED. 2026-12-26. Class B, part of a sprint (§4.8). Starting SHA `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`.

- **Work:** [[DPT-PLAN-020_Read_Service_Name_and_Brand]] r1 at `0d1551b905aadfad9b182a89bb6df016828c029d`, then **r2** at `8c52488e99a928cbedb653d0c7226d08911a55ee`, SHA-256 `b31668f9ae313ef962ad7350f8e82db64ac5eb10252af38a3b8bb1eefc09ec0c`; request [[DPT-PLAN-020_r2_Review_Request]]. r1 was never sent. The author compared its quotes with their sources and corrected two places (plan, section 18).
- **Decisions of the Owner or a reviewer:** none. **Routine decisions of the agent,** with reasons in the plan: "not available" as an error with 404 (6.1); a shorter page instead of a refusal (6.2); no source address in lists (7); no mark in U03's memory for permissions (8); handing over in one step without waiting (8). They are proposals until the Owner accepts the plan.
- **Found:** the ordinary way of sending can let an answer out after the session has ended (8); no merged plan names who builds the encrypted hop between website and service (10); READ-1 says two things about source addresses in lists (7).
- **Checks:** author's trial with U03's published code and invented data: 20 of 20 expected results plain, 20 of 20 encrypted; the website's validator accepted 4 of 4 shortened pages. **No acceptance evidence.** Tests of the documentation validator 27 of 27; documentation validator 51 messages (`--task IMP-P1-02`), not a clean result: 50 are old links that stand in `main` in the same files and are reported because these files changed, 1 is about a tool file that this branch does not change; 0 caused by this branch. `git diff --check` clean; scan for private data and secrets 0 hits; no conflict with `main`.
- **Not run:** T20-01 to T20-21 as acceptance tests; the tests of U03, database and website (no code changed); planning review; security review.
- **Limits:** login binding, database connection and last look were stand-ins. The sketch lies only on the author's computer; hashes in section 15 of the plan. The gate of SUS-1 for the controlled handing over stays open.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

**The report and summary are shared (§4.8).** Record task DPT-PLAN-015, session S43, on this branch, commit `fc9e24b63af8235c9f02c249259609ac7f16d899`. Availability: **LOCAL_ONLY.** The former branch of the record task is merged (#62), and a PR for records alone is not created.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S43_Report.md` | `804712f6b7b43269c45bdc667fcb177e0826df8d3eceb3089eb1b4ac1a8ca99f` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S43_Summary.md` | `e6846b3e37bb23dd8e3c81da870dc64aeef227778e5a96ce495222dc373ecb31` |
