---
id: DPT-PLAN-015-U01-U02-READINESS
project: DoomParfum By TK
type: review_handoff
status: draft-for-owner-review
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, data-review, handoff]
source_of_truth: "../../README.md"
---

# U01 and U02: ready for review, and what is missing

For the person who will review the planning and data side of U01 contract r14. Written by an author session. **It is not a review and it satisfies no gate.**

## 1. Two separate reviews

| Review | Covers | Who | State |
|---|---|---|---|
| **A. Security review of r14** | Keys, signatures, custody, tamper protection, the 169 checks | Another model family or a person, on a machine and account that agents do not use, with the hashes given outside the agent chat ([[DPT-GATE-012_U01_Security_Gate]]) | NOT STARTED. Specialized; not prepared here |
| **B. Planning and data-governance review** | The questions in section 3 | A person or another model family that did not write r14 | READY TO COMMISSION |

Review B can run first or beside A. It cannot replace A, and a good result does not satisfy G-IND, answer Q-F or authorize BatchA.

## 2. What the reviewer of part B gets

| Item | Where | Identified by |
|---|---|---|
| U01 contract r14 | Held privately; the Owner hands it over | SHA-256 `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3` |
| The other three r14 files | Held privately | Hashes in [[DPT-GATE-012_U01_Security_Gate]], session S8 |
| Claim packet | [[Post_PR30_Canonical_Field_Review_Packet]] | Merged on `main` |
| Register, outline, mapping | [[DPT-PLAN-015_Claim_Review_Register]], [[DPT-PLAN-015_Field_Review_Batch_Outline]], [[DPT-PLAN-015_Field_to_Page_Mapping]] | This branch |
| Retrieval evidence | [[DPT-PLAN-015_Retrieval_Evidence_Recovery]] | This branch |
| Rights | [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]], [[Rights_and_Attribution]] | Merged on `main` |

## 3. Questions for review B

| No. | Topic | Question | What the documents say now |
|---|---|---|---|
| G1 | Workflow | Is every step from preview to accepted claim clear, with one owner for each step? | Preview, human review, reviewed claim, then U02 and U04. Acceptance writes nothing |
| G2 | Reviewer | Who may answer the claims? | "Owner-designated independent human reviewer". Whether the Owner counts as independent is **open** |
| G3 | Evidence quality | Is it clear what evidence is enough for each field? | Codes E1 to E8 name the kind. No rule yet says how many sources are enough, or what to do when two good ones disagree |
| G4 | Provenance | Can each answer be traced to a file, row, hash and time? | Yes, except the retrieval time (choice R1 to R3) |
| G5 | Missing information | Is "missing" kept apart from "none", "zero" and "incomplete list"? | Yes in the text. DATA-04 is not answered |
| G6 | Data rights | Is the permitted use stated field by field? | Private unselected preview only. Storage and display NOT GRANTED |
| G7 | Acceptance criteria | Could two reviewers reach the same answer with the same evidence? | ACCEPT, REJECT, DEFER and REQUEST MORE EVIDENCE are defined; G3 is the weak point |
| G8 | Correction | Can a wrong answer be corrected without erasing it? | Yes: a new entry, the old one stays |
| G9 | Scope | Do 28 first claims and 18 later ones respect "review all 46, promote none"? | Proposed as an order only. The reviewer should confirm that it does not shorten the batch |

Requested result for each question: agree, or a finding with severity, place and proposed wording.

**Author's own open points,** so the reviewer need not search for them: G2, G3, and the link between a claim's CSV reference and the JSONL capture (retrieval note, section 4).

## 4. What BatchA needs before it can be authorized

| No. | Requirement | State |
|---|---|---|
| 1 | r14 reviewed independently (review A), findings answered | NOT STARTED |
| 2 | The Owner accepts who reviewed and how (Q-F) | PENDING |
| 3 | G-IND satisfied | NOT SATISFIED |
| 4 | The Owner authorizes BatchA | NOT AUTHORIZED |
| 5 | A named, eligible human reviewer | NOT DESIGNATED |
| 6 | DATA-01, then DATA-04 and SEQ-01, answered in the packet's form | PENDING. They belong inside BatchA |
| 7 | The intended use stated, for example "private display in the app" | OPEN |
| 8 | Approval for collecting outside evidence, if wanted | NOT GRANTED |

Review B adds to this list; it removes nothing.

## 5. U02: identity and edition

U02 decides which real product, house and edition each accepted claim belongs to. It needs U01 first. Only existing records were read for this section.

| Record | Known in project records | Missing | State |
|---|---|---|---|
| House `afnan` | Source key and name. A brand seed list has the name with status `needs_review`, no official address and no check date | An independent statement about the house; an official address; whether the name is the house or a product line | UNVERIFIED |
| `afnan-9-am` | Source key, name, link to the house key | Product and edition; release year | UNVERIFIED |
| `afnan-9-am-dive` | Source key, name, link to the house key | The same, and proof that it is a separate product and not an edition of the first | UNVERIFIED |
| `mint` | Source key and name as a **material** | Whether this material is the note we mean, and which kind of mint | UNVERIFIED |
| `bergamot` | Source key and name as a **material** | Whether this material is the note we mean | UNVERIFIED |

Two traps found in the existing records:

- [[Brand_Taxonomy]] places the house in the UAE without a source. **It is not evidence** for claim 029.
- The source also has records with very similar keys, such as `afnan-9pm` and `afnan-9-pm`. Match by exact key, never by similar spelling.

**Evidence to collect, once allowed:** the maker's own product page or a photo of the packaging for each perfume (name, house, edition, concentration); the maker's own statement about the house; a dated source for any year. Record for each: address or object, date and time, exact words, hash of the saved copy, and permission to keep it. A shop listing or a review site alone is weak evidence for an edition.

**U02 contract:** NOT STARTED. It must state the matching key, how an unclear edition is kept out, how a wrong match is undone, and that similar names are never merged automatically.

## 6. Unchanged

DATA-01, DATA-04 and SEQ-01 PENDING. 0 claims accepted. No canonical ID assigned. No review commissioned.
