---
id: DPT-PLAN-015-S33-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, p30-u03, database, sprint, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S33: answers to the consolidated review (PUBLIC_SAFE)

2026-12-25. Claude Code, author. **Record task: DPT-PLAN-015.** One report for three tasks, `DEVELOPMENT_WORKFLOW.md` §4.8. All new commits are LOCAL_ONLY.

## Common part

**Tools:** Git, Python, Docker for throw-away databases. Nothing installed. No Codex, no Gemini, no other agent. Production: no change.

**Independent reviewer decision:** ChatGPT, 2026-12-25, [[2026-12-25_Consolidated_Planning_Review]], unchanged text beside it. Policy r4: ACCEPT AS PLANNING, U02-NB only. Amendment for U03 and storage plan: CHANGES REQUIRED. W-R7 r15, B-2 and M6-PX: REVIEW INCOMPLETE.

**Human Owner decisions:** none in this session. The Owner handed over the review. **No acceptance of U02-NB is recorded, because none was given.**

**Publication authorization, ended:** the Owner allowed five exact targets. Published on 2026-12-25 at 02:44Z, read back at 02:45:44Z: #43 `30599e7c8f2ee5a1ae7aee24d86fa1cfbe4e99b2`, #44 `d4448b0fa817cc966126c30f0b7be88e20c91f6d`, #50 `b2f3c7390e9978475c9e6e295c228204496d0da3`, and the new Drafts [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59) `1464df0b6f700d6e235af3e5618465a941655030` and [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) `dfba25843577880872158b1ff0a0dc4818e06d2a`. All Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for the sessions S32, S17, AS-S1 and DPT-PLAN-018 S1. **There is no authorization for the commits of this session.**

**Routine agent decisions**

| No. | Decision | Reason |
|---|---|---|
| R-1 | #43 and #44 get no commit, not even a record | The review asks to keep them as they are. Their results are recorded here; the next working session of each task adds its own entry |
| R-2 | The requirements that rest on the window rule stay **inside** stage D | The review found their separation not proven. A failed requirement must not become a later one only by a planning text |
| R-3 | A live server without a login counts as live provisioning | The register blocks live provisioning without an exception |
| R-4 | The storage plan needs DATA-04 and a security review of its write role before building starts | Stricter than r1. DATA-04 is a condition of the U01 contract |
| R-5 | The storage plan stops real sources technically until the Owner has decided about retention | The rule alone would depend on a person remembering it |
| R-6 | No second receipt for DPT-PLAN-015 | §4.6: one for each task. It exists since #49 |

**Shared checks**

| Check | Result |
|---|---|
| `python -m unittest database.tests.test_validate_docs` | 27 of 27 on each of the three branches |
| Documentation validator, `IMP-P1-01` | #50: 57 messages, as before. #59: 7. #60: 2. All from text on `main` or from older notes. **Known, not a clean result** |
| `git diff --check` for each commit | Clean |
| Private data and secrets in the new lines | 0 hits |
| Trial of the storage rules, r2 | 108 of 108 expected results, twice. **Author's trial, no acceptance evidence** |

**Not run:** service tests of U03, T39, T46, H1, any security assessment, website tests, the existing database suites. No code of a branch changed.

**Not touched:** #43, #44; #56 with its branch, folder and containers; the private U01 files; every receipt; amendment A1; policy r4.

## Open requirements for a technical or security reviewer

Nobody is named (S1-R). They block U03 stage D, stage O and the building of U04-NB, and no planning text replaces them: [[2026-12-25_Core_Sprint_Successor_Review_Request]], section 5.

## DPT-PLAN-011: U03 accepted in two steps, #59

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011 (U03 acceptance stages)
TASK_TYPE=PLANNING, amendment (class C)
SESSION_ID=AS-S2
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is a proposed amendment)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-acceptance-stages
START_SHA=1464df0b6f700d6e235af3e5618465a941655030
END_SHA=fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a (work; the session entry follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/59
PR_STATE=OPEN, Draft, 1464df0b6f700d6e235af3e5618465a941655030 on GitHub
MAJOR_TOPICS_DONE=B-01, B-02, B-03 answered in revision 2
MAJOR_TOPICS_OPEN=second look; Owner decision; receipt; merge
WORK_COMPLETED=amendment r2, SHA-256 4188dba0865f4e623056a997782b47c40377cd7a380822c84744f534d2c8c20a
EXACT_FILES_CHANGED=06_Engineering/Post_PR30_U03_Amendment_Acceptance_Stages.md; then the task note of DPT-PLAN-011
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=NOT APPLICABLE
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=author's reading of code and templates; no test was run for it
BLOCKERS=r2 not reviewed
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part B of the successor request
OWNER_ACTION_REQUIRED=publication; S1; later S1-P
```

- **B-01:** nine conditions for stage D; only a confirmed `PASS` counts. Five lines rest on the window rule: two are NOT MET, three NOT ESTABLISHED. They block stage D until an independent assessment says `SEPARATE` and the Owner names them. The known HIGH finding stays open in every case.
- **B-02:** three levels and twelve steps. Each step names what must be there before it. The order was checked for circles, with and without the separation: none. No step is authorized.
- **B-03:** nine cases with the manual clock, one case in the running container; neither replaces the other. Formal T39 is open.

## DPT-PLAN-018: storage plan for name and brand, #60

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-018
TASK_TYPE=PLANNING (class B)
SESSION_ID=S2
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (this is the plan)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-018-storage-contract
START_SHA=dfba25843577880872158b1ff0a0dc4818e06d2a
END_SHA=d22a561b2d3618e627066181b715105b54b10db5 (work; the session entry follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/60
PR_STATE=OPEN, Draft, dfba25843577880872158b1ff0a0dc4818e06d2a on GitHub
MAJOR_TOPICS_DONE=E-01 to E-04 answered in revision 2; new trial
MAJOR_TOPICS_OPEN=second look; security review of the write role; P18-1; P18-2; retention
WORK_COMPLETED=plan r2, SHA-256 5e63660fecfb7bb8acf85f3a9155b52d638b3bb141b58f519d0b07e0a369a4b8
EXACT_FILES_CHANGED=07_Delivery/Planning_PRs/DPT-PLAN-018_Storage_Contract_Name_and_Brand.md; then its task note
TEST_COMMANDS_AND_RESULTS=trial 108 of 108 with migrations 001 to 008, and again with 009 of #43; see the common part
NEGATIVE_CONTROLS=62 refusals with a fixed reason and no new row; ten rules switched off in two groups: 23 and 16 cases failed
DATA_RIGHTS_VERIFICATION=invented rows only; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=named in the task note on that branch
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=the sketch is not reviewed and not part of the PR; T18-14 and T18-16 were not tried, T18-03, T18-10, T18-15, T18-17 and T18-20 only in part
BLOCKERS=r2 not reviewed; its merge waits for the acceptance of U02-NB
NEXT_RECOMMENDED_AGENT=ChatGPT, in the existing conversation
NEXT_EXACT_ACTION=part E of the successor request
OWNER_ACTION_REQUIRED=publication; S1; later P18-1, P18-2 and the decision about retention
```

- **E-01:** each claim, the identity and the permission of each field must belong to exactly the record, revision, file and value that is written.
- **E-02:** an entity is found by source, kind and key. A decision about a brand reaches its perfumes through a rule for U05; `draft` alone protects nothing, as the trial shows again.
- **E-03:** one table for every requirement in force. **DATA-04 is needed;** r1 was wrong. M5 is a limit of scope.
- **E-04:** what happens to rows after a permission ends is open and stops real intake. Today's database cannot delete these rows, so an answer "delete" needs its own plan first.

## DPT-PLAN-015: real-data foundation, #50

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S33
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-live-catalogue-preparation
START_SHA=b2f3c7390e9978475c9e6e295c228204496d0da3
END_SHA=22378e34ae00dd19f54c8679104e78a8177349f9 (work; this report follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/50
PR_STATE=OPEN, Draft, b2f3c7390e9978475c9e6e295c228204496d0da3 on GitHub
MAJOR_TOPICS_DONE=review recorded; one bounded successor request; states of U02 to U05; closeout of U02-NB prepared
MAJOR_TOPICS_OPEN=Owner decision on U02-NB; person for A1; U01 r14
WORK_COMPLETED=records and request at 22378e34ae00dd19f54c8679104e78a8177349f9
EXACT_FILES_CHANGED=Consolidated_Planning_Review with its original text, Successor_Review_Request, Consolidated_Review_Request (marked as answered), Foundation_Status, Review_Handoff_Set, U04_U07_Task_Proposals; then this report, summary, task note, Decision_Log, Backlog, both logs
TEST_COMMANDS_AND_RESULTS=see the common part
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=the one receipt of this task exists since #49; none is added
KNOWN_LIMITATIONS=documentation only; the SHA-256 of the review is calculated from the pasted text
BLOCKERS=the Owner's decision on U02-NB; no person for A1; no review of U01 r14
NEXT_RECOMMENDED_AGENT=ChatGPT in the existing conversation; a person for A1
NEXT_EXACT_ACTION=the Owner's decision U02-A; publication; then the successor request
OWNER_ACTION_REQUIRED=U02-A, publication, S1, S1-R, A1-P, P2, U2-H, I1-P
```

- **Policy r4 is not edited.** Its status changes only after the Owner's decision. The steps are in [[2026-12-25_Consolidated_Planning_Review]], section 4.
- **U01 to U13:** [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 4.

## Implementation

**None, and none is free.** IMP-WEB-05 (#56) runs in its own workstream. U04-NB (proposed ID IMP-DB-02) waits for the merge of its plan. With MC-1 it also waits for the U01 contract with DATA-01 and DATA-04, the acceptance of U02-NB, U03 stage D, the security review of the write role and a task of its own; without MC-1 for U01, U02 and U03 as a whole. The sketch of the trial is no implementation.
