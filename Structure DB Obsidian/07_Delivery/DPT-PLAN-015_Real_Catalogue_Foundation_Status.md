---
id: DPT-PLAN-015-FOUNDATION
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, real-data, roadmap]
source_of_truth: "../../README.md"
---

# Real catalogue: current state and the way to the first perfume

For the Human Owner. State on 2027-01-01 after the merge of #63, `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875`. What is left in all units: [[BIG-01_Completion_Map]]. First steps of each unit: [[2026-12-26_Core_Catalogue_Readiness_Handoff]]. This page replaces [[DPT-PLAN-015_Owner_Decision_Packet_S7]] and the state columns of [[DPT-PLAN-015_Milestone_Roadmap]]. The units and their prerequisites come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged. **Nothing here authorizes work, accepts a claim or grants a right.**

## 1. Where we are

**No real perfume is accepted yet.** What can be prepared without a decision is prepared. **The Owner merged the mock catalogue V1.2 on 2026-12-23 (#48).** It is accepted as a mock on one computer, not for live or shared use. **The Owner also merged the 404 amendment (#51)** with option R; it is an accepted plan, and the live 404 stays blocked. **On 2026-12-24 the Owner merged the plan for the pages without mock data (#55, U07-A) and the rules for sprints (#54).** The pages are built as IMP-WEB-05 (Draft #56, not accepted yet); the rules are in force. **The shared test cases for the read service are on `main`** (IMP-READ-01, #58, merged by the Owner on 2026-12-24). **On 2026-12-25 three texts were added:** policy **r4** for names and brands, an amendment that accepts U03 in two steps, and the plan for storing a name and a brand (DPT-PLAN-018). **ChatGPT reviewed them on 2026-12-25** ([[2026-12-25_Consolidated_Planning_Review]]): policy r4 passed as planning for names and brands. **The Owner accepted U02-NB on the same day** ([[Post_PR30_Owner_Decision_Register]], section 20). **Policy r4 is in force since the Owner's merge of #50 on 2026-12-25.** The two other texts were corrected, passed as planning and were accepted by the Owner the same day (S1-P, P18-1, P18-2; register, section 21). **They are in force as planning since the Owner merged #59 and #60 the same day.** **The plan for reading a name and a brand (DPT-PLAN-019) followed:** reviewed, accepted by the Owner and merged with #61 on 2026-12-25. **The corrections for the U01 contract r14 were confirmed the same day** ([[2026-12-25_U01_r14_Delta_Confirmation]]); its security review is still to come. **MC-2 is in force since the merge of #62 the same day.** The questions about the U03 code and W-R7 stay open, because they need a technical review. Amendment A1 waits for a person.

| Amount | What it is | State |
|---:|---|---|
| 1,479 | Perfumes in the dataset | Kept as source records, not accepted products |
| 160 | Houses in the dataset | The same |
| 420 | Materials in the dataset | The same. A material is not automatically a note |
| 226 | Brand candidates from separate research | The number is read from the audit record; the private lists were not counted again |
| 46 | Claims in the five-record pilot | 43 DEFER, 3 UNKNOWN, 0 ACCEPT |

The pilot is a sample that tests the process. It is not the size of the catalogue.

## 2. Data governance

| Topic | What is ready | What is missing | Who acts |
|---|---|---|---|
| **U01**, reviewing claims | Contract r14; **planning review done, all five findings resolved** (2026-12-25); claim register, batch outline and [[DPT-PLAN-015_U01_Claim_Review_Guide]] | Security review, Q-F, G-IND, BatchA | Reviewers, then the Owner |
| **U02**, identity and edition | Policy **r4**, for names and brands only. **U02-NB accepted** by the Owner on 2026-12-25 and **in force** since the merge of #50. Amendment A1, unchanged | A person for A1; a second named person for identities. **Materials and notes (U02-MN):** DPT-PLAN-022 r2 ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), accepted as planning by ChatGPT and the Owner (P22-1 to P22-3, 2027-01-02), in force since the merge on that day | Owner |
| **Retrieval data** | Real retrieval time, file hash and dataset revision for all five pilot records | Nothing for the pilot. The same two files also hold all 1,479 perfumes and 160 houses | – |
| **First perfume** | The evidence in four separate kinds: [[DPT-PLAN-015_First_Record_Owner_Review]], section 2 | One look at the maker's page; seven accepted claims; a second person | Owner, then reviewers |
| **Enough evidence?** | For identity: U02 policy, sections 2 and 7 | For claims in general: how many sources are enough, and what to do when good sources disagree (question G3 of the U01 planning review) | U01 reviewer |
| **Right to store** | The question is prepared field by field: [[DPT-PLAN-015_U04_U07_Task_Proposals]], section 9 | NOT GRANTED for any field | Owner, before U04 |
| **Right to show** | The same | NOT GRANTED for any field | Owner. **For name and brand before U04,** because the database selects no value without it; everything else before U07 |
| **Credit** | Wording recorded: "Scento — Scento Perfume Database", link, licence link, note of changes | Its place on the page. The wording LT-23 is approved. The publisher states CC BY 4.0; its right to every field is NOT VERIFIED | Owner, with the texts |

## 3. Preparation of the live website

| Unit | Prepared | First thing to settle | Waits for |
|---|---|---|---|
| **U04**, storing | **For name and brand: a complete plan, DPT-PLAN-018 r3** (2026-12-25), reviewed and accepted as planning, with write role, input, evidence sheet, refusals and undo; tried by the author with 141 invented cases; **on `main` since 2026-12-25 (#60)** | Building may start before the first real record (MC-1, accepted), but only after the conditions of its section 8. **What happens to a stored value whose permission ends must be decided before the first real row** | U01, U02, U03 |
| **U05**, reading | **For name and brand: a complete plan, DPT-PLAN-019 r4, on `main` since 2026-12-25 (#61):** which perfumes are visible, the rights of the reading login, three reads, speed. Accepted as planning by the reviewer and the Owner (P19-1, P19-2 with MC-2, P19-3). Tried by the author with 139 and 42 invented cases | A security review of sections 2, 4, 5 and 7, before building; the request is ready | U03; for name and brand only U04-NB (MC-2, in force) |
| **U06**, service | Two operations, limits; 70 recorded answers and 12 behaviour cases on `main` (IMP-READ-01, [#58](https://github.com/kraveerachat/DoomParfum-By-TK/pull/58)) | **For name and brand: a plan, DPT-PLAN-020 r4, on `main` since 2026-12-26 (#63).** Beside it: the change of READ-1 for lists (source address), DPT-PLAN-021 r2 ([#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64)), accepted as planning by the reviewer and the Owner (P21-1), in force since its merge on 2027-01-01 | U05 |
| **U07**, pages | What V1.2 can reuse, seven tasks, 44 approved texts, one text for each state, final specification of a first step without real data (U07-A) | UP-G1, H-1, H-2 for real data | U06 |

Details: [[DPT-PLAN-015_U04_U07_Task_Proposals]]; DB-1 to DB-10 are in its section 15.

- **An honest empty catalogue is a valid first live page.** LT-41 and LT-42 are written for it. It must never be used when the service has failed; that case has its own text and status 503.
- **From V1.2 we keep** the page design, the read contract with its validator, search, list, detail page and placeholders. **We leave out** invented records, families, articles and the mock markers.

## 4. All units: one dependency matrix

"Can be prepared" means documents only. It is not permission to build. U07 stands in two rows, because its first part needs no real data.

| Unit | State | Can be prepared or built | Independent review | Owner decision | Blocked by |
|---|---|---|---|---|---|
| **U01** human review of claims | BLOCKED | Findings answered in guides, not in the contract; r14 is unchanged | **Planning review done:** READY WITH FINDINGS, then CONFIRMED on 2026-12-25 ([[2026-12-25_U01_r14_Planning_Review]], [[2026-12-25_U01_r14_Delta_Confirmation]]). **Next: security review** with Q-F and G-IND | Who does the security review (U1); the name of the claim reviewer (U3-P); later BatchA with DATA-01, DATA-04, SEQ-01 | These reviews |
| **U02** identity and edition | **U02-NB in force** (names, brands; policy r4, planning only). **U02-MN** (materials, notes): DPT-PLAN-022 r2, in force since the merge of #65 (`7d23b7c`). A1 proposed | Nothing more. U02-MN is not needed for the first perfume | r4: **ACCEPT AS PLANNING,** ChatGPT, 2026-12-25. **PENDING:** A1 by a person | Who is the person for A1 (A1-P); second person (P2) | U01 for accepted claims; A1 for an edition that is not stated |
| **U03** sign-in and least privilege | Built, acceptance BLOCKED (Drafts #43, #44). Code and image s13a technically accepted; the B-2 correction, M6-PX in the tests and W-R7 r15: **review of 2026-12-25 incomplete, nothing closed.** **Two steps accepted as planning** (S1-P): stage D (development) and stage O (operation), in force since the merge of #59 | Nothing before the technical review | **With own runs, for stage D:** B-2, M6-PX, B-3 for s14b, T39, T46, the runbook, **and whether the window rule is separate from the code (AS-2b).** **For stage O:** PB-1 to PB-3, W-R7, C-PUBLIC-H, C-PROV and the rest | Who does the own runs after E2 and E3 (S1-R, second part) | These reviews; **E2 and E3 are with Technical Reviewer 1.** **The circle between W-R7 and C-PROV is answered (#59, in force)** |
| **U04** storing facts | NOT STARTED. **Name and brand (U04-NB): plan DPT-PLAN-018 r3 accepted as planning** (P18-1, and P18-2 for MC-1), in force since the merge of #60. Notes (U04-MN): plan DPT-PLAN-026 r1 written, not reviewed | U04-NB: nothing more. U04-MN: trial, review, P26-1 to P26-3 | A security review of the write role **before building starts** ([[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]], ready); then code | An exact task for building. Later the rights to store and to show, and what happens to rows after a permission ends | U01, U02, U03. With MC-1, building waits for the contracts of U01 and U02-NB, DATA-01, **DATA-04** and stage D |
| **U05** reading facts | NOT STARTED. **Name and brand (U05-NB): plan DPT-PLAN-019 r4 accepted as planning** (P19-1, P19-2, P19-3), in force since the merge of #61 | Nothing more | A security review of its sections 2, 4, 5 and 7 **before building** ([[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]], ready); then code | An exact task for building | U03, **all of U04 with the notes.** For name and brand only U04-NB (MC-2, in force since the merge of #62) |
| **U06** read service | NOT STARTED. **Shared test cases MERGED** (IMP-READ-01, #58, `88576b2`). **Name and brand (U06-NB): plan DPT-PLAN-020 r4 accepted as planning** (P20-1, P20-2), in force since the merge of #63 | The plan: [[DPT-PLAN-020_Read_Service_Name_and_Brand]]. The service must later show B-01 to B-03, B-10 to B-12, the search in notes (B-09), D-01 to D-05 and S-01 | DPT-PLAN-021 r2, the source address in lists: **done. Before building** a security review ([[2026-12-26_DPT-PLAN-020_Handover_Security_Review_Request]], ready); then code | The merge of #64; an exact task | U05. For name and brand only U05-NB (MC-2, in force) |
| **U07-A** pages without data, local preview | Plan merged with #55; **built as IMP-WEB-05,** Draft #56, acceptance pending, in its own workstream | Building, permitted since the merge of #55 | Later a functional review and a person with a screen reader | The look at the pages | Nothing |
| **U07-B** live pages | BLOCKED; V1.2 merged, 44 texts approved, L1 = R as a plan | Nothing before U06 | Specialized review of H-1 and H-2; then code | Right to show; UP-G1 | U03, U06, H-1, H-2, UP-G1. MC-2 changes only the edge from U06 |
| **U08** taking in one image | NOT STARTED. **Plan DPT-PLAN-027 r1 written,** not reviewed | Rights research for one file; trial, review, P27-1 to P27-4 | Code | Permission for each image | U02, U03, U04; an accepted perfume or note |
| **U09** storing and showing images | NOT STARTED. **Showing: DPT-PLAN-025 r3,** not confirmed | Storage options; screen-reader text in two languages | Plan, then code | Right to show the image | U06, U07, U08 |
| **U10** data ready for matching | NOT STARTED | Proposal for one note vocabulary | Plan | DATA-04; the rule for materials that are not notes | U02, U04; accepted notes |
| **U11** one real matching method | NOT STARTED | Nothing useful yet | Method, then code | Which method, and what may be shown | U05, U10; two perfumes with accepted notes |
| **U12** cart list, purchases, bottles | NOT STARTED. Split into six parts; **part 1, My Cart: DPT-PLAN-023 r3,** not confirmed | The later parts, one contract each | The planning review; then code with private data | Which private data is stored | U06, U07 |
| **U13** private deployment | NOT STARTED. **DPT-PLAN-024 r4** (place, backup, restore), not confirmed | – | Security | Place, cost and the move itself | U06, U07 |

U04 to U06 may be tested with invented test rows. That does not replace an accepted record.

**The same in four groups**

| Group | What belongs to it |
|---|---|
| **Goes on now, without real data** | IMP-WEB-05 (U07-A), acceptance, in its own workstream. **No other approved building task is free on 2027-01-01** |
| **Next core building task** | U04 for name and brand (proposed ID IMP-DB-02). Its plan and MC-1 are in force. It waits for the contract of U01 with DATA-01 and DATA-04, policy r4 (in force), U03 stage D and the security review of the write role |
| **Needs an independent review** | Now, **by somebody with technical means:** W-R7 r15, the U03 corrections, the separation of the window rule, the write role, the reading login, the handing over of the service; by a person: A1; U01 r14. Later: the functional review of U07-A; H-1 and H-2; every later unit |
| **Needs a decision of the Owner** | Section 8, "Still open" |
| **Stays blocked** | Every real perfume: U01, U02, U03, and so U04, U05, U06, U07-B and U08 to U13. Also the live 404, G-IND, Q-F, BatchA, DATA-01, DATA-04, SEQ-01, UP-G1 |

The papers named under "Can be prepared" for U08 to U13 would bring no perfume closer. Until 2026-12-26 this page advised against them for that reason. **Since the Owner's direction BIG-01 (2027-01-01) they are in scope,** one at a time, while the units before them wait for people. The paper for U04 is written (DPT-PLAN-018). **Corrected on 2026-12-25 for U05:** this page also advised against its paper. That was wrong. DPT-PLAN-018 keeps U05 behind the notes, which have no contract, so the way to the first visible perfume had a gap that only a new, reviewed change of the map can close (MC-2). **Corrected on 2026-12-26 for U06:** this page said "nothing more before U05" for its paper too. That was advice about the order of work, not a gate. Two merged plans leave decisions to the plan of U06, and one of them (how an answer is handed over) was marked "not demonstrated"; if it had failed, U03 and U05 would have been affected. So the paper came first (DPT-PLAN-020). The code of U06 keeps every condition.

## 5. Later features, U08 to U13

| Feature | Can run side by side | Must wait | Honest first version |
|---|---|---|---|
| **Images**, U08 and U09 | Rights research, while U01 to U03 are reviewed | Copying a file, until its exact permission exists | The Owner's own photograph of an own bottle, with a permission record |
| **Matching**, U10 and U11 | Note vocabulary, beside U04 | Any result, until two perfumes have accepted notes and DATA-04 is settled | A list of shared notes, without a percentage |
| **Collection**, U12 | Cart-list contract, beside U06 | Everything that saves private data, until sign-in is accepted | A bookmark list with shop links, no checkout |
| **Deployment**, U13 | Choice of place, beside U05 | The move itself, until U07 is accepted | One private place with a tested restore |

U13 does not wait for images or matching. U12 does not either. More detail for U08 to U13: [[DPT-PLAN-015_U08_U12_Dependencies]]. **None of this shortens the way to the first perfume.**

## 6. What must happen, and what can wait

**Must happen before the first real perfume is stored**

| No. | Blocker | Closed by |
|---|---|---|
| B1 | U01 contract r14: planning review **(done and confirmed, 2026-12-25)**, then security review with Q-F and G-IND | Two reviewers, Owner |
| B2 | BatchA with DATA-01, DATA-04 and SEQ-01; a named claim reviewer; seven accepted claims | Owner, claim reviewer |
| B3 | U02 policy for names and brands (r4): **reviewed, accepted and in force 2026-12-25;** amendment A1 to DATA-02 reviewed, accepted and merged (ED1 = B); `afnan-9-am` and its house decided, with a second named person | Reviewer, Owner |
| B4 | One look by a person at the maker's page of the perfume, with address and time | Owner or a named person |
| B5 | U03 complete, **both steps.** Stage D: reading review, own runs for B-2 and T11, B-3, T39, T46, the separation of the window rule. Stage O: PB-1 to PB-3, W-R7, C-PUBLIC-H, C-PROV and the other conditions of live use. The two steps are in force as planning since the merge of #59 | Reviewers, Owner |
| B6 | Permission to store the needed fields, **and to show name and brand; the decision what happens to rows after a permission ends;** U04 built and reviewed | Owner, agent, reviewer |

**Must also happen before it is visible**

| No. | Blocker | Closed by |
|---|---|---|
| B7 | U05 and U06 built and reviewed. **Before that: U04-NB.** MC-2 is in force since 2026-12-25, the plan of U06 since 2026-12-26. Both need the merge of the amendment for the source address in lists (#64, accepted) | Agent, reviewers, Owner |
| B8 | **DONE 2026-12-23:** V1.2 (#48) merged, as the base of the live pages | – |
| B9 | Amendment r5 (#51): checked, L1 = R, **merged 2026-12-23**. **Open:** H-1 and H-2, and the tests of the live 404 | Specialized reviewer, Owner |
| B10 | Permission to show any further field; the 44 texts are approved since 2026-12-23; UP-G1; U07 built and reviewed | Owner, agent, reviewers |

**The smallest set that moves something now**

| Goal | Needs | Not needed for it |
|---|---|---|
| **The next documents in force:** policy r4, the two steps of U03, the storage plan | **Done,** 2026-12-25 (#50, #59, #60). The read plan too (#61), and MC-2 (#62) | A1, U01 r14, own runs |
| **The next core code,** U04 for name and brand, with invented rows | The merged storage plan. **With MC-1:** contract of U01 (with DATA-01 and DATA-04), policy r4, U03 stage D, security review of the write role. **Without MC-1:** B1, B3, B5 and B6 | U05 to U07; A1; with MC-1 also every real record |
| **The first real perfume, stored** | The same, B2 and B4, and U04 built and reviewed | Notes, image, matching |
| **The first real perfume, visible** | Also B7 to B10. **With MC-2** U05, U06 and U07 follow for name and brand; **without it** first the notes: a contract for U02-MN, then one for U04-MN | Image, matching |

**Can wait:** images, matching, collection, deployment outside this computer, a Thai display font, showing the concentration and the notes of the first perfume, the other 39 claims, the validator follow-ups F1 to F3, more mock pages.

## 7. The shortest way

The first record is `afnan-9-am` with its house: **name, brand and source credit.** Seven claims: 001 to 004, 006, 027 and 028. Claim 006, the concentration, is needed to decide the identity, even if the page does not show it. **This corrects "six claims" in earlier pages.** Notes, year and image are shown as missing.

```text
now, side by side     a technical reviewer for U03 (own runs)
                      A1 by a person · U01 security review
                      one look at the maker's page
beside it             accepting the pages without data (U07-A, IMP-WEB-05)
done                  shared test cases for U06 (IMP-READ-01, 2026-12-24)
then                  Q-F ► BatchA ► planning PR ► BatchB
                      ► checking program and signed empty ledger ► seven claims, signed
                      ► authorized run of the program ► U02 decision
when U03 is accepted  U04 store it ► U05 and U06 read it ► U07 show it
                      from U05 on with MC-2 (in force)
```

1. **Ask for the open reviews at the same time.** They do not wait for each other. Each reviewer needs a fresh session, and must not have written the document.
2. **Look at the maker's page once.** A person has to do it; automation may not.
3. **The texts are approved.** They wait for U07.
4. **Review seven claims first,** and keep all 46 in the batch.

The long steps are the U01 security review and the U03 review. No date is given, because both wait for people. How the catalogue grows afterwards: [[DPT-PLAN-015_Catalogue_Expansion_Plan]].

## 8. Owner decisions

**Answered on 2026-12-23**

| No. | Answer | What it does not do |
|---|---|---|
| **PUB** | Three exact heads published at 07:45 UTC, and #48 set to Ready for Review. Again at 08:51 UTC: #50, #51 (Ready for Review) and the new Draft #54. Again at 10:24 UTC: #50, #54 and the new Draft #55. Again at 12:59 UTC: #50, #54 and #55 with plan r3 and rules r5. On 2026-12-24 at 12:49 UTC: the closeouts of #55 and #54, Ready for Review. At 13:32 UTC: #54 `396be7b`, with `main` taken in. At 15:02 UTC: #50 `c3ffab4` and the new Draft #57 `5adddcc`. At 18:08 UTC: #50 `37f980d` and #57 `e22a90f`. Then #57 and #58 up to their closeouts, 19:12 UTC. At 19:31 UTC: #43 `a917c26`, #44 `5a8d2c7` and #50 `38ecea4`. On 2026-12-25 at 02:44 UTC: #43 `30599e7`, #44 `d4448b0`, #50 `b2f3c73` and the new Drafts #59 `1464df0` and #60 `dfba258`. At 03:17 UTC: #50 `f041be3`, #59 `0b34bfb` and #60 `7309f9a`. At 03:24 UTC: #50 `8fe69db`, Ready for Review. At 04:24 UTC: #59 `ed69da9`, #60 `5c7e5b4` and #43 `f3a74b3`. At 07:15 UTC: #59 `9fe2836` and #60 `dc8ef2e`, Ready for Review, #43 `21f73e9` and #44 `97ebb2a`. At 13:43 UTC: the new Drafts #61 `19ab7e9` and #62 `a8ca040`. At 14:39 UTC: #61 `7afcfa0` and #62 `d08d7b2`. At 14:59 UTC: #61 `794a925` and #62 `4ae632c`. At 15:30 UTC: #61 `f12efe9`, Ready for Review, and #62 `f0e05b8`. At 15:51 UTC: #62 `3b7bed6`. At 16:26 UTC: #62 `83d6fed`, Ready for Review | Later commits are not covered |
| **ACC48** | Option B: a second reading of six files and three tests first. **Done:** ACCEPT WITH FINDINGS | The mock is ready for the Owner's merge, not for live or shared use |
| **WEB-01** | Deferred to U07. The finding stays open | No change in V1.2 |
| **L1** | Review of revision 4 commissioned. Option R stays the preferred direction. **Answered:** revision 5 READY; **L1 = option R, planning only** | In force as a plan since the merge of #51. H-1, H-2 and UP-G1 stay open; the live 404 stays blocked |
| **M51** | #51 merged by the Owner at 09:01 UTC, `902cf08` | No code, no live use, no gate |
| **P16** | P16-1 yes; P16-2 yes under conditions, only for the local preview; P16-3 yes; P16-4 yes | Planning only. Nothing may be built before the plan is merged |
| **W** | W-1, W-2 and W-3 yes (rules for sprints, #54). The exact text of r5 is in both rule files | In force since the merge of #54, `b424475` |
| **M55, M54** | Both merged by the Owner on 2026-12-24: #55 at 13:17 UTC, `c90600f`; #54 at 13:57 UTC, `b424475` | No live use, no gate, no real data |
| **P16-r3** | For plan r3: the words of the preview notice, LT-17 left out of the preview, ports 3000 and 3100, branch by the workflow | Planning only. The 44 texts are unchanged |
| **ED1** | Option B: prepare an amendment to DATA-02 with its own review | DATA-02 stays in force. No identity is accepted |
| **U02-R** | Only a fresh reviewer who is not an author | Stays in force; R-34 and DIR-25 say who meets it |
| **R-34** | 2026-12-24: for policy r3 (`6543af4`) a new ChatGPT chat counts, with the disclosure. A1 waits for a person | Both verdicts are still PENDING. Nothing is accepted. DATA-02 stays in force |
| **P2** | Stays open until an eligible person is named | Every identity stays OPEN |
| **TXT-1** | All 44 texts approved as recommended, LT-13 with sentence (a) | Wording only. No live version, no change in V1.2 |
| **ROLES** | 2026-12-24: Claude Code is the only development agent, in two workstreams. ChatGPT plans and reviews where it is eligible. Gemini, Codex and other AI agents only with explicit authorization | Rule text prepared as DPT-GOV-WORKFLOW-003, local only, in force after its merge. No reviewer condition is changed |
| **P17-1** | 2026-12-25: yes. The read service compares search text as the mock does today | No service is built |
| **M57, M58** | The Owner merged DPT-PLAN-017 (#57, `d6244a2`) and IMP-READ-01 (#58, `88576b2`) on 2026-12-24 | Test files only; no service, no real data |
| **DIR-25** | 2026-12-25, directions for this sprint: separate development from operation where the order blocks legitimate development; keep every operational, security, data-rights and review requirement; ChatGPT continues the policy review **in the existing conversation,** with the disclosure about revision 2; core functions before visual work; #43, #44 and #50 in one sprint | A direction, not an acceptance. No contract, code, finding, identity or right is accepted. In R-34 only the words "new chat" are replaced; A1 still waits for a person |
| **U02-A** | 2026-12-25: **U02-NB accepted.** Policy r4 (`8550fbb`) is the planning contract for names and brands | It accepts no A1, claim, identity, right, write or building, not U02-MN and not U02 as a whole. In force since the merge of #50 |
| **S1-P** | 2026-12-25: **the two steps for U03 accepted as planning** (amendment r2, `fcc72d0`) | It accepts no code and no result, closes no finding and releases no line of list F. In force since the merge of #59 |
| **P18-1** | 2026-12-25: **the storage plan accepted as planning** (DPT-PLAN-018 r3, `e9c1f72`) | No building, no write role, no right, no real row. In force since the merge of #60 |
| **P18-2** | 2026-12-25: **MC-1 accepted,** a limited exception for U04-NB | Real use keeps every condition. In force since 2026-12-25: #60 and register revision 11 are both on `main` |
| **P19-1** | 2026-12-25: **the read contract accepted as planning** (DPT-PLAN-019 r4, `6f4b4d7`) | No building, no reading login, no real perfume. In force since the merge of #61 |
| **P19-2** | 2026-12-25: **MC-2 accepted,** a limited exception for U05 to U07, name and brand only | Every other condition stays. **In force since 2026-12-25:** #61 and #62, which carries register revision 13, are both on `main` |
| **P19-3** | 2026-12-25: **yes, only two exceptions** from P17-1 for the search of U05: characters newer than Unicode 15.0, and the Greek Σ next to ʕ or ˤ | The test T19-18 is not satisfied by it; the building task has to show it. In force since the merge of #61 |
| **P20-1** | 2026-12-26: **the plan of the read service accepted as planning** (DPT-PLAN-020 r4, `64e8eae`) | No building, no security approval, no real perfume. In force since the merge of #63 |
| **P20-2** | 2026-12-26: **yes, the task of U06-NB also builds the service's side of the encrypted hop** | The website's side stays with U07-B; real certificate and credential stay in stage O. In force since the merge of #63 |
| **P21-1** | 2027-01-01: **yes, a list may carry the source address** of each shown name and brand (DPT-PLAN-021 r2, `462ede3`) | No building, no right, no source. In force since the merge of #64 |
| **BIG-01** | 2027-01-01: all of U01 to U13 in scope | No gate, no reserved decision and no open row is changed |
| **M50** | The Owner merged #50 on 2026-12-25 at 07:00 UTC, `a2487cd` | A1 did not come into force. No claim, right or gate |
| **M59, M60** | The Owner merged #59 (`8dfd187`, 07:22:28 UTC) and #60 (`508fb9f`, 07:22:43 UTC) on 2026-12-25 | Planning only. No code, result, claim, right or gate |
| **M61** | The Owner merged #61 on 2026-12-25 at 15:43:09 UTC, `d2adca8` | Planning only. No building start, no real perfume, no right, no security approval |
| **M62** | The Owner merged #62 on 2026-12-25 at 16:51:16 UTC, `6816fd1` | MC-2 in force. No building start, no security approval of U01, no claim, no right |
| **M63** | The Owner merged #63 on 2026-12-26 at 07:17:17 UTC, `eb792e6` | P20-1 and P20-2 in force. No building start, no security approval |
| **M64** | The Owner merged #64 on 2027-01-01 at 15:15:19 UTC, `070e1e0` | P21-1 in force. No building start, no right, no source |
| **U2** | Prepare the planning review of U01 r14 for ChatGPT | **No hand-over of private files** without a separate permission |
| **U2-H** | 2026-12-25: "Yes, I'll send it". The Owner handed the review folder of r14 to ChatGPT, for the planning review only. **Answered the same day:** READY WITH FINDINGS, [[2026-12-25_U01_r14_Planning_Review]] | No security review, no G-IND, no Q-F, no BatchA. No other hand-over than the small check folder the same day. **Its answer: CONFIRMED,** [[2026-12-25_U01_r14_Delta_Confirmation]] |
| **U3** | 2026-12-25: **another person** answers the 46 claims, not the Owner (option A). Contract r14 needs no change for it | Nobody is named. No claim is answered, the review is not started, and Q-D of the contract is not answered |

**What stands before the next code: U04-NB, storing a name and a brand, with invented rows**

| Condition (DPT-PLAN-018, section 8) | State | Moves when |
|---|---|---|
| Plan, MC-1, policy r4, DATA-02, DATA-03 and DATA-05 as a design | **Done** | – |
| U01 contract accepted; DATA-01 and DATA-04 answered; a named person for the claims | **Open** | The security review is done (U1), then Q-F and G-IND, then BatchA. The planning review is complete |
| U03, stage D | **Open** | E2 and E3 are answered, then the rest of the own runs (S1-R) |
| Security review of the write role | **Open** | A reviewer is named (S1-R) |
| Exact task of the Owner | **Open** | Last, after the three rows above |

U05-NB comes after it, and also needs the review of the reading login (MC-2 is in force). **No agent of this project can close one of these rows.**

**What the Owner can do now, in this order**

| No. | Action | What it frees |
|---|---|---|
| 1 | Allow the publication of revision 2 of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65), [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66), [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) and [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68); send the four delta requests to the planning reviewer; then answer P22 to P25 | Four contracts. **They open no building task;** rows 2 to 5 do |
| 2 | Bring the answer of Technical Reviewer 1 for E2 and E3 | The first part of U03, stage D |
| 3 | Name a technical reviewer for the rest (**S1-R**). One person may do all of it, with experience in PostgreSQL security | The rest of stage D, the write role, the reading login, the service |
| 4 | Name who does the security review of U01 (**U1**). Possible now. The papers for it are ready and held privately by the Owner | Q-F, G-IND, then BatchA with DATA-01, DATA-04 and SEQ-01 |
| 5 | Name the person who answers the 46 claims (**U3-P**) | BatchA, and the building of U04-NB |
| 6 | Name the person for A1 (**A1-P**) and the second person for identities (**P2**); look at the maker's page (**I1-P**); decide **P18-6a** | The first real perfume. The code does not wait for these |

**Still open**

| No. | Decision | Recommendation | Read |
|---|---|---|---|
| **A1-P** | Which person reviews amendment A1? | Anyone who did not write it and has not worked on the project | [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]], message 2 |
| **P2** | Who is the second named person for identities? | Anyone who neither decides nor fills in the form | Policy r4, section 7 |
| **U3-P** | Which person answers the 46 claims? | A person who wrote none of the preview, the contract or the plans, and compares carefully. No knowledge of perfume or programming is needed. Best before BatchA; building U04 for name and brand needs the name too | [[DPT-PLAN-015_U01_Claim_Review_Guide]], sections 1 and 5 |
| **U1** | Who does the security review of U01 r14? | A person, or another model family that the Owner explicitly authorizes. **It can be decided now;** the planning review is complete | Text below |
| **S1-R** | **Answered for B-2 and M6-PX in T11** (E2, E3): Technical Reviewer 1, [[Post_PR30_Owner_Decision_Register]], section 22. Who does the rest: T39, T46, W-R7 r15, the separation of the window rule, the write role of U04, the reading login of U05? | A person with Docker and, for the security parts, experience with PostgreSQL, or an agent the Owner explicitly authorizes. It can be decided after E2 and E3. **Without it, neither U03 nor the building of U04 can move** | [[2026-12-25_Core_Sprint_Successor_Review_Request]], section 5; for the write role [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]]; for the reading login [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]] |
| **I1-P** | Who looks at the maker's page? | The Owner | [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]] |
| **P18-6a** | What happens to stored rows after a permission has ended or was withdrawn? | Ended: keep them hidden. Withdrawn: decide case by case. **If "delete" can ever be the answer, say it early:** today's database cannot delete these rows, so a deletion needs its own plan and review before the first real row | [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]], section 6a |

**Message 2 for A1 can be sent now, to a person.** Message 1 (policy r3) is replaced and is not sent. At the acceptance of the preview, not before: is a look in phone size enough, without a real phone?

**Later, before the first real row of U04:** permission to store and to show the name and the brand of the first perfume, and what happens to the rows when a permission ends, answered together. **U1 (who does the security review of r14):** a person, or another model family with the Owner's explicit authorization, on a machine and account that agents do not use, with the hashes given by the Owner directly. **It is needed for the building of U04 too,** because DATA-01 and DATA-04 may be answered only after it, Q-F and the approval of the contract; MC-1 does not change that. The planning review is no gate of the contract; it came first because a changed text would need a new security review. **Later:** W1 (route for W-R7). **Only inside BatchA:** DATA-01, DATA-04, SEQ-01, all PENDING.
