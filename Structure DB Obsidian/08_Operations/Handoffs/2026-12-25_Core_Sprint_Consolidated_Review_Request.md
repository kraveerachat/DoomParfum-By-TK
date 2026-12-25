---
id: CORE-SPRINT-REVIEW-2026-12-25
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# One review request for ChatGPT: U02, U03 and U04

**ANSWERED on 2026-12-25:** [[2026-12-25_Consolidated_Planning_Review]]. The next request is [[2026-12-25_Core_Sprint_Successor_Review_Request]]. The text below stays as it was sent.

For the Human Owner, who sends it. Written by the author of all texts (Claude Code); **it is not a review.** It replaces two older requests as the thing to send: message 1 of [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]] (policy r3) and the message in `2026-12-25_IMP-APP-01_S16_Consolidated_Review_Handoff`. The details of the second one are still used in parts C and D. Both stay as history.

**The links work after the publication of the named commits.**

## 1. What is asked

| Part | Text | Kind of answer | Size |
|---|---|---|---|
| **A** | Policy for names and brands, **only what changed from r3 to r4** | Planning verdict on r4 | Three changes |
| **B** | Amendment: U03 is accepted in two steps; W-R7 and C-PROV no longer wait for each other; one clause of T39 | Planning verdict | One text, six questions |
| **C** | W-R7 r15, only two corrections | Design verdict | Two findings |
| **D** | Code of U03, by reading: the B-2 correction, and M6-PX in test T11 | Result by reading only | Two comparisons |
| **E** | Storage contract for name and brand | Planning verdict | One text, four questions |

Each part has its own result. **A missing answer to one part does not stop the others.** If time is short: B and A first, because the most depends on them.

**Not asked:** amendment A1 to DATA-02 (a person reviews it, Owner decision R-34); U01 r14; any test with own runs; any security approval; #56.

## 2. Exact versions

| Part | Branch | Commit | SHA-256 of the file |
|---|---|---|---|
| A, new | `docs/dpt-plan-015-live-catalogue-preparation` ([#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)) | `8550fbbd140c0b2bb69f9f476803ef1920888d64` | `3da56a65cd744c3b79be2bc08628b29d7eb05e1aa41b18397f648912f919022d` |
| A, before (r3) | The same | `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c` | `3e9833d9d381bb044e4bb9907f7efbd8856eaec59a2b9ae3958748c4924397cb` |
| B | `plan/p30-u03-acceptance-stages` (new) | `eb0ec509912bb031a1afdcb61fcf7d01aa1fe471` | `d48b7446c2d5e659ddb51b1a3efbc8d5919b7b3c2a506f25c2c551160cdb3313` |
| B, contract it changes (r7) | `main` | `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` | `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| C | `plan/p30-u03-wr7-standalone` ([#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44)) | `27e144bd3d4e78581adccabdf6feafe623c38156` | `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db` |
| D | `feat/p30-u03-disposable-principal` ([#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43)) | B-2: `821ff4181d0bb243342110834106f555e2abaa49`; T11: `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` | – |
| C and D, details | The same branch as D | `03c5975735438ff3bf065ccc0af363c0938c5d73` | `240bf72fba8592e366c7ced34e9ff64077d56a4fb58d0a8e87ec227f8e34110b` |
| E | `plan/dpt-plan-018-storage-contract` (new) | `c5182056450c344b0d37d9331490a6c92238ed82` | `d4c479748b52eb159ec11a67d29ff22047657b371cb351fa5b0dc90e1aae4da5` |

## 3. Who may answer

ChatGPT, **in the existing conversation of this project.** The Owner directed on 2026-12-25 that the review of the policy continues there; this replaces the words "new chat" in decision R-34. The other words of R-34 stay: the earlier involvement is stated openly, and A1 waits for a person.

**To be stated in the answer:**

- "I reviewed revision 2 of the policy, and my findings led to revision 3. I advised on revision 3, and my advice led to revision 4."
- "I advised on the sequence of W-R7 and C-PROV" if that is so.
- "I wrote none of the reviewed texts or code": yes or no.

The advice on r3 reached the author through the Owner's instruction, in summary. **It was never recorded as a verdict,** and it is no verdict on r4.

## 4. Part A: policy r4

[What changed](https://github.com/kraveerachat/DoomParfum-By-TK/compare/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c...8550fbbd140c0b2bb69f9f476803ef1920888d64) (the comparison shows other files too; only `DPT-PLAN-015_U02_Task_Proposal.md` counts) · [r4](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8550fbbd140c0b2bb69f9f476803ef1920888d64/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md)

| No. | Change | Question |
|---|---|---|
| A-1 | Sections 1, 2 and 7: claims are accepted only in U01, identities only in U02; neither is a right or a write | Does any sentence still let one decision stand for another? |
| A-2 | Section 4, "Documents of different dates": four conditions; "last shown" is not "discontinued"; a silent renaming is not detected | Can today's product page still be used to prove an old identity? Are the conditions too strict to be usable? |
| A-3 | Section 9: names and brands (U02-NB) apart from materials and notes (U02-MN). `mint` and `bergamot` have no rule yet | Can "U02-NB accepted" be mistaken for "U02 done"? Is a rule missing that U02-NB itself needs? |
| A-4 | Section 7: condition 6 waits until amendment A1 is in force; the form has a version | Is that the right consequence of DATA-02 as it stands? |
| A-5 | Everything else | Was anything changed that the revision table does not say? |

**If A is good,** the Owner may accept U02-NB as a contract. **It does not accept** A1, a claim (43 DEFER, 3 UNKNOWN, 0 ACCEPT stay), an identity, a right, or a write.

## 5. Part B: two steps for U03

[The amendment](https://github.com/kraveerachat/DoomParfum-By-TK/blob/eb0ec509912bb031a1afdcb61fcf7d01aa1fe471/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_U03_Amendment_Acceptance_Stages.md). Its six questions are in its section 9.

**Please test one point hardest:** the known HIGH finding about the window rule of r7 stays open. The amendment says that this rule is only an operating step for a real login and that no code relies on it, so the code can be judged without it. **Is that true, or is a failed requirement being postponed to make a merge possible?** If the second, the answer has to be `CHANGES REQUIRED`.

## 6. Parts C and D: W-R7 r15 and code by reading

Use parts A1, B1 and B2 of the [S16 handoff](https://github.com/kraveerachat/DoomParfum-By-TK/blob/03c5975735438ff3bf065ccc0af363c0938c5d73/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-APP-01/2026-12-25_IMP-APP-01_S16_Consolidated_Review_Handoff.md): versions, comparisons and questions. **Its part A2 (T39) and its part P (order of the gates) are replaced by part B here.** Its part C, the checks with own runs, stays required and is not asked here.

## 7. Part E: storage contract

[DPT-PLAN-018, r1](https://github.com/kraveerachat/DoomParfum-By-TK/blob/c5182056450c344b0d37d9331490a6c92238ed82/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-018_Storage_Contract_Name_and_Brand.md). Questions Q18-1 to Q18-4 are in its section 12. Q18-4, the change MC-1 of the dependency map, needs an answer of its own. The write role (section 7) also needs a security review by somebody else, before a building task is accepted.

## 8. Answer form

```text
REVIEWER: model and version; the statements of section 3
READ AT:  commits; what could not be opened
NOT RUN:  what you did not execute

A  Policy r4        A-1 to A-5, one line each
                    ACCEPT AS PLANNING / ACCEPT WITH CHANGES / CHANGES REQUIRED
B  Two steps, U03   Questions 1 to 6, one line each; the point of section 5
                    ACCEPT AS PLANNING / ACCEPT WITH CHANGES / CHANGES REQUIRED
C  W-R7 r15         S12-W7-02: CLOSED / NOT CLOSED      S12-W7-03: CLOSED / NOT CLOSED
                    ACCEPT AS DESIGN / ACCEPT WITH FINDINGS / CHANGES REQUIRED
D1 B-2 correction   S13-B2-01, S13-B2-02: CORRECTED BY READING / NOT CORRECTED
                    ACCEPT / ACCEPT WITH FINDINGS / CHANGES REQUIRED (by reading only)
D2 M6-PX in T11     ACCEPT / ACCEPT WITH FINDINGS / CHANGES REQUIRED (by reading only)
E  Storage plan     Q18-1 to Q18-3; Q18-4 (MC-1) with its own result
                    ACCEPT AS PLANNING / ACCEPT WITH CHANGES / CHANGES REQUIRED
FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, file and section, what goes wrong
```

## 9. After the answer

| Part good | Next step | Still open after it |
|---|---|---|
| A | The Owner decides on U02-NB; receipt; #50 | A1 (a person); U01; every identity |
| B | The Owner decides; receipt; merge of the amendment. Formal T39 can then be run for #43 | Every other condition of stage D and all of stage O |
| C | The Owner decides on r15 as a design | PB-1 to PB-3, T45, T47. #44 stays blocked |
| D | Own runs by an eligible person (part C of S16) | B-2, B-3, T46, C-PUBLIC-H, U03 |
| E | After A: the Owner answers P18-1 and P18-2; receipt; merge | The security review of the write role; the building task |

A finding leads to one targeted correction on the same branch, and to a second look at this point only.

## 10. Message

```text
Please review five connected parts of DoomParfum By TK, in our existing conversation.
Read this page first; it names every text by its full commit and contains the questions
and the answer form:

"2026-12-25_Core_Sprint_Consolidated_Review_Request.md"

A  Policy r4 for names and brands: only the changes since r3.
B  Amendment: U03 accepted in two steps; W-R7 and C-PROV; one clause of T39.
C  W-R7 r15: only findings S12-W7-02 and S12-W7-03.
D  U03 code, by reading only: the B-2 correction, and M6-PX in test T11.
E  Storage contract for name and brand (DPT-PLAN-018), with the map change MC-1.

Give a separate result for each part. Say what you read, at which commit, and what you did
not run. State your earlier involvement as section 3 asks. In part B, test hardest whether
a failed requirement is only being postponed.

Do not judge amendment A1. Accept no claim, identity, right, real login or merge. This is
no security approval.
```
