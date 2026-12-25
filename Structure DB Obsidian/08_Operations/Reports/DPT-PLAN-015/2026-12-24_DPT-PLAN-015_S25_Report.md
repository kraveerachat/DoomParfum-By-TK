---
id: DPT-PLAN-015-S25-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, planning, real-data, sprint, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S25: sprint report, preparation of the read service (PUBLIC_SAFE)

2026-12-24. Claude Code, author. **Record task: DPT-PLAN-015.** One report for two tasks, `DEVELOPMENT_WORKFLOW.md` §4.8. All new commits are LOCAL_ONLY.

## Common part

**Tools:** Git, GitHub CLI (read only), Node, Python. Nothing installed. No Codex, no other agent. Production: no change.

**Publication authorization, used and ended:** one non-forced update of [#54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54) from `5d7fd520d044f8835b30a18b5ce91fa45297c4f6` to `396be7b3ed0bbcaa34a74404832d8dcba9cc5414` with its description, between 13:32:54Z and 13:32:59Z; read back at 13:33:12Z as expected. This supersedes "LOCAL_ONLY" for DPT-GOV-WORKFLOW-002 S9. In this sprint nothing was published.

**Human Owner decisions, read from GitHub:**

| PR | Merged | Merge commit | Merged head |
|---|---|---|---|
| [#55](https://github.com/kraveerachat/DoomParfum-By-TK/pull/55) DPT-PLAN-016 | 13:17:46Z | `c90600ff07617132afad9e1c05c135057b57896c` | `d1b4c15964c02b57ad6ff5355931ed6643431586` |
| [#54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54) DPT-GOV-WORKFLOW-002 | 13:57:18Z | `b4244759a119996c317bcbb5122ff4a6118e6ff4` | `396be7b3ed0bbcaa34a74404832d8dcba9cc5414` |

**Immutable evidence:** on `main`, `AGENTS.md` has SHA-256 `008007e9044ecdd6ae1d4e798031f23640c591199eda8a35c5f02b3be587a509` and `DEVELOPMENT_WORKFLOW.md` `55124c962234172857766a6721bbca8a53e72d8ad74cac5ed24ec31c2789b507`, the reviewed versions. The sprint rules are in force; this is the first report written by them.

**Independent reviewer decisions:** none in this sprint.

**Not touched:** IMP-WEB-05 (branch, folder, code, preview), #43, #44, #8, the private U01 files.

## DPT-PLAN-015: #50 with the newest `main`

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S25
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-live-catalogue-preparation
START_SHA=71e6095f6b1fe93cdb529d914ff86330163c2f50
END_SHA=0ced4e3c105c5ff726753d97a94b6bea9ffff921 (work; this report follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/50
PR_STATE=OPEN, Draft, c9b8045ecf803aa018b4a6f03c26bb9604d88167 on GitHub
MAJOR_TOPICS_DONE=main taken in; status page, handoff set, status, backlog, decision log current
MAJOR_TOPICS_OPEN=reviews of policy r3 and A1; publication
WORK_COMPLETED=merge 68946e15646dccacf7d7271583f55493affdefb3; updates 0ced4e3
EXACT_FILES_CHANGED=Agent_Run_Log, Change_Log (merge); Foundation_Status, Review_Handoff_Set, Project_Status, Backlog, Decision_Log; then this report, summary, task note, both logs
TEST_COMMANDS_AND_RESULTS=see below
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=documentation only; no independent review
BLOCKERS=no reviewer appointed for policy r3 and A1 (R-34)
NEXT_RECOMMENDED_AGENT=a fresh non-author reviewer
NEXT_EXACT_ACTION=send the prepared message for policy r3 and A1
OWNER_ACTION_REQUIRED=name the reviewer; publication decision
```

- **Merge:** two conflicts, both only in the shared logs. Both sides are kept in full: no line removed against either parent. No receipt, report or summary changed.
- **Unchanged, by SHA-256:** policy r3 `3e9833d9…`, amendment A1 `871f8f4a…`, review package `cea69101…`, message to the reviewer `14fa9676…`; the claim register.
- **Taking in `main` accepts nothing.** Policy r3 and A1 stay PENDING.
- **Checks:** documentation validator (`database/validate_docs.py`, both tasks) 57/56 messages, the same number as before and none caused by the new text; not a clean result. `git diff --check` clean. Privacy scan 0 hits. **Not run:** website and database tests (no code changed).

## DPT-PLAN-017: shared READ-1 test cases, plan r1

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-017
TASK_TYPE=PLANNING (class B)
SESSION_ID=S1
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is the plan)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-017-shared-read-1-test-cases
START_SHA=b4244759a119996c317bcbb5122ff4a6118e6ff4
END_SHA=4f681a1d5743794909e856c3dbf90d824ed9dc81 (work; its session entry follows it)
PR_URL=NOT CREATED
PR_STATE=NOT CREATED
MAJOR_TOPICS_DONE=cases, expected results, five states, limits, acceptance, dependencies
MAJOR_TOPICS_OPEN=review by a non-author; P17-1; receipt
WORK_COMPLETED=plan r1, SHA-256 243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297
EXACT_FILES_CHANGED=the plan, its task note, Project_Index, Backlog; then both logs
TEST_COMMANDS_AND_RESULTS=see below
NEGATIVE_CONTROLS=34 answers that must be refused were refused in the trial
DATA_RIGHTS_VERIFICATION=invented data only; no real perfume, house or credit
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=trial by the author only; its files were not kept
BLOCKERS=AGENT_CREDENTIAL_REQUIRED for publication; no review yet
NEXT_RECOMMENDED_AGENT=a non-author reviewer
NEXT_EXACT_ACTION=first publication as one Draft PR, if the Owner allows it
OWNER_ACTION_REQUIRED=publication decision; P17-1; later the merge
```

- **Looked at first:** the READ-1 text, the plan of V1.2, the website's contract, validator, reader and their tests on `main`, and the error answers and JSON reader of #43, read only. The contract and the present tests are not repeated.
- **Trial in a temporary folder, with an unchanged copy of the website's reader:** 66 of 66 invented answers gave the listed result. The search results were equal in Node and Python.
- **Found:** six answers that READ-1 refuses and the website accepts today, for example a source link without its two slashes. They are written into the plan for U06 and U07-B. No code was changed.
- **Checks:** documentation validator 10/9 messages, all about old links in two overview pages, none caused by the new text; not a clean result. `git diff --check` clean. Privacy scan 0 hits. **Not run:** T17-01 to T17-10, all website tests, B-01, B-02 and B-10 to B-12.

## Next development tasks, from the existing roadmap

| Task | May start | Real data needed |
|---|---|---|
| IMP-WEB-05 (U07-A) | In progress | No |
| IMP-READ-01, the shared test cases | After the merge of DPT-PLAN-017 | No |
| Planning PR for the storage contract (U04) | After policy r3 is accepted | No |
| Reviews of U01, of policy r3 with A1, and of U03 | Now, as soon as a reviewer is named | They decide about it |

The reviews set the pace. No task above replaces them. Details: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], sections 4 and 8.

## After publication

#50 and the branch of DPT-PLAN-017 both add to the end of `Backlog.md` and of the two logs. The one that is merged second conflicts there and takes in `main` again.
