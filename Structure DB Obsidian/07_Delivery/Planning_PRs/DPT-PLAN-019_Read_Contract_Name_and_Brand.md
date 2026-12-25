---
id: DPT-PLAN-019-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-25
revision: r4
tags: [doomparfum, planning, database, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Read contract for the name and the brand of a perfume (U05, first part)

**Planning only, revision 4.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-019_U05_Read_Contract]]. Nothing here is in force before the Owner merges it. The merge allows no real perfume to be stored or shown.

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
| A2 | The perfume name and its complete origin can be shown: publisher, licence name and address, credit, source address, all present, within the limits of READ-1, without control characters, addresses with `https://`; **and the permission holds no further condition** (`restrictions` is empty), because READ-1 has no place to show one | READ-1: "All required license notices must fit and be authorized, otherwise field unavailable". Without a usable name there is no record in the list |
| A3 | The record lies in the one area that DPT-PLAN-018 fixes, **and** this area belongs to the user of the login that asks | Two independent answers to "whose data is this" |
| A4 | The same rule holds for the list, the search and the single perfume | READ-1 would allow a single perfume without a name. This plan does not use that |

**If one point fails, the perfume does not exist for the service.** It is not counted, not searched, and leaves no gap in a page. Missing and hidden give the same answer, by the same statement.

### The brand as a field

A brand rests on two facts: the brand's own name, and the link from the perfume. READ-1 has room for one origin record per field, and a request may ask for the brand alone. **So the origin of the brand must be complete by itself.** The origin of the perfume name beside it does not count.

**One origin record may stand for both facts only if it leaves nothing out.** All of this must be true:

| No. | Condition | Why |
|---|---|---|
| E1 | Both facts come from the same **source**, not only from the same publisher | Two datasets of one publisher are two sources to name |
| E2 | Publisher, licence name, licence address, credit **and source address** are the same, letter for letter | Then the second notice would repeat the first |
| E3 | Neither permission holds a further condition | READ-1 has no place to show one |
| E4 | Everything is present and within the limits of A2 | READ-1: "otherwise field unavailable" |

**"Present"** in A2 and E4 means: with at least one character that is not a space. The database already uses this rule for other required texts (`dpt.nonempty`), but not for the licence and the credit.

**Where E4 decides alone:** only for the brand's own name, if it is too long or holds a control character. The perfume name and the link always rest on one source record. So if the same entry is missing at both facts of the brand, A2 fails too, and the whole perfume is hidden.

**Equal entries show that both notices are the same text. They are no permission to leave out a different one,** and this plan never does. The stored permission does not say whether naming the address is a duty; so another address counts as another notice.

| Case | Answer |
|---|---|
| One of the points 1 to 5 fails for the brand | The whole perfume is hidden |
| All points hold, and E1 to E4 | Brand with ID, name, this one origin and the two dates below |
| All points hold, but one of E1 to E4 does not | The perfume is shown; the brand is `unavailable`, without ID and name, **and cannot be found by a search for it** |

**When this happens:** U04-NB takes a brand and its perfumes from the same source file, and then all four hold. If a perfume is stored again from a newer file and its brand is not, its brand is `unavailable` until both rest on the same file again.

**The two dates.** READ-1 wants one `reviewed_at` and one `rights_checked_at`. For the brand, each is the **earlier** of the two facts, taken separately. It means: **both facts were reviewed, or their permissions checked, on this date or later.** It is not the date of one source record, and it does not say that both were checked on that day. The exact dates stay in the database. The perfume name rests on one fact, so its dates are exact.

- **Open for U07-B:** the website writes "Reviewed on" and "Rights checked on" before these dates today. For a brand that says more than is known. The words need a small change, with the Owner's approval of the text.
- **What U05 cannot see:** whether the stored credit is complete, for example a note of changes that the licence demands. The full wording belongs in the credit of the permission record. U05 shows it unshortened.

**Two earlier notes are settled by this.** DB-5 of `DPT-PLAN-015_U04_U07_Task_Proposals.md` said: brand lost, then only this field is unavailable. The later, accepted rule of DPT-PLAN-018 hides the perfume, and counts. DB-9 is taken over and made stricter: E1, E3 and the source address are new.

### The other fields

Concentration, year and the four note lists are always `unavailable`, with no value and no origin, also if a column should hold something. `unknown` is never used: it would say that the source gives no value, and nobody has decided that yet (DATA-04).

## 3. Three reads

Each is **one statement.** So all its parts see the same moment.

| Read | Input | Result |
|---|---|---|
| `list_page` | Search text, page size 1 to 20, the last ID of the page before or nothing | Up to `size` perfumes in rising order of ID; whether at least one more visible perfume follows; the mark of section 4 |
| `get_profile` | One ID | The perfume, or nothing |
| `final_check` | The versions of the perfumes of one answer | Whether each of them is still visible and unchanged; their earliest end date; the time of the database |

**Search** (P17-1, decided by the Owner on 2026-12-25): the text is a part of a name or of a visible brand, without regard to large and small letters, Unicode forms made equal, spaces around it ignored. It is plain text; `%`, `_` and `.*` are ordinary characters. **Both sides are prepared by the same expression in the database,** so that the two cannot drift apart: `lower(normalize(text, NFKC) COLLATE "und-x-icu")`. Notes, keys and hidden values are never searched. The new migration stops if the database is not UTF-8 or lacks this sort order.

**How far this equals the website's comparison: not completely.** Section 11a has the measurement and what follows from it.

**The next page** is found with `size + 1`: the extra perfume is itself a visible one, and only its existence is reported.

## 4. "Has anything changed?"

READ-BUDGET-1 asks this twice. A page handle ends "after any binding change". And before sending, the permissions are checked again, and the answer is discarded "if rights deadline is reached or relevant generation changes". **These are two different questions, so there are two answers:** the mark and the final check.

### What counts as a change

**"The same again" is not "unchanged".** A conflict can be opened and closed again between two pages. The present state is then equal to the old one, but something did change. READ-BUDGET-1 says "any", so an equal state is **not** enough here, neither for the page handle nor for the final check.

Both rest on the **version** of a perfume. It has three parts:

| Part | What it notices |
|---|---|
| The IDs of the perfume, its brand, both evidence rows, the three selected values and their permissions | A new decision, a renewed permission, another selection. These rows are only added, never changed. A permission can be withdrawn, once; then the perfume is hidden |
| The time of the last change of the perfume, the brand and the source. The database sets it itself at every change | A change by hand of a name, a link, a state or the publisher, also if it was undone |
| The number of logged events of the perfume and of its brand | A conflict that was opened or closed, and everything that goes through the functions of U04 |

**The mark** is one SHA-256 over the versions of all visible perfumes of the area **and** the number of logged events in the area.

| | The mark | The final check |
|---|---|---|
| Question | May this page handle go on? | May this answer still be sent? |
| Covers | The whole area | Only the perfumes of this answer, with the extra one of section 3 |
| Read | Together with each page, in the same statement | Afterwards, alone, on the **same connection** |

| Event | The mark | The final check |
|---|---|---|
| Nothing changed; a write was refused; something happened in the area of another user | The same | Passes |
| **Another** perfume was added, taken back, renewed, withdrawn, or got a conflict that was opened or closed, also if it was hidden all the time | Different | Passes |
| A permission of another perfume reached its end date, and nobody wrote anything | Different | Passes |
| A perfume **of the answer,** or its brand: any of these changes, **also one that was undone** | Different | Fails |
| A permission behind the answer reached its end date, and nobody wrote anything | Different | Fails |

- **Neither the versions nor the mark are ever sent to the website or logged.** The mark tells whether something happened, not what.
- **Limit:** an administrator who switches off the rules of the database can hide a change from the version and the mark. This plan does not protect against that.
- **One mark for the whole area, on purpose.** A change of one perfume ends all open page handles; the visitor starts the list again. Writes are rare, and a finer rule would have more ways to be wrong. A handle can even be out of date when it is sent; its next use is refused.
- **Why the final check does not use the mark:** the accepted 100 ms count from the **end** of the check (U03 contract, E15), but what a statement saw is as old as its start. The check of one answer needs about 10 ms, the mark about 90 to 180 ms (section 8).
- The accepted transaction mode, `READ COMMITTED`, lets the second statement see what others have written since the first.

### What a page handle is bound to

| Binding in READ-BUDGET-1 | Where it comes from | Who compares |
|---|---|---|
| Subject, session | U03 | U06 |
| Scope | The login has exactly one area. No parameter names it | U06, with the subject |
| Filter, order | Fixed in the first version: none, and rising ID | U06 |
| Selection snapshot **and** rights epoch | The mark, for both together | U05 supplies it with each page, U06 compares |
| Budget version | A constant of U06 | U06 |

U06 also binds search text and page size. **U06 compares the mark of the new page with the one in the handle before it uses a row of that page.** If they differ, the rows are thrown away and the handle has ended, as an expired one (case B-10).

### End dates

| Deadline | Rule |
|---|---|
| **Permission** | The earliest end date of **all** permissions behind the perfumes of the answer: for name, link and brand name, also of a brand that is `unavailable`, and of the extra perfume. "None" if no permission has one. A permission counts strictly **before** its end date and no longer at that moment |
| **Selection** | There is none. Selections and identity decisions have no end date in DPT-PLAN-018. U05 says "none". If they ever get one, this plan needs a new revision |
| **Page handle** | Its 60 seconds, by U06. An end date within them changes the mark |

**Whose clock:** the database's, at the start of each statement, not of the transaction. `final_check` gives the end date **and** this time. U06 counts the difference of the two from the moment it **sent** the check. So two clocks that disagree, or a slow answer, can only make the time shorter, never longer.

### Who decides that an answer is sent

**Not U05.** `final_check` says one thing: when its statement started, each of these perfumes was visible and unchanged since it was read.

| Question | Who |
|---|---|
| Visible, unchanged, earliest end date | U05 |
| Is the session still valid, with the same generation? Is the request cancelled? | U03 supplies, U06 asks |
| The order of the steps, the 100 ms after the check, discard or repeat, the end date as a strict deadline, the controlled sending | U06 |

In these 100 ms somebody can still withdraw a permission. READ-BUDGET-1 accepts that. **Three things stay open and are not shown by this plan or its trial:** the controlled sending, the renewed check of the session, and the stopping of a request (section 13). An answer without perfumes has nothing to check here; the checks of the session stay.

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
| `dpt.perfumes` | `id, access_scope_id, brand_id, name, review_status, updated_at` | `approved` |
| `dpt.brands` | `id, access_scope_id, name, review_status, updated_at` | `approved` |
| `dpt.canonical_selections` | `access_scope_id, entity_id, field_path, observation_id, reviewed_at` | – |
| `dpt.source_observations` | `id, access_scope_id, entity_id, field_path, source_record_id, value, value_status` | Only selected ones, with a value |
| `dpt.source_records` | `id, access_scope_id, source_id, source_url, rights_id` | – |
| `dpt.rights_assessments` | `id, access_scope_id, license_code, license_url, attribution, checked_at, review_after, revoked_at, storage_use, display_use, restrictions` | Allowed, not withdrawn, not ended |
| `dpt.sources` | `id, access_scope_id, publisher, updated_at` | – |
| `dpt.data_conflicts` | `access_scope_id, entity_id, status` | Open ones |
| `dpt.audit_events`, the log | `access_scope_id, entity_id`, **only to count** | – |
| `dpt_intake.evidence` | `id, access_scope_id, entity_id, source_record_id, seq, identity_number, identity_sha256, brand_number, brand_sha256` | – |

**Not readable:** who did something in the log, what and why; the names of reviewers, reasons, file keys, addresses of permission papers, review notes, every other table.

**Why not a function with its own rights,** as in U04: it would need fewer grants, but it is one more place that runs with foreign rights, and U03's contract names rules or a view with the caller's rights. It would be a deviation without need. **Why not `entity_visible`,** the function that exists: it shows drafts in a private area and does not look at the brand (DB-5, DB-6; seen in the trial of DPT-PLAN-018).

**One thing the login can learn if somebody uses it directly, outside the service:** how many rows the rules removed, through `EXPLAIN ANALYZE`. It sees no value of them. It can also count the logged events of its own area. This belongs to the known remainders of a stolen login (U03 contract, section 7.6, G3). The service never sends such a statement.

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
- `Check` holds three things: unchanged or not, the earliest end date or none, the time of the database.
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

**Two rules for building:**

1. Each of the three facts of a perfume is fetched by its key, one at a time (`LATERAL … LIMIT 1`), and the rule on observations is not tied to the single row.
2. The log is reached by the key of the perfume or brand, never through the area. The first try of r3 broke this rule: with 10,000 perfumes and no statistics of the database, which is the state after a large write, a page took 17 seconds.

With both:

| Statement | 2,000 perfumes | 2,000, no statistics | 10,000 | 10,000, no statistics |
|---|---:|---:|---:|---:|
| First page, with the mark | 0.19 s | 0.35 s | 0.86 s | 0.99 s |
| Search, with the mark | 0.19 s | 0.38 s | 0.98 s | 1.05 s |
| The mark alone | 0.09 s | 0.18 s | 0.39 s | 0.43 s |
| One perfume | 0.01 s | 0.01 s | 0.02 s | 0.02 s |
| Final check of a full page | 0.01 s | 0.01 s | 0.02 s | 0.03 s |

Slower of two runs, on the author's computer, with copied invented rows and three throw-away databases at once. This is a size, not a promise. The strict version of section 4 costs time: with r2, the first page took 0.11 s and 0.63 s.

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
| T19-01 | **Database part** of the shared cases of DPT-PLAN-017, with the IDs of the file (below): B-01, B-02, B-04 to B-09 and B-12 give exactly the listed records, order, pages and "more follows"; B-03 with an empty area; of B-11 only the hidden and the absent ID: the same result, "nothing" | Yes |
| T19-02 | Each of the points 1 to 5, for perfume and brand where both exist: hidden in list, search and single read | Yes, 12 cases, and an end date reached for the perfume and for the brand |
| T19-03 | For all these cases the visible set is the same as by the rule function of U04-NB, a second and independently written text of the rule | Yes |
| T19-04 | A1 and A2: each point fails once, and the perfume is hidden although the rule of U04 passes | Yes, 10 cases; not every limit |
| T19-05 | Permission renewed for perfume or brand: visible again without a new decision | Yes |
| T19-06 | Each of **E1 to E4** fails once: brand `unavailable`, no ID, no name, no origin, not found by search; the perfume is shown. **E4 in three ways,** with publisher, licence name, licence address, credit and source address each missing, only spaces, too long, with a control character or not `https://`, as far as the database can store it: (a) only at the brand's own fact; (b) at both facts alike, so that E1 to E3 hold: the whole perfume is hidden (A2); (c) the brand's own name too long or with a control character. The two dates of a brand are the earlier ones, each for itself | Yes. E1 to E3 and the dates: 6 cases; another publisher only together with another source. E4: 14, 14 and 2 cases. **Open: the sketch lets a licence name and a credit of only spaces through;** the rule above closes that, tried |
| T19-07 | Missing and hidden perfume: the same bytes from the same statement | Yes |
| T19-08 | The mark and the final check: all rows of section 4, above all **changes that were undone,** and an end date that passes inside one transaction; the earliest end date, also of a brand that is `unavailable` | Yes, in the database. The counting of the remaining time belongs to U06 |
| T19-09 | A permission withdrawn between reading and final check, on one connection: the final check fails | Yes |
| T19-10 | The login reads exactly the columns and views of section 5, cannot name the tables below, cannot write, cannot take on a role; another application login sees nothing | Yes |
| T19-11 | A condition that the login writes itself never gets a hidden value to see | Yes |
| T19-12 | No function added; every rule that existed before is unchanged | Yes |
| T19-13 | Start-up check: holds with the new list; stops with one column more, one less, or a right on `dpt_intake` | In part: the comparison was tried, not U03's code |
| T19-14 | **With U03's real connection code:** the three reads work; a statement is stopped by withdrawal of the session, by a lost browser and by the time limit; no late result; the connection is not used again | No |
| T19-15 | U03-T11 and U03-T46 repeated, new lists reviewed; the existing database tests pass unchanged | No |
| T19-16 | 2,000 invented perfumes: each statement below 1 second and the final check below 0.05 seconds on the test machine, with fresh **and** with missing statistics | Yes |
| T19-17 | **The tests notice a missing rule:** each condition of the views and rules is left out once, and at least one test fails. The same for the times and the event numbers in the version | Yes, 25 conditions one by one, and both parts of the version |
| T19-18 | Letters: for **every** text the same result as the website's comparison (P17-1). **Only if the Owner answers P19-3 with yes:** the wording at the end of section 11a | **NOT SATISFIED.** Section 11a |
| T19-19 | No value of a perfume, no version, no mark and no search text in a log or an error text | No |

Also: an independent functional review, and the two security reviews of section 9.

**T19-01, how the rows get the IDs of the file.** The function of U04 gives random IDs, and the order of the list is the order of the IDs. With random IDs the listed order and pages cannot be compared. So the test stores the records through U04's function and then exchanges the IDs one for one, only in the throw-away database. The rule function of U04 must accept the same records before and after.

**What T19-01 does not cover. It belongs to U06 and is not shown by U05-NB:**

| Case | Part of U06 |
|---|---|
| B-01, B-02, B-12 | The page handle itself, and the complete answer |
| B-10 | All of it |
| B-11 | The malformed ID, which never reaches this module, and that the three **answers** are equal byte for byte |
| B-09 | That notes are not searched. The shared records have no notes, so the case shows only that the text is in no name and no brand. The proof needs a released record with a note of this name, as the README of the cases says |

## 11a. Letters: what is equal and what is not

**Decided by the Owner (P17-1): the comparison of the website as it is today. This plan does not narrow that.** Only the Owner can, with P19-3 (section 14).

**What was compared:** how each side prepares a text before it searches. On the website that is `fold` in `web/src/catalogue/search.ts`, with the Node of its image, 24.22.3, which knows Unicode 17.0. In the database it is the expression of section 3 in PostgreSQL 16.15, which knows fewer letters. If both prepare the searched text and the name in the same way, both find the same.

### The comparison set: characters known to both

All characters of Unicode 15.0, 286,718 of them, alone and in texts, together 1,702,055 texts. **This listing defines the set.** It is test data, not a part of the service:

```python
# Python 3.12. The comparison set "known to both", characters of Unicode 15.0.
import hashlib, random, unicodedata as U
assert U.unidata_version == "15.0.0"
K = [chr(c) for c in range(1, 0x110000) if not 0xD800 <= c < 0xE000 and U.category(chr(c)) != "Cn"]
marks = [c for c in K if U.combining(c)]
kinds = list({U.combining(c): c for c in marks}.values())  # the last mark of each class
BIG = ("CJK", "HANGUL SYL", "TANGUT", "NUSHU", "KHITAN", "EGYPTIAN", "CUNEIFORM", "ANATOLIAN")
common = [c for c in K if not U.name(c, "").startswith(BIG) and U.category(c) != "Co"]
R = random.Random(19)
SETS = {
    "L1": K,
    "L2": [t for c in K for t in sorted({U.normalize("NFD", c), U.normalize("NFKD", c)} - {c})],
    "L3": ["a" + x + y for m in marks for k in kinds for x, y in ((m, k), (k, m))],
    "L4": [t for c in K for t in ("αΣ" + c, c + "Σ", "αΣ" + c + "α", "α" + c + "Σ")],
    "L5": ["".join(R.choice(common) for _ in range(R.randint(2, 8))) for _ in range(150000)],
}
for name, texts in SETS.items():
    data = "".join(t.encode().hex() + "\n" for t in texts)
    print(name, len(texts), hashlib.sha256(data.encode()).hexdigest())
```

| Part | Texts | Number | SHA-256 | Different |
|---|---|---:|---|---:|
| L1 | Each character alone | 286,718 | `a08900a68839b8c2b1b54ad07603fb335b93c7a3a8dbbd8bd17d9f24a3b869ab` | 0 |
| L2 | Each one that can be taken apart into letter and marks, taken apart | 17,045 | `6108f42446c9f2133f6a68297a9835195de9a53698842b313dfe517b5183e9ef` | 0 |
| L3 | Two marks in both orders | 101,420 | `1db5db7bc039aaa371b7c81834eee55c3a903ab37aba36dfe8a49a766ce6a6cd` | 0 |
| L4 | Each character at four places around a capital Greek sigma (Σ) | 1,146,872 | `9da68398acb30b0a05b9c037b99f79b64ccad747a9b19acc05f5701e83a9ddc4` | **8** |
| L5 | Random texts of 2 to 8 characters | 150,000 | `240950db8856c1d678ae4ce535e00b2105e2d7c8d303a28e2b870c45adfd5014` | 0 |

The SHA-256 is taken over all texts of the part in their order: each text as UTF-8 in small hexadecimal digits, then a line feed. With other numbers it is not this set.

**The expected exceptions are exactly these 8 texts of L4** (code points):

| With U+0295 (ʕ) | With U+02E4 (ˤ) |
|---|---|
| `03B1 03A3 0295` | `03B1 03A3 02E4` |
| `0295 03A3` | `02E4 03A3` |
| `03B1 03A3 0295 03B1` | `03B1 03A3 02E4 03B1` |
| `03B1 0295 03A3` | `03B1 02E4 03A3` |

**One cause for all 8:** a small sigma has another form at the end of a word. Unicode 15.0 calls ʕ a small letter, Unicode 17.0 does not. So the two sides disagree whether the word ends there. ˤ becomes ʕ when a text is prepared. The same happens with signs between the two letters that both sides skip: 4,842 of 298,360 such texts differ, and each holds Σ and ʕ. Exception (b) of P19-3 therefore names the cause and not only the 8 texts.

**Correction:** r3 said that all 8 have the one letter U+0295. That was wrong; four have U+02E4. And the set of r3 could not be built again with the same order; this one was built three times with the same numbers.

### Newer characters

The website knows 10,615 characters that came into Unicode after version 15.0 (September 2022). For them the two sides do **not** agree in general:

| Part | Texts | Number | Different |
|---|---|---:|---:|
| N1 | Alone | 10,615 | **65:** U+A7CE, A7D2, A7D4, A7F1, 16EA0 to 16EB8, 1CCD6 to 1CCF9 |
| N2 | Taken apart | 20 | **20** |
| N3 | Together with a mark, both orders | 21,230 | **171** |
| N4 | At four places around a capital Greek sigma | 42,460 | **452** |

162 of the 10,615 characters take part in one of these 708 differences. No list of "good" newer characters is made: equality is promised for none of them.

### What this shows, and what not

- **Shown, by the author:** the two sides agree on the texts of L1 to L5 except these 8.
- **Not shown:** that they agree on **every** text of known characters. No set of texts can show that.
- **Why the author does not expect more:** Unicode promises that the first step (NFKC) never changes for characters that a version knows. The second step, small letters, looks at one character at a time, and L1 has all of them. Only the sigma looks at its neighbours, and L4 has every neighbour. **This is a reason, not a proof,** and nobody else has checked it.

**What a visitor would notice:** a name with such a letter is found if it is typed in the same way. It may not be found with the other capital or small form, or with a letter that is put together differently. Nothing hidden is shown, and there is no error.

### What follows

1. **T19-18 stays as it is and is not satisfied.** U05-NB cannot be accepted while this is so.
2. It can be settled in two ways: the database gets tables that are as new as the website's, which is a task of its own; or **the Owner answers P19-3 with yes.** The agent may not assume that.
3. **Only after a yes, T19-18 reads:** "The set L1 to L5 is built again and has the same numbers and SHA-256. The two sides differ in exactly the 8 named texts, no more and no fewer. N1 to N4 are measured again and listed." Another result is a failure. It goes back to the Owner and is not added to the list silently. The measurement is repeated whenever the image of the website or of the database changes.

## 12. The trial behind this plan

**Author's trial on 2026-12-25, repeated for r3. It is no acceptance evidence and no independent review.** A sketch of the views and rules, on top of migrations 001 to 008, U03's `009` (Draft #43, SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d`) and the storage sketch of DPT-PLAN-018 r3; invented rows; new PostgreSQL 16.15 without network, removed afterwards. **139 of 139 cases gave the expected result,** in two parts of 114 and 25. Some of them confirm a gap and not a success: row M4 (section 7), and five changes that r2 did not notice. T19-18 is measured apart and is not satisfied (section 11a).

**What the trial changed in the plan:** the start-up check that would stop the service (7); the first version that was too slow (8); the final check, which first read the whole area (4); the byte limits of READ-1 for names and credits follow from the character limits, so they need no own rule. **For r3:** changes that were undone (4); the publisher (16); the log and the missing statistics (8); whole texts instead of single characters (11a). Some mistakes were in the cases themselves and were corrected.

**What it does not show:** no Python of the service ran, no real login with password and certificate, no stopping of a statement, no sending. The author wrote the rule, the sketch and the cases. No existing database was opened.

The sketch is not part of this PR and is not to be copied without review. Its files are kept on the author's computer; those of r2 are unchanged beside them:

| File of r3 | SHA-256 |
|---|---|
| `012_read_sketch.sql` | `cb046c451f28613754d0da388f56771307eaf38c9ebd411255e6cd3a0763986c` |
| `013_disposable_login.sql` | `0603f20ebabd65587eeb9f979b1fcb3d51869645c35e57aa875b1d3967ea41a1` |
| `run.py`, `run_changes.py` | `37e3f187e6c2eb83bef63d915f1c581fbd716ad195c532f26457a807e1b3e472`, `aaada2eb15d052414996b1e1ffb011ec3ba821e68e9539cba66a60e629f81b7d` |
| `text.py` | `b76651f3cbe0a9074ef19dc4b600a902d5cf03b065ac8e5b725098b162720688` |
| `perf.py`, `scale.py` | `0e706964307cb2de3ce78b2b9dd5265809f1c6382ab350b39298be4f0e215154`, `542157053b2b110eac31e729657192856265bc657133d16f8c0e6ccffced2500` |

**For r4 only what was new was tried,** with the unchanged sketch of r3. The 139 cases were not repeated.

- **E4:** 42 of 42 cases as expected, in a database of their own. Three of them are about the gap of T19-06: two confirm it, one shows that the rule in section 2 closes it without changing anything else. The database itself refuses a missing or empty publisher, source address, perfume name and brand name.
- **Letters:** the exact set and the newer characters of section 11a. `text.py` of r3 is replaced by `compare.py`.

| File of r4 | SHA-256 |
|---|---|
| `run_e4.py` | `ed0965de1655576d9fa80e3c88b16f79a951c31b4d175def24142a13d7016d60` |
| `letters_set.py`, the listing in section 11a | `e7b9341129b0c994ce913c9d4465dc08a3a7191410a8e6d93023cc7d3c2202b1` |
| `compare.py` | `f3702a065319064dbc2d713917ea381f73577b75f593b7fac153459c407a9186` |

## 13. What U06 gets, and what stays open there

| U06 needs | It gets from here | Its own work |
|---|---|---|
| Page handle | The last ID and the mark | All bindings of section 4, the comparison before a row is used, 60 seconds, at most 128 |
| Final check, at most 100 ms before sending | `final_check` on the same connection: unchanged or not, the earliest end date, the time of the database | The order of the steps, the 100 ms after it, the end date as a strict deadline, and the repeat or refusal |
| Fields and origins | Values that fit READ-1 | The answer itself, its size limit, the origin's random reference, times in the form of READ-1 |
| "Not available" | `None` | Which of the two forms of READ-1 it takes; the malformed ID; the equality of the answers |

**Open there, and not shown by anything in this plan:**

| Open | Where it is written |
|---|---|
| The controlled sending: the last look at all conditions and the handing over of the answer in one step | SUS-1 r8, section 11, rule 3: BLOCKED, not demonstrated. UP-G1 |
| The renewed check of the session, and which value U06 gives U03 as the mark of selection and permission when it reserves the sending | U03 contract, sections 5B and 6 |
| Stopping a running statement, and no late result | LO-G1; T19-14 |
| The two points of DPT-PLAN-017, section 8 | There |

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

**Answers to r2 on 2026-12-25** (ChatGPT, planning review): Q19-1 and Q19-4 satisfied, MC-2 accepted as planning. Q19-2, Q19-3 and Q19-5 not satisfied; findings F19-01 to F19-04. Section 16 says what r3 does about them. **Sections 7, 9, 10 and 15 are unchanged.**

**Answers to r3 on 2026-12-25** (ChatGPT, planning review): F19-01 to F19-04 closed. Q19-2 satisfied; Q19-3 satisfied as a planning specification; Q19-1, Q19-4 and MC-2 not materially changed. Q19-5 not yet fully satisfied: F19-R3-01 and F19-R3-02. **r4 changes only sections 2 (two paragraphs after E4), 11 (T19-06, T19-18), 11a, 12, 14 and 16.**

**For the Owner, after the review:**

| No. | Question |
|---|---|
| P19-1 | Accept this contract? |
| P19-2 | Accept MC-2 as the limited exception of section 9, yes or no? |
| P19-3 | May the search differ from the website's in the two cases below, and only there? |

**P19-3 in full.** P17-1 asks for the same result as the website for **every** text. May U05-NB be accepted with these two exceptions?

| | Exception | Measured |
|---|---|---|
| **(a)** | Texts with a character that came into Unicode **after version 15.0** (September 2022). Equality is promised for none of them | 708 of 74,325 such texts differ |
| **(b)** | Texts that hold, after they are prepared for the search, a capital Greek sigma (Σ) and the letter ʕ (U+0295, also typed as ˤ, U+02E4) side by side, or with only signs between them that both sides skip | Exactly 8 texts of the comparison set |

- **For every other text P17-1 stays in force without change.** It is checked with the fixed set of section 11a, 1,702,055 texts. **That is a test with many texts, not a proof for every possible text.** A further difference would be a defect, not a part of this exception.
- **Yes** changes only the wording of T19-18, as section 11a says. It does not make the test pass: the building task still has to show it. It accepts nothing else.
- **No, or no answer:** the strict requirement stays, and U05-NB cannot be accepted until the database has newer tables.
- **The merge of this plan does not answer it.**

## 15. What it waits for

- **A planning review** by somebody who did not write it, and the Owner's answers.
- **Building** waits for section 9. **Today none of these is fulfilled:** U03 stage D, U04-NB, DATA-04, the security review.

## 16. Revisions

| Revision | Commit, SHA-256 | Result |
|---|---|---|
| r1 | `c157aa68d9e55ad708ea83b8fdad9cf88984b24c`, `4d0fedff219f1bf608b4040f02cfabb25766b4746cd96ade7e91bf1a11ad8487` | Never published or sent. The author's own check found that the final check read the whole area, longer than needed (section 4) |
| r2 | `bed1e3d9f1858a001ac48613c78546f202de0230`, `9597c88399cad08aa074d62d8284f0aba18e8174481f9129b8ba6cdb6402670c` | **CHANGES REQUIRED,** ChatGPT, 2026-12-25; MC-2 ACCEPT AS PLANNING |
| r3 | `d7072748a7b83f41c73df2cbc29ffb6de474e587`, `7f4f4d89214ddcd4664a949e1dcbf9a2defb2c1c34edc37c375671859bc00376` | **CHANGES REQUIRED,** ChatGPT, 2026-12-25, only for F19-R3-01 and F19-R3-02. F19-01 to F19-04 closed |
| **r4** | This text | **Not confirmed by the reviewer** |

**What r3 does about the findings:**

| Finding | Answer | Where |
|---|---|---|
| F19-01, MEDIUM: one origin for two facts | Four conditions E1 to E4; a different notice is never left out; the meaning of the two dates; the wording on the website as an open point | 2; T19-06 |
| F19-02, MEDIUM: change and deadline | An equal state is not enough; a version with three parts; the bindings of a page handle one by one; the three deadlines and whose clock; who decides; what stays open | 4, 5, 13; T19-08 |
| F19-03, MEDIUM: letters | The strict requirement stays and is marked as not satisfied; a set that can be built again; whole texts measured; a question to the Owner | 3, 11a; T19-18; P19-3 |
| F19-04, LOW: shared cases | Database part and U06 part separated; the limit of B-09 kept; the IDs and the order of the file | 11; T19-01 |

**Found by the author while correcting, beyond the findings:** r2 said that nobody can change the values behind a version. **That was wrong for the publisher:** its row can be changed, and r2's version of the perfume stayed the same while another publisher was shown. The version of r3 notices it.

**What r4 does about the findings on r3:**

| Finding | Answer | Where |
|---|---|---|
| F19-R3-01, MEDIUM: the question P19-3 | Both exceptions stand in the question itself. A tested set and "every text" are told apart. The set is fixed by a listing, numbers and SHA-256, with the 8 expected exceptions by code point | 11a, 14; T19-18 |
| F19-R3-02, LOW: E4 in T19-06 | T19-06 covers E4 in three ways, with every required entry and its limits | 2, 11; T19-06 |

**Found by the author while correcting r3:** the 8 texts have two letters, not one (11a). "Present" was not defined, and the sketch takes a credit of only spaces as present (2, T19-06). P17-1 and T19-18 are not changed.
