---
id: DPT-PLAN-015-U04-U07-PROPOSALS
project: DoomParfum By TK
type: task_proposals
status: proposed
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, planning, real-data, database, frontend]
source_of_truth: "../../README.md"
---

# Task proposals U04 to U07: from accepted facts to the live catalogue

Concrete proposals for the four units between the first accepted claim and the first live page. **No unit is authorized, no task ID is assigned, no code was written.** Each unit needs its own merged plan. It builds on [[DPT-PLAN-015_Live_Catalogue_Preparation]] (field mapping, states, response shapes) and changes no contract. Code facts are from V1.2 at `1f54af8`. **Section 15 compares sections 2, 3, 4 and 9 with the database and corrects them (DB-1 to DB-10).**

## 1. Order, start conditions and next step

| Unit | Delivers | Code may start when | Next step, and when |
|---|---|---|---|
| **U04** | Reviewed facts in the database | U01, U02 and U03 are accepted, permission to store **and to show** is given for name and brand (DB-1), and its plan is merged. For name and brand, MC-1 separates building from use | **The plan for name and brand is in force: DPT-PLAN-018 r3,** merged on 2026-12-25 ([#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60)), with MC-1. It replaces section 2 for these fields and gives U05 a rule for what may be shown |
| **U05** | Read-only access to accepted facts | U03 and **all of U04, notes included,** are accepted, and its plan is merged. For name and brand alone U04-NB is enough (MC-2, in force since 2026-12-25) | **The plan for name and brand is in force as planning: DPT-PLAN-019 r4,** since the merge of #61 on 2026-12-25: [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] |
| **U06** | Service that answers READ-1 | U05 is accepted | The shared test cases are on `main` since 2026-12-24 (IMP-READ-01, [#58](https://github.com/kraveerachat/DoomParfum-By-TK/pull/58)). For name and brand there is a plan: [[DPT-PLAN-020_Read_Service_Name_and_Brand]], r4, in force since the merge of #63 on 2026-12-26. The service waits |
| **U07** | Live pages | For real data: U06 is accepted; H-1, H-2 and UP-G1 are settled; permission to show is given. For U07-A: sections 11 and 14 | The plan for the parts without real data, `DPT-PLAN-016`, is merged (#55, 2026-12-24) and is built as IMP-WEB-05 (Draft #56, not accepted yet). The parts with real data wait |

**Nothing with real data may be built today.** Already settled for U07: D-LIVE-1 is approved as a direction, and the 44 live texts are approved (2026-12-23). The merged map lets U05 start only after U04 is accepted, and DPT-PLAN-018, section 8, says that U04 is finished only with the notes. An empty catalogue can still be the first thing a visitor sees: U04 may be accepted with synthetic test rows, before a real claim passes.

## 2. U04: store reviewed facts

**For name and brand, `DPT-PLAN-018_Storage_Contract_Name_and_Brand.md` counts** (on `main` since 2026-12-25). It answers the six questions below, except one: whether a stored value is erased after its permission has ended. This section stays as the origin, and for the notes.

**U04-1, contract.** Six questions with the author's proposals, for the planning PR:

| Question | Proposal |
|---|---|
| Who may write? | One database role of its own, used only by a command that a person starts. Never the website or the read service. **The U03 design leaves no place for this role yet: DB-2** |
| What goes in? | One file for each record with three parts: accepted claims (U01), the identity decision (U02), the permission to store. If one part is missing, nothing is written |
| How is the edition stored? | Only a wording of the house goes into `edition_label`. `NOT STATED` stays in the decision record; the field is empty |
| Which time is written? | The retrieval time of the exact file, from the two retrieval results. Check and review times come from the people who did them |
| What if an identity is reopened? | First it stops being shown (how: DB-6), then the new decision is added. Nothing is deleted |
| What if the same file comes twice? | Refused, with no change |

**U04-2, one write path.** Input: one reviewed decision. Output: all rows, or none.

| Step in one transaction | Table | Rule |
|---|---|---|
| 1. Source and rights | `sources`, `rights_assessments` | Each of the seven uses stated on its own. `checked_at` is the time of the real check |
| 2. Captured record | `source_records` | `retrieved_at` from [[DPT-PLAN-015_Retrieval_R1_Result]] (house, materials) and [[DPT-PLAN-015_Retrieval_R_CSV_Result]] (perfumes), never "now". File hash and revision |
| 3. Identity | `entities`, `brands`, `perfumes`, `entity_source_links` | Only from an accepted U02 decision. New UUID, never the source key. The short name (`slug`) that the tables require: DB-10 |
| 4. Observation | `source_observations` | The exact source value and its status; for the link to the brand see DB-3. An empty source field is not written until DATA-04 is answered |
| 5. Selection | `canonical_selections` | Human reviewer's decision, real time, reason. **Only possible with permission to show (DB-1)** |
| 6. Stored value | `brands.name`, `perfumes.name`, … | Must equal the selected observation |
| 7. Audit | `audit_events` | Written by the database for selections and conflicts only; the rest by the command (DB-7) |

**Must fail:** invented or future time; missing right; value different from the observation; one claim used for another field; two perfumes merged by name; half a note list; the same decision twice. **Undo:** a new selection. Old evidence is never changed.

**Must not be reused:** `database/scento_etl.py`. It writes the import time as retrieval, rights and review time.

## 3. U05: read-only repository

**For name and brand,** `DPT-PLAN-019_Read_Contract_Name_and_Brand.md` (on `main` since the merge of [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) on 2026-12-25) **replaces this section.** It differs in three points: the two functions get a checked connection and no session or list of fields; a lost permission of the brand hides the perfume; no reason for `None` is known or logged. This section stays as the origin, and for the other fields.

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

**Must pass:** the role reads zero rows without U05; an expired right hides the value at once, and only this value (DB-5); a record that is not approved is never returned (DB-6); a hidden and a missing record look the same; 0, 1, 20 and 21 records; a cursor from another session is refused.

## 4. U06: application service

One read-only service with two operations, exactly as READ-1 describes them.

**For name and brand the text to use is [[DPT-PLAN-020_Read_Service_Name_and_Brand]].** It is on `main`. Where it differs from this sketch, it counts.

| Operation | Input | Answers |
|---|---|---|
| `catalogue` | search text up to 128 characters, page size up to 20, cursor | `ok`, also with an empty list; `authentication_required`; `invalid_request`; `temporarily_unavailable` |
| `profile` | record ID, list of fields | `ok`; `unavailable`; the same errors |

- Uses the U03 login and session; adds no second way in.
- Checks rights and session again directly before sending.
- Limits: 64 KiB for a page, 128 KiB for a record, 512 bytes for an error.
- "The same errors" means the eight codes of READ-1 with their fixed sentences.
- **Shared test cases:** recorded answers that both the Python service and the validator in `web/src/read` must judge as listed in DPT-PLAN-017.

## 5. U07: live pages

| Task | Content | Files |
|---|---|---|
| **U07-1** data source | A server-only live adapter behind the existing `ReadAdapter`; the mock is absent from a live build | `server/reader.ts`, new `live/adapter.ts`, build check |
| **U07-2** sign-in and session | Sign in, sign out, ended session, final check before sending (UP-G1) | Separate; security review required |
| **U07-3** texts | The 44 approved texts in English and Thai ([[DPT-PLAN-015_Live_Text_Owner_Table]]). None says that an edition is not stated; if a page needs that, it is a new text for the Owner | `i18n/` |
| **U07-4** Home, Notes, About | Section 6 | `views/`, `components/` |
| **U07-7** missing tests from V1.2 | Language switch with filters and order, without JavaScript; message for a wrong filter in Thai. V1.2 was checked once for both, outside its test suite | `e2e/` |
| **U07-6** spoken name of a list card (WEB-01) | Deferred here by the Owner on 2026-12-23. See below | `catalogue-entry`, `image-placeholder` |
| **U07-5** 404 and errors | L1 = option R is chosen for planning (2026-12-23). After the merge of the 404 amendment (#51) and the review of H-1 and H-2, with its twelve criteria AC-404-1 to 12; status 503 when the catalogue is unavailable | `app/`, `proxy.ts` |

**Carried forward from the read service:** what the pages must show for each answer and each refusal, for the confirmation, for the encrypted hop and for UP-G1 stands in section 13.1 of [[DPT-PLAN-020_Read_Service_Name_and_Brand]], T20-W1 to T20-W11. Required, not tested. The plan of U07-B takes over every line; U06 does not wait for them. DPT-PLAN-021 (accepted, in force with the merge of #64) adds one duty: a notice that a licence demands is shown on each page with the value, or the value is not shown.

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
| `read/validate.ts` | As it is | None. Rules for live provenance already exist |
| `read/contract.ts`, `read/reader.ts` | Mostly | **Corrected on 2026-12-26; this page said "None".** The reader answers a malformed ID itself, but every ID must go to the service (SUS-1, LR-05). The adapter has no place for the session secret, the number of the request, the publication handle, a cancelled request and a time limit. Found by the frontend work (FB-05, FB-07); [[DPT-PLAN-020_Read_Service_Name_and_Brand]], section 11.2 |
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
| Service cannot be reached | "The catalogue is temporarily unavailable" (exists), never the empty text | 503 (today 200) |
| Value not in the source | "Not recorded" (exists) | |
| Value not accepted or not permitted | "Not available" (exists), without a reason | |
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

**Texts:** 53 of the 180 website texts call the content a mock, a study or invented. (An earlier count, 48 of 367 strings, was too low.) They cover titles, menus, buttons, search, errors and the 404. A live build needs its own wording for them. The Owner approved it on 2026-12-23 (TXT-1).

This is option A of decision D-LIVE-1, approved by the Owner as a direction.

## 7. Acceptance for the whole chain

1. A live build contains no mock record, name, reference or text. Checked on the finished output.
2. With no accepted fact, all pages work and say so.
3. With one accepted fact, the page shows it with source, licence and credit, in both languages.
4. When its right is withdrawn, it disappears on the next request.
5. Independent functional and security reviews of each unit.

## 8. Where each topic is planned

| Topic | Unit | Section | Finished when |
|---|---|---|---|
| **Reviewed facts with their origin** | U04 | 2 | Each stored value leads back to one file, row, time, reviewer and decision |
| **Permission to store and to show** | U04, U05 | 9 | Without the right permission a field is not written, or not read |
| **Read-only catalogue** | U05, U06 | 3, 4 | No function writes; both sides pass the same test cases |
| **Real data instead of mock data** | U07-1, U07-4 | 5, 6 | The finished live build contains no mock record, name or text |
| **Approved texts in English and Thai** | U07-3 | 5, 10 | Every text shown is an approved one |
| **Unknown, unavailable and empty** | U05, U06, U07 | 5, 10 | Each case has its own state, text and test |

## 9. Two permissions for each field: to store and to show

**Storing and showing are separate decisions of the Owner.** Neither follows from the other, from the licence text or from an accepted claim. Today both are NOT GRANTED for every field. **They are separate, but for name and brand both are needed before U04, because the database accepts no selection without permission to show (DB-1).**

| Field of the first record | Claims | To store | To show | First version |
|---|---|---|---|---|
| Perfume name | 002 | Needed | Needed | Shown. Without it there is no record |
| Brand name | 028; 004 must agree | Needed | Needed | Shown |
| Source keys | 001, 003, 027 | Needed, to link the source | Not asked | Never shown |
| Credit and licence line (LT-23) | From the source record | Needed | **Required** with every record | Shown |
| Concentration | 006 | Optional | Optional | "Not available" until its meaning is accepted. It can be stored without being shown (DB-1) |
| Notes | 009 to 012 | Later | Later | "Not available". Needs the contract for notes |
| Year | 005 (UNKNOWN) | Nothing to store | Whether the page may say "Not recorded" (DATA-04) | "Not recorded" or "Not available" |
| Link to the source page | 013 | Optional | Optional | Left out |

**How it is recorded.** The table `rights_assessments` already has one answer for each of seven uses: research, automation, cache, storage, display, redistribution, AI. For the first record the proposal is: `storage` and `display` as the Owner decides, everything else stays not allowed.

1. An "allowed" needs evidence, the name of the person who checked, and the real time of the check. The database refuses an "allowed" without evidence.
2. One row covers one stated `scope`. The scope names the fields; "the whole dataset" is not a scope.
3. **Keeping the source's own value next to ours is also storage.** The permission must cover both, or U04 writes neither.
4. An expired or withdrawn permission hides the field at the next request. The stored row stays, marked, until the Owner decides about deletion. *Open question for U04-1.* A permission can be withdrawn but never extended or exchanged; see DB-4.
5. Permission for text never covers images, and permission for one house never covers another one.

## 10. From state to approved text

| State | When | Text | Status |
|---|---|---|---|
| Value available | Accepted, permitted, current | The value, with its source | 200 |
| **Unknown** | The source has no value, and saying so is permitted | "Not recorded" (approved with V1.2; explained in LT-14) | 200 |
| **Unavailable** | Not accepted, not permitted, or in conflict | "Not available" (approved with V1.2; LT-14). The page never says why | 200 |
| Incomplete list | Always for notes | "This list may be incomplete" (approved with V1.2) | 200 |
| **Empty catalogue** | The service answers, and nothing is released yet | LT-41, LT-42, link LT-38 | 200 |
| Nothing found | The service answers; the search has no match | Existing heading, LT-40 | 200 |
| Record cannot be shown | Any reason, always the same answer | LT-33, LT-34 | 307, then 404, **if** the 404 amendment is in force |
| Service failed | No valid answer | "The catalogue is temporarily unavailable" (approved with V1.2) | 503 |
| Page failed | An error while the page is built | LT-32 | Settled in U07-5 |

**Two texts that must not be mixed up:** "Not available" belongs to one value of a record. "The catalogue is temporarily unavailable" belongs to the whole list. Earlier planning pages wrote "Unavailable" for both; the code of V1.2 is right.

**Three mistakes that a test must catch:** an empty list shown when the service has failed; "Not recorded" shown for a value that is only not permitted; a reason given for a hidden record.

**No text exists yet** for sign-in (U07-2) and for "no edition stated". Both need an answer of the Owner before they are built.

## 11. What can be planned now, and what is blocked

State on 2026-12-24, after the merge of #48, #51, #54 and #55. **Planning means documents. It gives no permission to build.**

| Task | Plan now | Build | Blocked by |
|---|---|---|---|
| **U04-1** contract for storing | **Name and brand: done,** DPT-PLAN-018 r3, merged on 2026-12-25. Notes: waits for U02-MN (DPT-PLAN-022, not reviewed) | No | U01, U02, U03; permission to store; DATA-01 to DATA-05 |
| **U04-2** one write path | Test cases from section 2 | No | U04-1 merged and all of the above |
| **U05** read-only repository | **Name and brand: written,** DPT-PLAN-019 r4, in force as planning. The rest: section 3 | No | U03, U04. For name and brand alone U04-NB (MC-2, in force) |
| **U06** application service | **Done:** plan and shared test cases (DPT-PLAN-017, IMP-READ-01), merged on 2026-12-24. **Name and brand: DPT-PLAN-020 r4, merged on 2026-12-26** | The service not | U05 for the service |
| **U07-A** live pages, tested with invented answers | Done: `DPT-PLAN-016`, merged with #55 on 2026-12-24 | Built as IMP-WEB-05, in its own workstream; acceptance pending | Nothing |
| **U07-B** sign-in, session, 404, connection to U06 | Only the list of open points | No | U03, U06, L1 in force, H-1, H-2, UP-G1, permission to show |

**U03 stays a condition for every private read or write.** Nothing in U07-A shows, stores or fetches a real value.

## 12. The three connections between the units

| From, to | What crosses it | Who checks | Already there |
|---|---|---|---|
| **Database to U05** | Only selected values with current permission | Database role and rules of U05 | Tables; no rule for this role |
| **U05 to U06** | `list_page`, `get_profile` (section 3). A field is a value, `unknown` or `unavailable` | U06, once more directly before sending | Design only |
| **U06 to the website** | One text answer in the form `post30.read.response.v1`, or a safe error | The website's own validator | **Yes, in V1.2:** `ReadAdapter` with `catalogue` and `profile`, `createReader`, limits and validator |

**From mock to live, one place.** V1.2 chooses its data source in `server/reader.ts`. In mode `live` it uses a closed reader today, which answers "temporarily unavailable". U07-B replaces only this one. The pages do not change with the data source.

**Shared test cases for U06 and the website.** **Replaced by DPT-PLAN-017 r3 and IMP-READ-01** (70 answers, 12 behaviour cases; on `main`). This first list is kept as history:

| No. | Answer | Both sides |
|---|---|---|
| 1 | Empty list | Accept |
| 2 | One record with name and brand; all else `unavailable` | Accept |
| 3 | One record with an `unknown` year and an `incomplete` note list | Accept |
| 4 | 20 records and a next page | Accept |
| 5 | 21 records; more than 64 KiB; unknown extra field; wrong version | Refuse |
| 6 | A value without its origin record, or with one that lacks publisher, review date or permission date | Refuse |
| 7 | A record marked as invented, in live mode | Refuse |
| 8 | Hidden and missing record | The same answer, byte for byte, except the request number |

**One gap to know:** the website's validator accepts an origin record with an empty licence, credit or link, because READ-1 allows it. It cannot know whether that is permitted. So **U06 must check, before sending, that a required credit is present**; this is a test of U06, not of the website.

## 13. Images until U08 and U09

- Every record shows the placeholder of V1.2: the first letter on paper and "Image not available". The read contract allows nothing else today (`image: placeholder`).
- **No picture from the dataset, a shop or the maker is loaded, linked or copied,** also not as a link in a source line.
- The placeholder says nothing about the bottle. The visible text stays; its order in the spoken link is WEB-01 (U07-6).
- When U09 exists, the picture replaces the placeholder for that record only. If its permission ends, the placeholder returns.

## 14. Draft: first web plan after the merge of #51 (U07-A)

**Replaced on 2026-12-23 by the complete plan `DPT-PLAN-016_Pages_Without_Mock_Data_Plan.md`** (merged with #55 on 2026-12-24). If the two differ, that plan counts. It corrects this draft in three points: the live build stays closed and a third build is added; the experimental 404 function is allowed only for the local preview and under conditions (Owner, 2026-12-23); the mock texts must be left out of the build itself. The draft below is kept as history.

| Item | Proposal |
|---|---|
| **Goal** | The five pages work in a build without mock data, in English and Thai, and say honestly that nothing is released yet |
| **Data** | None real. Tests use the invented answers of section 12 through a test source that is not part of the finished build |
| **Included** | U07-1 the source switch and a check that the live build has no mock content; U07-3 the 44 approved texts; U07-4 Home, Notes and About without mock data (section 6); U07-6 WEB-01; U07-7 the two missing tests |
| **Not included** | Sign-in, sessions, a connection to any service, the 404 for records (U07-5), images, publication outside this computer |
| **Files** | `server/reader.ts`, `server/catalogue.ts`, `views/home`, `about`, `notes`, `components/perfume-entry`, `notes-index`, `query-input`, `catalogue-entry`, `image-placeholder`, `i18n/`, `proxy.ts`, tests |
| **Mock V1.2** | Stays buildable and unchanged for visitors; its tests keep passing. WEB-01 may change the spoken order in both builds: *the Owner confirms this in the plan* |
| **Finished when** | 1. A search in the finished live build finds no mock name, record or text. 2. Every page answers in both languages with approved texts only. 3. Empty, unknown, unavailable, incomplete and failed each have a test. 4. A failed source never shows the empty text. 5. The five conditions of WEB-01 are met. 6. Phone and desktop, keyboard, and an accessibility check in Chrome and Edge |
| **Review** | Functional review by somebody who did not write it; no security approval follows from it |
| **Open for the Owner** | Texts for sign-in later (U07-2); the wording if a page has to say that no edition is stated |

**Why this is useful early:** it removes the mock content and settles all honest states before the first real record. It does not make that record arrive sooner; U01 to U03 decide that.

## 15. Compared with the database and READ-1

**Author's check, 2026-12-24.** Read: migrations 001 to 008, the principal contract [[Post_PR30_U03_Application_Principal_Contract_r7]], READ-1. Tried: 28 cases with invented rows in a new, empty PostgreSQL 16 without network, which was removed afterwards. No existing database was opened. **This is no acceptance evidence, and the proposals below decide nothing;** they are input for U04-1 and U05-1. The cases are listed in [[2026-12-24_DPT-PLAN-015_S27_Report]].

### What the proposals did not say

| No. | Found | Proposal |
|---|---|---|
| **DB-1** | A value can be **selected** only with permission to store **and** to show. With permission to store alone, only the source observation can be written | The Owner decides both for perfume name, link to the brand and brand name **before U04**, not before U07. "Store, do not show" is an observation without a selection; the catalogue column stays empty |
| **DB-2** | U03 gives the private area to the application's login, which may only read. A second login cannot write there. And only a curator may enter **another person** as reviewer | Three ways, below. To be settled in U04-1 |
| **DB-3** | The link from perfume to brand is our own UUID. The source key in that place is refused | The value is our UUID. `claim_locator` points to the source field `house_id`, and `transform_version` names the rule. The source key stays in the house's source record |
| **DB-4** | A permission can only be withdrawn. Its end date cannot be moved, a source record cannot get another permission, and the same file row cannot be entered again under the same key | Decide the key **before the first write**, because it can never be changed: source key plus permission number, for example `<key>#p1`. An end date only if the permission really has one. A renewal means new record, observations and selections |
| **DB-5** | The existing function `entity_visible` hides the **whole** record as soon as one selected value loses its permission. READ-1 hides only the field | U05 does not use this function. Name lost: the record is left out. Brand or another field lost: this field is `unavailable`. *Replaced for the brand on 2026-12-25:* DPT-PLAN-018, section 6, hides the whole perfume, and counts |
| **DB-6** | In a private area the same function also shows drafts and archived records. A name cannot be withdrawn by selecting an empty value | A record stops being shown when its `review_status` is no longer `approved`. U05 returns only approved perfumes that are not archived, and a brand only under the same rule |
| **DB-7** | The database writes an audit entry for selections and conflicts, but none when a record is approved or hidden | The U04 command writes that entry in the same transaction. Number and SHA-256 of the identity decision go into the reason of the selection, because no column exists for them |
| **DB-8** | The database accepts a retrieval time in the future, and a permission to show without licence or credit | The U04 command refuses both. U06 checks the credit again before sending; without it the field is `unavailable`, as READ-1 says |
| **DB-9** | READ-1 allows one origin record for each field, but a brand rests on two facts, and a note list on many | One origin record only if publisher, licence and credit are the same for all of them, with the **oldest** review and permission dates and the link of the shown name. Otherwise `unavailable`. *For a brand, DPT-PLAN-019 r4, section 2, is stricter: also the same source and source address, and no further condition in either permission. Tried by the author on 2026-12-25, not for note lists* |
| **DB-10** | Brand and perfume need a unique short name (`slug`) that no claim contains | The record's own UUID. Never a source key, and no name that could look like an accepted fact |

### DB-2: who writes

| Way | Effect | Tried |
|---|---|---|
| **A. A write rule of its own for the U04 role, limited to this one area** (recommended) | A new migration with U04. U03 stays as it is | A complete record up to `approved` was written, with a person as reviewer |
| B. A shared area: the writer owns it, the application's user is a reader | Changes the U03 contract, which plans a private area | Works: the application's user reads and cannot write |
| C. Write as database administrator | No separation, all row rules are bypassed | Not recommended |

Way A gives the role membership in `dpt_curator`, which today may also change public data. **U04-1 must limit that, and this part of its plan needs a security review.** *Update 2026-12-25:* DPT-PLAN-018, section 7, proposes a membership without inherited rights and without switching, and three fixed functions as the only way in. Tried; not reviewed.

### Tests that U04 to U06 must add

| Unit | Must be shown |
|---|---|
| **U04** | A value with permission to store only ends without selection and without a catalogue value. The writer cannot write into another area; the reading login cannot write at all. A second permission for the same file row works. Approving and hiding leave an audit entry. A future time and a missing licence or credit are refused |
| **U05** | Draft, archived and reopened records are never returned. Lost permission for the name or the brand hides the perfume; for another field, only this field is `unavailable`. One origin record for a brand from two facts |
| **U06** | A required credit that is missing makes the field `unavailable`. All cases of `web/tests/read-1-cases` (IMP-READ-01), and the behaviour cases that its README leaves to U06 |

### Effect on the order

U01, U02, U03, U04, U05, U06, U07-B stays the order. **One thing moves forward:** permission to show name and brand is needed before U04. Nothing here lets a unit start earlier.
