---
id: IMP-WEB-03
project: DoomParfum By TK
type: implementation_task
status: merged
owner: human-owner
updated: 2026-12-23
requirements: [R01, R03, R04, R13, R14, R21]
planning_pr: 47
tags: [doomparfum, implementation, frontend, catalogue, mock-only]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03 — Mock Catalogue V1.2

## Current Task

- **State: MERGED** by the Human Owner on 2026-12-23 in #48, as a mock for one computer only. Record: "Post-merge" at the end. The next line is the state before the merge.
- **State:** S13 complete 2026-12-23. Code `1f54af8` unchanged. Second reading: ACCEPT WITH FINDINGS; its finding on V12-A11 is answered by a focused check. **Mock acceptance conditions met on the agent side; receipt written: [[2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2]]. Waiting for the Owner's publication authorization, review and merge.** Not approved for live or shared use.
- Type: IMPLEMENTATION, mock only. Agent: Claude Code. Intake class B.
- ID check: no `IMP-WEB-03` branch, PR or task note existed in any ref; the ID appeared only as the proposed name in the merged plan.
- Branch `feat/imp-web-03-mock-catalogue-v1-2`, worktree `.local/worktrees/imp-web-03-mock-catalogue-v1-2`.
- Starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1` (PR #47 merge, equal to remote `main`). Starting `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` (the accepted V1.1).
- Approved plan: [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]] (PR #47 MERGED 2026-12-22; planning checkpoint `56e17cb8cced2d1170215a835946201c5e8e3a14`, specification `7e6fa9b425f187a3469dc0d3739ce238f7d086f2`; both verified as ancestors of `main`).
- Implementation PR: Draft [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), head `3f1c704ed179a6ad5ecb385d618cf8afdd6991da`. Later commits are LOCAL_ONLY.
- Production mutation allowed: NO.

## Goal / Why

A demonstrable bilingual perfume catalogue on synthetic data, whose presentation layer is the one an authorized backend will later feed.

## In Scope

`web/` within DPT-PLAN-014, the local preview on the loopback interface, and this task's vault records.

## Out of Scope / Do-not-touch

Live mode, a service client, database, authentication, matching, media, real records, deployment, U01 to U13, PRs #8 and #43 to #46, existing receipts, other worktrees.

## Dependencies

PR #47 merged (verified). No U01 to U06 output is needed.

## Acceptance Criteria + Evidence Needed

V12-A01 to V12-A17 of the plan. Author evidence; not an independent acceptance.

| Criterion | Status | Evidence |
|---|---|---|
| V12-A01 | Met | `tests/read-contract.test.ts`: genuine results pass; 30 mutated results, duplicate keys, size, depth and foreign provenance fail |
| V12-A02 | Met | `scan:output` on the running image: no reference, name, contract or cursor text in the 21 client scripts |
| V12-A03 | Met | 48 records once each in all three orders (unit); all five pages in EN and TH (browser) |
| V12-A04 | Met | Malformed, foreign, altered and expired cursors and handles (unit); expired page and restart (browser) |
| V12-A05 | Met | All 49 record pages read in both languages: five states, five different texts |
| V12-A06 | Met | Layer order at 320, 768 and 1440 px; general notes outside the layers |
| V12-A07 | Met | A reader with only READ-1 capabilities pages and searches with no filters and no name order (unit, at state level) |
| V12-A08 | Met | Unoffered values, repeated values and undeclared keys (unit and browser) |
| V12-A09 | Met | 404 in the page's language for unknown, old-slug and malformed references |
| V12-A10 | Met | Dataset validator with 12 negative controls |
| V12-A11 | Met | Language switch keeps filters and order, drops the handle, works without scripting. The combination was checked in S13: [[2026-12-23_IMP-WEB-03_Second_Reading_and_Focused_Check]] |
| V12-A12 | Met | V1.1 suite rerun in Chrome and Edge with the changed tests listed in the S1 report |
| V12-A13 | Met (automated part) | axe on every new state; keyboard-only search, filter and paging. Screen reader and physical phone: NOT RUN |
| V12-A14 | Met | Only `form-action` differs in the policy; methods, `Allow`, `no-store` and noindex checked per route |
| V12-A15 | Met | JS at most 200 KiB and CLS at most 0.1 on five routes in both languages |
| V12-A16 | Met | The Owner reviewed all Thai text on 2026-12-22; no text is a draft and tests pin the wording ([[2026-12-22_IMP-WEB-03_Owner_Decisions]], [[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]]) |
| V12-A17 | Met | 23 refusal cases (unit); real requests, no echo, no search text in address, headers or container log (0 lines) |

## Task Map

CP0 baseline · CP1 contract and port · CP2 synthetic data and mock adapter · CP3 catalogue · CP4 detail · CP5 language and Owner batch · CP6 verification.

CP0 to CP6 done; the independent review is two readings by a non-author, nothing run by the reviewer. The unit and complete browser suites were repeated on the S4 candidate.

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Build, verify and demonstrate V1.2 | CLOSED | PARTIAL (Owner and independent review open) | code `fe046df4d8c8cefb518ca6aa8f8600796614dc1e`; the records commit is on top | [[2026-12-22_IMP-WEB-03_S1_Report]] |
| S2 | Publish the S1 checkpoint | CLOSED | Draft #48 | `e0e5c51` | Publication event below |
| S3 | Apply the Owner corrections | CLOSED | COMPLETE (independent review open) | code `9864eb69ae6e75017c502434f32dad4f2139b1a5`; records on top | [[2026-12-22_IMP-WEB-03_S3_Report]] |
| S4 | Apply the final Owner wording | CLOSED | COMPLETE (independent review open) | code `1f54af83276ca871594c402473c6a69fa2ff3080`; records on top | [[2026-12-22_IMP-WEB-03_S4_Report]] |
| S5 | Integrate `main`, verify the demo, prepare the review | CLOSED | COMPLETE (independent review open) | integration `da7df330e381c6906fc1a9a92fcac37ca8ce6a59`; code still `1f54af8`; records on top | [[2026-12-22_IMP-WEB-03_S5_Report]] |
| S6 | Review package; publication hold | CLOSED | COMPLETE (independent review open) | code still `1f54af8`; records on top | [[2026-12-22_IMP-WEB-03_S6_Report]] |
| S7 | Publication event; review handoff with screenshots | CLOSED | COMPLETE (independent review open) | code still `1f54af8`; records on top | [[2026-12-22_IMP-WEB-03_S7_Report]] |
| S8 | Publication event; review checklist | CLOSED | COMPLETE (independent review open) | code still `1f54af8`; records on top | [[2026-12-22_IMP-WEB-03_S8_Report]] |
| S9 | `main` integrated; review handoff updated | CLOSED | COMPLETE (independent review open) | code still `1f54af8`; records on top | Session S9 below |
| S10 | `main` with the repaired validator integrated; first complete check; external review package | CLOSED | COMPLETE (independent review open) | code still `1f54af8`; records on top | Session S10 below |
| S11 | External review recorded; acceptance decision prepared | CLOSED | COMPLETE (ACC48 and WEB-01 open) | code still `1f54af8`; records on top | Session S11 below |
| S12 | Owner decisions ACC48 and WEB-01 | CLOSED | COMPLETE | code still `1f54af8`; `3f1c704` | Session S12 below |
| S13 | Second reading recorded; focused check; receipt | CLOSED | COMPLETE (Owner merge open) | code still `1f54af8`; `f044691` and the receipt commit | Session S13 below |

### Session S1: build, verify and demonstrate V1.2

State: CLOSED. Agent: Claude Code (author). Started and ended 2026-12-22. Intake class B. Starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`. PR NOT CREATED.

- **Plan, scope, expected evidence, do-not-touch:** as in the sections above.
- **Work, files, defects, tests, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S1_Report]].
- **Decisions:** none by the Owner in this session. Interface choices C1 to C6 are proposed in [[2026-12-22_IMP-WEB-03_Owner_Review_Batch]].
- **Result:** PARTIAL.
- **Security and privacy:** one new accepted request type (the search form), as merged in D-V12-1. Search text stays in process memory. Specialized security verification is deferred, not performed.
- **Known limitations:** listed in the report.
- **Next action:** Owner answers the review batch; then independent review of the exact candidate; then publication, if authorized.

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-22_IMP-WEB-03_S1_Report]] | S1 | `17acfe2e72d1e76949b2f1551d21fc457a047e7f6edfd53b8e47ad657f4cb5d6` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S1_Summary]] | S1 | `4d12a2a216ca4855082a28285d23d9ef7278947cf986f82cee1f9a864ed65848` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Owner_Review_Batch]] | S1 | `d97badb2e55271e59c50e2b823e2f5f370c7b6baa19e86100647c04c7ef03c10` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S3_Report]] | S3 | `49f7f28d9061cce811d91e123aea321d35dce08694c1db35ff879ca0cca8f480` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S3_Summary]] | S3 | `9bfd7bc2724fe830807e2e85e9fcf55b71bd20cb1b67863792b3748e758c30bb` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Owner_Decisions]] | S3 | `f5f92c517a3c0c89ac188b0b382b396df1032cda9d69e0e4b54ef18d61645227` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S4_Report]] | S4 | `4a484b64b9c6c1cf0500836b04e22a8c09e9ea4f6dbde41efb6d91df4760aa87` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S4_Summary]] | S4 | `bf12c0144fb9038c16b589df9a5985ddc28494e3c64f576c8665482be8d2e595` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]] | S4 | `1796383dd9d6d12cfba19c324ae5751b436a460542a006c3c0516a5d3ede5fdf` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]] | S5 | `87277935ab7c2030b87b85c2ab8010a360b1d691b6faf7a01fe6a559711debd2` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S5_Report]] | S5 | `7e4a7924655e7654de8ae8e2e4bc054d8da99f8f1d9b2ca223f7c9abbf8607a5` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S5_Summary]] | S5 | `aa77a164c5ee58f76469a62612e5ae2e159041aad42204ee38d3c05575285f63` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Package]] | S6 | `4c695ec147ec52d5591581e6e1747e907fed7efdb82c99c44d90dcdb16b18273` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S6_Report]] | S6 | `daa5f27a2d2e18c1e7cd4944f3436578bd06b3e320ab55dd1d13e1ab0d7fe5f4` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S6_Summary]] | S6 | `9cc3c3af9e1cd161db55d556f5c6f91403d1173286c58659bca3002f0d955a77` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Review_Start]] | S7 | `881001d848015aa4defc46156ca526e7ab53cff7807c9f106d1cf5fc6ed0953d` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S7_Report]] | S7 | `8825a381d4e0f2fc04aee887b17ba6fc8f2b574ab2a0997ae17d57c1b8d5c43d` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S7_Summary]] | S7 | `2058b8979239cfbbb254aaa91139e2ccf658ad2479c67f3d3c104378c4d830b4` | PUBLIC_SAFE |
| [[IMP-WEB-03_S7_Screenshot_Index]] | S7 | `467bee4e52c41068d5e9c0a99bc75c5be0c1602a901ce363d89321024337cbb8` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Checklist]] | S8 | `92f66ab8f13c31830b80b61307aa644bfa31c3911ebae6cf5c9883c0870bcf9f` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S8_Report]] | S8 | `7cee7450956f7039341bac8f1981f3745c10789bc01aebc912e602c6dc01e6cd` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S8_Summary]] | S8 | `e2da2c47cb5636f6fd8b5228d41f3fd1a4ed0ffac8140b6b7063cbe9ef2459ba` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]], updated | S9 | `ec51e56574d49880dec025261b3da204844e63befc37996a208d9c3e76c8d9d0` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Checklist]], updated | S9 | `612219febd98321f372ae97d9b80d817b501d1c8da582bf458e7f6189cf3cea4` | PUBLIC_SAFE |
| [[2026-12-23_IMP-WEB-03_External_Functional_Review_Package]] | S10 | `f25a1667cce131c17675f3e8b1d161405ab28fb85574e2bd73a54e11cb8d7da7` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]], updated | S10 | `a03be6b00d6a1245362d7380f317532780af638ddb5b83a659f5c07416d031c5` | PUBLIC_SAFE |
| [[2026-12-23_IMP-WEB-03_Acceptance_Decision_and_Second_Reading]] | S11 | `69454e1d1c6e36e3200f7b334daf19b7852200b8fa5472578dc67583641675f4` | PUBLIC_SAFE |
| `2026-12-23_PR48_PR50_PR51_Bounded_External_Review_Original.txt` | received | `7beaeb35e4c9b1b475d91e419b1a5625e11b8f66e9a09155869d5e2bba7bdc0f` | PUBLIC_SAFE |
| [[2026-12-23_IMP-WEB-03_Second_Reading_and_Focused_Check]] | S13 | `1ee185e186ac9d6fb58b9aa488b4dc181bad0f011b179466b1bf8b74c7dc362a` | PUBLIC_SAFE |
| [[2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2]] | S13, receipt | `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80` | PUBLIC_SAFE |
| [[IMP-WEB-03_Local_Demo_Guide]] | S1 | living guide, no fixed hash | PUBLIC_SAFE |

## Latest Git Checkpoint / SHA

Code `1f54af83276ca871594c402473c6a69fa2ff3080`. Published in #48 at head `3f1c704ed179a6ad5ecb385d618cf8afdd6991da`. The S13 records are LOCAL_ONLY.

## Publication event (2026-12-22, S2)

Supersedes the `NOT_PUSHED` and `PR NOT CREATED` entries above for state only.

- The Owner authorized one publication of this exact checkpoint. The authorization is used and has expired.
- Published head `e0e5c515b4151b270285c1a09eabbe3917798e57`, Draft [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), base `main` `fd8404e`, MERGEABLE at creation. Remote head and Draft state verified after creation.
- Preflight: scope, `git diff --check`, scan of all newly exposed commits (0 secrets, 0 private paths), 33 inherited validator diagnostics, and migrations, receipts and test evidence identical to `main`.
- This entry is LOCAL_ONLY. It is a successor of the published head and must not be pushed without a new authorization.
- Next: Owner review batch (V12-A16), then independent review. Acceptance stays pending; no receipt.

### Session S3: Owner corrections

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `736a3f0b8bb3de6291f41a90e6a5acf97df7bb0e`.

- **Plan and scope:** the Owner's instruction of 2026-12-22, Workstream A; `web/` texts and tests, and these records.
- **Work, tests, failures, tools:** [[2026-12-22_IMP-WEB-03_S3_Report]].
- **Decisions:** [[2026-12-22_IMP-WEB-03_Owner_Decisions]].
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** independent review of `9864eb69ae6e75017c502434f32dad4f2139b1a5`. Publication needs a new authorization.

### Session S4: final wording

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `d95ee15efc06b59a69cd524f7b6c3753b0bacb10`.

- **Plan and scope:** the Owner's instruction of 2026-12-22, Workstream A; texts, review marks and tests in `web/`, and these records.
- **Work, tests, merge preparation, tools:** [[2026-12-22_IMP-WEB-03_S4_Report]].
- **Decisions:** [[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]].
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** independent review of `1f54af83276ca871594c402473c6a69fa2ff3080`. Publication needs a new authorization.

### Session S5: integration and review preparation

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `7b12fc916aec1b713c93691799fd3ec5125118c8`.

- **Plan and scope:** the Owner's consolidated instruction of 2026-12-22, IMP-WEB-03 part. Merge `main`, verify the demo, prepare the review. No change in `web/`.
- **Work, checks, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S5_Report]].
- **Decisions:** none.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner commissions the independent functional review with [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]]. Publication needs a new authorization.

### Session S6: review package and hold

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `5354713e78e14161b6f54d2aeb954d20f39e0c5c`.

- **Plan and scope:** the Owner's instruction of 2026-12-22, parts 2 (row 3) and 5. Records only.
- **Work, checks, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S6_Report]].
- **Decision:** the Owner put the publication of #48 on hold.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** Owner decision P1; then the functional review with [[2026-12-22_IMP-WEB-03_Functional_Review_Package]].

### Session S7: publication event and review handoff

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `c68b5b9ac07cbcd3fbe039183cbeb6e0664817da`.

- **Plan and scope:** the Owner's instruction of 2026-12-22, parts 2 and 8. Publication of one exact checkpoint, then records and screenshots.
- **Work, checks, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S7_Report]].
- **Decision:** P1, publish the history as it is. Used; the authorization has ended.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner names an independent functional reviewer, who starts with [[2026-12-22_IMP-WEB-03_Review_Start]].

### Session S8: publication event and review checklist

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `96d020003d21e3aa0db12785fe116665f2c0b180`.

- **Plan and scope:** the Owner's instruction of 2026-12-22 (review readiness and first live record), parts 2 and 6. Records only.
- **Work, checks, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S8_Report]].
- **Checks on the records:** `git diff --check` clean; documentation validator with the 44 images left out: 33 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Decision:** the Owner authorized one push of `96d0200`. Used; the authorization has ended.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner names an independent functional reviewer, who works through [[2026-12-22_IMP-WEB-03_Functional_Review_Checklist]].

### Session S9: `main` integrated, review handoff updated

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `2facfd24070cb8a3bc81431170f5011367e22e29`. This entry is the full record; there is no separate report.

- **Publication event:** #48 moved from `96d0200` to `2facfd2` by one Owner authorization, now ended. This supersedes "LOCAL_ONLY" for S8.
- **Plan and scope:** the Owner's instruction of 2026-12-22 (post-PR #46 integration). Records only.
- **Work:** `main` `101df04687d638f8abab24cc23f67588a4722703` merged at `f10916f01fec86a3374e8ceb678d32fa1b5c8614`; two logs needed a manual merge, and all entries of both sides are kept. The review handoff names the current checkpoint and a check that also works for later heads. The checklist points to it. For both files the S9 hashes replace the earlier ones.
- **Observation:** list cards are announced with the picture text before the name, 10 of 10 in both languages. Recorded in the handoff for the reviewer; the website is not changed.
- **Code:** `web/` tree still `2eb8ece744bb2575c8c3457dee821047e7844338`.
- **Checks on the records:** `git diff --check` clean; documentation validator with the 44 images left out: 33 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Not run:** screen reader, unit and browser suites (code unchanged), independent review. **Tools:** Git, Python, Playwright with Chrome (reading only).
- **Findings on GitHub:** #48 has no review and no comment on 2026-12-22. The findings handled here came with the Owner's instruction.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner names an independent functional reviewer, who starts with [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]].

### Session S10: complete validator run, external review package

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `b43d8bef8e765200599fa72bda2483d755f42cef`. This entry is the full record; there is no separate report.

- **Publication event:** #48 moved from `2facfd2` to `b43d8be` by one Owner authorization, now ended. This supersedes "LOCAL_ONLY" for S9.
- **Plan and scope:** the Owner's instruction of 2026-12-23 (post-PR #53 catalogue sprint), parts 3 and 4. Records only.
- **Work:** `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4` (PR #53 MERGED) merged at `9293215d686b6a7e103a3bf69677ef6a0c6899b3`. Backlog and two logs had additions on both sides; all lines of both sides are kept.
- **First complete validator run on this branch:** nothing left out, 44 of 44 screenshots searched.

| Mode | Messages | Inherited from `main` | Expected | New |
|---|---:|---:|---:|---:|
| `IMP-P1-01` (default) | 33 | 33 | 0 | **0** |
| `IMP-P1-02` | 32 | 31 | 1, `Stale test source evidence: database/validate_docs.py` | **0** |

- This replaces the earlier runs "with the 44 images left out". **It is not a clean result,** and the limits F1 to F3 of the tool stay ([[IMP-OPS-01_Validator_Attachments]]).
- **Code and texts:** `web/` tree still `2eb8ece744bb2575c8c3457dee821047e7844338`, so the approved English and Thai texts are unchanged.
- **Demo:** the container had stopped with Docker Desktop. Started again without a rebuild; image `sha256:ba6c6701a90d52b75db49beb4b95f0278b1a34b37cae6eef2e99332f0849c1b3`, healthy. 13 addresses in both languages gave the expected status and language.
- **Review package:** one file for a reviewer without access to this computer.
- **Checks on the records:** `git diff --check` clean; validator numbers as in the table after the records were added; 0 secret candidates; privacy scan of the added lines 0 hits.
- **Not run:** unit and browser suites (code unchanged), screen reader, independent review. **Tools:** Git, Python, Docker, curl.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner names the functional reviewer.

### Session S11: external review recorded, acceptance decision prepared

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `1a33491974f0821e9656aa677b57fcd287aeaa59`. This entry is the full record; there is no separate report.

- **Publication event:** #48 moved from `b43d8be` to `1a33491` by one Owner authorization, now ended. This supersedes "LOCAL_ONLY" for S10.
- **Plan and scope:** the Owner's instruction of 2026-12-23 (review remediation and acceptance closeout), part B. Records only; `web/` is unchanged.
- **Review received:** ChatGPT, 2026-12-23, through the Owner: **ACCEPT WITH FINDINGS**, level 1, reading of 18 source files and 4 screenshots at `1f54af8`. No test, browser or build was run by the reviewer; 11 criteria NOT CONFIRMED, 6 NOT CHECKED. Not a security review and not a fresh, isolated session ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]).
- **Compared with DPT-PLAN-014:** the plan asks for an independent review of the exact code and sets no depth. The workflow also asks that the review looks at the meaning of the tests; this has not happened. Five files for paging, search form and page memory are not in the reviewer's list.
- **WEB-01, LOW:** confirmed by the author in `catalogue-entry.tsx` and `image-placeholder.tsx`. Recommendation: defer to U07. Open Owner decision.
- **ACC48:** open Owner decision. Recommendation: one short second reading first; the message is ready.
- **Checks on the records:** validator 33 messages, all on text that `main` already has, and 32 in the second mode, one of them expected; none new; 0 secret candidates; privacy scan 0 hits. Not a clean result. `git diff --check` reports one line with a trailing space inside the stored review; it is part of the original bytes and stays.
- **Not run:** unit and browser suites (code unchanged), screen reader. **Tools:** Git, Python.
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** the Owner answers ACC48 and WEB-01. No receipt before that.

### Session S12: Owner decisions ACC48 and WEB-01

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `a5a950f5f5af704d8dff345e27c5436b0609142b`. This entry is the full record.

- **Publication event:** #48 moved from `1a33491` to `a5a950f` by one Owner authorization, now ended. Read back at 2026-12-23T06:56:08Z: Draft, not merged, no conflict. This supersedes "LOCAL_ONLY" for S11. The published description was prepared before the decisions below.
- **ACC48: option B.** A focused second reading of six files and three test files comes first. Message, links and hashes: [[2026-12-23_IMP-WEB-03_Acceptance_Decision_and_Second_Reading]], section 4, and the page `DPT-PLAN-015_Review_Handoff_Set.md` on the branch of #50.
- **WEB-01: deferred to U07.** The finding stays OPEN (LOW). Its five conditions stand in `DPT-PLAN-015_U04_U07_Task_Proposals.md` on the branch of #50.
- **Unchanged:** `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338`, all approved English and Thai texts of V1.2. The live texts approved on the same day (TXT-1) do not touch V1.2.
- **Checks on the records:** validator 33 and 32 messages, none new, not a clean result; `git diff --check` clean; privacy scan 0 hits. No test was repeated, because no code changed.
- **Not done:** the second reading, the specialized security check (needed before live or shared use), the receipt. LOCAL_ONLY.
- **Next action:** the Owner sends the message to a non-author reader.

### Session S13: second reading, focused check, receipt

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `3f1c704ed179a6ad5ecb385d618cf8afdd6991da`. This entry is the full record.

- **Publication event:** #48 moved from `a5a950f` to `3f1c704` by one Owner authorization, now ended. Read back at 2026-12-23T07:22:16Z: Draft, not merged, no conflict. This supersedes "LOCAL_ONLY" for S12.
- **Plan and scope:** the Owner's instruction of 2026-12-23 (multi-workstream continuation), workstream A. `web/` is unchanged.
- **Second reading (ACC48 B):** ChatGPT, through the Owner: ACCEPT WITH FINDINGS, reading only. One finding on V12-A11.
- **Answer to the finding:** correct; the existing tests did not cover the combination in one piece. Focused check: 40 of 40 in Chrome and in Edge. Details, limits and evidence: [[2026-12-23_IMP-WEB-03_Second_Reading_and_Focused_Check]].
- **Exact code again:** clean image build of `1f54af8` with 215 of 215 unit tests; image removed afterwards. Demo container started again without a rebuild and left running.
- **Decision on readiness:** the conditions of DPT-PLAN-014 for the mock are met on the agent side; one receipt written: [[2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2]]. WEB-01 stays OPEN (LOW) for U07.
- **Checks on the records:** validator 33 and 32 messages, none new, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** complete browser suites (code unchanged since S4), screen reader, real phone, Firefox, Safari, specialized security check. **Tools:** Git, Python, Docker, Playwright with Chrome and Edge.
- **Next action:** Owner publication authorization, then the Owner's review and merge of #48. LOCAL_ONLY.

### Post-merge record (2026-12-23, written in DPT-PLAN-015 S17)

| Item | Value |
|---|---|
| Merge | [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), by the Human Owner (`kraveerachat`), 2026-12-23T08:07:05Z |
| Merge commit, new `main` | `540d0499e17b41a450bb8adbd681530f603c2f3a`, a merge commit with the parents `12f829a4e07907031d65060aceaef2b9aa1fa5a4` and `8b001e6a82c605bc3b3ea055330c6469482bb099` |
| Code | `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338`: equal at `1f54af83276ca871594c402473c6a69fa2ff3080`, at the merged head and on `main` |
| Receipt on `main` | SHA-256 `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80`, unchanged |

- **The merge accepts the mock only:** invented data, one computer. **Not accepted:** live or shared use, security, independent runtime tests.
- **Moves to U07:** WEB-01 (OPEN, LOW), the two missing tests, and the 404 for live records.
- This supersedes "Draft", "LOCAL_ONLY" and "Owner merge open" above. No code was changed or tested again after the merge, because the code is identical.
