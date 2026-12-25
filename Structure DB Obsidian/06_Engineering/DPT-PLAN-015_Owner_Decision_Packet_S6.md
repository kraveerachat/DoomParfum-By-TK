---
id: DPT-PLAN-015-DECISIONS-S6
project: DoomParfum By TK
type: owner_decision_packet
status: pending
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# Owner decision packet, 2026-12-22, third edition

Everything that waits for the Owner after session S6. It replaces [[DPT-PLAN-015_Owner_Decision_Packet_S5]]. **Nothing here is answered.** Answered since then: P1 (published as it is) and R1 (retrieval done).

## A. Can be decided now, in this order

| No. | Decision | Recommendation | What it unlocks |
|---|---|---|---|
| **P2** | Merge #46 at `3d0dceec5e48720cd965759e0106b208396d25bd`? Four documents, no conflict, no reviewer comment, no automatic check | **Merge** after a short read | Complete merge records on `main` |
| **V1** | Who does the functional review of V1.2 (#48, code `1f54af8`)? | **Name one person or non-author reviewer** | Acceptance and merge of V1.2 |
| **L1** | What may a missing live record return? **A:** real 404, text appears with JavaScript. **P:** older Pages Router for this page, complete without JavaScript, more work. Or wait | **A**, as an interim rule, after an independent planning review | The 404 part of U07 |
| **U2** | Who does the planning and data review of U01 contract r14? | **Name the reviewer; do this one first** | Clear data rules, before the more expensive security review |
| **U1** | Commission the security review of r14 | **Yes, after U2**, because a changed text needs a new hash | The way to BatchA |
| **R-CSV** | One more retrieval with a clock, of `perfumes.csv` only | **Yes** | Retrieval time for the 26 perfume claims; needed for U04 |
| **S1** | Commission the U03 successor review (B-2 correction, M6-PX integration) | **Yes** | Fewer open U03 gates |
| **D-LIVE-1** | What do Home, Notes and About show in the first live version? | **Only honest, data-free sections**, as in [[DPT-PLAN-015_U04_U07_Task_Proposals]] section 6 | The live texts can be written and approved early |
| **PUB** | Publish the new local commits: #48, #50 and a new Draft Planning PR for L1 | **Yes**, if a reviewer works on GitHub | The reviewer sees the current material |

## B. Smaller questions, not urgent

| No. | Question | Note |
|---|---|---|
| **U3** | Who answers the 46 claims? | Less critical than we wrote: U01 only compares a value with a file. If the Owner answers, the record should say `OWNER_SELF` |
| **I1** | May identity evidence be collected from the house's own website, or does the Owner photograph their own bottles? | For U02. Photographs need no outside website |
| **W1** | Route for PB-1 to PB-3 in the W-R7 correction (#44) | Before U03 can be accepted |

## C. Only inside BatchA

DATA-01, DATA-04 and SEQ-01: PENDING. The wording is in [[DPT-PLAN-015_Owner_Decision_Brief]]. Order: U2, U1, acceptance of that reviewer (Q-F), BatchA.

## How to answer

For example: "Merged #46. L1 A. R-CSV yes. D-LIVE-1 as proposed. V1: <name>. Publish the three branches." An answer starts only the step it names. It accepts no claim and grants no right.
