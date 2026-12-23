---
id: DPT-PLAN-015-REVIEW-SET
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../README.md"
---

# Reviews: what is answered, and what to send to whom

For the Human Owner, who sends the messages, and for the reviewers. Written by the author (Claude Code). **It is not a review, and the author has contacted no reviewer.**

| No. | Review | Exact version | Reviewer | State |
|---|---|---|---|---|
| 1 | Second reading of V1.2 (ACC48) | Code `1f54af8` | ChatGPT | **ANSWERED** 2026-12-23: ACCEPT WITH FINDINGS. **Merged by the Owner** on 2026-12-23 |
| **2** | Localized 404, **revision 5** (L1) | `3c0a796` | A non-author. The reader of revision 4 may continue | **ANSWERED** 2026-12-23 by ChatGPT: READY FOR OWNER DECISION L1. The Owner chose option R for planning and **merged #51** on 2026-12-23. Nothing to send |
| **3** | Identity policy, revision 3 (U02-R) | `6543af4` | **A fresh non-author. Required by the Owner** | **PENDING,** no reviewer appointed |
| **4** | Amendment A1 to DATA-02 (ED1) | `3fbc530` | The same as for 3; separate verdict | **PENDING,** no reviewer appointed |
| **5** | Data rules of U01 r14 (U2) | Two private files | A model of another family, or a person | **PENDING.** The Owner has not allowed the hand-over |
| **6** | Plan for the pages without mock data | r2 `7ed0f7a`; now r3 `07b1fa4` | A non-author; the reader of r2 may continue | r2 **ANSWERED** 2026-12-23 by ChatGPT: READY WITH CHANGES. **Second check of r3 PENDING.** [Draft #55](https://github.com/kraveerachat/DoomParfum-By-TK/pull/55) |
| **7** | Rules for sprints | r4 `b99a976`; now r5 `a9cbf5f` | A non-author; the reader of r4 may continue | r4 **ANSWERED** 2026-12-23 by ChatGPT: READY WITH CHANGES. **Second check of r5 PENDING.** [Draft #54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54) |

**Fresh** means: a new session without earlier conversation, memory or notes about this project. For 3 and 4, **a person, or a model that is neither Claude nor ChatGPT, is the cleanest choice**, because Claude wrote both texts, and ChatGPT read r2 and suggested the idea behind A1. If the Owner prefers a new ChatGPT session, the answer must state this, and the Owner decides whether it counts.

Every answer goes to the Owner unchanged. None of these reviews is a security review, satisfies G-IND, accepts a claim or allows a merge. All links open; checked on 2026-12-23.

## 1. V1.2: answered

The reader supported V12-A01, A03, A04, A07, A08 and A10, and found that the language switch without JavaScript, together with filters and order, was not fully shown. The author checked it: 40 of 40 in Chrome and in Edge. The [record and evidence](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8b001e6a82c605bc3b3ea055330c6469482bb099/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-WEB-03/2026-12-23_IMP-WEB-03_Second_Reading_and_Focused_Check.md) and the one receipt are on `main` since the merge of #48 on 2026-12-23.

## 2. Localized 404, revision 5: answered

ChatGPT, continued session, documents only: no planning conflict left. The Owner decided that no extra sentence about the redirect is added, because it would be an assurance nobody has checked; the existing rules and H-2 stay. Record and receipt are on `main` since the merge of #51 (`902cf08`). The rest of this section is kept as the request that was sent.

| Read | Link |
|---|---|
| What changed, questions and answer form | [Final check](https://github.com/kraveerachat/DoomParfum-By-TK/blob/f5d89665c6303a120d55c37d219eecd30cb947d4/Structure%20DB%20Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-23_DPT-PLAN-011_LR08_r5_Final_Review.md) |
| Amendment r5, section 5.1 | [`3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_SUS1_Amendment_LR08_Localized_404.md), SHA-256 `13b8a9373584f2fbbcc3314d45da5082fa53e4b4b7aa46bf0d449d444789192e` |
| Accepted contract r8, not edited | [On `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8.md), SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |

```text
Please make the final planning check of revision 5: how a missing record of
DoomParfum By TK is answered with a localized 404. Only section 5.1 has new wording.
Start with the final check page (link in section 2 of the handoff set), answer its
questions 1 to 3 and use its form. Please also answer question 4: r8 section 9 forbids any
echo of the reference. Section 5.1 states this for the 404 page; for the redirect it
follows only from LR-06 (a) with section 10A. Is that enough, or should LR-03 say it openly?
Option R is the Owner's preferred direction, not a final approval. Do not judge H-1 and
H-2; they belong to a specialized security review.
```

## 3 and 4 together: one package

**Send this message:** [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]]. It leads to the [review package](https://github.com/kraveerachat/DoomParfum-By-TK/blob/cd1492c0dd7fbc30637f4acbc836e76d0190c30a/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-015_U02_A1_Combined_Review_Package.md), published on 2026-12-23, which covers policy r3 and amendment A1 with **two separate verdicts**. The next two sections stay as background.

## 3. Identity policy, revision 3

| Read | Link |
|---|---|
| **Start here:** the policy in one minute, how the numbers belong together, questions R1 to R7, answer form | [Review request](https://github.com/kraveerachat/DoomParfum-By-TK/blob/44198f37b4290cc1bd7b8eaa942ac7e0d144ece2/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U02_Planning_Review_Handoff.md) |
| Policy r3 | [`6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md), SHA-256 `3e9833d9d381bb044e4bb9907f7efbd8856eaec59a2b9ae3958748c4924397cb` |

```text
You are asked for an independent planning review. Use a fresh session.
Read the review request (link in section 3 of the handoff set) and the policy at commit
6543af45a37f6fa6c6dc7e26bc2b6dddc065717c.
Answer R1 to R7 and use its answer form. Judge the policy with DATA-02 as it stands.
Accept no perfume and no claim.
```

## 4. Amendment A1 to DATA-02

| Read | Link |
|---|---|
| **Start here:** three findings that must not be mixed up, effect on the catalogue, why a merge of #50 does not activate it | [Review request](https://github.com/kraveerachat/DoomParfum-By-TK/blob/44198f37b4290cc1bd7b8eaa942ac7e0d144ece2/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_DATA-02_A1_Review_Handoff.md) |
| Amendment A1, r1, with D1 to D6, N1 to N8 and the form | [`3fbc530dfdfc956d50a5442278798d1c3a36053b`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3fbc530dfdfc956d50a5442278798d1c3a36053b/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition.md), SHA-256 `871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e` |
| DATA-02 as accepted, section 15.2 | [Decision register on `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md) |

```text
You are asked for an independent planning review. Use a fresh session.
Read the review request (link in section 4 of the handoff set), then amendment A1 at commit
3fbc530dfdfc956d50a5442278798d1c3a36053b,
and compare it with DATA-02, section 15.2. Answer D1 to D6, try the cases N1 to N8 on
paper, and use the form in section 10 of the amendment. It is not in force.
Accept no perfume, claim or right.
```

## 5. U01 r14: ready, nothing is handed over

**Private, held by the Owner:** contract r14, SHA-256 `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3`, and Gate Package r14, SHA-256 `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92`. Both hashes were computed again on 2026-12-23 and match. The private folder has a start page with the message for the reviewer, and a manifest of exactly these two files. **Nothing is sent or uploaded before the Owner separately and explicitly allows it.**

| Public input | Link |
|---|---|
| Start page for the reviewer, answer form | [Handoff](https://github.com/kraveerachat/DoomParfum-By-TK/blob/44198f37b4290cc1bd7b8eaa942ac7e0d144ece2/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U01_Planning_Review_Handoff.md) |
| Questions G1 to G11 | [Package](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b5dc206527fe46502e0586083a1a3f1d584b927c/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U01_Planning_Review_Package.md) |
| The 46 claims | [Field review packet](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/03_Data/Post_PR30_Canonical_Field_Review_Packet.md), [register](https://github.com/kraveerachat/DoomParfum-By-TK/blob/44198f37b4290cc1bd7b8eaa942ac7e0d144ece2/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Claim_Review_Register.md) |
| Retrieval of all five records | [Result](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b5dc206527fe46502e0586083a1a3f1d584b927c/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Retrieval_R_CSV_Result.md) |
| Evidence for the first perfume, in four kinds | [First record](https://github.com/kraveerachat/DoomParfum-By-TK/blob/44198f37b4290cc1bd7b8eaa942ac7e0d144ece2/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_First_Record_Owner_Review.md) |

A review with the public part alone would not count, because G1 to G11 ask about the private contract. ChatGPT may do this review if it states two things: it reviewed r12 and r13, and it has given planning advice since.

**To allow it, the Owner would write, for example:** "I allow the hand-over of contract r14 and Gate Package r14, with the two hashes above, to ChatGPT for the planning review only."

## Two more reviews: DPT-PLAN-016 and the rules for sprints

Both belong to their own PRs. The first review is answered; the original stands unchanged on both branches as `2026-12-23_PR54_PR55_Bounded_External_Review_Original.txt`, SHA-256 `dbc5012fe47ab29a26cc1f7c83ca30ffdb16bfbf8e605ca8fc9c706fcc352d57`. **It did not look at policy r3, A1 or U01.** For the second check, each branch has one page with only the changed parts, the answers and the message: `DPT-PLAN-016_r3_Successor_Review_Package` ([#55](https://github.com/kraveerachat/DoomParfum-By-TK/pull/55)) and `DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package` ([#54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54)), local until the next publication.

## 6. After the answers

| Review | If the result is good | Still open then |
|---|---|---|
| 1 | Done and merged | Security check before live or shared use; WEB-01 in U07 |
| 2 | Done and merged: L1 = R, as an accepted plan only | H-1, H-2, UP-G1; the live 404 stays blocked |
| 3 | The Owner decides about the policy | U01, a second person (P2), every record |
| 4 | The Owner accepts or rejects A1 in writing; then a separate merge with the register entry | The same as for 3 |
| 5 | The security review of r14 can be commissioned | G-IND, Q-F, BatchA, DATA-01, DATA-04, SEQ-01 |
| 6 | After the second check: receipt, then the Owner merges the plan; then building may start as a task of its own | The Owner's look at the pages; every condition for real data |
| 7 | After the second check: the text goes into both rule files when the Owner says so, receipt, the Owner's merge | – |
