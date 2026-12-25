---
id: DPT-PLAN-015-DECISIONS-S7
project: DoomParfum By TK
type: owner_decision_packet
status: pending
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# Owner decision packet, 2026-12-22, fourth edition

Everything that waits for the Owner after session S7. It replaces [[DPT-PLAN-015_Owner_Decision_Packet_S6]]. **Nothing here is answered.** Done since then: the publication of #48, #50 and #51, and R-CSV.

## A. Can be decided now, most useful first

| No. | Decision | Recommendation | What it unlocks |
|---|---|---|---|
| **P2** | Merge #46 at `3d0dceec5e48720cd965759e0106b208396d25bd`? Four documents, no conflict, no comment | **Merge** after a short read | Complete merge records on `main` |
| **V1** | Who does the functional review of V1.2 (#48, code `1f54af8`)? | **Name one person who did not write it.** One checklist is ready | Acceptance and merge of V1.2 |
| **U2** | Who does the planning review of U01 contract r14? | **Name a person or a model of another family** | The first step to real data |
| **S1** | Commission the U03 successor review? | **Yes.** It runs beside U01 | Fewer open U03 gates |
| **L1** | What does a missing live record return? **R:** short redirect to a fixed page that is a real 404. **S:** real 404 at the same address, through our own small server | **R**, after an independent planning review. S only if the address must not change | The 404 part of U07 |
| **D-LIVE-1** | Do Home, Notes and About show honest text without data in the first live version? | **Yes** | The next row |
| **TXT** | Approve the 44 live texts, LT-01 to LT-44 | **Read and correct the Thai**; answer in the table of [[DPT-PLAN-015_Live_Text_Review_Batch]] | Wording for U07-3 |
| **I1** | How may proof of identity be collected? **(a)** the Owner's own photos of box and bottle, **(b)** one recorded look at the house's product page | **(a)** if a bottle is at hand, otherwise (b) | Proof for U02, ready before BatchA |
| **VAL1** | Repair the documentation check, which stops at new images? | **Yes**, accept the plan as its own small task | A complete check for #48 |
| **PUB** | Publish the new local commits: #48, #50, #51 and a new Draft for VAL1? | **Yes**, so that reviewers see the current files | Review on GitHub |

## B. After these

| No. | Decision | When |
|---|---|---|
| **U1** | Commission the security review of r14 | After the planning review, because a changed text needs a new hash |
| **U3** | Who answers the 46 claims? If the Owner does, each record says `OWNER_SELF` | Before BatchA |
| **W1** | Route for PB-1 to PB-3 in the W-R7 correction (#44) | Before U03 can be accepted |

## C. Only inside BatchA

DATA-01, DATA-04 and SEQ-01: PENDING. Order: U2, U1, Q-F, BatchA.

## Details

| No. | Read |
|---|---|
| V1 | `2026-12-22_IMP-WEB-03_Functional_Review_Checklist.md` on the branch of #48 |
| U2 | [[DPT-PLAN-015_U01_Planning_Review_Handoff]] |
| L1 | `Post_PR30_SUS1_Amendment_LR08_Localized_404.md`, revision 2, on the branch of #51 |
| I1, U3 | [[DPT-PLAN-015_First_Record_Owner_Review]] |
| VAL1 | `DPT-OPS-005_Validator_Binary_Files.md` on its own local branch |

For example: "Merged #46. V1: <name>. U2: <name>. L1 R. D-LIVE-1 yes. I1 a. VAL1 yes. Publish." An answer starts only the step it names. It accepts no claim and grants no right.
