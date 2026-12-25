---
id: DPT-PLAN-018
project: DoomParfum By TK
type: task
status: planning-draft
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, database, storage, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-018: storage contract for name and brand (U04, first part)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-018-storage-contract`, from `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` |
| PR | [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60), OPEN, Draft at `5c7e5b4` (r3); records of S4 LOCAL_ONLY |
| State | **r3: ACCEPT AS PLANNING** (ChatGPT, 2026-12-25), no open finding. **P18-1 and P18-2 accepted by the Owner, 2026-12-25.** Waits for the merge of #50 |
| Production mutation allowed | NO |

ID check on 2026-12-25: no branch, commit, note or PR used `DPT-PLAN-018`.

## Goal

One plan for writing a checked perfume name and brand into the database, with its input, refusals, undo and write role. **In scope:** contract, tests to be written, a proposed change of the dependency map (MC-1). **Out of scope:** code, a migration, a login, real data, notes and materials, a permission.

**Dependencies:** for the merge, the policy for names and brands on `main` (DPT-PLAN-015, r4, accepted by the Owner on 2026-12-25; #50 is not merged yet). For building, section 8 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, section 7 has a security review (before building is accepted at the latest), the Owner has answered P18-1 and P18-2, the one receipt is written, and the Owner merges.

## Session register

### Session S1: plan r1

State: CLOSED. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `88576b24f4ec5b0d827b0a86b7161b12e33d32e3`.

- **Work:** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r1 at `c5182056450c344b0d37d9331490a6c92238ed82`, SHA-256 `d4c479748b52eb159ec11a67d29ff22047657b371cb351fa5b0dc90e1aae4da5`. It starts from sections 2, 9 and 15 of `DPT-PLAN-015_U04_U07_Task_Proposals.md` (branch of #50).
- **Decisions:** DIR-25 (Human Owner): continue with core planning where it is allowed. It accepts nothing here. Routine agent decisions: name and brand only; a narrower write role than DB-2; MC-1 as a separate question. None by a reviewer.
- **Checks:** trial with invented rows, 51 of 51 expected results, once with migrations 001 to 008 and once with `009` of #43; new PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** Validator tests 27 of 27; documentation validator 2/1 messages, both on `main` already, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T18-01 to T18-16 as acceptance tests; the existing database test suite (no code changed); planning review; security review.
- **Limits:** the sketch is not reviewed and lies only on the author's computer; hashes in section 11 of the plan.
- **Next action:** publication as one Draft PR, if the Owner allows it; then part E of the one review request, `2026-12-25_Core_Sprint_Consolidated_Review_Request.md` (branch of #50, commit `fd1b55c6c876a0a126ab3a600563b5fbb07aca2d`).

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `b2f3c7390e9978475c9e6e295c228204496d0da3`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Report.md` | `8964380f7eaa7ab97ef2c7fd09c0aeab812156db689173a05d0f7dde5d9815c8` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Summary.md` | `1461cf69f42c87e72c0e2151c4aaa7450acf7bb6cbba508faba309c072250036` |

The overview logs are updated on the branch of the record task only.

### Session S2: plan r2

State: CLOSED. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `dfba25843577880872158b1ff0a0dc4818e06d2a`.

- **Publication event:** first publication of this branch at `dfba258` as Draft [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) by one Owner authorization, now ended. Published 2026-12-25T02:44Z, read back 02:45:44Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S1.
- **Independent reviewer decision:** ChatGPT on r1: **CHANGES REQUIRED,** E-01 HIGH, E-02 MEDIUM, E-03 HIGH, E-04 MEDIUM; Q18-3 ACCEPT; MC-1 accepted in direction only. Planning only, nothing run; section 7 is outside the verdict.
- **Work:** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r2 at `d22a561b2d3618e627066181b715105b54b10db5`, SHA-256 `5e63660fecfb7bb8acf85f3a9155b52d638b3bb141b58f519d0b07e0a369a4b8`. What changed for each finding: its section 14.
- **Decisions:** none by the Owner. Routine agent decisions: the write lock comes before the first check; a security review of section 7 before building starts, not only before acceptance; a technical stop for sources that are not invented.
- **Checks:** new trial with invented rows, 108 of 108 expected results, once with migrations 001 to 008 and once with `009` of #43; with ten rules switched off in two groups, 23 and 16 cases failed. PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** Validator tests 27 of 27; documentation validator 2 messages, both old, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T18-01 to T18-20 as acceptance tests; the existing database test suite (no code changed); review of r2; security review.
- **Limits:** the sketch is not reviewed and lies only on the author's computer; hashes in section 11 of the plan.
- **Next action:** publication, if the Owner allows it; then part E of `2026-12-25_Core_Sprint_Successor_Review_Request.md` (branch of #50). Merge only after the Owner accepts U02-NB.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `f041be3e8b05de83b2363e3c09933b8050e6fec6`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S33_Report.md` | `960519fc3c2a2b65cd5a882ddc951979e9c5574d05063377af8394a5affa71e6` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S33_Summary.md` | `0a02034f2241994790b476e3a0494388a7b27574d23f910cc379c5b798608fd3` |

The review by ChatGPT is recorded on the same branch: `2026-12-25_Consolidated_Planning_Review.md`, commit `22378e34ae00dd19f54c8679104e78a8177349f9`. The overview logs are updated on the branch of the record task only.

### Session S3: plan r3

State: CLOSED. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `7309f9a7fee02ac9c5632046a31af68e8df6d2c9`.

- **Publication event:** [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) moved from `dfba258` to `7309f9a` by one Owner authorization, now ended. Published 2026-12-25T03:17Z, read back 03:18:16Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S2.
- **Independent reviewer decision:** ChatGPT on r2 (`d22a561b2d3618e627066181b715105b54b10db5`): **CHANGES REQUIRED, only for E-R2-01** (HIGH). E-02, E-03 and E-04 closed; Q18-2a, Q18-2b, Q18-5 satisfied; MC-1 ACCEPT AS PLANNING, with a decision of the Owner of its own. Planning only, nothing run.
- **Human Owner decision, in DPT-PLAN-015:** U02-NB, policy r4, accepted on 2026-12-25; in force with the merge of #50.
- **Work:** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r3 at `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`: a signed evidence sheet ties each identity decision to its record, dataset revision, source file and claim reviews. What changed: its section 14. The request for one confirmation: [[DPT-PLAN-018_r3_Delta_Request]], `d3b113463caa541e3b5e1e3c53a52c9906fe6a89`.
- **Decisions:** none by the Owner on this plan. Routine agent decision: a companion record instead of a new version of the accepted U02 form.
- **Checks:** new trial with invented rows, 141 of 141 expected results, once with migrations 001 to 008 and once with `009` of #43; each of the nine new rules switched off alone, and its own cases failed each time. PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** In the first run one case was refused with another reason than planned; the order of two checks was corrected and everything repeated. Validator tests 27 of 27; documentation validator 2/1 messages, all old, not a clean result; `git diff --check` clean.
- **Not run:** T18-01 to T18-21 as acceptance tests; the existing database test suite (no code changed); review of r3; security review.
- **Limits:** the sketch is not reviewed and lies only on the author's computer; hashes in section 11 of the plan.
- **Next action:** publication, if the Owner allows it; then the confirmation; then P18-1 and P18-2; the one receipt; merge after #50.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-011, branch `plan/p30-u03-acceptance-stages` (Draft [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59)). Commit `19e67e9d0ea1666489130976f86e0066d074d057`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S3_Report.md` | `628849a3b9b6c42e09fbfbc2f7f37bb5966cfa29e0ee5241d1f3ee8771a95d0f` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S3_Summary.md` | `08e231dcc32ee49f1082dcc5e95d3b34fe1b89b6577b71aef6db15dc8e13181c` |

The review by ChatGPT is recorded on the same branch: `2026-12-25_U03_U04_Second_Planning_Review.md`, commit `857661bd531356dce59d559dcc3cfa47d1c92d80`. The dated log row is on the branch of the record task only.

### Session S4: final planning review, Owner decisions prepared

State: CLOSED. The planning task is complete; the merge of #60 is the Owner's. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `5c7e5b472a6d82c3bc0e9dfe3cc33621088d2cdf`.

- **Publication event:** [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) moved from `7309f9a` to `5c7e5b4` by one Owner authorization ("Publish all three"), now ended. Pushed from 2026-12-25T04:24:21Z, read back 04:24:55Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S3.
- **Independent reviewer decision:** ChatGPT on r3 (`e9c1f721bc3b83c8aebe5cd16364c476a601d91c`): **ACCEPT AS PLANNING.** E-R2-01 CLOSED, Q18-1 SATISFIED, no new finding. Nothing run, no security approval. [[2026-12-25_Storage_Plan_r3_Final_Planning_Review]].
- **Human Owner decisions:** P18-1 and P18-2, given after the review and recorded at the end of this session. The review itself is not one.
- **State of [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50), read 2026-12-25T05:33:12Z:** open, not merged. So policy r4 is not in force, and this plan is not ready to merge.

**The two decisions of the Owner.** They are separate. A yes to the first is no yes to the second.

| | P18-1, the plan | P18-2, MC-1 |
|---|---|---|
| Question | Is r3 the planning contract for storing a perfume name and its brand? | May the code be built with invented rows on a throw-away database before the first real perfume has passed U01 and U02? |
| Sentence that would be enough | "I accept the storage plan DPT-PLAN-018, revision 3 at commit `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, as planning." | "I accept MC-1, section 8 of the same text, as a limited exception for U04-NB to the dependency map and to the requirements for U04 in the register." |
| Yes means | The input, the refusals, the evidence sheet, the undo and the tests are fixed for the building task. In force with the Owner's merge of #60 | Building needs only the middle column of the table in section 8 |
| Yes does not mean | A permission to build, a right to store or to show, an approval of the write role | A real row, a shorter list for real use, a change for U04-MN, U05, U08 or U10 |
| No means | The plan is changed or stopped | The strict reading stays: building waits for accepted real records and for U03 as a whole |
| Recommendation of the author | Yes | Yes. No check is dropped, it only comes at the first real row instead of before the code |

**The next building task, and what is missing for it.** IMP-DB-02 (proposed ID, sections 9 and 10 of the plan): one migration, one command, tests with invented rows. **Not eligible.** With MC-1 it needs:

| No. | Prerequisite | State | Who |
|---|---|---|---|
| 1 | #50 on `main` | Open | Owner |
| 2 | P18-1, P18-2, the one receipt, #60 on `main` | P18-1 and P18-2 **accepted;** receipt and merge open, after 1 | Owner; receipt: agent |
| 3 | #59 on `main` (S1-P accepted on 2026-12-25) | Open, after 1 | Owner; closeout: agent |
| 4 | U03 accepted for development: E1 to E10 of the evidence inventory on the branch of #43 | **No reviewer named (S1-R)** | Technical reviewer, Owner |
| 5 | U01 contract r14: planning review, security review, BatchA with DATA-01 and DATA-04, a named person for the claims | The hand-over of two private files (U2-H) is not allowed yet | Owner, reviewers |
| 6 | Security review of section 7 | **No reviewer named (S1-R)** | Technical reviewer |
| 7 | An exact task from the Owner | After 1 to 6 | Owner |

**The smallest bounded task that moves this** is no code of the author: a technical reviewer reads and repeats E2 and E3 (the correction for B-2, the rule M6-PX in T11). Versions, limits and answer form are in `2026-12-25_IMP-APP-01_S18_Technical_Evidence_Inventory.md`, commit `a8b1be89918ee5997ee5561a2fdb27799c0971d5`. These two do not wait for #50 or #59. The full run E1 and the others follow in a second visit, after the merge of #59 and the answer to section 3 of the inventory, so that all runs are on one final commit.

- **Decisions:** routine agent decisions: the plan text is not edited, so that the merged bytes are the reviewed bytes; the receipt is not written now, because it is written once and #50 is not on `main`; P18-1 and P18-2 go into the same register revision as S1-P, on the branch of #59, so that this branch does not change the register and stays without a conflict.
- **Not run:** T18-01 to T18-21 as acceptance tests; the database tests (no code changed); security review.
- **Next action:** the merge of #50; then take in `main`, receipt, report and summary shared with session AS-S4 of DPT-PLAN-011; publication; the Owner's merge.

**Human Owner decisions P18-1 and P18-2: both ACCEPTED, 2026-12-25.**

| Item | P18-1, the plan | P18-2, MC-1 |
|---|---|---|
| Question put to the Owner | "Which of the two decisions on the storage plan (PR 60, revision 3) do you accept?" Both were explained separately in the same message | The same |
| Owner's answer, exact words | "Accept P18-1 and P18-2" | "Accept P18-1 and P18-2" |
| Exact version | r3 at `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`. Calculated again after the answer: unchanged | The same text, section 8 |
| What is accepted | The planning contract for storing a perfume name and its brand | **A limited exception,** for U04-NB only, to the merged dependency map and to the requirements for U04 in the accepted register. It is not a reading of them |
| In force | With the Owner's merge of #60 | When #60 and the register revision with this decision are both on `main`, and before building starts |
| Channel and time | Agent chat, before 2026-12-25T05:51:55Z; exact time not recorded. A chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed | The same |

**Not accepted by them:** the start of building (an exact task of the Owner, U03 stage D, the U01 contract with DATA-01 and DATA-04, and the security review of section 7 come first); the write role; any claim, identity, right to store or to show; a real row; any change for U04-MN, U05, U08 or U10; the merge of #60. [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) was still open at 05:51:55Z.

**Second part, after the merge of #50 (2026-12-25T07:00:02Z, `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f`)**

This replaces the two readings of #50 as open in this session, and row 1 of the table of prerequisites: **#50 is on `main`, policy r4 is in force.** Rows 2 and 3 now wait for publication and the Owner's merges only. Rows 4 to 7 are unchanged and open, so **IMP-DB-02 is still not eligible.**

- **Work:** `main` taken in at `0a5bcd5519ce7050a3589c954bac0f79f8ca0fbd`, no conflict.
- **Register:** P18-1 and P18-2 are in [[Post_PR30_Owner_Decision_Register]], section 21.4, revision 11, on the branch of #59. **On this branch the register still has revision 10.** Therefore #59 is merged first; MC-1 is in force when both are on `main`.
- **Checks:** validator tests 27 of 27; documentation validator 2/1 messages, both known, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits; plan r3 unchanged, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`. No conflict with `main` plus #59.
- **Not run:** T18-01 to T18-21, the database tests, any security review.
- **Receipt:** the one receipt of this task is written in the last commit of this branch, [[2026-12-25_141103_DPT-PLAN-018_Storage_Contract_Planning]].
- **Next action:** publication and Ready for Review, if the Owner allows it; the Owner's merge after #59.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-011, branch `plan/p30-u03-acceptance-stages` ([#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59)). Commit `a717d9b0b842d94e6b3bd4efb3631aa5bd18ee24`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S4_Report.md` | `920a9c9ced843b084eba6aa6156a1dc57165073a747e9130c0e731f23066777e` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-011/2026-12-25_DPT-PLAN-011_AS-S4_Summary.md` | `987411f54fab8d795870891f6fae08ea43a772c75afde38d58d6aa943d2f84cc` |

The dated log row is on the branch of the record task only.

## Publication and merge event of #60 (2026-12-25)

Written in DPT-PLAN-015 on `docs/dpt-plan-015-post-merge-records`, because the branches of #59 and #60 are finished. Records only.

| Item | Value |
|---|---|
| Publication | "Publish all four" (Human Owner), ended. `5c7e5b4` to `dc8ef2e6700531f1b5384d411702abdd4afa6bc5` and Ready for Review, pushed without force 2026-12-25T07:15:37Z, read back 07:16:05Z. This replaces "LOCAL_ONLY" for S4 |
| Merge | Human Owner, 2026-12-25T07:22:43Z, `508fb9faa42fa40b7f7c298f759bf12926da48a1`; parents `8dfd18760656e1fdb019cc21c116e88f7a5e8e97` (#59) and `dc8ef2e6700531f1b5384d411702abdd4afa6bc5`. Read on GitHub 07:22:58Z |
| Content | The tree of the merge commit, `1a0c2a6d6b2df400120ce21520c31231f87a62f9`, is the one calculated from the two parents. Documents only |
| **In force** | **P18-1:** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r3, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`, as the planning contract. **P18-2:** MC-1, because #60 and register revision 11 are both on `main` |
| **Not in force** | Building, the write role, a right to store or to show, a real row; everything for U04-MN |
| Receipt | [[2026-12-25_141103_DPT-PLAN-018_Storage_Contract_Planning]], SHA-256 `60e81ef4dcc09303e9b6c7610f0fd4ae89afbbf55683dd2440c5e1d9eb51f9a4`; unchanged. No second receipt |
| Reports | The shared report and summary (AS-S4) are ON MAIN now |

**IMP-DB-02 is still not eligible.** Of the prerequisites in session S4, rows 1 to 3 are done with this merge. Rows 4 to 7 are open: U03 stage D, the U01 contract with DATA-01 and DATA-04, the security review of section 7, and an exact task of the Owner.

### Session S5: what building still needs

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `1bdaed9919f83a98869cb886c04cad880b224c0b`, work at `91ffafea5873b353f673605dbf0a2700a0fceea2`. LOCAL_ONLY, no PR.

- **Result:** IMP-DB-02 is not eligible. The full list of prerequisites is in [[2026-12-25_DPT-PLAN-018_S5_Report]].
- **Finding:** DATA-01 and DATA-04 may be answered only after the security review of U01, Q-F and the approval of its contract. MC-1 does not change that, so building waits for this review too.
- **New:** [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]] for row 7. It is written by the author and closes nothing. It shows what the membership in `dpt_curator` does today beyond the mark that section 7 describes. The plan is unchanged.
- **Checks:** validator tests 27 of 27; documentation validator 49/48 messages, none from new text, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T18-01 to T18-21, any database or website test, any security review.
- **Next action:** the Owner names a technical reviewer (S1-R) and a security reviewer for U01 (U1).

| Record | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-25_DPT-PLAN-018_S5_Report]] | S5 | `c5abd3b3d304c36edfef54c0b35d37d90f69de4a1047078249e64aa845e256b4` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-018_S5_Summary]] | S5 | `112033d5c229cc20484400c48262123713d51d93cf2320bc76396876706f6661` | PUBLIC_SAFE |
