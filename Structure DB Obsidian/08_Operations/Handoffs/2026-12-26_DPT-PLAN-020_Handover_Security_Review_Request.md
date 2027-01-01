---
id: DPT-PLAN-020-HANDOVER-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready-after-publication
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, review, handoff, service, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Security review of the read service, before building starts

For the technical reviewer whom the Human Owner names. Written by the author of the plan (Claude Code). **It is not a review and closes nothing.** Section 14 of the plan asks for this review before the building task (proposed ID IMP-READ-02) may start.

## 1. What is asked

**Are sections 4, 5, 8, 9 and 10 of the plan safe enough to be built?** Reading is enough for this step. A second review, with own runs, follows when the code exists.

| Item | Exact version |
|---|---|
| The plan | [[DPT-PLAN-020_Read_Service_Name_and_Brand]] r4, commit `64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`, SHA-256 `44ea7bfa8d40ca4e013d2afdf5aaa7835b8ed49e797b8defda217fe3dcaa36eb`. Read sections 4, 5, 8, 9 and 10, then the tests T20-05 to T20-28 and the two code pieces in section 15 |
| The rules above it | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] (SUS-1 r8), sections 9 and 11; READ-1 and READ-BUDGET-1 in [[Post_PR30_First_Readonly_Web_Slice_ADR]] |
| The read contract below it | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] r4, section 4. It has a request of its own, [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]] |
| The sign-in code it builds on, not merged | [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) at `21f73e90774f086e163f7de7d345725445820194`: `service/principal/primitive.py`, `broker.py`, `admission.py`, `app.py` |
| The database lock | Migrations 005, 006 and 008 on `main`: the lock `1900147` |

**A planning review is done** (ACCEPT AS PLANNING, [[2026-12-26_DPT-PLAN-020_r4_Confirmation]]). It says about itself that it is no security review and does not count for this step.

## 2. Where the author is least sure

| Place | Why |
|---|---|
| **The lock, 8.2** | The contract of U03 names it as a risk (R-6): a login that holds it can stop every writer. This plan gives no new right, but makes the use normal |
| **One step of `send`, 8.6** | It rests on how one version of the server is built: it waits at one place only, before its first write. A comparison of the source guards that |
| **The number, 8.1** | The service learns of a change only when it looks. An open handle of another answer stays open until its own confirmation looks |
| **Never tried together** | The real server and the real database were not in one run, and U05 was a sketch. **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED** |

## 3. Questions

| No. | Question |
|---|---|
| **R6-1** | **Handing over.** Is the one step in 8.6 a "controlled enqueue" in the sense of SUS-1, section 11? Is a check of the server's source enough to rely on it? |
| **R6-2** | **The number.** Are number, lock and second look together a sufficient epoch for rights and selection (SUS-1, section 11, rule 3)? |
| **R6-3** | **The lock.** Is its shared use acceptable, with the limits of U03 as the longest wait for a writer? Can a visitor use it to hold up the writers? |
| **R6-4** | **The confirmation, 8.4 and 9.3.** Can an answer be confirmed after its permission was withdrawn, by any order of events? Can somebody end or use up the handle of another person? |
| **R6-5** | **401 and 503, 9.2.** Is the split right, and does it tell an outsider something about a perfume? |
| **R6-6** | **Four causes, one 404 (7).** The malformed ID is answered faster than the others. Is that acceptable? |
| **R6-7** | **The page handle, 5.** Binding, 60 seconds, use more than once: enough? |
| **R6-8** | **The encrypted hop, 10.** Every route, no plain port, one credential from a file, a restart to replace it. What is missing? By the Owner's decision P20-2 the task of U06-NB builds the service's side |
| **R6-9** | **Changes in U03's code, 10.** Do they touch something that stage D accepts, and what has to be run again? |
| **R6-10** | What is missing? |

## 4. Who may do it

- Has written no line of the plan, the migrations or the U03 code, and says so.
- Knows PostgreSQL 16 locks and transactions, and Python services with asyncio.
- Is named by the Owner before the work starts (S1-R). Claude Code is the author and not eligible.

**One person may do all of it:** the U03 reviews, the write role, the reading login and this page. The conditions stand in [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]], section 4. **This page is the least urgent of them,** because U06-NB is built last. Doing it together saves a second start.

## 5. Answer form

```text
REVIEWER: name; "I wrote none of the reviewed texts or code": yes / no; earlier involvement
READ AT: full commits.  NOT READ: ...
R6-1 to R6-10: agree / finding, one reason each
FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, section or file and line,
          what can go wrong, proposed change
RESULT for sections 4, 5, 8, 9 and 10: MAY BE BUILT AS WRITTEN /
          MAY BE BUILT WITH THESE CHANGES / NOT YET
```

Findings go to the Owner, not into a public issue. **If the design is not sufficient, building stays blocked** until another design or a reviewed amendment exists (plan, section 8.5).
