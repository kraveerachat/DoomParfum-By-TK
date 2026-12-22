---
id: DPT-PLAN-015-FOUNDATION
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, roadmap]
source_of_truth: "../../README.md"
---

# Real catalogue: current state and the way to the first perfume

For the Human Owner. State on 2026-12-23, `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4`. This page replaces [[DPT-PLAN-015_Owner_Decision_Packet_S7]] and the state columns of [[DPT-PLAN-015_Milestone_Roadmap]]. The units and their prerequisites come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged. **Nothing here authorizes work, accepts a claim or grants a right.**

## 1. Where we are

**No real perfume is accepted yet.** What can be prepared without a decision is prepared. The next steps are reviews by people who did not write the documents.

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
| **U01**, reviewing claims | Contract r14, its planning-review package, claim register and batch outline | Planning review, security review, Q-F, G-IND, BatchA | Reviewers, then the Owner |
| **U02**, identity and edition | Policy r2 and a short review handoff | Independent review; one answer to "is an edition that the house does not state acceptable?" | Reviewer, then the Owner |
| **Retrieval data** | Real retrieval time, file hash and dataset revision for all five pilot records | Nothing for the pilot. The same two files also hold all 1,479 perfumes and 160 houses | – |
| **Enough evidence?** | For identity: U02 policy, sections 2 and 7 | For claims in general: how many sources are enough, and what to do when good sources disagree (question G3 of the U01 planning review) | U01 reviewer |
| **Right to store** | The question is prepared field by field | NOT GRANTED for any field | Owner, before U04 |
| **Right to show** | The same | NOT GRANTED for any field | Owner, before U07 |
| **Credit** | Wording recorded: "Scento — Scento Perfume Database", link, licence link, note of changes | Its place on the page (LT-23). The publisher states CC BY 4.0; its right to every field is NOT VERIFIED | Owner, with the texts |

## 3. Preparation of the live website

| Unit | Prepared | First thing to settle | Waits for |
|---|---|---|---|
| **U04**, storing | Steps of one write, tables, cases that must fail | Who may write, and how a mistake is undone | U01, U02, U03 |
| **U05**, reading | Two read functions and their rules | Which rows the application may read | U03, U04 |
| **U06**, service | Two operations, limits, shared test cases | Nothing new; READ-1 is the design | U05 |
| **U07**, pages | What V1.2 can reuse, five tasks, draft texts | L1, UP-G1, texts | U06 |

Details: [[DPT-PLAN-015_U04_U07_Task_Proposals]].

- **An honest empty catalogue is a valid first live page.** LT-41 and LT-42 are written for it. It must never be used when the service has failed; that case has its own text and status 503.
- **From V1.2 we keep** the page design, the read contract with its validator, search, list, detail page and placeholders. **We leave out** invented records, families, articles and the mock markers.

## 4. All units

"Prepare now" means documents only. It is not permission to build.

| Unit | State | Waits for | Prepare now | Needs a real record? |
|---|---|---|---|---|
| **U01** human review of claims | BLOCKED: r14 not reviewed | – | Review can start | It produces the first accepted claims |
| **U02** identity and edition | NOT STARTED; policy proposed | U01 | Review can start | It decides the first record |
| **U03** login and least privilege | Built, acceptance BLOCKED (Drafts #43, #44) | – | Successor review can start | No |
| **U04** storing facts | NOT STARTED | U01, U02, U03 | Contract text | Not for its tests; yes for the first real write |
| **U05** reading facts | NOT STARTED | U03, U04 | Contract text | No |
| **U06** read service | NOT STARTED | U05 | Little; the design exists | No |
| **U07** live pages | BLOCKED; mock part ready as V1.2 | U06 | Texts, 404 rule | No; it can start empty |
| **U08** taking in one image | NOT STARTED | U02, U03, U04 | Rights research for one file | **Yes:** an accepted perfume or note |
| **U09** storing and showing images | NOT STARTED | U06, U07, U08 | Storage options; screen-reader text in two languages | **Yes,** and one permitted image |
| **U10** data ready for matching | NOT STARTED | U02, U04 | Proposal for one note vocabulary | **Yes:** accepted notes |
| **U11** one real matching method | NOT STARTED | U05, U10 | Nothing useful yet | **Yes:** at least two perfumes with accepted notes |
| **U12** cart list, purchases, bottles | NOT STARTED | U06, U07 | Contract for the cart list only | Not for the contract; yes for real use |
| **U13** private deployment | NOT STARTED | U06, U07 | Choice of place, backup and restore | No |

U04 to U06 may be tested with invented test rows. That does not replace an accepted record.

## 5. Later features, U08 to U13

| Feature | Can run side by side | Must wait | Honest first version |
|---|---|---|---|
| **Images**, U08 and U09 | Rights research, while U01 to U03 are reviewed | Copying a file, until its exact permission exists | The Owner's own photograph of an own bottle, with a permission record |
| **Matching**, U10 and U11 | Note vocabulary, beside U04 | Any result, until two perfumes have accepted notes and DATA-04 is settled | A list of shared notes, without a percentage |
| **Collection**, U12 | Cart-list contract, beside U06 | Everything that saves private data, until sign-in is accepted | A bookmark list with shop links, no checkout |
| **Deployment**, U13 | Choice of place, beside U05 | The move itself, until U07 is accepted | One private place with a tested restore |

U13 does not wait for images or matching. U12 does not either. More detail for U08 to U12: [[DPT-PLAN-015_U08_U12_Dependencies]]. **None of this shortens the way to the first perfume.**

## 6. What must happen, and what can wait

**Must happen before the first real perfume is stored**

| No. | Blocker | Closed by |
|---|---|---|
| B1 | U01 contract r14: planning review, then security review with Q-F and G-IND | Two reviewers, Owner |
| B2 | BatchA with DATA-01, DATA-04 and SEQ-01; a named claim reviewer; six accepted claims | Owner, claim reviewer |
| B3 | U02 policy reviewed and accepted; `afnan-9-am` and its house decided, with a second person | Reviewer, Owner |
| B4 | One look by a person at the maker's page of the perfume, with address and time | Owner or a named person |
| B5 | U03: successor review for B-2, then B-3, T39, T46, C-PUBLIC-H, C-PROV and W-R7 | Security reviewer, Owner |
| B6 | Permission to store the needed fields; U04 built and reviewed | Owner, agent, reviewer |

**Must also happen before it is visible**

| No. | Blocker | Closed by |
|---|---|---|
| B7 | U05 and U06 built and reviewed | Agent, reviewers |
| B8 | V1.2 (#48) reviewed and merged, as the base of the live pages | Functional reviewer, Owner |
| B9 | L1 and amendment r3 (#51) reviewed and merged | Planning reviewer, Owner |
| B10 | The 44 texts; permission to show; UP-G1; U07 built and reviewed | Owner, agent, reviewers |

**Can wait:** images, matching, collection, deployment outside this computer, a Thai display font, concentration and notes of the first perfume, the other 40 claims, the validator follow-ups F1 to F3, more mock pages.

## 7. The shortest way

The first record is `afnan-9-am` with its house: **name, brand and source credit.** Six claims: 001 to 004, 027 and 028. Notes, year and image are shown as missing.

```text
now, side by side     U01 planning review · U02 policy review · U03 successor review
                      V1.2 review · 404 review · texts · one look at the maker's page
then                  U01 security review ► Q-F ► BatchA ► six claims ► U02 decision
when U03 is accepted  U04 store it ► U05 and U06 read it ► U07 show it
```

1. **Ask for the open reviews at the same time.** They do not wait for each other. Each reviewer needs a fresh session, and must not have written the document.
2. **Look at the maker's page once.** A person has to do it; automation may not.
3. **Approve the texts now.** They need no data.
4. **Review six claims first,** and keep all 46 in the batch.

The long steps are the U01 security review and the U03 review. No date is given, because both wait for people. How the catalogue grows afterwards: [[DPT-PLAN-015_Catalogue_Expansion_Plan]].

## 8. Open Owner decisions

| No. | Decision | Recommendation | Read |
|---|---|---|---|
| **V1** | Who reviews V1.2? | A model of another family or a person, in a fresh session | `2026-12-23_IMP-WEB-03_External_Functional_Review_Package.md` on the branch of #48 |
| **L1** | Who reviews the 404 amendment r3? Option R stays the direction | The same kind of reviewer, separate session | `2026-12-23_DPT-PLAN-011_LR08_r3_Planning_Review_Handoff.md` on the branch of #51 |
| **U02-R** | Who reviews the identity policy? | The same | [[DPT-PLAN-015_U02_Planning_Review_Handoff]] |
| **U2** | Who does the planning review of U01 r14? | The same; the Owner hands over the private files | [[DPT-PLAN-015_U01_Planning_Review_Handoff]] |
| **S1** | Commission the U03 successor review? | Yes. It is a security review with its own rules | `IMP-APP-01` notes on #43 |
| **TXT** | The 44 texts. D-LIVE-1, the three pages without data, is approved in principle since 2026-12-23 | One reading | [[DPT-PLAN-015_Live_Text_Owner_Table]] |
| **I1-P** | Who looks at the maker's page? | The Owner | [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]] |

**Later:** U1 (security review of r14), U3 (who answers the claims) and W1 (route for W-R7). **Only inside BatchA:** DATA-01, DATA-04, SEQ-01, all PENDING.
