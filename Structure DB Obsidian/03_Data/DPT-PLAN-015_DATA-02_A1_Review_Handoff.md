---
id: DPT-PLAN-015-DATA02-A1-REVIEW
project: DoomParfum By TK
type: review_handoff
status: ready-for-independent-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, handoff]
source_of_truth: "../../README.md"
---

# Review request: amendment A1 to DATA-02, perfumes without a stated edition

For an independent reviewer: a person or an AI model that did not write the amendment. **Please use a fresh session.** No code, account or private file is needed. Written by the author (Claude Code); it is not a review.

**One package for both reviews:** since 2026-12-23 the reviewer gets [[DPT-PLAN-015_U02_A1_Combined_Review_Package]], with a separate verdict for A1. This page stays as background.

## 1. The question

DoomParfum By TK is a private notebook about perfume. A dataset with 1,479 perfumes is at hand; none is accepted as a real product yet. The accepted rule **DATA-02** asks for the exact edition of a perfume. The dataset has no field for it, and many houses may state none. **May a perfume be accepted when the house shows it clearly but names no edition?** A1 says: yes, under strict conditions, and without claiming an edition.

## 2. What to read

| No. | Document | Binding |
|---|---|---|
| 1 | **[Amendment A1, r1](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3fbc530dfdfc956d50a5442278798d1c3a36053b/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition.md)**, the text under review | Commit `3fbc530dfdfc956d50a5442278798d1c3a36053b`, SHA-256 `871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e` |
| 2 | [DATA-02 as accepted](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_Owner_Decision_Register.md), section 15.2 | On `main` |
| 3 | [Policy r3](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md), sections 2 to 4, 7 and 8 | Commit `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`. It has its own review |

Answer **D1 to D6** and try the cases **N1 to N8** on paper; both are in the amendment, sections 6 and 10, with the answer form.

## 3. Three findings that must not be mixed up

| | **Edition documented** | **Edition not stated** | **Identity not settled** |
|---|---|---|---|
| Name in the form | `STATED` | `NOT STATED` | Record is OPEN; the edition may be `NOT CHECKED` or `CONFLICT` |
| What happened | The house names the edition | Somebody read the house's own evidence, and it names no edition | The proof of house, name or concentration is missing, two products cannot be told apart, sources disagree, or nobody has looked |
| Example, invented | "Example Eau de Parfum, 2020 edition" | "Example Eau de Parfum", one product, no word about versions | The page could not be opened; or it says "new formula" |
| **Today, DATA-02** | Can be accepted | OPEN | OPEN |
| **With A1 in force** | The same | **May** be accepted, if all conditions of A1-3 are met | **OPEN, unchanged** |
| `edition_label` | The wording of the house | Empty | Empty |

**Order of the questions:** first the product (house, name, concentration, similar products), then the edition. A missing edition never repairs an open product, and "we did not find anything" is `NOT CHECKED` unless the house's own evidence was really read.

`afnan-9-am` is in the third column today.

## 4. Can it come into force by accident?

**No. A merge of #50 alone does not activate it.** Checked on 2026-12-23:

| Check | Result |
|---|---|
| What A1 itself asks for (section 9) | Three steps: a fresh review, the Owner's written acceptance of the exact version, and a merge **with an entry in the decision register**. None has happened |
| Files that #50 changes against `main` | The decision register, the decision packet, the merged gate map and the design of the first web slice are **not** among them |
| Register on this branch | No entry for A1; section 15.2 is unchanged |
| Status in the amendment | "PROPOSED", "Not in force", also after a merge |
| Code, database, website | #50 changes none |
| The Owner's choice "ED1 = B" | Recorded as: prepare the amendment. Not as its acceptance |

So the way is: review → Owner's written acceptance → a small separate change that adds the register entry → merge. Until that last merge, DATA-02 applies word for word, even if this branch is merged before.

## 5. What A1 means for the catalogue

| Fact, counted by the author from the retained files | Without A1 | With A1 |
|---|---|---|
| **1,479 of 1,479** records state no edition | Each stays OPEN unless the house itself names one | The missing edition alone no longer blocks a record |
| **251** have no concentration | OPEN until the house states it | The same |
| **364** have a product of the same house with an equal or similar beginning of the name; **4** have an equal name | OPEN until told apart | The same |
| **16** have the word "Edition" in their name | Part of the name | The same. Only the house can make it an edition |
| Every record needs its claims, the house's proof and a second named person | The same | The same |

- **A1 makes growth possible; it does not make it quick.** Nobody knows how many records would pass. The trial with 14 perfumes of one house must count `STATED`, `NOT STATED`, `NOT CHECKED` and `CONFLICT` first.
- **More work for each house:** its present product list must be read once, and each product page must also be checked for any hint of a second version.
- **The first perfume** still needs seven accepted claims, one look at the maker's page, a second person, and permission to store and show.

**Weak points named by the author.** (1) A1-6 reopens a record when something new is found, but nobody is told to look again after a time. (2) An old product that the house no longer shows can keep a similar one OPEN for ever. (3) A house may change a perfume without saying so. Please say under D3 and D5 whether one of them must be settled first.

## 6. Message to the reviewer

```text
You are asked for an independent planning review. Use a fresh session.
Read the review request (this page), then amendment A1 at commit
3fbc530dfdfc956d50a5442278798d1c3a36053b, and compare it with DATA-02, section 15.2.
Answer D1 to D6, try the cases N1 to N8 on paper, and use the form in section 10 of the
amendment. The amendment is not in force. Accept no perfume, claim or right.
```

**Who can do it:** a person, or a model that is neither Claude nor ChatGPT. Claude wrote A1. ChatGPT suggested the idea of a narrower identity; if a new ChatGPT session is used, the answer must say so, and the Owner decides whether it counts. The answer goes to the Owner unchanged.
