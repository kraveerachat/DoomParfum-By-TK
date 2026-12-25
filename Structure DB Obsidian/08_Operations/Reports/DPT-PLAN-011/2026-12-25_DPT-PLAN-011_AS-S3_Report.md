---
id: DPT-PLAN-011-AS-S3-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, sprint, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 AS-S3: closeout of the second planning review (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Shared report of a sprint (§4.8). **Record task: DPT-PLAN-011.** All new commits are LOCAL_ONLY.

**Result:** the two steps for U03 are accepted as planning. The storage plan got its one missing rule and waits for a short confirmation. What is still missing for U03 and W-R7 is now one closed list. **No application code was written, because no code unit is free to start** (section 5).

## 1. Common part

**Tools:** Git, GitHub CLI, Python, Docker (throw-away containers without network, removed afterwards). Nothing installed. No other agent. Production: no change.

**State on GitHub, read during this session:** `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3`. **#50 is NOT MERGED:** open, Ready for Review at `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5`, no conflict.

**Publication authorization, ended:** "Publish PR 50". #50 to `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5` and Ready for Review, pushed without force at 2026-12-25T03:24:23Z, read back at 03:24:41Z. It is recorded here because #50 itself should stay at the commit the Owner would merge.

**Independent reviewer decision:** [[2026-12-25_U03_U04_Second_Planning_Review]].

**Human Owner decisions:** none in this session.

**Routine agent decisions**

| No. | Decision | Reason |
|---|---|---|
| R-1 | DPT-PLAN-011 is the record task, not DPT-PLAN-015 | #50 stays exactly as it is. #59 has to take in `main` after #50 in any case; #60 stays free of conflicts |
| R-2 | One dated row in Agent_Run_Log. The other overview files follow once, when #50 is on `main` | Otherwise the same places would be in conflict again. The decisions are complete in this report and in the task notes |
| R-3 | A signed companion record, not a new version of the U02 form | The Owner accepted the form with policy r4. A new version would open that decision again |
| R-4 | The amendment r2 is not touched | The reviewed text must stay the text the Owner decides about |
| R-5 | The operator files of U03 are not changed now | Section 3 of the inventory: the reviewer says whether it is needed, and it should come before the T39 run |

**Shared checks**

| Check | Result |
|---|---|
| `python -m unittest database.tests.test_validate_docs` | 27 of 27 |
| Documentation validator, `IMP-P1-01` / `IMP-P1-02` | #59: 7/6; #60: 2/1, compared with the last list: none new. #43: 44/43, the same numbers as in S16. **All known, not a clean result** |
| `git diff --check` | Clean on all three branches |

**Not run:** the full U03 service tests, T39, T46, H1, any security assessment, the database and website suites, T18-01 to T18-21 as acceptance tests. No application code changed.

## 2. DPT-PLAN-011: U03 accepted in two steps (#59)

- **ACCEPT AS PLANNING** for r2, `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`, SHA-256 `4188dba0865f4e623056a997782b47c40377cd7a380822c84744f534d2c8c20a`. B-01 and B-02 closed at planning level, B-03 closed.
- **It changes no state of the code.** U03 is BLOCKED, the known HIGH finding is open, list F keeps its outcome, and the separation of the code from the window rule needs somebody else's own evidence.

**The Owner's decision S1-P is ready.** A sentence that would be enough: "I accept the amendment 'U03 accepted in two steps', revision 2 at commit `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`, as planning."

| It would do | It would not do |
|---|---|
| Put the nine conditions D-1 to D-9 and the twelve steps in force, with the merge of #59 | Accept U03, close the HIGH finding, release a line of list F, allow a live step or a real login |

After it: the decision goes into the register as a new revision, the one receipt is written, #59 takes in `main`, and the Owner merges. This is easiest after #50, because both change the register.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011
TASK_TYPE=PLANNING AMENDMENT (class C)
SESSION_ID=AS-S3
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (planning)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-acceptance-stages
START_SHA=0b34bfbf9e8fb6b17116a7e3f6946452968b3701
END_SHA=857661bd531356dce59d559dcc3cfa47d1c92d80 (work; this report follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/59
PR_STATE=OPEN, Draft, 0b34bfbf9e8fb6b17116a7e3f6946452968b3701 on GitHub
MAJOR_TOPICS_DONE=second review recorded; Owner decision S1-P prepared
MAJOR_TOPICS_OPEN=S1-P; receipt; merge
WORK_COMPLETED=review record and original text
EXACT_FILES_CHANGED=review record, original text; then this report, summary, task note, Agent_Run_Log
TEST_COMMANDS_AND_RESULTS=see Shared checks
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA; the task note follows it
FINAL_RECEIPT=NOT WRITTEN; follows the Owner decision S1-P
KNOWN_LIMITATIONS=documents only; the hash of the review text is the author's
BLOCKERS=none for the decision; #50 first for the register
NEXT_RECOMMENDED_AGENT=Human Owner
NEXT_EXACT_ACTION=S1-P, then receipt
OWNER_ACTION_REQUIRED=S1-P; publication; later the merge
```

## 3. DPT-PLAN-018: storage plan (#60)

- **E-R2-01 is corrected in r3,** `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`. For each identity decision there is a signed evidence sheet with the dataset revision, the source file and the version of each claim review. Without it U04 refuses. **Not reviewed.**
- **Unchanged:** the rule for U05, retention, the write role, every condition of section 8, policy r4 and its form.
- **Trial by the author, no acceptance evidence:** PostgreSQL 16.15, invented rows. **141 of 141** expected results with migrations 001 to 008, and again with `009` of #43. Each of the nine new rules was switched off alone, and the cases for that rule failed each time. The case of the finding: refused; stored when the rule is off.
- **What went wrong on the way:** in the first run one case was refused with another reason than planned. The order of two checks was corrected. Two cases were added after that, and all runs were repeated.

The request for the confirmation has one finding and one question: `DPT-PLAN-018_r3_Delta_Request.md` on the branch of #60, commit `d3b113463caa541e3b5e1e3c53a52c9906fe6a89`.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-018
TASK_TYPE=PLANNING (class B)
SESSION_ID=S3
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (planning)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-018-storage-contract
START_SHA=7309f9a7fee02ac9c5632046a31af68e8df6d2c9
END_SHA=d3b113463caa541e3b5e1e3c53a52c9906fe6a89
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/60
PR_STATE=OPEN, Draft, 7309f9a7fee02ac9c5632046a31af68e8df6d2c9 on GitHub
MAJOR_TOPICS_DONE=E-R2-01 corrected; confirmation request
MAJOR_TOPICS_OPEN=confirmation; P18-1; P18-2; receipt; merge
WORK_COMPLETED=plan r3; request
EXACT_FILES_CHANGED=DPT-PLAN-018_Storage_Contract_Name_and_Brand, DPT-PLAN-018_r3_Delta_Request; then the task note
TEST_COMMANDS_AND_RESULTS=trial 141 of 141, twice; see Shared checks
NEGATIVE_CONTROLS=nine rules switched off one by one, each noticed by its own cases
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA; the task note follows it
FINAL_RECEIPT=NOT WRITTEN; a review result is open
KNOWN_LIMITATIONS=the sketch is not reviewed and lies only on the author's computer; the database cannot see whether two people signed
BLOCKERS=confirmation of E-R2-01; merge of #50
NEXT_RECOMMENDED_AGENT=ChatGPT
NEXT_EXACT_ACTION=publication, then the confirmation request
OWNER_ACTION_REQUIRED=publication; sending the request; then P18-1 and P18-2
```

## 4. IMP-APP-01: evidence for U03 and W-R7 (#43, #44)

- **One inventory,** `2026-12-25_IMP-APP-01_S18_Technical_Evidence_Inventory.md` on the branch of #43, commit `a8b1be89918ee5997ee5561a2fdb27799c0971d5`, SHA-256 `e7134c568dda4aad4ac0d668a65cdf1e8dbeefc90dc83296531cbc6052353978`: ten lines for stage D, six for operation, exact versions, who may do it, answer form.
- **One of the three skipped service tests has a result now:** the comparison of the installed packages with the lock file passed, 17 of 17 in its file, on the image s14b-test (author, no network). The test that needs a Git checkout is **NOT RUN,** because the packages are not installed outside the images. The third cannot pass any more; its successor exists, and the reviewer decides.
- **No code, test or migration changed:** `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`, migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287`.
- **#44 is unchanged** at `d4448b0fa817cc966126c30f0b7be88e20c91f6d`. The first thing it needs is a complete design review of r15, which needs no computer set-up.

```text
PROJECT=DoomParfum By TK
TASK_ID=IMP-APP-01
TASK_TYPE=IMPLEMENTATION (records only in this session, class A)
SESSION_ID=S18
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#39 (MERGED)
APPROVED_PLAN_SHA=c56033e4c037062b6717e4764e3aeebaef3c22f1
BRANCH=feat/p30-u03-disposable-principal
START_SHA=30599e7c8f2ee5a1ae7aee24d86fa1cfbe4e99b2
END_SHA=a8b1be89918ee5997ee5561a2fdb27799c0971d5
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/43
PR_STATE=OPEN, Draft, 30599e7c8f2ee5a1ae7aee24d86fa1cfbe4e99b2 on GitHub
MAJOR_TOPICS_DONE=evidence inventory
MAJOR_TOPICS_OPEN=E1 to E10, W1 to W6 of the inventory
WORK_COMPLETED=inventory; one skipped test run
EXACT_FILES_CHANGED=2026-12-25_IMP-APP-01_S18_Technical_Evidence_Inventory; then the task note
TEST_COMMANDS_AND_RESULTS=test_static_startup with the lock file mounted: 17 of 17; see Shared checks
NEGATIVE_CONTROLS=NOT RUN
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA; the task note follows it
FINAL_RECEIPT=NOT WRITTEN; U03 is BLOCKED
KNOWN_LIMITATIONS=an inventory by the author is no review; author results are not independent evidence
BLOCKERS=no eligible technical reviewer is named (S1-R); known HIGH finding
NEXT_RECOMMENDED_AGENT=a person with Docker and PostgreSQL knowledge; ChatGPT for the reading part of W-R7
NEXT_EXACT_ACTION=S1-R
OWNER_ACTION_REQUIRED=S1-R; publication
```

## 5. The next building step

| Unit | May it start? | Why |
|---|---|---|
| **U04-NB,** name and brand into the database | **No** | The conditions below |
| U05, U06, U08, U10 | No | They need U04 |
| U03 | Built. Waits for somebody else's evidence | Section 4 |
| Website without data | Built, in #56 | Another workstream |
| Shared READ-1 test cases | Done, on `main` | Used when U06 is built |

**What U04-NB waits for, in the order of the shortest way:**

| No. | Condition | Who | What it opens |
|---|---|---|---|
| 1 | **Merge of #50** | Owner | U02-NB is in force. #59 and #60 can be finished on the new `main`. **This is the smallest step** |
| 2 | Confirmation of E-R2-01 | ChatGPT | The decisions P18-1 and P18-2 |
| 3 | P18-1, P18-2; receipt; merge of #60 | Owner | The storage plan is in force, and building with invented rows is separated from real use |
| 4 | S1-P; merge of #59 | Owner | U03 may be accepted for development alone |
| 5 | **S1-R: a named technical reviewer with own runs;** then E1 to E10 | Owner, then that person | U03 stage D. **This decides when code can start,** because nobody in the project may do it today |
| 6 | U01 contract: DATA-01, DATA-04, a named human reviewer, the form of the review record | Owner, U01 task | The claims U04 reads |
| 7 | Security review of section 7 of the storage plan | Security reviewer; can be the person of 5 | Start of building |
| 8 | A task for U04-NB | Owner | The code |

Steps 1 to 4 are documents and can be finished quickly. 5 and 6 need people.

## 6. Decisions the Owner has to make

| ID | Question | Recommendation |
|---|---|---|
| M50 | Merge #50? | Yes. It does not put A1 in force |
| S1-P | Accept the two steps for U03 as planning? | Yes |
| S1-R | Who does the technical review with own runs? | One person for section 2 of the inventory and section 7 of the storage plan |
| P18-1, P18-2 | Accept the storage plan? Accept MC-1? | After the confirmation |
| Later | A1-P, P2, U2-H, retention before the first real row, DATA-01, DATA-04 | Unchanged, open |
