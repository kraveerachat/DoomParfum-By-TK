---
id: DPT-PLAN-015-U04-U07-PROPOSALS
project: DoomParfum By TK
type: task_proposals
status: proposed
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, database, frontend]
source_of_truth: "../../README.md"
---

# Task proposals U04 to U07: from accepted facts to the live catalogue

Concrete proposals for the four units between the first accepted claim and the first live page. **No unit is authorized, no task ID is assigned, no code was written.** Each unit needs its own merged plan. It builds on [[DPT-PLAN-015_Live_Catalogue_Preparation]] (field mapping, states, response shapes) and changes no contract. Code facts are from V1.2 at `1f54af8`.

## 1. Order and size

| Unit | Delivers | Waits for | Tasks | Can be prepared now? |
|---|---|---|---|---|
| **U04** | Reviewed facts in the database | U01, U02, U03, R-CSV | U04-1, U04-2 | Contract text only |
| **U05** | Read-only access to accepted facts | U03, U04 | U05-1, U05-2 | Contract text only |
| **U06** | Service that answers READ-1 | U05 | U06-1 | No |
| **U07** | Live pages | U06, 404 decision, UP-G1, D-LIVE-1 | U07-1 to U07-5 | Texts for U07-3 |

The merged map lets U05 start only after U04 is accepted. An empty catalogue can still be the first thing a visitor sees: U04 may be accepted with synthetic test rows, before a real claim passes.

## 2. U04: store reviewed facts

**U04-1, contract.** Settles the open points: who holds the writer role, what a reviewer's decision looks like when it reaches the database, and how a mistake is undone.

**U04-2, one write path.** Input: one reviewed decision. Output: all rows, or none.

| Step in one transaction | Table | Rule |
|---|---|---|
| 1. Source and rights | `sources`, `rights_assessments` | Each of the seven uses stated on its own. `checked_at` is the time of the real check |
| 2. Captured record | `source_records` | `retrieved_at` from [[DPT-PLAN-015_Retrieval_R1_Result]], never "now". File hash and revision |
| 3. Identity | `entities`, `brands`, `perfumes`, `entity_source_links` | Only from an accepted U02 decision. New UUID, never the source key |
| 4. Observation | `source_observations` | The exact source value and its status. An empty source field is not written until DATA-04 is answered |
| 5. Selection | `canonical_selections` | Human reviewer's decision, real time, reason |
| 6. Stored value | `brands.name`, `perfumes.name`, … | Must equal the selected observation |
| 7. Audit | `audit_events` | Written by the database |

**Must fail:** invented or future time; missing right; value different from the observation; one claim used for another field; two perfumes merged by name; half a note list; the same decision twice. **Undo:** a new selection. Old evidence is never changed.

**Must not be reused:** `database/scento_etl.py`. It writes the import time as retrieval, rights and review time.

## 3. U05: read-only repository

**U05-1, contract:** which rows the application role may read, and what happens to `explicit_none`. **U05-2:** a new migration for read rules only, plus one Python module.

```python
class CatalogueRepository(Protocol):
    def list_page(self, session: ReadSession, query: str, size: int, cursor: Cursor | None) -> CataloguePage: ...
    def get_profile(self, session: ReadSession, profile_id: UUID, fields: frozenset[FieldPath]) -> Profile | None: ...
```

- No method writes. No method accepts SQL, a table name or a database user.
- `None` means "not available". The reason is logged inside, never returned.
- Permission is checked before searching, counting and paging.
- A field without an accepted and permitted value comes back as `unknown` or `unavailable`, with no value.

**Must pass:** the role reads zero rows without U05; an expired right hides the value at once; a hidden and a missing record look the same; 0, 1, 20 and 21 records; a cursor from another session is refused.

## 4. U06: application service

One read-only service with two operations, exactly as READ-1 describes them.

| Operation | Input | Answers |
|---|---|---|
| `catalogue` | search text up to 128 characters, page size up to 20, cursor | `ok`, also with an empty list; `authentication_required`; `invalid_request`; `temporarily_unavailable` |
| `profile` | record ID, list of fields | `ok`; `unavailable`; the same errors |

- Uses the U03 login and session; adds no second way in.
- Checks rights and session again directly before sending.
- Limits: 64 KiB for a page, 128 KiB for a record, 512 bytes for an error.
- **Shared test cases:** recorded answers that both the Python service and the validator in `web/src/read` must accept or refuse in the same way.

## 5. U07: live pages

| Task | Content | Files |
|---|---|---|
| **U07-1** data source | A server-only live adapter behind the existing `ReadAdapter`; the mock is absent from a live build | `server/reader.ts`, new `live/adapter.ts`, build check |
| **U07-2** sign-in and session | Sign in, sign out, ended session, final check before sending (UP-G1) | Separate; security review required |
| **U07-3** texts | Live wording in English and Thai, approved by the Owner | `i18n/` |
| **U07-4** Home, Notes, About | Section 6 | `views/`, `components/` |
| **U07-6** spoken name of a list card (WEB-01) | Deferred here by the Owner on 2026-12-23. See below | `catalogue-entry`, `image-placeholder` |
| **U07-5** 404 and errors | After the 404 amendment; status 503 when the catalogue is unavailable | `app/`, `proxy.ts` |

### WEB-01, taken over from V1.2

**Finding, LOW, open:** on a list card a screen reader probably hears "Image not available" before the perfume name, because the picture text is part of the link. V1.2 stays as it is. U07 is done only when:

1. the perfume name comes first in the spoken name of the link, in English and Thai;
2. the visible picture text stays;
3. the code comment that says "the title names the link" is true;
4. a test checks the spoken name and the keyboard order;
5. somebody has listened to one list page with a screen reader.

### What can be reused

| Part | Reuse | Change needed |
|---|---|---|
| `read/contract.ts`, `read/validate.ts`, `read/reader.ts` | As they are | None. Rules for live provenance already exist |
| `views/explore.tsx`, `catalogue-entry`, `catalogue-form`, `server/catalogue-state.ts` | Yes | Filters and name order disappear by themselves, because READ-1 does not offer them |
| `views/detail.tsx` | Mostly | Remove `ExtrasBlock` and `MockMarker`; show publisher, licence and credit from the answer |
| `server/search-form.ts`, `app/catalogue-search` | Yes | Accept the configured host, not only this computer |
| `server/page-handles.ts` | Yes | Tie to the session; clear on sign-out |
| `image-placeholder`, header, footer, menu, dialogs | Yes | Texts only |

### Empty and incomplete states

| Situation | Page | Status |
|---|---|---|
| Nothing approved yet | "No perfume has been approved for display yet." Proposed text | 200 |
| Search finds nothing | "No records fit this search" (exists) | 200 |
| Service cannot be reached | "Unavailable" (exists), never the empty text | 503 (today 200) |
| Value not in the source | "Not recorded" (exists) | |
| Value not accepted or not permitted | "Unavailable" (exists), without a reason | |
| Note list | Always "may be incomplete" (exists) | |

## 6. Home, Notes and About

These three pages take their content straight from `server/catalogue.ts`, which loads the mock files.

| Page | Mock content today | Proposed first live version |
|---|---|---|
| **Home** | Featured records, family list with counts, three-layer display, articles | Opening section, link to the catalogue and the layer explanation stay. **Featured records, families and articles are left out.** READ-1 has no "featured", no families and no articles |
| **Notes** | Index of nine invented notes with filter and links | One honest sentence that the index is not available yet. READ-1 has no list of notes |
| **About** | Purpose, "what this mock shows", scope, articles, credits | Purpose, scope and credits rewritten. Articles and the mock section left out. **The source credit for the data belongs here too** |

**Imports to remove**

| File | Depends on |
|---|---|
| `views/home.tsx`, `views/about.tsx`, `views/notes.tsx` | `server/catalogue.ts` |
| `components/perfume-entry.tsx`, `components/notes-index.tsx` | Types from `fixtures/view-model.ts` |
| `components/notes-index.tsx`, `components/query-input.tsx` | `catalogue/search.ts`. `query-input` only needs one small function, which can move |
| `components/notes-index.tsx` | Keep for a later notes list; leave out of the live build |
| `proxy.ts` | Reference list from `mock/refs.ts` |

**New finding, texts:** 48 of the 367 text strings in `i18n/` call the content a mock, a study or fictional in English, and 48 do so in Thai. They cover titles, menus, buttons, search, errors and the 404. A live build needs its own approved wording for them. This can be prepared and approved early, because it needs no data.

This is option A of decision D-LIVE-1.

## 7. Acceptance for the whole chain

1. A live build contains no mock record, name, reference or text. Checked on the finished output.
2. With no accepted fact, all pages work and say so.
3. With one accepted fact, the page shows it with source, licence and credit, in both languages.
4. When its right is withdrawn, it disappears on the next request.
5. Independent functional and security reviews of each unit.
