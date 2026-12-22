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

Companions: [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]], [[DPT-PLAN-015_Owner_Decision_Brief]] and [[DPT-PLAN-015_Field_Review_Batch_Outline]].

Revision 2, 2026-12-22: project status updated, field-review outline and Owner directions added. The unit map, the register and the decision options are unchanged.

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
| U07 | Private web pages | U06 | Mock part built: IMP-WEB-01 and -02 merged, IMP-WEB-03 in Draft #48, acceptance pending. Live part BLOCKED | U06, live-rendering check LR-08-B and gate UP-G1 |
| U08 | Intake of licensed original images | U02, U03, U04 | NOT STARTED. MEDIA-01 and -02 accepted as design | Rights evidence for each asset and an intake approval |
| U09 | Private image delivery | U06, U07, U08 | NOT STARTED | U08 and display rights |
| U10 | Input readiness for matching | U02, U04 | NOT STARTED | DATA-04, closure evidence and vocabulary contract |
| U11 | One real matching method | U05, U10 | NOT STARTED | U10 and an accepted method |
| U12 | Personal cart, purchases, collection | U06, U07 | NOT STARTED | Live pages and private-write contracts |
| U13 | Private deployment and recovery | U06, U07 | NOT STARTED | Live pages, SEQ-01 and an operations approval |

The register now stands at 12 rows accepted as design and 3 unanswered (DATA-01, DATA-04, SEQ-01). [[Post_PR30_Owner_Decision_Register]] §19 supersedes earlier counts that show APP-03 as open.

**No duplicate work:** U01 continues in DPT-GATE-012, U03 in IMP-APP-01. This plan does not open a second U01 or U02 task.

## 3. Open pull requests, second reading on 2026-12-22

`main` is `fd8404e` (PR #47). #43 to #46 started from `fdd6c41` and conflict with it, only in shared append-only logs. These states will age; check GitHub before acting on them.

| PR | State | Head on GitHub | Merges into `main`? | Local work not published | Depends on |
|---|---|---|---|---|---|
| #43 IMP-APP-01 U03 | Draft | `84513e7e` | Conflict: Backlog, Agent_Run_Log, Change_Log | Records only | #45, W-R7, deferred reviews |
| #44 W-R7 correction | Draft | `87be1cc5` | Conflict: Agent_Run_Log, Change_Log | Records only | Its own acceptance (W-R7 is BLOCKED) |
| #45 M6 prefix exception | Ready for review; planning content independently accepted | `8a4aa0f7` | Conflict: Backlog, Agent_Run_Log, Change_Log | Reconciled with `main` in `c2ce52d`; reviewed documents and receipt unchanged | Independent of #43 and #44 |
| #46 post-merge records for #42 | Draft | `cf186b4c` | Conflict: Agent_Run_Log, Change_Log | None | Record only |
| #48 IMP-WEB-03 | Draft | `e0e5c515` | Yes | Owner corrections, code `9864eb6` | Independent review |
| #49 this plan | Draft | `04195db1` | Yes | This revision | Owner planning review |

#8 stays open and deferred.

**Suggested order:** #45, #49, then #48 after its independent review; #44 and #43 when their own gates allow; #46 at any point. The reconciled #45 has no conflict with #48 or #49. #48 and #49 conflict with each other in the three logs, so the later one needs the same kind of reconciliation: keep both sets of entries, merge `main` into the branch, rewrite no history. Each update needs the Owner's publication approval.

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

## 5. Owner directions and work that can proceed

**Proposed Owner directions, stated on 2026-12-22.** They are not BatchA answers, and the three rows stay PENDING:

- DATA-01: `DATA01-REVIEW46-NO-PROMOTION`
- DATA-04: `DATA04-UNKNOWN-NO-CLOSURE`
- SEQ-01: `SEQ01-SMALL-READONLY-UNITS`

The Owner intends to review the 46 claims in person once the task and its gate are authorized. The canonical field packet asks for an "Owner-designated independent human reviewer". U01 must settle whether the Owner meets that condition, or whether a second person confirms the answers.

**Work that can proceed now:**

1. The Owner's decision on #45 and on this plan.
2. Independent review of IMP-WEB-03.
3. Independent review of U01 contract r14, the first step towards any real record.

## 6. Acceptance of this plan

- P15-1: U01 to U13 agree with the merged map, with no added or removed dependency.
- P15-2: the register covers the five records and 46 claims, invents nothing and marks nothing ACCEPT.
- P15-3: the brief quotes the existing options and leaves all three rows unanswered.
- P15-4: PR states come from a read-only check with a date.
- P15-5: the roadmap authorizes nothing.
