---
id: IMP-WEB-05
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-26
planning_pr: 55
tags: [doomparfum, implementation, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: pages without mock data (U07-A)

## Current Task

- **State:** ACCEPTANCE PENDING, 2026-12-26, after session S9. Code complete and unchanged since `b51a976`. Source review: ACCEPT WITH FINDINGS. The three Owner decisions are made. U7A-14 is complete: the Owner approved the pages for Draft V1. Open: the listening test, the second look of the reviewer. No receipt yet.
- Draft PR [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56), published at `e95dead51c09314f2ad831897d4b3ba6864b06bd` (S8, 2026-12-26), no conflict; it holds `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. S9 is LOCAL_ONLY.
- Type: IMPLEMENTATION, class B (§3.6). Agent: Claude Code (author). Not an independent acceptance.
- ID check: no `IMP-WEB-05` branch, PR or task note existed in any ref.
- Branch `feat/imp-web-05-pages-without-mock-data`, worktree `.local/worktrees/imp-web-05-pages-without-mock-data`. Published up to `e95dead`; later commits are local.
- Starting SHA `c90600ff07617132afad9e1c05c135057b57896c` (merge of #55 by the Owner, 2026-12-24, equal to remote `main`). Starting `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338`.
- Approved plan: [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]] r3, SHA-256 `5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75` (checked on `main`). Start: [[DPT-PLAN-016_Implementation_Entry_Point]].
- Production mutation allowed: NO.

## Goal / Why

A local preview of the website without invented and without real perfumes, in English and Thai, beside the accepted V1.2 demo.

## In Scope

`web/` within section 11 of the plan; U7A-01 to U7A-14; WEB-01; the two missing tests of V1.2; this task's records.

## Out of Scope / Do-not-touch

Real data, a live or public build, sign-in, new design or texts, dependencies, `database/`, the V1.2 demo, evidence and receipt, PR #54 and its worktree.

## Acceptance Criteria

U7A-01 to U7A-14 of the plan. **10 passed** in the author's tests, supported by the source review. **U7A-13 is met with equal evidence,** accepted by the Owner on 2026-12-24 (F-01); the accepted demo itself was not stopped, and the reviewer still confirms it. U7A-09 (condition 5) and U7A-11 (S-1 to S-8) need a person with a screen reader; **U7A-14 is complete,** confirmed in writing by the Owner on 2026-12-24. Evidence: [[2026-12-24_IMP-WEB-05_S1_Report]], corrected by [[2026-12-24_IMP-WEB-05_S2_Report]]. What is left: [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]]. Unchanged by S6: a machine check is not a listening result ([[2026-12-25_IMP-WEB-05_S6_Report]]). All 14 in one table: the checklist, section "Result".

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Build and test the whole approved sequence | CLOSED | PARTIAL | `b51a976b85f8cbb553318f5362ee8ef5b4064046` (code) | [[2026-12-24_IMP-WEB-05_S1_Report]] |
| S2 | Answer the source review, take in `main`, prepare the acceptance | CLOSED | PARTIAL | `d84223e74b38b854513c115f2f0b60c409ab02c9` (merge) | [[2026-12-24_IMP-WEB-05_S2_Report]] |
| S3 | Second publication, Owner decisions, sheets for the checks by people | CLOSED | PARTIAL | `fd7423578aa7b5c5f0f52ac1befb25940e84f667` (published) | [[2026-12-24_IMP-WEB-05_S3_Report]] |
| S4 | The Owner's observations, Version 2 deferral, listening test prepared | CLOSED | PARTIAL | the commit with the S4 report | [[2026-12-24_IMP-WEB-05_S4_Report]] |
| S5 | U7A-14 closed by the Owner's written confirmation | CLOSED | PARTIAL | `509a8e19a14a36d5517e68ca3e89649ee7e06f39` | [[2026-12-24_IMP-WEB-05_S5_Report]] |
| S6 | Support work for the listening test taken in; other frontend work checked | CLOSED | PARTIAL | `24c88c73325c435abdfc43d0d75651e0b7ff645a` | [[2026-12-25_IMP-WEB-05_S6_Report]] |
| S7 | New `main` taken in, three builds tested, other frontend work checked again | CLOSED | PARTIAL | `d389b19b34dbb3ea428d47b5addb50b9af590643` (merge) | [[2026-12-25_IMP-WEB-05_S7_Report]] |
| S8 | Frontend sprint: `main` taken in, one listening packet, points for the live pages, task map | CLOSED | PARTIAL | `5780f9a55d9bdb0065f09314117d647c8075f030` (merge), `e95dead51c09314f2ad831897d4b3ba6864b06bd` (published) | [[2026-12-26_IMP-WEB-05_S8_Report]] |
| S9 | S8 published; second look and new chat prepared; five more points for the live pages | CLOSED | PARTIAL | the commit with the S9 report | [[2026-12-26_IMP-WEB-05_S9_Report]] |

### Session S1: the whole approved sequence

- **Work:** steps 0 to 7 of section 11 of the plan, and the records of step 8. Commits `3c5325a`, `dda918b`, `7835aff`, `b51a976`.
- **Changed:** `web/` as listed in the plan; these records. No dependency, header, method, form check, session or approved text.
- **Decisions:** routine only. One V1.2 test, T4 in `web/e2e/locale.spec.ts`, was changed for C16-04; the reviewer checks the reason.
- **Tests:** 223 unit tests in each build; V1.2 suite 336 of 336 and preview suite 92 of 92 in Chrome and in Edge; `live` 14 of 14; search in both directions passed.
- **Not run:** S-1 to S-8, the Owner's look, functional review, stopping the accepted demo on purpose, Firefox, Safari, a real phone, a second screen reader.
- **Security and privacy:** no real data, service, account or credential. The preview answers only on `127.0.0.1`. No security review was done.
- **Known limits:** P16-DN01; the demo was down twice and was started again unchanged (report).

- **Records:** commit `0f7e60a1eedb7fa0da49f665b07cf13e45fd5bcc`. Documentation validator, run after the report was written: 46 messages (`IMP-P1-01`) and 45 (`IMP-P1-02`), **not a clean result.** None comes from a line of this branch: 30 and 29 are the known ones, and 16 are old links in the index and the status, which this branch also changes. `git diff --check` clean, privacy scan 0 hits.
- **Trial merge with `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4`** in a throw-away copy: conflicts only at the end of `Agent_Run_Log.md` and `Change_Log.md`; both entries are kept. `web/` is identical afterwards.

### Session S2: review answered, acceptance prepared

- **Work:** review report stored unchanged; `main` `b424475` taken in, both logs keep all entries; one checklist for all checks by people; packet for the next publication.
- **Findings:** F-01 and F-02 OPEN, F-03 recorded. Closed by the reviewer or the Owner only.
- **Corrected:** S1 counted U7A-13 as passed. It is PARTIAL.
- **Changed:** records only. `web/` is the reviewed tree `dc41e49dced67d5789fb29ef44789946cad311ad`; receipts are equal to `main`.
- **Decisions:** routine only. Three Owner decisions are open: phone size, P16-DN01, evidence for U7A-13.
- **Not run:** S-1 to S-8, the Owner's look, stopping the accepted demo, the test suites (same code as in S1), any security review.

### Session S3: Owner decisions, sheets for the checks by people

- **Work:** #56 published at `fd74235` with the corrected text and read back; the permission has ended. Three Owner decisions recorded. One-page listening sheet; page for the Owner's look.
- **F-01:** answered by the Owner under workflow §3.4, first point: same intent, plan text unchanged, reason recorded here. The reviewer still confirms it. **F-02:** OPEN. **P16-DN01:** decided, text stays.
- **Changed:** records only; `web/` is the reviewed tree. **Not run:** S-1 to S-8, the Owner's look, the test suites (same code).
- **Thai part:** needs a Thai voice and the Owner's permission to add it. Nothing was installed.

### Session S4: the Owner's observations, Version 2 deferral

- **Work:** the Owner's observations recorded as given; design and language refinement put into [[Backlog]] as DEFERRED; listening sheet completed; test copy for S-8 started on port 3101.
- **U7A-14:** PARTIAL. Desktop and mobile layout are confirmed; pages, languages, port 3100 and 375 px are not named.
- **Changed:** records only; `web/` is the reviewed tree. **Not run:** S-1 to S-8, the test suites (same code).

### Session S5: U7A-14 complete

- **Work:** the Owner's written confirmation recorded word for word: four pages, both languages, desktop and 375 px on port 3100, layout approved for Draft V1. 12 of 14 criteria are met.
- **Changed:** records only; `web/` is the reviewed tree. **Not run:** S-1 to S-8 (no Thai voice installed, nobody has listened), a real phone, the test suites (same code).

### Session S6: support work taken in, other frontend work checked

- **Work:** the findings of the Claude Desktop session recorded once; the listening sheet completed with the names of the windows, simple keys, the installed Thai voice and the versions. The answer columns are empty.
- **Findings:** no functional defect. The machine check of the accessibility tree is support, not a result.
- **Other frontend work:** none may be built now; the next task is U07-B, BLOCKED. Reasons in the report.
- **Changed:** records only; `web/` is the reviewed tree. **Not run:** S-1 to S-8, the test suites (same code).

### Session S7: new `main` taken in, three builds tested

- **Work:** `main` `508fb9f` merged as `d389b19b34dbb3ea428d47b5addb50b9af590643`; six shared documents keep both sides. What the website expects from the read service is written down for the core workstream (report, section 6).
- **Code:** `web/src`, `web/public`, `web/scripts` and `web/e2e` are the reviewed ones. New below `web/` are only the 74 test files of IMP-READ-01.
- **Tests:** 233 of 233 unit tests, type check, lint and build in each of the three builds; search in the images passed in both directions. Browser tests not run again: the finished website is the same except for keys that each build makes new.
- **Documentation validator:** **not clean,** 57 (`IMP-P1-01`) and 56 (`IMP-P1-02`) messages on the merge and with these records, the same numbers as in S6; none from a line of this branch.
- **Other frontend work:** none may be built now, also with the new contracts. Next is U07-B, BLOCKED.
- **Not run:** S-1 to S-8, browser tests, any security review.

### Session S8: frontend sprint

- **Work:** `main` `6816fd1` merged as `5780f9a55d9bdb0065f09314117d647c8075f030` without a conflict. The listening sheet is now one packet with instructions in English and Thai. All 14 criteria stand in one table. New: [[Frontend_Draft_V1_Task_Map]] and, for the core workstream, [[2026-12-26_U07-B_Frontend_Open_Points]].
- **"#56 not mergeable":** not reproducible. GitHub and a trial merge show no conflict; the PR is a Draft on purpose.
- **Listening:** no result exists anywhere. 12 of 14 criteria are met, as before.
- **Changed:** records only; `web/` is byte for byte the one of S7, so no suite was run again.
- **A08:** a correction for the unstable test is tested, not applied (report, section 5). OPEN, LOW.
- **Documentation validator:** **not clean,** 57 (`IMP-P1-01`) and 56 (`IMP-P1-02`) messages, the same list before and after these records; none names a file of this task.
- **Other frontend work:** none may be built now. Next is U07-B, BLOCKED.
- **Not run:** S-1 to S-8, unit tests, builds and browser suites (same code), any security review.

### Session S9: S8 published, second look prepared

- **Publication:** S8 is on GitHub at `e95dead`, with the Owner's permission, read back. The permission has ended. The records of S8 say LOCAL_ONLY because they were written before.
- **Listening:** no answer has arrived; 0 of 16 lines. A local page now leads through the test one step at a time.
- **Prepared:** [[2026-12-26_IMP-WEB-05_Second_Look_Request]] and [[2026-12-26_IMP-WEB-05_Chat_Continuity_Pack]].
- **Findings for U07-B:** FB-13 to FB-17, from reading #63 and #64 and two small trials outside the repository. None touches the preview or the mock.
- **Changed:** records only; `web/` is unchanged, so no suite was run again. **Documentation validator:** **not clean,** 57 and 56 messages, the same list before and after.
- **Not run:** S-1 to S-8, the second look, unit tests, builds and browser suites (same code), any security review.

## Handoff / Next Action

1. A person with a screen reader fills in [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]].
2. The reviewer has a short second look (Part C): [[2026-12-26_IMP-WEB-05_Second_Look_Request]].
3. Then the results are recorded, the one receipt is written, and the Owner decides about Ready for Review and the merge.
4. Each publication needs its own permission, with the name of the login.

## Reports

| File | Kind | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-24_IMP-WEB-05_S1_Report]] | Report, S1 | `6c3930cc03d0498d98a728a387bc6447c4cbca5edb876924b550f2d46f8258e1` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S1_Summary]] | Summary, S1 | `9b37f05036957b293fae7a26862928a072af2a80b59a13778c51b325ab00e79f` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Functional_Review_Handoff]] | For the reviewer, S1 | `3d1449a51b613875c57b06f9c578f24eaa1044170e3687e306166841f7fde613` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Checks_by_People]] | For the Owner and the person with a screen reader, S1 | `293869b5a1a8aeca04f0cbe684dcde2aeafa5808d3d6b295cefbc89da0e4ec65` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S2_Report]] | Report, S2 | `3f846d1c10da1267816af1f26044e47918b60a6034ae0ddd20cbad06bd63260f` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S2_Summary]] | Summary, S2 | `c2a55f1e4156dad2d87c1ebd74c59b0ce0bd5ebce629af499a2e494f15dff726` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Functional_Source_Review]] | Record of the review, S2 | `53d714f18790ae7320534f2a1c3644625a88f0ea0ea0932baf1210714d9829ba` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist; the hash changes when it is filled in, S2 | `bb83563927fa123e6e19846a42ddda64de68a233700c67f469f036d0fcce6d99` | PUBLIC_SAFE |
| `2026-12-24_IMP-WEB-05_Functional_Source_Review_Original.txt` | Review report, unchanged, S2 | `62bfc16902dd129c904c68b264d2887782ac8180bf328823d1b763e1ecf22553` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S3_Report]] | Report, S3 | `0e8fa5d430aba851f70eb0408ad95bff4811679ec83bd1ff1426fca222d5db1d` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S3_Summary]] | Summary, S3 | `905be616c07c5b5a6832ff7b074dc3999bc6a063a734f769b2f3711aa1e4fa20` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] | Open sheet; the hash changes when it is filled in, S3 | `9fd452c0095bf92eeb918a1927eaddf509feb504911be0a1b4f6f7710c21f009` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist with the decisions, replaces the version of S2, S3 | `abe4aaeaf88ef89acca46ee43557d4cc60efef7679853fe05002de912afadfb4` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S4_Report]] | Report, S4 | `a079fd768f8f78800b6646ddeb9fee98b6ceb47f29a48222cfc4d7cbd1d78bc2` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S4_Summary]] | Summary, S4 | `2413e54814c0404de7774a7caa0afc5617ef9ca9b6a4cf5667ad11ddfef68c41` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist with the Owner's observations, replaces the version of S3, S4 | `f092e123cb3df05d9da217fae9b3d8ce59b698b65c031148418fb396f125c7a5` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] | Open sheet with the Thai words, replaces the version of S3, S4 | `7fd0d23ee265000eeb20d96403c188a770a69ef71a21262e76fde1bf8cd42fd5` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S5_Report]] | Report, S5 | `98b275962e2616ab9284da01c1770f10eeb8289599c7d559f7d263fcb80637aa` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_S5_Summary]] | Summary, S5 | `8ea739be04c1a40d1f02f663a35fa3d1d2d0fcf731d03e704ab9b9f7fd6a1217` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist with U7A-14 closed, replaces the version of S4, S5 | `a2161de4f990f9bfaf305c517a3eada724a2f7335c8306bc5c54a4b8d4b26727` | PUBLIC_SAFE |
| [[2026-12-25_IMP-WEB-05_S6_Report]] | Report, S6 | `8fd8636c2e3baa4d1295fb51491212acb9c25b14f0bcae946ac59b61c84b48d2` | PUBLIC_SAFE |
| [[2026-12-25_IMP-WEB-05_S6_Summary]] | Summary, S6 | `1f9a343a4dbee9c5e0b1345f8df9e476e6fbf0389871ca36f15475b91a6936d9` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] | Open sheet with the voice, the keys and the window names, replaces the version of S4, S6 | `95a1c2a57ea002dc55ab745c404bd0c82fcac4a2a408133e9379bf2320317238` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist, state of 2026-12-25, replaces the version of S5, S6 | `bf28d6b2c3eed8429f5a0bff33546fb1c012e7492edc63c8ceff2dd3ca1d471e` | PUBLIC_SAFE |
| [[2026-12-25_IMP-WEB-05_S7_Report]] | Report, S7 | `f351848d20f71fbbdc83b6bdac087f52824ee31fa0f407d8297fb5497d52cf69` | PUBLIC_SAFE |
| [[2026-12-25_IMP-WEB-05_S7_Summary]] | Summary, S7 | `6056f141c6202371f6e879caa12c7f0c035ae59748dde38bc6ca87d649731e35` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist, check of the website code after the merge of `main`, replaces the version of S6, S7 | `251582e6fb45018eebbc7eb5ff2dd7ed75d6aa77e33b308dd3326c17cbc528a0` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_S8_Report]] | Report, S8 | `d225f82d7553682d69af10569b4c293122415e64a4fe613d990e8c5652fb5f6f` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_S8_Summary]] | Summary, S8 | `994c0d89edfc51ad68e7e480832694992b939b62aab3d7261ab55ee70aa61a83` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] | Open packet for the listener, both languages, one place for the answers, replaces the version of S6, S8 | `408d8ea9e2c7142c47e6d7f051ab1e6c95b51fdadfbb5ee9aca08ed981909e51` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist with all 14 criteria in one table, replaces the version of S7, S8 | `c7ff643c58193bae0b87169918bfa6b6dc2552fcf160263e1db1f4c33ed71f79` | PUBLIC_SAFE |
| [[2026-12-26_U07-B_Frontend_Open_Points]] | For the core workstream and the U07-B plan, S8 | `316f88f0154af2f297d34995aefdefaf5f8709163df182462425d5a2825cc4bb` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_S9_Report]] | Report, S9 | `023be5c5cf46cfee2d302712502c028062344895308b1df29f76f649f7f61d3d` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_S9_Summary]] | Summary, S9 | `c5c3df8e3f14544e4b6ae7e5b96c61a01fc93d5f23a49ccaa0179616ffc16648` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_Second_Look_Request]] | Request for the reviewer; the hash changes when the commit is filled in, S9 | `0bf7a8e0e3f5aedbad08ba2316074ea2e2e6bddeb5315639b9bbf3ee31ad1642` | PUBLIC_SAFE |
| [[2026-12-26_IMP-WEB-05_Chat_Continuity_Pack]] | For a new chat, S9 | `4ba138479248cb327a7f11b982b318fde9ce1ab02fea7afc1c3bd9c37a9b51ee` | PUBLIC_SAFE |
| [[2026-12-26_U07-B_Frontend_Open_Points]] | For the U07-B plan, with FB-13 to FB-17, replaces the version of S8, S9 | `759290fca5c12f2846c1dd7d04992aeafcfd6c4f0d4a52db623fcd641ee0bb60` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] | Open packet for the listener, with two notes more, replaces the version of S8, S9 | `047735a1a87ce519cbe4885843856bb2c37fb7e94ec1218c212a03ef152dfedf` | PUBLIC_SAFE |
| [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] | Open checklist, names the request, replaces the version of S8, S9 | `9fe523beb34c10e874adbcf8b9236bb562a54988cf8ef0921c60a36e8b59d66e` | PUBLIC_SAFE |
