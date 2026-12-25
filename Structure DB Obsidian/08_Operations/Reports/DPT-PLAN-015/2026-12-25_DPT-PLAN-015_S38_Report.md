---
id: DPT-PLAN-015-S38-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S38: answers to the review of the read contract, state of #62 and U01 (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Continues the topic of S37 (§4.8). Record task DPT-PLAN-015, with DPT-PLAN-019. **Result: PARTIAL.** The four findings on DPT-PLAN-019 r2 are answered in r3; the reviewer has not confirmed them yet. U01's short check has no recorded answer. No unit is free to build. The new commits are LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, Docker with `postgres:16` and the website image that were already on the computer. Nothing installed or downloaded, nothing sent or published in this session. No other agent. Production: no change.

## 1. Publication that happened between S37 and S38

The Owner allowed it with "Publish both". Done and read back on 2026-12-25 at 13:43 UTC; the permission has ended.

| PR | Branch | Published head | State |
|---|---|---|---|
| [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), DPT-PLAN-019 | `plan/dpt-plan-019-read-contract` | `19ab7e9dd4d76ee1324ab5f4b7278a4253449be8` | Draft |
| [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), DPT-PLAN-015 records S35 to S37 | `docs/dpt-plan-015-post-merge-records` | `a8ca040ee86ff81c1d1d29724b631a011f6b53d5` | Draft |

Read once more in this session: both Draft and without conflict, no comment and no review on GitHub; `main` `508fb9faa42fa40b7f7c298f759bf12926da48a1`; #43 `21f73e9`, #44 `97ebb2a` and #56 `c0cb04c` unchanged.

## 2. The review of DPT-PLAN-019 r2

ChatGPT, planning only, handed over by the Owner. **CHANGES REQUIRED.** MC-2: **ACCEPT AS PLANNING.** Q19-1 and Q19-4 satisfied; Q19-2, Q19-3 and Q19-5 not. It accepts no P19-1 and no P19-2, and nothing was run. The record with the unchanged text is on the branch of #61, `93afb372c0ddc625bf912a316cacdc59670cd8dc`.

| Finding | Answer in r3 (`d7072748a7b83f41c73df2cbc29ffb6de474e587`) |
|---|---|
| **F19-01,** one origin record for two notices | Four conditions; if one fails, the brand is "not available". A different notice is never left out. Both dates mean "on this date or later" |
| **F19-02,** what counts as a change | Any change counts, also one that was undone. End dates, clocks and the division between U05 and U06 are written down |
| **F19-03,** letters | The requirement stays and is marked **NOT SATISFIED.** A smaller set that anybody can build again is measured beside it. Whether it is enough is the Owner's question **P19-3** |
| **F19-04,** test T19-01 | Only the database part; what belongs to U06 has its own list |

**Found by the author:** r2 said that nobody can change the values behind a version. That was wrong for the publisher of a source; r3 notices such a change. The price is that the reading login needs one more table with two columns, only to count, and three more columns elsewhere.

## 3. PR #62 and the check of U01

| Point | State |
|---|---|
| What #62 holds | Records S35 to S37 and the author's corrections for the five U01 findings (3 MEDIUM, 2 LOW) |
| The check of these corrections | The Owner said on 2026-12-25 that the folder will be sent to ChatGPT. **No answer is recorded.** The findings stay "corrected by the author, not closed" |
| The two public pages under check | Not touched in S38: `DPT-PLAN-015_U01_Claim_Review_Guide.md` SHA-256 `cbf6cd74…`, `DPT-PLAN-015_First_Record_Owner_Review.md` SHA-256 `4bd56cac…` |
| What #62 still needs | The recorded answer of that check, then the Owner. It does not wait for #61, and it gets no second receipt |
| If the answer is "closed" | It is recorded in #62, and #62 can go to Ready for Review |
| If something stays open | It is corrected in the same PR |
| What the check does not give | No security review, no G-IND, no Q-F, no BatchA |

## 4. Units: only what changed

| Unit | Change |
|---|---|
| **U05-NB** | r2 reviewed, r3 written and tried. MC-2 accepted as planning by the reviewer, **not by the Owner** |
| All others | None. U03: E2 and E3 wait for Technical Reviewer 1. U01: see section 3. U04-NB, U06-NB, U07-B: blocked as in S37 |

**The first real catalogue** is one planning step closer. No condition for building has fallen away.

## 5. Decisions of the agent (all routine)

| No. | Decision | Why | Not chosen |
|---|---|---|---|
| R-1 | All four findings accepted and answered in one revision | Each is right when checked against READ-1 and READ-BUDGET-1 | Refusing or splitting |
| R-2 | Every change in the area ends open page handles | READ-BUDGET-1 speaks of a change, not of a difference. Simple and safe for a small private catalogue | Comparing states (r2) |
| R-3 | The source address is part of the brand's conditions | The stored permission does not say whether the address is a duty | Leaving it out |
| R-4 | The rule about letters is not made smaller | P17-1 is the Owner's decision | Changing T19-18 to what can be met |
| R-5 | No plan for U06 | Its interface is still under review | A second plan on top |

## 6. Evidence

All by the author. **No line is acceptance evidence.**

| Check | Result |
|---|---|
| Trial for r3, invented rows, new PostgreSQL 16.15 without network, removed afterwards | 139 of 139 as expected. 25 conditions and both parts of a version left out alone, each noticed |
| Undone changes, a changed publisher | r3 notices all; the version of r2 missed them |
| Letters, set known to both | Alone, taken apart and with marks: 0 differ. Beside a sigma: 8 of 141,212 differ, all with one letter, U+0295 |
| Letters newer than the database | Differ, as known. That is why T19-18 is not satisfied |
| Speed, 2,000 perfumes | First page 0.19 s, without statistics 0.35 s. 10,000: 0.86 s and 0.99 s |
| Failed runs | One run stopped because of the order of the trial's own rows; one sketch was too slow without statistics. Both corrected before r3 was written |
| Documentation checks | In the two task notes |

**Not run:** T19-01 to T19-19 as acceptance tests; tests of U03; database and website suites (no code changed); every independent review.

## 7. Reports of the two tasks

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-019
TASK_TYPE=PLANNING (class A, same PR)
SESSION_ID=S2
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-019-read-contract
START_SHA=19ab7e9dd4d76ee1324ab5f4b7278a4253449be8 (published head of #61)
END_SHA=93afb372c0ddc625bf912a316cacdc59670cd8dc (review record and request); the task note follows it
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/61
PR_STATE=DRAFT; the commits of S2 are LOCAL_ONLY
MAJOR_TOPICS_DONE=four findings answered; trial; delta request
MAJOR_TOPICS_OPEN=delta review; P19-1; P19-2; P19-3; security review before building; receipt
WORK_COMPLETED=sections 2 and 5
EXACT_FILES_CHANGED=plan; r2 request (marked as answered); r3 request; review record and its original text; task note
TEST_COMMANDS_AND_RESULTS=section 6
NEGATIVE_CONTROLS=25 conditions and both version parts left out alone, each noticed
DATA_RIGHTS_VERIFICATION=invented rows only; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=the same files
GIT_CHECKPOINT_SHA=d7072748a7b83f41c73df2cbc29ffb6de474e587; 93afb372c0ddc625bf912a316cacdc59670cd8dc
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=T19-18 not satisfied; sketch only on the author's computer; not tried with U03's connection code
REVIEW_DECISIONS=r2 CHANGES REQUIRED; MC-2 ACCEPT AS PLANNING (ChatGPT, planning only)
BLOCKERS=publication, then the delta review
NEXT_RECOMMENDED_AGENT=ChatGPT, delta review
NEXT_EXACT_ACTION=the Owner decides about the publication
OWNER_ACTION_REQUIRED=publication; after the review P19-1, P19-2 and P19-3
```

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015 (record task)
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S38
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-post-merge-records
START_SHA=a8ca040ee86ff81c1d1d29724b631a011f6b53d5
END_SHA=the commit that contains this report
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/62
PR_STATE=DRAFT; the commit of S38 is LOCAL_ONLY
MAJOR_TOPICS_DONE=publication recorded; state of #62 and U01 written down; pages follow r3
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
