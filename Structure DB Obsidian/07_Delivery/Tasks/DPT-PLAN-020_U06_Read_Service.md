---
id: DPT-PLAN-020
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-01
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
| PR | [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63), **MERGED** by the Owner on 2026-12-26 at 07:17:17 UTC, `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| State | **r4 is accepted as planning** by the reviewer and the Owner (P20-1, P20-2). The receipt is written. **In force since the merge of #63.** No building task may start |
| Production mutation allowed | NO |

ID check on 2026-12-26: no branch, commit, note or PR used `DPT-PLAN-020` or `IMP-READ-02`.

## Goal

One plan for the service that answers the website for name and brand: requests, order of the steps, page handles, refusals, and how a finished answer is handed over. **In scope:** contract and the tests to be written. **Out of scope:** code, the U03 candidate in #43, the pages (U07-B), real data, notes, a permission.

**Why it is needed:** DPT-PLAN-017, section 8, and DPT-PLAN-019, section 13, leave decisions to "the plan of U06". SUS-1 r8 called the controlled handing over "not demonstrated".

**Dependencies:** for the merge none that is open. For building, section 14 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P20-1 and P20-2, the one receipt is written, and the Owner merges. The security review of sections 4, 5, 8, 9 and 10 is needed before building starts, and a decision about the source address in lists (section 7; way A is proposed as DPT-PLAN-021).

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

### Session S2: the review of r2, plan r3

State: CLOSED. 2026-12-26. Class A, part of a sprint (§4.8). Starting SHA `9137118276ff22d6493414cb8923c68104ee85d1`.

- **Publication (Human Owner, "Publish draft PR"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) as Draft at the starting SHA, 2026-12-25 at 17:35 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** `CHANGES REQUIRED` for r2; F20-01 HIGH, F20-02 to F20-06 MEDIUM, F20-07 LOW; Q20-2 and Q20-5 satisfied. Stored unchanged: [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]].
- **Work:** plan **r3** at `35204631156e1db6e3c10ce6625f0d2ee5c28c2e`, SHA-256 `d24324fe968cd2a15aba1b6feebedce5efcebc64dec2b520580f75644d68802b`; request [[DPT-PLAN-020_r3_Delta_Review_Request]]. All seven findings hold; section 18 of the plan says where each is answered. The points FB-05, FB-06, FB-07 and FB-10 of the website work are compared in section 11.2.
- **Routine decisions of the agent,** proposals until the plan is accepted: a number for rights and selection, a shared database lock and a second look at the confirmation (8); 401 only if the session has ended (9.2); a list shows a perfume without its source address only if that is recorded as allowed (7).
- **Found:** a list needs a change of a merged contract, READ-1 or DPT-PLAN-018 with -019 (7). Named, not made.
- **Checks:** author's trial with U03's published code, a throw-away PostgreSQL and invented rows, 30 of 30 expected results; the end of an answer on the real server, 5 of 5. **No acceptance evidence.** Tests of the documentation validator 27 of 27; documentation validator 51 messages, not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T20-01 to T20-28 as acceptance tests; the tests of U03, database and website (no code changed); the confirmation of r3; security review.
- **Limits:** the real server and the real database were not tried in one run; U05 was a sketch. The gate of SUS-1 for the controlled handing over stays open.
- **Next action:** publication of the new commits, if the Owner allows it; then the confirmation of r3.

**The report and summary are shared (§4.8).** Record task DPT-PLAN-015, session S44, on this branch, commit `b801c657e483d21b8904e91a36ec74b543756e67`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S44_Report.md` | `4346663c67603e29f6148917c7e2a41e33b71287ce8f04c01b6951fdf54c9565` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S44_Summary.md` | `8d05d3c528cbea7ac116597ef4bee122ba6dbe161a0b0c9631f5bdfbaf879218` |

### Session S3: the review of r3, plan r4

State: CLOSED. 2026-12-26. Class A, part of a sprint (§4.8). Starting SHA `80d6540bb2fabdd77e7ac4aced97dabec1db0902`.

- **Publication (Human Owner, "Publish PR 63"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at the starting SHA with a new description, still Draft, 2026-12-25 at 18:58 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** F20-01 to F20-07 closed at the planning level; Q20-1, Q20-3, Q20-4 satisfied as planning; Q20-6 not, because of the new **F20-R3-01, MEDIUM**; way A advised for lists. Result `CHANGES REQUIRED` for this point only. Stored unchanged: [[2026-12-26_DPT-PLAN-020_r3_Delta_Review]].
- **Work:** plan **r4** at `64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`, SHA-256 `44ea7bfa8d40ca4e013d2afdf5aaa7835b8ed49e797b8defda217fe3dcaa36eb`; request [[DPT-PLAN-020_r4_Confirmation_Request]]. T20-12 checks the service alone; the website's part is T20-W1 to T20-W11 in the new section 13.1, required and not tested.
- **Routine decisions of the agent,** proposals until the plan is accepted: the numbers T20-W1 to T20-W11; APP03-T48, T52 and T56 split in the same way.
- **Checks:** every quote compared with its source; sections 1, 2, 4 to 9, 11.1 and 15 compared with r3, the same; tests of the documentation validator 27 of 27; documentation validator 51 messages (`--task IMP-P1-02`), not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T20-01 to T20-28 and T20-W1 to T20-W11; the trials of r2 and r3, as the reviewer asked; tests of U03, database and website (no code changed); the confirmation of r4; security review.
- **Limits:** the gate of SUS-1 for the controlled handing over and UP-G1 stay open. A closed planning finding shows nothing about a running service.
- **Next action:** publication of the new commits, if the Owner allows it; then the confirmation of r4; then P20-1 and P20-2.

**The report and summary are shared (§4.8).** Record task DPT-PLAN-015, session S45, on this branch, commit `33be0a04cc4b5049db35c2f86dbfa8999bfd87f3`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S45_Report.md` | `df4cfaa06266ecf0d91366a682d22494621b7466e0cd7a052c7194e3e16955ac` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S45_Summary.md` | `010ca7eb4bc6dd264db6012bf8e557042061ba97da1f15b4503842292c24b442` |

### Session S4: r4 accepted as planning, Owner decisions, receipt

State: CLOSED. 2026-12-26. Class A, part of a sprint (§4.8). Starting SHA `08258e43cb62688c01ed8bb025a967af5555a4bc`.

- **Publication (Human Owner, "Publish both"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at the starting SHA with a new description, still Draft, 2026-12-26 at 05:38 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** r4 (`64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`) **ACCEPT AS PLANNING.** F20-R3-01 closed, Q20-6 satisfied as planning, no new finding. Nothing run, no security approval. [[2026-12-26_DPT-PLAN-020_r4_Confirmation]]
- **Human Owner decisions,** asked and answered together: **P20-1 yes; P20-2 yes.** Exact words and limits: [[Post_PR30_Owner_Decision_Register]], section 24.
- **Work:** review record, register revision 14, receipt, request for the security review [[2026-12-26_DPT-PLAN-020_Handover_Security_Review_Request]]. **The plan was not changed after the review.** The one receipt: `08_Operations/Receipts/2026-12-26_132427_DPT-PLAN-020_Read_Service_Planning.md`.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 51 messages (`--task IMP-P1-02`), not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits. No trial was repeated.
- **Not run:** T20-01 to T20-28 and T20-W1 to T20-W11; tests of U03, database and website (no code changed); security review.
- **Limits:** the gate of SUS-1 for the controlled handing over and UP-G1 stay open. No building task may start.
- **Next action:** publication of the new commits and Ready for Review, if the Owner allows it; then the merge by the Owner. The merge is recorded on the branch of [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64).

**The report and summary are shared (§4.8).** Record task DPT-PLAN-015, session S46, on this branch, commit `a7ed0c1aad722dd176bf8a52730ba576baa11784`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S46_Report.md` | `4e946f290276cc3f473c522562e9ffa8997f12555ba2c86f1c796c55f0f5fe9d` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S46_Summary.md` | `8aa39fe6c12a75f14671bc95fd7a605e1ac1755c16188577ba6238720b6f44b6` |

### After the merge (recorded 2027-01-01, DPT-PLAN-015 S47)

- **Publication (Human Owner, "Publish both"):** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at `1a4280c`, Ready for Review, 2026-12-26 at 06:28 UTC. The permission has ended.
- **Merge by the Human Owner:** 2026-12-26 at 07:17:17 UTC, `eb792e6f834034ffb802c25ed70c209c8b0bb875`. P20-1 and P20-2 are in force.
- **For the later building and acceptance records:** T20-26 is read together with DPT-PLAN-021, section 4, as soon as #64 is merged (wish of the reviewer).
