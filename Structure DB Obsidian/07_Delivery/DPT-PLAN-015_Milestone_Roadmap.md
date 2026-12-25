---
id: DPT-PLAN-015-MILESTONES
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, roadmap]
source_of_truth: "../../README.md"
---

# DPT-PLAN-015: milestones for U01 to U13

**Newer state: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], 2026-12-23.** This page keeps the state of 2026-12-22, `main` `de3e190`. The 13 units and 22 prerequisites come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged. Milestones only group them. Nothing here authorizes work.

## 1. The shortest way to a live catalogue

```text
U01 ──► U02 ──┐
              ├──► U04 ──► U05 ──► U06 ──► U07   = first live catalogue
U03 ──────────┘
```

Media, matching and the personal collection are not on this path. Two reviews can start today and do not wait for each other: the U01 contract review and the U03 successor review. **More mock pages would not shorten it.**

### From today to one real record

The first record is `afnan-9-am` with its house: name, brand and source credit ([[DPT-PLAN-015_First_Record_Owner_Review]]).

| Step | Work | Who | Waits for | State |
|---|---|---|---|---|
| 1 | Planning review of U01 contract r14 | A named reviewer | Nothing | **Can start.** Package and handoff ready |
| 2 | Security review of r14, then the Owner accepts that reviewer (Q-F) | Another reviewer, separate computer | Step 1 | Not commissioned |
| 3 | BatchA with DATA-01, DATA-04 and SEQ-01 | Owner | Step 2 | Not authorized |
| 4 | Build the U01 record format, then review six claims | Agent, then the claim reviewer | Step 3 and its merged plan | – |
| 5 | U02: contract, proof, decision for one house and one perfume | Agent, reviewer, Owner | Step 4; the proof can be collected earlier (I1) | Proposal ready |
| A | U03 successor review, B-3, W-R7, T46 and the other open gates | Security reviewer, Owner | Nothing | **Can start.** Runs beside steps 1 to 5 |
| 6 | U04: permission, then store the record | Agent, reviewer, Owner | Steps 5 and A | Proposal ready; retrieval times known |
| 7 | U05 and U06: read it safely | Agent, security reviewer | Step 6 | Proposal ready |
| 8 | U07: sign-in, live texts, 404, page | Agent, reviewers, Owner | Step 7, L1, UP-G1 | Texts and 404 rule can be approved now |

**What makes it shorter without skipping anything:** do step A beside steps 1 to 5; collect the identity proof early; approve texts and the 404 rule now; review only six claims first, while all 46 stay in the batch.

## 2. Milestones

| Milestone | Units | State | Finished when |
|---|---|---|---|
| **1. Working website on synthetic data** | Mock part of U07 | V1 and V1.1 merged. V1.2 built, in Draft #48; review checklist ready | #48 is independently reviewed and merged |
| **2. Real data foundation** | U01, U02, U04 | U01 BLOCKED, the others NOT STARTED | One accepted record is stored with its source and rights |
| **3. Backend and live catalogue** | U03, U05, U06, U07 live | U03 built, acceptance BLOCKED; the others NOT STARTED | A signed-in person sees the accepted record, or an honest empty catalogue |
| **4. Images** | U08, U09 | NOT STARTED | One licensed image is shown privately |
| **5. Product features** | U10, U11, U12 | NOT STARTED | One real matching method; cart list, purchases and bottles |
| **6. Private deployment** | U13 | NOT STARTED | The service runs privately and a restore has been tested |

Milestones 2 and 3 run side by side. Milestone 6 may follow 3 directly.

## 3. Units

| Unit | Status and what exists | Needs | Open Owner decisions | Reviews required | Next task | Can run now? |
|---|---|---|---|---|---|---|
| **U01** human review of claims | Contract r14 proposed; 0 of 169 checks run | none | Commission the r14 review; Q-F; BatchA; then DATA-01, DATA-04, SEQ-01; who reviews the claims | Planning review first; then the security review by another model family or a person, on a separate machine and account | Planning review ([[DPT-PLAN-015_U01_Planning_Review_Handoff]]) | **Yes**, the review |
| **U02** identity and edition | DATA-02, -03, -05 accepted as design; proposal in [[DPT-PLAN-015_U02_Task_Proposal]] | U01 | I1 (how to collect proof); contract acceptance | Independent contract review | Collect identity proof, once allowed; then the contract | Proof only, after I1 |
| **U03** application login and least privilege | Service, migration 009 and tests on Draft #43. M6-PX is effective and integrated locally | none | Successor review; B-3 for s14b; W-R7 (#44); T46 | Independent review of the exact code; image evidence review | Successor review of the local checkpoint | **Yes**, the review |
| **U04** storing accepted facts | Tables exist; no writer, no contract. Retrieval times known for all five records | U01, U02, U03 | Writer and curator authority; permission to store | Contract and database security review | Contract, after U02 | No |
| **U05** read repository | Mapping proposed in [[DPT-PLAN-015_Live_Catalogue_Preparation]] | U03, U04 | Grant and policy contract | Contract and database security review | Contract draft | Draft only, if the Owner asks |
| **U06** read service | READ-1 accepted as design; sign-in service frame in U03 | U05 | none known | Independent security review | none yet | No |
| **U07** live pages | V1.2 pages and validator are reusable | U06 | L1 (404 rule); UP-G1 mechanism; D-LIVE-1 and the live texts | Functional and security review | Owner answers for L1 and the texts ([[DPT-PLAN-015_Live_Text_Review_Batch]]) | Texts and planning only |
| **U08** image intake | MEDIA-01, -02 accepted as design | U02, U03, U04 | Approval for each file | Rights review for each file | Rights evidence | Rights research only |
| **U09** image delivery | none | U06, U07, U08 | Display rights | Independent review | none yet | No |
| **U10** matching readiness | none | U02, U04 | Vocabulary, completeness, eligibility | Independent review | none yet | No |
| **U11** one real matching method | Synthetic methods only | U05, U10 | Method acceptance | Independent review | none yet | No |
| **U12** cart, purchases, collection | none | U06, U07 | Private-write contracts, one for each part | Review for each part | none yet | No |
| **U13** private deployment | Local mock preview only | U06, U07 | SEQ-01; operations contract | Operations and restore review | none yet | No |

## 4. Recommended next steps

1. Merge #46. Name the functional reviewer for V1.2 and the planning reviewer for U01.
2. Commission the U03 successor review. It does not wait for U01.
3. Answer L1 and the live texts. Both need no data.
4. Decide how the identity proof may be collected (I1).
5. After the planning review: the security review of r14, Q-F, BatchA. Then six claims first, and the rest of the 28 for the first page ([[DPT-PLAN-015_Field_to_Page_Mapping]]).

Done since the first version of this page: the localized-404 test, the search for retrieval times, and two bounded retrievals. No dates are given, because each step waits for a review or an Owner decision.
