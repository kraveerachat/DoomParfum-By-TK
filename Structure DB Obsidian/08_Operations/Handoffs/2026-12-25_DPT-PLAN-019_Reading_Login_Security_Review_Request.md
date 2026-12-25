---
id: DPT-PLAN-019-READING-LOGIN-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready-after-publication
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, database, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Security review of the reading login, before building starts

For the technical reviewer whom the Human Owner names. Written by the author of the plan (Claude Code). **It is not a review and closes nothing.** Section 9 of the plan asks for this review before the building task (proposed ID IMP-DB-03) may start. It replaces the few lines of part B in [[DPT-PLAN-019_r2_Review_Request]], which name an old revision.

## 1. What is asked

**Are sections 2, 4, 5 and 7 of the read contract narrow enough to be built?** Reading is enough for this step; no database and no login are needed. A second review, with own runs, follows when the migration and the code exist.

| Item | Exact version |
|---|---|
| The plan | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] r4, commit `6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`, SHA-256 `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd`, on `main` since `d2adca8b2bc2944f83346797ddc75918f867ef2a`. Read sections 2, 4, 5 and 7, then the tests T19-08 to T19-15 |
| The storage plan below it | [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r3, section 7. It has a request of its own, [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]] |
| The database today | Migrations 001 to 008 on `main`, tree `f533e1a01d55f5ad703a6e49c3a1aca5607c9619` |
| The sign-in migration and its start-up check, not merged | [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) at `21f73e90774f086e163f7de7d345725445820194`: `009_application_principal.sql`, SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d`; `service/principal/broker.py`, rows M1 to M7 and M11 |
| Known remainders of a stolen login | [[Post_PR30_U03_Application_Principal_Contract_r7]], section 7.6: G1, and G3 with R-1 to R-9 |

The planning review of ChatGPT accepted the plan as planning. **It did not judge whether these sections are safe,** and it ran nothing. The author's trial files are named by their hashes in section 12 of the plan. They are not on GitHub and not needed for the answer.

## 2. What holds today

Read by the author. Nothing was run for this page.

| Fact | Where |
|---|---|
| `dpt_catalogue_reader` has no right on any table and no row rule names it. **Two controls, each enough alone,** keep it from every row. The plan opens both, for twelve tables; one of them, `dpt_intake.target`, has no row rule | `009`; U03 contract, 7.6, rows M5 and M13 |
| Every row rule names a group of its own; none is for everybody, and none is restrictive. Rules that apply to one login **add up** | `007_security_and_field_contract.sql` |
| `principal_id()` finds the user from the real login (`session_user`) | `005_contract_functions.sql`, lines 14 to 17 |
| Today only a login that may **write** in an area may read its log. The plan lets the reading login read two columns of the log, to count | `007`, line 419 |
| The start-up check looks at the login: attributes, memberships, **rights** on tables, columns, schemas and functions, and what it owns. It does not look at row rules, or at the text, the options and the owner of a view | `broker.py`, `G1_CHECKS` |

## 3. The place where the author is least sure

Section 5 of the plan ends with a question: must the missing schema right **and** the row rules both fail before a hidden value is seen? **Read closely, not in every case.** The row rules look at each table alone; only the view puts the conditions together.

| Why the perfume is hidden | The view hides it | The row rule of the table hides the stored name too |
|---|---|---|
| Not `approved`; another area | Yes | Yes |
| The permission ended or was withdrawn | Yes | **No.** Only the row of the permission is hidden. The name in `dpt.perfumes` and `dpt.brands` and the selected value stay readable for this login |
| An open conflict | Yes | **No** |
| Not the newest evidence; the identity decision of the brand changed; A1, A2 | Yes | **No** |

For the lower rows one thing stands between the login and the stored name: it has no right to use the schemas `dpt` and `dpt_intake`. The start-up check, changed as in section 7, refuses a login that has this right. **The plan is not changed by this page.** Whether that is enough is question R5-1.

## 4. Questions

| No. | Question |
|---|---|
| **R5-1** | **The barriers.** Is the table of section 3 acceptable? Or must the row rules of `dpt.perfumes`, `dpt.brands` and `dpt.source_observations` carry the permission and the conflict as well? |
| **R5-2** | **The views.** They run with the rights of the caller and keep the caller's own conditions behind the filter. Is that enough, and what must the building task fix in writing: owner, who may replace them, temporary objects of the login (R-2)? |
| **R5-3** | **Rules that add up.** Is "exactly one membership" (M2) enough to keep other rules from widening this one? |
| **R5-4** | **The area.** It is decided by the owner of the area and by the fixed row in `dpt_intake.target`, which has no row rule. Are these two independent answers? Who can change that row? |
| **R5-5** | **The log.** Is it right to give two columns of the log to a login that may not write? What can it learn from the count? |
| **R5-6** | **Side ways.** The plan names `EXPLAIN ANALYZE` (number of removed rows) and the count of events. Which others matter: time, error texts, statistics and size estimates in the catalogs? |
| **R5-7** | **The start-up check.** The new M5 compares rights only. Should it also notice a changed row rule, a changed view, or a view that lost its option? Or is that the work of the migration check? |
| **R5-8** | **Mark and final check** (section 4). Can a change that matters go unnoticed, other than by an administrator who switches off the rules? Is it safe that the version and the mark never leave the service? |
| **R5-9** | **Default rights.** What must the migration take away from everybody for the new schema, the views and their types (M12)? |
| **R5-10** | What is missing? |

## 5. Who may do it

- Has written no line of the plan, the migrations or the U03 code, and says so.
- Knows PostgreSQL 16 roles, row security and views with the rights of the caller.
- Is named by the Owner before the work starts (S1-R). Claude Code is the author and not eligible. A planning review does not count for this step.

**The same person may do the review of the write role and this one together,** and the U03 reviews; the conditions there are in the other request, section 4. **It is less urgent than the write role:** U05-NB is built after U04-NB. Doing both at once saves a second start.

## 6. Answer form

```text
REVIEWER: name; "I wrote none of the reviewed texts or code": yes / no; earlier involvement
READ AT: full commits.  NOT READ: ...
R5-1 to R5-10: agree / finding, one reason each
FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, section or file and line,
          what can go wrong, proposed change
RESULT for sections 2, 4, 5 and 7: MAY BE BUILT AS WRITTEN /
          MAY BE BUILT WITH THESE CHANGES / NOT YET
```

Findings go to the Owner, not into a public issue.

## 7. After the answer

| Result | Next |
|---|---|
| May be built as written | This prerequisite is met. The others of section 9 stay |
| With changes | The author prepares a new revision of the plan. It needs a planning review, a look by the same reviewer at the changed part, and the Owner's merge |
| Not yet | Building stays closed |

No result permits building, a real login, a real perfume or a merge.
