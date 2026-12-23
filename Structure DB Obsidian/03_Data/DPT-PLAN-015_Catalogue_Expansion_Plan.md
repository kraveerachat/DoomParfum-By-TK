---
id: DPT-PLAN-015-EXPANSION
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, catalogue]
source_of_truth: "../../README.md"
---

# From five records to the whole catalogue

For the Human Owner and the reviewer of the U02 policy. It proposes in which order 1,479 perfumes of 160 houses can be reviewed. **Nothing is authorized, retrieved, imported or accepted.** The rules for one record are in [[DPT-PLAN-015_U02_Task_Proposal]]; this page only orders the work.

Counted on 2026-12-23 from the two retained dataset files, whose hashes equal those in our claim packet. The full list by house stays private.

**Changed after the external review of 2026-12-23** (U02-03, U02-04): the pilot is counted as two perfumes, a batch and a work bundle are different things, and the order is now the same as in policy r3.

## 1. Recommendation

**Review house by house, in small batches, and measure the first trial before planning any date.** One house page or one written answer can serve all products of that house. A batch by note, year or letter would lose this advantage.

## 2. Groups of brands

The dataset has a label for each house. **It is a claim of the source, not our classification.** Our own rule keeps two things apart: where a brand comes from, and its position in the market ([[Brand_Taxonomy]]).

| Label in the source | Houses | Perfumes | May we use it as our group? |
|---|---:|---:|---|
| `designer` | 72 | 609 | Not yet. Same word as ours, but not checked for any house |
| `niche` | 52 | 386 | Not yet, for the same reason |
| `arabian` | 16 | 324 | No. It mixes origin with market position |
| `heritage` | 18 | 150 | No. Not in our taxonomy |
| `artisan` | 2 | 10 | No. Not in our taxonomy |
| **Total** | **160** | **1,479** | |

| Group asked for | What we can say today |
|---|---|
| **Designer / counter** | Only the source's `designer` label. The source has no label for "counter". Whether a brand is sold at a counter needs its own evidence for each country |
| **Niche** | Only the source's `niche` label |
| **Regional** | A country is given for 158 houses, as a claim. **No house has the country Thailand or Indonesia** |

**Thai and other regional brands need other sources.** The four Thai brands of requirement R22, BE CHERIE PARFUM, SÚNDALO, La Palette and SCENTERY, are not in the 1,479 records. They belong to the separate research list of 226 candidates. For them, the brand itself is the first source, with its own permission and its own plan.

**A group is set for a house only when** its origin or position is stated by the house or by a named independent source, with address and date, and a second person agrees. Until then the page shows no group. The order below does not need any group.

## 3. Order of the work

A, B and C are the sorting groups of the policy: A clear, B similar names, C no concentration. They only set an order; they are not validated and decide nothing.

- **A batch** has one house and at most 25 perfumes. Evidence and decisions always belong to one house.
- **A work bundle** is what one person takes on in one sitting. It may hold several very small houses, but each keeps its own evidence, its own neighbour list and its own decisions.

| Wave | Houses | Perfumes | A / B / C | Batches | Work bundles | Share after this wave |
|---|---:|---:|---|---:|---:|---:|
| **0. Pilot:** two perfumes of `afnan` | 1 | 2 | 0 / 2 / 0 | 1 | 1 | 0.1 % |
| **1. Trial:** `mancera` | 1 | 14 | 12 / 1 / 1 | 1 | 1 | 1.1 % |
| **2. Houses with 11 to 25, mostly clear** | 11 | 177 | 161 / 16 / 0 | 11 | 11 | 13.0 % |
| **3. Large houses, 26 and more**, with the other 51 of `afnan` | 7 + `afnan` | 423 | 195 / 129 / 99 | 23 | 23 | 41.6 % |
| **4. Other houses with 11 to 25** | 28 | 470 | 186 / 238 / 46 | 28 | 28 | 73.4 % |
| **5. Houses with 4 to 10** | 48 | 278 | 177 / 60 / 41 | 48 | 48 | 92.2 % |
| **6. Houses with 1 to 3** | 64 | 115 | 81 / 26 / 8 | 64 | 8 | 100 % |
| **Total** | **160** | **1,479** | **812 / 472 / 195** | **176** | **120** | |

`afnan` is one house and is counted once. The share counts perfumes *looked at*, not accepted ones. Records of groups B and C will often stay OPEN. Under DATA-02 as it stands, so will every record without a stated edition (ED1, policy section 8).

- **Start small.** The pilot is two perfumes of `afnan`. The rest of that house follows only after the trial.
- **Why `mancera` for the trial:** 14 perfumes, and all three sorting groups occur. It says nothing about the quality of the house. Alternative: `clive-christian`, 10 perfumes, 6 / 3 / 1.
- **Medium houses before large ones:** the method should be stable before the difficult names. The external reviewer agreed, and policy r3 has the same order.
- **Stop rule:** no new wave starts before the numbers of the one before it are known.

## 4. One batch, step by step

| Step | Once for | Work | Result |
|---|---|---|---|
| 1 | The two files | Retrieval time, hash, licence statement | Done for these two files |
| 2 | House | Real name, own site, terms, permitted way to read | House ACCEPT or OPEN |
| 3 | House | List all products of the house, in the dataset and in its present range | Neighbour list |
| 4 | Batch | Compare name, brand and concentration with the house's evidence | Form filled for each perfume |
| 5 | **Each perfume** | Decision: ACCEPT, OPEN or REJECT | One decision, never one for the batch |
| 6 | **Each perfume** | A second named person checks the same proof | The batch closes when every record is checked |
| 7 | Batch | Permission to store and show, field by field | Only then U04 |

### Least evidence for a batch

| For | Needed |
|---|---|
| **House** | Its own statement of its name (class H), and one independent entry that names the site (class L) |
| **Each perfume** | Name and concentration from the house (class H); every similar product told apart; edition `STATED`. `NOT STATED` is enough only once amendment A1 to DATA-02 is in force ([[DPT-PLAN-015_DATA-02_A1_Review_Handoff]], section 4) |
| **Batch** | Address, time and person for every look; a second named person; terms of the site noted; `HISTORY NOT CHECKED` where earlier products were not looked at |
| **Not enough** | A search result, a shop, a review site, or our dataset alone |

If a house gives no access, its records stay OPEN and the next house begins. Nothing is guessed to fill a gap. The 44 records on hold stay on hold; a batch checks first whether it contains one.

## 5. How much work it is

| Goal for all records | Claims to review |
|---|---:|
| Name and brand: 4 for each perfume, 2 for each house | 6,236 |
| **Least for an identity:** the same, plus the concentration of the 1,228 perfumes that have one | **7,464** |
| All fields: 13 for each perfume, 6 for each house | 20,187 |

These are the author's planning figures. The author counted them again from the two retained files on 2026-12-23, with the same result for every number on this page. Nobody else has checked them.

**Correction:** earlier pages counted only name and brand. An identity also compares the concentration, so that claim must be accepted too.

**Recommendation:** the identity claims first. Notes come later, because every note label needs its own review.

**Copied correctly, claim by claim?** That our file equals the publisher's file proves the copy of the file. It does not prove that a claim was taken from the right row and field, or that it is true. A proof for the whole file could replace the single checks **only through an approved revision of the U01 contract.** Until then every claim is checked.

## 6. What to measure in the trial

| Number | Used for |
|---|---|
| Minutes for each house and each perfume | The first honest time plan |
| Share of ACCEPT, OPEN and REJECT, for A, B and C | Order of the later waves |
| Records with `STATED`, `NOT STATED`, `NOT CHECKED` and `CONFLICT` | What A1 really changes |
| Records that stay OPEN because a similar product is no longer sold | Whether the rule for old products is too strict |
| Records that the second person decides differently | Whether the rules are clear |
| Houses without access | Whether to write to houses first |

Progress is always given as ACCEPT, OPEN, REJECT and not started, and the four add up to 1,479. Today: 0, 0, 0 and 1,479.

## 7. What it waits for

U01 accepted and BatchA authorized; U02 policy accepted; amendment A1 in force, for every record without a stated edition; the pilot finished; a named person for the first and the second look. Collecting evidence for a whole house is new retrieval and needs its own approval by the Owner.
