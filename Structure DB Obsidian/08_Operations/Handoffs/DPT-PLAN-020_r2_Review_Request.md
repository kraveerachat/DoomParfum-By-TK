---
id: DPT-PLAN-020-R2-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: read service for name and brand

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.** The links work after this branch is published.

**Answered** on 2026-12-26: `CHANGES REQUIRED`, seven findings, [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]]. It is not sent again; the next request is [[DPT-PLAN-020_r3_Delta_Review_Request]].

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-020_Read_Service_Name_and_Brand]], **r2** at [`8c52488e99a928cbedb653d0c7226d08911a55ee`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8c52488e99a928cbedb653d0c7226d08911a55ee/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-020_Read_Service_Name_and_Brand.md) |
| SHA-256, Git blob | `b31668f9ae313ef962ad7350f8e82db64ac5eb10252af38a3b8bb1eefc09ec0c`, `7e8cdbf6f7e3582fd267a948f04ca4dfcf3db3ae` |
| Base | `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| Reviewed before | Nothing. r1 was never sent; the author replaced it (section 18) |

## What to compare it with

All on `main` at the base commit, except the code of U03.

| For | Text | Part |
|---|---|---|
| Q20-1, Q20-2, Q20-3 | [[Post_PR30_First_Readonly_Web_Slice_ADR]] | READ-1 (`Post30CatalogueItem`, `Post30Provenance`, `Post30SafeError`), READ-BUDGET-1, and the paragraph about `authentication_required` |
| Q20-2 | [[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]] | Section 8 |
| Q20-1, Q20-4 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] | Section 11: rules 1 to 7, the U06 obligation, UP-01 to UP-05, LO-11 |
| Q20-1, Q20-4 | [[Post_PR30_U03_Application_Principal_Contract_r7]] | Sections 5B, 5C and 6 |
| Q20-4 | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] | Sections 4 and 13 |
| Q20-5 | [[Post_PR30_Backend_Stack_ADR_r4]]; the U03 code | Section 4.7; `service/app.py` and `service/config.py` at [`21f73e9`](https://github.com/kraveerachat/DoomParfum-By-TK/tree/21f73e90774f086e163f7de7d345725445820194/service) |

## The questions

Q20-1 to Q20-6 are in section 17 of the plan. **Three places where the author is least sure:**

1. **The source address in a list (section 7).** READ-1 says "No source URLs" for a list item and allows one in the origin record of the same item. The plan sends none. Is a licence served by that?
2. **`epochs` stays empty (section 8).** U03's contract and LO-11 speak of rights and selection epochs of U06. The plan answers them with the last look in the database and gives U03 no mark.
3. **A shorter page (section 6.2).** READ-1 says that a failure to produce a bounded successful projection returns `temporarily_unavailable`, "never a truncated success". Is a shorter complete page allowed by that, or is it a change of READ-1 that needs its own amendment?

**Not part of this review:** the security of sections 4, 5, 8 and 10. That needs a technical reviewer before building starts. A planning answer does not replace it.

## What the author ran

20 of 20 expected results plain and 20 of 20 encrypted, with U03's published code and stand-ins for the login, the database connection and the last look (section 15). **This is no acceptance evidence.**

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q20-1 to Q20-6: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong, what would correct it
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one new planning document of DoomParfum By TK, in our existing conversation:
the read service for the name and brand of a perfume (DPT-PLAN-020, revision 2).

Start here, it has the exact commit, what to compare, the questions and the answer form:
"DPT-PLAN-020_r2_Review_Request.md"

Say what you read at which commit and what you did not run. Accept no claim, identity,
right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers P20-1 and P20-2; then the one receipt and the merge. **Building still waits** for section 14 of the plan.
