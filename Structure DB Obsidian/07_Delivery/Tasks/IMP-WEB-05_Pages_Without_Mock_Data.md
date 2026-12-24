---
id: IMP-WEB-05
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-24
planning_pr: 55
tags: [doomparfum, implementation, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: pages without mock data (U07-A)

## Current Task

- **State:** ACCEPTANCE PENDING, 2026-12-24, after session S2. Code complete and unchanged since `b51a976`. Source review: ACCEPT WITH FINDINGS. Checks by people and three Owner decisions open. No receipt yet.
- Draft PR [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56), published at `ed13eeb495f654b52ef626256d70a7fb55fc9040`. S2 is LOCAL_ONLY.
- Type: IMPLEMENTATION, class B (§3.6). Agent: Claude Code (author). Not an independent acceptance.
- ID check: no `IMP-WEB-05` branch, PR or task note existed in any ref.
- Branch `feat/imp-web-05-pages-without-mock-data`, worktree `.local/worktrees/imp-web-05-pages-without-mock-data`. LOCAL_ONLY.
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

U7A-01 to U7A-14 of the plan. **10 passed** in the author's tests, supported by the source review. **U7A-13 is PARTIAL** (F-01, Owner decision). U7A-09 (condition 5) and U7A-11 (S-1 to S-8) need a person with a screen reader; U7A-14 needs the Owner. Evidence: [[2026-12-24_IMP-WEB-05_S1_Report]], corrected by [[2026-12-24_IMP-WEB-05_S2_Report]]. What is left: [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]].

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Build and test the whole approved sequence | CLOSED | PARTIAL | `b51a976b85f8cbb553318f5362ee8ef5b4064046` (code) | [[2026-12-24_IMP-WEB-05_S1_Report]] |
| S2 | Answer the source review, take in `main`, prepare the acceptance | CLOSED | PARTIAL | `d84223e74b38b854513c115f2f0b60c409ab02c9` (merge) | [[2026-12-24_IMP-WEB-05_S2_Report]] |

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

## Handoff / Next Action

1. The Owner does Part A and a person with a screen reader does Part B of [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]].
2. The reviewer has a short second look (Part C).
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
