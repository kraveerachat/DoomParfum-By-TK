---
id: DPT-PLAN-015-FOUNDATION
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, roadmap]
source_of_truth: "../../README.md"
---

# Real catalogue: current state and the way to the first perfume

For the Human Owner. State on 2026-12-25, `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4`. This page replaces [[DPT-PLAN-015_Owner_Decision_Packet_S7]] and the state columns of [[DPT-PLAN-015_Milestone_Roadmap]]. The units and their prerequisites come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged. **Nothing here authorizes work, accepts a claim or grants a right.**

## 1. Where we are

**No real perfume is accepted yet.** What can be prepared without a decision is prepared. **The Owner merged the mock catalogue V1.2 on 2026-12-23 (#48).** It is accepted as a mock on one computer, not for live or shared use. **The Owner also merged the 404 amendment (#51)** with option R; it is an accepted plan, and the live 404 stays blocked. **On 2026-12-24 the Owner merged the plan for the pages without mock data (#55, U07-A) and the rules for sprints (#54).** The pages are built as IMP-WEB-05 (Draft #56, not accepted yet); the rules are in force. Policy r3 waits for ChatGPT in a new chat, amendment A1 for a person; neither has an answer. The next steps are the open reviews in [[DPT-PLAN-015_Review_Handoff_Set]].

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
| **U01**, reviewing claims | Contract r14 and a complete private package for the planning reviewer, hashes checked again on 2026-12-23; claim register and batch outline | Planning review, security review, Q-F, G-IND, BatchA | Reviewers, then the Owner |
| **U02**, identity and edition | Policy r3 and amendment A1 in one review package with two separate verdicts: [[DPT-PLAN-015_U02_A1_Combined_Review_Package]] | A fresh reviewer for both; a second named person; a rule for the two materials of the pilot, before any note is shown | Reviewer and Owner |
| **Retrieval data** | Real retrieval time, file hash and dataset revision for all five pilot records | Nothing for the pilot. The same two files also hold all 1,479 perfumes and 160 houses | – |
| **First perfume** | The evidence in four separate kinds: [[DPT-PLAN-015_First_Record_Owner_Review]], section 2 | One look at the maker's page; seven accepted claims; a second person | Owner, then reviewers |
| **Enough evidence?** | For identity: U02 policy, sections 2 and 7 | For claims in general: how many sources are enough, and what to do when good sources disagree (question G3 of the U01 planning review) | U01 reviewer |
| **Right to store** | The question is prepared field by field: [[DPT-PLAN-015_U04_U07_Task_Proposals]], section 9 | NOT GRANTED for any field | Owner, before U04 |
| **Right to show** | The same | NOT GRANTED for any field | Owner. **For name and brand before U04,** because the database selects no value without it; everything else before U07 |
| **Credit** | Wording recorded: "Scento — Scento Perfume Database", link, licence link, note of changes | Its place on the page. The wording LT-23 is approved. The publisher states CC BY 4.0; its right to every field is NOT VERIFIED | Owner, with the texts |

## 3. Preparation of the live website

| Unit | Prepared | First thing to settle | Waits for |
|---|---|---|---|
| **U04**, storing | Steps of one write, tables, cases that must fail; compared with the database on 2026-12-24 | Who may write (DB-2), the key of a source record (DB-4), how a mistake is undone, and what happens to a stored value whose permission ends | U01, U02, U03 |
| **U05**, reading | Two read functions and their rules | Which rows the application may read (DB-5, DB-6); one origin record for a brand (DB-9) | U03, U04 |
| **U06**, service | Two operations, limits; plan for shared test cases (DPT-PLAN-017, Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57)) | Nothing new; READ-1 is the design | U05 |
| **U07**, pages | What V1.2 can reuse, seven tasks, 44 approved texts, one text for each state, final specification of a first step without real data (U07-A) | UP-G1, H-1, H-2 for real data | U06 |

Details: [[DPT-PLAN-015_U04_U07_Task_Proposals]]; DB-1 to DB-10 are in its section 15.

- **An honest empty catalogue is a valid first live page.** LT-41 and LT-42 are written for it. It must never be used when the service has failed; that case has its own text and status 503.
- **From V1.2 we keep** the page design, the read contract with its validator, search, list, detail page and placeholders. **We leave out** invented records, families, articles and the mock markers.

## 4. All units: one dependency matrix

"Can be prepared" means documents only. It is not permission to build. U07 stands in two rows, because its first part needs no real data.

| Unit | State | Can be prepared or built | Independent review | Owner decision | Blocked by |
|---|---|---|---|---|---|
| **U01** human review of claims | BLOCKED | Nothing more; the package is ready | Planning review of r14; then security review with Q-F and G-IND | Hand-over of the two private files (U2-H); later the claim reviewer and BatchA with DATA-01, DATA-04, SEQ-01 | These reviews |
| **U02** identity and edition | NOT STARTED; policy r3 and A1 proposed | Nothing more; the package is ready | **PENDING:** policy r3 by ChatGPT in a new chat; A1 by a person | Who is the person for A1 (A1-P); then the policy, A1, second person (P2) | U01 for accepted claims |
| **U03** sign-in and least privilege | Built, acceptance BLOCKED (Drafts #43, #44) | Nothing before the review | Security successor review: B-2, then B-3, T39, T46, C-PUBLIC-H, C-PROV, W-R7 | Commission it (S1) | This review |
| **U04** storing facts | NOT STARTED; six questions with proposed answers | Contract text, after the U02 policy | Plan, with a security review of the write role; then code | Right to store, field by field; right to show for name and brand | U01, U02, U03 |
| **U05** reading facts | NOT STARTED | Contract text | Plan, then code | Merge only | U03, U04 |
| **U06** read service | NOT STARTED; the design exists. **Shared test cases planned** as DPT-PLAN-017; r1 assessed by ChatGPT, READY WITH CHANGES; r2 answers it, local, not checked, not merged | **The shared test cases (IMP-READ-01), after the merge of DPT-PLAN-017.** They need no database | Plan, then code | P17-1 and the merge of DPT-PLAN-017 | U05 for the service; nothing else for the test cases |
| **U07-A** pages without data, local preview | Plan merged with #55; **built as IMP-WEB-05,** Draft #56, acceptance pending, in its own workstream | Building, permitted since the merge of #55 | Later a functional review and a person with a screen reader | The look at the pages | Nothing |
| **U07-B** live pages | BLOCKED; V1.2 merged, 44 texts approved, L1 = R as a plan | Nothing before U06 | Specialized review of H-1 and H-2; then code | Right to show; UP-G1 | U03, U06, H-1, H-2, UP-G1 |
| **U08** taking in one image | NOT STARTED | Rights research for one file | Plan, then code | Permission for each image | U02, U03, U04; an accepted perfume or note |
| **U09** storing and showing images | NOT STARTED | Storage options; screen-reader text in two languages | Plan, then code | Right to show the image | U06, U07, U08 |
| **U10** data ready for matching | NOT STARTED | Proposal for one note vocabulary | Plan | DATA-04; the rule for materials that are not notes | U02, U04; accepted notes |
| **U11** one real matching method | NOT STARTED | Nothing useful yet | Method, then code | Which method, and what may be shown | U05, U10; two perfumes with accepted notes |
| **U12** cart list, purchases, bottles | NOT STARTED | Contract for the cart list only | Plan, then code with private data | Which private data is stored | U06, U07 |
| **U13** private deployment | NOT STARTED | Choice of place, backup and restore | Security | Place, cost and the move itself | U06, U07 |

U04 to U06 may be tested with invented test rows. That does not replace an accepted record.

**The same in four groups**

| Group | What belongs to it |
|---|---|
| **Goes on now, without real data** | IMP-WEB-05 (U07-A), acceptance. Then the shared test cases of U06, after the merge of DPT-PLAN-017 |
| **Next, as soon as policy r3 is accepted** | The storage contract of U04 as a planning PR of its own. It is the next document on the way to the first perfume; building it still waits for U01, U02 and U03 |
| **Needs an independent review** | Now: policy r3 and A1; U01 r14; U03. Later: the functional review of U07-A; H-1 and H-2; every later unit |
| **Needs a decision of the Owner** | Section 8, "Still open" |
| **Stays blocked** | Every real perfume: U01, U02, U03, and so U04, U05, U06, U07-B and U08 to U13. Also the live 404, G-IND, Q-F, BatchA, DATA-01, DATA-04, SEQ-01, UP-G1 |

The papers named under "Can be prepared" for U05 and U08 to U13 are possible, but **not recommended now:** they would wait for the same reviews and would bring no perfume closer. The paper for U04 waits for policy r3.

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
| B1 | U01 contract r14: planning review, then security review with Q-F and G-IND | Two reviewers, Owner |
| B2 | BatchA with DATA-01, DATA-04 and SEQ-01; a named claim reviewer; seven accepted claims | Owner, claim reviewer |
| B3 | U02 policy reviewed and accepted; amendment A1 to DATA-02 reviewed, accepted and merged (ED1 = B); `afnan-9-am` and its house decided, with a second named person | Reviewer, Owner |
| B4 | One look by a person at the maker's page of the perfume, with address and time | Owner or a named person |
| B5 | U03: successor review for B-2, then B-3, T39, T46, C-PUBLIC-H, C-PROV and W-R7 | Security reviewer, Owner |
| B6 | Permission to store the needed fields, **and to show name and brand;** U04 built and reviewed | Owner, agent, reviewer |

**Must also happen before it is visible**

| No. | Blocker | Closed by |
|---|---|---|
| B7 | U05 and U06 built and reviewed | Agent, reviewers |
| B8 | **DONE 2026-12-23:** V1.2 (#48) merged, as the base of the live pages | – |
| B9 | Amendment r5 (#51): checked, L1 = R, **merged 2026-12-23**. **Open:** H-1 and H-2, and the tests of the live 404 | Specialized reviewer, Owner |
| B10 | Permission to show any further field; the 44 texts are approved since 2026-12-23; UP-G1; U07 built and reviewed | Owner, agent, reviewers |

**Can wait:** images, matching, collection, deployment outside this computer, a Thai display font, showing the concentration and the notes of the first perfume, the other 39 claims, the validator follow-ups F1 to F3, more mock pages.

## 7. The shortest way

The first record is `afnan-9-am` with its house: **name, brand and source credit.** Seven claims: 001 to 004, 006, 027 and 028. Claim 006, the concentration, is needed to decide the identity, even if the page does not show it. **This corrects "six claims" in earlier pages.** Notes, year and image are shown as missing.

```text
now, side by side     U01 planning review · check of U02 r3 and of A1 · U03 successor review
                      one look at the maker's page
beside it             accepting the pages without data (U07-A, IMP-WEB-05);
                      shared test cases for U06 (DPT-PLAN-017, then IMP-READ-01)
then                  U01 security review ► Q-F ► BatchA ► seven claims ► U02 decision
when U03 is accepted  U04 store it ► U05 and U06 read it ► U07 show it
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
| **PUB** | Three exact heads published at 07:45 UTC, and #48 set to Ready for Review. Again at 08:51 UTC: #50, #51 (Ready for Review) and the new Draft #54. Again at 10:24 UTC: #50, #54 and the new Draft #55. Again at 12:59 UTC: #50, #54 and #55 with plan r3 and rules r5. On 2026-12-24 at 12:49 UTC: the closeouts of #55 and #54, Ready for Review. At 13:32 UTC: #54 `396be7b`, with `main` taken in. At 15:02 UTC: #50 `c3ffab4` and the new Draft #57 `5adddcc` | Later commits are not covered |
| **ACC48** | Option B: a second reading of six files and three tests first. **Done:** ACCEPT WITH FINDINGS | The mock is ready for the Owner's merge, not for live or shared use |
| **WEB-01** | Deferred to U07. The finding stays open | No change in V1.2 |
| **L1** | Review of revision 4 commissioned. Option R stays the preferred direction. **Answered:** revision 5 READY; **L1 = option R, planning only** | In force as a plan since the merge of #51. H-1, H-2 and UP-G1 stay open; the live 404 stays blocked |
| **M51** | #51 merged by the Owner at 09:01 UTC, `902cf08` | No code, no live use, no gate |
| **P16** | P16-1 yes; P16-2 yes under conditions, only for the local preview; P16-3 yes; P16-4 yes | Planning only. Nothing may be built before the plan is merged |
| **W** | W-1, W-2 and W-3 yes (rules for sprints, #54). The exact text of r5 is in both rule files | In force since the merge of #54, `b424475` |
| **M55, M54** | Both merged by the Owner on 2026-12-24: #55 at 13:17 UTC, `c90600f`; #54 at 13:57 UTC, `b424475` | No live use, no gate, no real data |
| **P16-r3** | For plan r3: the words of the preview notice, LT-17 left out of the preview, ports 3000 and 3100, branch by the workflow | Planning only. The 44 texts are unchanged |
| **ED1** | Option B: prepare an amendment to DATA-02 with its own review | DATA-02 stays in force. No identity is accepted |
| **U02-R** | Only a fresh reviewer who is not an author | Stays in force; R-34 says who meets it |
| **R-34** | 2026-12-24: for policy r3 (`6543af4`) a new ChatGPT chat counts, with the disclosure. A1 waits for a person | Both verdicts are still PENDING. Nothing is accepted. DATA-02 stays in force |
| **P2** | Stays open until an eligible person is named | Every identity stays OPEN |
| **TXT-1** | All 44 texts approved as recommended, LT-13 with sentence (a) | Wording only. No live version, no change in V1.2 |
| **ROLES** | 2026-12-24: Claude Code is the only development agent, in two workstreams. ChatGPT plans and reviews where it is eligible. Gemini, Codex and other AI agents only with explicit authorization | Rule text prepared as DPT-GOV-WORKFLOW-003, local only, in force after its merge. No reviewer condition is changed |
| **U2** | Prepare the planning review of U01 r14 for ChatGPT | **No hand-over of private files** without a separate permission |

**Still open**

| No. | Decision | Recommendation | Read |
|---|---|---|---|
| **A1-P** | Which person reviews amendment A1? | Anyone who did not write it and has not worked on the project | [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]], message 2 |
| **P2** | Who is the second named person for identities? | Anyone who neither decides nor fills in the form | Policy r3, section 7 |
| **U2-H** | May the two private U01 files be handed over, and to whom? | Yes, for the planning review only | [[DPT-PLAN-015_Review_Handoff_Set]], section 5 |
| **S1** | Commission the U03 successor review? | Yes, now, because U04 cannot be built without it. It is a security review with its own rules | `IMP-APP-01` notes on #43 |
| **I1-P** | Who looks at the maker's page? | The Owner | [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]] |
| **P17-1** | Compare search text in the read service as in the mock today? The check of DPT-PLAN-017 r2 stays with ChatGPT in the existing conversation | Yes | [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57); `DPT-PLAN-017_r2_Findings_Response` on its branch |

**The two messages** for policy r3 and A1 can be sent now; the package is public since 2026-12-23. At the acceptance of the preview, not before: is a look in phone size enough, without a real phone?

**Later, before U04:** permission to store and to show the name and the brand of the first perfume, answered together. **Later:** U1 (security review of r14), U3 (who answers the claims) and W1 (route for W-R7). **Only inside BatchA:** DATA-01, DATA-04, SEQ-01, all PENDING.
