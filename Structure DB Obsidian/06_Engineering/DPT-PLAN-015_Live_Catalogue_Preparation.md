---
id: DPT-PLAN-015-LIVE-PREPARATION
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, frontend, database]
source_of_truth: "../../README.md"
---

# DPT-PLAN-015: from the mock catalogue to a live one

What U04 to U07 must deliver so that the V1.2 pages can show real, reviewed records. This is preparation. It authorizes no implementation, changes no contract, and selects nothing the contracts leave open.

Read from: the merged map ([[Post_PR30_Dependency_and_Gate_Map]]), READ-1 ([[Post_PR30_First_Readonly_Web_Slice_ADR]]), the UI-server contract ([[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]]), the principal contract ([[Post_PR30_U03_Application_Principal_Contract_r7]]), migrations 001 to 008, and the V1.2 code at `1f54af8` (Draft #48, not accepted yet).

## 1. In short

- **The V1.2 catalogue and record pages do not need a rewrite.** They read only through one reader interface, and its validator already has the rules for live provenance.
- **Three of the five pages still use mock content.** Home, Notes and About read the fixtures directly. READ-1 has no list of notes and no articles, so their live content is an open decision.
- **An empty live catalogue is a valid first result.** U05 to U07 can be built and tested before any perfume is accepted.
- **The earliest hard data blocker is the retrieval time.** `source_records.retrieved_at` may not be empty, and no original time is established for the five records.

## 2. How the parts fit together

```text
canonical tables ──► U05 repository ──► U06 service ──► live adapter ──► reader + validator ──► V1.2 pages
  (U04 writes)        (Python, U03 login)  (READ-1 JSON)   (web, server)     (exists)              (exist)
```

| Part | Exists | Still to build |
|---|---|---|
| Canonical tables | Migrations 001 to 008 | Rows, written by U04 |
| Application role and login | U03, Draft #43, BLOCKED | Independent acceptance |
| Read policies for that role | No. The role reads zero rows by design | U05 migration (010 or later) |
| Repository and service | Service frame for sign-in only | U05, U06 |
| Live adapter in `web/` | No | One server-only module that implements `ReadAdapter` |
| Reader, validator, catalogue and record pages | V1.2 | Small changes listed in section 6 |

## 3. Which database field feeds which page field

Proposed mapping for the U05 contract. The columns and field paths exist in migrations 002 to 004 and 007.

| READ-1 field | Table and column | Selected field path that must be accepted |
|---|---|---|
| `profile_id` | `perfumes.id` | none; must be in an allowed scope |
| `name` | `perfumes.name` | perfume `name` |
| `brand` (id, name) | `perfumes.brand_id`, then `brands.id`, `brands.name` | perfume `brand_id` **and** brand `name`, each on its own |
| `concentration` | `perfumes.concentration_code` | perfume `concentration_code` |
| `release_year` | `perfumes.release_year` | perfume `release_year` |
| `notes.top`, `.heart`, `.base`, `.general` | `perfume_notes` by `layer` and `sort_order`, then `notes.id`, `notes.name` | perfume `notes.<layer>` **and** note `name` for each note |

| Provenance field | Source |
|---|---|
| `reference` | New random value for each response. Never a database ID |
| `publisher` | `sources.publisher` |
| `source_url` | `source_records.source_url` |
| `license_label`, `license_url`, `attribution` | `rights_assessments.license_code`, `.license_url`, `.attribution` |
| `reviewed_at` | `canonical_selections.reviewed_at` |
| `rights_checked_at` | `rights_assessments.checked_at` |

**A value may be shown only if all of these hold:** a selected observation exists; the stored column equals that observation; no conflict is open for the field; display and storage use are `allowed`; the rights are not revoked or past `review_after`; and the record is in the reader's scope. `matching_eligible` plays no part.

The existing view `dpt_public.perfumes` does not check selection, conflicts or rights and serves public scopes only. It is not a substitute for the U05 projection.

## 4. From stored state to shown state

| Stored situation | READ-1 state | On the page |
|---|---|---|
| Selected, equal, rights current; single value | `usable` | The value with its source |
| Selected, equal, rights current; note list | `incomplete`, always | The notes, marked as possibly incomplete |
| `not_recorded` or `not_supplied`, and saying so is permitted | `unknown` | "Not recorded" |
| Not selected, held, in conflict, rights missing or expired, `withheld` | `unavailable` | "Not available", without the reason |
| `explicit_none`, `not_applicable` | **Not defined by READ-1** | U05 must decide. Proposed: `unavailable` |
| Name not `usable` | The record is left out of the list before paging | nothing |

A missing value never becomes zero, an empty list or "none".

## 5. Response structures

READ-1 is unchanged. The shapes are already typed in `web/src/read/contract.ts`; the service must produce the same JSON.

An empty catalogue, which is a complete and successful answer:

```json
{ "schema": "post30.read.response.v1", "operation": "catalogue", "outcome": "ok",
  "request_ref": "<22 characters>",
  "data": { "items": [], "next_cursor": null, "has_more": false, "coverage": "authorized_page_only" } }
```

| Situation | Service answer | Page |
|---|---|---|
| Query completed, nothing permitted | The answer above | "Empty catalogue" text, HTTP 200 |
| Query completed, search matches nothing | The same shape | "No records fit this search" |
| Upstream state cannot be verified | `temporarily_unavailable` | "The catalogue is temporarily unavailable". Never the empty text |
| No or ended session | `authentication_required` | Sign-in view (not built) |
| Unknown, hidden or malformed reference | One identical `unavailable` | HTTP 404 in the page's language |

The empty text must not suggest that no perfume exists; it means that nothing has been approved for display.

## 6. What changes in `web/` for live mode

| Part | Live mode |
|---|---|
| `src/read` (contract, validator, reader) | Kept unchanged |
| `src/server/reader.ts` | The only place that chooses the adapter. Its live branch gets the new adapter instead of `closedReader` |
| Catalogue and record pages, paging, state texts, English and Thai | Kept |
| `src/server/search-form.ts` | Kept. The accepted host becomes the configured one instead of loopback only |
| `src/server/page-handles.ts` | Bound to the session, cleared at sign-out, limited to 128 for each session |
| `src/proxy.ts` | Loses its list of known references (LR-02) |
| 404 for a record | From the page, with stable framework functions (LR-08-B). Not demonstrated yet |
| Unavailable catalogue | Needs an error status; V1.2 answers 200 |

**Must be absent from a live build** (rule BJ-07, checked on the build output): `src/mock/**`, `src/fixtures/**`, `src/catalogue/search.ts`, `src/server/catalogue.ts` and the reference list in `src/proxy.ts`.

**Mock-only features that switch off:** name order; the brand, concentration, note and family filters; family, accords and description on the record page; the mock banner and mock provenance. The catalogue page already adapts, because it shows only what the reader declares.

**Pages that lose their content:** Home (featured records, articles), Notes (index of notes), About (articles). See D-LIVE-1 below.

## 7. What each unit has to settle

| Unit | Must deliver | Open points found in this review |
|---|---|---|
| **U04** reviewed facts | One write path for accepted claims into a private scope: source, rights, source record, observation, selection, stored value, audit entry, in one transaction | Retrieval time (section 1). Who holds writer and curator authority. The rule that a selection names its reviewer and reason. Undo by a new selection, never by overwriting |
| **U05** repository | Narrow read policies and grants for the application role; the projection of sections 3 and 4; cursor of 60 seconds bound to session, scope and rights | Existing policies name other roles only, so the new role sees nothing until U05 adds its own. `explicit_none`. Indexes and measured limits |
| **U06** service | READ-1 over the internal hop, limits, uniform errors, a final rights and session check right before sending | The final check at the real send step is not demonstrated (O-PUB). Exact timeouts |
| **U07** live pages | Live adapter, sign-in and sign-out, 404 without a reference list, revocation while a page is being sent | LR-08-B and UP-G1 are both BLOCKED until their spikes pass |

## 8. Gaps between READ-1 and a pleasant catalogue

None of these blocks the first slice. Each needs its own contract amendment if wanted.

| Gap | Effect | Proposed for the first slice |
|---|---|---|
| No edition field | Two editions with the same name look the same in the list | Accept, but U02 keeps such records out |
| No Thai note name (`notes.name_th` exists in the database) | Thai pages show note names in the source language | Accept |
| Order by ID only | The list order looks random | Accept while the catalogue is small |
| No filters | Search only | Accept |
| No list of notes | The Notes page has no live content | D-LIVE-1 |

## 9. Decision needed before U07 starts

**D-LIVE-1: what do Home, Notes and About show in a live build?**

| Option | Consequence |
|---|---|
| **A. Fixed Owner-written text on Home and About; Notes shows "unavailable"** (recommended) | No contract change. Honest and quick. One page is empty for now |
| B. Add a notes operation to READ-1 | A full Notes page. Needs a contract amendment, a U05 query and a new review |
| C. Leave the Notes page out of the live menu | Cleaner menu, but the approved five-route design changes |

It can wait until U05 is under way.

## 10. What can be built before any real record is accepted

1. The LR-08-B spike: a 404 without the experimental function. Frontend only, on synthetic data.
2. A contract draft for U05, tested on a disposable database with synthetic rows.
3. The live adapter's tests against recorded READ-1 answers.

Each needs its own Owner approval. The merged map keeps U05 blocked until U03 and U04 are accepted.
