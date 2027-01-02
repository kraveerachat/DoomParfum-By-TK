---
id: DPT-PLAN-023-R3-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Three corrections to confirm in the plan for My Cart

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-023_My_Cart_First_Private_Write]], **r3** at [`e3846c5bdc1531916ba58359dec8a6e90c59d3e7`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/e3846c5bdc1531916ba58359dec8a6e90c59d3e7/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-023_My_Cart_First_Private_Write.md) |
| SHA-256, Git blob | `3222805ec549e991b79b05160b86430511b5101e655c4bc1abef401e3d01e7cf`, `f33c9bb36652f2f7d44c2ad39f437f4c319a07d4` |
| Reviewed before | r2 at `8174682baf6a14c732313cc8b624e4234c4db717`: `CHANGES REQUIRED`, [[2027-01-02_DPT-PLAN-023_r2_Delta_Review]] |
| Only the difference | [r2 to r3](https://github.com/kraveerachat/DoomParfum-By-TK/compare/8174682baf6a14c732313cc8b624e4234c4db717...e3846c5bdc1531916ba58359dec8a6e90c59d3e7) |
| PR | [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) |
| **Unchanged, not to be read again** | Sections 1, 2, 6, 7, 9 and 12, W1 to W10, the requests and limits |

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r3 | Where |
|---|---|---|---|
| **F23-R2-01** MEDIUM | The time of the last change is no unique, always rising number | A counter that goes up by one with each real change, and a random mark drawn anew each time, for the entry and for the cart. The mark is needed because a restored old copy sets the counter back | 3; 5; 8; T23-15 |
| **F23-R2-02** MEDIUM | Section 4 says `present` for a hidden perfume in the own cart, section 5A asks for 404 | One rule: 404, also if it is in the own cart. Entry and note stay. One order for the five results of adding; the look is made for every adding that is not `stale` | 4; 5A (A2, A3); T23-04, T23-19 |
| **F23-R2-03** LOW | After A5 the change is allowed, not necessarily stored; no case for an end date while the commit runs | "Allowed" and "stored" are two words now, in both tables. Own row for the end date between sending and finishing the commit, with three outcomes | 4; 5A; T23-07, T23-16 |

**Where the author is least sure:**

1. **404 for a perfume that is in the own cart (section 4).** The other way was an exception for `present`. 404 needs no exception and says nothing new.
2. **The random mark (section 3)** goes beyond the finding. Without it a page from before a restore can fit again.

**Trial by the author, no acceptance evidence:** a calculation over all sequences of four changes with five behaviours of the clock. **No database was used for r3;** counter, mark and the new order of adding were not tried in one.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F23-02, F23-03, F23-R2-01, F23-R2-02, F23-R2-03: CLOSED / NOT CLOSED, each with the reason
Q23-1, Q23-2, Q23-3: SATISFIED / NOT SATISFIED
Did r3 weaken F23-01, F23-04 or Q23-4? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

**After a good answer:** the Owner answers the questions P23, then the one receipt and the merge. **Building still waits** for everything that the plan names.
