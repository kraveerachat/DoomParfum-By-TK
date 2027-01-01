---
id: DPT-PLAN-030-R1-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: open
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: live pages, sign-in and honest errors (U07-B)

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.** The links work after this branch is published.

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-030_Live_Pages_Connection]], **r1** at [`37d7f69f08448e52723c8e89aa02e71bef54ebd4`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/37d7f69f08448e52723c8e89aa02e71bef54ebd4/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-030_Live_Pages_Connection.md) |
| SHA-256, Git blob | `50e33efd6f2905fdead80a897832fbd4596c50c84f0351572a8569dd03ffc84b`, `118549eb05866cf363e78b875662ef164b46d1af` |
| Base | `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| Not part of it | The proposed words ([[DPT-PLAN-030_Live_Text_Owner_Table]]); the Owner decides them later |

## What to compare it with

All on `main` at the base commit, except the last two.

| For | Text | Part |
|---|---|---|
| Q030-1, Q030-4 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] | Sections 4, 4A, 7 to 12; APP03-T10 to T75 |
| Q030-2 | [[Post_PR30_SUS1_Amendment_LR08_Localized_404]] | Sections 5.1, 5.2, 6 |
| Q030-3 | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]]; [[DPT-PLAN-015_U04_U07_Task_Proposals]] | Section 9, MC-2; section 11 |
| Q030-5 | [[DPT-PLAN-020_Read_Service_Name_and_Brand]] | Sections 3, 9, 10, 13.1, 14 |
| Q030-6 | DPT-PLAN-021 r2, [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) | Sections 3 and 4 |
| Background | The website's open points FB-01 to FB-17, [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) | Sections 4, 4a, 4b |

## The questions

Q030-1 to Q030-6 are in section 15 of the plan. **Three places where the author is least sure:**

1. **The 404 (section 6).** A merged amendment is changed back to what SUS-1 r8 said, by another method. Is every place named? Do H-1 and H-2 really fall away?
2. **MC-3 (section 2).** The website's side would be built before U03 and U06, with an invented service. Is the border to the real use tight enough?
3. **Signing out when the service cannot be reached (section 7).** SP-04 and LO-07 contradict each other there. Is the proposed reading allowed, or does SUS-1 need an amendment of its own?

**Not part of this review:** the security of sections 3, 7 and 10. That needs a technical reviewer. A planning answer does not replace it, and UP-G1 stays BLOCKED.

## What the author ran

55 of 55 checks with an invented service and invented data, Chrome and Edge (section 14). **This is no acceptance evidence.**

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q030-1 to Q030-6: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong, what would correct it
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one new planning document of DoomParfum By TK, in our existing conversation:
the live pages of the website, with sign-in and error pages (DPT-PLAN-030, revision 1).

Start here, it has the exact commit, what to compare, the questions and the answer form:
"DPT-PLAN-030_r1_Review_Request.md"

Say what you read at which commit and what you did not run. Accept no claim, identity,
right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers P030-1 to P030-4; then the one receipt and the merge. Building U07-B1 then still needs the merge of #56 and an exact task of the Owner.
