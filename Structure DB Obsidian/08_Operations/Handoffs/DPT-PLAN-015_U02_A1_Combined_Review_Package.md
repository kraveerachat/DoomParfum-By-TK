---
id: DPT-PLAN-015-U02-A1-PACKAGE
project: DoomParfum By TK
type: review_handoff
status: pending-no-reviewer-appointed
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, review, handoff, public-safe]
source_of_truth: "../../README.md"
---

# Review package: identity policy r3 and amendment A1

For one independent reviewer, a person or an AI model, who wrote neither text. **There are two texts and two verdicts.** One may pass while the other fails. Everything here is public project information; no account, code or private file is needed. Written by the author of both texts (Claude Code). It is not a review.

| Text | Review state | In force |
|---|---|---|
| **Policy r3** (U02) | **PENDING.** No reviewer appointed | No |
| **Amendment A1 r1** (to rule DATA-02) | **PENDING.** No reviewer appointed | No |

## 1. The project and the question

DoomParfum By TK is a private notebook about perfume. Its website shows invented data today. A dataset with 1,479 perfumes from 160 houses is at hand, and none of its records is accepted as true.

- **Policy r3** says how one dataset record becomes one real, clearly identified product.
- **A1** answers one question that the policy leaves open: may a perfume be accepted if its house shows it clearly but names no edition?

## 2. The exact versions

| Text | Commit | SHA-256 of the file |
|---|---|---|
| [Policy r3](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md) | `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c` | `3e9833d9d381bb044e4bb9907f7efbd8856eaec59a2b9ae3958748c4924397cb` |
| [Amendment A1, r1](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3fbc530dfdfc956d50a5442278798d1c3a36053b/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition.md) | `3fbc530dfdfc956d50a5442278798d1c3a36053b` | `871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e` |
| [DATA-02 as accepted](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md), section 15.2 | `12f829a4e07907031d65060aceaef2b9aa1fa5a4` | In force. Quoted in full below |

> **DATA-02:** "Source keys, ordinals and names are not canonical IDs or sufficient edition evidence. Require independently reviewed exact identity, edition, concentration, field meaning and existing allowlisted target. NOT_DEFINED remains unmapped. No alias acceptance, new field definition, canonical merge, source acquisition or database write."

Please judge **r3 with DATA-02 as it stands**, and **A1 as a change to DATA-02**.

## 3. Pilot scope

Five source records test the process. They are not the size of the catalogue.

| Record | Claims | Fields, in the order of the claim numbers |
|---|---|---|
| Perfume `afnan-9-am` | 001 to 013 | `id`, `name`, `house_id`, `house`, `year`, `concentration`, `family`, `secondary_family`, `top_notes`, `heart_notes`, `base_notes`, `notes`, `url` |
| Perfume `afnan-9-am-dive` | 014 to 026 | The same thirteen |
| House `afnan` | 027 to 032 | `id`, `name`, `country`, `founded`, `type`, `url` |
| Material `mint` | 033 to 039 | `id`, `name`, `aliases`, `material_family`, `origin`, `smell`, `url` |
| Material `bergamot` | 040 to 046 | The same seven |

A **claim** is one field of one record. An accepted claim means "copied correctly", nothing more.

### The register: 46 claims, 28 of them for the first page, 7 for the first product

| Set | Claims | Number |
|---|---|---:|
| **All** | 001 to 046. State: **43 DEFER, 3 UNKNOWN (005, 018, 030), 0 ACCEPT** | **46** |
| **First page of the pilot** | 001 to 006, 009 to 013; 014 to 019, 022 to 026; 027, 028; 033, 034, 040, 041 | **28** |
| Later | 007, 008, 020, 021; 029 to 032; 035 to 039; 042 to 046 | 18 |
| **Identity of the first product and its house** | 001, 002, 003, 004, 006, 027, 028 | **7** |
| The same for both perfumes | The seven, and 014 to 017, 019 | 12 |

The seven are part of the 28, and the 28 are part of the 46. "Later" is an order of work, not a rejection. The [full register](https://github.com/kraveerachat/DoomParfum-By-TK/blob/d0012e2abd3577015d04f94af246832edff96f17/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_Claim_Review_Register.md) shows each claim in its own row.

**The seven claims are required, not sufficient.** The first product also needs proof of the house, proof of name and concentration from the maker, similar products told apart, an answer about the edition, and two named people. Today `afnan-9-am` is **OPEN**: no claim is accepted, nobody has read the maker's page, and no second person is named.

## 4. The proposed rule for editions

| Finding | Meaning | Policy r3 with DATA-02, in force | With A1 |
|---|---|---|---|
| `STATED` | The house names the edition | Can be accepted | The same |
| `NOT STATED` | Somebody read the house's own evidence, and it names no edition | **OPEN** | **May** be accepted, without an edition claim, if all conditions are met |
| `NOT CHECKED` | Nobody read it, for example because the page refused | OPEN | OPEN |
| `CONFLICT` | Two versions, a "new formula", or sources that disagree | OPEN | OPEN |

**Conditions of A1, in short:** (a) accepted claims; (b) house, name and concentration proved; (c) exactly one such product; (d) no hint of a second version; (e) every similar product told apart; (f) unchecked history is stated; (g) two different named people. The edition field stays empty, no year or "original" is entered, and anything found later reopens the record.

**Why it matters:** none of the 1,479 records states an edition. Without A1 a record passes only if the house itself names one.

## 5. Similar names and products no longer sold

**The rule in r3, section 4:** each similar product of the same house must be "told apart", which means that the house's own evidence shows both with a different full name or concentration. If not, the record is OPEN. Nothing is merged automatically.

| Counted in the dataset | Records |
|---|---:|
| Equal or alike-beginning name in the same house | 364 |
| Of these, equal name | 4 |
| No concentration given | 251 |

For the first perfume the known neighbours are "Dive", which is in the dataset, and "Pour Femme", which was seen only in search results.

**Concern: a product that is no longer sold.** The dataset may contain an old product, while the house's present list shows only the new one with a similar name. Then the house does not show both, and the new one stays OPEN. How many records this touches is not known.

*The author's view, for you to judge:* r3 counts a catalogue, packaging or a written answer of the house as its own evidence. An old catalogue or a letter could therefore show the old product. But r3 does not say whether **two documents of different dates** may together "show both". One sentence would settle it: "The two products may be shown by different documents of the house; each document is named with its date." r3 is not changed while it is under review.

## 6. Missing: rules for materials and notes

The merged plan gives U02 the exact identities of **all five** pilot records and the meaning of notes and aliases. r3 has rules for the house and the perfumes, but **none for `mint` and `bergamot`.** What is missing:

| Question without a rule | Example |
|---|---|
| When is a material of the dataset the same thing as a note on a perfume? | Is the material `bergamot` the note "Bergamot"? |
| How are general and exact labels related? | "Bergamot" and "Calabrian bergamot" |
| When is another name an alias, and in which language? | Claims 035 and 042 |
| What counts as proof, since no house "owns" a note? | A house page proves a perfume, not a note |
| Who decides, and is a second person needed? | – |

**Effect:** four of the 28 first-page claims (033, 034, 040, 041), and every note list. **No effect** on the seven claims or on a first page with name and brand.
**Proposal:** a separate contract for notes, needed before any note is shown, and one sentence in the policy that says so. *Please say whether this is enough, or whether r3 must be completed first.*

## 7. From 5 records to 1,479

| Step | Size | Rule |
|---|---|---|
| Pilot | 1 house, 2 perfumes, 2 materials | Tests the process |
| Trial | House `mancera`, 14 perfumes | Measures time and the share that stays OPEN |
| After that | House by house, at most 25 perfumes in a batch: 176 batches for 160 houses | A batch has one house. Nobody accepts a house or a sample as a whole |
| Order of care, sorted by program | 812 clear, 472 similar, 195 without concentration | Sorting never decides an identity |
| Claims for the least identity | 7,464 = 4 × 1,479 + 2 × 160 + 1,228 stated concentrations | Each one is reviewed |

The author counted these numbers from the dataset files. The files are not published, so you can check the sums but not the counts. **No date is promised,** because the time for one record has not been measured.

## 8. Decisions that people must make

| Decision | Who | State |
|---|---|---|
| Accept policy r3 as a design | Owner, after your verdict 1 | PENDING |
| Accept A1, with its exact version, in writing | Owner, after your verdict 2 | PENDING. The Owner has chosen to **prepare** it, not to accept it |
| Name a second person who checks each identity | Owner | PENDING, nobody named |
| Read the maker's page and product list | A person. The page refused our automated request, so no more are made | Not done |
| Identity of house `afnan`, then of each perfume | One person decides, another one agrees | None made |
| "These two records are one product" | Not allowed today | – |
| For the whole catalogue | At least 160 house and 1,479 perfume decisions, each checked by a second person | None made |

**Nothing in this package makes one of these decisions.** A program may sort and compare. It never accepts.

## 9. Questions

| Policy r3 | |
|---|---|
| **R1** | Are the four findings on revision 2 answered? They are: exact edition against `NOT STATED`; which claims, proof and people; one house for each batch; neighbours, history and limits |
| **R2** | Are the three options for the edition (r3, section 8) described fairly? |
| **R3** | Is the list of claims and proof (r3, section 7) complete and free of contradictions? |
| **R4** | Can a wrong product or a wrong merge still pass? Please go through the nine cases in r3, section 10 |
| **R5** | Would two people with the same proof reach the same result? |
| **R6** | Did r3 weaken an accepted rule or bring in a new problem? |
| **R7** | Must section 5 (old products) or section 6 (materials) be settled **before** the policy is accepted? |

| Amendment A1 | |
|---|---|
| **D1** | Do the clauses add only what is needed, and does the rest of DATA-02 really stay? |
| **D2** | Is `NOT STATED` clearly different from `NOT CHECKED` and `CONFLICT`? |
| **D3** | Can a wrong product, a second version or an invented edition still pass A1-3? |
| **D4** | Does A1, section 5, name every accepted text that is touched? |
| **D5** | Are the limits (A1-5) and the reopening rule (A1-6) honest and sufficient? Nobody is told to look again after some time |
| **D6** | Is anything here an automatic acceptance, a new field or a right? It should not be |

Please also try cases N1 to N8 in A1, section 6, on paper.

## 10. Who can review

A fresh session, without earlier conversation, memory or notes about this project. **Cleanest: a person, or a model that is neither Claude nor ChatGPT.** Claude wrote both texts. ChatGPT read revision 2 of the policy and suggested the idea behind A1. If a new ChatGPT session is used, the answer must say so, and the Owner decides whether it counts.

**Not part of this review:** security, database code, rights to store or show, images, matching, and whether any perfume is accepted.

## 11. Answer form

Please fill in all three blocks. The two verdicts are independent of each other.

```text
REVIEWER
NAME, OR MODEL AND VERSION:                    DATE, TIME:
WROTE ANY PART: yes | no      EARLIER INVOLVEMENT:
FRESH SESSION:  yes | no, and what was known before
SOURCE READ:    GitHub links | files; SHA-256 computed by me: yes | no
```

```text
VERDICT 1: POLICY r3
VERSION READ:  6543af45a37f6fa6c6dc7e26bc2b6dddc065717c
RESULT:        ACCEPT | ACCEPT WITH FINDINGS | CHANGES NEEDED
R1:            R2:            R3:            R4:
R5:            R6:            R7:
CASES 1 TO 9 TRIED ON PAPER: <numbers and results>
FINDINGS:      No. | blocks / should change / note | section | problem | proposed wording
NOT CHECKED:
```

```text
VERDICT 2: AMENDMENT A1 r1
VERSION READ:  3fbc530dfdfc956d50a5442278798d1c3a36053b
RESULT:        READY FOR OWNER DECISION | READY WITH CHANGES | NOT READY
D1:            D2:            D3:            D4:
D5:            D6:
CASES N1 TO N8 TRIED ON PAPER: <numbers and results>
FINDINGS:      No. | blocks / should change / note | clause | problem | proposed wording
NOT CHECKED:
```

## 12. After the answer

The answer goes to the Owner unchanged. The author answers every finding and does not edit the reviewer's text.

- **A good verdict 1** lets the Owner decide about the policy. It accepts no perfume.
- **A good verdict 2** lets the Owner accept A1 in writing. A1 is in force only after a separate merge that adds it to the decision register. A merge of PR #50 alone does not do that.
- Claims, rights, database writes and the live site need their own approvals in every case.

## 13. Message to send

```text
You are asked for an independent planning review of two texts, with two separate verdicts.
Use a fresh session. Start with this review package and answer with the form in section 11.
Text 1: identity policy r3, commit 6543af45a37f6fa6c6dc7e26bc2b6dddc065717c.
Text 2: amendment A1 r1, commit 3fbc530dfdfc956d50a5442278798d1c3a36053b.
Judge text 1 with rule DATA-02 as it stands, and text 2 as a change to DATA-02.
Neither text is in force. Accept no perfume, claim or right.
```
