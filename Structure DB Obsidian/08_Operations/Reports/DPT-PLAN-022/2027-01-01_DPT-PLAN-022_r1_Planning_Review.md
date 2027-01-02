---
id: DPT-PLAN-022-R1-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review by ChatGPT: materials and notes, revision 1 (#65)

Record of a review that the Human Owner handed over on 2027-01-01. **The message is stored unchanged** beside this note as `2027-01-01_DPT-PLAN-022_r1_Planning_Review_Original.txt`: 4,902 bytes, SHA-256 `b29e4dd3de49260570035d0152e430cae15184e7948e7d616cd2d42238dcfc8b`. The author calculated this value from the text as it was pasted; the Owner gave none to compare with. It answers [[DPT-PLAN-022_r1_Review_Request]].

## 1. Result

| Point | Result of the reviewer |
|---|---|
| Text | [[DPT-PLAN-022_Notes_and_Materials_Contract]], r1 at `f5ed370642a5c2f30ab8616e2662c423c1b529c9`, read at head `1c86785d5ae24d05f7f0aefaa3cb3c3b5ed2153f` |
| SATISFIED | Q22-1, Q22-5 |
| NOT SATISFIED | Q22-2, Q22-3, Q22-4 |
| **Result** | **CHANGES REQUIRED** |

## 2. What this review is, and what it is not

| Point | State |
|---|---|
| Reviewer | ChatGPT, GPT-6.2, by its own statement. "I wrote none of the reviewed text": YES. Continued conversation with earlier planning reviews of this project |
| Same text | The reviewer names the Git blob `17a818da5dfbd0c4caf6db55afe5b65fb9f85d86`. It is the blob of r1 in this repository. The reviewer did not calculate the SHA-256 |
| **Not run by the reviewer** | The author's trials, the acceptance tests, a security assessment |
| Security | **No approval** |

**It accepts no** contract, claim, identity, right, building start, publication or merge.

## 3. The findings, and what the author did

**All four hold.** Each was compared with the merged texts first, and the unclear ones were tried. None is refused.

| Finding | Severity | Subject | Checked | Answer in r2 | Where |
|---|---|---|---|---|---|
| **F22-01** | MEDIUM | Equal meaning is taken from a small difference in writing; contradictions between relations are not refused | Holds. Section 3 of r1 asked for two people, not for a proof, and nothing compared the relations with each other | A small difference makes a pair a candidate only. EQUAL needs one of the proofs B1 to B3, and one sign against it is enough for OPEN. Rules K1 to K6 compare the whole version, withdrawn entries included; one broken rule refuses all of it | 3; 4; T22-03, T22-04 |
| **F22-02** | MEDIUM | The vocabulary's own source could hide the evidence and the limits of the words in it | Holds. The trial of r1 (T5, T9) shows that the database knows one permission for the vocabulary and none for the record behind a word | Each word keeps its records, permissions and credit. V1 to V4: the narrower permission counts, the vocabulary can never allow more, an entry is no accepted claim. What happens when one ends, and what has to hide until U04-MN can store the link | 4; 7; T22-13, T22-14 |
| **F22-03** | MEDIUM | No complete comparison of two lists; "the perfume waits" blocks name and brand | Holds. Policy r4, section 5, points 2 and 5 say both | Every word of both lists gets one line. A disagreement stops the notes of this perfume, never its name and brand. **The same mistake was in section 7** for the end of a list's permission; corrected too | 5; 6; 7; T22-11, T22-15 |
| **F22-04** | LOW | Allowed signs and comparison not reproducible | Holds, and it is more than a formality: with another language setting of the database the two programs differ | Exact list of 522 signs with SHA-256; version and setting of the database are part of the contract; the test runs on the real database | 4; 9 (T12); T22-05 |

r2 is commit `0759a932a13b841006f77e9390717a04dd425fb3`, SHA-256 `3360e97cb6050aba10b6810c1a3730c5a7747991560a1efb1a7837491144d98b`. Before the publication the revision label in the header was corrected (it still said r1); no other line changed: commit `9e56a90f8caa8a55f69388238238594b6117541a`, SHA-256 `cc774a594a42131b60807a72e88169e77f660616cbe1e27ab1d55a3edc30ef0e`. **Answered is not closed:** the reviewer decides that, [[DPT-PLAN-022_r2_Delta_Review_Request]].
