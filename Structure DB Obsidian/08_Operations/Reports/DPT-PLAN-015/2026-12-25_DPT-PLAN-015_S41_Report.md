---
id: DPT-PLAN-015-S41-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S41: read contract merged, remaining work in one list (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Record task DPT-PLAN-015, with DPT-PLAN-019 (§4.8). **Result: DPT-PLAN-019 is on `main`; DPT-PLAN-015 is PARTIAL.** No building task may start. The commits of this session are LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, documentation validator. No Docker, no trial, no database. Nothing installed, sent or published. No other agent. Production: no change.

## 1. The merge, read from GitHub at 15:43:49 UTC

| Fact | Value |
|---|---|
| PR | [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), MERGED by the Human Owner on 2026-12-25 at 15:43:09 UTC |
| Merge commit | `d2adca8b2bc2944f83346797ddc75918f867ef2a`, parents `508fb9f` and `f12efe9ec4a54d957f0a2523d8de4bec38758c05` |
| Content of `main` | The same tree as the head of the PR |
| The plan on `main` | SHA-256 `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd`, the reviewed text of r4 |
| The receipt on `main` | SHA-256 `2eaf9b47440c1a9fead9cc21308ed07d80a2c6c526c382ab6360e0f80b3acf88`, unchanged |

**Before it, the publication between S40 and S41.** The Owner allowed it with "Publish both". Done on 2026-12-25 at 15:30 UTC: [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at `f12efe9`, Ready for Review, and [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) at `f0e05b82f6066460fa387c5862f8c31d9323a40d`, still Draft. The permission has ended.

## 2. What is in force now

| Decision | State |
|---|---|
| **P19-1,** the read contract | **In force** as planning |
| **P19-3,** two exceptions for the search | **In force.** T19-18 stays NOT SATISFIED until the building task shows it |
| **P19-2,** MC-2 | **Not yet.** It also needs register revision 13 on `main`, which is part of #62 |

Nothing of this starts a building task or accepts a security question, a real perfume, a claim, an identity or a right.

## 3. The remaining tasks

`main` is taken into this branch without a conflict. The pages follow the merge. **[[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 8, now has two short lists:** what stands before the next code, and what the Owner can do, in order.

| Unit | State | Waits for |
|---|---|---|
| **U04-NB,** store name and brand (IMP-DB-02) | Next, **not eligible** | The U01 contract with DATA-01, DATA-04 and a named person for the claims; U03 stage D; the review of the write role; an exact task |
| **U05-NB,** read them (IMP-DB-03) | Not eligible | U04-NB on `main`; MC-2 in force; DATA-04; the review of the reading login; an exact task |
| **U06-NB, U07-B** | Not eligible | U05-NB; for U07-B also H-1, H-2 and UP-G1 |
| [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) | Unchanged, under review | Technical Reviewer 1 for E2 and E3; then the rest of S1-R |
| [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) | Unchanged, own workstream | A person with a screen reader |

## 4. New: the request for the review of the reading login

[[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]]. Until now there were only a few lines, for an old revision and without questions. The write role had a complete request; the same person can now do both. **It is preparation by the author and closes nothing.**

**Found while writing it, not corrected in the plan:** the plan asks whether the schema right and the row rules must both fail before a hidden value is seen. That is not so in every case. If a permission has ended or a conflict is open, only the view hides the perfume. The row rules still let the login read the stored name, and one barrier remains, the missing right to use the schema. Whether that is enough is question R5-1. The accepted plan stays the reviewed text until the reviewer has answered.

## 5. PR #62 and U01

No answer of the short check is recorded. The five findings are corrected by the author and **not closed.** The two public pages under check were not touched. **#62 stays Draft.**

## 6. Decisions of the agent (all routine)

| No. | Decision | Why |
|---|---|---|
| R-1 | A request of its own, not a longer part B | Part B belongs to r2, which is history |
| R-2 | The point in section 4 is a question, not a new revision | The planning review is closed; the plan gives this question to the security reviewer |
| R-3 | No plan for U06-NB now | It would wait for the same reviews and bring nothing closer |
| R-4 | No merge of `main` into #43, #44 and #56 | A new commit would change the version under review |

## 7. Evidence

Documentation checks only, in the task note. **Not run:** T18-01 to T18-21, T19-01 to T19-19, tests of U03, database and website suites (no code changed), every security review. The facts about the database were read, not tested.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015 (record task), with DPT-PLAN-019
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S41 (DPT-PLAN-019: S5)
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-post-merge-records
START_SHA=f0e05b82f6066460fa387c5862f8c31d9323a40d
END_SHA=the commit that contains this report
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/62
PR_STATE=DRAFT; the commits of S41 are LOCAL_ONLY
MAJOR_TOPICS_DONE=merge of #61 verified and recorded; blockers and Owner actions in one place; request for the review of the reading login
MAJOR_TOPICS_OPEN=the answer of the U01 check; E2 and E3; every condition of U04-NB
WORK_COMPLETED=request, status page, task proposals, review set, backlog, project status, three logs, two task notes
EXACT_FILES_CHANGED=see the commit; documentation only
TEST_COMMANDS_AND_RESULTS=documentation checks in the task note
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no private content used in any text; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=see the commit
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=no receipt is added; each task has its one
KNOWN_LIMITATIONS=the five U01 findings are not confirmed as closed; MC-2 is not in force
REVIEW_DECISIONS=none new
BLOCKERS=U01 check, then its security review; E2 and E3; the rest of S1-R; publication
NEXT_RECOMMENDED_AGENT=the reviewers named in the review set
NEXT_EXACT_ACTION=the Owner decides about the publication
OWNER_ACTION_REQUIRED=status page, section 8
SECURITY_APPROVAL=NO
OWNER_MERGE_ONLY=YES
```
