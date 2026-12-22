---
id: DPT-PLAN-015-U02-PROPOSAL
project: DoomParfum By TK
type: task_proposal
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# Task proposal U02: identity and edition

U02 was the only unit on the way to the first record without a concrete proposal. **Not authorized, no task ID assigned, nothing started.** It builds on the accepted designs DATA-02, DATA-03 and DATA-05 and on [[DPT-PLAN-015_U01_U02_Review_Readiness]], section 5. U04 to U07 are in [[DPT-PLAN-015_U04_U07_Task_Proposals]].

## 1. Goal

For each accepted claim, say **which real house, product and edition it belongs to and which existing database field it may fill**. The result is a document that the Owner accepts. U02 writes no code and nothing into a database.

**Waits for:** U01 with accepted claims, and DATA-01. The contract text can be drafted earlier, if the Owner asks for it.

## 2. Tasks

| Task | Content | Result |
|---|---|---|
| **U02-1 contract** | The rules in section 3, the form in section 4, the mapping in section 5 | One planning PR, independently reviewed |
| **U02-2 evidence** | Collect proof for the house and the first perfume, in the way the Owner allows (I1) | Private files with hash, address or object, and time |
| **U02-3 decision** | One filled form for each record: first `afnan`, then `afnan-9-am` | Accepted, open or rejected |

Second perfume, mint and bergamot follow later with the same form. The first record does not wait for them.

## 3. Rules proposed for the contract

1. Match by exact source key. Never by similar spelling. The source also has `afnan-9pm` and `afnan-9-pm`.
2. The dataset cannot prove its own statements. Proof comes from the house: packaging or its own website.
3. One clear statement of the house is enough for a name. If two good sources disagree, the record stays open and both are kept.
4. Two records are never merged automatically.
5. A decision can be replaced by a newer one. The old one stays.
6. A field without an existing target stays unmapped (`NOT_DEFINED`).

**Questions the contract must answer**

| No. | Question | Why |
|---|---|---|
| 1 | **May a perfume be accepted when its edition is not known?** | DATA-02 asks for the exact edition. The source has none. The database allows an empty `edition_label`. Proposal: yes, if packaging or product page shows only one product with this name and concentration; the page then says nothing about the edition. Otherwise the record stays open |
| 2 | Does the concentration belong to the edition? | Two concentrations are usually two products. Proposal: yes, and it needs its own proof |
| 3 | Is a photo by the Owner enough proof? | Proposal: yes, for name, house and concentration printed on it |
| 4 | Who reviews? | DATA-02 says "independently reviewed". If only the Owner reviews, the record must say so |

## 4. Form for one record

```text
SOURCE KEY AND ROW:
REAL HOUSE:            <name> | OPEN
REAL PRODUCT:          <name> | OPEN | DOES NOT APPLY
CONCENTRATION:         <as printed> | OPEN | DOES NOT APPLY
EDITION:               <as printed> | NOT STATED | OPEN | DOES NOT APPLY
PROOF:                 <private file, SHA-256, address or object, time>
DIFFERENT FROM:        <similar keys that were checked>
CONFLICTS:             <none, or both statements>
RESULT:                ACCEPT | OPEN | REJECT
REVIEWER AND TIME:
```

## 5. Mapping for the first record

| Claims | Existing target | Open |
|---|---|---|
| 001, 003, 027 (keys) | None. Used to match and to link the source | – |
| 002 | `perfume.name` | – |
| 004, 028 | `brand.name`; the perfume points to it with `brand_id` | Both must name the same house |
| 006 | `perfume.concentration_code` | Meaning of the label |
| 005 | `perfume.release_year` stays empty | DATA-04 |
| 009 to 012 | `perfume.notes.top`, `.heart`, `.base`, `.general` | A reviewed note for every label |
| 013 | None for a perfume. Belongs to the source record | – |
| 007, 008, 029 to 032 | Fields exist | Not needed for the first page |

`perfumes.brand_id` and `perfumes.name` may not be empty. So house and name are both needed before anything can be stored.

## 6. Accepted when

1. Another person, given the same proof, reaches the same result.
2. Tests on paper pass: a similar key, a missing edition, two different names, a material used as a note, a shop page as only proof. Each must end as OPEN or REJECT.
3. No new field, alias, merge or permission is created.
4. The Owner accepts the contract, and later each record.

**Not included:** permission to store or show, notes vocabulary, images, database writes.
