---
id: DPT-PLAN-015-REGISTER
project: DoomParfum By TK
type: data_readiness_register
status: draft-for-owner-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, data-rights, provenance, planning]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Source and rights register for the five candidate records

Planning register. It grants no right and accepts no claim. Source values are not repeated here; they stay in the private preview. No page, licence or image was fetched for this document.

Authority: [[Post_PR30_Canonical_Field_Review_Packet]] (46-claim matrix), [[Source_Registry]], [[Rights_and_Attribution]], [[Post_PR30_Media_Rights_Readiness]].

**Totals:** 46 claims. 43 PRESENT and deferred, 3 MISSING and unknown, 0 accepted, 0 rejected.

> **Newer state, 2026-12-23.** The files were fetched again on 2026-12-22 with a real time, and their hashes are equal to the ones below ([[DPT-PLAN-015_Retrieval_R1_Result]], [[DPT-PLAN-015_Retrieval_R_CSV_Result]]). "NOT ESTABLISHED" in section 1 and point 1 of section 5 now concern only the older copy of 2026-11. The new time proves the fetch. It proves no fact, identity or right.

## 1. What all five records share

| Item | Recorded state |
|---|---|
| Source | Scento perfume database, dataset revision `086769ecf1add770ea6646bd4d88d39f0e7cddeb` |
| Attribution wording | "Scento — Scento Perfume Database" with a link to `https://www.scento.com/perfume-database`, a link to the licence, and a note of any changes |
| Licence | The retained LICENSE file **asserts** CC BY 4.0. Whether the publisher holds the rights to every field is NOT VERIFIED |
| Retrieval date | Original capture time per record: **NOT ESTABLISHED**. The snapshot audit is dated 2026-11-11; that is an audit date and must not be used as a retrieval date |
| Use allowed now | Private, unselected preview only |
| Use not granted | Canonical storage, display in the app, cache, wider audience, redistribution, AI use |
| Images | The dataset licence is not treated as permission for any image or linked page |
| Holds and conflicts | None of the five is in the held group. The 44 holds, 43 normalization proposals and the Khamrah conflict stay unchanged |
| Owner disposition | NONE for every record and claim |

| File | SHA-256 |
|---|---|
| `perfumes.csv` | `726a1a2af8aef42d801b424b086415b50f6ca33dd2189d6fbd2bcbcb442bf8e5` |
| `houses.csv` | `f076db1629fc1c07fe417811a55891bbfe70991319bf5c520766253f80cc9c18` |
| `materials.csv` | `9b342c803f0b370e96106a4dff0ae56f1f5340bdc82c6e32d180473a9f31764c` |

## 2. The five records

| | Perfume `afnan-9-am` | Perfume `afnan-9-am-dive` | House `afnan` | Material `mint` | Material `bergamot` |
|---|---|---|---|---|---|
| Source position | perfumes.csv, 644 | perfumes.csv, 645 | houses.csv, 3 | materials.csv, 257 | materials.csv, 46 |
| Claims | CL-001 to 013 | CL-014 to 026 | CL-027 to 032 | CL-033 to 039 | CL-040 to 046 |
| Present / missing | 12 / 1 | 12 / 1 | 5 / 1 | 7 / 0 | 7 / 0 |
| Missing value | Release year | Release year | Year founded | none | none |
| Identity | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED: is this material the note we mean? | UNVERIFIED: same question |
| Edition | UNVERIFIED; the source has no edition field | UNVERIFIED; the source has no edition field | Not applicable | Not applicable | Not applicable |
| Canonical ID | None assigned | None assigned | None assigned | None assigned | None assigned |
| Notes complete? | UNKNOWN | UNKNOWN | Not applicable | Aliases: UNKNOWN | Aliases: UNKNOWN |
| Image | No candidate. Placeholder | No candidate. Placeholder | No candidate. Placeholder | No candidate. Placeholder | Two leads, neither permitted (section 4) |
| Owner disposition | NONE | NONE | NONE | NONE | NONE |

Position is the row number without the header, not the line number in the file. A claim ID is written `P30-CL-nnn` in the packet.

## 3. Provenance and missing evidence for each field

Each claim is identified by dataset revision, file hash, source key, position, field and transform version. That link is verified; the **meaning and truth** of the value are not.

### Perfumes

| Field | Claims | State | Evidence still missing |
|---|---|---|---|
| `id` | 001, 014 | DEFER | Link from source key to one product and edition |
| `name` | 002, 015 | DEFER | Independent proof of product, house and edition |
| `house_id` | 003, 016 | DEFER | Reviewed link from house key to brand |
| `house` | 004, 017 | DEFER | Independent house identity |
| `year` | 005, 018 | MISSING / UNKNOWN | A release-year statement for the exact edition |
| `concentration` | 006, 019 | DEFER | Publisher's meaning, edition, concentration vocabulary |
| `family` | 007, 020 | DEFER | Meaning of the source's family labels |
| `secondary_family` | 008, 021 | DEFER | Meaning of the second label, checked separately |
| `top_notes`, `heart_notes`, `base_notes` | 009 to 011, 022 to 024 | DEFER | Identity of every label, order, and proof that the list is complete |
| `notes` | 012, 025 | DEFER | Choice between the general list and the layers; identity of every label |
| `url` | 013, 026 | DEFER | Capture proof; it is a locator, not an official product page |

### House

| Field | Claim | State | Evidence still missing |
|---|---|---|---|
| `id` | 027 | DEFER | House identity and link to one brand |
| `name` | 028 | DEFER | House identity, consistent with both perfumes |
| `country` | 029 | DEFER | Meaning of "country" and its ISO code |
| `founded` | 030 | MISSING / UNKNOWN | A founding date and what it refers to |
| `type` | 031 | DEFER | The source's definition of the type |
| `url` | 032 | DEFER | Capture proof; separate proof for any official site |

### Materials

| Field | Claims (mint, bergamot) | State | Evidence still missing |
|---|---|---|---|
| `id` | 033, 040 | DEFER | Link from material to one note concept |
| `name` | 034, 041 | DEFER | Reviewed note concept and ambiguity check |
| `aliases` | 035, 042 | DEFER | Meaning and language of each alias; collisions |
| `material_family` | 036, 043 | DEFER | The source's definition of the category |
| `origin` | 037, 044 | DEFER | The source's meaning of origin |
| `smell` | 038, 045 | DEFER | Exact meaning, and permission to reuse descriptive text |
| `url` | 039, 046 | DEFER | Capture proof and permission to show the link |

## 4. Media permissions

| Subject | Lead | Asserted licence | Project permission |
|---|---|---|---|
| Both perfumes, the house, mint | None | None | NOT GRANTED |
| Bergamot | NOTECAND-003 | CC BY-SA 3.0 asserted; rights UNKNOWN | NOT GRANTED |
| Bergamot | B1-MEDIA-021 | Public domain by the author, asserted; CONDITIONAL | NOT GRANTED |

An intake needs evidence for the exact file and an Owner approval (MEDIA-01, MEDIA-02, U08). Until then the app shows a placeholder.

## 5. What to collect, once a review is authorized

1. The original capture time, or a recorded decision that it cannot be established. Canonical intake requires a real retrieval time, so this can stop all five records.
2. Product, house and edition evidence for both perfumes, from a source we may use.
3. The publisher's definitions for family, type, category, origin and country.
4. The exact uses to be permitted, field by field. Showing descriptive text (`smell`) needs its own answer.
5. The reviewer's answer for each claim: accept, reject, defer or request more evidence, with date and reason.

If evidence is missing, the claim stays deferred or unknown. A missing value never becomes zero, "none" or a guess.
