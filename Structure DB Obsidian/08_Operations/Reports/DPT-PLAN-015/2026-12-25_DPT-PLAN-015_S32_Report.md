---
id: DPT-PLAN-015-S32-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, p30-u03, database, sprint, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S32: sprint report, core completion (PUBLIC_SAFE)

2026-12-25. Claude Code, author. **Record task: DPT-PLAN-015.** One report for five parts, `DEVELOPMENT_WORKFLOW.md` §4.8. All new commits are LOCAL_ONLY.

## Common part

**Tools:** Git, GitHub CLI (read only), Python, Docker for one throw-away database. Nothing installed. No Codex, no Gemini, no other agent. Production: no change.

**Human Owner decisions:** the directions of 2026-12-25 (DIR-25), [[Decision_Log]]. They are directions and accept no text, code, finding, claim or right. **Independent reviewer decisions:** none. **Publication authorization:** none in this sprint.

**Publication event of the sprint before, recorded here once:** #43 `a917c26f093c088ec3a65484a0e3f7e0d0dff1e2`, #44 `5a8d2c76a0008b700f19b2cdce57e3570023586c` and #50 `38ecea41399922709c76ee9ec4c5fc40bed42529` were published on 2026-12-24 at 19:31:53Z and read back at 19:32:17Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for the sessions S16 and S31. The authorization has ended.

**Routine agent decisions**

| No. | Decision | Reason |
|---|---|---|
| R-1 | The circle between W-R7 and C-PROV is answered in a small amendment of its own, on a new branch, and not in #44 | `DEVELOPMENT_WORKFLOW.md` §3.4 asks for a planning amendment when acceptance changes. #44 stays blocked for a long time; an answer inside it could not take effect |
| R-2 | The clause for T39 is part of the same amendment | Both change only how U03 is accepted; one review and one Owner decision |
| R-3 | Policy r4 changes only the three reported points; the conditions of option B are word for word those of r3 | Amendment A1 refers to them and must not change under its reviewer |
| R-4 | The storage plan is written now, for name and brand only | It is a document; no accepted rule makes it wait. Its merge waits for the policy |
| R-5 | Building U04 before the first real record is asked as a separate question (MC-1) | It changes the merged map, so nobody but the Owner decides it |
| R-6 | One review request replaces two | The same reviewer reads all of it |
| R-7 | Overview logs are changed only on this branch | Fewer conflicts between the branches |

**Shared checks**

| Check | Result |
|---|---|
| `python -m unittest database.tests.test_validate_docs` | 27 of 27 on this branch and on both new branches |
| Documentation validator, tasks IMP-P1-01 / IMP-P1-02 | This branch 57/56 messages, as before. New branches 2/1: two old messages about test evidence of `database/`, which are on `main`. **Known, not a clean result.** None comes from the new texts |
| `git diff --check` for each commit | Clean |
| Private data and secrets in the new lines | 0 hits: tokens, keys, mail addresses, private folders |
| Trial for the storage plan | 51 of 51 expected results, twice; **author's trial, no acceptance evidence** |

**Not run:** the service tests of U03 (its code is unchanged, trees `8ec25691b60aa4c4c930f079065f9859e1edd872` and `f47fd77f8ba482b0211b5fad65a04869a407f287`), T39, T46, H1, any security assessment, any website test, any independent review.

**Not touched:** #56 and its branch, folder and containers; the private U01 files; every receipt.

## DPT-PLAN-011: U03 accepted in two steps (new branch)

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011 (U03 acceptance stages)
TASK_TYPE=PLANNING, amendment (class C)
SESSION_ID=AS-S1
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is a proposed amendment)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-acceptance-stages
START_SHA=88576b24f4ec5b0d827b0a86b7161b12e33d32e3 (main)
END_SHA=eb0ec509912bb031a1afdcb61fcf7d01aa1fe471 (work; the session entry follows it)
PR_URL=NOT CREATED
PR_STATE=NOT CREATED; branch not on GitHub
MAJOR_TOPICS_DONE=stage D and stage O; order of W-R7 and C-PROV; one clause of T39
MAJOR_TOPICS_OPEN=independent planning review; Owner decision; receipt; merge
WORK_COMPLETED=amendment r1, SHA-256 d48b7446c2d5e659ddb51b1a3efbc8d5919b7b3c2a506f25c2c551160cdb3313
EXACT_FILES_CHANGED=06_Engineering/Post_PR30_U03_Amendment_Acceptance_Stages.md; then the task note of DPT-PLAN-011
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=NOT APPLICABLE
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=author's reading; no test was run for it
BLOCKERS=not reviewed
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part B of the consolidated request
OWNER_ACTION_REQUIRED=permission for the first publication; later the decision S1-P
```

- **Stage D** accepts the code for a throw-away database with invented data. **Stage O** is needed for a real person, a real login or the live database. Every requirement of r7 stands in one of the two. None is dropped.
- **Checked against the code:** nothing in `service/principal/`, `app.py`, `config.py` or migration 009 uses the window rule of r7. `activation.py` only asks for a reference with the name `r7_zero_backends`; that is a form check and no proof. The amendment says so.
- **The known HIGH finding stays open** and must be repeated in every stage D record. The faulty rule is forbidden for every real login.
- **T39:** one exception, exactly the one the Owner approved for U03-T42. T39 itself is not run and not passed.

## IMP-APP-01: U03, #43

```text
PROJECT=DoomParfum By TK
TASK_ID=IMP-APP-01
TASK_TYPE=IMPLEMENTATION, records only (class A)
SESSION_ID=S17
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#39
APPROVED_PLAN_SHA=c56033e4c037062b6717e4764e3aeebaef3c22f1
BRANCH=feat/p30-u03-disposable-principal
START_SHA=a917c26f093c088ec3a65484a0e3f7e0d0dff1e2
END_SHA=a917c26f093c088ec3a65484a0e3f7e0d0dff1e2 (no code change; the session entry follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/43
PR_STATE=OPEN, Draft, a917c26f093c088ec3a65484a0e3f7e0d0dff1e2 on GitHub
MAJOR_TOPICS_DONE=state separated into five classes; way to stage D named
MAJOR_TOPICS_OPEN=M1 to M8 in the task note
WORK_COMPLETED=records
EXACT_FILES_CHANGED=task note of IMP-APP-01
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT RUN; none changed
DATA_RIGHTS_VERIFICATION=NOT APPLICABLE
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=author's records only
BLOCKERS=no review of the B-2 correction and M6-PX; nobody named for the own runs; the amendment is not in force
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part D of the request; then own runs
OWNER_ACTION_REQUIRED=S1, S1-R; later S1-P
```

- **No finding needed a code change.** The B-2 correction (`821ff4181d0bb243342110834106f555e2abaa49`) and M6-PX in T11 (`2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`) are finished by the author and wait for a reviewer.

## DPT-PLAN-011: W-R7, #44

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011 (W-R7)
TASK_TYPE=PLANNING, records only (class A)
SESSION_ID=W-R7 S17
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is a proposed amendment)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-wr7-standalone
START_SHA=5a8d2c76a0008b700f19b2cdce57e3570023586c
END_SHA=5a8d2c76a0008b700f19b2cdce57e3570023586c (the session entry follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/44
PR_STATE=OPEN, Draft, 5a8d2c76a0008b700f19b2cdce57e3570023586c on GitHub
MAJOR_TOPICS_DONE=the circle with C-PROV has a proposed answer
MAJOR_TOPICS_OPEN=review of r15; PB-1, PB-2, PB-3
WORK_COMPLETED=records
EXACT_FILES_CHANGED=task note of DPT-PLAN-011
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=NOT APPLICABLE
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=design text; nothing is operated
BLOCKERS=r15 not reviewed; PB-1 to PB-3 unsatisfied; C-PROV not authorized
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part C of the request
OWNER_ACTION_REQUIRED=S1; later S1-P
```

- **r15 is unchanged,** commit `27e144bd3d4e78581adccabdf6feafe623c38156`. No revision 16.
- **The circle:** W-R7 waits for C-PROV (PB-2), and C-PROV as written needs W-R7. Proposed: first a live server without any login (C-PROV-A) and its evidence for PB-2, then the merge of W-R7, then login and activation (C-PROV-B). The Owner's decision OD-W7-5 (a) stays as it is.

## DPT-PLAN-018: storage plan for name and brand (new branch)

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-018
TASK_TYPE=PLANNING (class B)
SESSION_ID=S1
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is the plan)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-018-storage-contract
START_SHA=88576b24f4ec5b0d827b0a86b7161b12e33d32e3 (main)
END_SHA=c5182056450c344b0d37d9331490a6c92238ed82 (work; the session entry follows it)
PR_URL=NOT CREATED
PR_STATE=NOT CREATED; branch not on GitHub
MAJOR_TOPICS_DONE=plan r1: input, one write, refusals, taking back, write role, tests, MC-1
MAJOR_TOPICS_OPEN=planning review; security review of the write role; P18-1; P18-2
WORK_COMPLETED=plan r1, SHA-256 d4c479748b52eb159ec11a67d29ff22047657b371cb351fa5b0dc90e1aae4da5
EXACT_FILES_CHANGED=07_Delivery/Planning_PRs/DPT-PLAN-018_Storage_Contract_Name_and_Brand.md; then its task note
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=in the trial: 37 steps that must be refused, all refused
DATA_RIGHTS_VERIFICATION=invented rows only; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=the sketch of the trial is not reviewed and not part of the PR; T18-12, T18-14, T18-15 and T18-16 were not tried
BLOCKERS=not reviewed; its merge waits for policy r4
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part E of the request
OWNER_ACTION_REQUIRED=permission for the first publication; later P18-1 and P18-2
```

- **Trial:** PostgreSQL 16.15, new container without network, removed afterwards; migrations 001 to 008, then again with migration 009 of #43. No existing database was opened, and no container of another task was used.
- **Found:** a login can count as curator without having any right of the curator role. This makes the write role narrower than the proposal of 2026-12-24 (DB-2). It needs the security review.
- **Seen again:** a record in state `draft` is still visible in a private area (DB-6). U05 has to solve that.

## DPT-PLAN-015: real-data foundation, #50

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S32
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-live-catalogue-preparation
START_SHA=38ecea41399922709c76ee9ec4c5fc40bed42529
END_SHA=fd1b55c6c876a0a126ab3a600563b5fbb07aca2d (work; this report follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/50
PR_STATE=OPEN, Draft, 38ecea41399922709c76ee9ec4c5fc40bed42529 on GitHub
MAJOR_TOPICS_DONE=policy r4; one review request; status of U01 to U13
MAJOR_TOPICS_OPEN=verdict on r4; person for A1; U01 r14
WORK_COMPLETED=policy r4 at 8550fbbd140c0b2bb69f9f476803ef1920888d64, SHA-256 3da56a65cd744c3b79be2bc08628b29d7eb05e1aa41b18397f648912f919022d; request and status at fd1b55c6c876a0a126ab3a600563b5fbb07aca2d
EXACT_FILES_CHANGED=U02_Task_Proposal, U04_U07_Task_Proposals, Foundation_Status, Review_Handoff_Set, U02_A1_Reviewer_Instruction, Core_Sprint_Consolidated_Review_Request; then this report, summary, task note, Decision_Log, Backlog, both logs
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=documentation only; the author received ChatGPT's advice on r3 only through the Owner's instruction
BLOCKERS=no verdict on r4, A1 and U01 r14; no person for A1
NEXT_RECOMMENDED_AGENT=ChatGPT in the existing conversation; a person for A1
NEXT_EXACT_ACTION=publication, then send the consolidated request
OWNER_ACTION_REQUIRED=publication; S1, A1-P, P2, U2-H, I1-P
```

- **The advice on r3 is recorded as advice.** No verdict on r3 exists, and none on r4.
- **Unchanged:** amendment A1 (SHA-256 `871f8f4a…`), its package, policy r3 at its commit, DATA-02.
- **U01 to U13:** [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 4.

## Implementation

**None.** U04 waits for U01, U02 and U03; U05 to U07-B follow it. The sketch of the trial is no implementation.

**Next core building task:** U04 for name and brand (proposed ID IMP-DB-02), after the merge of DPT-PLAN-018. Without MC-1 it waits for U01, U02 and U03 as a whole.
