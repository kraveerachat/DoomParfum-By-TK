---
id: CORE-SPRINT-CONSOLIDATED-REVIEW
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, planning, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review by ChatGPT of the five parts for U02, U03 and U04, 2026-12-25

Record of a review that the Human Owner commissioned and handed over. **The text is stored unchanged** beside this note as `2026-12-25_Consolidated_Planning_Review_Original.txt`: 12,826 bytes, SHA-256 `e2d6b559d3c8a67274cc360a5f2bc06dc42db5639a150a6ee3bf193c2368032f`. The author calculated this value from the text as it was pasted; the Owner gave none to compare with. It answers [[2026-12-25_Core_Sprint_Consolidated_Review_Request]].

## 1. Results

| Part | Exact version | Result of the reviewer |
|---|---|---|
| **A**, policy r4, #50 | `8550fbbd140c0b2bb69f9f476803ef1920888d64` | **ACCEPT AS PLANNING, U02-NB only.** A-1 to A-3 CLOSED, A-4 and A-5 ACCEPT. No new blocking finding |
| **B**, two steps for U03, #59 | `eb0ec509912bb031a1afdcb61fcf7d01aa1fe471` | **CHANGES REQUIRED:** B-01 HIGH, B-02 HIGH, B-03 MEDIUM |
| **C**, W-R7 r15, #44 | `27e144bd3d4e78581adccabdf6feafe623c38156` | **REVIEW INCOMPLETE,** no design acceptance. S12-W7-02 and S12-W7-03 NOT CLOSED |
| **D1**, B-2 correction, #43 | `821ff4181d0bb243342110834106f555e2abaa49` | **REVIEW INCOMPLETE.** Independent closure of S13-B2-01 and S13-B2-02 not established |
| **D2**, M6-PX in T11, #43 | `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` | **REVIEW INCOMPLETE,** author evidence preserved |
| **E**, storage plan, #60 | `c5182056450c344b0d37d9331490a6c92238ed82` | **CHANGES REQUIRED:** E-01 HIGH, E-02 MEDIUM, E-03 HIGH, E-04 MEDIUM. Q18-3 ACCEPT |

## 2. What this review is, and what it is not

| Point | State |
|---|---|
| Author of the reviewed work | No |
| Earlier involvement | Yes, stated by the reviewer: findings on policy r2, advice on r3, advice on the order of W-R7 and C-PROV |
| Conversation | Continued, as the Owner directed on 2026-12-25 |
| Versions | The five heads on GitHub were checked, and the files compared by Git blob. The SHA-256 values were not calculated again |
| Tests, database, browser | **None run** |
| Security | No approval. The write role of the storage plan (its section 7) is outside the verdict |
| Private U01 documents, real evidence | Not seen |

**It accepts no claim, identity, right, write, gate or merge, and not amendment A1.** Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 3. What the author did with it

| Finding | Answer | State |
|---|---|---|
| B-01 to B-03 | Amendment r2, `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a` | **Corrected by the author, not reviewed** |
| E-01 to E-04 | Storage plan r2, `d22a561b2d3618e627066181b715105b54b10db5` | **Corrected by the author, not reviewed** |
| C | Nothing changed, as the reviewer asked: no revision only to have a new version | Open. Needs a technical review |
| D1, D2 | Nothing changed. Code and author's evidence stay as they are | Open. Needs a review with own runs |

**Two statements of revision 1 were wrong,** and the review found both: that no code depends on the window rule was given as a conclusion without a check by somebody else, and that DATA-04 is not needed for U04-NB.

The second look is asked for in [[2026-12-25_Core_Sprint_Successor_Review_Request]], only for these corrections.

## 4. Policy r4: what is left before U02-NB is an accepted contract

| Step | Who | State |
|---|---|---|
| Planning review of r4 by somebody who is not the author | Reviewer | **Done,** part A |
| Decision: accept U02-NB as the planning contract | **Owner** | **OPEN** |
| Record the decision in [[Decision_Log]]; then a new line in the decision register and the status in the policy | Agent | Waits for the decision |
| Receipt | – | **None is written.** DPT-PLAN-015 already has its one receipt, from #49 |
| #50 Ready for Review; merge | Owner | Waits for the decision |

A sentence that would be enough: "I accept U02-NB, policy r4 at commit `8550fbbd140c0b2bb69f9f476803ef1920888d64`, as the planning contract for names and brands."

**What it would not do:** it does not accept amendment A1, a claim, an identity, a right, a database write, U02-MN or U02 as a whole. #50 also contains the text of A1. A merge of #50 does not put A1 in force; its own page says so, and it still waits for a person.
