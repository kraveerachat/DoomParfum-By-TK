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

## 1. Order, start conditions and next step

| Unit | Delivers | Code may start when | Next step, and when |
|---|---|---|---|
| **U04** | Reviewed facts in the database | U01, U02 and U03 are accepted, permission to store is given, and its plan is merged | Planning PR "U04-1", **as soon as the U02 policy is accepted.** Its questions and proposed answers are in section 2 |
| **U05** | Read-only access to accepted facts | U03 and U04 are accepted, and its plan is merged | Planning PR "U05-1", beside the building of U04 |
| **U06** | Service that answers READ-1 | U05 is accepted | Shared test cases first, beside U05 |
| **U07** | Live pages | U06 is accepted; #48 and #51 are merged and L1 answered; H-1, H-2 and UP-G1 are settled; permission to show is given | Planning PR "U07", **after the merge of #48 and #51.** The parts without data are U07-1, U07-3, U07-4, U07-6 and U07-7 |

**Nothing may be built today.** Already settled for U07: D-LIVE-1 is approved as a direction, and the 44 live texts are approved (2026-12-23). The merged map lets U05 start only after U04 is accepted. An empty catalogue can still be the first thing a visitor sees: U04 may be accepted with synthetic test rows, before a real claim passes.

## 2. U04: store reviewed facts

**U04-1, contract.** Six questions with the author's proposals, for the planning PR:

| Question | Proposal |
|---|---|
| Who may write? | One database role of its own, used only by a command that a person starts. Never the website or the read service. To be compared with the accepted U03 design |
| What goes in? | One file for each record with three parts: accepted claims (U01), the identity decision (U02), the permission to store. If one part is missing, nothing is written |
| How is the edition stored? | Only a wording of the house goes into `edition_label`. `NOT STATED` stays in the decision record; the field is empty |
| Which time is written? | The retrieval time of the exact file, from the two retrieval results. Check and review times come from the people who did them |
| What if an identity is reopened? | First it stops being shown, then the new decision is added. Nothing is deleted |
| What if the same file comes twice? | Refused, with no change |

**U04-2, one write path.** Input: one reviewed decision. Output: all rows, or none.

| Step in one transaction | Table | Rule |
|---|---|---|
| 1. Source and rights | `sources`, `rights_assessments` | Each of the seven uses stated on its own. `checked_at` is the time of the real check |
| 2. Captured record | `source_records` | `retrieved_at` from [[DPT-PLAN-015_Retrieval_R1_Result]] (house, materials) and [[DPT-PLAN-015_Retrieval_R_CSV_Result]] (perfumes), never "now". File hash and revision |
| 3. Identity | `entities`, `brands`, `perfumes`, `entity_source_links` | Only from an accepted U02 decision. New UUID, never the source key |
| 4. Observation | `source_observations` | The exact source value and its status. An empty source field is not written until DATA-04 is answered |
| 5. Selection | `canonical_selections` | Human reviewer's decision, real time, reason |
| 6. Stored value | `brands.name`, `perfumes.name`, … | Must equal the selected observation |
| 7. Audit | `audit_events` | Written by the database |

**Must fail:** invented or future time; missing right; value different from the observation; one claim used for another field; two perfumes merged by name; half a note list; the same decision twice. **Undo:** a new selection. Old evidence is never changed.

**Must not be reused:** `database/scento_etl.py`. It writes the import time as retrieval, rights and review time.

## 3. U05: read-only repository

**U05-1, contract:** which rows the application role may read, and what happens to `explicit_none` (proposed: shown as "unavailable", because READ-1 does not define it) and to a reopened record (proposed: not readable at once). **U05-2:** a new migration for read rules only, plus one Python module.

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
| **U07-3** texts | The 44 approved texts in English and Thai ([[DPT-PLAN-015_Live_Text_Owner_Table]]). None says that an edition is not stated; if a page needs that, it is a new text for the Owner | `i18n/` |
| **U07-4** Home, Notes, About | Section 6 | `views/`, `components/` |
| **U07-7** missing tests from V1.2 | Language switch with filters and order, without JavaScript; message for a wrong filter in Thai. V1.2 was checked once for both, outside its test suite | `e2e/` |
| **U07-6** spoken name of a list card (WEB-01) | Deferred here by the Owner on 2026-12-23. See below | `catalogue-entry`, `image-placeholder` |
| **U07-5** 404 and errors | After L1 and the merge of the 404 amendment (#51), with its twelve criteria AC-404-1 to 12; status 503 when the catalogue is unavailable | `app/`, `proxy.ts` |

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
| Nothing approved yet | "No fragrance is ready to be shown yet" and its explanation. Approved texts LT-41 and LT-42 | 200 |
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

**New finding, texts:** 48 of the 367 text strings in `i18n/` call the content a mock, a study or fictional in English, and 48 do so in Thai. They cover titles, menus, buttons, search, errors and the 404. A live build needs its own wording for them. The Owner approved it on 2026-12-23 (TXT-1).

This is option A of decision D-LIVE-1, approved by the Owner as a direction.

## 7. Acceptance for the whole chain

1. A live build contains no mock record, name, reference or text. Checked on the finished output.
2. With no accepted fact, all pages work and say so.
3. With one accepted fact, the page shows it with source, licence and credit, in both languages.
4. When its right is withdrawn, it disappears on the next request.
5. Independent functional and security reviews of each unit.
