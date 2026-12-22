---
id: DPT-PLAN-015-U02-PROPOSAL
project: DoomParfum By TK
type: task_proposal
status: proposed
owner: human-owner
updated: 2026-12-22
revision: r2
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# U02: identity and edition policy (PROPOSED, r2)

**For:** the independent planning reviewer, then the Human Owner. **Not authorized, no task ID assigned, nothing started.** This document accepts no claim, gives no right to store or show, and changes no accepted contract.

r1 was published in Draft PR #50 at `cc529634c1fa88a75952b3578ffc4f7f09725cdb`. r2 turns its six rules into a policy for the whole catalogue, after the first real check ([[DPT-PLAN-015_I1_Manufacturer_Reference_Result]]).

## 1. What the policy decides

For each source record: **which real product is it, how sure are we, and which existing database field may it fill?**

| Topic | Rule in one sentence |
|---|---|
| Proof | The house proves its product; our dataset only tells us what to look for |
| Edition | An edition is written down only if the house states it. "Not stated" is a valid answer; a guess is not |
| Similar names | Every similar product of the same house is named and ruled out before a match |
| Merging | Never automatic. One source key leads to at most one product |
| Different notes | Both lists stay, each with its source |
| Ownership | Nobody has to own the perfume |

**Scope:** all 1,479 perfumes and 160 houses of the dataset. The registry of 226 brand candidates and the 420 materials stay as they are. The five-record pilot only tests the process.

**Waits for:** U01 with accepted claims, and DATA-01. The contract text can be reviewed earlier.

## 2. Evidence

| Class | What it is | What it can prove |
|---|---|---|
| **H, house** | Product page, catalogue, packaging or a written answer of the house, seen by a person or read with permission | Name, concentration, edition, size, the house's notes |
| **L, independent list** | Trade-fair, trade-register or similar entry | That the house exists and which site is its own |
| **D, dataset** | Our files, including `perfumes.csv` | What the source says, and which products need to be told apart. **Never** that its own statement is true |
| **S, search result or shop** | Text of a search engine, a retailer or a review | Where to look. Never enough alone |

- For each piece of evidence, keep: class, address or object, time, who looked, and what was stated. Copies only where the terms allow them.
- **Supported is not accepted.** Evidence makes a claim *supported*. It becomes *accepted* only by the decision in section 7.
- If a site refuses automated requests, automation stops there. A person may look, or the house may be asked.

## 3. Product, concentration and edition are separate

| Fact | Allowed answers | If unknown |
|---|---|---|
| **House** | As the house names itself | The record stays OPEN |
| **Product name** | As the house writes it | The record stays OPEN |
| **Concentration** | As stated for this product | The field stays empty and the record stays OPEN |
| **Edition** | `STATED` (its wording), `NOT STATED` (house evidence was read and says nothing), `NOT CHECKED`, `CONFLICT` | `edition_label` stays empty for everything except `STATED` |
| **Year** | Only a stated year of this product | Stays empty (DATA-04) |
| **Size** | As stated | Belongs to a product variant, not to identity |

1. Two concentrations with the same name are two products, unless the house says otherwise.
2. A word in a name, such as "Intense" or "Collector's Edition", is part of the name. It becomes an edition only if the house uses it that way.
3. A year, a new bottle or a different note list is a reason to check. None of them creates an edition.
4. **`NOT STATED` may be accepted** if the house currently shows exactly one product with this name and concentration. The page then says nothing about the edition. New evidence reopens the record.

Rule 4 matters for all 1,479 perfumes, because no source record states an edition. See section 8, question 1.

## 4. Similar names and wrong merges

1. **Match by exact source key**, never by similar spelling.
2. **List the neighbours first:** products of the same house whose names are equal, begin alike, or differ only in spacing or punctuation. Look in the dataset *and* in the house's present range. The first check needed both: "9 AM – Pour Femme" is not in our dataset.
3. **Say what tells them apart:** full name, concentration, the house's own page. Notes are a hint, not proof.
4. **If two candidates remain, the record is OPEN.** The most likely one is not chosen.
5. **No automatic merge.** If two keys seem to be one product, that is its own decision, "same product", with proof and a second person. Until then both stay separate.
6. **Everything can be undone:** a new decision replaces an old one, and the old one stays readable. No source record is deleted or rewritten.

| Known case | Treatment |
|---|---|
| `afnan-9pm` ("9 PM Night Out") and `afnan-9-pm` ("9 PM") | Different names. Two records |
| `afnan-supremacy-collectors-edition` and the same key with `-2` | Same name except for an apostrophe. Two records, both OPEN until the house shows one or two products |
| `balmain-bleu-infini` and `balmain-bleu-infini-toilette` | Same name, different concentration. Two records |

## 5. When sources disagree about notes

1. Every note label stays as its source wrote it, with source, layer, place in the source and time.
2. For each pair of labels, record the relation: **equal, more general, different, or only here**. This changes neither label.
3. Lists of two sources are never mixed into one, and there is no automatic winner.
4. A note is shown as the maker's wording only if the maker used it.
5. A disagreement about notes does not stop an identity that is otherwise proved. If fewer than half of the labels agree, check first that it is the same product. This limit is a starting value, to be tested in the first batch.
6. Which list a visitor sees is decided later, under DATA-03 and DATA-05. The 43 naming proposals, the 44 records on hold and the Khamrah conflict stay untouched.

## 6. How this works for 1,479 records

### Sorting, by program

Sorting decides only how much care a record needs. It never decides what a product is. Counted on 2026-12-22 from the retrieved `perfumes.csv`:

| Group | Meaning | Records |
|---|---|---:|
| **A, clear** | Concentration given, no similar name in the house, no signal word in the name | 812 |
| **B, similar** | A same-house name is equal, begins alike or differs only in punctuation, or the name has a word such as "Intense", "Sport" or "Pour Femme" | 472 |
| **C, no concentration** | As A, but the concentration is missing | 195 |
| **Total** | | **1,479** |

The word list is the author's and needs review. `afnan-9-am` is in group B. The 44 records on hold are not released by any group.

### Checking, house by house

1. **House first, once:** real name, own site, terms, and the permitted way to read its product list.
2. **Then all its records together:** one product list or one written answer can serve many.
3. **Order:** the five pilot records, then one medium-sized house as a trial, then the largest houses. The 20 largest hold 695 records, the 40 largest 994.
4. **Access,** in this order: written answer or list from the house; permission for automatic reading; a person who reads the pages. Without any of these the records stay OPEN.
5. **After the trial:** measure the time for each record and the share that stays OPEN. Only then plan dates.

### Safeguards

- Each record gets its own decision. Nobody approves a house or a group as a whole.
- One wrong product reopens every record of that batch.
- Progress is always given as ACCEPT, OPEN, REJECT and not started, and the four add up to 1,479.
- Records that stay OPEN are kept. They are not deleted, filled in or counted as done.

**What this means for the live site:** the real catalogue grows house by house. It will show fewer than 1,479 perfumes until enough records are accepted.

## 7. Decision for one record

```text
SOURCE KEY AND ROW:                         GROUP: A | B | C
REAL HOUSE:            <name> | OPEN
REAL PRODUCT:          <name> | OPEN
CONCENTRATION:         <as stated> | NOT STATED | OPEN
EDITION:               STATED <wording> | NOT STATED | NOT CHECKED | CONFLICT
PROOF:                 <class, address or object, time, who looked>
DIFFERENT FROM:        <each similar product, and what tells it apart>
NOTES COMPARED:        <equal / more general / different / only here>
OTHER CONFLICTS:       <none, or both statements>
RESULT:                ACCEPT | OPEN | REJECT
DECIDED BY, TIME:
CHECKED BY (another person), TIME:
```

**ACCEPT needs all of these:** an accepted U01 claim; class H for name and concentration; every neighbour ruled out; edition `STATED` or `NOT STATED`; and a second person. Otherwise the result is OPEN.

**Example, `afnan-9-am`, as of 2026-12-22: OPEN.** House supported by H and L. Name and concentration known only from search results, class S. "Dive" and "Pour Femme" told apart, also only from S. Edition `NOT CHECKED`, because the product page could not be read. Missing: one look at the page by a person, the U01 acceptance, and a second person.

## 8. Relation to DATA-02, and questions for the reviewer

DATA-02 is accepted as a design and **stays unchanged**. It asks for "independently reviewed exact identity, edition, concentration" and allows no alias, canonical merge or database write.

| No. | Question | Proposal | If the reviewer disagrees |
|---|---|---|---|
| 1 | Does an edition recorded as `NOT STATED` satisfy "exact edition"? | Yes, under section 3 rule 4 | Every record without a stated edition stays OPEN, or the Owner amends DATA-02 |
| 2 | Is an unknown concentration ever acceptable? | No. The field may stay empty in our notes, but the record is OPEN | – |
| 3 | Who counts as independent? | A person who did not make the decision. If only the Owner decides, the record says `OWNER_SELF` | The Owner decides in U3 of [[DPT-PLAN-015_Owner_Decision_Packet_S7]] |
| 4 | May a second person check only a sample of group A? | **Not proposed now.** Possible after the trial, but only with an amendment of DATA-02 | – |

Not proposed either: showing records that only the dataset supports. DATA-02 says that missing evidence means no mapping.

## 9. Tasks and mapping

| Task | Content | Result |
|---|---|---|
| **U02-1 contract** | Sections 1 to 8 | One planning PR, independently reviewed |
| **U02-2 evidence** | House and first perfume | Private evidence with hash, address and time |
| **U02-3 decision** | One form for each record: `afnan`, `afnan-9-am`, then the rest of the pilot | ACCEPT, OPEN or REJECT |
| **U02-4 trial** | One medium-sized house | Measured effort; word list and limits corrected |

| Claims of the first record | Existing target | Open |
|---|---|---|
| 001, 003, 027 (keys) | None. Used to match and to link the source | – |
| 002 | `perfume.name` | – |
| 004, 028 | `brand.name`; the perfume points to it with `brand_id` | Both must name the same house |
| 006 | `perfume.concentration_code` | Meaning of the label |
| 005 | `perfume.release_year` stays empty | DATA-04 |
| 009 to 012 | `perfume.notes.top`, `.heart`, `.base`, `.general` | A reviewed note for every label; three labels differ from the maker's |
| 013 | None for a perfume. Belongs to the source record | – |
| 007, 008, 029 to 032 | Fields exist | Not needed for the first page |

`perfumes.brand_id` and `perfumes.name` may not be empty. `edition_label`, `concentration_code` and `release_year` may. The database has no place for the reason why an edition is empty; it stays in the decision record. Any field without a target stays `NOT_DEFINED`.

## 10. Accepted when

1. Another person, given the same proof, reaches the same result.
2. These cases pass on paper. **SPECIFIED, NOT RUN.**

| Case | Must end as |
|---|---|
| A similar key is offered instead of the exact one | REJECT |
| A second product of the same house is found that the dataset does not have | OPEN until told apart |
| Two records with the same house and name | Two records, both OPEN; no merge |
| Same name, two concentrations | Two records |
| House evidence read, no edition wording, one product | ACCEPT with `NOT STATED`, if question 1 is answered yes |
| Product page refused, nobody looked | OPEN, `NOT CHECKED` |
| A shop page or search result as the only proof | OPEN |
| Dataset and maker name different notes | Both lists kept |
| Concentration missing in the dataset and not stated by the house | OPEN |

3. No new field, alias, merge or permission is created.
4. The Owner accepts the contract, and later each record.

**Not included:** permission to store or show, note vocabulary, images, database writes. U04 to U07 are in [[DPT-PLAN-015_U04_U07_Task_Proposals]].
