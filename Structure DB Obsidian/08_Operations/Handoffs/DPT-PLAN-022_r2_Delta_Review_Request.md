---
id: DPT-PLAN-022-R2-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Four corrections to confirm: F22-01 to F22-04 in the plan for materials and notes

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-022_Notes_and_Materials_Contract]], **r2** at [`9e56a90f8caa8a55f69388238238594b6117541a`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/9e56a90f8caa8a55f69388238238594b6117541a/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-022_Notes_and_Materials_Contract.md) |
| SHA-256, Git blob | `cc774a594a42131b60807a72e88169e77f660616cbe1e27ab1d55a3edc30ef0e`, `d744867a40ac5bdcf9f0d66b580c4ff2d48f82e7` |
| Reviewed before | r1 at `f5ed370642a5c2f30ab8616e2662c423c1b529c9`: `CHANGES REQUIRED`, [[2027-01-01_DPT-PLAN-022_r1_Planning_Review]] |
| Only the difference | [r1 to r2](https://github.com/kraveerachat/DoomParfum-By-TK/compare/f5ed370642a5c2f30ab8616e2662c423c1b529c9...9e56a90f8caa8a55f69388238238594b6117541a) |
| PR | [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) |
| **Unchanged, not to be read again** | **Sections 1, 2 and 10 to 12** apart from the new rows and the two marked sentences |

**Before the publication** the revision label in the header was corrected (it still said r1); no other line changed. Report S48 was written earlier and names the version before, `0759a93`. This page counts.

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r2 | Where |
|---|---|---|---|
| **F22-01** MEDIUM | Equal meaning is taken from a small difference in writing; contradictions between relations are not refused | A small difference makes a pair a candidate only. EQUAL needs one of the proofs B1 to B3, and one sign against it is enough for OPEN. Rules K1 to K6 compare the whole version, withdrawn entries included; one broken rule refuses all of it | 3; 4; T22-03, T22-04 |
| **F22-02** MEDIUM | The vocabulary's own source could hide the evidence and the limits of the words in it | Each word keeps its records, permissions and credit. V1 to V4: the narrower permission counts, the vocabulary can never allow more, an entry is no accepted claim. What happens when one ends, and what has to hide until U04-MN can store the link | 4; 7; T22-13, T22-14 |
| **F22-03** MEDIUM | No complete comparison of two lists; "the perfume waits" blocks name and brand | Every word of both lists gets one line. A disagreement stops the notes of this perfume, never its name and brand. **The same mistake was in section 7** for the end of a list's permission; corrected too | 5; 6; 7; T22-11, T22-15 |
| **F22-04** LOW | Allowed signs and comparison not reproducible | Exact list of 522 signs with SHA-256; version and setting of the database are part of the contract; the test runs on the real database | 4; 9 (T12); T22-05 |

**Where the author is least sure:**

1. **B2, a dictionary (section 3).** It proves the word, not what one perfume house means with it. The sign against it is the safety. Is that enough?
2. **"The whole vocabulary disappears" (section 4),** as long as the database cannot store the permission behind each word. It is hard, but it never shows too much.
3. **One correction of my own:** r1 asked for the form NFKC, which would have refused normal Thai spelling. r2 stores NFC and compares with NFKC.

**Trial by the author, no acceptance evidence:** 691,332 texts compared between Python and PostgreSQL 16.15 in six language settings. Two settings of the project's kind: no difference for the allowed signs. Setting `C`: 170,810. It is a reason for the rule, no proof.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F22-01 to F22-04: CLOSED / NOT CLOSED, each with the reason
Q22-2, Q22-3, Q22-4: SATISFIED / NOT SATISFIED
Did r2 weaken Q22-1 or Q22-5? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm four corrections in the plan for materials and notes of DoomParfum By TK
(DPT-PLAN-022), in our existing conversation: findings F22-01 to F22-04 on revision 1.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-022_r2_Delta_Review_Request.md" (branch of PR #65)

Read sections 3 to 7, 9 and 10 of revision 2. Say CLOSED or NOT CLOSED with the reason, what you
read at which commit, and what you did not run. Accept no claim, identity, right, building
start or merge. This is no security approval.
```

**After a good answer:** the Owner answers the questions P22, then the one receipt and the merge. **Building still waits** for everything that the plan names.
