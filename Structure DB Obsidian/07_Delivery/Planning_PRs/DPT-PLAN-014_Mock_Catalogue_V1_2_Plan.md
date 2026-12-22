---
id: DPT-PLAN-014-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, frontend, catalogue, mock-only, read-contract, localization]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Mock Catalogue V1.2: planning proposal

Planning only. `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-014_Mock_Catalogue_V1_2]].

> **Revisions (2026-12-22).**
> - **r1:** the initial proposal.
> - **r2:** D-V12-1 (a) needs a method allow-list change as well as the CSP change, because the V1.1 proxy answers every method except GET and HEAD with 405. r2 corrects §12, §14, §15 (new V12-A17), §16 and §20.
> - **r3:** reconciles R-V12-13, V12-A14 and §21 with r2, and records the Owner's design direction in §14.
>
> Publication state is kept in the task note, not in this plan.

V1.2 extends the merged V1.1 mock frontend. It **does not** amend [[DPT-PLAN-012_Luxury_Frontend_Editorial]] or [[DPT-PLAN-013_Frontend_V1_1_Amendment]]: every token, rule, font, header, route type and approved translation stays in force. Where V1.2 changes an accepted V1.1 behaviour, the change is listed in §13 and takes effect only if the Owner accepts it by merging this plan.

## 1. Inputs and identity

All inputs were read from `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` on 2026-12-22.

| Input | Identity | Use in this plan |
|---|---|---|
| Workflow and governance | `AGENTS.md`, `DEVELOPMENT_WORKFLOW.md` (§3.2 Gate P, §4.6, §5.3) | Two gates; planning is documentation only |
| Design authority | DPT-PLAN-012 (V1) as amended by DPT-PLAN-013 (V1.1, merged PR #37 `3e87027`); [[Luxury_Design_Tokens_and_Components]]; [[Luxury_Routes_and_Wireframes]] | Kept unchanged; §8 extends its wireframes |
| Product context | `PRODUCT.md`. `DESIGN.md`: NOT FOUND | Product principles 1–4 |
| V1.1 implementation | `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` (merged PR #38, `a926385`) | The reuse assessment (§9) |
| Read contract | [[Post_PR30_First_Readonly_Web_Slice_ADR]]: **POST30-READ-1** and POST30-READ-BUDGET-1. APP-05 `APP05-READONLY-CATALOGUE-DETAIL` and APP-06 `APP06-READ-V1-BOUNDS` are ACCEPT-DESIGN (register r9) | The data contracts (§6) |
| UI-server contract | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] (SUS-1 r8; APP-03 ACCEPT-DESIGN `SEPARATE-UI-SERVER`): BJ-01 to BJ-07, PC-01 to PC-05, §9, LR-01 to LR-08, §12 | The mock/live boundary (§5, §17) |
| Dependency map | [[Post_PR30_Dependency_and_Gate_Map]] (P30-U01 to U13) | Position of this work (§3) |
| Owner decisions | [[Post_PR30_Owner_Decision_Register]] r9: 12 ACCEPT-DESIGN / 0 REQUEST-REVISION / 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). [[Post_PR30_Owner_Decision_Packet]] | §19 |

## 2. Goal and the no-throwaway principle

**Goal.** A demonstrable perfume catalogue built from synthetic data, with:
- responsive browsing;
- search, filters, sorting and pagination;
- detail pages with a fragrance-note pyramid;
- honest unknown states and image placeholders;
- English and Thai.

Its presentation layer must be the one a future authorized backend will feed.

**No-throwaway principle.** Every V1.2 module falls into exactly one of two classes:
- **Carried forward** to the live build: views, components, state renderers, pagination UI, i18n strings, the contract types and their validator.
- **Mock-only by design**, and excluded from any live build (SUS-1 BJ-07, LR-07): the mock adapter and the synthetic fixtures.

No third category is allowed. V1.2 therefore builds the catalogue on the shapes of the already accepted read contract (POST30-READ-1), not on a mock-specific shape. Where the demonstration needs more than READ-1 offers (filters, name sorting, family), V1.2 adds it as an explicit, declared **capability** that a live reader can leave off. The UI is never forked.

**Not in scope:**
- live data, an API client, a database, authentication or sign-in screens;
- matching, scores, media acquisition, Cart or Collection;
- deployment or any public exposure;
- Notes-route redesign; Home or About redesign;
- any change to tokens, fonts, rules R1–R5 or T1–T8.

## 3. Position in the U01–U13 dependency map

- **The lane this work belongs to.** V1.2 is the "owned-mock presentation subtask" of **P30-U07**. The map states that it "can run in parallel after its separate exact UI approval; live data activation still requires U06". SEQ-01's alternative `OWNED-MOCK-UI-FIRST (after exact UI task approval)` names the same lane.
- **No other unit is needed.** V1.2 depends on no U01–U06 output, and it requires no answer to SEQ-01 (§19). Its own approval is the merge of this plan plus a separate implementation task.
- **What it does not do:**
  - it starts nothing in U01–U13;
  - it does not bind live data (U07 live stays not authorized);
  - it does not satisfy LR-08 (the live 404 stays BLOCKED, pending the LR-08-B spike);
  - it does not touch U03 or any deferred independent review.

## 4. Requirements

| ID | Requirement |
|---|---|
| R-V12-01 | Responsive catalogue at `/explore` and `/th/explore`, from 320px to 1920px, built on the V1.1 grid and breakpoints |
| R-V12-02 | **Search** over the record name and brand only (READ-1's search fields), submitted explicitly and evaluated on the server (SUS-1 BJ-02) |
| R-V12-03 | **Filters, as declared capabilities:** brand, concentration and note (all derived from READ-1 field paths), plus the V1.1 family filter as a mock-only extra (§14, D-V12-4) |
| R-V12-04 | **Sorting, as declared capabilities:** name A–Z and name Z–A with a stable ID tie-break. A reader without the capability shows no sort control |
| R-V12-05 | **Pagination:** forward cursor paging, 10 items per page; opaque page handles; no totals, facet counts or global-completeness claims (READ-1 `coverage="authorized_page_only"`) |
| R-V12-06 | **Detail** at `/perfume/<ref>` and `/th/perfume/<ref>`, rendering the eight READ-1 field paths: name, brand, concentration, release year, and notes top, heart, base and general |
| R-V12-07 | **Note pyramid:** top, heart, base and general shown as separate labelled lists. Each list has its own state: usable, incomplete, unknown or unavailable. General notes never fill a layer. There is no known-empty state (READ-1 has no closure) |
| R-V12-08 | **Image placeholder:** every record shows the placeholder treatment with an accessible "image not available" statement; no product imagery, no bottle depiction |
| R-V12-09 | **Honest states:** every field and page state in §8.5 is a distinct, labelled, non-colour-only text. Unknown is never rendered as zero, "none" or blank |
| R-V12-10 | **Synthetic truthfulness:** every synthetic record and its provenance say they are synthetic. No mock path may emit a "reviewed" provenance kind, a real source, a licence, a URL, a score or a rating |
| R-V12-11 | **English and Thai** for all new UI chrome. New Thai strings stay `draft` until the Owner reviews them. Record values are shown as recorded with their own language tag, never machine-translated (SUS-1 §9) |
| R-V12-12 | **Isolation:** one server-only mode setting; a V1.2 build is `mock`. The live mode is not implemented. Fixture and mock-adapter modules are listed for the live-build exclusion check (BJ-07) |
| R-V12-13 | **Security headers and methods:** V1.1 privacy and security behaviour kept: the CSP, `no-store`, noindex, GET/HEAD-only routes with 405 and `Allow`, and `prefetch={false}`. The **only** exception is the bounded D-V12-1 change (§12, §14, V12-A17): CSP `form-action 'self'`, and POST accepted on `/explore` and `/th/explore` alone. No new network egress; no client-side dataset on the catalogue route |
| R-V12-14 | **Accessibility:** WCAG 2.1 AA target (§11). No conformance claim without the stated tests |

## 5. Architecture: one read port, two adapters (one implemented)

```mermaid
flowchart LR
  V["Views and components (carried forward)"] --> P["Server-only read port: CatalogueReader"]
  P --> M["Mock adapter + synthetic fixtures (V1.2; mock-only, BJ-07 excluded)"]
  P -.-> L["Live adapter: service client (future U07 task; NOT in V1.2)"]
  C["Contract types + strict validator (carried forward)"] --- P
```

### 5.1 The port
`CatalogueReader` is a **server-only** module (it imports `server-only`; SUS-1 BJ-01) with three operations:
- `capabilities()`, which returns a static `ReaderCapabilities`;
- `catalogue(request)`, which returns a read envelope carrying a catalogue page;
- `profile(ref, fields)`, which returns a read envelope carrying a profile.

Views call only the port. They never import fixtures. Client components receive only the display props they render (BJ-02).

### 5.2 Capabilities
`ReaderCapabilities` lists the filters, sorts and mock-only extras a reader supports. The UI renders a control **only** for a declared capability. When a request names an undeclared capability, the result is `invalid_request`, never silently ignored.

| Capability | Mock adapter (V1.2) | READ-1 live reader (future) |
|---|---|---|
| search (name, brand) | yes | yes |
| sort `canonical_id_asc` | yes (internal default for tests) | yes (only sort) |
| sort `name_asc` / `name_desc` | yes | no (would need a READ-1 successor) |
| filter brand / concentration / note | yes | no (would need a READ-1 successor) |
| extra: family, description, accords (V1.1 editorial) | yes, mock-only | never (family is excluded from READ-1 field paths) |

So when a live reader replaces the mock, filters and name sorting disappear from the UI automatically, and the remaining catalogue is exactly READ-1's. Restoring them later needs a versioned contract amendment and data mapping (§17 M3), not a UI rewrite.

### 5.3 Mock adapter
The mock adapter does on the server what the live service will do:
- it applies search, filters and sort to the synthetic set;
- it returns one page of at most `page_size` items, with `has_more` and an opaque `next_cursor`.

The cursor is an opaque string bound to the query, filters, sort and page position. A mismatched, malformed or expired cursor gives `invalid_request`. That outcome renders the same "this page is no longer available" state the live cursor rules require: lifetime and binding per READ-BUDGET-1. The mock simulates the lifetime with an injectable clock in tests.

### 5.4 Synthetic provenance, without fabrication
READ-1's provenance has one kind, `reviewed_selected_observation`, which asserts human review and rights checks. A synthetic record must never claim that. The UI provenance type is therefore a closed union of two variants:
- `{ kind: "synthetic_fixture", fixture_version, authored_for }`, which only the mock adapter may emit;
- `{ kind: "reviewed_selected_observation", … }`, as READ-1 defines it, which only a future live adapter may emit.

The validator enforces both directions:
- the mock adapter rejects `reviewed_selected_observation`;
- the live adapter rejects `synthetic_fixture`.

The disclosure UI renders each variant in its own words.

### 5.5 Mode and isolation
- **Mode setting:** one server-only setting, `DPT_UI_MODE`, read at build time, with values `mock` or `live` (LR-07). V1.2 implements `mock` only. `live` fails closed with the localized temporarily-unavailable view, and no live client code exists.
- **Live-build exclusion list:** the V1.2 plan adds `web/src/mock/**` to SUS-1's BJ-07 list. It already names the V1.1 fixture modules, the fixture search, the fixture loader and the proxy slug set.
- **The exclusion check runs on the build output:** APP03-T09 belongs to the future live task. V1.2 adds a mock-build test that the client chunks contain no fixture prose and no cursor internals.

### 5.6 Mock-only by design (the complete discard list at live time)
1. `web/src/mock/**`: the adapter, the synthetic V2 fixtures and the mock cursor codec.
2. The V1.1 fixture modules SUS-1 BJ-07 already names.
3. The mock-only extras renderers (family, description and accords blocks) in their own module.
4. The proxy fixture reference set, and the mock-only `experimental.globalNotFound` (LR-08 decides the live 404).

## 6. Data contracts (TypeScript mirrors of POST30-READ-1, plus declared mock extensions)

Types live in `web/src/read/contract.ts` (server-only). The strict validator in `web/src/read/validate.ts` checks every reader result before it reaches a view:
- closed objects; unknown or duplicate keys rejected;
- no coercion;
- the length limits of READ-BUDGET-1.

The validator is used unchanged by any future live adapter.

| Type | Fields (READ-1 exact unless marked) |
|---|---|
| `CatalogueRequest` | `query_text` (string, ≤ 128 Unicode scalars and ≤ 512 UTF-8 bytes; empty = browse); `page_size` (integer 1–20, UI sends 10); `cursor` (opaque string ≤ 1024 ASCII, or null); `sort` (READ-1: `canonical_id_asc`; **mock extension:** `name_asc`, `name_desc`); `filters` (READ-1: `{}`; **mock extension:** optional `brand_id`, `concentration`, `note_id`, `family_id`, each a single value) |
| `ReadEnvelope<T>` | `schema="post30.read.response.v1"`; `operation` = `catalogue` or `profile`; `outcome` = `ok` or `unavailable`; `request_ref` (opaque, non-object correlation value); `data`: T or null |
| `CataloguePage` | `items` (0–20 `CatalogueItem`); `next_cursor` (string or null); `has_more` (boolean); `coverage="authorized_page_only"`. No total and no facet counts |
| `CatalogueItem` | `profile_id` (canonical lower-case UUID); `name` (usable string field; required to appear); `brand`, `concentration`, `release_year` (field envelopes) |
| `Profile` | `profile_id`; `fields` (requested `Field` entries in fixed order); `matching={state:"not_enabled",fit:null}`; `data_confidence={state:"not_evaluated",value:null}`; `pairwise_evidence={state:"not_queried",items:[]}`; `image={state:"placeholder",asset:null}` |
| `Field` | `path` ∈ {`name`, `brand`, `concentration`, `release_year`, `notes.top`, `notes.heart`, `notes.base`, `notes.general`}; `state` ∈ {`usable`, `incomplete`, `unknown`, `unavailable`}; `value`; `provenance`; `closure` ∈ {`not_applicable`, `unknown`}. State and value combinations exactly as READ-1 states them |
| Values | name and concentration: non-empty string; brand: `{id: UUID, name}`; release_year: integer 1000–9999; note list: ordered array of `{id: UUID, name}` |
| `Provenance` | the union in §5.4 |
| `MockExtras` (**mock-only**, a separate object keyed by `profile_id`, never inside `Profile`) | `family` (a V1.1 `Field<string>` equivalent); `description` (EN source plus Thai overlay with review state); `accords` |
| Outcomes | `ok` → page; `unavailable` → 404 view (uniform, no cause); `invalid_request` → localized error view or the expired-page state; `temporarily_unavailable` → 503 view. The error codes and literals are READ-1's `post30.error.v1` set |

## 7. Synthetic fixture dataset V2

**Size.** 48 synthetic records, which gives at least 5 pages at 10 per page. They are composed of:
- the 12 V1.1 records, kept with their names and approved translations, re-keyed to synthetic UUIDs;
- 36 new records.

The size is a demonstration need, not a claim of inventory. No count is shown to users (READ-1 has no totals).

**Truthfulness rules (validator-enforced):**
- **Names:** every name, brand, note label and house is invented, and checked against a project denylist of real perfume houses maintained by the Owner (the agent proposes the initial list; it is not exhaustive). Names are not built to resemble real products.
- **Concentration:** uses generic category terms only: Eau de Parfum, Eau de Toilette, Extrait, Cologne. These describe the synthetic record, not any product.
- **Release years:** synthetic values, labelled on the detail page as part of a synthetic record.
- **Not allowed:** URLs, licences, publishers, reviews, ratings, prices, sellers, scores, similarity values, chemical or botanical claims.
- **Provenance:** every record has `synthetic: true`, `rights: "project_owned_synthetic"` and `synthetic_fixture` provenance.

**State coverage.** The validator also requires, across the set:
- each of `usable`, `incomplete`, `unknown` and `unavailable` on scalar and note fields;
- at least one record with every note list unknown;
- at least one record with only general notes;
- at least one record whose top list is incomplete and empty, which must render as incomplete, not empty;
- at least one Thai-script brand and one Thai-script name, to exercise language tagging and Thai search folding;
- at least one maximum-length name;
- at least one record excluded from the catalogue because its name is not usable. That exercises READ-1's rule that such items are excluded before paging.

**V1.1 semantics change.** V1.1's "authored empty layer" (known-empty) has no READ-1 equivalent. V1.2 fixtures express it as `incomplete` with an empty list and `closure: unknown`, and its wording changes (§13 C12-04).

## 8. Page inventory and UX

### 8.1 Catalogue: `/explore`, `/th/explore`
Layout as in the V1.1 Explore wireframes: header, mock notice, h1, search, toolbar, result grid, footer. Changes:

- **Search:**
  - an explicit submit, by button or Enter, renders page 1 on the server;
  - there is no instant client-side filtering on the live-shaped path;
  - the query transport follows D-V12-1 (§14): a same-site POST to `/explore` or `/th/explore`, under the rules of V12-A17.
- **Toolbar:** one control per declared capability: Brand, Concentration, Note, Family (mock extra) and Sort.
  - Filter values come from the reader's own option list. In the mock this is derived from the synthetic set; the live reader declares none.
  - Invalid or undeclared filter values give V1.1's "This filter is unavailable" with Reset.
- **Result status:** "Showing items 1–10" plus "More results available" when `has_more`. No total.
- **Pagination:**
  - a `nav` landmark ("Pages of results") with a **Next page** link carrying the opaque handle (`rel="next"`) and a **Back to first page** link;
  - previous pages come from browser history; there are no page-number links, since READ-1 is forward-only;
  - the page ordinal ("Page 2") comes from the UI server's own response-scoped handle (SUS-1 BJ-06).
- **States:**
  - browse (empty query), results, no results ("No records fit this search" with Clear);
  - page expired ("This page is no longer available. Start again from the first page.");
  - zero records available (an honest empty catalogue, the live first-slice expectation);
  - temporarily unavailable (503 view).
- **Cards:** name, brand, concentration and release year, each with its field state, plus the image placeholder. No description on cards, since READ-1 items carry none.

### 8.2 Detail: `/perfume/<ref>`, `/th/perfume/<ref>`
- **Layout:** the V1.1 detail grid (7/5 split on desktop): breadcrumb, mock marker, h1 (name), then brand, concentration and release year as a definition list with field states.
- **Image placeholder** in the reserved 4:5 area (4:3 on phones).
- **Note pyramid** (full width, §8.3).
- **"About this record" disclosure:** provenance per §5.4. Mock: "Synthetic record authored for this demonstration; no real source." Live: publisher, licence label and attribution only when authorized, plus the reviewed and rights-checked dates.
- **Mock-only extras block:** family, description and accords, under its own heading ("Mock study notes"), rendered only when the reader declares `extras`.
- **Absent by design:** scores, matching, similarity, price, seller, purchase or collection controls. Matching, data confidence and pairwise evidence are **not rendered**; their READ-1 states are "not enabled" or "not evaluated", and the UI must not imply they exist.
- **Unknown or unavailable `<ref>`:** the uniform localized 404, through the existing mock-authorized mechanism. The live 404 stays LR-08-BLOCKED.

### 8.3 The note pyramid
| Layer state | Rendering (EN) | Rule |
|---|---|---|
| usable, non-empty | heading plus a list of note names | Each name is a link to `/explore?note=<id>` only if the reader declares the note filter; otherwise plain text |
| incomplete | the list, plus "This list may be incomplete" | An empty incomplete list reads "No notes recorded; this list may be incomplete", never "None" |
| unknown | "Not recorded" | Distinct from incomplete; never a blank layer |
| unavailable | "Not available" | No cause shown |

- **Layout:** Top, Heart and Base appear as a vertical sequence of labelled sections (the V1.1 wireframe rule: no narrowing triangle that squeezes labels). General notes form a separate section and never fill a missing layer.
- **Accessibility:** the layer headings are real headings; each state is text, not colour or icon alone; there are 44px hit regions.

### 8.4 Header search, Home, Notes, About
- **Header search:** the dialog becomes a submit-to-catalogue form, the same flow as live (SUS-1 §12 "submits an explicit query"). Its instant results are removed (§13 C12-03).
- **Home:** featured links and "Explore by scent" links move to the new detail references and the declared filters. No other change.
- **Notes:** unchanged (mock-only content). Its note links keep working through the note filter capability. Live notes indexing stays deferred (SUS-1 §12).
- **About:** unchanged, apart from wording that says the catalogue is a larger synthetic set.

### 8.5 State catalogue (new strings; EN source, TH draft for Owner review)
Field states: usable (no label), incomplete, unknown ("Not recorded"), unavailable ("Not available").

Page states:
- browse;
- results;
- no results;
- page expired;
- empty catalogue;
- invalid filter;
- temporarily unavailable;
- not found (existing).

Labels:
- Brand; Concentration; Release year; Notes; Top; Heart; Base; General notes;
- Next page; Back to first page; Page n; Showing items a–b; More results available;
- Image not available;
- About this record; Synthetic record;
- Mock study notes.

## 9. Component reuse assessment (V1.1 `web/` at `be5cea26`)

| V1.1 module | V1.2 disposition | Reason |
|---|---|---|
| `root-shell`, `site-header`, `site-footer`, `skip-link`, `header-offset`, `menu-dialog`, `language-links`, `nav-links`, `ui/dialog`, `profile-dialog` | **Reuse as-is** | Chrome is mode-independent (SUS-1 §12) |
| `i18n/locale`, `i18n/client`, `i18n/messages`, `script-text`, `mock-label` | **Reuse; extend** `messages` with §8.5 keys | Typed dictionary; a missing key fails the type check (V02) |
| `select-field`, `query-input`, `count-status` | **Adapt** | `count-status` becomes the page-scoped result status (no totals); `query-input` gains explicit submit |
| `study-visual` | **Adapt** into the image-placeholder treatment | Abstract, depicts no product; allowed in both modes (SUS-1 §12) |
| `perfume-entry` | **Adapt** to `CatalogueItem` with field states | The card model changes from fixture to READ-1 item |
| `views/detail` | **Rework** around `Profile` fields, the note pyramid and the extras block | Today it reads `fixtureSet` directly (BJ-07 module) |
| `explore-catalogue`, `views/explore` | **Replace** with a server-rendered catalogue page plus a small client island for the form controls | The V1.1 client-side filtering is mock-only per BJ-02 |
| `search-dialog` | **Adapt** to submit-only | BJ-02 and SUS-1 §12 |
| `route-memory`, `navigation-memory`, `use-page-state` | **Adapt** | Restore scroll and focus for server-rendered pages; no query stored client-side |
| `catalogue/search.ts` | **Keep its pure functions** (fold, clip, collation) and move them into the mock adapter | The fixture search is BJ-07-excluded; the text rules are reused by the mock |
| `fixtures/*`, `server/catalogue.ts` | **Keep for Home, Notes and About** (mock-only, unchanged); the catalogue and detail no longer use them | Avoids reopening approved translations |
| `notes-index`, `views/notes`, `views/home`, `views/about`, `overlay`, `scent-folio`, `about-contents` | **Reuse**; only link targets change | Out of V1.2 scope |
| `proxy.ts` | **Adapt** the detail reference set to synthetic UUIDs (mock-only); headers unchanged | LR-02 keeps it out of live |

## 10. Localization
- **Routes:** English unprefixed, Thai under `/th`, the language switch keeps the page; all unchanged.
- **Switching on catalogue pages:** the switch keeps declared filters and sort, and drops the page handle and the query (a handle is response-scoped). The new page reloads at page 1.
- **Text:**
  - new chrome strings: English source, Thai drafted by the agent and marked `draft`, reviewed by the Owner in one batch (as in DPT-PLAN-013 4.3);
  - record values (names, brands, note names) are shown as recorded, with `lang` from the value's script (`ScriptText`), never translated;
  - the 192 approved mock translations are untouched.
- **Search folding:** Thai and English via V1.1's NFKC-and-lowercase rules; Thai-script synthetic names are searchable from both locales.

## 11. Accessibility (WCAG 2.1 AA target)
- **Structure:**
  - one h1 per page;
  - forward navigation focuses the h1;
  - history navigation restores the originating card's focus and scroll (V1.1 rule);
  - landmark navigation for pagination;
  - `rel="next"` on the Next page link.
- **Results:** server-rendered result status in a polite live region on in-page updates only; a full navigation does not double-announce.
- **States:** every state is conveyed in text; no colour-only or icon-only meaning; contrast as V10.
- **Reach and reflow:** 44px targets; keyboard reach for every control; reflow at 320px, 200% text and 400% zoom; WCAG 1.4.12 spacing; forced colours; reduced motion; Thai marks unclipped (V12).
- **Not claimed:** screen-reader, Safari, Firefox and physical-device checks are NOT RUN unless someone runs them; no conformance claim.

## 12. Security, privacy and data-rights constraints (preserved)
- **No network or storage:** no network call from the UI server or the browser to anything but itself; no service URL, credential or `NEXT_PUBLIC_*` identifier (BJ-03); no service worker, `localStorage`, IndexedDB or query history (PC-05).
- **Headers and privacy:** `no-store` and noindex on every page; `prefetch={false}` on catalogue and detail links (PC-04); no query text in the URL or logs (D-V12-1 (a), V12-A17).
- **CSP and methods:** both unchanged, except the bounded D-V12-1 (a) change in §14, made with Owner approval:
  - CSP `form-action 'self'`;
  - POST accepted **only** on `/explore` and `/th/explore`;
  - GET and HEAD everywhere else, with 405 and `Allow` as today.
- **No data reaches the client:** no dataset, cursor internals, provenance list or fixture prose (BJ-02, BJ-04 scan extended to the mock build).
- **No real data:** no real records, sources, rights or images. Synthetic data only, marked at every entry point (product principle 3).
- **Untouched:** U01, U03, M6-PX, W-R7, PR #8, the database, migrations, receipts and the deferred independent reviews.

## 13. Changes to accepted V1.1 behaviour (accepted only by merging this plan)
| ID | Change | Why |
|---|---|---|
| C12-01 | Detail references change from slugs to synthetic canonical UUIDs (`/perfume/<uuid>`) | LR-01 live route shape; avoids a slug path that live cannot have (D-V12-2) |
| C12-02 | Catalogue search becomes an explicit server-side submission; the result count becomes page-scoped with no total | BJ-02; READ-1 has no totals |
| C12-03 | Header search dialog submits to the catalogue instead of showing instant results | SUS-1 §12 header-search rule |
| C12-04 | "No entries in this mock layer" (known-empty) becomes the incomplete state | READ-1 has no known-empty closure; DATA-04 |
| C12-05 | Explore search covers name and brand only; it no longer searches descriptions | READ-1 search fields |
| C12-06 | Explore gains Brand, Concentration and Note filters and paging; Family stays as a mock extra | Demonstration scope via capabilities |

## 14. Owner decisions for this plan
| ID | Question | Recommended | Alternatives |
|---|---|---|---|
| D-V12-1 | How the search query travels | **(a)** Same-origin POST submission rendered on the server; later pages via opaque handles. The query stays out of the URL, history and access logs (READ-BUDGET-1). Needs two bounded mock changes. (1) CSP `form-action 'self'`, which SUS-1 already plans for live. (2) The proxy method allow-list gains POST on `/explore` and `/th/explore` only; every other route keeps GET and HEAD with 405 and `Allow`. Rules for an accepted POST: a same-origin `Origin` check (the SUS-1 SP-06 pattern); `application/x-www-form-urlencoded` only; the READ-1 query bound plus declared filter and sort fields, with anything else giving the fixed `invalid_request` view; no redirect that places the query in a URL; refresh and later pages use the response-scoped handle (BJ-06), not a form resubmission | (b) GET `?q=`: bookmarkable and simplest, but the query lands in the URL, history and logs; (c) keep V1.1's in-memory client query for the mock only (a mock-only path; contradicts §2) |
| D-V12-2 | Detail reference | **UUID references now (C12-01)** | Keep slugs in the mock and change at live time (two code paths) |
| D-V12-3 | Dataset size | **48 records** (12 V1.1 + 36 new) | 24 (3 pages); 96 (more paging stress; more Owner review load) |
| D-V12-4 | V1.1 family filter and editorial extras | **Keep as the declared mock-only capability `extras`**, visually separate, with no live path | Drop them from catalogue and detail now (Home and Notes keep their family content) |
| D-V12-5 | Header instant search (C12-03) | **Submit-only** | Keep instant results as mock-only (a throwaway path) |
| D-V12-6 | Thai drafts for new strings | **Agent drafts, Owner reviews in one batch** | The Owner supplies the Thai text |

**Owner direction (2026-12-22).**
- The recommended option for each of D-V12-1 to D-V12-6. D-V12-1 is directed subject to preserving the existing security requirements, with the header and method change documented for review (§12, V12-A14, V12-A17).
- C12-01 to C12-06 accepted in principle.

Both are subject to final planning acceptance at the merge of this plan. This is not an implementation authorization. DATA-01, DATA-04 and SEQ-01 are kept separate (§19).

## 15. Acceptance criteria (all NOT RUN; for the implementation task)
| ID | Pass condition |
|---|---|
| V12-A01 | Every reader result passes the strict validator; a mutated envelope fails it: unknown key, duplicate key, wrong state/value pair, over-length text, `reviewed_selected_observation` from the mock |
| V12-A02 | Search, filters, sort and paging are computed on the server; the client chunks hold no fixture dataset, prose, cursor internals or provenance list (extended `scan:output`) |
| V12-A03 | Paging covers all 48 records exactly once in every declared sort, with a stable tie-break; `has_more` is false on the last page; no total appears anywhere |
| V12-A04 | A malformed, foreign-query or expired handle shows the page-expired state, never another page's items |
| V12-A05 | Every field state in the coverage matrix (§7) renders its distinct text in EN and TH; unknown never renders as zero, "none" or blank; an empty incomplete list never renders as "none" |
| V12-A06 | General notes never appear in a layer; the four layers keep their order and headings at every width |
| V12-A07 | Undeclared capabilities show no control. A test reader declaring only READ-1 capabilities removes every filter and the name sort, and the catalogue still works (live-shape rehearsal) |
| V12-A08 | Invalid filter values show "This filter is unavailable" with Reset in both languages; undeclared query keys are dropped with replace |
| V12-A09 | Unknown or malformed `<ref>` returns 404 in the right language with no echo; known synthetic UUIDs return 200 |
| V12-A10 | Every synthetic record carries the synthetic marker and `synthetic_fixture` provenance; the fixture validator rejects URLs, licences, scores, prices and denylisted names |
| V12-A11 | Language switch keeps declared filters and sort, drops the handle and query, and works without scripting |
| V12-A12 | V1.1 V01–V16 rerun on both languages, as amended by §13. The V1.1 receipt counts (`npm test` 122; Playwright 305 each in Chrome and Edge, candidate `53d0126`) are a baseline, not a target; a changed or removed test needs a stated reason |
| V12-A13 | Accessibility per §11 with automated axe checks on every new state; keyboard-only paging and filtering |
| V12-A14 | Headers, methods and isolation unchanged except the D-V12-1 change (§14):<br>• every CSP directive other than `form-action` (which becomes `'self'`) is byte-identical to V1.1, including the per-request nonce;<br>• `no-store` and noindex on every page;<br>• GET/HEAD-only with 405 and `Allow` on every route except the two catalogue POST routes covered by V12-A17;<br>• no egress;<br>• clean `npm ci`, uncached image build, Docker preview smoke on `localhost:3000` |
| V12-A15 | Initial JS at most 200 KiB gzip per route and CLS at most 0.1 in both languages (V14 budgets) |
| V12-A16 | Owner review of the new EN/TH strings recorded; no `draft` string shipped as reviewed |
| V12-A17 | Under D-V12-1 (a): POST is refused with 405 and `Allow` on every route except `/explore` and `/th/explore`. A cross-origin or missing `Origin`, a wrong content type, an over-bound query or an undeclared field gives the fixed `invalid_request` view with no echo. The query appears in no URL, `Location` header, access-log line or client storage. Refresh and back navigation never resubmit the form |

## 16. Minimum implementation scope and task map
**Proposed task:** `IMP-WEB-03`. The ID is unallocated until the implementation intake re-verifies it; it was free in every ref on 2026-12-22. One branch from merged `main`, one Draft PR, internal checkpoints, one receipt.

| Checkpoint | Work | Exit evidence |
|---|---|---|
| CP0 | Verify the plan merge SHA; rerun the V1.1 suites on `main` | Recorded counts; no source change |
| CP1 Contract | `read/contract.ts`, `read/validate.ts`, the port, capabilities, mode setting | Validator unit tests including V12-A01 negatives |
| CP2 Mock data | Synthetic V2 fixtures, fixture validator, mock adapter, cursor codec | V12-A03, A04, A10; coverage matrix |
| CP3 Catalogue | Server-rendered `/explore` with search, declared filters, sort, paging and states; header search submit | V12-A02, A05 (catalogue), A07, A08, A17 |
| CP4 Detail | Profile detail, note pyramid, placeholder, disclosure, extras block, UUID references | V12-A05, A06, A09 |
| CP5 Language and Owner batch | New strings in EN and TH drafts; one Owner review batch | V12-A11, A16 |
| CP6 Verification | V12-A12 to A15, Docker rebuild, the frontend tool audit per project rules, records, independent review | Exact SHA; PR ready for Owner review |

**Minimum useful demonstration:** CP1 to CP4 plus the English half of CP5. Thai strings may ship as reviewed only after the Owner batch.

**Explicitly deferred:**
- Notes-route changes;
- a Home redesign;
- live adapter, sign-in or settings;
- LR-08-B;
- media;
- matching.

## 17. Migration strategy: synthetic fixtures to authorized backend data
| Stage | Trigger (all gates of DEVELOPMENT_WORKFLOW apply) | Change | What is discarded |
|---|---|---|---|
| M0 (this plan) | Merge of DPT-PLAN-014, then IMP-WEB-03 | Mock adapter behind the port; `DPT_UI_MODE=mock` | Nothing |
| M1 | U05 and U06 accepted and implemented; a separately approved U07 live-binding task | Add a server-only live adapter (service client) implementing the same port with READ-1 capabilities; reuse the contract types and validator | Nothing yet (mock build still exists) |
| M2 | LR-08 resolved (LR-08-B spike accepted); the live sign-in pages (SUS-1 §3 item 4) separately approved | Live build with `DPT_UI_MODE=live`; BJ-07 exclusion verified on the build output (APP03-T09); filters and name sort disappear by capability | The §5.6 list, excluded from live builds (the mock build may remain for design work) |
| M3 (optional) | A versioned READ-1 successor accepted, with data mapping (for example family through DATA-02 and U02) | The live adapter declares new capabilities | Nothing; the UI already renders them |

A live catalogue may honestly show **zero items** until human review accepts claims (U01 and U04). The empty-catalogue state of §8.1 is built for that.

## 18. Separate data-readiness work toward real catalogue records (not part of this PR)
| Item | Owner of the action | Gate |
|---|---|---|
| Commission the U01 r14 independent review (G-IND), then the Owner's security-design decision | Owner | Specialized independent review; stays pending |
| Answer DATA-01, DATA-04 and SEQ-01 (§19) | Owner | None beyond the answer |
| Human field review of the 46 claims (43 DEFER / 3 UNKNOWN / 0 ACCEPT today) | Owner (agent prepares, never decides) | DATA-01 answer and the accepted U01 contract |
| Data-rights and source register for the 5 IMP-ENR-01 records: attribution, licence status, retrieval date, confidence, metadata only | Agent drafts, Owner reviews | A separate docs-only planning task |
| U02 identity and edition evidence preparation (DATA-02 and DATA-05 are ACCEPT-DESIGN) | Agent prepares, Owner decides | A separate planning task; U01 precedes any transition |
| U03 completion | Owner commissions reviews | The deferred independent reviews and open acceptance gates listed in the IMP-APP-01 task note; the Owner's decision on PR #45 (M6-PX). U03 stays BLOCKED until then |
| U04 → U05 → U06 contracts and implementation | Separate planning and implementation tasks | U05 to U07 are not authorized |

## 19. Unresolved Owner choices: DATA-01, DATA-04, SEQ-01
None blocks this plan. They govern the real-data lane. The wording templates in [[Post_PR30_Owner_Decision_Packet]] are templates, not answers.

| Decision | Recommended option | Alternatives | What an answer enables | Relevance to V1.2 |
|---|---|---|---|---|
| DATA-01 | `DATA01-REVIEW46-NO-PROMOTION`: individual human review of the 46 provenance-bound claims, with accept, reject, defer or request-evidence; the process only, no claim accepted | `DEFER-REVIEW`; `NARROW-CLAIMS` (a revised exact subset) | Preparing the U01 field review; still needs the accepted U01 contract (G-IND) | None directly. Real records reach the catalogue only through this path |
| DATA-04 | `DATA04-UNKNOWN-NO-CLOSURE`: missing is unknown, never zero, false or known-empty; incomplete notes prove no absence; nothing becomes matching-eligible | `DEFER-ABSENCE-SENSITIVE-METHODS`; `REVISE-DOMAIN-POLICY` (a new version) | Honest incomplete factual display, while preventing false exclusions in future matching | V1.2 already renders READ-1's states, which match the recommended option. A different answer could require a successor read contract, not a UI rewrite |
| SEQ-01 | `SEQ01-SMALL-READONLY-UNITS`: the 13 packet-local units with 22 prerequisites as sequencing design; no runtime branch started by the answer | `CLI-ONLY-DEFER-WEB`; `OWNED-MOCK-UI-FIRST` (after exact UI task approval); `REVISE-SEQUENCE` | Sequencing for unit-by-unit task approval | V1.2 is consistent with the recommended option and with `OWNED-MOCK-UI-FIRST`. Only `CLI-ONLY-DEFER-WEB` would pause it |

## 20. Risks and open questions
- **Owner review of the V1.1 changes:** C12-01 to C12-06 change accepted behaviour and need Owner acceptance.
- **D-V12-1 (a)** changes one CSP directive and the method allow-list of two routes in the mock. It needs the focused header, method and origin tests of V12-A17. Live POST handling remains SUS-1's.
- **Live-like paging in the mock:** the mock cursor imitates live rules but is not the service's cursor. Live cursor binding and lifetime stay the service's (READ-BUDGET-1), and are tested in U06 and U07.
- **Denylist coverage:** a real-name denylist cannot be exhaustive. The Owner reviews the synthetic name list once in CP2.
- **Out-of-date contract:** POST30-READ-1 is accepted design but not implemented. If a later revision changes the DTOs, the contract types and validator follow. The plan binds READ-1 as of `fdd6c41`.
- **Experimental Next.js feature:** `experimental.globalNotFound` stays authorized for the mock only (SUS-1). V1.2 does not extend its use.

## 21. Boundaries and rollback
- **No change:** no application code in this PR; no change to `web/`, `database/`, `service/`, migrations, receipts, PR #8, #43 to #46, U01, U03 or any review state.
- **Nothing external:** no external data, network fetch, dependency change, image generation, deployment or publication.
- **Rollback of this plan:** revert the documentation PR. There is no runtime effect.
- **Rollback of the D-V12-1 change, for IMP-WEB-03:** the change must stay confined to three places: the proxy method allow-list, the CSP `form-action` value and the catalogue form handler. Reverting those three restores V1.1's GET/HEAD-only routes and `form-action 'none'`. Falling back to option (b) or (c) needs a new Owner decision.
