---
id: DPT-PLAN-015-DATA-MEDIA-INVENTORY
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, media, rights]
source_of_truth: "../../README.md"
---

# Data and media inventory for later stages

Where each kind of information would be stored, what exists now, and what is missing. Planning level only. Nothing was downloaded, and no new task ID is needed: the existing units U01 to U09 cover everything here.

## 1. Perfume data

| Information | Place in the database (migrations 001 to 008) | In the five records | On the first page | Missing |
|---|---|---|---|---|
| Perfume identity | `dpt.perfumes.id`, `edition_label` | Source keys only | Yes | U02: product and edition |
| House identity | `dpt.brands`, `dpt.brand_aliases` | Source key and name | Yes | U02: independent evidence |
| House country, address | `brands.country_code`, `.website_url` | Present, not accepted | No | Meaning of "country" |
| House founding year, type | No table column; can be kept as an observation (field paths `founded`, `type`) | Founding year missing; type present | No | A schema decision, only if a page should ever show them |
| Concentration | `perfumes.concentration_code` | Present | Yes | Meaning in the source; an agreed list of codes |
| Release year | `perfumes.release_year` | Missing for both | "Not recorded" | A dated source for the exact edition |
| Top, heart, base notes | `perfume_notes` with `layer` and `sort_order` | Present | Yes, marked possibly incomplete | A reviewed note for every label |
| General notes | `perfume_notes`, layer `general` | Present | One form or the other | The database refuses a general list next to layers for one perfume |
| Note identity | `dpt.notes`, `.name_th`, `dpt.note_aliases` | Two materials | Yes | Is the material the note? |
| Scent family | `perfume_families` | Present | No | Meaning of the labels |
| Provenance | `sources`, `source_records`, `source_observations`, `canonical_selections` | Revision, hash, row; time see [[DPT-PLAN-015_Retrieval_Evidence_Recovery]] | Source line | Choice R1 to R3 |
| Rights and attribution | `rights_assessments`: seven separate uses, `attribution`, `review_after`, `revoked_at` | CC BY 4.0 asserted by the source | Licence and credit | Storage and display permission for each field |

"General notes" and layers: which one is used for each perfume is question 012 and 025 of the review.

## 2. How a missing value is shown

| Situation | Stored as | Shown as | Never |
|---|---|---|---|
| The source has no value (005, 018, 030) | No accepted value; status `not_recorded` or `not_supplied` | "Not recorded", if saying so is permitted | 0, an empty list, a guess |
| A value exists but is not accepted | Not selected | "Not available" | The unaccepted value |
| Rights missing, ended or revoked | Rights record | "Not available", without the reason | A cached old value |
| The list may be incomplete | Notes selected, completeness UNKNOWN | The notes, marked as possibly incomplete | "All notes" |
| No permitted image | No asset, or `rights_pending` | The placeholder | A picture from a shop or search result |

DATA-04 fixes these rules formally and is PENDING.

## 3. Images

| Needed for each image | Place | State for the five records |
|---|---|---|
| Subject: exact perfume and edition, or note | `perfume_images` or `note_images`, with `role` | None linked |
| Source page, original address, creator | `image_assets` | Two leads for bergamot (NOTECAND-003, B1-MEDIA-021); none for the other four |
| Permission for this exact file: acquire, display, change, share | `asset_permissions`, each use separate | NOT GRANTED for any |
| Hash, type, size, dimensions | `image_assets.sha256`, `mime_type`, `byte_size`, `width`, `height` | None; no file was acquired |
| Text for screen readers | `image_assets.alt_text` | One text field only. English and Thai need two, so U09 has to settle this |
| Credit line | `image_assets.attribution` | Draft wording for four leads in [[Post_PR30_Media_Rights_Readiness]] |
| Check date, end date, withdrawal | `checked_at`, `review_after`, `revoked_at` | None |

The dataset's licence covers no image. The database already refuses an acquired image without a permission.

## 4. What U08 and U09 wait for

| Unit | Waits for | Owner decides | First useful preparation |
|---|---|---|---|
| **U08** intake of a licensed original | U02, U03, U04 | Each exact file | Rights research for one file. MEDIA-01 names B1-MEDIA-021 and B1-MEDIA-022, metadata only |
| **U09** private delivery | U06, U07, U08 | Display rights; how long a file may be kept | None yet |

Best way to get bottle images later: the Owner's own photographs of the Owner's own bottles, or written permission from the house. Photographs still need a rights record, and a check for any label artwork they show. That is a suggestion, not a decision.

## 5. Order

Identity and names first, then concentration and notes, then everything else. Images come last and do not hold up the first live page.
