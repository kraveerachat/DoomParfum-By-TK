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

# Five reviews: what to send to whom

For the Human Owner, who sends the messages, and for the reviewers. Written by the author (Claude Code). **It is not a review, and no reviewer has been contacted.**

| No. | Review | Exact version | Reviewer | Can it start? |
|---|---|---|---|---|
| **1** | Second reading of V1.2 (ACC48) | Code `1f54af8` | A non-author. The reader of 2026-12-23 may continue | **Yes** |
| **2** | Localized 404, revision 4 (L1) | `071e1cb` | A non-author. The reader of revision 3 may continue | **Yes** |
| **3** | Identity policy, revision 3 (U02-R) | `6543af4` | **A fresh non-author. Required by the Owner** | **Yes**, once the person or model is chosen |
| **4** | Amendment A1 to DATA-02 (ED1) | `3fbc530` | The same as for 3; separate answer | After its publication, or with the local copy |
| **5** | Data rules of U01 r14 (U2) | Two private files | A model of another family, or a person | **No.** The Owner has not allowed the hand-over |

**Fresh** means: a new session without earlier conversation, memory or notes about this project. For 3 and 4 there is one more point: ChatGPT read r2 and suggested a narrower identity without an edition claim, and A1 builds on that idea. **A person, or a model that is neither Claude nor ChatGPT, is therefore the cleanest choice.** If the Owner prefers a new ChatGPT session, the answer must state this earlier part, and the Owner decides whether it counts.

Every answer goes to the Owner unchanged. None of these reviews is a security review, satisfies G-IND, accepts a claim or allows a merge.

## 1. V1.2: six files and three tests

| Read | Link |
|---|---|
| The nine files | Table below, all at `1f54af83276ca871594c402473c6a69fa2ff3080` |
| Criteria V12-A01 to A17 | [Plan, section 15](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-014_Mock_Catalogue_V1_2_Plan.md) |
| Why this reading is needed | [Acceptance decision](https://github.com/kraveerachat/DoomParfum-By-TK/blob/a5a950f5f5af704d8dff345e27c5436b0609142b/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-WEB-03/2026-12-23_IMP-WEB-03_Acceptance_Decision_and_Second_Reading.md) |
| Optional, for the Owner on the running demo | [Checklist, 29 lines](https://github.com/kraveerachat/DoomParfum-By-TK/blob/a5a950f5f5af704d8dff345e27c5436b0609142b/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-WEB-03/2026-12-22_IMP-WEB-03_Functional_Review_Checklist.md) |

| File in `web/` | Lines | SHA-256 |
|---|---:|---|
| [`src/server/catalogue-state.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/server/catalogue-state.ts) | 108 | `35d386950b3dcc5591f6cb1ae655c21231284e53c0a342bf99392320c7b3dd70` |
| [`src/server/page-handles.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/server/page-handles.ts) | 54 | `bb846c1ac4f1076854d5374261eacd1b95c75d3c70332542c82b6caf9797a527` |
| [`src/server/search-form.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/server/search-form.ts) | 67 | `953feb91ac274ae6c1a1de792158cdd220601816bb50cbca53951c3b414ffffa` |
| [`src/app/catalogue-search/route.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/app/catalogue-search/route.ts) | 13 | `c2f834471d872f442ba06594bc446066471b1931237f6d5d29a5eee63c0dcdd4` |
| [`src/mock/cursor.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/mock/cursor.ts) | 35 | `2d0d024223ddfd4ad87c67976cf0b06e9235fc3243d2483f3351723a69b23666` |
| [`src/read/validate.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/src/read/validate.ts) | 243 | `bac4bda5d69c1575adf7ec380e3a062ebb9c3a4710b9545770991291d15f68bc` |
| [`tests/catalogue-state.test.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/tests/catalogue-state.test.ts) | 196 | `5ce3eff28be084c491ce9bfb95880085a204d8e2cbf3fe5d73416b515e352eb3` |
| [`tests/mock-catalogue.test.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/tests/mock-catalogue.test.ts) | 163 | `a2fb4362a8f525470e4d75e7fe506792dc273ca2698f530f8d76086bcb0ccfbd` |
| [`tests/read-contract.test.ts`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/web/tests/read-contract.test.ts) | 144 | `3e21524c0bf1285742b16795bb29729a72eb11ebcf6f013d2fb29f12f1ddd8f5` |

```text
Please read nine files of the public repository kraveerachat/DoomParfum-By-TK
at commit 1f54af83276ca871594c402473c6a69fa2ff3080, folder web/.
Ordinary function only, no security review. Links and hashes: section 1 of the handoff set.
  src/server/catalogue-state.ts   src/server/page-handles.ts   src/server/search-form.ts
  src/app/catalogue-search/route.ts   src/mock/cursor.ts   src/read/validate.ts
  tests/catalogue-state.test.ts   tests/mock-catalogue.test.ts   tests/read-contract.test.ts
The criteria:
  A01 every result passes a strict check; a changed answer fails it
  A03 paging shows all 48 records once in each order; no total is shown
  A04 a wrong, foreign or old page handle shows "page expired", never other items
  A07 a function that the reader does not offer shows no control
  A08 a wrong filter shows "This filter is unavailable" with Reset, in both languages
  A10 every invented record is marked as invented; forbidden values are rejected
  A11 the language switch keeps filters and order, drops handle and search text
1. Do the six source files do what A03, A04, A07, A08 and A11 ask for?
2. Do the three test files really check A01, A03, A04, A07, A08, A10 and A11?
   Name every test that could pass although the behaviour is wrong, and every gap.
3. List anything for a security reviewer separately, without judging it.
Per criterion: CONFIRMED BY READING | NOT CONFIRMED | NOT CHECKED, with file and line.
REVIEWER, DATE:            WROTE ANY PART: yes | no      EARLIER INVOLVEMENT:
NOT RUN:
RESULT: ACCEPT | ACCEPT WITH FINDINGS | CHANGES REQUIRED
```

Browser behaviour, for example A11 without scripts, is tested in other files and is not part of this reading.

## 2. Localized 404, revision 4

| Read | Link |
|---|---|
| Amendment r4, sections 3 to 6 | [`071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_SUS1_Amendment_LR08_Localized_404.md), SHA-256 `d9e995e7c4f1dfcc9a6d8c2ce4829f0d4aabd672766ae6f0b8cc7c9d85cd2315` |
| Questions and answer form | [Delta review](https://github.com/kraveerachat/DoomParfum-By-TK/blob/2e169cfb53c06735375e856c99e614d17a115564/Structure%20DB%20Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-23_DPT-PLAN-011_LR08_r4_Delta_Review.md) |
| Accepted contract r8 | [On `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8.md), SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |

```text
Please check revision 4 of a planning text for DoomParfum By TK: how a missing record
is answered with a localized 404. Start with the delta review (link in section 2 of the
handoff set). Answer its questions 1 to 4 and use its answer form.
Option R is the preferred direction of the Owner, not a final approval.
Do not judge H-1 and H-2; they belong to a specialized security review.
```

## 3. Identity policy, revision 3

| Read | Link |
|---|---|
| Policy r3 | [`6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md), SHA-256 `3e9833d9d381bb044e4bb9907f7efbd8856eaec59a2b9ae3958748c4924397cb` |
| Questions R1 to R6 and answer form | [Review request](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U02_Planning_Review_Handoff.md) |
| Order of the work, sections 3 to 5 | [Expansion plan](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Catalogue_Expansion_Plan.md) |
| Findings on r2, best read last | [Unchanged report](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-23_PR48_PR50_PR51_Bounded_External_Review_Original.txt), section 4 |

```text
You are asked for an independent planning review. Use a fresh session.
Read the review request (link in section 3 of the handoff set) and the policy at commit
6543af45a37f6fa6c6dc7e26bc2b6dddc065717c.
Answer R1 to R6 and use its answer form.
For your information: after this version the Owner chose option B in section 8 as the
direction. It is not in force. The amendment itself is a separate review (number 4).
Accept no perfume and no claim.
```

## 4. Amendment A1 to DATA-02

| Read | Binding |
|---|---|
| Amendment A1, r1 | [`3fbc530dfdfc956d50a5442278798d1c3a36053b`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3fbc530dfdfc956d50a5442278798d1c3a36053b/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition.md), SHA-256 `871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e`. **The link opens only after the next publication** |
| DATA-02 as accepted, section 15.2 | [Decision register on `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md) |
| Policy r3, section 8 | [`6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md) |

```text
Please review a proposed change to one accepted design rule, DATA-02.
Read amendment A1 and compare it with the accepted wording (links in section 4 of the
handoff set). Answer D1 to D6, try the cases N1 to N8 on paper, and use the form in
section 10 of the amendment. Use a fresh session. The amendment is not in force.
```

## 5. U01 r14: inputs are ready, nothing is handed over

**Private, held by the Owner:** contract r14, SHA-256 `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3`, and Gate Package r14, SHA-256 `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92`. They lie ready with a start page, the message to the reviewer and a list of hashes. **They are not sent or uploaded before the Owner separately and explicitly allows it.**

| Public input | Link |
|---|---|
| Start page and answer form | [Handoff](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U01_Planning_Review_Handoff.md) |
| Questions G1 to G11 | [Package](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_U01_Planning_Review_Package.md) |
| The 46 claims | [Field review packet](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/03_Data/Post_PR30_Canonical_Field_Review_Packet.md), [register](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Claim_Review_Register.md) |
| Retrieval of all five records | [Result](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Retrieval_R_CSV_Result.md) |
| One record as an example | [First record](https://github.com/kraveerachat/DoomParfum-By-TK/blob/8d42f307c2494be27559f5c48e88625d91b0dd3f/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_First_Record_Owner_Review.md) |

A review with the public part alone would not count, because G1 to G11 ask about the private contract. ChatGPT may do this review if it states two things: it reviewed r12 and r13, and it has given planning advice since.

**To allow it, the Owner would write, for example:** "I allow the hand-over of contract r14 and Gate Package r14, with the two hashes above, to ChatGPT for the planning review only."

## 6. After the answers

| Review | If the result is good | Still open then |
|---|---|---|
| 1 | One final receipt for V1.2, publication, the Owner's merge of #48 | Security check before live or shared use; WEB-01 in U07 |
| 2 | The Owner answers L1; receipt; merge of #51 | H-1, H-2, UP-G1; the live 404 stays blocked |
| 3 | The Owner decides about the policy | U01, a second person (P2), every record |
| 4 | The Owner accepts or rejects A1 | The same as for 3 |
| 5 | The security review of r14 can be commissioned | G-IND, Q-F, BatchA, DATA-01, DATA-04, SEQ-01 |
