---
id: DPT-PLAN-015-REVIEW-SET
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../README.md"
---

# Reviews: what is answered, and what to send to whom

For the Human Owner, who sends the messages, and for the reviewers. Written by the author (Claude Code). **It is not a review, and the author has contacted no reviewer.**

| No. | Review | Exact version | Reviewer | State |
|---|---|---|---|---|
| 1 | Second reading of V1.2 (ACC48) | Code `1f54af8` | ChatGPT | **ANSWERED** 2026-12-23: ACCEPT WITH FINDINGS. **Merged by the Owner** on 2026-12-23 |
| **2** | Localized 404, **revision 5** (L1) | `3c0a796` | A non-author. The reader of revision 4 may continue | **ANSWERED** 2026-12-23 by ChatGPT: READY FOR OWNER DECISION L1. The Owner chose option R for planning and **merged #51** on 2026-12-23. Nothing to send |
| **3** | Identity policy for names and brands, now **revision 4** (U02-R) | `8550fbb` | **ChatGPT, in the existing conversation** (Owner, 2026-12-25; before: R-34, new chat) | Revision 3 got advice and **no verdict.** Revision 4: **ANSWERED** 2026-12-25: ACCEPT AS PLANNING, U02-NB only. **The Owner accepted U02-NB** on 2026-12-25. Nothing to send |
| **4** | Amendment A1 to DATA-02 (ED1) | `3fbc530` | **A person** (R-34); separate verdict | **PENDING,** nobody named |
| **5** | Data rules of U01 r14 (U2) | Two private files | ChatGPT, not the author, in the existing conversation | **ANSWERED** 2026-12-25: READY WITH FINDINGS, 3 MEDIUM, 2 LOW ([[2026-12-25_U01_r14_Planning_Review]]). Corrected in guides, r14 unchanged. **CONFIRMED** the same day, all five resolved ([[2026-12-25_U01_r14_Delta_Confirmation]]). Nothing to send |
| **6** | Plan for the pages without mock data | r3 `07b1fa4` | ChatGPT, not the author | **ANSWERED** 2026-12-23: READY; all four findings closed. **Merged by the Owner** on 2026-12-24, [#55](https://github.com/kraveerachat/DoomParfum-By-TK/pull/55). Nothing to send |
| **7** | Rules for sprints | r5 `a9cbf5f` | ChatGPT, not the author | **ANSWERED** 2026-12-23: READY; all three findings closed. **Merged by the Owner** on 2026-12-24, [#54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54). Nothing to send |
| **8** | Plan for shared READ-1 test cases, DPT-PLAN-017 | r3 | ChatGPT, not the author, in the existing conversation | **ANSWERED** 2026-12-25: READY. **Merged by the Owner** on 2026-12-24 UTC, [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57). Nothing to send |
| **9** | The test cases themselves, IMP-READ-01 | Code `f987810` | ChatGPT, not the author | **ANSWERED** 2026-12-25: ACCEPT WITH FINDINGS, two LOW, both corrected. **Merged by the Owner** on 2026-12-24 UTC, [#58](https://github.com/kraveerachat/DoomParfum-By-TK/pull/58). Nothing to send |
| **10** | **U03 and W-R7** (S1): documentation, and code by reading | `821ff41`, `2b78464`, `27e144b` | ChatGPT, not the author. Own runs: somebody else (S1-R) | **ANSWERED** 2026-12-25: REVIEW INCOMPLETE, nothing closed and nothing to change. **Own runs for E2 and E3: PENDING,** Technical Reviewer 1 (Owner, 2026-12-25). Own runs for the rest: nobody named |
| **11** | U03 accepted in two steps, with one clause of T39 | r2 `fcc72d0` | ChatGPT, not the author | r1: CHANGES REQUIRED, B-01 to B-03. r2: **ANSWERED** 2026-12-25, accepted as planning. **Merged by the Owner** on 2026-12-25, [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59). Nothing to send |
| **12** | Storage plan for name and brand, DPT-PLAN-018 | r3 `e9c1f72` | ChatGPT, not the author | r1 and r2: CHANGES REQUIRED. r3: **ANSWERED** 2026-12-25, accepted as planning. **Merged by the Owner** on 2026-12-25, [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60). Nothing to send |
| **13** | The write role of that plan, section 7, before building starts | r3 `e9c1f72` | A technical reviewer (S1-R), not the author. A planning review does not count | **PENDING,** nobody named. Request ready: [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]] |
| **14** | Read contract for name and brand, DPT-PLAN-019, with MC-2 | r4 `6f4b4d7` | ChatGPT, not the author, in the existing conversation | **ANSWERED** 2026-12-25: r4 ACCEPT AS PLANNING, all six findings closed. **Merged by the Owner** on 2026-12-25, [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61). Nothing to send |
| **15** | The rights of the reading login, sections 2, 4, 5 and 7 of that plan, before building starts | r4 `6f4b4d7` | A technical reviewer (S1-R), not the author. Can be done together with number 13 | **PENDING,** nobody named. Request ready: [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]] |
| **16** | Read service for name and brand, DPT-PLAN-020 | r4 `64e8eae` | ChatGPT, not the author, in the existing conversation | r2: **ANSWERED** 2026-12-26, CHANGES REQUIRED, F20-01 to F20-07, [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]]. r3: **ANSWERED** 2026-12-26, all seven closed, one new finding, [[2026-12-26_DPT-PLAN-020_r3_Delta_Review]]. **r4: ANSWERED** 2026-12-26, ACCEPT AS PLANNING, [[2026-12-26_DPT-PLAN-020_r4_Confirmation]]. Nothing to send |
| **17** | How that service hands over and confirms an answer, sections 4, 5, 8, 9 and 10, before building starts | r4 `64e8eae` | A technical reviewer (S1-R), not the author. Can be done together with numbers 13 and 15 | **PENDING,** nobody named. Request ready: [[2026-12-26_DPT-PLAN-020_Handover_Security_Review_Request]] |
| **18** | Source address in a list, DPT-PLAN-021, an amendment to READ-1 | r2 `462ede3` | ChatGPT, not the author | r1: **ANSWERED** 2026-12-26, CHANGES REQUIRED, F21-01. **r2: ANSWERED,** recorded 2027-01-01, ACCEPT AS PLANNING, [[2027-01-01_DPT-PLAN-021_r2_Confirmation]]. Nothing to send |
| **19** | Materials and notes (U02-MN), DPT-PLAN-022 | r2 `9e56a90` | ChatGPT, not the author, in the existing conversation | r1: **ANSWERED** 2027-01-01, CHANGES REQUIRED, F22-01 to F22-04, [[2027-01-01_DPT-PLAN-022_r1_Planning_Review]]. **r2: ANSWERED** 2027-01-02, ACCEPT AS PLANNING, [[2027-01-02_DPT-PLAN-022_r2_Delta_Review]]. Nothing to send |
| **20** | My Cart (U12, part 1), DPT-PLAN-023 | r3 `e3846c5` | ChatGPT, not the author, in the existing conversation | r1: **ANSWERED** 2027-01-01, CHANGES REQUIRED, F23-01 to F23-04. r2: **ANSWERED** 2027-01-02, CHANGES REQUIRED, F23-R2-01 to F23-R2-03. **r3: PENDING.** Request `DPT-PLAN-023_r3_Delta_Review_Request.md` on its branch. It can be sent after publication. The security of sections 4, 5 and 5A is a separate review, before building |
| **21** | Private operation, backup, restore (U13), DPT-PLAN-024 | r4 `444af07` | ChatGPT, not the author, in the existing conversation | r1: **ANSWERED** 2027-01-01, CHANGES REQUIRED, F24-01 to F24-05. r3: **ANSWERED** 2027-01-02, CHANGES REQUIRED, F24-R3-01 to F24-R3-03. **r4: PENDING.** Request `DPT-PLAN-024_r4_Delta_Review_Request.md` on its branch. It can be sent after publication. The security of sections 3, 5 and 6 is a separate review |
| **22** | Showing a picture (U09), DPT-PLAN-025 | r3 `55fc9bc` | ChatGPT, not the author, in the existing conversation | r1: **ANSWERED** 2027-01-01, CHANGES REQUIRED, F25-01 to F25-05. r2: **ANSWERED** 2027-01-02, CHANGES REQUIRED, F25-R2-01. **r3: PENDING.** Request `DPT-PLAN-025_r3_Delta_Review_Request.md` on its branch. It can be sent after publication. The security of sections 3 to 6 is a separate review |
| – | Live pages, DPT-PLAN-030 (U07-B) | r2 | ChatGPT, not the author | r1: **ANSWERED,** CHANGES REQUIRED. **r2: PENDING,** handled by Workstream A. Request on its branch |

**What to send now to ChatGPT: numbers 20 to 22,** after their publication. Numbers 5, 11, 12, 14, 16, 18 and 19 are answered. **To Technical Reviewer 1:** number 10, only E2 and E3; the Owner sends the message. Numbers 13, 15 and 17 wait for a reviewer. **To a person:** message 2 in [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]] for number 4.

**Fresh** means: a new session without earlier conversation, memory or notes about this project. **No other AI model is used or assumed as reviewer** (Owner direction, 2026-12-24): Gemini, Codex and other AI agents need the Owner's explicit authorization. Older pages that call "a model that is neither Claude nor ChatGPT" the cleanest choice are superseded in this point only. The conditions themselves are not changed:

| No. | Condition | Can ChatGPT do it? |
|---|---|---|
| 8 | Did not write the plan; states earlier advice. A fresh session was only the author's wish and is withdrawn (2026-12-25): no accepted rule asks for it, and the Owner keeps the coordination in the existing conversation | **Yes** |
| 3 | Fresh **and** not an author (U02-R) | It wrote no text of r3, but its findings on r2 shaped it. **Yes, decided by the Owner on 2026-12-24 and 2026-12-25,** in the existing conversation and with that disclosure. For r4 it also says that its advice on r3 led to it |
| 10 | Wrote none of the reviewed texts or code; states earlier advice (contract U03 r7, section 10) | **Yes, for reading.** It cannot do the required runs on a disposable database |
| 4 | The same as 3 | It suggested the idea behind A1, so it would judge its own idea. **No: the Owner waits for a person** |
| 5 | Another model family than the authors, or a person | **Yes,** and it stated that it reviewed r12 and r13 and has advised since. The Owner handed the files over on 2026-12-25 (U2-H) |

Claude Code wrote all of these texts and cannot be their reviewer, in either workstream.

Every answer goes to the Owner unchanged. None of these reviews is a security assessment with own runs, satisfies G-IND, accepts a claim or allows a merge. All links open; checked on 2026-12-23.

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

## 3 and 4: one package, two reviewers

**Since 2026-12-25 only the part for A1 is current;** the policy is reviewed as r4. **Send message 2 in** [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]] to a person for A1. Message 1 is history. Both lead to the [review package](https://github.com/kraveerachat/DoomParfum-By-TK/blob/cd1492c0dd7fbc30637f4acbc836e76d0190c30a/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-015_U02_A1_Combined_Review_Package.md), published on 2026-12-23, which covers policy r3 and amendment A1 with **two separate verdicts**. The next two sections stay as background.

## 3. Identity policy, revision 3 (history, not sent)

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

## 5. U01 r14: answered and confirmed

**State 2026-12-25:** the Owner handed the folder to ChatGPT (U2-H). Result: READY WITH FINDINGS, [[2026-12-25_U01_r14_Planning_Review]]. The author answered the five findings in [[DPT-PLAN-015_U01_Claim_Review_Guide]] and in a private guide to BatchA. The Owner sent a small private folder for the check. **Result: CONFIRMED,** [[2026-12-25_U01_r14_Delta_Confirmation]]. The next step is the security review (U1), by somebody else. The rest of this section is the state before the hand-over.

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

Both belong to their own PRs. The first review is answered; the original stands unchanged on both branches as `2026-12-23_PR54_PR55_Bounded_External_Review_Original.txt`, SHA-256 `dbc5012fe47ab29a26cc1f7c83ca30ffdb16bfbf8e605ca8fc9c706fcc352d57`. **It did not look at policy r3, A1 or U01.** For the second check, each branch has one page with only the changed parts, the answers and the message: `DPT-PLAN-016_r3_Successor_Review_Package` ([#55](https://github.com/kraveerachat/DoomParfum-By-TK/pull/55)) and `DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package` ([#54](https://github.com/kraveerachat/DoomParfum-By-TK/pull/54)), both published on 2026-12-23.

**Answered on 2026-12-23: both READY, all seven findings closed.** The report stands unchanged on both branches as `2026-12-23_PR54_PR55_Successor_Planning_Review_Original.txt`, SHA-256 `b2b8e42e538a3e4318a6db258d349356c4fae707a88f1da7bd5af0db1d530409`. This was the message; it is not sent again.

```text
You are asked for one targeted delta review of two planning texts of DoomParfum By TK.
Please check only what changed since your report of 2026-12-23
(SHA-256 dbc5012fe47ab29a26cc1f7c83ca30ffdb16bfbf8e605ca8fc9c706fcc352d57).
Not a complete review. Please give two separate results, A and B.

A. PR #55, DPT-PLAN-016 revision 3 (you read revision 2)
   Changed parts and answers, start here:
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/bfdcbfba69e2a28e0b64058f5d1a1a328f031105/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-016_r3_Successor_Review_Package.md
   Full plan, commit 07b1fa48d6a67d6291bf73bb4b33ee9715829a7d:
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/07b1fa48d6a67d6291bf73bb4b33ee9715829a7d/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-016_Pages_Without_Mock_Data_Plan.md
   SHA-256 5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75

B. PR #54, DPT-GOV-WORKFLOW-002 revision 5 (you read revision 4)
   Changed parts and answers, start here:
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/0ce5e9607cf33d61de6085ea61b1b22638705c44/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package.md
   Full proposal, commit a9cbf5f32058b80ac1f288c6049c6ad53d614f28:
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/a9cbf5f32058b80ac1f288c6049c6ad53d614f28/Structure%20DB%20Obsidian/08_Operations/DPT-GOV-WORKFLOW-002_Sprint_Execution_Proposal.md
   SHA-256 585b6660efff40abb79d249234c1b980459f166efbde72d0bb8b95e73831edb4
   Rules in force today, unchanged:
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/902cf087515a456667e3bec762ba866221c581f5/AGENTS.md
   https://github.com/kraveerachat/DoomParfum-By-TK/blob/902cf087515a456667e3bec762ba866221c581f5/DEVELOPMENT_WORKFLOW.md

THE SEVEN FINDINGS: the author's answers, none closed yet
   P16-A01  A notice of its own on every preview page and in no other build
            (section 5.6; U7A-02, U7A-06)
   P16-A02  LT-17 left out until paging exists; approved words unchanged
            (sections 5 and 12)
   P16-A03  Seven cases without JavaScript, eight lines for a person with a screen
            reader, meaning of "phone", "first HTTP response"
            (sections 3.1, 10.1 to 10.3; U7A-01, U7A-11, U7A-14)
   P16-A04  46 claims; feat/ branch; ports 3000 and 3100; build check in both
            directions; which texts are compared (sections 4, 8, 11;
            U7A-02, U7A-05, U7A-13)
   W4-B01   One record task holds the one report, a full part for each task, exact
            pointers from the other branches (section 5, 4.8 "Records"; AGENTS.md 8.1)
   W4-B02   First publication of a new branch as a separate permission
            (section 4; section 5, 4.8 "Publication")
   W4-B03   Earlier Owner decisions keep their exact scope; three separate roles
            (section 2; section 5, 4.8 "Who decides")

ALSO CHANGED, found by the author in A
   N1  An old search address no longer shows a text about result pages (section 5.1)
   N2  Two mock sentences written directly in the page for a completely failed
       website are now covered (sections 5.2 and 8)
   N3  Language links keep a jump target only with JavaScript (section 5.4)
   Left as it is: the text for a refused search mentions "the options you chose",
   although the preview has no options. Please say if you object.

QUESTIONS
   For each of the seven findings: CLOSED or NOT CLOSED, with the reason.
   For N1 to N3: agree or not.
   A: does a changed part touch the closed live build, a protection rule or one of the
      44 approved texts?
   B: do both rule files say the same, and does a rule about private files,
      credentials, receipts or one PR for each task become weaker?
   New findings only about changed parts: number, blocks / should change / note,
   section, wording.

RESULT for A and for B: READY | READY WITH CHANGES | NOT READY

PLEASE STATE
   Your model and version; that this continues an earlier project conversation, if so;
   earlier planning advice; that you wrote neither text; what you read and at which
   commit; what you could not check. No code, browser, screen reader, build or test is
   part of this review. It is not a security review and not G-IND. It approves no
   building, publication or merge. Identity policy r3, amendment A1 and U01 are not
   part of it.
```

## 6. After the answers

| Review | If the result is good | Still open then |
|---|---|---|
| 1 | Done and merged | Security check before live or shared use; WEB-01 in U07 |
| 2 | Done and merged: L1 = R, as an accepted plan only | H-1, H-2, UP-G1; the live 404 stays blocked |
| 3 | **Good, and U02-NB accepted by the Owner, 2026-12-25.** In force with the merge of #50 | U01, a second person (P2), every record |
| 4 | The Owner accepts or rejects A1 in writing; then a separate merge with the register entry | The same as for 3 |
| 5 | **Good and confirmed.** The security review of r14 can be commissioned (U1). U3 is answered: another person, not named yet | G-IND, Q-F, BatchA, DATA-01, DATA-04, SEQ-01 |
| 6 | Done and merged (`c90600f`). Building runs as IMP-WEB-05 | The Owner's look at the pages; every condition for real data |
| 7 | Done and merged (`b424475`). The rules are in force | – |
| 8, 9 | Done and merged (`d6244a2`, `88576b2`) | The behaviour of the service, in U06 |
| 10 | Own runs for B-2 and T11, and a technical review of W-R7 r15, by a named reviewer (S1-R) | B-3 for s14b, T39, T46, C-PUBLIC-H, PB-1 to PB-3, U03 acceptance |
| 11, 12 | The Owner decides (S1-P; P18-1, P18-2); receipt; merge | See section 7 of the successor request |
