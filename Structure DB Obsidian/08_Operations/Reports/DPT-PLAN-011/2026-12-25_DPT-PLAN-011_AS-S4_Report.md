---
id: DPT-PLAN-011-AS-S4-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, sprint, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 AS-S4: closeout after the merge of #50 (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Shared report of a sprint (§4.8). **Record task: DPT-PLAN-011.** All new commits are LOCAL_ONLY.

**Result:** #50 is on `main` and policy r4 is in force for names and brands. The Owner's decisions S1-P, P18-1 and P18-2 are in the register. #59 and #60 are complete as planning tasks and wait for publication and the Owner's merge. #43 and #44 have the new `main` and stay BLOCKED. **No application code was written, because no code unit is free to start** (section 6).

## 1. Common part

**Tools:** Git, GitHub CLI (reading only), Python. Docker only for the trial in section 4 (throw-away containers, removed) and for one look at the state of the website containers. Nothing installed. No other agent. Production: no change.

**Merge of #50, checked on GitHub at 2026-12-25T07:02:09Z**

| Item | Value |
|---|---|
| Merge | Human Owner, 07:00:02Z, `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f`, parents `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` and `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5` |
| Content | Tree `53f0c29a8966137995505571099e9007b0e1551e`, equal to the tree calculated from the two parents |
| Policy r4 | Blob `47cd8d4105de37428e6494c10524ae29ca0c8480`. Against the accepted version `8550fbbd140c0b2bb69f9f476803ef1920888d64` only status, title and the acceptance note differ |

The publication and merge are recorded once, in the task note of DPT-PLAN-015 on this branch.

**Publication authorization, ended:** "Publish all three". #59 to `ed69da9dc5579f930610b3a251c0c538fff92621`, #60 to `5c7e5b472a6d82c3bc0e9dfe3cc33621088d2cdf`, #43 to `f3a74b3bb98d83a29c33318426e70127f87689f1`. Pushed without force from 04:24:21Z, read back 04:24:55Z: all Draft, no conflict at that time. No push after that.

**Human Owner decisions:** S1-P ("Accept S1-P"); P18-1 and P18-2 ("Accept P18-1 and P18-2"); the merge of #50. [[Post_PR30_Owner_Decision_Register]], section 21.

**Independent reviewer decisions:** ChatGPT, planning only, by reading: amendment r2 and storage plan r3 ACCEPT AS PLANNING. No technical review took place.

**Routine agent decisions**

| No. | Decision | Reason |
|---|---|---|
| R-1 | All overview files change on the branch of #59 only | #60, #43 and #44 then add nothing to the shared logs in this session |
| R-2 | P18-1 and P18-2 are in the same register revision as S1-P | One register entry, no second one on #60. This is why #59 is merged first |
| R-3 | In #43 and #44 the branch's own log lines stand before the new lines of `main` | So #43 and #44 also have no conflict after the merges of #59 and #60, and need no second round |
| R-4 | The amendment r2 and the plan r3 are not touched, although their headings still say PROPOSED | The merged bytes are the reviewed bytes. Register, task notes and receipts say what was decided |
| R-5 | The wrong start command in the comment of `service/compose.yaml` is not corrected now | The file belongs to the version under review. Section 4 |

**Shared checks**

| Check | Result |
|---|---|
| `python -m unittest database.tests.test_validate_docs` | 27 of 27, on each of the four branches |
| Documentation validator, `IMP-P1-01` / `IMP-P1-02` | #59: 57/56 with this report present; #60: 2/1; #43: 44/43; #44: 35/34. Every message was compared with `main`: links in older text, or the known two about stale test evidence. **None from new text, but not a clean result** |
| `git diff --check` against `main` | Clean on all four |
| Scan for private data and secrets, added lines | #59, #60, #44: 0. #43: 9 hits, the same 9 as at the published head; read one by one, they are names of variables and parameters in code, no secret |
| Both sides of every merged log | Every line of both sides kept, 0 deleted lines against both parents |
| Order of merges, simulated without changing a branch | `main` + #59 + #60: no conflict; after that #43 and #44, each alone: no conflict. #44 after #43 has one again |

**Not run:** the full U03 service tests, T39, T46, H1, any security assessment, the database and website suites, T18-01 to T18-21 as acceptance tests. No application code changed.

## 2. DPT-PLAN-011: U03 accepted in two steps (#59)

- S1-P is recorded in the register, revision 11. The amendment is unchanged: `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`, SHA-256 `4188dba0865f4e623056a997782b47c40377cd7a380822c84744f534d2c8c20a`.
- **It changes no state of the code.** U03 is BLOCKED, the known HIGH finding is open, no line of list F is released.
- The records of the merge of #50 are part of this work, because the branch of #50 is finished.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011
TASK_TYPE=PLANNING AMENDMENT (class C)
SESSION_ID=AS-S4
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (planning)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-acceptance-stages
START_SHA=ed69da9dc5579f930610b3a251c0c538fff92621
END_SHA=81505f3b66d31c0a8ac7a80b1084e37611e7862c (work; this report, the task note and the receipt follow it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/59
PR_STATE=OPEN, Draft, ed69da9dc5579f930610b3a251c0c538fff92621 on GitHub
MAJOR_TOPICS_DONE=merge of #50 recorded; register revision 11; overview files
MAJOR_TOPICS_OPEN=publication; Owner merge
WORK_COMPLETED=S1-P record 6de48abc2bd5d2211931a4b147ae9571bcf6982c; main taken in d1b68cbde232b563f635d741f16765ad6958e2db; records at END_SHA
EXACT_FILES_CHANGED=Post_PR30_Owner_Decision_Register, DPT-PLAN-015_Real_Catalogue_Foundation_Status, both task notes, Project_Status, Backlog, Decision_Log, Change_Log; then this report, summary, Agent_Run_Log, receipt
TEST_COMMANDS_AND_RESULTS=see Shared checks
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA
FINAL_RECEIPT=WRITTEN AFTER THIS REPORT, in the last commit of the branch
KNOWN_LIMITATIONS=documents only; the review was a continued conversation, by reading
BLOCKERS=none for the planning task
NEXT_RECOMMENDED_AGENT=Human Owner
NEXT_EXACT_ACTION=publication, Ready for Review, merge
OWNER_ACTION_REQUIRED=publication authorization; merge of #59 before #60
```

## 3. DPT-PLAN-018: storage plan for name and brand (#60)

- r3 is unchanged: `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`. ACCEPT AS PLANNING, E-R2-01 closed, no open finding.
- P18-1 and P18-2 are accepted. **MC-1 is a limited exception for U04-NB** and is in force only when #60 and register revision 11 are both on `main`.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-018
TASK_TYPE=PLANNING (class B)
SESSION_ID=S4
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (planning)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/dpt-plan-018-storage-contract
START_SHA=5c7e5b472a6d82c3bc0e9dfe3cc33621088d2cdf
END_SHA=0a5bcd5519ce7050a3589c954bac0f79f8ca0fbd (work; the task note and the receipt follow it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/60
PR_STATE=OPEN, Draft, 5c7e5b472a6d82c3bc0e9dfe3cc33621088d2cdf on GitHub
MAJOR_TOPICS_DONE=final review, P18-1 and P18-2 recorded; main taken in without a conflict
MAJOR_TOPICS_OPEN=publication; Owner merge after #59
WORK_COMPLETED=d70d870928e83fbf66cefb0971ab123076c6ddec, f947c8c65598c4f21de6ae3b8b18d3a6bf6131a2, 1b8956b8dd1d4a8c7f4cf61a69bf905c2853c061, END_SHA
EXACT_FILES_CHANGED=review record and its original text, task note; then the receipt
TEST_COMMANDS_AND_RESULTS=see Shared checks; no new trial
NEGATIVE_CONTROLS=NOT RUN in this session
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA
FINAL_RECEIPT=WRITTEN AFTER THIS REPORT, in the last commit of the branch
KNOWN_LIMITATIONS=the author's trial of r3 (141 of 141) is no acceptance evidence; retention after a permission ends is open
BLOCKERS=none for the planning task; building: section 6
NEXT_RECOMMENDED_AGENT=Human Owner
NEXT_EXACT_ACTION=publication, Ready for Review, merge after #59
OWNER_ACTION_REQUIRED=publication authorization; merge
```

## 4. IMP-APP-01: the U03 code (#43)

- `main` taken in. Conflicts only in Backlog, Agent_Run_Log and Change_Log. **Unchanged:** `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`, migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287`, all receipts and reports.
- **The commands for a technical reviewer were tried once,** from a fresh public clone at `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` (the same `service/` tree): E2 106 of 106 tests, and the scanner without a failure on both images; E3 8 of 8 and 11 of 11. **By the author. It shows that the commands work. It is no independent evidence, and E2 and E3 stay open.**
- **One fault found, not corrected:** the start command in the comment at the top of `service/compose.yaml` stops before the tests can run, because it ends when the one-shot `pki` container ends. It works in three steps: `up -d --wait db`, `run --rm --no-deps tests`, `down -v`. Correct it together with the answer to section 3 of the inventory, before the T39 run.
- **Still missing:** E1 to E10 and W1 to W6 of the evidence inventory. None of them can be done by the author, by ChatGPT's reading, or by another Claude session.

```text
PROJECT=DoomParfum By TK
TASK_ID=IMP-APP-01
TASK_TYPE=IMPLEMENTATION (records only in this session, class A)
SESSION_ID=S19
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#39 (MERGED)
APPROVED_PLAN_SHA=c56033e4c037062b6717e4764e3aeebaef3c22f1
BRANCH=feat/p30-u03-disposable-principal
START_SHA=f3a74b3bb98d83a29c33318426e70127f87689f1
END_SHA=9c69d512b6e2ca2af77a9db7e53dc39c21c81166 (work; the task note follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/43
PR_STATE=OPEN, Draft, f3a74b3bb98d83a29c33318426e70127f87689f1 on GitHub; conflict with main there until this is published
MAJOR_TOPICS_DONE=main taken in; reviewer commands tried
MAJOR_TOPICS_OPEN=E1 to E10, W1 to W6 of the inventory
WORK_COMPLETED=merge at END_SHA
EXACT_FILES_CHANGED=Backlog, Agent_Run_Log, Change_Log (both sides kept) and what #50 brings; then the task note
TEST_COMMANDS_AND_RESULTS=the trial above, author only; see Shared checks
NEGATIVE_CONTROLS=NOT RUN
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA
FINAL_RECEIPT=NOT WRITTEN; U03 is BLOCKED
KNOWN_LIMITATIONS=author results are not independent evidence
BLOCKERS=no eligible technical reviewer is named (S1-R); known HIGH finding
NEXT_RECOMMENDED_AGENT=a person with Docker and PostgreSQL knowledge
NEXT_EXACT_ACTION=S1-R, then E2 and E3
OWNER_ACTION_REQUIRED=S1-R; publication of the reconciliation
```

## 5. DPT-PLAN-011 W-R7 (#44)

- `main` taken in. Conflicts only in the DPT-PLAN-011 task note, Agent_Run_Log and Change_Log. **W-R7 r15 is unchanged,** SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db`.
- Its circle with C-PROV is answered in #59 (AS-4a). That is accepted as planning and in force with the merge of #59. It does not unblock W-R7: PB-1 to PB-3 need evidence.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-011
TASK_TYPE=PLANNING AMENDMENT (records only in this session, class A)
SESSION_ID=W-R7 S18
AGENT=Claude Code (author)
APPROVED_PLAN_PR=NOT APPLICABLE (planning)
APPROVED_PLAN_SHA=NOT APPLICABLE
BRANCH=plan/p30-u03-wr7-standalone
START_SHA=d4448b0fa817cc966126c30f0b7be88e20c91f6d
END_SHA=3092956d806c28972652ca3ded11b142e3bc9d13 (work; the task note follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/44
PR_STATE=OPEN, Draft, d4448b0fa817cc966126c30f0b7be88e20c91f6d on GitHub; conflict with main there until this is published
MAJOR_TOPICS_DONE=main taken in
MAJOR_TOPICS_OPEN=review of S12-W7-02 and S12-W7-03; PB-1, PB-2, PB-3
WORK_COMPLETED=merge at END_SHA
EXACT_FILES_CHANGED=task note, Agent_Run_Log, Change_Log (both sides kept) and what #50 brings
TEST_COMMANDS_AND_RESULTS=see Shared checks
NEGATIVE_CONTROLS=NOT APPLICABLE
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=END_SHA
FINAL_RECEIPT=NOT WRITTEN; W-R7 is BLOCKED
KNOWN_LIMITATIONS=the review of 2026-12-25 was incomplete; nothing was closed
BLOCKERS=PB-1 to PB-3; technical review
NEXT_RECOMMENDED_AGENT=a technical reviewer
NEXT_EXACT_ACTION=S1-R
OWNER_ACTION_REQUIRED=S1-R; publication of the reconciliation
```

## 6. The next core task: IMP-DB-02, storing name and brand

**Not eligible. Nothing was started.** IMP-DB-02 is a proposed ID. With MC-1 it needs:

| No. | Prerequisite | State on 2026-12-25 | Who |
|---|---|---|---|
| 1 | Policy r4 on `main` | **Done** | – |
| 2 | #59 on `main` (two steps for U03, register revision 11) | Accepted; publication and merge open | Owner |
| 3 | #60 on `main` (storage plan, MC-1) | Accepted; publication and merge open, after 2 | Owner |
| 4 | U03 stage D: E1 to E10 | Open. **No technical reviewer (S1-R)** | Reviewer, then Owner |
| 5 | U01 contract r14: planning review, security review, then BatchA with DATA-01 and DATA-04 and a named person for the claims | Open. The package for the planning review is complete; its hashes were checked again today and match. **The hand-over is not allowed (U2-H)** | Owner, reviewers |
| 6 | Security review of section 7 of the storage plan | Open. **No reviewer (S1-R)** | Reviewer |
| 7 | An exact task for building | After 1 to 6 | Owner |

**DATA-01 and DATA-04:** the Owner's directions of 2026-12-22 (review without promotion; unknown stays unknown) are not answers. Both rows stay UNANSWERED, because they belong to BatchA, which comes after the U01 reviews.

**Smallest next steps, side by side:**

1. **A person repeats E2 and E3 of the inventory** (S1-R). It waits for no merge.
2. **ChatGPT reads the U01 contract r14 for the planning review,** if the Owner allows the hand-over of the two private files (U2-H). It needs no new person. It is not the security review and not G-IND.

## 7. Decisions the Owner has to make

| ID | Question | Recommendation |
|---|---|---|
| Publication | Publish #59, #60, #43 and #44 at the exact commits of the packet? | Yes, once, together |
| M59, M60 | Merge #59, then #60? | Yes, in this order |
| **S1-R** | Who does the technical review with own runs? | One person for section 2 of the inventory and section 7 of the storage plan |
| **U2-H** | Hand the two private U01 files to ChatGPT, for the planning review only? | Yes, if the Owner agrees that private files go to that service |
| Later | A1-P, P2, I1-P, DATA-01, DATA-04, retention before the first real row | Unchanged, open |
