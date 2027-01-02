---
id: DPT-PLAN-022
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, identity, notes, vocabulary, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-022: materials and notes, the second part of U02

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class C, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-022-notes-and-materials`, from `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| PR | [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65), MERGED by the Owner 2027-01-02T10:07:03Z as `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| State | **MERGED, in force.** r2 was accepted as planning by the reviewer and the Owner (P22-1 to P22-3 yes) |
| Production mutation allowed | NO |

ID check on 2027-01-01: no branch, commit or note used `DPT-PLAN-022`.

## Goal

U02-MN had no contract. This task writes it: what a note is, when two words are the same note, who decides, how a list of notes is taken over, and what the later parts take over. **In scope:** the contract, its tests, one small later program as a proposal. **Out of scope:** any single word, DATA-04, records on hold, storing, reading, showing and comparing notes.

**Why now:** the Owner put the whole programme U01 to U13 in scope on 2027-01-01 (BIG-01). Every building task waits for U03 or for a decision of a person. This contract waits for neither, and U04 whole, U08, U10 and U11 need it.

**Dependencies:** for the merge none that is open. It rests on policy r4 and on DATA-02, 03 and 05, all in force. DATA-04 is PENDING; section 5 of the contract is checked again after the answer.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P22-1 to P22-3, the one receipt is written, and the Owner merges.

## Session register

### Session S1: r1

State: CLOSED. 2027-01-01. Class C, part of a sprint (§4.8). Starting SHA `eb792e6f834034ffb802c25ed70c209c8b0bb875`.

- **Work:** [[DPT-PLAN-022_Notes_and_Materials_Contract]] r1 at `f5ed370642a5c2f30ab8616e2662c423c1b529c9`, SHA-256 `d13166118be4ff3f523bc8ab95ffe9797ffe0b5428ab5bf4db2c7435d9f4d07c`; request [[DPT-PLAN-022_r1_Review_Request]].
- **Decisions of the Owner:** the direction BIG-01. None about the content. **Routine decisions of the agent,** proposals until the Owner merges: a note is a word, not a plant; in doubt two notes; an own vocabulary file as the source of accepted words; all layers from one source.
- **Found in a trial with invented words:** a double word is noticed only when a list uses it; the database does not stop a pyramid out of two sources; when the permission of a list ends, the whole perfume disappears for a reader; when the permission of one note's name ends, a simple reader would show a shorter list; with note lists in the size of the dataset one write takes about 10 seconds and holds up every reader, with one more index about 1 second.
- **Checks:** author's trial on the unchanged database, 48 of 48 as expected, throw-away container without network, removed afterwards; the comparison of letters in Python and PostgreSQL, 613 letters, 5 differences, all with one letter that the contract excludes. **No acceptance evidence.** The checks of the documents are in the shared report.
- **Not run:** T22-01 to T22-12; every test of the database, U03 and the website (no code changed); planning review; security review.
- **Limits:** the trial files lie only on the author's computer; their hashes are in section 9 of the contract. The dataset itself was not read again; the numbers come from the audit of 2026-11-14.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

**The report and summary are shared (§4.8) and not part of this branch.** Record task DPT-PLAN-015, session S47, branch `plan/dpt-plan-021-read-1-source-address` ([#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64)), commit `d2d45947cc8f8a7f75f8a71c4014eac5628eb64b`. Availability: **LOCAL_ONLY.** The overview pages are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Report.md` | `85841cc2c5a5620c9daace438520ff412840bf70103583d093117007bb71ad29` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S47_Summary.md` | `8a509630b6e0a6b96b73bd817235763f1c1fb10d70acb7c7256e56d329fb4073` |

### Session S2: review of r1, r2

State: CLOSED. 2027-01-01, in Bangkok the night to 2027-01-02. Class C, part of a sprint (§4.8). Starting SHA `1c86785d5ae24d05f7f0aefaa3cb3c3b5ed2153f`.

- **Publication (Human Owner, "Publish all three"), done before this session:** [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) at the starting SHA, Draft, 14:13 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** r1 `CHANGES REQUIRED`: F22-01 to F22-04, three MEDIUM and one LOW. Nothing run, no security approval. [[2027-01-01_DPT-PLAN-022_r1_Planning_Review]]
- **Work:** [[DPT-PLAN-022_Notes_and_Materials_Contract]] **r2** at `0759a932a13b841006f77e9390717a04dd425fb3`, SHA-256 `3360e97cb6050aba10b6810c1a3730c5a7747991560a1efb1a7837491144d98b`; request [[DPT-PLAN-022_r2_Delta_Review_Request]]. All findings hold. Answered: proof for equal meaning and rules against contradictions; origin and permission for each word; complete comparison of two lists, a disagreement stops only the notes; exact list of 522 signs. Own correction: NFC for storing, because r1 refused normal Thai spelling. `main` `070e1e0` was taken over.
- **Decisions of the Owner:** none about the content.
- **Checks:** author's trial for r2: comparison of 691,332 texts in six language settings, **no acceptance evidence;** documents: report, section 6.
- **Not run:** T22-01 to T22-15; tests of the database, U03 and the website (no code changed); security review.
- **Next action:** publication of the new commits, if the Owner allows it; the delta review; then P22-1 to P22-3, the one receipt and the Owner's merge.

**Report and summary of S2 are shared (§4.8)** on this branch. Record task DPT-PLAN-015, session S48, branch `plan/dpt-plan-022-notes-and-materials` ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), commit `d117faeca77a0e80adf48bd6212bde5288450ffa`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S48_Report.md` | `6d92461d5078578afc80b5e878ea81aa3058c1bd8aec0ed4c312a14a95b62100` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-01_DPT-PLAN-015_S48_Summary.md` | `dd16d03f5cec5900d4621515c28faead635f056caaac9c9a9d1551ad6b052af6` |

### Session S3: correction before the publication

State: CLOSED. 2027-01-01, in Bangkok the night to 2027-01-02. Class C, small correction; its record is this entry.

- **Work:** the revision label in the header was corrected (it still said r1); no other line changed. **The text to review is now** commit `9e56a90f8caa8a55f69388238238594b6117541a`, SHA-256 `cc774a594a42131b60807a72e88169e77f660616cbe1e27ab1d55a3edc30ef0e`. Request and review record follow.
- **Checks:** documentation validator, `git diff --check`, scan for private data: as in S2, 0 messages caused by this branch.
- **Not run:** the same as in S2. **Next action:** unchanged.

### Session S4: delta review of r2

State: CLOSED. 2027-01-02. Class C, part of a sprint (§4.8). Starting SHA `9adb3aa32d78c0c3a909164a90b09108ddeb7a4f`.

- **Publication (Human Owner, "Publish all four"), done before this session:** S2 and S3 on [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) at the starting SHA, Draft, 2027-01-01 16:17:13 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** ACCEPT AS PLANNING. F22-01 to F22-04 closed, no new finding. Nothing run, no security approval. [[2027-01-02_DPT-PLAN-022_r2_Delta_Review]]
- **Work:** text unchanged, the accepted bytes are those of `9e56a90f8caa8a55f69388238238594b6117541a`. Review record, register revision 16, receipt [[2027-01-02_135800_DPT-PLAN-022_Notes_and_Materials_Planning]], overview pages.
- **Decisions of the Owner:** P22-1, P22-2 and P22-3: yes, 2027-01-02, [[Post_PR30_Owner_Decision_Register]], section 26.
- **Checks:** documentation validator (`--task IMP-P1-02`) 51 messages, not a clean result: 50 are old links that stand in `main`, 1 is about a tool file that this branch does not change; 0 caused by this branch. Its own tests 27 of 27 (run once, on the branch of DPT-PLAN-022; the code is the same). `git diff --check` clean; scan for private data and secrets 0 hits; no conflict with `main` `070e1e0`.
- **Not run:** every acceptance test of this contract; tests of the database, U03 and the website (no code changed); security review.
- **Next action:** publication of these commits and "Ready for Review", if the Owner allows it; the Owner's merge; then `IMP-VOC-01` on its own branch.

**Report and summary of S4 are shared (§4.8)** on this branch. Record task DPT-PLAN-015, session S49, branch `plan/dpt-plan-022-notes-and-materials` ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), commit `f79b4a89d0fef0710d0797ba28fe98a34903fe77`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2027-01-02_DPT-PLAN-015_S49_Report.md` | `b49f9045fc662ee0b65ccce39959c3c48efebf0120e3c1e90fa4358272635de8` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2027-01-02_DPT-PLAN-015_S49_Summary.md` | `559675bb162335464f3eeda00fd171e6dcfb3f468411c497ab5bddb4791ad871` |

## Events after the receipt

The receipt is never edited, so they stand here.

- 2027-01-02T09:36:33Z: published at `44c6beb2b06f29d56540854186655e1355e6cc5a` and set Ready for Review, by the Owner's word "Publish all four". That authorization has ended.
- 2027-01-02T10:07:03Z: merged by the Owner as `7d23b7ccc33d367829d93f29e03c3280a732e6ae`. The plan on `main` is byte for byte the reviewed r2.
