---
id: DPT-PLAN-017-R1-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: superseded
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, read-contract, test-cases, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-017 revision 1: request for an independent planning review

> **Superseded on 2026-12-25. Do not send this message.** Revision 1 was assessed by ChatGPT (READY WITH CHANGES). The answers and the new message are in [[DPT-PLAN-017_r2_Findings_Response]]. The text below is kept as history.

For the Human Owner, who sends it, and for the reviewer. Written by the author (Claude Code); **it is not a review.** State: **PENDING**, no reviewer appointed.

## 1. What to read

| | Document | Exact version |
|---|---|---|
| **1** | [The plan, r1](https://github.com/kraveerachat/DoomParfum-By-TK/blob/5adddcca432c024a7071e047e697c31efaef0a80/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan.md), Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) | Commit `5adddcca432c024a7071e047e697c31efaef0a80`, SHA-256 `243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297` |
| **2** | [The contract READ-1 and its limits](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_First_Readonly_Web_Slice_ADR.md), only the sections "Strict proposed read transport" and "Numeric budget policy" | `main` `b424475`, SHA-256 `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5` |
| 3 | [The Owner's acceptance](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md), section 2, APP-05 and APP-06 | `main`, SHA-256 `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def` |
| 4 | [How the website uses it](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-014_Mock_Catalogue_V1_2_Plan.md), sections 5 and 6 | `main`, SHA-256 `4e120345731a01fe5a104a8f4c93913238bd97126d2f7a8a4a7d4d150c5bc44f` |
| Optional | The website's [validator](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/web/src/read/validate.ts), [reader](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/web/src/read/reader.ts) and [present tests](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/web/tests/read-contract.test.ts) | `main` `b424475` |

Document 2 still calls itself "proposed" in its first lines. Document 3 accepted it later, **as a design only.** Its text was not edited.

## 2. The cases at a glance

| Group | Number | What it holds | Expected |
|---|---:|---|---|
| C-01 to C-09 | 9 | Lists: empty, partly missing, full, Thai, limits, `unavailable` | Accept |
| P-01 to P-07 | 7 | Details: full, name and brand only, empty note list, limits, `unavailable` | Accept |
| E-01 to E-10 | 10 | The eight errors; two malformed ones | A fixed public result |
| X-01 to X-24 | 24 | Lists that must be refused | Temporarily unavailable, no partial page |
| Y-01 to Y-10 | 10 | Details that must be refused | The same |
| D-01 to D-06 | 6 | The contract refuses, the website accepts today | Both results are kept |
| B-01 to B-12 | 12 | Paging, search, empty states, hidden record, over 24 invented records | Section 6 of the plan |

**Ordinary behaviour, in short:** an empty catalogue, a search without result, a missing record, an old page and a failed service are five different states. A failure never looks like an empty catalogue. A hidden record is answered like one that does not exist. A note list is never called complete.

**Acceptance:** T17-01 to T17-10, section 9 of the plan. They belong to the later building task and are NOT RUN.

## 3. Open decision P17-1

READ-1 names the searched fields, but not how letters are compared. **Proposed:** part of a name or house, without regard to large and small letters, with Unicode forms made equal (NFKC), as in the mock today. Consequence: `café` is found in both spellings, `cafe` without accent does not find it, and `%` or `_` are ordinary characters. The reviewer may advise; **the Owner decides.**

## 4. What the author could not verify

- The author's trial, 66 of 66, ran in a temporary folder that was not kept. **It cannot be repeated from the repository.** It is no evidence of acceptance.
- **Claude Code wrote the website's validator, the plan and the trial.** The trial shows that the list fits the website. It does not show that the website or the list fits READ-1. That is the main question of this review.
- For **X-15** (the same record twice) and **X-18** (an empty page that announces a next page) the author found no sentence in READ-1 that says so directly. The website refuses both.
- B-01, B-02 and B-10 to B-12 were not run. No service exists that could run them.
- Two questions are left to the plan of U06 (section 8 of the plan): one form for "not available", and a page over 64 KiB.

## 5. Message for the reviewer

```text
You are asked for an independent planning review of DoomParfum By TK. Documents only.
Please use a fresh session. You must not have written the plan.

THE PLAN: DPT-PLAN-017 revision 1, shared READ-1 test cases (Draft PR #57)
https://github.com/kraveerachat/DoomParfum-By-TK/blob/5adddcca432c024a7071e047e697c31efaef0a80/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan.md
SHA-256 243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297

THE CONTRACT: sections "Strict proposed read transport" and "Numeric budget policy"
https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_First_Readonly_Web_Slice_ADR.md
Accepted by the Owner as a design only, APP-05 and APP-06, section 2 of
https://github.com/kraveerachat/DoomParfum-By-TK/blob/b4244759a119996c317bcbb5122ff4a6118e6ff4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md

If the plan and the contract differ, the contract is right.

QUESTIONS
Q1  Does the expected result of each case follow from the contract? Please name every
    case that does not. For X-15 and X-18 the author found no direct sentence.
Q2  Are D-01 to D-06 real differences, and is recording them without repair enough?
    D-04 is a link that could lead back to our own website.
Q3  Is an ordinary case missing that a Python service could easily get wrong?
Q4  Are the five states of section 3 separated in every case?
Q5  P17-1: is the proposed text comparison sensible? Advice only; the Owner decides.
Q6  Can T17-01 to T17-10 be checked, and do they stay inside the two allowed places?
Q7  Section 8: are the two questions for U06 rightly left open, or do they block this plan?

RESULT: READY | READY WITH CHANGES | NOT READY
For each finding: number, blocks / should change / note, section, reason, proposed words.

PLEASE STATE
Your model and version, or your name; whether the session is fresh; earlier advice to
this project; what you read and at which commit; what you could not check.
This is not a security review. It approves no building, publication or merge, and it
accepts no perfume, claim or right.
```

## 6. After the answer

The answer goes to the Owner unchanged. Findings are corrected in the same PR. Then the Owner answers P17-1, the one receipt is written, and the Owner merges. **IMP-READ-01 starts only after that.** Until then there is no receipt and no implementation.
