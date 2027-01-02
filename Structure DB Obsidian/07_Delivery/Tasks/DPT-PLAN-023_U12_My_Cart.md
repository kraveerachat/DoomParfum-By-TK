---
id: DPT-PLAN-023
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-02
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
| PR | [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66), Draft at `51e1d11c29eb29e92f2deb98ea35ec1b107b087b`. The commits of S4 are LOCAL_ONLY |
| State | r2 was reviewed: CHANGES REQUIRED. **r3 answers the open points and waits for the delta review.** Nothing is in force. **No building task may start** |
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

### Session S2: review of r1, r2

State: CLOSED. 2027-01-01, in Bangkok the night to 2027-01-02. Class C, part of a sprint (§4.8). Starting SHA `ee630625d930dab768089538dd367abbf16e13db`.

- **Publication (Human Owner, "Publish all three"), done before this session:** [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) at the starting SHA, Draft, 14:13 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** r1 `CHANGES REQUIRED`: F23-01 HIGH, F23-02 to F23-04 MEDIUM. Nothing run, no security approval. [[2027-01-01_DPT-PLAN-023_r1_Planning_Review]]
- **Work:** [[DPT-PLAN-023_My_Cart_First_Private_Write]] **r2** at `b5de4ca51533831b15f1b5922c5c320b082a6a7d`, SHA-256 `9679a87ff4db618cb55615c0a4d705f572081dddb1fdc3597ae41b27a82fc1de`; request [[DPT-PLAN-023_r2_Delta_Review_Request]]. All findings hold. Answered: every answer about the cart is protected and confirmed, UP-G1 included; numbers against late repeats, as an open amendment for part 1 only; own entry and perfume apart; one boundary for session, permission and commit. `main` `070e1e0` was taken over.
- **Decisions of the Owner:** none about the content.
- **Checks:** author's trial for r2: 19 of 19 and 5 of 5 as expected, **no acceptance evidence;** documents: report, section 6.
- **Not run:** T23-01 to T23-19; tests of the database, U03 and the website (no code changed); security review.
- **Next action:** publication of the new commits, if the Owner allows it; the delta review; then P23-1 and P23-2, the one receipt and the Owner's merge.

**Report and summary of S2 are shared (§4.8)** and not part of this branch. Record task DPT-PLAN-015, session S48, branch `plan/dpt-plan-022-notes-and-materials` ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), commit `d117faeca77a0e80adf48bd6212bde5288450ffa`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S48_Report.md` | `6d92461d5078578afc80b5e878ea81aa3058c1bd8aec0ed4c312a14a95b62100` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S48_Summary.md` | `dd16d03f5cec5900d4621515c28faead635f056caaac9c9a9d1551ad6b052af6` |

### Session S3: correction before the publication

State: CLOSED. 2027-01-01, in Bangkok the night to 2027-01-02. Class C, small correction; its record is this entry.

- **Work:** the revision label in the header was corrected (it still said r1); no other line changed. **The text to review is now** commit `8174682baf6a14c732313cc8b624e4234c4db717`, SHA-256 `232cb942370c9899add9af1cf728b46a6200587c9fe7993acb12e412d2947d5d`. Request and review record follow.
- **Checks:** documentation validator, `git diff --check`, scan for private data: as in S2, 0 messages caused by this branch.
- **Not run:** the same as in S2. **Next action:** unchanged.

### Session S4: delta review of r2, r3

State: CLOSED. 2027-01-02. Class C, part of a sprint (§4.8). Starting SHA `51e1d11c29eb29e92f2deb98ea35ec1b107b087b`.

- **Publication (Human Owner, "Publish all four"), done before this session:** S2 and S3 on [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) at the starting SHA, Draft, 2027-01-01 16:17:13 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** CHANGES REQUIRED. F23-01 and F23-04 closed; F23-02 and F23-03 still open; new: F23-R2-01, F23-R2-02 (MEDIUM), F23-R2-03 (LOW). Nothing run, no security approval. [[2027-01-02_DPT-PLAN-023_r2_Delta_Review]]
- **Work:** [[DPT-PLAN-023_My_Cart_First_Private_Write]] **r3** at `e3846c5bdc1531916ba58359dec8a6e90c59d3e7`, SHA-256 `3222805ec549e991b79b05160b86430511b5101e655c4bc1abef401e3d01e7cf`; request [[DPT-PLAN-023_r3_Delta_Review_Request]]. All open points hold. Answered: counter and random mark instead of a time, for the entry and for the cart; 404 for a hidden perfume also if it is in the own cart, with one order of results; "allowed" and "stored" apart, with a row for an end date while the commit runs.
- **Decisions of the Owner:** none about the content.
- **Checks:** documentation validator (`--task IMP-P1-02`) 1 message, not a clean result, about a tool file that this branch does not change; 0 caused by this branch. Its own tests 27 of 27 (run once, on the branch of DPT-PLAN-022; the code is the same). `git diff --check` clean; scan for private data and secrets 0 hits; no conflict with `main` `070e1e0`. Author's trial: calculation over all sequences of four changes, five behaviours of the clock; no database. **No acceptance evidence.**
- **Not run:** every acceptance test of this contract; tests of the database, U03 and the website (no code changed); security review.
- **Next action:** publication of the new commits, if the Owner allows it; the delta review; then P23-1 and P23-2, the one receipt and the Owner's merge.

**Report and summary of S4 are shared (§4.8)** and not part of this branch. Record task DPT-PLAN-015, session S49, branch `plan/dpt-plan-022-notes-and-materials` ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), commit `f79b4a89d0fef0710d0797ba28fe98a34903fe77`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-02_DPT-PLAN-015_S49_Report.md` | `b49f9045fc662ee0b65ccce39959c3c48efebf0120e3c1e90fa4358272635de8` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-02_DPT-PLAN-015_S49_Summary.md` | `559675bb162335464f3eeda00fd171e6dcfb3f468411c497ab5bddb4791ad871` |
