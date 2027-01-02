---
id: DPT-PLAN-027
project: DoomParfum By TK
type: task
status: planning_review_ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, media, storage, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-027: taking in one picture (U08)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-027-picture-intake`, from `main` `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| PR | NOT CREATED. LOCAL_ONLY |
| State | **r1 is written and waits for a planning review. Its database part was not tried.** Nothing is in force. **No building task may start, no picture may be fetched** |
| Production mutation allowed | NO |

ID check on 2027-01-02: no branch, commit or note used `DPT-PLAN-027`, `MC-5`, `IMP-MEDIA-04` or `IMP-MEDIA-05`. Core uses 022 to 029, Frontend 030 to 039.

## Goal

Write the contract for U08: from a file in a person's hand to a stored, linked picture, and back. **In scope:** the form with a yes for each step, checking and storing, linking to one perfume, ending and deleting, who may write, tests, MC-5. **Out of scope:** any real picture, any right, a download program, pictures of notes, showing (U09), code.

**Why now:** DPT-PLAN-025 hands four steps to U08, and no text for them existed. This one waits for nobody.

**Dependencies:** for the merge none that is open. For building, section 11 of the contract.

**Accepted when:**

- [ ] The database trial has been done and its result stands in the text
- [ ] A planning reviewer who is not the author has given a verdict on the final revision
- [ ] The Owner has answered P27-1, P27-2, P27-3 and P27-4
- [ ] The one receipt is written
- [ ] The Owner has merged

## Session register

### Session S1: r1

State: CLOSED. 2027-01-02. Class B. Starting SHA `7d23b7ccc33d367829d93f29e03c3280a732e6ae`.

- **Work:** [[DPT-PLAN-027_Picture_Intake]] r1 at `c5edc3dd75c79562e28b237223d9770126bdad2d`, SHA-256 `d16459fbae86ec6d1ccb1e72d2529410a189076a10285d95fd239c2d6dbbbb67`; request [[DPT-PLAN-027_r1_Review_Request]].
- **Decisions of the Owner:** none. **Proposals of the agent:** report, section 3.
- **Found:** report, section 2.
- **Checks:** file trial, section 12 of the contract. Existing 20 tests of the picture check without a database: pass. Documentation validator: 1 message, the old one "Stale test source evidence: database/validate_docs.py"; 0 new. Scan for private data: 0 hits. `git diff --check`: clean. Test merges with `main` and with the branches of IMP-VOC-01 and DPT-PLAN-023 to 026 and 030: no conflict.
- **Not run:** the database trial; T27-01 to T27-19; every test that needs a database (no code changed); planning review; security review.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review. The database trial follows when a throw-away database may run.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-027/2027-01-02_DPT-PLAN-027_S1_Report.md` | `f1ebdfe389db4ea6441154c182aecb8f92dff004e2a3dca92fd7ff28b8ba70c1` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-027/2027-01-02_DPT-PLAN-027_S1_Summary.md` | `1600060260700686d3f90ae775aa1b802bb0a476076e57595a327be0dc1a72cf` |
