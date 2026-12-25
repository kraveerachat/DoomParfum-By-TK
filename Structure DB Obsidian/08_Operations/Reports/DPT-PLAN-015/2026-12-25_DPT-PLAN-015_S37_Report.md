---
id: DPT-PLAN-015-S37-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S37: core catalogue foundation as one topic (PUBLIC_SAFE)

2026-12-25. Claude Code, author. One instruction of the Owner for the units U01 to U07-B (§4.8). Record task DPT-PLAN-015, with DPT-PLAN-019. **Result: PARTIAL, named blockers. No unit was free to build, so nothing was built. New is the missing plan for reading a name and a brand, and a gap in the way that it closes only if the Owner accepts a change of the map.** Everything is LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, Node.js, Docker with `postgres:16`, which was already on the computer. Nothing installed or downloaded, nothing sent. No other agent. Production: no change.

## 1. State at the start, read on 2026-12-25

`main` `508fb9faa42fa40b7f7c298f759bf12926da48a1`. This branch `f2456b1`, seven commits ahead, LOCAL_ONLY. Open PRs, all Draft and without conflict: #43 `21f73e9`, #44 `97ebb2a`, #56 `c0cb04c`; #8 lies outside the topic. No contradiction to the Owner's description was found.

## 2. The topic: units, state, blockers

| Unit | At the start | At the end | What stops it |
|---|---|---|---|
| **U01** claim review | Five findings answered by the author | Unchanged | Confirmation by the reviewer; then security review, Q-F, BatchA |
| **U02-NB** identity of name and brand | In force as policy | Unchanged | A1 and a second person, for a real record only |
| **U03** sign-in and connection | BLOCKED, #43 and #44 frozen | Unchanged | Technical Reviewer 1 for E2 and E3; nobody named for the rest |
| **U04-NB** storing | Plan in force with MC-1 | Unchanged | U03 stage D, U01 contract with DATA-01 and DATA-04, review of the write role, a task |
| **U05-NB** reading | Three lines in a proposal | **Plan DPT-PLAN-019 r2, tried, not reviewed** | Planning review, P19-1, P19-2; then U04-NB |
| **U06-NB** service | Design and shared test cases | Gets a hand-over list (section 13 of the plan) | U05-NB |
| **U07-B** live pages | BLOCKED | Unchanged | U06-NB, UP-G1, H-1, H-2 |
| **U07-A** pages without data | Draft #56 | Unchanged | A person for the listening test, a second look |

**Order for name and brand:** U03 stage D ► U04-NB ► U05-NB ► U06-NB ► U07-B. **From U05-NB on only with MC-2.**

## 3. What was found

1. **The way had a gap.** DPT-PLAN-018 keeps U05 behind all of U04, notes included. For the notes there is no contract. This page set had even advised against a paper for U05; the status page corrects that.
2. **A correct migration of U05 would stop U03's service.** Its own check at the start refuses every right to read a table. Correct today; it has to change together with U05. #43 is not touched.
3. **A plain version of the reading view is too slow** for the real size of the dataset: 3.8 seconds with 2,000 perfumes, limit 3. The plan prescribes a form that needs 0.12.
4. **Own error, corrected before anybody read it:** r1 let the final check read the whole area. r2 checks only the perfumes of one answer, in about 0.01 seconds.
5. **DB-5** in the task proposals disagreed with the later, accepted DPT-PLAN-018 about a brand that lost its permission. The later text counts.

## 4. Decisions of the agent (all routine)

| No. | Decision | Why | Not chosen |
|---|---|---|---|
| R-1 | A new planning task for U05, for name and brand only | Without it the next step after U04 has no contract. It is new, reviewable work (§3.6, class B) | Waiting for U04; a revision of the merged DPT-PLAN-018 |
| R-2 | MC-2 is a separate question to the Owner | It changes a condition in force. Nobody may do that in passing | Reading "U04" as "U04-NB" silently |
| R-3 | Views with the rights of the caller, row rules, no function | U03's contract names this way; no place more runs with foreign rights | One function with own rights: fewer grants, but a deviation |
| R-4 | A brand without permission hides the perfume; a brand with two different credits is only "not available" | The first is the accepted rule, the second READ-1 | DB-5 as first written |
| R-5 | One mark for all page handles, a separate final check for one answer | Simple where time does not matter, exact where it does | One mark for both (r1) |
| R-6 | No plan for U06 yet | It would stand on an interface that nobody has reviewed | A second unreviewed plan on top |
| R-7 | Nothing changed on #43, #44 and #56 | The first two are fixed for a reviewer; what #56 lacks only a person can do | Small updates without need |
| R-8 | A recommendation for the open question of DPT-PLAN-018, section 6a, as one line on the status page | "Delete" would need an own plan with a long lead | A document of its own |

**Consequence of R-1 and R-3:** the building task of U05 also touches U03's start-up check, after #43 is accepted and merged.

## 5. Evidence

All by the author. **No line is acceptance evidence.**

| Check | Result |
|---|---|
| Trial for DPT-PLAN-019, invented rows, new PostgreSQL 16.15 without network, removed afterwards | 91 of 91 as expected. One case confirms a gap in U03's check, not a success |
| The same, each of 20 conditions left out alone | Noticed 20 of 20 (part of the 91) |
| Letters: database against Node.js 24, all 1,112,075 characters | 65 differ, all newer than the database knows |
| Times, 100, 2,000 and 10,000 perfumes, with and without statistics | Section 8 of the plan |
| Failed runs, kept in the count of work and not of results | First view too slow; wrong keys, wrong order and an unset helper in the trial's own cases, all corrected |
| Documentation checks | In the task note |

**Not run:** tests of U03, database and website suites (no code changed); T19-14, T19-15 and T19-19 of the new plan; every independent review.

## 6. Reports of the two tasks

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-019
TASK_TYPE=PLANNING (class B)
SESSION_ID=S1
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-019-read-contract
START_SHA=508fb9faa42fa40b7f7c298f759bf12926da48a1
END_SHA=bed1e3d9f1858a001ac48613c78546f202de0230 (plan r2); request and task note follow it
PR_URL=NOT CREATED
PR_STATE=NOT CREATED, LOCAL_ONLY
MAJOR_TOPICS_DONE=plan r2 with MC-2; trial; review request
MAJOR_TOPICS_OPEN=planning review; P19-1; P19-2; security review before building; receipt
WORK_COMPLETED=see sections 3 and 4
EXACT_FILES_CHANGED=plan, task note, review request; new files only
TEST_COMMANDS_AND_RESULTS=section 5
NEGATIVE_CONTROLS=20 conditions left out alone, each noticed
DATA_RIGHTS_VERIFICATION=invented rows only; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=the three files
GIT_CHECKPOINT_SHA=c157aa68d9e55ad708ea83b8fdad9cf88984b24c; bed1e3d9f1858a001ac48613c78546f202de0230
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=sketch not reviewed and only on the author's computer; not tried with U03's connection code
BLOCKERS=none for the review, except publication
NEXT_RECOMMENDED_AGENT=ChatGPT, planning review
NEXT_EXACT_ACTION=publication as one Draft PR, if the Owner allows it
OWNER_ACTION_REQUIRED=publication; later P19-1 and P19-2
```

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015 (record task)
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S37
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-post-merge-records
START_SHA=f2456b1094ead2277386f35e46ff1dbe28eb1607
END_SHA=the commit that contains this report
PR_URL=NOT CREATED
PR_STATE=NOT CREATED, LOCAL_ONLY
MAJOR_TOPICS_DONE=topic map; gap before U05 recorded; outdated lines corrected
MAJOR_TOPICS_OPEN=every blocker of section 2
WORK_COMPLETED=status page, task proposals, review set, backlog, project status, three logs
EXACT_FILES_CHANGED=see the commit; documentation only
TEST_COMMANDS_AND_RESULTS=documentation checks in the task note
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no private content used in any text; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=see the commit
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=no receipt is added; the task has its one
KNOWN_LIMITATIONS=the answers to the U01 findings are still not confirmed
BLOCKERS=U01 check; E2 and E3; the rest of S1-R; P19-1 and P19-2; publication
NEXT_RECOMMENDED_AGENT=the reviewers named in the review set
NEXT_EXACT_ACTION=the Owner decides about the publication of two branches
OWNER_ACTION_REQUIRED=status page, section 8
SECURITY_APPROVAL=NO
OWNER_MERGE_ONLY=YES
```
