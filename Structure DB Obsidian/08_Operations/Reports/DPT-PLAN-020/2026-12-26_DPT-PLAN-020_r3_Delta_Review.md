---
id: DPT-PLAN-020-S3-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, review, planning, service, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Delta review by ChatGPT: the read service for name and brand, revision 3 (#63)

Record of a review that the Human Owner handed over on 2026-12-26. **The message is stored unchanged** beside this note as `2026-12-26_DPT-PLAN-020_r3_Delta_Review_Original.txt`: 8,934 bytes, SHA-256 `d2615698d148d98542758398d187a04ccc52db4d3b570692b21dbf76b9ab26fe`. The author calculated this value from the text as it was pasted; the Owner gave none to compare with. It answers [[DPT-PLAN-020_r3_Delta_Review_Request]].

## 1. Result

| Point | Result of the reviewer |
|---|---|
| Text | [[DPT-PLAN-020_Read_Service_Name_and_Brand]], r3 at `35204631156e1db6e3c10ce6625f0d2ee5c28c2e` |
| F20-01 to F20-07 | **All seven CLOSED, at the planning level.** F20-01, F20-03: "as a planning finding" |
| Q20-1, Q20-3, Q20-4 | SATISFIED as planning. The sufficiency of the epoch and of the database lock stays with the security review |
| Q20-6 | **NOT SATISFIED,** in one narrow point |
| Q20-7 | Way A, advice only |
| Did r3 weaken Q20-2 or Q20-5? | No |
| **Result** | **CHANGES REQUIRED,** "narrow acceptance-specification correction only" |

| New finding | Severity | Subject |
|---|---|---|
| **F20-R3-01** | MEDIUM | T20-12 mixes the acceptance of the service (U06) with work on the website (U07-B) |

**Remark without a finding number,** under F20-07: a comparison of two answers must leave out values that are made anew for each answer.

## 2. What this review is, and what it is not

| Point | State |
|---|---|
| Reviewer | ChatGPT, GPT-6.2, by its own statement: "I wrote none of the reviewed repository text." A continuing reviewer, not a fresh one |
| Same text | The reviewer calculated the SHA-256 and compared the Git blob, the published head and the base. All agree with the request |
| Not seen by the reviewer | The author's trial files; the frontend's list of open points |
| **Not run** | The trial, tests of U03, U05, U06, PostgreSQL and the website, a security assessment |
| Security | **No approval.** That still needs a technical reviewer |

**It accepts no** P20-1, P20-2, amendment, building, claim, identity, right, publication or merge. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 3. What the author did with it

- **The finding holds.** Checked against SUS-1, LO-11 and section 9, DPT-PLAN-017, section 4.3, and the website's reader on `main`. T20-12 meant the results that the shared cases list for today's website, and did not say so. Those are the results that U07-B has to change.
- **The same mix stood in three more places:** the merged tests APP03-T48, T52 and T56, which section 13 names as its source, speak of both sides.
- Both are answered in **r4**, `64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`: T20-12 checks bytes, code and status of the service; the website's part is carried forward to U07-B as T20-W1 to T20-W11. **Answered is not closed:** [[DPT-PLAN-020_r4_Confirmation_Request]].
- **The remark is taken over** in section 3 and T20-01.
- **Way A has its own text,** DPT-PLAN-021, on its own branch, with its own review. The Owner decides.
- As asked, no trial was repeated.
