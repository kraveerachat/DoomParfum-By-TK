---
id: DPT-PLAN-022
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-01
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
| PR | NOT CREATED. The commits are LOCAL_ONLY |
| State | r1 is ready for the planning review. Nothing is in force. **No building task may start** |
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
