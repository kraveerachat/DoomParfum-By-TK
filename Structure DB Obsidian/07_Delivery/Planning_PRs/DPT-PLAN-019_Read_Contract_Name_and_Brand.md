---
id: DPT-PLAN-019-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-25
revision: r2
tags: [doomparfum, planning, database, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Read contract for the name and the brand of a perfume (U05, first part)

**Planning only, revision 2.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-019_U05_Read_Contract]]. Nothing here is in force before the Owner merges it. The merge allows no real perfume to be stored or shown.

## 1. Goal

**The website's service can read exactly the perfumes that may be shown at this moment, and nothing else, not even by mistake.** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] says how a checked name and brand get into the database and gives a rule for showing them (its section 6). Nobody has yet said how that rule is enforced. This plan does.

| Included | Not included |
|---|---|
| Three reads: a page of the list, one perfume, and "may this answer still be sent?" | The service that answers the website (U06), the pages (U07) |
| Perfume name, brand, and the origin of both | Concentration, year, notes, images: always "not available" here |
| The rights of the database user of the service, for reading only | Sign-in and connection (U03), writing (U04) |
| A proposed change of the dependency map, **MC-2** (section 9) | Any permission, claim or identity decision |

The first part of U05 is called **U05-NB,** as U04-NB in DPT-PLAN-018. **Why now:** without MC-2 the first perfume with name and brand has to wait for the notes, and no contract for notes exists (section 9).

## 2. Which perfumes are visible

**The rule of DPT-PLAN-018, section 6, is taken over word for word and not widened.** A perfume is visible only if all of this is true at the moment of the request:

1. The perfume and its brand are `approved`.
2. Name, link and brand name are selected, and each comes from the newest evidence row of its record.
3. The permission of each allows storing and showing, is not withdrawn and has not ended.
4. The brand's identity decision is still the one with which the perfume was decided.
5. Neither record has an open conflict.

**Four additions make it narrower:**

| No. | Addition | Why |
|---|---|---|
| A1 | The stored name, brand name and link are equal to the selected values | The page shows the reviewed value, not a column that somebody changed later |
| A2 | The perfume name and its complete origin can be shown: publisher, licence name and address, credit, source address, all present, within the limits of READ-1, without control characters, addresses with `https://` | READ-1: "All required license notices must fit and be authorized, otherwise field unavailable". Without a usable name there is no record in the list |
| A3 | The record lies in the one area that DPT-PLAN-018 fixes, **and** this area belongs to the user of the login that asks | Two independent answers to "whose data is this" |
| A4 | The same rule holds for the list, the search and the single perfume | READ-1 would allow a single perfume without a name. This plan does not use that |

**If one point fails, the perfume does not exist for the service.** It is not counted, not searched, and leaves no gap in a page. Missing and hidden give the same answer, by the same statement.

### The brand as a field

A brand rests on two facts: the brand's own name, and the link from the perfume. READ-1 has room for one origin.

| Case | Answer |
|---|---|
| One of the points 1 to 5 fails for the brand | The whole perfume is hidden |
| All points hold, and publisher, licence, licence address and credit are the same for both facts | Brand with ID and name. Origin: the source address of the shown name, the **older** review date and the **older** permission date of the two |
| All points hold, but the two facts have different credits | The perfume is shown; the brand is `unavailable`, without ID and name, **and cannot be found by a search for it** |

**Two earlier notes are settled by this.** DB-5 of `DPT-PLAN-015_U04_U07_Task_Proposals.md` said: brand lost, then only this field is unavailable. The later, accepted rule of DPT-PLAN-018 hides the perfume, and counts. DB-9 is taken over as in the table.

### The other fields

Concentration, year and the four note lists are always `unavailable`, with no value and no origin, also if a column should hold something. `unknown` is never used: it would say that the source gives no value, and nobody has decided that yet (DATA-04).

## 3. Three reads

Each is **one statement.** So all its parts see the same moment.

| Read | Input | Result |
|---|---|---|
| `list_page` | Search text, page size 1 to 20, the last ID of the page before or nothing | Up to `size` perfumes in rising order of ID; whether at least one more visible perfume follows; the mark of section 4 |
| `get_profile` | One ID | The perfume, or nothing |
| `final_check` | The versions of the perfumes of one answer | Whether each of them is still visible and unchanged; their earliest end date |

**Search** (P17-1, decided by the Owner on 2026-12-25): the text is a part of a name or of a visible brand, without regard to large and small letters, Unicode forms made equal, spaces around it ignored. It is plain text; `%`, `_` and `.*` are ordinary characters. **Both sides are prepared by the same expression in the database,** so that the two cannot drift apart: `lower(normalize(text, NFKC) COLLATE "und-x-icu")`. Notes, keys and hidden values are never searched. The new migration stops if the database is not UTF-8 or lacks this sort order.

**The next page** is found with `size + 1`: the extra perfume is itself a visible one, and only its existence is reported.

## 4. "Has anything changed?"

READ-BUDGET-1 asks this twice. A page handle must end when the selection or a permission changes, and permissions must be checked once more directly before sending. **These are two different questions, so there are two answers.** Both rest on the **version** of a perfume: the IDs of the perfume, its brand, both evidence rows, the three selected values and their permissions. The database does not let anybody change these values and permissions afterwards; a permission can only be withdrawn, and then the perfume is hidden.

| | The mark | The final check |
|---|---|---|
| Question | May this page handle go on? | May this answer still be sent? |
| Covers | All visible perfumes of the area, as one SHA-256 | Only the perfumes of this answer, with the extra one of section 3 |
| Read | Together with each page, in the same statement | Afterwards, alone, on the **same connection** |

| Event | The mark | The final check |
|---|---|---|
| Nothing changed; a write was refused | The same | Passes |
| **Another** perfume was added, taken back, renewed, or its permission withdrawn | Different | Passes |
| A perfume **of the answer** was taken back, renewed, or its permission withdrawn | Different | Fails |
| A permission of a perfume of the answer reached its end date, and nobody wrote anything | Different | Fails |

- **Neither the versions nor the mark are ever sent to the website or logged.** The mark tells whether something happened, not what.
- **One mark for the whole area, on purpose.** A change of one perfume ends all open page handles; the visitor starts the list again. Writes are rare, and a finer rule would have more ways to be wrong.
- **Why the final check does not use the mark:** the accepted 100 ms count from the **end** of the check (U03 contract, E15), but what a statement saw is as old as its start. The check of one answer needs about 10 ms, the mark 50 to 130 ms (section 8).
- The accepted transaction mode, `READ COMMITTED`, lets the second statement see what others have written since the first.
- In the last 100 ms somebody can still withdraw a permission. READ-BUDGET-1 accepts that. An end date is known in advance: U06 gets it and treats it as a strict deadline.
- An answer without perfumes has nothing to check here. The checks of the session, by U03, stay.

## 5. Rights of the login

**Who reads:** the group role `dpt_catalogue_reader` of U03. Today it may do nothing except ask for its own user ID. U03's contract (section 7.3) leaves the reading rules to U05: narrow, in an own migration, never through membership in `dpt_runtime`.

**Chosen: one view that runs with the rights of the caller, plus one row rule for each table below it.** No new role, **no new function,** no right to write.

| Object | Right |
|---|---|
| New schema `dpt_read` | May be used. Nothing can be created in it |
| Views `dpt_read.shown` and `dpt_read.state` (`security_invoker`, `security_barrier`) | May be read. Section 2 and section 4 are built in here |
| The columns in the table below | May be read, **but the login has no right to use the schemas `dpt` and `dpt_intake`.** So it cannot name these tables itself; only the views reach them |

| Table | Columns | Row rule, always together with "in the one own area" |
|---|---|---|
| `dpt.access_scopes` | `id, kind, owner_user_id` | Private, owned by the caller, and the fixed area |
| `dpt_intake.target` | `access_scope_id` | One row, no rule |
| `dpt.perfumes` | `id, access_scope_id, brand_id, name, review_status` | `approved` |
| `dpt.brands` | `id, access_scope_id, name, review_status` | `approved` |
| `dpt.canonical_selections` | `access_scope_id, entity_id, field_path, observation_id, reviewed_at` | – |
| `dpt.source_observations` | `id, access_scope_id, entity_id, field_path, source_record_id, value, value_status` | Only selected ones, with a value |
| `dpt.source_records` | `id, access_scope_id, source_id, source_url, rights_id` | – |
| `dpt.rights_assessments` | `id, access_scope_id, license_code, license_url, attribution, checked_at, review_after, revoked_at, storage_use, display_use` | Allowed, not withdrawn, not ended |
| `dpt.sources` | `id, access_scope_id, publisher` | – |
| `dpt.data_conflicts` | `access_scope_id, entity_id, status` | Open ones |
| `dpt_intake.evidence` | `id, access_scope_id, entity_id, source_record_id, seq, identity_number, identity_sha256, brand_number, brand_sha256` | – |

**Not readable:** the names of reviewers, reasons, file keys, addresses of permission papers, review notes, every other table.

**Why not a function with its own rights,** as in U04: it would need fewer grants, but it is one more place that runs with foreign rights, and U03's contract names rules or a view with the caller's rights. It would be a deviation without need. **Why not `entity_visible`,** the function that exists: it shows drafts in a private area and does not look at the brand (DB-5, DB-6; seen in the trial of DPT-PLAN-018).

**One thing the login can learn if somebody uses it directly, outside the service:** how many rows the rules removed, through `EXPLAIN ANALYZE`. It sees no value of them. This belongs to the known remainders of a stolen login (U03 contract, section 7.6, G3). The service never sends such a statement.

**For the security reviewer:** sections 2, 4, 5 and 7. Is it right that the missing schema right **and** the row rules both have to fail before a hidden value is seen?

## 6. In the service

One new Python module beside U03's code. It gets a connection that U03 has opened and checked; it never opens one.

```python
async def list_page(conn, query: str, size: int, after: UUID | None) -> Page: ...
async def get_profile(conn, profile_id: UUID) -> Profile | None: ...
async def final_check(conn, seen: list[Version]) -> Check: ...
```

- **No login name, area, table name or SQL is a parameter.** The area follows from the login.
- `None` has no reason, not even in the log: the statement does not know one. An administrator who needs the reason looks with an own query.
- **Stopping is U03's work alone** (its section 5 and SUS-1 r8, LO-02 and LO-03). The three functions send one statement, wait, and pass every interruption on. They do not retry, do not catch a cancellation and keep nothing for the next request. **This is the proposed answer to the U05 part of the open gate LO-G1 in SUS-1.** The gate stays open until it is shown with U03's real connection code (T19-14) and accepted.
- A wrong size or an ID that is no UUID is an error of the caller. U06 has refused it before.
- Error texts hold no value from the database.

## 7. What has to change in U03's code

**U03's service checks its own rights when it starts, and stops if the login has more than expected.** This is right, and it means that a correct migration of this plan would stop the service. Tried with the unchanged check of Draft [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) at `21f73e9`:

| Row of the check | Before | After the read rules |
|---|---|---|
| M1, M2, M3, M6, M7, M11 | Holds | Holds |
| M4, use of schemas | Holds | Holds, **but it does not look at `dpt_intake`** |
| **M5, no right on any table, view or column** | Holds | **Fails. The login is refused** |

So the building task changes, in the same PR as the migration:

1. **M5** compares the rights of the login with the fixed list of section 5: these columns and two views, reading only. One more **or one less** stops the service.
2. **M4** also names `dpt_intake` as a schema that must not be used, and `dpt_read` as one that must.
3. The accepted lists of U03-T11 and U03-T46 are made again and reviewed.
4. **The text of U03's contract is not edited.** Its section 7.6 describes the state before U05. The building task records what holds afterwards for rows M4, M5 and M13 ("no policy names this group").

**#43 is not touched by this plan or before its acceptance.** Its check is correct for what it describes.

## 8. Speed

The dataset in question has 1,479 perfumes. The mark is built from all visible ones for each page, so it has to be fast. **The first version of the author's sketch was not:** 3.8 seconds with 2,000 perfumes, against an accepted limit of 3 seconds for a statement. With 10,000 a search was stopped without a result after 53 seconds, and a second attempt after four minutes. Cause: the planner of the database expected one row and compared everything with everything.

**Rule for building:** each of the three facts of a perfume is fetched by its key, one at a time (`LATERAL … LIMIT 1`), and the rule on observations is not tied to the single row. With that:

| Statement | 2,000 perfumes | 10,000 perfumes |
|---|---:|---:|
| First page, with the mark | 0.11 s | 0.63 s |
| Search, with the mark | 0.12 s | 0.66 s |
| The mark alone | 0.05 s | 0.27 s |
| One perfume | 0.01 s | 0.02 s |
| Final check of a full page | 0.01 s | 0.02 s |

Measured on the author's computer with copied invented rows. This is a size, not a promise. Without any statistics of the database, which is the state after a large write, the first page with 2,000 perfumes took 0.27 s and the final check 0.01 s.

## 9. When may it be built, and when may it be used?

### What is in force today

- The merged map ([[Post_PR30_Dependency_and_Gate_Map]]) puts U03 **and U04** before U05, U05 before U06, U06 before U07.
- DPT-PLAN-018, section 8: "**U04-NB is not U04.** U04 is finished only when U04-MN is finished too … If U05 is to start after U04-NB alone, that is another change of the map, with its own review and merge."
- **For U04-MN, materials and notes, no contract exists,** and neither does one for their identity (U02-MN).

Read together: a perfume whose name and brand are checked, stored and permitted could not be shown before the notes are done as well. **The accepted map did not want that.** It says: "The smallest live slice is U03–U07 with only accepted selected fields and their active use rights, catalogue/detail views, honest unknown states and image placeholders", and it calls complete note lists "not artificial prerequisites of factual display". The gap came with the division of U04.

### Proposed change of the map, MC-2

**A separate question to the Owner (P19-2). The rest of this plan does not depend on it, and the merge of this plan does not answer it.** MC-2 is a **limited exception,** only for name and brand. If the Owner accepts it, it is recorded with these words in the Decision Log and in a new revision of the register before building starts.

| Edge in force | With MC-2, for name and brand only |
|---|---|
| U04 → U05 | **U05-NB** may start when **U04-NB** is built, accepted and on `main` |
| U05 → U06 | **U06-NB,** the service for these two fields, may start when U05-NB is accepted and on `main` |
| U06 → U07 | **U07-B** may use U06-NB for the list and the page of a perfume, when U06-NB is accepted and on `main` |

**Every other condition stays.** A requirement that is not in this table applies in full.

| Requirement in force | **Build** U05-NB: code and tests, invented rows, throw-away database | **Use:** the first real perfume is shown |
|---|---|---|
| **U03** | Stage D accepted, with its independent review | Stage O, complete |
| **U04-NB** | Built and accepted under the conditions of MC-1, all of them | The perfume and its brand are stored by it |
| **U01, U02** | Nothing in addition to MC-1 | The claims and the identity of this record are `ACCEPT` |
| **DATA-03, DATA-04, APP-04, APP-05** | DATA-04 is answered (today: UNANSWERED). The others are accepted as a design | Fulfilled and shown for this record |
| **Security** | Independent review of sections 2, 4, 5 and 7 before the start; of the finished migration and code before acceptance. The first may be done together with the one for DPT-PLAN-018, section 7 | Independent review of the live state, with stage O |
| **Permission** | None. Invented rows only | To store and to show, for each field, for this record. DPT-PLAN-018, section 6a is decided |
| **U06, U07** | – | Each with its own plan, acceptance and reviews. For U07-B also sign-in, UP-G1, and the 404 with H-1 and H-2 |
| **Task** | This plan is merged; MC-2 is accepted; the Owner gives an exact task of its own | The Owner authorizes the first real perfume by name |

**What MC-2 does not change:**

- **U05-NB is not U05, and the same holds for U06 and U07.** They are finished only with the notes and the other fields. U09 to U13 need U04, U05, U06 or U07 whole and keep that condition.
- Materials, notes, images, matching and personal lists keep every condition they have.
- Without MC-2 the strict reading stays: U05 waits for all of U04.

## 10. The building task

Proposed ID **IMP-DB-03,** to be checked when it is assigned. One branch, one PR.

| Part | Content |
|---|---|
| New migration, next free number after the one of U04-NB | Schema, two views, column rights, row rules. It changes no existing table, rule or function, and takes away every default right of `PUBLIC` on what it creates |
| `service/catalogue/` | The module of section 6 |
| U03's start-up check and its accepted lists | Section 7, nothing else |
| Tests | Section 11, on a throw-away database, with invented rows |

**Look first at what exists:** U03's connection code and its database tests; the storage function of U04-NB, which fills the test rows; the shared cases in `web/tests/read-1-cases/`. **Not reused:** `read_profile` and `entity_visible` (section 5).

## 11. Accepted when

"Yes" means: seen in the author's trial with a sketch. It is not a pass.

| No. | Must be shown | Trial |
|---|---|---|
| T19-01 | Shared catalogue of DPT-PLAN-017, stored through U04's function: B-01 to B-09, B-11 and B-12 as listed. B-10 belongs to U06 | Yes, in the database. The IDs were random, not those of the file |
| T19-02 | Each of the points 1 to 5, for perfume and brand where both exist: hidden in list, search and single read | Yes, 12 cases, and an end date reached for the perfume and for the brand |
| T19-03 | For all these cases the visible set is the same as by the rule function of U04-NB, a second and independently written text of the rule | Yes |
| T19-04 | A1 and A2: each point fails once, and the perfume is hidden although the rule of U04 passes | Yes, 9 cases; not every limit |
| T19-05 | Permission renewed for perfume or brand: visible again without a new decision | Yes |
| T19-06 | Brand with another credit: `unavailable`, no ID, no name, not found by search | Yes |
| T19-07 | Missing and hidden perfume: the same bytes from the same statement | Yes |
| T19-08 | The mark and the final check: all rows of section 4 | Yes |
| T19-09 | A permission withdrawn between reading and final check, on one connection: the final check fails | Yes |
| T19-10 | The login reads exactly the columns and views of section 5, cannot name the tables below, cannot write, cannot take on a role; another application login sees nothing | Yes |
| T19-11 | A condition that the login writes itself never gets a hidden value to see | Yes |
| T19-12 | No function added; every rule that existed before is unchanged | Yes |
| T19-13 | Start-up check: holds with the new list; stops with one column more, one less, or a right on `dpt_intake` | In part: the comparison was tried, not U03's code |
| T19-14 | **With U03's real connection code:** the three reads work; a statement is stopped by withdrawal of the session, by a lost browser and by the time limit; no late result; the connection is not used again | No |
| T19-15 | U03-T11 and U03-T46 repeated, new lists reviewed; the existing database tests pass unchanged | No |
| T19-16 | 2,000 invented perfumes: each statement below 1 second and the final check below 0.05 seconds on the test machine, with fresh **and** with missing statistics | Yes |
| T19-17 | **The tests notice a missing rule:** each condition of the views and rules is left out once, and at least one test fails | Yes, 20 conditions one by one |
| T19-18 | Letters: the same result as the website's comparison for every character | Yes, except 65 letters that the newest Unicode versions added and the database does not know yet |
| T19-19 | No value of a perfume, no version, no mark and no search text in a log or an error text | No |

Also: an independent functional review, and the two security reviews of section 9.

## 12. The trial behind this plan

**Author's trial on 2026-12-25. It is no acceptance evidence and no independent review.** A sketch of the views and rules, on top of migrations 001 to 008, U03's `009` (Draft #43, SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d`) and the storage sketch of DPT-PLAN-018 r3; invented rows; new PostgreSQL 16.15 without network, removed afterwards. **91 of 91 cases gave the expected result.** One of them confirms a gap in row M4 and not a success (section 7).

**What the trial changed in the plan:** the start-up check that would stop the service (7); the first version that was too slow (8); the final check, which first read the whole area (4); the byte limits of READ-1 for names and credits follow from the character limits, so they need no own rule. Some mistakes were in the cases themselves and were corrected.

**What it does not show:** no Python of the service ran, no real login with password and certificate, no stopping of a statement. The author wrote the rule, the sketch and the cases. No existing database was opened.

The sketch is not part of this PR and is not to be copied without review. Its files are kept on the author's computer: `012_read_sketch.sql` `50e02ae79a149cafaae4362da20c31486386f9fb6feb7c2a0b3106d9f38af66d`, `013_disposable_login.sql` `0603f20ebabd65587eeb9f979b1fcb3d51869645c35e57aa875b1d3967ea41a1`, `run.py` `4563a637ebac41a8547cc4487abd3a1519512c344f7358faaca5ac9fce040d84`, `perf.py` `0e706964307cb2de3ce78b2b9dd5265809f1c6382ab350b39298be4f0e215154`, `scale.py` `0dcb42c4ea3f8713d0540b2e4c8c9ea860a3ca72b7f31ddb2052030ff6679d8b`, `fold.py` `17230fa08a04651d8c4972034b3f4d8f682b386e753c3c0923658cc3da0a9768`.

## 13. What U06 gets, and what stays open there

| U06 needs | It gets from here | Its own work |
|---|---|---|
| Page handle | The last ID and the mark | Binding to session, search text and size; 60 seconds; at most 128 |
| Final check, at most 100 ms before sending | `final_check` on the same connection, and the earliest end date | The order of the steps, the 100 ms after it, and the repeat or refusal |
| Fields and origins | Values that fit READ-1 | The answer itself, its size limit, the origin's random reference, times in the form of READ-1 |
| "Not available" | `None` | Which of the two forms of READ-1 it takes |

**Not decided here, and still open for the plan of U06:** the two points of DPT-PLAN-017, section 8, and the proof that sending really happens under the control of the service (SUS-1, UP-G1; today BLOCKED, not demonstrated).

## 14. Questions

**For the planning reviewer:**

| No. | Question |
|---|---|
| Q19-1 | Does section 2 take over the rule of DPT-PLAN-018 completely, and do A1 to A4 only make it narrower? |
| Q19-2 | Is the treatment of the brand right, above all: hidden perfume, or `unavailable` brand? |
| Q19-3 | Do the mark and the final check together fulfil what READ-BUDGET-1 asks for page handles and the final check, as far as U05 has to supply it? |
| Q19-4 | Does MC-2 leave out a condition that is in force, or loosen one without saying so? |
| Q19-5 | Can each row of section 11 be tested as written? |

**For the security reviewer:** section 5, last paragraph.

**For the Owner, after the review:** P19-1, accept this contract? P19-2, accept MC-2 as the limited exception of section 9, yes or no?

## 15. What it waits for

- **A planning review** by somebody who did not write it, and the Owner's answers.
- **Building** waits for section 9. **Today none of these is fulfilled:** U03 stage D, U04-NB, DATA-04, the security review.

## 16. Revisions

| Revision | Commit, SHA-256 | Result |
|---|---|---|
| r1 | `c157aa68d9e55ad708ea83b8fdad9cf88984b24c`, `4d0fedff219f1bf608b4040f02cfabb25766b4746cd96ade7e91bf1a11ad8487` | Never published or sent. The author's own check found that the final check read the whole area, longer than needed (section 4) |
| **r2** | This text | **Not reviewed** |
