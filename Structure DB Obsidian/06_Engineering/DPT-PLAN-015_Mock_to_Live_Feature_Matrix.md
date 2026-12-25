---
id: DPT-PLAN-015-FEATURE-MATRIX
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, frontend]
source_of_truth: "../../README.md"
---

# From mock to live, feature by feature

What each part of the V1.2 website needs before it can show real data. Read from the code at `1f54af8` (Draft #48, not accepted yet). It adds the component level to [[DPT-PLAN-015_Live_Catalogue_Preparation]] and authorizes nothing.

## 1. Overview

| Feature | Ready for live data? | What is missing most |
|---|---|---|
| Catalogue | **Nearly.** The page reads only through the reader | U05, U06, live adapter |
| Perfume details | **Nearly**, except the 404 for an unknown record | The same, and a decision on the 404 |
| Search | **Yes in the page.** The database query is missing | U05 |
| Data-source interface | **Yes.** One place chooses the source | The live adapter |
| Home | No. Reads mock files directly | Decision D-LIVE-1 |
| Notes | No. Reads mock files directly | Decision D-LIVE-1 |
| About | No. Reads mock files directly | Decision D-LIVE-1 |
| Images | Placeholder only, on purpose | U08, U09 |

## 2. Details

| Feature | Mock today | Reusable as it is | Real fields needed | Backend needed |
|---|---|---|---|---|
| **Home** | `views/home.tsx` with `server/catalogue.ts`: featured records and articles | Page frame, `scent-folio`, header, footer | None with fixed text. A featured list would need its own rule | None with fixed text |
| **Catalogue** | `views/explore.tsx` with the reader; 10 records a page | `catalogue-entry`, `catalogue-form`, `count-status`, all state texts, paging | `name`, `brand`, `concentration`, `release_year`, four note lists, provenance | READ-1 `catalogue` operation |
| **Perfume details** | `views/detail.tsx` with the reader; mock extras (family, accords, description) | Field display, source line, state texts, `image-placeholder` | The same fields, one record | READ-1 `profile` operation |
| **Notes** | `views/notes.tsx`, `notes-index` | `notes-index` layout, if a list exists | Note `id`, `name`; optionally the Thai name | **None exists.** READ-1 has no notes operation |
| **About** | `views/about.tsx`, `about-contents`, mock articles | Page frame, contents list | None; Owner-written text | None |
| **Search** | Catalogue form, search dialog and `app/catalogue-search/route.ts`, which stores the text on the server and redirects | All of it, with the configured host instead of loopback only | `name`, brand `name` | `query` in the READ-1 catalogue operation |
| **Images** | `image-placeholder`, `study-visual` (own drawings) | The placeholder stays the honest live state | None in the first slice | U09 |
| **Data source** | `server/reader.ts` picks the mock adapter; `read/contract.ts`, `read/validate.ts` | Contract, validator, reader | All READ-1 fields | U06 service and a server-only live adapter |

| Feature | Planning decision left | Must come first | Separate task? |
|---|---|---|---|
| Home | D-LIVE-1; who writes the text, in both languages | U07 | Part of U07 |
| Catalogue | None | U03, U04, U05, U06 | Part of U07 |
| Perfume details | **What an unknown record returns** ([[DPT-PLAN-015_Owner_Decision_Packet_S5]], L1) | The same, and L1 | Part of U07; the 404 part is separate |
| Notes | D-LIVE-1 | U07; a READ-1 amendment if a live list is wanted | Yes, if a notes operation is added |
| About | D-LIVE-1 | U07 | Part of U07 |
| Search | None for the first slice | U05 | Part of U05 and U07 |
| Images | Approval for each file; display rights | U08, U09 | Yes, two tasks |
| Data source | UP-G1 (how the web server proves who it is) | U06 | Yes: the live adapter is the core of U07 |

## 3. What must not reach a live build

`src/mock/**`, `src/fixtures/**`, `src/catalogue/search.ts`, `src/server/catalogue.ts` and the reference list in `src/proxy.ts`. Today Home, Notes, About, the detail page's extras and `perfume-entry` import from them, directly or through other files. A live build therefore needs those imports removed, not only switched off.

## 4. Shortest route that follows the rules

```text
r14 reviewed ► BatchA ► DATA rows ► house + first perfume reviewed ► U02 ─┐
U03 successor review ► W-R7 ► U03 accepted ───────────────────────────────┴► U04 ► U05 ► U06 ► U07
L1: decision about the 404 ───────────────────────────────────────────────────────────────────► U07
```

**Correction, 2026-12-25:** in the first line, DATA-01 and DATA-04 are answered inside BatchA, and between BatchA and the review of house and perfume come the planning PR, BatchB, the checking program and the signed empty ledger ([[DPT-PLAN-015_U01_Claim_Review_Guide]], section 6).

1. **Start with one perfume and its house:** seven claims (001 to 004, 006, 027, 028) are enough for a first record with name and brand; 006 is needed to decide the identity. All 46 claims still belong to the batch.
2. **Accept an empty catalogue as the first live result.** The accepted order still puts U04 before U05.
3. **Leave out for now:** Notes list, filters, images, featured records. None is needed for the first slice.
4. **Do not add mock records.** The 48 synthetic records already cover every state.
