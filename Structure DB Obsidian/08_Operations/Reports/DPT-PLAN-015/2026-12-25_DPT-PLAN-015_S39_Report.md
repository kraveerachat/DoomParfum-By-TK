---
id: DPT-PLAN-015-S39-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S39: two last points on the read contract, three Owner decisions prepared (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Continues S38 (§4.8). Record task DPT-PLAN-015, with DPT-PLAN-019. **Result: PARTIAL.** The four earlier findings are closed by the reviewer. Two new, small ones are answered in r4 and not confirmed yet. U01's short check still has no recorded answer. The new commits are LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python 3.11 and 3.12, Docker with `postgres:16` and the website image that were already on the computer. Nothing installed, downloaded, sent or published in this session. No other agent. Production: no change.

## 1. Publication between S38 and S39

The Owner allowed it with "Publish both". Done and read back on 2026-12-25 at 14:39 UTC; the permission has ended. Both PRs stayed Draft, without conflict and without auto-merge; #8, #43, #44, #56 and `main` were unchanged.

| PR | Published head |
|---|---|
| [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) | `7afcfa050992eaffb925901c1adacd8453bebb80` |
| [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) | `d08d7b230fe34be9e1f51bdd4dd860d2eb5e143a` |

## 2. The review of DPT-PLAN-019 r3

ChatGPT, planning only, handed over by the Owner. **F19-01 to F19-04 CLOSED.** MC-2 stays ACCEPT AS PLANNING. **CHANGES REQUIRED, limited to two points.** Nothing was run; no security approval. The record with the unchanged text is on the branch of #61, `3b97ccc638187ea8ad54ac1c8bfa86d705af23ce`.

| Finding | Answer in r4 (`6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`) |
|---|---|
| **F19-R3-01,** MEDIUM: the question P19-3 | The question names two exceptions itself, says that a tested set is no proof for every text, and rests on a set that anybody can build again: 1,702,055 texts, SHA-256 of each part, 8 expected exceptions by code point |
| **F19-R3-02,** LOW: test T19-06 | Covers E4 with every required entry, in three ways |

**Corrections of the author's own earlier statements:**

1. S38 and r3 said that all 8 differing texts have the one letter U+0295. **Wrong:** four have U+02E4, which becomes U+0295. S38 is not rewritten; this line corrects it.
2. The text set of r3 could not be built again in the same order. The one of r4 can.
3. E4 had not been tried on its own in r3. It is now. The trial showed that the author's sketch takes a credit of only spaces as present; the plan now defines "present".

**P17-1 is not changed, and T19-18 stays NOT SATISFIED.**

## 3. Decisions prepared for the Owner

P19-1, P19-2 and P19-3 stand on one page, `DPT-PLAN-019_Owner_Decision_Packet.md` on the branch of #61. **They are to be answered after the reviewer has confirmed r4.** None is answered here.

## 4. PR #62 and U01

Unchanged since S38. No answer of the short check is recorded, so the five findings are corrected by the author and **not closed.** The two public pages under check were not touched. #62 stays Draft.

## 5. Units and other work

No state changed for U01 to U04, U06 and U07. **No building task may start.** The next one for name and brand is U04-NB (proposed ID IMP-DB-02). It waits for U03 stage D, the U01 contract with DATA-01 and DATA-04, the review of the write role, and an exact task of the Owner. U05-NB follows it.

**Was there other work that may be done now?** Looked at and not started:

| Candidate | Why not |
|---|---|
| A plan for U06-NB | Building it is far away, and its central point, the controlled sending, is blocked (UP-G1). The Owner asked for no further planning only because building is blocked |
| Changes to #43 or #44 | Fixed for Technical Reviewer 1 |
| #56 | What is missing needs a person |

**The first real catalogue:** the read plan is one confirmation and three answers away from its merge. No condition for building has fallen away.

## 6. Decisions of the agent (all routine)

| No. | Decision | Why |
|---|---|---|
| R-1 | Both findings accepted | Both are right |
| R-2 | The exception is named by its cause, not only by 8 texts | Other texts with the same two letters differ too |
| R-3 | A small trial for E4, no repetition of the 139 cases | E4 was new evidence; the sketch is unchanged |
| R-4 | The listing of the comparison set stands in the plan | A later test needs the same texts |

## 7. Evidence

All by the author. **No line is acceptance evidence.**

| Check | Result |
|---|---|
| E4, invented rows, new PostgreSQL 16.15 without network, removed afterwards | 42 of 42 as expected; two of them confirm the gap with spaces |
| Letters, known to both | 1,702,055 texts, 8 differ, all expected |
| Letters, newer than Unicode 15.0 | 708 of 74,325 texts differ |
| The set built again from the listing in the plan | Same numbers and SHA-256 |
| Failed runs | Two runs of the E4 trial stopped, because the database itself refuses a missing or empty publisher. They became cases of their own |
| Documentation checks | In the two task notes |

**Not run:** T19-01 to T19-19 as acceptance tests; tests of U03; database and website suites (no code changed); every independent review.

## 8. Reports of the two tasks

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-019
TASK_TYPE=PLANNING (class A, same PR)
SESSION_ID=S3
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-019-read-contract
START_SHA=7afcfa050992eaffb925901c1adacd8453bebb80 (published head of #61)
END_SHA=3b97ccc638187ea8ad54ac1c8bfa86d705af23ce (review record, request, decision page); the task note follows it
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/61
PR_STATE=DRAFT; the commits of S3 are LOCAL_ONLY
MAJOR_TOPICS_DONE=two findings answered in r4; E4 trial; exact comparison set; Owner decision page
MAJOR_TOPICS_OPEN=confirmation of r4; P19-1; P19-2; P19-3; security review before building; receipt
WORK_COMPLETED=sections 2 and 3
EXACT_FILES_CHANGED=plan; r3 request (marked as answered); r4 request; decision page; review record and its original text; task note
TEST_COMMANDS_AND_RESULTS=section 7
NEGATIVE_CONTROLS=2 conditions of E4 left out alone, each noticed
DATA_RIGHTS_VERIFICATION=invented rows only; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=the same files
GIT_CHECKPOINT_SHA=6f4b4d79955f4806dbd6b0cfdf4068481ece6d58; 3b97ccc638187ea8ad54ac1c8bfa86d705af23ce
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=T19-18 not satisfied; sketch only on the author's computer; not tried with U03's connection code
REVIEW_DECISIONS=r3: F19-01 to F19-04 CLOSED; CHANGES REQUIRED for F19-R3-01 and F19-R3-02; MC-2 ACCEPT AS PLANNING (ChatGPT, planning only)
BLOCKERS=publication, then the confirmation of r4
NEXT_RECOMMENDED_AGENT=ChatGPT, confirmation of two points
NEXT_EXACT_ACTION=the Owner decides about the publication
OWNER_ACTION_REQUIRED=publication; after the confirmation P19-1, P19-2 and P19-3
```

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015 (record task)
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S39
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-post-merge-records
START_SHA=d08d7b230fe34be9e1f51bdd4dd860d2eb5e143a
END_SHA=the commit that contains this report
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/62
PR_STATE=DRAFT; the commit of S39 is LOCAL_ONLY
MAJOR_TOPICS_DONE=publication and review recorded; pages follow r4
MAJOR_TOPICS_OPEN=the answer of the U01 check; every blocker of S37
WORK_COMPLETED=status page, task proposals, review set, backlog, project status, three logs, task note
EXACT_FILES_CHANGED=see the commit; documentation only
TEST_COMMANDS_AND_RESULTS=documentation checks in the task note
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no private content used in any text; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=see the commit
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=no receipt is added; the task has its one
KNOWN_LIMITATIONS=the five U01 findings are not confirmed as closed
REVIEW_DECISIONS=none new for this task
BLOCKERS=U01 check; E2 and E3; the rest of S1-R; publication
NEXT_RECOMMENDED_AGENT=the reviewers named in the review set
NEXT_EXACT_ACTION=the Owner decides about the publication
OWNER_ACTION_REQUIRED=status page, section 8
SECURITY_APPROVAL=NO
OWNER_MERGE_ONLY=YES
```
