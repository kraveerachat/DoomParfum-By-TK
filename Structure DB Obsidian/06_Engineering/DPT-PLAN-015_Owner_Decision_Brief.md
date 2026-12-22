---
id: DPT-PLAN-015-BRIEF
project: DoomParfum By TK
type: owner_decision_brief
status: pending-not-yet-answerable
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, owner-decision, planning]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Owner decision brief: DATA-01, DATA-04 and SEQ-01

All three are **PENDING**. They belong to U01 BatchA, step A2, and can be answered formally only after BatchA is authorized. This page prepares the answers and records none.

The authority is [[Post_PR30_Owner_Decision_Packet]], POST30-ODP-1 revision 1, SHA-256 `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` (hash checked 2026-12-22). [[Post_PR30_Canonical_Field_Review_Packet]] uses other labels for the same rows, such as `DATA01-REVIEW-46`. Use the labels below.

## In short

| Row | Question | Recommended | If you choose it |
|---|---|---|---|
| DATA-01 | How do we decide which source facts to trust? | `DATA01-REVIEW46-NO-PROMOTION` | A named person reviews all 46 claims one by one |
| DATA-04 | What does a missing value mean? | `DATA04-UNKNOWN-NO-CLOSURE` | Missing stays "unknown"; facts can be shown as incomplete |
| SEQ-01 | In what order do we build? | `SEQ01-SMALL-READONLY-UNITS` | Small read-only steps, each approved separately |

None of these accepts a fact, writes to a database, grants a right or starts an implementation.

## DATA-01: review of the 46 claims

| Option | Consequence |
|---|---|
| **`DATA01-REVIEW46-NO-PROMOTION`** (recommended) | Every claim gets its own answer. Most manual work, clearest record. The 43 deferred and 3 unknown claims stay so until answered |
| `NARROW-CLAIMS(revised exact subset)` | Less work and a smaller first catalogue. You must list the exact claims, and the packet needs a new revision |
| `DEFER-REVIEW` | No work now. U02, U04 and every live page stay blocked |

- **Depends on:** a named human reviewer and an authorized review task.
- **Unblocks:** work on the U02 contract.
- **Why recommended:** 46 claims is a small number, and an unclear subset would have to be reopened later.

> I accept DATA01-REVIEW46-NO-PROMOTION as the design for human review of P30-CL-001 through P30-CL-046. This accepts the process only, not any claim. Each separate decision must identify claim/provenance/version/use, reviewer and evidence; missing answers retain historical43DEFER/3UNKNOWN. No DB transition is authorized.

## DATA-04: missing values and incomplete lists

| Option | Consequence |
|---|---|
| **`DATA04-UNKNOWN-NO-CLOSURE`** (recommended) | The catalogue can show facts marked incomplete. "Does not contain this note" is never claimed without proof. Real matching stays blocked |
| `DEFER-ABSENCE-SENSITIVE-METHODS` | Postpones the methods that depend on absence |
| `REVISE-DOMAIN-POLICY(new version)` | A new written policy and a new review before anything continues |

- **Depends on:** DATA-01.
- **Affects:** U01 now, U10 (matching) later.
- **Why recommended:** it matches what the V1.2 pages already show, and it avoids telling someone a perfume lacks a note when the source is only silent.

> I accept DATA04-UNKNOWN-NO-CLOSURE as design only. Missing is unknown, not zero/false/known-empty; incomplete notes do not prove absence. No real source becomes complete or matching-eligible. An excluded note cannot pass solely because data is missing. Factual display may show authorized incomplete states without real matching.

## SEQ-01: order of work

| Option | Consequence |
|---|---|
| **`SEQ01-SMALL-READONLY-UNITS`** (recommended) | Keeps the 13 units and 22 prerequisites. The live catalogue does not wait for matching or images |
| `CLI-ONLY-DEFER-WEB` | Real data is first read by command line; the live web pages come later |
| `OWNED-MOCK-UI-FIRST(after exact UI task approval)` | Mock pages first. IMP-WEB-01 to -03 have in practice already done this under their own approvals, so it adds little now |
| `REVISE-SEQUENCE(new reviewed map)` | A new map and a new review |

- **Depends on:** the relevant DATA, APP and MEDIA rows; DATA-01 and DATA-04 are the open ones.
- **Affects:** all units, and U13 directly.
- **Why recommended:** it is the order in which the accepted contracts were written.

> I accept SEQ01-SMALL-READONLY-UNITS as sequencing design only. P30-U01..P30-U13 are aliases, not implementation allocations. Start no runtime branch from this answer. Approve exact future tasks separately after their contracts, data/principal/rights and tests are complete; Owner alone reviews and merges. KeepPR8blocked and Production unchanged.

## How to answer, when the time comes

Answer each row separately with the packet name, revision, hash, row, option, scope, "Operational / implementation authorization: NONE", and the date. The packet does not accept a general "approve all". The quoted texts are templates copied from the packet, not answers.

## Proposed Owner directions (2026-12-22)

The Owner prefers the recommended option in all three rows and intends to review the 46 claims in person. This is a direction for later, **not** an answer: the rows stay PENDING until BatchA is authorized and each row is answered in the form above. The packet asks for an "Owner-designated independent human reviewer"; U01 must confirm how the Owner fits that role. The review itself is prepared in [[DPT-PLAN-015_Field_Review_Batch_Outline]].
