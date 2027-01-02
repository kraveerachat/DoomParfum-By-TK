---
id: DPT-PLAN-026
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, database, notes, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-026: storing notes, second part of U04

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-026-storing-notes`, from `main` `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| PR | NOT CREATED. LOCAL_ONLY |
| State | **r1 is written and waits for a planning review. It was not tried in a database.** Nothing is in force. **No building task may start** |
| Production mutation allowed | NO |

ID check on 2027-01-02: no branch, commit or note used `DPT-PLAN-026`. Core uses 022 to 029, Frontend 030 to 039. `MC-3` is used by DPT-PLAN-030, so the proposal here is `MC-4`.

## Goal

Write the storage contract for notes that DPT-PLAN-022, section 7, hands to U04-MN. **In scope:** storing a vocabulary version and the list of a perfume, taking back, end of a permission, who may write, the rule for reading, limits of time, tests, MC-4. **Out of scope:** reading and showing, a second source, Thai words, pictures of notes, matching, real words, code.

**Why now:** the contract for notes is in force since 2027-01-02, and this text waits for nobody.

**Dependencies:** for the merge none that is open. For building, section 11 of the contract.

**Accepted when:**

- [ ] The trial of section 12 has been done and its result stands in the text
- [ ] A planning reviewer who is not the author has given a verdict on the final revision
- [ ] The Owner has answered P26-1, P26-2 and P26-3
- [ ] The one receipt is written
- [ ] The Owner has merged

## Session register

### Session S1: r1

State: CLOSED. 2027-01-02. Class B. Starting SHA `7d23b7ccc33d367829d93f29e03c3280a732e6ae`.

- **Work:** [[DPT-PLAN-026_Storage_Contract_Notes]] r1 at `a0b7412716dbdccfc5627e1c14647fc4120f95e0`, SHA-256 `372abd44dfa8f468620cb4026329dcd973c1f72bcb283a14c854f6d7fcafa4ed`; request [[DPT-PLAN-026_r1_Review_Request]].
- **Decisions of the Owner:** none. **Proposals of the agent:** report, section 3.
- **Found by reading:** D1 to D8, section 2 of the contract.
- **Checks:** documentation validator: 1 message, the old one about test evidence of `validate_docs.py`, which `main` has too, 0 caused by this branch; `git diff --check` clean; scan of the added lines for private data: 0 hits; test merge with `main` without conflict. Run on the committed state.
- **Not run:** the trial; T26-01 to T26-21; every test of the database, U03 and the website (no code changed); planning review; security review.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review. The trial follows when a throw-away database may run.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-026/2027-01-02_DPT-PLAN-026_S1_Report.md` | `f5d9083b45a2763598bb87c1aa00e488aa6f0eaf28efb1a7b0d57445a040dbc7` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-026/2027-01-02_DPT-PLAN-026_S1_Summary.md` | `994bf1927b4501fb85944bf6837b0f32d3d1af6b5927be2c1745030ff5c38b1d` |
