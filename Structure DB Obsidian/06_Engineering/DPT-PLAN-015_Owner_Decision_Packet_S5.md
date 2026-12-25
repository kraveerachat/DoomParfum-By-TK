---
id: DPT-PLAN-015-DECISIONS-S5
project: DoomParfum By TK
type: owner_decision_packet
status: pending
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, owner-decision]
source_of_truth: "../../README.md"
---

# Owner decision packet, 2026-12-22, second edition

Everything that waits for the Owner after session S5. It replaces the order and state in [[DPT-PLAN-015_Owner_Decision_Packet_S4]]; the wording of DATA-01, DATA-04 and SEQ-01 stays in [[DPT-PLAN-015_Owner_Decision_Brief]]. **Nothing here is answered.**

## A. Can be decided now

| No. | Decision | Choices | Recommendation | What it unlocks |
|---|---|---|---|---|
| **P1** | May the full history of #48 be published? It contains the older wording in `d95ee15` | (a) Publish as it is. (b) Publish one combined commit on top of the published head. (c) Keep on hold | **(a)** | The functional review on GitHub, then the merge of V1.2 |
| **P2** | Merge #46? It is Ready for Review, documents only | Merge, or ask for changes | **Merge** after a short read | Clean merge records on `main` |
| **L1** | What does a missing record return on a live page? Next.js 16.4.6 cannot send a complete 404 for it | (a) True 404; the text appears with JavaScript. (b) Status 200 with a complete page. (c) Ask the service first from the proxy. (d) Wait for a later version | **(a)**, with a contract amendment | The 404 part of U07 |
| **R** | The retrieval time of the five records | R1: one new retrieval of six files, with a clock. R2: accept the record of 2026-11-10. R3: leave open | **R1** | Evidence point E1; later U04 |
| **V1** | Commission the functional review of V1.2 at `1f54af8` | Yes, no | **Yes** | Acceptance of V1.2 |
| **U1** | Commission the security review of U01 contract r14 | Yes, no | **Yes** | The way to BatchA |
| **U2** | Commission the planning and data review of r14 | Yes, no | **Yes**, beside U1 | Finds gaps before the claims are reviewed |
| **U3** | Who reviews the 46 claims? | You, if the r14 reviewer confirms "independent" in writing; or a second person | **You, with that confirmation** | A review that counts |
| **S1** | Commission the U03 successor review (B-2 correction and M6-PX integration) | Yes, no | **Yes** | Fewer open U03 gates |

### P1 in more detail

`d95ee15` is a records commit. The code it carries (`9864eb6`) has older versions of two Thai interface sentences, one Thai word and parts of one mock article (Thai text and one English paragraph). The Owner later replaced them. The final text is in `1f54af8`. Today's published head `e0e5c51` already shows older wording.

| Choice | Effect |
|---|---|
| **(a) As it is** | A normal push of 8 commits. The older wording is visible in the history, not on the site or in the final files. All commit numbers in the records stay valid. Scan: no secret, no private path |
| (b) One combined commit | The older wording stays private. The reviewed commit `1f54af8` would not exist on GitHub, so the records and the review would need a second set of numbers. The local history is kept, but the branches part ways |
| (c) Hold | #48 on GitHub stays out of date and conflicts with `main`; the held branch already solves that. A reviewer must work on this computer, and V1.2 cannot be merged |

None of the three needs a force-push. A later merge with a merge commit would carry the old wording into `main`'s history under (a).

### L1 in more detail

[[DPT-PLAN-015_Mock_to_Live_Feature_Matrix]] section 2, and the task note of IMP-WEB-04 (`IMP-WEB-04_Localized_404_Spike.md`, local branch `feat/imp-web-04-localized-404-spike`). The earlier fallback, keeping the experimental function, fails for records too.

## B. Only after BatchA is authorized

DATA-01, DATA-04, SEQ-01: PENDING. Order: U1 finished, your acceptance of that review (Q-F), BatchA, then the rows one by one.

## C. Later

| Decision | When |
|---|---|
| D-LIVE-1: what Home, Notes and About show in a live build | Before U07 |
| The route for PB-1 to PB-3 in the W-R7 correction (#44) | Before U03 can be accepted |
| U02: product, house and edition for each accepted claim | After DATA-01 |
| Rights for each image file | U08 |

## How to answer

For example: "P1 a, L1 a, R1, commission V1, U1, U2 and S1." An answer starts only the step it names. It accepts no claim, grants no right, and permits no push or merge unless it says so.
