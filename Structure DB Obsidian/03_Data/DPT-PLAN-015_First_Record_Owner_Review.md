---
id: DPT-PLAN-015-FIRST-RECORD-OWNER
project: DoomParfum By TK
type: review_packet
status: draft-not-authorized
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, data-review]
source_of_truth: "../../README.md"
---

# First real perfume: Owner review, field by field

For the Human Owner. Record `afnan-9-am` with its house `afnan`: 19 claims. **Nothing here is answered or accepted, and nothing needs an answer today except section 5.** It adds the field view to [[DPT-PLAN-015_First_Record_Evidence_Packet]]. Source values are not repeated.

## 1. Seven separate questions

One "yes" never answers another question.

| Question | Decided in | By | State for all 19 claims |
|---|---|---|---|
| 1. Is the value copied correctly? | U01, inside BatchA | The designated claim reviewer | 17 DEFER, 2 UNKNOWN |
| 2. Which real product and house is it? | U02 | Independent review, then the Owner | UNVERIFIED |
| 3. Which edition is it? | U02 | The same | UNVERIFIED |
| 4. When was it retrieved? | Done | – | **ESTABLISHED:** perfume 2026-12-22T15:07:39.022053Z, house 2026-12-22T14:27:45.330961Z ([[DPT-PLAN-015_Retrieval_R_CSV_Result]]) |
| 5. What rights does the source give? | Rights record | The person who checks, with date | CC BY 4.0 stated by the publisher; its right to each field NOT VERIFIED |
| 6. May we **store** it? | U04 | The Owner | NOT GRANTED |
| 7. May we **show** it? | U05, U07 | The Owner | NOT GRANTED |

Questions 4 to 7 have the same state for every field below, so the tables do not repeat them.

## 2. The perfume `afnan-9-am`

| Claim | Field | Used for | Transcription (U01) | Identity (U02) | Edition (U02) | Database field (U04) | What the Owner will be asked |
|---|---|---|---|---|---|---|---|
| 001 | `id` | Identity key | DEFER: not reviewed | Which product is meant | Which edition is meant | No target field; used only for matching | A real product, with proof (U02) |
| 002 | `name` | Name on the page | DEFER: not reviewed | Is this the product's name? | Does the name include an edition? | `perfumes.name`, required | May the name be stored? Shown? |
| 003 | `house_id` | Link to the house | DEFER: not reviewed | Same house as claim 027? | – | Through `perfumes.brand_id`, required | The house (U02) |
| 004 | `house` | Check of the brand name | DEFER: not reviewed | Same house as claim 028? | – | Through `perfumes.brand_id` | As claim 028 |
| 005 | `year` | Year: "Not recorded" | UNKNOWN: cell is empty | – | A year belongs to one edition | `release_year`; stays empty | Nothing now. UNKNOWN stays UNKNOWN (DATA-04) |
| 006 | `concentration` | Concentration | DEFER: not reviewed | – | **Part of the edition question** | `concentration_code` | Store? Show? |
| 007 | `family` | Not on the first page | DEFER: not reviewed | – | – | `family`; no accepted scheme | Later |
| 008 | `secondary_family` | Not on the first page | DEFER: not reviewed | – | – | `secondary_family`; no accepted scheme | Later |
| 009 | `top_notes` | Top layer | DEFER: not reviewed | Does each label mean one note? | Notes may differ between editions | `notes.top` | Store? Show? Whole list or none |
| 010 | `heart_notes` | Heart layer | DEFER: not reviewed | As 009 | As 009 | `notes.heart` | As 009 |
| 011 | `base_notes` | Base layer | DEFER: not reviewed | As 009 | As 009 | `notes.base` | As 009 |
| 012 | `notes` | General notes | DEFER: not reviewed | As 009 | As 009 | `notes.general` | As 009. Never used to fill a layer |
| 013 | `url` | Source line | DEFER: not reviewed | – | – | No target field for a perfume; belongs to the source record | May the link be shown? |

## 3. The house `afnan`

| Claim | Field | Used for | Transcription (U01) | Identity (U02) | Edition (U02) | Database field (U04) | What the Owner will be asked |
|---|---|---|---|---|---|---|---|
| 027 | `id` | Identity key | DEFER: not reviewed | Which house is meant | – | No target field; used only for matching | A real house, with proof (U02) |
| 028 | `name` | Brand on the page | DEFER: not reviewed | Is this the house's name? | – | `brands.name`, required | May the name be stored? Shown? |
| 029 | `country` | Not on the first page | DEFER: not reviewed | Country of the house, by whom? | – | `country_code` | Later |
| 030 | `founded` | Not on the first page | UNKNOWN: cell is empty | – | – | `founded`; stays empty | Later. UNKNOWN stays UNKNOWN |
| 031 | `type` | Not on the first page | DEFER: not reviewed | – | – | `type`; no accepted scheme | Later |
| 032 | `url` | Not on the first page | DEFER: not reviewed | Is it the house's own address? | – | `website_url`, only if it is | Later |

**First page:** 13 of these 19 claims, namely 001 to 006, 009 to 013, 027 and 028. The other six (007, 008, 029 to 032) come later. **Smallest record:** 001 to 004, 027 and 028. The database requires a name and a brand, so these six cannot be reduced. Everything else may be missing.

## 4. What still stops each field

| Fields | After U01, it still needs |
|---|---|
| Name, brand | Proof of product and house; permission to store and to show |
| Concentration | The same, and an accepted meaning of the label |
| Note layers, general notes | The same, and **a reviewed note for every label in the list**. This batch covers only mint and bergamot, so the notes of this perfume cannot appear with the first record |
| Year | Nothing to accept. The page may say "Not recorded" once DATA-04 allows it |
| Source line | A decision that the link may be shown. The credit itself is required by the licence |

**So the first real page will show:** name, brand and source credit. Concentration only if it is settled. Notes, year and image as missing.

**One question is not settled: the edition.** The accepted design DATA-02 asks for reviewed proof of the *exact* edition. The source has no edition field. Our earlier packet proposed that a page may simply say that the edition is not known. That is possible only if the U02 contract allows it. It is question 1 in [[DPT-PLAN-015_U02_Task_Proposal]].

## 5. What the Owner can decide now

| No. | Decision | Why it helps | Not included |
|---|---|---|---|
| **I1** | How may proof of identity be collected? **(a)** The Owner photographs the box and bottle, if they own this perfume. **(b)** One look at the house's own product page, recorded with address and time. | It can be prepared before BatchA, so the first record does not wait for it later | Accepting the identity; using the photo as a page image |
| **U3** | Who will answer the claims? If the Owner does, each record says `OWNER_SELF`, meaning that no independent person checked it | Names the person before BatchA | Starting the review |

**I1 was answered on 2026-12-22:** official manufacturer references; photos are not required. Result: [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]]. The earlier recommendation is kept for the record: (a) if a bottle is at hand, otherwise (b). A photo of the box usually shows name, house and concentration together, and it needs no outside permission.

## 6. What the Owner decides later

| When | Decision |
|---|---|
| Inside BatchA | DATA-01, DATA-04 and SEQ-01. All PENDING |
| After U02 | Accept product, house and edition |
| Before U04 | Permit storage, field by field |
| Before U07 shows it | Permit display, field by field, and the place of the credit |

**Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT over all 46 claims. BatchA is not authorized.
