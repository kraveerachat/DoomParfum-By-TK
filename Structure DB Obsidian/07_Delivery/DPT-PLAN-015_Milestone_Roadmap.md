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

State on 2026-12-22, `main` `de3e190`. The 13 units and 22 prerequisites come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged. Milestones only group them. Nothing here authorizes work.

## 1. The shortest way to a live catalogue

```text
U01 ──► U02 ──┐
              ├──► U04 ──► U05 ──► U06 ──► U07   = first live catalogue
U03 ──────────┘
```

Media, matching and the personal collection are not on this path. Two reviews can start today and do not wait for each other: the U01 contract review and the U03 successor review. **More mock pages would not shorten it.**

## 2. Milestones

| Milestone | Units | State | Finished when |
|---|---|---|---|
| **1. Working website on synthetic data** | Mock part of U07 | V1 and V1.1 merged. V1.2 built, in Draft #48 | #48 is independently reviewed and merged |
| **2. Real data foundation** | U01, U02, U04 | U01 BLOCKED, the others NOT STARTED | One accepted record is stored with its source and rights |
| **3. Backend and live catalogue** | U03, U05, U06, U07 live | U03 built, acceptance BLOCKED; the others NOT STARTED | A signed-in person sees the accepted record, or an honest empty catalogue |
| **4. Images** | U08, U09 | NOT STARTED | One licensed image is shown privately |
| **5. Product features** | U10, U11, U12 | NOT STARTED | One real matching method; cart list, purchases and bottles |
| **6. Private deployment** | U13 | NOT STARTED | The service runs privately and a restore has been tested |

Milestones 2 and 3 run side by side. Milestone 6 may follow 3 directly.

## 3. Units

| Unit | Status and what exists | Needs | Open Owner decisions | Reviews required | Next task | Can run now? |
|---|---|---|---|---|---|---|
| **U01** human review of claims | Contract r14 proposed; 0 of 169 checks run | none | Commission the r14 review; Q-F; BatchA; then DATA-01, DATA-04, SEQ-01; who reviews the claims | Independent r14 review by another model family or a person, on a separate machine and account | r14 review | **Yes**, the review |
| **U02** identity and edition | DATA-02, -03, -05 accepted as design; no contract | U01 | Contract acceptance | Independent contract review | Collect identity evidence, once allowed; then the contract | Evidence preparation only |
| **U03** application login and least privilege | Service, migration 009 and tests on Draft #43. M6-PX is effective and integrated locally | none | Successor review; B-3 for s14b; W-R7 (#44); T46 | Independent review of the exact code; image evidence review | Successor review of the local checkpoint | **Yes**, the review |
| **U04** storing accepted facts | Tables exist; no writer, no contract | U01, U02, U03 | Writer and curator authority; retrieval-time rule | Contract and database security review | Contract, after U02 | No |
| **U05** read repository | Mapping proposed in [[DPT-PLAN-015_Live_Catalogue_Preparation]] | U03, U04 | Grant and policy contract | Contract and database security review | Contract draft | Draft only, if the Owner asks |
| **U06** read service | READ-1 accepted as design; sign-in service frame in U03 | U05 | none known | Independent security review | none yet | No |
| **U07** live pages | V1.2 pages and validator are reusable | U06 | LR-08 result; UP-G1 mechanism; D-LIVE-1 | Functional and security review | LR-08-B spike | **The spike**, if approved |
| **U08** image intake | MEDIA-01, -02 accepted as design | U02, U03, U04 | Approval for each file | Rights review for each file | Rights evidence | Rights research only |
| **U09** image delivery | none | U06, U07, U08 | Display rights | Independent review | none yet | No |
| **U10** matching readiness | none | U02, U04 | Vocabulary, completeness, eligibility | Independent review | none yet | No |
| **U11** one real matching method | Synthetic methods only | U05, U10 | Method acceptance | Independent review | none yet | No |
| **U12** cart, purchases, collection | none | U06, U07 | Private-write contracts, one for each part | Review for each part | none yet | No |
| **U13** private deployment | Local mock preview only | U06, U07 | SEQ-01; operations contract | Operations and restore review | none yet | No |

## 4. Recommended next steps

1. Commission three reviews in parallel: IMP-WEB-03 (functional), U03 successor review, U01 contract r14.
2. Authorize the LR-08-B spike. It is frontend only, uses synthetic data, and removes one of the two blockers of the live pages.
3. Search the private records for the original retrieval time.
4. After r14 is accepted: BatchA, the three decision rows, then the first review sittings. The 28 claims that feed the first page come first ([[DPT-PLAN-015_Field_to_Page_Mapping]]).

No dates are given, because each step waits for a review or an Owner decision.
