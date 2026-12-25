---
id: DPT-PLAN-015-FIRST-RECORD
project: DoomParfum By TK
type: review_packet
status: draft-not-authorized
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, data-review, provenance]
source_of_truth: "../../README.md"
---

# First real perfume: evidence and field-review packet

What must be true before the first real perfume can appear with its name and brand. **Nothing here is answered or accepted.** The review comes after BatchA and further steps ([[DPT-PLAN-015_U01_Claim_Review_Guide]], section 6); identity work waits for U02.

> **Current state of the evidence, 2026-12-23: [[DPT-PLAN-015_First_Record_Owner_Review]], section 2.** Section 3 below shows the state before the house was looked up.

First record: perfume `afnan-9-am` with house `afnan`. The second perfume, `afnan-9-am-dive`, needs the same with claims 014 to 017.

## 1. Six claims are necessary, but not enough

> **Correction, 2026-12-23:** for the identity decision (step 2) a seventh claim is needed, **006, the concentration**, because it is compared with the house's statement. See [[DPT-PLAN-015_U02_Task_Proposal]] r3, section 7. The six below stay enough for what the first page shows.

S5 said that six accepted claims are enough for a first record. **That was too short.** Under contract r14 an accepted claim only confirms that the value was copied correctly ([[DPT-PLAN-015_U01_Planning_Review_Package]], section 1). The full chain is:

| Step | Question | Unit | State |
|---|---|---|---|
| 1 | Do the six values repeat the source correctly? | U01 | BLOCKED (BatchA) |
| 2 | Which real house, product and edition is it? | U02 | NOT STARTED |
| 3 | May we store and show the name and the brand? | Rights record, U04 | NOT GRANTED |
| 4 | Is the retrieval time known? | U04 | Yes, for house and perfume, since 2026-12-22 |
| 5 | Store it, with source, reviewer and reason | U04 | NOT STARTED |
| 6 | Read and show it | U03, U05, U06, U07 | U03 and U07 BLOCKED, U05 and U06 NOT STARTED |

## 2. Review sheet for the six claims (step 1)

For the authorized reviewer. IDs are written `P30-CL-nnn` in the packet. The source values are not repeated in this public repository.

| Claim | File, row, field | Compare | Now | Answer | Evidence reference | Reason | Reviewer, time |
|---|---|---|---|---|---|---|---|
| 027 | `houses.csv`, 3, `id` | Recorded value = file | DEFER | | | | |
| 028 | `houses.csv`, 3, `name` | Recorded value = file | DEFER | | | | |
| 001 | `perfumes.csv`, 644, `id` | Recorded value = file | DEFER | | | | |
| 002 | `perfumes.csv`, 644, `name` | Recorded value = file. Not the row of "Dive" (645) | DEFER | | | | |
| 003 | `perfumes.csv`, 644, `house_id` | Recorded value = file. Note for U02: does it equal claim 027? | DEFER | | | | |
| 004 | `perfumes.csv`, 644, `house` | Recorded value = file. Note for U02: does it equal claim 028? | DEFER | | | | |

File hashes: `houses.csv` `f076db1629fc1c07fe417811a55891bbfe70991319bf5c520766253f80cc9c18`; `perfumes.csv` `726a1a2af8aef42d801b424b086415b50f6ca33dd2189d6fbd2bcbcb442bf8e5`. The row number does not count the header line.

## 3. Identity and edition (step 2)

| Question | Acceptable evidence | Not enough | Today |
|---|---|---|---|
| Is there a house with this name? | The house's own website or packaging, captured with date and address | The dataset itself; a shop; a review site | Missing |
| Did this house release a perfume with this name? | The house's product page, or a photo of the box or bottle taken by the Owner | A similar name | Missing |
| Which edition is it? | A statement that names product and concentration together | The concentration field of the dataset | Missing. The source has no edition field |
| Is it different from "Dive"? | Two separate product statements | Two keys in the dataset | Missing |

**Rules proposed for the U02 contract:** one strong source from the house itself is enough for a name. If two good sources disagree, the claim stays open and the conflict is recorded. If the edition cannot be shown, the record may only say so; it may not pick one. Records are matched by exact key only: the source also has `afnan-9pm` and `afnan-9-pm`.

Collecting this evidence means visiting outside websites. That needs its own approval. A photo of the Owner's own bottle would need no website.

## 4. Permission to store and show (step 3)

| Item | Known | Missing |
|---|---|---|
| Licence | CC BY 4.0, stated by the publisher; read again on 2026-12-22 | Whether the publisher may license every field |
| Credit | "Scento — Scento Perfume Database", link to the database and the licence, note of changes | A place on the page; the contract already has the fields |
| Use to be permitted | — | The Owner's decision, field by field: store and show `name` and `brand` privately |
| Check date, next check | — | Entered by the person who decides |

Names of perfumes and brands may also be trademarks. Showing them to say which product is meant is usual, but no legal check was made.

## 5. All five records

| Record | Claims | Source position | Retrieval | Identity | Edition | Store / show | State |
|---|---|---|---|---|---|---|---|
| House `afnan` | 027 to 032 | `houses.csv`, 3 | Established (R1) | UNVERIFIED | — | NOT GRANTED | 5 DEFER, 1 UNKNOWN |
| `afnan-9-am` | 001 to 013 | `perfumes.csv`, 644 | Established (R-CSV) | UNVERIFIED | UNVERIFIED | NOT GRANTED | 12 DEFER, 1 UNKNOWN |
| `afnan-9-am-dive` | 014 to 026 | `perfumes.csv`, 645 | Established (R-CSV) | UNVERIFIED | UNVERIFIED | NOT GRANTED | 12 DEFER, 1 UNKNOWN |
| `mint` | 033 to 039 | `materials.csv`, 257 | Established (R1) | UNVERIFIED | — | NOT GRANTED | 7 DEFER |
| `bergamot` | 040 to 046 | `materials.csv`, 46 | Established (R1) | UNVERIFIED | — | NOT GRANTED | 7 DEFER |

**Field by field:** the 28 claims for the first page and the other 18 stay as listed in [[DPT-PLAN-015_Claim_Review_Register]]; the missing evidence for each field is in [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]], section 3. Release years (005, 018) and the founding year (030) are empty in the source and stay UNKNOWN.

## 6. What the page would show

Name, brand and source credit. "Not recorded" for the year, if saying so is permitted. "Not available" for concentration and notes until they are accepted. A placeholder instead of an image. Never a zero, an empty list or a guess.

Totals: 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
