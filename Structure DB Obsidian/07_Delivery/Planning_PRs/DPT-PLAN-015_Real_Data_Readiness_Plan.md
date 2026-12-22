---
id: DPT-PLAN-015-PLAN
project: DoomParfum By TK
type: planning_document
status: draft-for-owner-review
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, roadmap]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015: real-data readiness and the path from mock to live

Documentation only. This plan reconciles existing records. It accepts no data, answers no decision row, changes no contract, and authorizes no U05 to U13 work.

Companions: [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]] and [[DPT-PLAN-015_Owner_Decision_Brief]].

## 1. Where real data stands

No real perfume record can be shown yet. All 46 field claims of the five candidate records are unaccepted, no display right is granted, and there is no accepted login identity or live read service. The mock catalogue does not change this.

The first blocker is U01. Its contract, revision 14, is a proposal: its independent review is pending and none of its 169 acceptance checks has run (0 of 169). DATA-01, DATA-04 and SEQ-01 are answered inside U01, at BatchA step A2, so they cannot be answered formally before BatchA is authorized.

## 2. Units U01 to U13

The base is [[Post_PR30_Dependency_and_Gate_Map]], merged. Its 13 units and 22 prerequisites are unchanged. This table only adds the state on 2026-12-22.

| Unit | Purpose | Needs units | State | What must happen next |
|---|---|---|---|---|
| U01 | Human review of each claim | none | BLOCKED. Contract r14 PROPOSED; DPT-GATE-012 open | Independent review of r14, then BatchA authorization, then DATA-01, DATA-04 and SEQ-01 |
| U02 | Identity, edition and field mapping | U01 | NOT STARTED. DATA-02, -03 and -05 accepted as design; no contract | DATA-01, then a U02 contract |
| U03 | Application identity with least privilege | none | BLOCKED. Work is in IMP-APP-01, Draft #43 | #45, the W-R7 correction (#44) and the deferred independent reviews |
| U04 | Writing reviewed claims to the canonical tables | U01, U02, U03 | NOT STARTED | All three units, then its own contract |
| U05 | Read-only catalogue repository | U03, U04 | NOT STARTED | U03 and U04 accepted |
| U06 | Read-only service | U05 | NOT STARTED. Read contract READ-1 accepted as design | U05 |
| U07 | Private web pages | U06 | Mock part built: IMP-WEB-01 and -02 merged, IMP-WEB-03 local at `a9a373f`, acceptance pending. Live part BLOCKED | U06, live-rendering check LR-08-B and gate UP-G1 |
| U08 | Intake of licensed original images | U02, U03, U04 | NOT STARTED. MEDIA-01 and -02 accepted as design | Rights evidence for each asset and an intake approval |
| U09 | Private image delivery | U06, U07, U08 | NOT STARTED | U08 and display rights |
| U10 | Input readiness for matching | U02, U04 | NOT STARTED | DATA-04, closure evidence and vocabulary contract |
| U11 | One real matching method | U05, U10 | NOT STARTED | U10 and an accepted method |
| U12 | Personal cart, purchases, collection | U06, U07 | NOT STARTED | Live pages and private-write contracts |
| U13 | Private deployment and recovery | U06, U07 | NOT STARTED | Live pages, SEQ-01 and an operations approval |

The register now stands at 12 rows accepted as design and 3 unanswered (DATA-01, DATA-04, SEQ-01). [[Post_PR30_Owner_Decision_Register]] §19 supersedes earlier counts that show APP-03 as open.

**No duplicate work:** U01 continues in DPT-GATE-012, U03 in IMP-APP-01. This plan does not open a second U01 or U02 task.

## 3. Open pull requests, read on 2026-12-22

`main` moved from `fdd6c41` to `fd8404e` when #47 merged. Every branch below started from `fdd6c41` and now conflicts with `main`, only in shared append-only logs. Nothing was merged, pushed or changed on GitHub.

| PR | State | Head | Files | Conflicting files | Depends on |
|---|---|---|---|---|---|
| #43 IMP-APP-01 U03 | Draft | `84513e7e` | 183 | Backlog, Agent_Run_Log, Change_Log | #45, W-R7, deferred reviews |
| #44 W-R7 correction | Draft | `87be1cc5` | 20 | Agent_Run_Log, Change_Log | Its own acceptance (W-R7 is BLOCKED) |
| #45 M6 prefix exception | Ready for review | `8a4aa0f7` | 25 | Backlog, Agent_Run_Log, Change_Log | Independent of #43 and #44 |
| #46 post-merge records for #42 | Draft | `cf186b4c` | 4 | Agent_Run_Log, Change_Log | Record only |

Suggested order: #45, #44, #43; #46 at any point. Each conflict is resolved by keeping both sets of entries, using a merge of `main` into the branch and no history rewrite. That changes the PR head, so evidence bound to the old head must be restated. Each update needs the Owner's publication approval. #8 stays open and deferred.

## 4. From mock to live in nine stages

A stage starts only when the one before it is accepted, except where noted. This is a map, not an authorization.

| Stage | Result | Units | Exit condition |
|---|---|---|---|
| 1. Accepted facts | A person has answered each claim | U01 | Recorded answer, evidence and permitted use for each claim |
| 2. Identity and edition | Each record is bound to one house, product and edition | U02 | Accepted crosswalks; unclear cases stay out |
| 3. Backend acceptance | Application identity and canonical writes are accepted | U03, U04 | Independent acceptance and rights checked at write time. U03 can proceed beside stages 1 and 2 |
| 4. Repository and service | READ-1 results from real rows | U05, U06 | The V1.2 validator accepts live-origin results; permission, revocation and limit tests pass |
| 5. Live catalogue | The V1.2 pages read from the service | U07 | LR-08-B and UP-G1 closed; no mock text in live mode; correct error status |
| 6. Media | Licensed images replace placeholders, one asset at a time | U08, U09 | Rights for each asset. Stage 5 does not wait for this |
| 7. Matching | One real method on complete inputs | U10, U11 | Closed note domains and an accepted method. Stages 5 and 8 do not wait for this |
| 8. Personal collection | Cart list, purchases, bottles | U12 | Accepted private-write and retention contracts |
| 9. Private deployment | A recoverable private service | U13 | Accepted operations contract and a tested restore. It may directly follow stage 5 |

### What carries forward from V1.2

| Part of `web/` | At stage 5 |
|---|---|
| Contract types, strict validator, reader interface (`src/read`) | Kept. The live reader implements the same interface |
| Catalogue and record pages, state messages, paging, English and Thai | Kept. They read only validated results |
| Search form and its same-origin check | Kept after review; it accepts loopback addresses only and needs the real host |
| Page handles in process memory | Replaced or bound to the user's session. They suit one local process |
| `src/mock`, V1.1 fixtures, mock search | Not used in live mode; kept for tests |
| Known-reference list used for 404 pages | Replaced. A live answer must not reveal whether a hidden record exists |
| Family, accords and description on the record page | Mock only. READ-1 has no such fields |
| Filters and name order | Hidden unless READ-1 is amended; the pages already adapt to what a reader declares |
| HTTP 200 on the unavailable page | Must be decided with LR-08 |

Not built yet: sign-in, session handling, a service client, revocation while a page is open, and browser cache clearing at sign-out.

## 5. Work that can proceed now

1. The Owner's review of IMP-WEB-03, then its independent review.
2. The Owner's decision on #45.
3. Independent review of U01 contract r14, the first step towards any real record.
4. The Owner names a human reviewer for DATA-01, so the review can start once BatchA is authorized.

## 6. Acceptance of this plan

- P15-1: U01 to U13 agree with the merged map, with no added or removed dependency.
- P15-2: the register covers the five records and 46 claims, invents nothing and marks nothing ACCEPT.
- P15-3: the brief quotes the existing options and leaves all three rows unanswered.
- P15-4: PR states come from a read-only check with a date.
- P15-5: the roadmap authorizes nothing.
