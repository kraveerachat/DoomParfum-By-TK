---
id: DPT-PLAN-015-U02-REVIEW
project: DoomParfum By TK
type: review_handoff
status: ready-for-independent-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, handoff]
source_of_truth: "../../README.md"
---

# Review request: identity policy for real perfumes, r3 (U02)

For an independent reviewer: a person or an AI model that did not write the policy. **Please use a fresh session** without earlier conversation about this project. No code, no account and no private file is needed. This page and policy r3 are enough; every other link is optional.

**Why a second request:** ChatGPT read r2 on 2026-12-23 and answered CHANGES NEEDED. That reading was advisory, because it was not a fresh session ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]). r3 answers its four findings. **Only the Owner can decide that a reader who is not fresh is enough for this step.**

**One package for both reviews:** since 2026-12-23 the reviewer gets [[DPT-PLAN-015_U02_A1_Combined_Review_Package]]. It covers this page and the one for amendment A1. This page stays as background.

## 1. The project in four sentences

DoomParfum By TK is a private notebook about perfume. Its website runs on invented data today. A dataset with 1,479 perfumes and 160 houses is at hand, but no record of it is accepted as true. The policy decides how a dataset record becomes one real, clearly identified product.

## 2. What to read

| No. | Document | Why |
|---|---|---|
| 1 | **[Policy r3](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md)** | The text under review |
| 2 | [Report on r2](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-23_PR48_PR50_PR51_Bounded_External_Review_Original.txt), section 4 | The findings. If you want your own view first, read it last |
| 3 | [Expansion plan](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b5dc206527fe46502e0586083a1a3f1d584b927c/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Catalogue_Expansion_Plan.md), sections 3 to 5 | Order of the work |
| 4 | [Result of the first real check](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_I1_Manufacturer_Reference_Result.md) | Shows the rules in use |

All links are open. The findings in row 2 name the reviewer of r2; your own answer should not depend on them.

**The accepted rule, DATA-02, word for word:** "Source keys, ordinals and names are not canonical IDs or sufficient edition evidence. Require independently reviewed exact identity, edition, concentration, field meaning and existing allowlisted target. NOT_DEFINED remains unmapped. No alias acceptance, new field definition, canonical merge, source acquisition or database write."

### The policy in one minute

| Topic | Rule in r3 | Section |
|---|---|---|
| **Proof of a house** | Its own statement **and** one independent entry that names its site | 2 |
| **Proof of a perfume** | Full name **and** concentration from the same product entry of the house. A shop, a search result or our dataset is never enough | 2 |
| **Before a decision** | The claims are accepted, the proof is there, every similar product is told apart, and two named people agree. One gap means OPEN | 4, 7 |
| **Result** | ACCEPT, OPEN or REJECT, for one record at a time. No automatic merge | 4, 7 |
| **Edition** | Written down only if the house states it. Under DATA-02 a product without a stated edition stays OPEN | 3, 8 |
| **Growth** | House by house, at most 25 perfumes in a batch, one trial first. Sorting by program sets the order and decides nothing | 6 |

**After r3 was written,** the Owner chose option B of section 8 as the direction (2026-12-23). It is a separate text, amendment A1, with its own review ([[DPT-PLAN-015_DATA-02_A1_Review_Handoff]]). It is not in force, so please judge r3 with DATA-02 as it stands.

### How the numbers belong together

| Number | What it counts | Relation |
|---:|---|---|
| **1,479** perfumes, **160** houses | The whole dataset, and the goal | None is accepted |
| **5** source records | The pilot: 1 house, 2 perfumes, 2 materials | A test of the process, not the size of the catalogue |
| **46** claims | Every field of the 5 records | 2 × 13 for the perfumes + 6 for the house + 2 × 7 for the materials. 43 DEFER, 3 UNKNOWN, 0 ACCEPT |
| **28** claims | What a full first page for the pilot would use | 11 + 11 for the perfumes, 2 for the house, 4 for the materials. Part of the 46 |
| **7** claims | The least for the identity of the first perfume and its house: 001 to 004, 006, 027, 028 | Part of the 28. Both perfumes together: 12 |
| **7,464** claims | The same least amount for the whole dataset | 4 × 1,479 + 2 × 160 + 1,228 stated concentrations |
| **812 / 472 / 195** | Sorting groups A, B and C | Add up to 1,479. In all, 251 perfumes have no concentration; 56 of them are in group B |

The author counted these numbers again from the two retained files on 2026-12-23; they agree with each other and with policy r3. The files are not public, so you can check the relations but not the counts.

## 3. How r3 answers the findings

| Finding | Answer in r3 | Section |
|---|---|---|
| **U02-01** (blocks): exact edition against `NOT STATED` | `NOT STATED` is OPEN under DATA-02. The Owner chooses: keep the rule, amend it, or defer. No choice is assumed | 3, point 4; 8 |
| **U02-02** (blocks before a record): which claims, which proof, who checks | Seven claims for the first record, listed by number; H and L for the house, H for name and concentration; a second named person, whom `OWNER_SELF` does not replace; four separate decisions | 1, 2, 7 |
| **U02-03** (should change): batch with one or several houses | A batch has one house. A work bundle only plans time | 6; expansion plan 3 |
| **U02-04** (should change): neighbours, history, limits | Neighbour list in three parts; "told apart" defined; `HISTORY NOT CHECKED`; the word list and the 50 % number never decide | 3, 4, 5, 6 |

## 4. Questions

| No. | Question |
|---|---|
| R1 | Is each of the four findings answered? For each: yes, or what is missing |
| R2 | Are the three options in section 8 described fairly, and does option B say everything that an amendment of DATA-02 needs? |
| R3 | Is the list of required claims and proof in section 7 complete and free of contradictions? |
| R4 | Can a wrong merge or a wrong product still pass? Please go through the nine cases in section 10 yourself |
| R5 | Would two people with the same proof reach the same result? |
| R6 | Did r3 bring in a new problem, or weaken an accepted rule? |
| R7 | Are the two points that the author found below correct, and must they be settled before the policy is accepted? |

**Found by the author while preparing this page. r3 is not changed, because it is under review:**

1. **Two of the five pilot records have no rule.** The [merged plan](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/07_Delivery/Post_PR30_Dependency_and_Gate_Map.md) gives U02 "exact five-record identities" and the meaning of notes and aliases. r3 has rules for the house and the two perfumes, but not for the materials `mint` and `bergamot`; it says only that the 420 materials stay as they are. This does not touch a first page with name and brand. It must be settled before any note is shown. *Proposal:* say in the policy that materials are decided by a separate contract for notes.
2. **An old product can block a new one for ever.** Two similar products are told apart only if the house shows both (section 4). If one is in the dataset but no longer sold, the house may show only the other, and the record stays OPEN. This is safe but strict. 364 of the 1,479 records have a product of the same house whose name is equal or begins alike; how many of those are no longer sold is not known. *Proposal:* keep the rule, and count such cases in the trial.

**Known weak points, named by the author:** the sorting word list is not validated; earlier products of a house often cannot be checked; the nine cases were only gone through on paper; the maker's product page has not been read by anybody.

## 5. Not part of this review

Security, database code, whether any perfume may be stored or shown, images, matching, and whether `afnan-9-am` is accepted. A good result accepts no record, changes no accepted rule and starts no work.

## 6. Answer form

```text
REVIEWER:            <name or model>     WROTE ANY PART OF IT: yes | no
FRESH SESSION:       yes | no, and what was known before
DATE, TIME:
VERSION READ:        6543af45a37f6fa6c6dc7e26bc2b6dddc065717c
RESULT:              ACCEPT | ACCEPT WITH FINDINGS | CHANGES NEEDED

R1: U02-01 ... | U02-02 ... | U02-03 ... | U02-04 ...
R2: ...
R3: ...
R4: ...
R5: ...
R6: ...
R7: ...

FINDINGS
No. | Severity (blocks / should change / note) | Section | Problem | Proposed wording

CASES TRIED ON PAPER: <number, and the result>
NOT CHECKED:         <what and why>
```

Please send the answer to the Human Owner. The author answers every finding and does not change the reviewer's text. After that, the Owner decides.
