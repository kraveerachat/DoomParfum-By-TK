---
id: DPT-PLAN-017-R2-RESPONSE
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, read-contract, test-cases, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-017 revision 2: answers to the planner findings

Written by the author (Claude Code). **It is not a review and closes no finding.** The planner has checked revision 2; its result and revision 3 are in section 8. Sections 1 to 7 stay as they were sent. This page replaces [[DPT-PLAN-017_r1_Review_Handoff]].

## 1. What was received

An assessment by ChatGPT of revision 1, given to the author by the Human Owner on 2026-12-25 as part of the sprint instruction.

| Item | Value |
|---|---|
| Plan read | r1, `5adddcca432c024a7071e047e697c31efaef0a80` |
| Contract and decision register read | `b4244759a119996c317bcbb5122ff4a6118e6ff4` |
| Result | **READY WITH CHANGES,** preliminary |
| Its own limits | Existing project conversation, not a fresh session; documents only, through GitHub; no runtime test; no security approval; no substitute for a mandatory independent acceptance |

## 2. Versions

| | Commit | SHA-256 of the plan |
|---|---|---|
| r1 | `5adddcca432c024a7071e047e697c31efaef0a80` | `243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297` |
| **r2** | `104e85a5962712401b33416458605bd8d4993040` | `530292a173b7d3ec38b75f297b86ecb2c9be398bad13151110b7f39cbc6f9058` |

The contract is unchanged: SHA-256 `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5`.

## 3. Findings and answers

| Finding | Accepted? | What r2 does | Where |
|---|---|---|---|
| **F17-01** Rules of READ-1 and additional rules are mixed | Yes | Every case has a mark: **R** (READ-1 says it, with the place), **F** (follows from two statements) or **Z** (additional, proposed here). **X-15 and X-18 have no sentence in READ-1; they are Z.** The author's check found two more of this kind, X-16 and X-17. X-02, Y-01, Y-03, D-01 and D-04 are F | 4.1 to 4.5 |
| Is a separate Owner decision necessary? | – | **No.** The four rules only narrow an answer that READ-1 already allows, change nothing in the website, and U06 may drop one with a reason. They are accepted with this mark by the merge, not silently | 4.5 |
| **F17-02** D-06 is called a difference although READ-1 allows empty fields | Yes | D-06 is no difference and gets the new number **S-01**: contract form `accept`, website `ok`, and separately the duty of the service to send a required credit or make the field `unavailable`. D-01 to D-05 stay: contract `refuse`, website accepts today. No change of the website | 5.1, 5.2, T17-03 |
| **F17-03** Boundary cases and requests are not exact enough | Yes | One complete standard request for each operation, deviations in every row; characters and bytes defined; one reason only for each refusal; three separate size limits with a case at the limit and one byte more; for a missing origin value "null", not "missing" | 4.1 to 4.4, 7 |
| **F17-04** Sections 6 and 10 and T17-04 disagree | Yes | Three kinds: *Text*, *Complete*, *Service*. The text comparison covers **B-04 to B-09 only.** B-01, B-02, B-03, B-10, B-11 and B-12 **were not run** and are only checked for completeness (new T17-11); r1 wrongly counted B-03 and B-12 among the searches in T17-04 | 6, 9, 10 |
| **F17-05** Choices of U06 must stay open | Yes | The recommendation "use the error code" is withdrawn. Both points are PENDING, with the reason why no case decides them. What READ-1 already decides is listed beside them. **They do not block IMP-READ-01** | 8 |
| **P17-1** Search comparison | – | **OPEN.** No recorded answer of the Owner was found in any branch. The planner recommends yes. r1 said that the merge answers it; r2 asks for an answer in words | 6 |

## 4. Changes the author added

| Change | Reason |
|---|---|
| Four more answers, 70 instead of 66: C-10 (search without result), P-08 and Y-11 (detail limit), E-11 (error limit) | Without them two of the five states had the same case, and two of the three size limits had no case |
| Note at the errors: SUS-1 r8, section 9, gives five codes a view of their own on the live pages | Today the website shows them all as "temporarily unavailable". Without the note, the test would look like a rule for U07-B |
| X-16 asks for one record and gets one | Otherwise it would also have been a short page with a next page, the open point of U06 |
| Example of a list that is too large: only one, measured again | The number "19 records" of r1 depends on the content and is withdrawn |
| T17-05: the fifth state is checked as a public result, not as a page | A test without a browser cannot show the 404 page |

## 5. Which review is still necessary

**One check of revision 2 by a non-author.** The rules on `main` ask for the Owner's review and merge of a planning PR (`DEVELOPMENT_WORKFLOW.md` §3.2, step 8); the check by a non-author is a condition that this task set for itself. No accepted rule asks for a **fresh** session here: that word stood only in the author's r1 message and is withdrawn, because the Owner keeps the coordination in the existing conversation. **ChatGPT is eligible:** it did not write the plan. It states that its findings shaped r2.

It is no security review; none is required. This changes nothing for policy r3, amendment A1, U01 or U03, which keep their own conditions.

## 6. Message for the check

It can be sent after revision 2 is on GitHub.

```text
Please check revision 2 of DPT-PLAN-017 (Draft PR #57) against your findings on
revision 1. Delta check, documents only.

Answers and changes, start here: DPT-PLAN-017_r2_Findings_Response
Plan r2: commit 104e85a5962712401b33416458605bd8d4993040
https://github.com/kraveerachat/DoomParfum-By-TK/blob/104e85a5962712401b33416458605bd8d4993040/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan.md
SHA-256 530292a173b7d3ec38b75f297b86ecb2c9be398bad13151110b7f39cbc6f9058
Contract, unchanged: main b4244759a119996c317bcbb5122ff4a6118e6ff4

1. F17-01 to F17-05: CLOSED or NOT CLOSED for each, with the reason.
2. Is a case marked R that READ-1 does not say in words? Please name it.
3. Do you agree that X-15 to X-18 need no separate Owner decision (section 4.5)?
4. The author's additions (section 4 of the answers): agree or not.
5. New findings only about changed parts: number, blocks / should change / note, words.

RESULT: READY | READY WITH CHANGES | NOT READY
Please state your model, that this continues an earlier conversation, your earlier
advice, what you read and at which commit, and what you could not check.
It approves no building, publication or merge, and it is not a security review.
```

## 7. From here to the start of building

1. The Owner allows the publication of revision 2.
2. ChatGPT checks it. Findings that remain are corrected in #57.
3. The Owner answers P17-1 in words, for example: "P17-1: yes, compare as in the mock today."
4. The author writes the one receipt, records both answers, and #57 becomes Ready for Review.
5. The Owner merges #57.

**Then IMP-READ-01 starts at once, without a further question:**

| Step | What |
|---|---|
| 1 | Check that #57 is MERGED; note the merge commit and that the plan on `main` is the checked revision |
| 2 | Worktree `.local/worktrees/imp-read-01`, branch `test/imp-read-01-shared-read-1-test-cases`, from the newest `main`; task note, state IN PROGRESS |
| 3 | Run the existing unit tests, type check and lint once, unchanged, as the starting point |
| 4 | Write `web/tests/read-1-cases.test.ts` first and see it fail without files |
| 5 | `web/tests/read-1-cases/`: 70 answers, `cases.json`, `catalogue.json`, `README.md`; then the tests pass |
| 6 | Counter-tests T17-06; names and addresses T17-07 |
| 7 | All tests, type check, lint and the three builds in the container (`mock`, `live`, and `nodata` if #56 is merged by then); search in the finished images T17-09; allowed files T17-10 |
| 8 | Records, review handoff, publication packet. The PR stays Draft until a non-author has reviewed it |

## 8. Check of revision 2, and revision 3

**Received on 2026-12-25 through the Human Owner:** ChatGPT (GPT-6.2 by its own statement), existing conversation, documents only, plan r2 at the hash of section 2. Result: **READY WITH CHANGES.** F17-01 to F17-05 are **CLOSED, 5 of 5,** by the reviewer. No design blocker. X-15 to X-18 need no separate Owner decision; the additions of section 4 are supported. The reviewer ran no test, could not read local commits, and approves no building, publication or merge.

| Finding | Correction in r3 | Where | State |
|---|---|---|---|
| **F17-R2-01** An additional rule could be read as a refusal by READ-1 | Three results that are never merged: `contract` (`accept`, `refuse`, `not_stated`), `additional_rule` (`refuse` or null), `website`. X-15 to X-18, and only they, are `not_stated` with an additional rule | 4.4, 7, T17-03 | **CLOSED** by the reviewer |
| **F17-R2-02** "Refers only to existing records" contradicts B-11 | Only **expected** records must exist. An absent or malformed id in a request is valid input of a negative case and is marked | 6, T17-11 | **CLOSED** by the reviewer |

One entry is no finding: section 6 now says that the Owner answered P17-1 with yes.

**r3:** commit `62a1a63cb2973bd38a24887e141352ed091aeaaf`, SHA-256 `a7132c42b8e4fda1564b8c18a1e99d85c86b7ed13b1b891643820c2dc0bff86f`. 10 lines added, 8 removed. The lines of all 70 answers and 12 behaviour cases are identical to r2; eleven criteria as before; READ-1 and code unchanged. The trial was not repeated, because no answer, request or result changed.

**Two notes of the reviewer without a change of the plan,** for IMP-READ-01: every complete request in `cases.json` includes its `schema` key, as READ-1 demands; and the numbers of records in B-01 and B-02 are derived from the invented catalogue, they are no quotation of READ-1.

**Confirmation on 2026-12-25, same reviewer, documents only: READY** for exactly this hash. 7 of 7 findings closed. The reviewer applied the difference to the published r2 and got the same hash; it did not read the local commit and ran no test.

**Still necessary:** one publication and the Owner's merge. Receipt: [[2026-12-25_013015_DPT-PLAN-017_Shared_READ-1_Test_Cases_Planning]]. Then the steps of section 7.
