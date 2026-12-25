---
id: DPT-PLAN-015-FIELD-MAPPING
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# DPT-PLAN-015: which of the 46 claims a first page needs

This extends [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]] and [[DPT-PLAN-015_Field_Review_Batch_Outline]]. It accepts nothing, changes no disposition and repeats no source value. Totals checked again on 2026-12-22: 46 claims, 43 DEFER, 3 UNKNOWN, 0 ACCEPT, 0 REJECT.

> **Newer state, 2026-12-23.** The retrieval time of all five records is recorded since 2026-12-22 ([[DPT-PLAN-015_Retrieval_R_CSV_Result]]). In sections 3 and 4, "when the data was originally retrieved" and "a real retrieval time" now concern only the older copy; section 5 is answered by option B. The smallest record needs **seven** claims, including 006 for the identity. The numbers 46, 28 and 18 are unchanged.

## 1. Result

**28 of the 46 claims feed a field, an identity or a source line of the first live page. 18 do not.** The 18 can stay deferred without holding up the first live record. This suggests an order of work; it does not shorten the review that `DATA01-REVIEW46-NO-PROMOTION` describes.

| Use on the first page | Claims | Number |
|---|---|---|
| Perfume identity (`id`) | 001, 014 | 2 |
| Name | 002, 015 | 2 |
| Brand, from the perfume's side (`house_id`, `house`) | 003, 004, 016, 017 | 4 |
| Brand, from the house's side (`id`, `name`) | 027, 028 | 2 |
| Release year | 005, 018 (both UNKNOWN) | 2 |
| Concentration | 006, 019 | 2 |
| Note layers | 009 to 011, 022 to 024 | 6 |
| General notes | 012, 025 | 2 |
| Source line (`url`) | 013, 026 | 2 |
| Note identity (`id`, `name`) | 033, 034, 040, 041 | 4 |
| **Needed** | | **28** |
| Not shown by READ-1: family and second family | 007, 008, 020, 021 | 4 |
| Not shown: country, founded, type, house `url` | 029 to 032 | 4 |
| Not shown: aliases, category, origin, smell, material `url` | 035 to 039, 042 to 046 | 10 |
| **Not needed yet** | | **18** |

## 2. Smallest possible first record

A record appears in the list when its **name** is accepted and permitted. Everything else may honestly read "Not available" or "Not recorded".

| For one perfume | Claims (first / second) | Without it |
|---|---|---|
| Identity and name | 001, 002 / 014, 015 | No record |
| Brand | 003, 004 / 016, 017, with 027, 028 | Brand "Not available" |
| Concentration | 006 / 019 | "Not available" |
| Year | 005 / 018 | "Not recorded", if saying so is permitted |
| Notes | 009 to 012 / 022 to 025 | Notes "Not available" |

## 3. Known and unknown, kept apart

| Verified in this repository | Not known |
|---|---|
| Dataset revision, file hashes, row position and field of each claim | When the data was originally retrieved |
| That the retained licence file asserts CC BY 4.0 | Whether the publisher holds the rights to every field |
| That the source has no edition field | Which edition each perfume record describes |
| That 005, 018 and 030 are empty in the source | The two release years and the founding year |
| That mint and bergamot are material records | Whether they are the same concepts as the notes with those names |
| That no image has a project permission | Whether any image could get one |

## 4. What blocks each step

| Step | Missing now |
|---|---|
| Accept a claim | U01 contract r14 reviewed; BatchA answered with DATA-01 and DATA-04; the checking program built and accepted; the empty ledger signed; a named reviewer with an own task ([[DPT-PLAN-015_U01_Claim_Review_Guide]], section 6) |
| Bind it to a product | The U02 contract; product, house and edition evidence (E2, E3) |
| Store it | U03 and U04 accepted; a real retrieval time; storage permission |
| Show it | U05 to U07 accepted; display permission for that field |
| Show a note | The same, and a reviewed note concept for **every** label in the list. This batch contains only two material records, so other labels would need their own candidates |
| Show an image | U08 and U09; permission for the exact file |

## 5. The missing retrieval time: three ways forward

The database requires `retrieved_at`. The audit date 2026-11-11 is not a retrieval time and must not be used as one.

| Option | What it means |
|---|---|
| **A. Search the private records first** (recommended) | Look for a download log or file record that proves the original time. No outside access. If nothing is found, record that |
| B. Retrieve the same dataset revision again | A new source record with a true, new time. The hashes must match the three recorded ones. Needs the Owner's approval for the download and a rights check |
| C. Leave it open | Claims can be reviewed, but nothing can be stored |

A, then B if A finds nothing. Never enter an estimated time.
