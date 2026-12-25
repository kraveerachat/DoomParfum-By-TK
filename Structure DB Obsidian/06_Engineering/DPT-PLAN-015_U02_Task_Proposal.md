---
id: DPT-PLAN-015-U02-PROPOSAL
project: DoomParfum By TK
type: task_proposal
status: accepted-planning-u02-nb-only
owner: human-owner
updated: 2026-12-25
revision: r4
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# U02: identity and edition policy (r4)

> [!NOTE]
> **U02-NB accepted** by the Human Owner on 2026-12-25, as the planning contract for names and brands. Accepted version: this file at commit `8550fbbd140c0b2bb69f9f476803ef1920888d64`, SHA-256 `3da56a65cd744c3b79be2bc08628b29d7eb05e1aa41b18397f648912f919022d`. Independent planning review before that: ACCEPT AS PLANNING, U02-NB only ([[2026-12-25_Consolidated_Planning_Review]]). Decision: [[Post_PR30_Owner_Decision_Register]], section 20.
>
> Since that version only the status, the title and this note have changed. The text below is the accepted text, word for word; its remark that nobody has reviewed r4 yet describes the day it was written. It comes into force on `main` when the Owner merges the pull request that holds it.
>
> **Not accepted by this:** amendment A1 and option B, U02-MN (materials and notes), U02 as a whole, any claim, identity, right, database write or building.

**For:** the independent planning reviewer, then the Human Owner. **Not authorized, no task ID assigned, nothing started.** This document accepts no claim, gives no right to store or show, and changes no accepted contract. **DATA-02 stays in force word for word.**

| Revision | Published at | Change |
|---|---|---|
| r1 | `cc529634c1fa88a75952b3578ffc4f7f09725cdb` | Six rules |
| r2 | `b7456f8e25a209c12f64964e323bf0bf34d51282` | A policy for the whole catalogue, after the first real check ([[DPT-PLAN-015_I1_Manufacturer_Reference_Result]]) |
| r3 | `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c` | Answers U02-01 to U02-04 of the bounded external review ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]) |
| **r4** | This revision | Three corrections after the advisory reading of r3: claim and identity (sections 1, 2, 7), documents of different dates (section 4), names and brands apart from materials and notes (section 9) |

**What r4 changes, and nothing else:**

1. **A claim and an identity are accepted in two different places.** r3 said in one sentence that a claim becomes accepted by the decision of section 7, and in another that it does not. The second is right.
2. **An older document of the house can help to tell two products apart.** The rules and the limits are new. r3 left it open whether both products had to be shown at the same time.
3. **Names and brands are one part of U02, materials and notes are another.** r3 had no rule for `mint` and `bergamot` and did not say so.

Two small things follow from that: condition 6 of section 7 now waits for amendment A1 to be **in force**, because the Owner's choice of a direction could have been read as enough; and the form has a version number (DATA-05).

*Where this comes from:* ChatGPT's continuing advisory reading of r3. The author received these three points in the Owner's instruction of 2026-12-25, not the original answer. **It is advice, not a verdict on r3, and nobody has reviewed r4 yet.** The conditions of option B in section 8 are unchanged word for word.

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
| **Claim** | Does our value repeat what the source says, and is it accepted as a statement of that source? | **Only in U01**, claim by claim |
| **Identity** | Which real product and house is it? | **Only in U02**, section 7, record by record |
| **Rights** | May this field be stored? May it be shown? Two answers | Rights record, given by the Owner; checked in U04 and U05 |
| **Display** | Does the page show it, and how? | U07 |

- An accepted claim says what the *source states*. It does not say which product that is, or that the statement is true.
- An accepted identity says which *product* a record means. It accepts no claim, not even the claims it was compared with.
- Neither of them is a right to store or to show, and **neither authorizes a database write.** Writing is a separate task (U04) with its own authorization.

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
- **Supported is not accepted.** Evidence can *support* a claim or an identity. A claim becomes *accepted* only in U01. An identity becomes *accepted* only by the decision in section 7. Neither one brings the other.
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

*(r4)* The two products do not have to be in one document, or on sale at the same time.

### Documents of different dates *(r4)*

A house often shows only the products it sells now. An older catalogue can then show the neighbour. Two documents of the house count together **only if all four are true:**

1. Both are class H, and it is known who issued each one and when. A document without a date counts for the day on which a person read it, and for no earlier day.
2. Each one shows the full name **and** the concentration of its product, in the same entry.
3. The names or the concentrations differ, as the house writes them.
4. No known statement of the house says that the two are the same product, that one was renamed, or that one replaced the other.

**What this proves:** the house has used two names, or two concentrations, on these dates. **What it does not prove:** that both were sold at the same time; an edition, a year or a formula; that a product is discontinued; or which of them the dataset described.

| What was found | Result |
|---|---|
| An old catalogue shows "X Intense", today's page shows "X", both with a concentration | Told apart, as of these two dates |
| The same name and the same concentration on two dates | The dates tell nothing apart. If a document speaks of a new formula or version, the edition is `CONFLICT`; otherwise it follows section 3 |
| The house writes that "Y" is the new name of "X" | **Not** told apart. OPEN until a "same product" decision (rule 2 below) |
| Two documents of the house contradict each other | `CONFLICT`, OPEN. Both statements are kept. The newer one does not win by itself |
| The neighbour is in the dataset, but in no document of the house that was read | Not told apart, OPEN. The record names what was read and its dates |
| A copy of an old page in somebody else's archive | A hint (class S), until the house confirms it |

- **Missing is not discontinued.** For a product that is no longer shown, write `LAST SHOWN <date of the newest document that shows it>`. "Discontinued" is written only if the house says so.
- **A present page says nothing about the past.** It never proves which product or version an older dataset entry meant (section 3, point 5).
- **A silent renaming is not detected.** If the house renamed a product and never says so, two records stay two. That can leave a duplicate; it never merges two products.
- **Only for telling apart.** Whether a product can be *accepted* although only an older document shows it, is not decided here. Such a record stays OPEN, and the trial counts these cases.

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
| 6 | Edition `STATED`; or `NOT STATED`, **if and when amendment A1 is in force.** The Owner's choice of option B as a direction does not fulfil this | `NOT CHECKED` |
| 7 | **Two named people:** one decides, another one checks the same proof | Nobody named |

If one is missing, the result is OPEN. **The second person** did not make the decision and did not fill in the form. If only the Owner decides, the record says `OWNER_SELF`. That is an honest label, **not a replacement for the second person,** and the record stays OPEN.

**The result of this form is an identity and nothing more.** It accepts no claim (condition 1 must be fulfilled before, in U01), grants no right to store or show, and allows no merge or database write.

### Form

```text
FORM VERSION:          U02-NB-1            POLICY REVISION: <revision and commit>
REPLACES DECISION:     <none, or number and date>
SOURCE KEY AND ROW:                         GROUP: A | B | C
U01 CLAIMS ACCEPTED:   <numbers>  | MISSING <numbers>
REAL HOUSE:            <name> | OPEN        PROOF H: ...   PROOF L: ...
REAL PRODUCT:          <name> | OPEN        PROOF H: <address or object, time, who looked>
CONCENTRATION:         <as stated> | OPEN   SAME ENTRY AS THE NAME: yes | no
EDITION:               STATED <wording> | NOT STATED | NOT CHECKED | CONFLICT
RULE FOR THE EDITION:  DATA-02 as accepted | amendment <SHA>
NEIGHBOURS, DATASET:   <each, and what tells it apart: document and date for each side>
NEIGHBOURS, RANGE:     <source, date; each, and what tells it apart>
EARLIER PRODUCTS:      <source, date; LAST SHOWN date for each> | HISTORY NOT CHECKED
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

*State since r3:* the Owner chose B as the direction on 2026-12-23. The text is a separate proposal, [[DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition]] (A1). **It is not in force.** r4 does not need it and does not change it; until A1 is reviewed by a person, accepted and merged, option A applies.

### Other answers after the external review

| Question | Answer in r3 |
|---|---|
| Unknown concentration | Never accepted. The record is OPEN |
| Who counts as independent? | Another named person (section 7). **The Owner has to name one** |
| Only a sample checked by the second person? | No |
| One proof for the whole file instead of each value? | Not here. Only by an approved U01 revision |

Not proposed either: showing records that only the dataset supports. DATA-02 says that missing evidence means no mapping.

## 9. Tasks and mapping

### Two parts of U02 *(r4)*

| Part | Decides | Does not touch |
|---|---|---|
| **U02-NB, names and brands** | Sections 1 to 8: which house, which perfume, which concentration, what is known of the edition; which house key belongs to which brand | Everything of U02-MN; family, year, address and images |
| **U02-MN, materials and notes** | What a label such as `mint` or `bergamot` means, and when it may become a note | **No contract exists. Nothing of it is decided here** |

**This policy is the contract text of U02-NB only.** The 46 claims of the pilot belong to:

| Claims | Number | Part |
|---|---:|---|
| 001 to 004, 006, 014 to 017, 019, 027, 028 | 12 | U02-NB |
| 009 to 012, 022 to 025 (note lists of the perfumes) and 033 to 046 (`mint`, `bergamot`) | 22 | U02-MN |
| 005, 007, 008, 013, 018, 020, 021, 026, 029 to 032 | 12 | Neither. Not needed for name and brand |

All 46 keep their state: 43 DEFER, 3 UNKNOWN, 0 ACCEPT. The split changes no claim.

**What U02-MN needs before any note is stored, shown or compared:**

1. What the word means: a plant, a part of it, an oil or extract, a smell, or a trade name. "Mint" can be several plants.
2. How similar materials are told apart, and which evidence counts. A perfume house is not automatically a source for botany.
3. When a material is also a note. DATA-04 is PENDING.
4. One reviewed vocabulary. Other spellings of a word are aliases, and DATA-02 accepts no alias today.
5. What happens when the dataset and the house use different words (section 5 keeps both).
6. The 43 naming proposals, the 44 records on hold and the Khamrah conflict. **None of them is released by this policy.**

**What the milestone means:**

- "U02-NB accepted" is said in exactly these words. **It never means that U02 is done.** The merged plan asks U02 for the identities of all five pilot records and for the meaning of notes; two of the five are materials.
- It allows the next *documents* for name and brand to rely on this text. The storage contract (U04) can be written and reviewed as a plan; no accepted rule makes that wait.
- It allows **no building**. The merged map puts U01, U02 and U03 before U04, without this split. If U04 is to be built for name and brand after U02-NB alone, that is a change of the map. It has to be proposed, reviewed and merged as its own planning text. This policy does not make that change.

**What the accepted decision register asks of the U02 contract** (section 15.7), and where it stands:

| Requirement | U02-NB | U02-MN |
|---|---|---|
| DATA-01 | PENDING | PENDING |
| Reviewed evidence for the five records | House and two perfumes: rules ready, evidence incomplete | Two materials: no rules |
| From `house_id` to `brand_id` | Rule in section 7; the record itself is missing | – |
| Meaning and allowed target of each field; list of `NOT_DEFINED` | The table below | Missing |
| DATA-02 tests that must fail | Cases in section 10, on paper | Missing |
| DATA-03, proof of the selected use | Only name and brand, for the first page. Rights are NOT GRANTED | Missing |
| DATA-05, format with a version for each record | Form `U02-NB-1` in section 7: one per record, with its version, the policy revision and the decision it replaces | Missing |

### Tasks

| Task | Content | Result |
|---|---|---|
| **U02-1 contract** | Sections 1 to 8, for U02-NB | One planning PR, independently reviewed |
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
| 009 to 012 | `perfume.notes.top`, `.heart`, `.base`, `.general` | **U02-MN.** A reviewed note for every label; three labels differ from the maker's |
| 013 | None for a perfume. Belongs to the source record | – |
| 007, 008, 029 to 032 | Fields exist | Not needed for the first page |

`perfumes.brand_id` and `perfumes.name` may not be empty. `edition_label`, `concentration_code` and `release_year` may. The database has no place for the reason why an edition is empty; it stays in the decision record. Any field without a target stays `NOT_DEFINED`.

## 10. Accepted when

1. Another person, given the same proof, reaches the same result. **Not shown yet.**
2. The cases below end as written. The author went through cases 1 to 9 on paper on 2026-12-23 and through 10 to 15 on 2026-12-25; the external reviewer did the same for r2. **No real record was used, and no second person has compared results on the same proof.**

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
| 10 *(r4)* | The neighbour is no longer sold; a dated old catalogue of the house shows it with another name | This neighbour is told apart; the other conditions decide | 4, different dates | The same |
| 11 *(r4)* | The neighbour is in no document of the house that was read | OPEN | 4, different dates | The same |
| 12 *(r4)* | The same name and concentration in 2019 and today | OPEN. The dates tell nothing apart and prove no edition | 3; 4, different dates; 8 | ACCEPT only if conditions 1 to 6 are met |
| 13 *(r4)* | The house writes that one name replaced the other | OPEN; its own "same product" decision | 4, rule 2 | The same |
| 14 *(r4)* | Somebody marks a claim as accepted because the identity was accepted | Rejected | 1; 7 | The same |
| 15 *(r4)* | Somebody stores a note because U02-NB was accepted | Rejected | 9 | The same |

3. No new field, alias, merge or permission is created.
4. The Owner accepts the contract, answers ED1, and later decides each record.

**Not included:** permission to store or show, note vocabulary, images, database writes. U04 to U07 are in [[DPT-PLAN-015_U04_U07_Task_Proposals]].
