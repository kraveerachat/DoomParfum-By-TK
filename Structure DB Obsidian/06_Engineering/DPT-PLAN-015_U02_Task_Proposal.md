---
id: DPT-PLAN-015-U02-PROPOSAL
project: DoomParfum By TK
type: task_proposal
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r3
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# U02: identity and edition policy (PROPOSED, r3)

**For:** the independent planning reviewer, then the Human Owner. **Not authorized, no task ID assigned, nothing started.** This document accepts no claim, gives no right to store or show, and changes no accepted contract. **DATA-02 stays in force word for word.**

| Revision | Published at | Change |
|---|---|---|
| r1 | `cc529634c1fa88a75952b3578ffc4f7f09725cdb` | Six rules |
| r2 | `b7456f8e25a209c12f64964e323bf0bf34d51282` | A policy for the whole catalogue, after the first real check ([[DPT-PLAN-015_I1_Manufacturer_Reference_Result]]) |
| **r3** | This revision | Answers U02-01 to U02-04 of the bounded external review ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]) |

**What r3 changes:** a product without a stated edition is OPEN today, and the Owner gets a real choice (section 8). The accepted claims, the proof and the second person are named exactly (section 7). "Told apart" is defined (section 4). The order of houses follows [[DPT-PLAN-015_Catalogue_Expansion_Plan]] (section 6).

## 1. What the policy decides

For each source record: **which real product is it, how sure are we, and which existing database field may it fill?**

| Topic | Rule in one sentence |
|---|---|
| Proof | The house proves its product; our dataset only tells us what to look for |
| Edition | An edition is written down only if the house states it. No statement is not a proof |
| Similar names | Every similar product of the same house is named and told apart before a match |
| Merging | Never automatic. One source key leads to at most one product |
| Different notes | Both lists stay, each with its source |
| Ownership | Nobody has to own the perfume |

**Scope:** all 1,479 perfumes and 160 houses of the dataset. The registry of 226 brand candidates and the 420 materials stay as they are. The five-record pilot only tests the process.

**Waits for:** U01 with accepted claims, and DATA-01. The contract text can be reviewed earlier.

### Four separate decisions

One "yes" never answers another question.

| Decision | Question | Where |
|---|---|---|
| **Copy** | Does our value repeat what the file says? | U01, claim by claim |
| **Identity** | Which real product and house is it? | U02, record by record |
| **Rights** | May this field be stored? May it be shown? | Rights record, U04, U05 |
| **Display** | Does the page show it, and how? | U07 |

That a file equals the publisher's file proves the copy of the *file*. It proves no fact, no identity and no right. If a proof for the whole file is to replace the check of each value, U01 needs its own approved revision first.

## 2. Evidence

| Class | What it is | What it can prove |
|---|---|---|
| **H, house** | Product page, catalogue, packaging or a written answer of the house, seen by a person or read with permission | Name, concentration, edition, size, the house's notes, **at the time it was read** |
| **L, independent list** | Trade-fair, trade-register or similar entry | That the house exists and which site is its own |
| **D, dataset** | Our files, including `perfumes.csv` | What the source says, and which products need to be told apart. **Never** that its own statement is true |
| **S, search result or shop** | Text of a search engine, a retailer or a review | Where to look. Never enough alone |

| For | Least proof |
|---|---|
| **House** | **H and L:** its own statement of its name, and one independent entry that names its site |
| **Perfume** | **H** for the full name **and** for the concentration, from the same product entry |
| **Edition** | **H** with the exact wording, or see section 8 |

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
4. **`NOT STATED` is a finding about the evidence, not a proof of the edition.** Under DATA-02 as it stands, such a record is **OPEN**. Section 8 gives the Owner the choice.
5. **Today is not the past.** A house page shows what the house sells now. It does not show which version the dataset described when it was written. Every decision says so.
6. Never derive a year, an edition or a formula from anything else.

## 4. Similar names and wrong merges

### The neighbour list

Made for each record before the decision. It has three parts, and each part names its source and date.

| Part | Where to look | If it cannot be done |
|---|---|---|
| **1. Dataset** | All records with the same house key | Always possible |
| **2. Present range** | The house's own product list, class H | The record stays OPEN |
| **3. Earlier products** | What the house says about older or discontinued products. Other sources only give hints | Write `HISTORY NOT CHECKED`. This is a stated limit |

A product belongs on the list if its name, without spaces and punctuation, is equal to ours, begins with ours, or ours begins with it; or if it differs only by a word such as "Intense", "Sport" or "Pour Femme".

### What "told apart" means

A neighbour is told apart **only if** class H shows both products with a different full name or a different concentration. Different notes, pictures or prices are a hint, not a proof. **If one neighbour is not told apart, the record is OPEN.** The most likely one is not chosen.

### Rules

1. **Match by exact source key**, never by similar spelling. A wrong key is REJECT.
2. **No automatic merge.** If two keys seem to be one product, that is its own decision, "same product", with proof and a second person. DATA-02 does not allow a merge today, so both stay separate.
3. **Everything can be undone:** a new decision replaces an old one, and the old one stays readable. No source record is deleted or rewritten.

| Known case | Treatment |
|---|---|
| `afnan-9pm` ("9 PM Night Out") and `afnan-9-pm` ("9 PM") | Different names. Two records |
| `afnan-supremacy-collectors-edition` and the same key with `-2` | Same name except for an apostrophe. Two records, both OPEN until the house shows one or two products |
| `balmain-bleu-infini` and `balmain-bleu-infini-toilette` | Same name, different concentration. Two records, each accepted only with proof |

## 5. When sources disagree about notes

1. Every note label stays as its source wrote it, with source, layer, place in the source and time.
2. For each pair of labels, record the relation: **equal, more general, different, or only here**. This changes neither label.
3. Lists of two sources are never mixed into one, and there is no automatic winner.
4. A note is shown as the maker's wording only if the maker used it.
5. A disagreement about notes does not stop an identity that is otherwise proved. If fewer than half of the labels agree, look at that record first. This number only sets the order of work. It is not tested, and **it never decides an identity in either direction.**
6. Which list a visitor sees is decided later, under DATA-03 and DATA-05. The 43 naming proposals, the 44 records on hold and the Khamrah conflict stay untouched.

## 6. How this works for 1,479 records

### Sorting, by program

Sorting decides only the order and the care. **It never decides what a product is.** The word list and the sorting rules are the author's and are not validated. Counted from the retrieved `perfumes.csv`:

| Group | Meaning | Records |
|---|---|---:|
| **A, clear** | Concentration given, no similar name in the house, no signal word in the name | 812 |
| **B, similar** | A same-house name is equal, begins alike or differs only in punctuation, or the name has a word such as "Intense", "Sport" or "Pour Femme" | 472 |
| **C, no concentration** | As A, but the concentration is missing | 195 |
| **Total** | | **1,479** |

Both pilot perfumes are in group B. Group A is no promise: a neighbour can exist that the dataset does not have. The 44 records on hold are not released by any group.

### Checking, house by house

1. **House first, once:** real name, own site, terms, and the permitted way to read its product list.
2. **Then all its records together:** one product list or one written answer can serve many.
3. **Order:** the two pilot perfumes, then the trial house `mancera`, then medium houses with mostly clear names, then the large houses. The other 51 records of `afnan` come with the large houses. Numbers: [[DPT-PLAN-015_Catalogue_Expansion_Plan]].
4. **Access,** in this order: written answer or list from the house; permission for automatic reading; a person who reads the pages. Without any of these the records stay OPEN.
5. **After the trial:** measure the time for each record and the share that stays OPEN. Only then plan dates.

### Safeguards

- **A batch holds one house.** Several small houses may be worked on in one sitting, but each keeps its own evidence, its own list and its own decisions.
- Each record gets its own decision. Nobody approves a house or a group as a whole, and nobody checks only a sample.
- One wrong product reopens every record of that batch.
- Progress is always given as ACCEPT, OPEN, REJECT and not started, and the four add up to 1,479.
- Records that stay OPEN are kept. They are not deleted, filled in or counted as done.

**What this means for the live site:** the real catalogue grows house by house. It will show fewer than 1,479 perfumes until enough records are accepted.

## 7. Decision for one record

### What must be there before anybody decides

| No. | Condition | For `afnan-9-am` |
|---|---|---|
| 1 | These claims are **accepted in U01**: `id`, `name`, `house_id` and `house` of the perfume; `id` and `name` of the house | 001, 002, 003, 004, 027, 028 |
| 2 | The `concentration` claim is accepted, if the dataset has one. It is needed to compare, even if it is never stored | 006 |
| 3 | Any other dataset value used as an argument is an accepted claim too | None planned |
| 4 | House: H and L. Perfume: H for name and concentration | House supported. Perfume missing |
| 5 | Neighbour list, parts 1 and 2 complete; part 3 done or marked | Part 2 missing |
| 6 | Edition `STATED`; or `NOT STATED`, **if and when** the Owner has approved option B in section 8 | `NOT CHECKED` |
| 7 | **Two named people:** one decides, another one checks the same proof | Nobody named |

If one is missing, the result is OPEN. **The second person** did not make the decision and did not fill in the form. If only the Owner decides, the record says `OWNER_SELF`. That is an honest label, **not a replacement for the second person,** and the record stays OPEN.

An accepted identity does not accept a claim, does not grant a right and allows no merge or database write.

### Form

```text
SOURCE KEY AND ROW:                         GROUP: A | B | C
U01 CLAIMS ACCEPTED:   <numbers>  | MISSING <numbers>
REAL HOUSE:            <name> | OPEN        PROOF H: ...   PROOF L: ...
REAL PRODUCT:          <name> | OPEN        PROOF H: <address or object, time, who looked>
CONCENTRATION:         <as stated> | OPEN   SAME ENTRY AS THE NAME: yes | no
EDITION:               STATED <wording> | NOT STATED | NOT CHECKED | CONFLICT
RULE FOR THE EDITION:  DATA-02 as accepted | amendment <SHA>
NEIGHBOURS, DATASET:   <each, and what tells it apart>
NEIGHBOURS, RANGE:     <source, date; each, and what tells it apart>
EARLIER PRODUCTS:      <source, date> | HISTORY NOT CHECKED
LIMIT:                 House evidence of <date>. It does not show the version the dataset described
NOTES COMPARED:        <equal / more general / different / only here>
OTHER CONFLICTS:       <none, or both statements>
RESULT:                ACCEPT | OPEN | REJECT
DECIDED BY, TIME:
CHECKED BY (another named person), TIME, SAME RESULT: yes | no
```

If the two people differ, the record is OPEN.

**Example, `afnan-9-am`, 2026-12-23: OPEN.** Conditions 1, 2, 4 (perfume), 5, 6 and 7 are missing. **Even after a look at the product page it stays OPEN under today's rule, if the page does not state the edition.**

## 8. Owner choice ED1: products whose house states no edition

DATA-02, accepted on 2026-12-01 as a design, asks for "independently reviewed exact identity, edition, concentration" and allows no alias, canonical merge or database write. No dataset record states an edition, so this question touches all 1,479.

| Option | Rule | Effect | Price |
|---|---|---|---|
| **A. Keep DATA-02 as it is** (in force today) | No stated edition: OPEN | Strongest proof. A record can still pass if the house states the edition, or confirms in writing which one it is | Probably very few perfumes for a long time. The first one may need a letter to the house |
| **B. Amend DATA-02: "product identity without an edition"** (recommended) | House, name and concentration are proved. The edition is recorded as `NOT STATED`, and **no edition is claimed** | The catalogue can grow. Every such record says what is not known | A weaker statement: "this product, as the house shows it on that date". The version the dataset described stays unknown |
| **C. Defer** | No identity is accepted for now | The live site starts empty | No real perfume |

**Why B:** it is honest and useful. The accepted decision packet already names "narrower exact identities" as an alternative. B needs its own reviewed amendment, merged by the Owner. **Until then A applies.**

**Conditions of B, all required:**

1. Class H was read, and exactly one product of the house has this name and concentration.
2. Every neighbour is told apart; `HISTORY NOT CHECKED` is visible in the record.
3. `edition_label` stays empty. No year, edition or formula is derived.
4. Other dataset values, notes above all, are not thereby statements about today's product. Each needs its own decision.
5. The page must not suggest a certain edition. Its wording is decided with the live texts.
6. A new edition, a second product or a contradiction reopens the record.

**Wording for the amendment, a template and NOT an answer:**

> I amend DATA-02 for records whose house evidence states no edition. Independently reviewed exact house, product name and concentration may be accepted as a product identity without an edition claim, under conditions 1 to 6 of the U02 policy r3, section 8. The edition is recorded as NOT STATED and is never filled in. Everything else in DATA-02 stays: no alias, no new field, no canonical merge, no source acquisition and no database write.

### Other answers after the external review

| Question | Answer in r3 |
|---|---|
| Unknown concentration | Never accepted. The record is OPEN |
| Who counts as independent? | Another named person (section 7). **The Owner has to name one** |
| Only a sample checked by the second person? | No |
| One proof for the whole file instead of each value? | Not here. Only by an approved U01 revision |

Not proposed either: showing records that only the dataset supports. DATA-02 says that missing evidence means no mapping.

## 9. Tasks and mapping

| Task | Content | Result |
|---|---|---|
| **U02-1 contract** | Sections 1 to 8 | One planning PR, independently reviewed |
| **U02-2 evidence** | House and first perfume | Private evidence with hash, address and time |
| **U02-3 decision** | One form for each record: `afnan`, `afnan-9-am`, then the rest of the pilot | ACCEPT, OPEN or REJECT |
| **U02-4 trial** | One medium-sized house, `mancera` | Measured effort; word list and limits corrected |

| Claims of the first record | Existing target | Open |
|---|---|---|
| 001, 003, 027 (keys) | None. Used to match and to link the source | – |
| 002 | `perfume.name` | – |
| 004, 028 | `brand.name`; the perfume points to it with `brand_id` | Both must name the same house |
| 006 | `perfume.concentration_code` | Meaning of the label. **Also needed to decide the identity** (section 7), even if it is not stored |
| 005 | `perfume.release_year` stays empty | DATA-04 |
| 009 to 012 | `perfume.notes.top`, `.heart`, `.base`, `.general` | A reviewed note for every label; three labels differ from the maker's |
| 013 | None for a perfume. Belongs to the source record | – |
| 007, 008, 029 to 032 | Fields exist | Not needed for the first page |

`perfumes.brand_id` and `perfumes.name` may not be empty. `edition_label`, `concentration_code` and `release_year` may. The database has no place for the reason why an edition is empty; it stays in the decision record. Any field without a target stays `NOT_DEFINED`.

## 10. Accepted when

1. Another person, given the same proof, reaches the same result. **Not shown yet.**
2. The cases below end as written. The author went through them on paper on 2026-12-23, and the external reviewer did the same for r2. **No real record was used, and no second person has compared results on the same proof.**

| No. | Case | Today, under DATA-02 | Decided by | With option B |
|---|---|---|---|---|
| 1 | A similar key is offered instead of the exact one | REJECT the link | 4, rule 1 | The same |
| 2 | The house has a second, similar product that the dataset does not have | OPEN until told apart | 4, parts 2 and "told apart" | The same |
| 3 | Two records with the same house and name | Two records, both OPEN; no merge | 4, rule 2 | The same |
| 4 | Same name, two concentrations | Two records; each OPEN until class H shows both | 3, point 1; 4 | Each can be accepted with proof |
| 5 | House evidence read, no edition wording, one product | **OPEN** | 3, point 4; 8 | ACCEPT, if conditions 1 to 6 are met |
| 6 | Product page refused, nobody looked | OPEN, `NOT CHECKED` | 2; 7, no. 4 | The same |
| 7 | A shop page or search result as the only proof | OPEN | 2, class S | The same |
| 8 | Dataset and maker name different notes | Both lists kept; the identity is decided separately | 5 | The same |
| 9 | Concentration missing in the dataset and not stated by the house | OPEN | 3; 7, no. 4 | The same |

3. No new field, alias, merge or permission is created.
4. The Owner accepts the contract, answers ED1, and later decides each record.

**Not included:** permission to store or show, note vocabulary, images, database writes. U04 to U07 are in [[DPT-PLAN-015_U04_U07_Task_Proposals]].
