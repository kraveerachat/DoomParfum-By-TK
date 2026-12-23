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

For an independent reviewer: a person or an AI model that did not write the policy. **Please use a fresh session** without earlier conversation about this project. No code, no account and no private file is needed.

**Why a second request:** ChatGPT read r2 on 2026-12-23 and answered CHANGES NEEDED. That reading was advisory, because it was not a fresh session ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]). r3 answers its four findings. **Only the Owner can decide that a reader who is not fresh is enough for this step.**

## 1. The project in four sentences

DoomParfum By TK is a private notebook about perfume. Its website runs on invented data today. A dataset with 1,479 perfumes and 160 houses is at hand, but no record of it is accepted as true. The policy decides how a dataset record becomes one real, clearly identified product.

## 2. What to read

| No. | Document | Why |
|---|---|---|
| 1 | **[Policy r3](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md)** | The text under review |
| 2 | [Report on r2](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-23_PR48_PR50_PR51_Bounded_External_Review_Original.txt), section 4 | The findings. If you want your own view first, read it last |
| 3 | [Expansion plan](DPT-PLAN-015_Catalogue_Expansion_Plan.md), sections 3 to 5 | Order of the work |
| 4 | [Result of the first real check](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_I1_Manufacturer_Reference_Result.md) | Shows the rules in use |

The links open once the branch of #50 is published at or after this version.

**The accepted rule, DATA-02, word for word:** "Source keys, ordinals and names are not canonical IDs or sufficient edition evidence. Require independently reviewed exact identity, edition, concentration, field meaning and existing allowlisted target. NOT_DEFINED remains unmapped. No alias acceptance, new field definition, canonical merge, source acquisition or database write."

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
R6: ...

FINDINGS
No. | Severity (blocks / should change / note) | Section | Problem | Proposed wording

CASES TRIED ON PAPER: <number, and the result>
NOT CHECKED:         <what and why>
```

Please send the answer to the Human Owner. The author answers every finding and does not change the reviewer's text. After that, the Owner decides.
