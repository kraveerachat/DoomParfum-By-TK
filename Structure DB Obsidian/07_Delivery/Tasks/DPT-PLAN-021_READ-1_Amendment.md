---
id: DPT-PLAN-021
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, planning-amendment, read, provenance, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-021: amendment to READ-1, the source address in a list

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING AMENDMENT, documentation only. Class C, §3.6 and §3.4 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-021-read-1-source-address`, from `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| PR | [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64), **MERGED by the Human Owner** on 2027-01-01 at 15:15:19 UTC, `070e1e04fdc9811ea2a215b10536e3c734153f31` |
| State | **r2 is accepted as planning** by the reviewer and the Owner (P21-1). The receipt is written. **In force since the merge.** No building task may start |
| Production mutation allowed | NO |

ID check on 2026-12-26: no branch, commit or note used `DPT-PLAN-021`.

## Goal

READ-1 forbids source addresses in a list and at the same time asks for the complete origin. One sentence is changed, so that a list may carry the address. **In scope:** this sentence, four rules for it, the effect on the other plans. **Out of scope:** every other part of READ-1, code, a permission, what the website's pages show.

**Why it is needed:** without a decision the list and the search of the first real catalogue would always be empty. Found in DPT-PLAN-020 ([#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63)), section 7. Its planning reviewer advised way A and asked for a separate text.

**Dependencies:** for the merge none that is open; it is planned after #63, because this branch then carries the last records. It rests on READ-1 and DPT-PLAN-019, both on `main`.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P21-1, the one receipt is written, and the Owner merges.

## Session register

### Session S1: r1

State: CLOSED. 2026-12-26. Class C, part of a sprint (§4.8). Starting SHA `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`.

- **Work:** [[DPT-PLAN-021_READ-1_Source_Address_in_Lists]] r1 at `c725fdd5b889b9efd226b4ec599171490f38c669`, SHA-256 `39f6256385f536e877912b06f0671a64f35102f0d9ce76f4cda30c99343cf936`; request [[DPT-PLAN-021_r1_Review_Request]].
- **Decisions of the Owner:** none. **Reviewer:** the advice for way A was given with the review of DPT-PLAN-020 r3, as advice only. **Routine decisions of the agent,** proposals until the Owner merges: a separate text instead of an edit of the accepted file; the same origin in list and single perfume (R1); an address is never dropped to save space (R2).
- **Found:** no other accepted text keeps the address out of a list; the shared cases C-02 to C-08 and the website's check already accept it; the reading login of DPT-PLAN-019 needs no new right.
- **Checks:** greatest size calculated from the limits of READ-BUDGET-1, one record always fits. **No acceptance evidence.** Every quote compared with its source; documentation validator 1 message (`--task IMP-P1-02`), about a tool file that this branch does not change, not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T21-01 to T21-06; every test of the database, U03 and the website (no code changed); planning review; security review.
- **Limits:** the calculation lies only on the author's computer; its hash is in section 5 of the text.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

**The report and summary are shared (§4.8) and not part of this branch.** Record task DPT-PLAN-015, session S45, branch `plan/dpt-plan-020-read-service`, commit `33be0a04cc4b5049db35c2f86dbfa8999bfd87f3`. Availability: **LOCAL_ONLY.** The overview pages are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S45_Report.md` | `df4cfaa06266ecf0d91366a682d22494621b7466e0cd7a052c7194e3e16955ac` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S45_Summary.md` | `010ca7eb4bc6dd264db6012bf8e557042061ba97da1f15b4503842292c24b442` |

### Session S2: the review of r1, r2

State: CLOSED. 2026-12-26. Class A, part of a sprint (§4.8). Starting SHA `d9f9e1e5b38be2f301f4e16c7dd2232c067e6064`.

- **Publication (Human Owner, "Publish both"), done before this session:** [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) created as Draft at the starting SHA, 2026-12-26 at 05:38 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** `CHANGES REQUIRED` for one point, F21-01, MEDIUM; Q21-1 and Q21-2 satisfied, Q21-3 not. Way A stays recommended. Stored unchanged: [[2026-12-26_DPT-PLAN-021_r1_Planning_Review]].
- **Work:** **r2** at `462ede33e11f53009efe2ca6ef9142965b6d4b1e`, SHA-256 `3d42c2ffd30478856ed84e5491f766d0addb7fff8e509c7e9c57a4264fc5c917`; request [[DPT-PLAN-021_r2_Confirmation_Request]]. The finding holds: four cases C1 to C4 with one result each, T21-01 to T21-03 follow them. The duty to show a demanded notice goes to U07-B.
- **Routine decisions of the agent,** proposals until the Owner merges: the wording of T20-26 for the time after the merge stands here, because DPT-PLAN-020 r4 was accepted for its exact bytes.
- **Checks:** every quote compared with its source; documentation validator 1 message (`--task IMP-P1-02`), about a tool file that this branch does not change, not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T21-01 to T21-06; the calculation of sizes (not changed); tests of the database, U03 and the website (no code changed); the confirmation of r2; security review.
- **Next action:** publication of the new commits, if the Owner allows it; then the confirmation of r2; then P21-1, the one receipt and the merge by the Owner.

**The report and summary are shared (§4.8) and not part of this branch.** Record task DPT-PLAN-015, session S46, branch `plan/dpt-plan-020-read-service` ([#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63)), commit `a7ed0c1aad722dd176bf8a52730ba576baa11784`. Availability: **LOCAL_ONLY.** The overview pages are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S46_Report.md` | `4e946f290276cc3f473c522562e9ffa8997f12555ba2c86f1c796c55f0f5fe9d` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-26_DPT-PLAN-015_S46_Summary.md` | `8aa39fe6c12a75f14671bc95fd7a605e1ac1755c16188577ba6238720b6f44b6` |

### Session S3: r2 accepted as planning, Owner decision, receipt

State: CLOSED. 2027-01-01. Class A, part of a sprint (§4.8). Starting SHA `65e89de36f4a46365e4e1c9da5243e602efb6efd`.

- **Publication (Human Owner, "Publish both"), done before this session:** [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) at the starting SHA, still Draft, 2026-12-26 at 06:28 UTC. The permission has ended.
- **Merge of #63 by the Human Owner:** 2026-12-26 at 07:17:17 UTC, `eb792e6f834034ffb802c25ed70c209c8b0bb875`. `main` was taken into this branch without a conflict.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** r2 (`462ede33e11f53009efe2ca6ef9142965b6d4b1e`) **ACCEPT AS PLANNING.** F21-01 closed, no new finding. Nothing run, no security approval. [[2027-01-01_DPT-PLAN-021_r2_Confirmation]]
- **Human Owner decision: P21-1 yes.** Exact words and limits: [[Post_PR30_Owner_Decision_Register]], section 25.
- **Work:** review record, register revision 15, receipt, and the shared records of S47. **The text was not changed after the review.** The one receipt: `08_Operations/Receipts/2027-01-01_210853_DPT-PLAN-021_READ-1_Amendment_Planning.md`.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 51 messages (`--task IMP-P1-02`), not a clean result, 0 caused by this branch; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T21-01 to T21-06; tests of the database, U03 and the website (no code changed); security review.
- **Next action:** publication of the new commits and Ready for Review, if the Owner allows it; then the merge by the Owner. It is recorded on the branch of DPT-PLAN-022 or DPT-PLAN-023, not in a PR of its own.

**The report and summary are shared (§4.8).** Record task DPT-PLAN-015, session S47, on this branch, commit `d2d45947cc8f8a7f75f8a71c4014eac5628eb64b`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Report.md` | `85841cc2c5a5620c9daace438520ff412840bf70103583d093117007bb71ad29` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Summary.md` | `8a509630b6e0a6b96b73bd817235763f1c1fb10d70acb7c7256e56d329fb4073` |
