---
id: FRONTEND-DRAFT-V1-TASK-MAP
project: DoomParfum By TK
type: task_map
status: active
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, roadmap, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Frontend Draft V1: all tasks, their state and the way to the end (PUBLIC_SAFE)

One page for the whole frontend topic. It collects what stands in the task notes and merged plans. **It gives no permission to build, and it changes no plan.** The task note of a task wins over this page. State read from GitHub on 2026-12-26, `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`.

## 1. In short

- **Built:** the bilingual design, the mock catalogue and the pages without data. **Not built:** the live pages.
- **The only open frontend task that can be finished now is IMP-WEB-05.** It waits for one person who listens, then for a short second look by the reviewer.
- **Every other frontend task is blocked or deferred.** The next one is U07-B, which connects the website to the read service.

## 2. Tasks

Classes as in `DEVELOPMENT_WORKFLOW.md` §3.6: A continuation of an approved task, B new reviewable task, C change of scope, D reading only.

| Task | Class | State | Approved plan | PR and branch |
|---|---|---|---|---|
| **IMP-WEB-01** design and Docker | B | **COMPLETED** | DPT-PLAN-012, #35 | #36, merged `ab3351a` |
| **IMP-WEB-02** Frontend V1.1, English and Thai | B | **COMPLETED** | DPT-PLAN-013, #37 | #38, merged `a926385` |
| **IMP-WEB-03** mock catalogue V1.2 | B | **COMPLETED,** for one computer | DPT-PLAN-014, #47 | #48, merged `540d049` |
| **IMP-READ-01** shared test cases | B | **COMPLETED** | DPT-PLAN-017, #57 | #58, merged `88576b2` |
| **IMP-WEB-05** pages without mock data (U07-A) | A | **PARTIAL:** 12 of 14 criteria met | DPT-PLAN-016 r3, #55 | [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) Draft, `feat/imp-web-05-pages-without-mock-data` |
| **IMP-WEB-04** trial of the live 404 | B | **BLOCKED:** the trial is finished, the first way does not work in Next.js 16.4.6. The other way (L1 = R) is accepted as a plan | SUS-1 r8, then its 404 amendment, #51 | None. Local branch, not for a merge |
| **U07-B** live pages, sign-in, live 404 | B | **BLOCKED** | None. Needs its own merged plan | Not created. The name IMP-WEB-06 would be free; it is not allocated |
| **A08** one unstable browser test | A | **PARTIAL:** cause known, correction tested, not applied | The next task that may change `web/e2e` | None. See section 5 |
| **Version 2** refinement of design and language | C | **NOT STARTED, deferred by the Owner** | None | None. [[Backlog]] |

## 3. What each open task needs

| Task | Criteria | Needs in the code | Needs from other people | Next step |
|---|---|---|---|---|
| **IMP-WEB-05** | U7A-01 to -14. Open: U7A-09 condition 5, U7A-11 | Nothing | **1.** A person listens, English and Thai. **2.** The reviewer's second look. **3.** The Owner's merge | [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] |
| **IMP-WEB-04** | SP-01 to SP-08 for the trial; AC-404-1 to -12 for the live 404 | H-1 and H-2 solved | A specialized review of H-1 and H-2 | Wait. The live 404 is built inside U07-B |
| **U07-B** | Written in its plan. Already fixed: AC-404-1 to -12, BJ-07, WEB-01 and the points of the handoff | U03 stage D, then U04-NB, U05-NB, U06-NB | Security review of sign-in and UP-G1; H-1, H-2; the Owner's texts; permission to show | Wait for the merge of the U06 plan (DPT-PLAN-020, #63). It has answered FB-05, FB-06, FB-07 and FB-10. **After that:** the U07-B plan, with FB-01 to FB-17 and T20-W1 to T20-W11 |
| **A08** | The test is stable under load, and still finds a target that is too small | Nothing | Nothing | Apply the correction with the next permitted change of the browser tests |

## 4. The way to the end of Draft V1

| Step | What | Who | Can start |
|---|---|---|---|
| 1 | Listen, S-1 to S-8 | A person with a screen reader | **Now** |
| 2 | Record the answers, correct what they show | Frontend workstream | After 1 |
| 3 | Second look, then the one receipt | Reviewer, then the frontend workstream | After 2. The request is ready: [[2026-12-26_IMP-WEB-05_Second_Look_Request]] |
| 4 | Merge #56 | The Owner | After 3 |
| 5 | U03 stage D, U04-NB, U05-NB, U06-NB | Core workstream and its reviewers | Not free yet: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], sections 4 and 8 |
| 6 | Plan for U07-B, from [[2026-12-26_U07-B_Frontend_Open_Points]] | Frontend workstream; planning review; the Owner | When the U06 plan is merged |
| 7 | Build U07-B: adapter, sign-in, texts, 404, a live image without mock | Frontend workstream | After 5, 6, H-1, H-2 and UP-G1 |
| 8 | First real perfume on a page | All | After 7, U01, U02, U03 stage O and the permission to show |

**Draft V1 without data is finished with step 4. Steps 5 to 8 are the live catalogue.** Version 2 comes after them.

Steps 1 to 4 and step 5 do not wait for each other. No step before 6 needs a new frontend branch or PR.

## 5. Small open points

| Point | State |
|---|---|
| **A08** (`web/e2e/access.spec.ts`, 375x812, `/about`) | Found in IMP-READ-01: under load the test sometimes measures links that have just been folded away. Correction: wait for the ready mark of the page in `settled()`, one line in `web/e2e/helpers.ts`. Tested in a copy: with artificial delays 4 of 40 runs failed before and 0 of 40 after. Not applied, because IMP-WEB-05 may not adapt a V1.2 test for this reason. LOW, no fault of the website. Evidence: [[2026-12-26_IMP-WEB-05_S8_Report]] |
| **Status codes** (FB-13) | A page of Next.js cannot answer with 400, 406, 413, 415, 429 or 503, as SUS-1 asks. No matter for the preview. To be decided in the plan of U07-B: [[2026-12-26_U07-B_Frontend_Open_Points]], section 4b |
| **Experimental 404 function** (`globalNotFound`) | Allowed for the mock and the preview only. Look at it again before an update of Next.js and before `live` |
| **F-02** | Foreign words without a language mark on Thai pages. Decided by the reviewer after S-7 |
| **P16-DN01** | Text of a refused search. Kept for the preview; decided again for `live` |

## 6. Not tested, and not claimed

A real phone, Firefox, Safari, a second screen reader, the picture shortcut Windows + Shift + S on the Notes page (deferred by the Owner), a second computer in the network. None of them is a condition of IMP-WEB-05.

## 7. Open pull requests on 2026-12-26

| PR | Head on GitHub | State | Workstream |
|---|---|---|---|
| [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) | `e95dead` | Draft, no conflict | Frontend |
| [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) | `08258e4` | Draft, plan of the read service (DPT-PLAN-020 r4) | Core, not touched |
| [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) | `d9f9e1e` | Draft, source address in lists (DPT-PLAN-021 r1) | Core, not touched |
| [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) | `21f73e9` | Draft, acceptance blocked | Core, not touched |
| [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) | `97ebb2a` | Draft, blocked | Core, not touched |
| [#8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) | `84dccb1` | Draft, in conflict, deferred | Core, not touched |
