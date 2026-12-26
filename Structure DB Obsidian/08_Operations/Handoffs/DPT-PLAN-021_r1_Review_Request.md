---
id: DPT-PLAN-021-R1-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: may a list carry the source address? (amendment to READ-1)

For the Human Owner, who sends it to ChatGPT. Written by the author of the text (Claude Code); **it is not a review.**

**Answered** on 2026-12-26: `CHANGES REQUIRED` for one point, F21-01, [[2026-12-26_DPT-PLAN-021_r1_Planning_Review]]. It is not sent again; the next request is [[DPT-PLAN-021_r2_Confirmation_Request]].

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-021_READ-1_Source_Address_in_Lists]], **r1** at [`c725fdd5b889b9efd226b4ec599171490f38c669`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/c725fdd5b889b9efd226b4ec599171490f38c669/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-021_READ-1_Source_Address_in_Lists.md) |
| SHA-256, Git blob | `39f6256385f536e877912b06f0671a64f35102f0d9ce76f4cda30c99343cf936`, `5c8a6baf29ca2188bd2a1c26840d0f19c25551a2` |
| Base | `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| It changes | One sentence of READ-1, row `Post30CatalogueItem.v1`, in [[Post_PR30_First_Readonly_Web_Slice_ADR]], Git blob `11fc4eafbe73e210d636ce1010965a8d3a2435a0`. The accepted file itself is not edited |
| It rests on | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]], section 2, A2, A4 and E2 |
| Where it came from | DPT-PLAN-020, section 7, [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63). Your advice in the review of its r3 was way A. **That was no review of this text** |

**In short:** READ-1 says "No source URLs" for a list, and asks for the complete origin of each field. For a real perfume both cannot be true, so the list would be empty. The new sentence lets the origin of a shown field carry its authorized address, and no other URL.

## Questions

| No. | Question |
|---|---|
| Q21-1 | Is the sentence in section 2 the only place in the accepted texts that keeps the address out of a list, and is the new sentence as narrow as it can be? |
| Q21-2 | Do R1 to R4 and section 3 keep the complete origin, the limits, the permission, the behaviour of an unavailable field, and the ban on private or unrestricted locators? |
| Q21-3 | Is the effect on the other plans in section 4 right, and is no merged text contradicted? |

**Where the author is least sure:**

1. **R2, an address is never dropped from a list.** READ-1 permits null for `source_url`. R2 ties the list to the answer for the single perfume, so that a list cannot say less.
2. **Section 3, "In the answer is not yet on the page".** The text leaves to U07-B and the Owner whether the list page must show the address. Is that enough, or must the amendment say more?

**Not part of this review:** whether any real source allows or demands its address; the security of the reading login and of the read service. The calculation in section 5 was done by the author; the limits are in READ-BUDGET-1.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q21-1, Q21-2, Q21-3: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one short amendment for DoomParfum By TK (DPT-PLAN-021), in our existing
conversation. It changes one sentence of READ-1: the origin of a shown field in a list may
carry its authorized source address.

Start here, it has the exact commit, the questions and the answer form:
"DPT-PLAN-021_r1_Review_Request.md" (branch plan/dpt-plan-021-read-1-source-address)

It is a separate question from DPT-PLAN-020 r4 and gets its own verdict. Say what you read
at which commit, and what you did not run. Accept no claim, identity, right, building start
or merge. This is no security approval.
```

**After a good answer:** the Owner answers P21-1; then the one receipt and the merge.
