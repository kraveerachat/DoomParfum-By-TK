---
id: DPT-PLAN-018-WRITE-ROLE-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, database, security, review, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Security review of the write role, before building starts

For the technical reviewer whom the Human Owner names. Written by the author of the plan (Claude Code). **It is not a review and closes nothing.** Section 8 of the plan asks for this review before the building task (proposed ID IMP-DB-02) may start.

## 1. What is asked

**Is section 7 of the storage plan narrow enough to be built?** One section, one page. Reading is enough for this step; no database and no login are needed. A second review, with own runs, follows when the migration exists.

| Item | Exact version |
|---|---|
| The plan | [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r3, commit `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495`. Read section 7, then 4, 5, 6 and the tests T18-07 to T18-09, T18-15, T18-16 and T18-19 |
| The database today | Migrations 001 to 008 on `main` `508fb9faa42fa40b7f7c298f759bf12926da48a1`, tree `f533e1a01d55f5ad703a6e49c3a1aca5607c9619` |
| The sign-in migration, not merged | `009_application_principal.sql` on the branch of [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d` |

The author's trial files are named with their hashes in section 11 of the plan. They are not on GitHub and not needed for the answer. The planning review of ChatGPT did not judge whether section 7 is safe.

## 2. What the database does today

Read by the author in migrations 001 to 008. Nothing was run for this page.

| Fact | Where |
|---|---|
| `is_curator()` asks only whether the **real login** is a member of `dpt_curator`. `INHERIT FALSE` and `SET FALSE` do not change its answer | `005_contract_functions.sql`, lines 18 to 21 |
| It is also true **inside a function** that runs with the rights of another role, because it looks at `session_user` | The same |
| `can_write_scope()` is then true for **every public area** | `005`, line 32 |
| The check of a selection then looks **neither** at the area **nor** at whether the named reviewer is the login | `005`, line 149 |
| `entity_visible()` is then true for every entity of a public area, in every state | `007_security_and_field_contract.sql`, line 13 |
| All 47 tables of the schema `dpt` have row security, enabled and forced. Every write rule names `dpt_writer`, so the new internal role needs rules of its own | `007`, from line 59 |

**So the membership is needed for a selection with another person's name, and it does more than that.** Section 7 of the plan calls it "a mark" that "gives no access". For direct access to tables the trial agrees. For the three functions it holds only if the rights and rules of the internal role are narrow by themselves.

## 3. Questions

| No. | Question |
|---|---|
| **R7-1** | **The mark.** Are the rights and rules of `dpt_intake` in section 7 enough to make the additional effects of section 2 harmless? Or should the check use something narrower than the membership in `dpt_curator`? |
| **R7-2** | **Names.** The deciding and the checking person come from the input file. The database cannot verify them; it records the real login. Is that enough, and what must the operator do outside the database? |
| **R7-3** | **The three functions.** What must the building task fix in writing: owner, search path, who may call them (new functions are open to everybody by default), temporary objects, error texts without values? |
| **R7-4** | **The fixed area.** Can the operator, or a mistake in a function, change it or write past it? Which rule has to stop that: the function, the row rules, or both? |
| **R7-5** | **Less than `dpt_writer`.** Section 7 deviates from the packet, which names a login with the rights of `dpt_writer`. Is the deviation safe, and is something needed that it leaves out? |
| **R7-6** | **The two new tables,** evidence and area. Who may read them, and what enforces that evidence rows are only added? |
| **R7-7** | **The website's login (U03).** Can the new migration give it anything new? Is repeating U03-T46 the right check? |
| **R7-8** | **The operator login later.** Creating and removing it belongs to stage O. Does anything in section 7 depend on the window rule, which has a known open HIGH finding and is forbidden for real logins? |
| **R7-9** | What is missing? |

## 4. Who may do it

- Has written no line of the plan, the migrations or the U03 code, and says so.
- Knows PostgreSQL 16 roles, row security and functions with the rights of their owner.
- Is named by the Owner before the work starts (S1-R). Claude Code is the author and not eligible. A planning review does not count for this step.

**The same person may also do the U03 reviews** ([#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), evidence inventory of 2026-12-25). The conditions there are the same, plus an own computer with Docker. A useful order: E2 and E3, then this page, then the large visit E1, E4, E5, E7, E8 and E9. **The security review of U01 is something else:** private files, handed over by the Owner, and conditions of its own ([[DPT-GATE-012_U01_Security_Resumption_Handoff]], sections 5 and 7).

## 5. Answer form

```text
REVIEWER: name; "I wrote none of the reviewed texts or code": yes / no; earlier involvement
READ AT: full commits.  NOT READ: ...
R7-1 to R7-9: agree / finding, one reason each
FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, section or file and line,
          what can go wrong, proposed change
RESULT for section 7: MAY BE BUILT AS WRITTEN / MAY BE BUILT WITH THESE CHANGES /
          NOT YET
```

Findings go to the Owner, not into a public issue.

## 6. After the answer

| Result | Next |
|---|---|
| May be built as written | This prerequisite is met. The others of section 8 stay |
| With changes | The author prepares a new revision of the plan. It needs a planning review, a look by the same reviewer at the changed part, and the Owner's merge |
| Not yet | Building stays closed |

No result permits building, a real login, a real row or a merge.
