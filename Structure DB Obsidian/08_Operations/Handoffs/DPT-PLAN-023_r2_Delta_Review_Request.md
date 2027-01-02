---
id: DPT-PLAN-023-R2-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Four corrections to confirm: F23-01 to F23-04 in the plan for My Cart

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-023_My_Cart_First_Private_Write]], **r2** at [`8174682baf6a14c732313cc8b624e4234c4db717`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8174682baf6a14c732313cc8b624e4234c4db717/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-023_My_Cart_First_Private_Write.md) |
| SHA-256, Git blob | `232cb942370c9899add9af1cf728b46a6200587c9fe7993acb12e412d2947d5d`, `a0cb807f43fbb5e8d9626751aba686a74671c9ee` |
| Reviewed before | r1 at `281a150f2ecfc9e62c2e13534d64129ab66d5c86`: `CHANGES REQUIRED`, [[2027-01-01_DPT-PLAN-023_r1_Planning_Review]] |
| Only the difference | [r1 to r2](https://github.com/kraveerachat/DoomParfum-By-TK/compare/281a150f2ecfc9e62c2e13534d64129ab66d5c86...8174682baf6a14c732313cc8b624e4234c4db717) |
| PR | [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) |
| **Unchanged, not to be read again** | **Sections 1, 6 and 7** |

**Before the publication** the revision label in the header was corrected (it still said r1); no other line changed. Report S48 was written earlier and names the version before, `b5de4ca`. This page counts.

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r2 | Where |
|---|---|---|---|
| **F23-01** HIGH | The answer to a change was exempted from the protection of private answers | The exemption is taken out. Every answer about the cart is reserved, handed over in one step and confirmed; UP-G1 holds without exception. The answer holds no note any more. A table says what happens when the session ends at each point | 4; T23-07, T23-18 |
| **F23-02** MEDIUM | A late repeat can bring back a removed entry or change a new one | The number of an entry holds its identity and its state; adding carries a number of the cart that moves only when something is removed. A table with every case. The older text that asks for a key is **openly amended, for part 1 of U12 only** | 3; T23-15 |
| **F23-03** MEDIUM | The own entry and the hidden perfume were not separated | Two permissions in one table. Adding goes the same way for a missing, a hidden and a foreign perfume, the slow check comes only afterwards. Change and removal ask the catalogue nothing | 4; T23-04, T23-19 |
| **F23-04** MEDIUM | No boundary for session, permission and unknown outcome | New section 5A: steps A1 to A7 with one boundary, A5, in the step in which the commit is sent. End dates, signing out, replaced login and lost connection each have a row | 5A; T23-07, T23-16, T23-17 |

**Where the author is least sure:**

1. **Is the number enough in place of a stored key (section 3)?** It is an amendment of [[Function_Interface_and_DTO_Contracts]], not a reading of it. It is limited to part 1.
2. **What is left at the boundary (5A):** if a permission ends by its date in the milliseconds in which the database finishes the commit, an entry for this perfume exists. It shows null.
3. **Two connections for one adding (5A).** That touches U03's limits and belongs to its amendment.

**Trial by the author, no acceptance evidence:** 19 of 19 and 5 of 5 cases with invented data and a throw-away database: late repeats, order of change and look, lost connection, end date between look and commit. The service, sessions and the confirmation were not part of it.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F23-01 to F23-04: CLOSED / NOT CLOSED, each with the reason
Q23-1, Q23-2, Q23-3, Q23-4: SATISFIED / NOT SATISFIED
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm four corrections in the plan for My Cart of DoomParfum By TK
(DPT-PLAN-023), in our existing conversation: findings F23-01 to F23-04 on revision 1.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-023_r2_Delta_Review_Request.md" (branch of PR #66)

Read sections 2 to 5A, 8 to 11 of revision 2. Say CLOSED or NOT CLOSED with the reason, what you
read at which commit, and what you did not run. Accept no claim, identity, right, building
start or merge. This is no security approval.
```

**After a good answer:** the Owner answers the questions P23, then the one receipt and the merge. **Building still waits** for everything that the plan names.
