---
id: DPT-PLAN-019-R2-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: read contract for name and brand

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.** The links work after this branch is published.

**Part A is answered** (2026-12-25, CHANGES REQUIRED): [[2026-12-25_DPT-PLAN-019_r2_Planning_Review]]. It is not sent again; the next request is [[DPT-PLAN-019_r3_Delta_Review_Request]]. **Part B is replaced** by [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]], which is about the merged r4.

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]], **r2** at [`bed1e3d9f1858a001ac48613c78546f202de0230`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/bed1e3d9f1858a001ac48613c78546f202de0230/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-019_Read_Contract_Name_and_Brand.md) |
| SHA-256, Git blob | `9597c88399cad08aa074d62d8284f0aba18e8174481f9129b8ba6cdb6402670c`, `443f06cbef5f7c879438a6b21d717ba973e27649` |
| Base | `main` `508fb9faa42fa40b7f7c298f759bf12926da48a1` |
| Reviewed before | Nothing. r1 was never sent; the author replaced it (section 16) |

## What to compare it with

All on `main` at the base commit.

| For | Text | Part |
|---|---|---|
| Q19-1, Q19-2 | [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] | Section 6, the rule for U05 |
| Q19-1, Q19-2, Q19-3 | [[Post_PR30_First_Readonly_Web_Slice_ADR]] | READ-1 (`Post30CatalogueItem`, `Post30Field`, `Post30Provenance`) and READ-BUDGET-1 |
| Q19-3 | [[Post_PR30_U03_Application_Principal_Contract_r7]] | Section 6, the column U05; 7.3; 7.6; 14, row E15 |
| Q19-4 | [[Post_PR30_Dependency_and_Gate_Map]]; DPT-PLAN-018, section 8 | Rows P30-U05 to P30-U07; the paragraph "The smallest live slice"; "What MC-1 does not change" |
| Q19-5 | The plan itself | Section 11 |

## Part A: planning review, now

Q19-1 to Q19-5 are in section 14 of the plan. **Two places where the author is least sure:**

1. **MC-2 (section 9).** It is meant to change three edges and nothing else. Please look for a condition of U05, U06 or U07 that the two tables forgot.
2. **The credit of a brand (section 2).** Two facts with different credits make the brand "not available". Is that what READ-1 asks for, or only one careful reading of it?

## Part B: security review, later, by another person

Before building starts, not now. Sections 2, 4, 5 and 7: the rights of the reading login, the two views, the row rules, the change in the start-up check. It can be done together with the review of the write role of DPT-PLAN-018, section 7. **A result of part A is no answer to part B.**

## What the author ran

91 of 91 invented cases gave the expected result in a throw-away database (section 12). **This is no acceptance evidence.** The sketch lies only on the author's computer, by its hashes.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q19-1 to Q19-5: SATISFIED / NOT SATISFIED, each with the reason
MC-2:     ACCEPT AS PLANNING / CHANGES REQUIRED / REJECT
FINDINGS: number, severity, section, what goes wrong, what would correct it
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one new planning document of DoomParfum By TK, in our existing conversation:
the read contract for the name and brand of a perfume (DPT-PLAN-019, revision 2).

Start here, it has the exact commit, what to compare, the questions and the answer form:
"DPT-PLAN-019_r2_Review_Request.md"

Do part A only. Say what you read at which commit and what you did not run. Accept no
claim, identity, right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers P19-1 (accept the contract) and P19-2 (accept MC-2); then the one receipt and the merge. **Building still waits** for the conditions of section 9.
