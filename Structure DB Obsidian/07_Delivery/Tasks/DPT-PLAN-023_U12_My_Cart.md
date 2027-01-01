---
id: DPT-PLAN-023
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, planning, private-data, cart, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-023: My Cart, part 1 of U12

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class C, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-023-my-cart`, from `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| PR | NOT CREATED. The commits are LOCAL_ONLY |
| State | r1 is ready for the planning review. Nothing is in force. **No building task may start** |
| Production mutation allowed | NO |

ID check on 2027-01-01: no branch, commit or note used `DPT-PLAN-023`. Both workstreams agreed that Core uses 022 to 029 and Frontend 030 to 039.

## Goal

Split U12 and write the first "private write contract" that the merged map asks for. **In scope:** My Cart (add, note, remove, see), the rules for every private write, tests. **Out of scope:** shops, "ordered", purchases, bottles, dashboard, the page, the amendment of U03 for a second login, code.

**Why now:** the Owner put U01 to U13 in scope on 2027-01-01 (BIG-01). No building task is free to start. This contract waits for nobody, and it found one problem that concerns the parts before it (section 7).

**Dependencies:** for the merge none that is open. For building, section 9 of the contract.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P23-1 and P23-2, the one receipt is written, and the Owner merges.

## Session register

### Session S1: r1

State: CLOSED. 2027-01-01. Class C, part of a sprint (§4.8). Starting SHA `eb792e6f834034ffb802c25ed70c209c8b0bb875`.

- **Work:** [[DPT-PLAN-023_My_Cart_First_Private_Write]] r1 at `281a150f2ecfc9e62c2e13534d64129ab66d5c86`, SHA-256 `7378bb143c3a9c6ac066a84a05bd4e0bfe1a2c71f625f4ff1534832e89af8a0b`; request [[DPT-PLAN-023_r1_Review_Request]].
- **Decisions of the Owner:** the direction BIG-01. None about the content. **Routine decisions of the agent,** proposals until the Owner merges: requests that name the wanted state, a version instead of stored keys, a login of its own with one function.
- **Found in a trial with invented data:** a login with `dpt_writer` could end every permission of the catalogue, because both lie in one private area; the database alone would let a hidden perfume in again; every small write checks the whole stock, about 10 seconds with note lists and about 1 second with one more index.
- **Checks:** author's trial, 23 of 23 as expected, throw-away containers without network, removed afterwards. **No acceptance evidence.** The checks of the documents are in the shared report.
- **Not run:** T23-01 to T23-14; every test of the database, U03 and the website (no code changed); planning review; security review.
- **Limits:** the trial files lie only on the author's computer; their hashes are in section 8 of the contract.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

**The report and summary are shared (§4.8) and not part of this branch.** Record task DPT-PLAN-015, session S47, branch `plan/dpt-plan-021-read-1-source-address` ([#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64)), commit `d2d45947cc8f8a7f75f8a71c4014eac5628eb64b`. Availability: **LOCAL_ONLY.** The overview pages are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Report.md` | `85841cc2c5a5620c9daace438520ff412840bf70103583d093117007bb71ad29` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Summary.md` | `8a509630b6e0a6b96b73bd817235763f1c1fb10d70acb7c7256e56d329fb4073` |
