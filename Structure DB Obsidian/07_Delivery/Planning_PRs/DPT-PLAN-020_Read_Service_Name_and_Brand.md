---
id: DPT-PLAN-020-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-26
revision: r4
tags: [doomparfum, planning, service, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Read service for the name and the brand of a perfume (U06, first part)

**Planning only, revision 4.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-020_U06_Read_Service]]. Nothing here is in force before the Owner merges it. The merge starts no building task and allows no real perfume to be shown.

Two reviews on 2026-12-26. Revision 2: `CHANGES REQUIRED`, seven findings ([[2026-12-26_DPT-PLAN-020_r2_Planning_Review]]). Revision 3: **all seven closed as planning findings,** one new finding, F20-R3-01 ([[2026-12-26_DPT-PLAN-020_r3_Delta_Review]]). Revision 4 answers this one: **which test belongs to the service, and which to the website** (section 13). No rule for the service was changed. Section 18 lists every changed place.

## 1. Goal

**The website can ask for a page of the list or for one perfume, and gets exactly one complete answer or one fixed refusal.** An answer leaves the service only if, at the moment it is handed over, the session is valid and each perfume in it may still be shown. **The website may use it only after a confirmation, and the confirmation asks both again.**

| Included | Not included |
|---|---|
| The requests of READ-1, the page handle, the limits, the refusals | Which perfumes are visible, and the check whether they changed: U05 ([[DPT-PLAN-019_Read_Contract_Name_and_Brand]]) |
| The order of the steps, and the handing over of an answer | Session, sign-in, database connection: U03 |
| The confirmation that the website needs (SUS-1, UP-02), with a new look at rights and selection | When the website uses it, and UP-G1: U07-B |
| Name and brand, and the origin of both | Concentration, year, notes, images: always "not available" here |

This part is called **U06-NB,** as in MC-2.

## 2. Why now, and why this passes no gate

- **Two merged plans leave decisions to "the plan of U06":** DPT-PLAN-017, section 8 (two open points of READ-1), and DPT-PLAN-019, section 13 (order of the steps, last look, controlled sending). Without this plan they stay open when U05 is built.
- **SUS-1 r8, section 11, calls the controlled sending BLOCKED / NOT DEMONSTRATED.** If it had turned out to be impossible with the chosen server, U03, U05 and U07 would be affected. It is cheaper to know that before they are built.
- **The reading login goes to a security reviewer soon.** This plan checks what U06 needs from U05 before that review, not after it (section 11).

It is a text. It starts no code, changes no accepted contract, and U06-NB keeps every condition of section 14. An earlier advice in [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]] said "nothing more before U05" for U06. That was advice about the order of work, not a gate; it did not consider the two points above.

## 3. Requests

READ-1 leaves the paths open. Proposed:

| Request | Body | Good answer |
|---|---|---|
| `POST /v1/read/catalogue` | `post30.catalogue.request.v1`, all keys | 200, `post30.read.response.v1` |
| `POST /v1/read/profile` | `post30.profile.request.v1`, all keys | 200, the same |
| `POST /v1/read/confirm` | `{"schema":"post30.confirm.request.v1","handle":…,"request_ref":…}` | 200, `{"schema":"post30.confirm.v1","confirmed":true}` |

**Why `POST` for reading:** a search text and an ID do not belong into an address, because addresses get into logs.

| Header from the website's server | Two read requests | Confirmation |
|---|---|---|
| `Cookie: __Host-dpt-session=…` | The session secret, as on U03's routes | The same |
| `Authorization: Bearer …` | The credential of the website's server (section 10). It never stands for a user | The same |
| `DPT-Request-Ref` | Required. 22 characters of base64url, new for each read. The answer repeats it. SUS-1, SP-02 lets the website's server create it; READ-1's requests have no key for it | **Not allowed,** 400 |
| `DPT-Language` | Required: `en` or `th`, else 400 | Not sent |
| `Content-Type: application/json`, `Content-Length` | Required | Required |

**To which read a confirmation belongs.** There is one value with one meaning:

- `request_ref` in the body of the confirmation is **the value that the website's server created for the read whose answer it wants to use.** This service gave the same value to U03's `reserve`, and U03 compares the two (PH-1, PH-5).
- A confirmation has no number of its own. That is why the header is not allowed there: two numbers in one request could be mixed up.
- A refusal has the form `Post30SafeError.v1`, which needs a `request_ref`. It repeats the one of the read; if the request has no valid one, U03's `new_request_ref` makes one.
- The confirmation is no operation of READ-1 and has a schema name of its own. **READ-1 stays as it is.**

**The language is passed on, but no answer depends on it.** SP-02 names "the request's language" among the things that the website's server passes on. So it comes as a header, for this request only: checked, not logged, no key of READ-1. The same request with `en` and with `th` gives the same status, the same records and the same order, and the same bytes **except the values that are made anew for each answer:** `request_ref`, the `reference` of each origin, the page handle, and in the headers the publication handle.

- A good answer to the two read requests carries `DPT-Publication-Handle`. It is no key of the answer, so READ-1 stays closed. The website's server removes it.
- Every answer: `Cache-Control: no-store, private`; no compression, no cookie, one complete body with its length.

## 4. The order of the steps

One deadline for everything: 5,000 ms from the arrival of the request. **What each failure gives is in section 9,** not here.

| No. | Step |
|---|---|
| 1 | U03's limits for address, headers and cookie; the credential of the website's server |
| 2 | Session and places: U03's `admit` and `authorize` (2 at once per session, 8 in all, 30 reads in 60 seconds) |
| 3 | Body: at most 8,192 bytes, read before it is parsed; U03's strict parser; the closed form of READ-1. **Only the form of an ID is different:** section 7 |
| 4 | Page handle, if there is one: section 5 |
| 5 | **Inside U03's database step** (`Broker.run`), with its connection: |
| 5a | `list_page` or `get_profile`. Nothing found: 404 |
| 5b | List with a page handle: the mark of the new page equals the one in the handle. **Before any row is used** |
| 5c | Choose the records that fit, build the answer, check its size: section 6 |
| 5d | Take the shared lock, in a statement of its own: section 8.2 |
| 5e | Note the number of section 8.1. Then `final_check` with the versions of all perfumes in the answer and of the extra one |
| 5f | Deadlines, reservation, start and body: sections 8.3 and 8.6. **No waiting from the end of 5e to the end of 5f** |
| 6 | The transaction ends, and with it the lock. U03 closes the connection. A new page handle becomes usable only if 5f succeeded |

**Why 5f lies inside the database step.** U03 closes the connection before `Broker.run` returns, and this may take up to 1,000 ms. The last look may be at most 100 ms old. In the trial, a slow close of 150 ms made every answer too old when it was sent after `Broker.run`; sent inside, it left. The code of U03 needs no change for this.

**The database step runs in a task of its own.** When a session ends, U03 cancels the task that runs this step. In the first try of the trial this also ended the request, and nobody got an answer. With a task of its own the request survives and answers 401.

**No second try.** READ-BUDGET-1 allows to repeat the last look or to throw the answer away. This service always throws it away. The visitor loads the page again.

**An answer without perfumes** has nothing to look at in 5e. The checks of the session and of the number stay.

## 5. Page handle

A random value of 43 characters. What it stands for stays in the memory of the service.

| Bound to | Compared with |
|---|---|
| Session, its generation, and the login | The session of the new request |
| Search text (as sent), page size, filter, order | The new request |
| Last ID shown, and U05's mark | The mark that comes with the new page (5b) |
| Version of the limits | A constant |
| Time | Less than 60,000 ms old, on the monotonic clock |

- **Every failure gives the same `invalid_request`,** also for an unknown value or one of another session.
- It may be used again within its 60 seconds, for example when the visitor reloads page 2. READ-1 does not ask for single use.
- At most 128 for each session. With 30 requests a minute and 60 seconds, at most 30 can live, so the limit is only a safety net: the 129th is refused with 503.
- A restart ends all of them. The handle of an ended session is useless, because step 2 refuses the session.

## 6. The two open points of READ-1

[[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]], section 8, leaves both to this plan.

### 6.1 The form of "not available"

**Chosen: the error `unavailable` with status 404.** The other form, `outcome: "unavailable"`, is never sent.

- READ-1 itself says "identical unavailable (proposed404), fixed body and privacy headers". Status and fixed body are properties of the error form.
- SUS-1, UP-01 gives a publication handle to every `ok` answer. The error form has none, so there is nothing to confirm and no question about it.
- One form less is one difference less that could show the cause.
- **The website needs no change.** Its reader treats both forms alike (C-09, P-07 and E-02 of the shared cases).

A list never gives "not available". An empty list is `ok` with no items.

### 6.2 A list that does not fit into 65,536 bytes

**Chosen: the page gets shorter, before anything is sent.** The service takes the longest run of complete records from the start of the page that fits. The review of revision 2 found this covered by READ-1 (Q20-2), **under these conditions, which are rules here:**

| No. | Rule |
|---|---|
| S1 | The complete, shorter page is chosen before the reservation. Nothing is cut after that |
| S2 | No incomplete record, no shortened credit, no partial JSON |
| S3 | The next page starts after the last record **sent** |
| S4 | `has_more` is true only because of an extra record that is itself visible by the same rule: the first one left out. It was read in the same statement |
| S5 | The last look covers the records sent **and** this extra record |
| S6 | If not even one permitted record fits: `temporarily_unavailable`. Never an empty page with a next page |

**One record always fits. This is calculated from the limits, not from an example:** every text has its greatest number of characters, every character its longest form in JSON (4 bytes; `"` and `\` 2 bytes; control characters are refused), every address 2,048 characters, each doubled, and all fixed parts their longest value.

| | At most | Limit |
|---|---:|---:|
| One list record without a source address; with one | 22,052; 30,240 | – |
| A whole page with one such record | 22,298; 30,486 | 65,536 |
| Records that fit in every case | 2 | – |
| A whole answer for a single perfume | 31,049 | 131,072 |

The building task calculates this again from its own constants (T20-05). S6 stays as a rule, for a defect or a later change of the limits.

**Examples, no proof** (invented values, without a source address): 20 records with ordinary texts have 28,263 bytes and fit. With credits of 1,024 Thai letters 8 of 20 fit; with every text at its limit in ordinary letters 3 of 20. The website's unchanged validator accepted all shortened pages.

## 7. What an answer contains

- **A malformed ID is answered like an unknown one:** 404, the same bytes except `request_ref`. All other mistakes in the form are 400. So the website can send every ID to the service, as SUS-1, LR-05 wants.
- **The four causes** malformed, unknown, hidden and no longer permitted cannot be told apart by status, headers or body. The malformed ID does not reach the database and is answered faster. That says nothing about any perfume. Times are measured, and no equal times are promised.
- **Spaces around a search text are removed once, before everything else,** and only the 25 characters that the website removes too (`trim` of ECMAScript: U+0009 to U+000D, U+0020, U+00A0, U+1680, U+2000 to U+200A, U+2028, U+2029, U+202F, U+205F, U+3000, U+FEFF). **Nothing is removed after the Unicode forms have been made equal.** 50 characters, for example `´` and `¨`, get a space at the edge only by that step; without this rule website and service would find different perfumes. Python's own `strip()` is not the same set: it removes five more characters and leaves U+FEFF.
- **Origin:** a new random `reference` for each field and answer; times with whole seconds and `Z`. A credit is never shortened.
- **What U05 returns is checked once more** against the limits of READ-1. A violation is a defect: 503, no repair. This also keeps D-01 to D-05 and X-15 to X-18 of the shared cases from being sent. A missing credit is already handled by U05 (its rules A2 and E4).

### The source address in a list

**READ-1 says two things:** for a list record "No source URLs", and for every origin "All required license notices must fit and be authorized, otherwise field unavailable". Revision 2 always left the address out. That was wrong: DPT-PLAN-019 counts the address as a possible part of the notice, because "The stored permission does not say whether naming the address is a duty".

**The rule now:** leaving out is allowed only if somebody has recorded that it is allowed.

| What the permission record says about this field | List and search | Single perfume |
|---|---|---|
| In a list, the source address may be left out | The record is shown, `source_url` is null, publisher, licence, licence address and credit are complete | Complete origin |
| It may not, **or nothing is said** | The name is not usable. **The perfume is excluded before paging:** no gap, not counted, no hint, not found by a search | Shown with its complete origin |
| Allowed for the name, but not for the brand | The perfume is shown; the brand is `unavailable` and cannot be found by a search for it | Complete origin of both, if E1 to E4 hold |

**What this means today.** The permission record of DPT-PLAN-018, section 3, has no place for this fact. So "nothing is said" is true for every perfume, and **list and search are always empty.** That is safe and useless.

**A material change of a merged contract is needed. This plan identifies it and does not make it:**

| Way | What changes | Effect |
|---|---|---|
| **A** (advice of the author) | READ-1, one rule: the origins in a list record may carry the source address | Nothing is left out, so no permission has to answer a new question. The website's validator and the shared cases C-02 to C-08 accept it already. The record still fits (6.2). DPT-PLAN-018 and -019 stay as they are |
| **B** | DPT-PLAN-018: one more fact for each field, "not allowed" unless recorded. DPT-PLAN-019: rule A4 and the statement of `list_page` | READ-1 stays. Somebody has to answer the question for each permission. Perfumes without that answer stay out of the list |

Each way needs an amendment text of its own, a review and the Owner's merge (workflow, section 3.4). It has to exist **before U06-NB is built, and before U05-NB is built,** because way B changes the statement of U05. Until then the rule above applies.

**This says nothing about any real source.** Whether a licence demands its address is decided with the permission, not here.

## 8. Rights and selection, the last look and the handing over

**The facts at the end, and who knows them:**

| Fact | From |
|---|---|
| Each perfume of the answer is unchanged and visible | The database, asked by `final_check` of U05 |
| Session, generation, login and credential are unchanged; the request is not cancelled | U03, inside each of its steps |
| No deadline has passed | U03 compares, U06 supplies |

### 8.1 The number for rights and selection

U03 calls such a number an epoch. An answer carries it from the reservation to the confirmation, and each of U03's steps compares it with the present one. Revision 2 left it empty, and with it a part of SUS-1, section 11, and of U03, sections 5B and 5C. **Now it is always filled.**

**The database decides what may be shown, not this number.** The number is how a decision of the database reaches U03's steps.

| Point | Rule |
|---|---|
| How many | One for each login: `catalogue:<login>`. Set to 1 with U03's `set_epoch` before the first answer |
| When it rises | By one, in the step in which a look (8.2 or 8.4) finds a perfume of an answer changed, hidden or ended |
| What that does | `set_epoch` ends in the same step every unfinished answer and every open handle of this login that carries an older number (U03, PH-10) |
| What an answer carries | The number noted directly **before** its last look was sent. If another request finds a change in between, the numbers differ, and the answer is not sent |
| After a restart | It starts at 1 again. All sessions, answers and handles are gone, so nothing old can match |

**A name that nobody has set refuses every answer** (trial of revision 2). So a forgotten first setting cannot open anything.

### 8.2 The last look with a lock

**The gap:** between the look and the handing over somebody could withdraw a permission. READ-BUDGET-1 allows 100 ms there. SUS-1, section 11, rule 3 wants more: every epoch unchanged **in the same step** as the handing over. Without help the service cannot know that.

**The help exists already.** Every change of a row in a table of `dpt` first takes the lock `1900147` and holds it until its transaction ends (migrations 005, 006 and 008; all 47 tables). This service takes the same lock in its **shared** form, before the last look, and keeps it until the step 5f is over. Readers do not hinder each other. The evidence rows of DPT-PLAN-018 lie outside `dpt`, but each one is written together with rows inside it, so the lock covers them too.

| When the change happens | Result |
|---|---|
| It is finished before the service has the lock | The look sees it. The number rises, the answer is thrown away |
| It is under way | The look waits, at most 1,000 ms (U03's limit), and then sees it. If the wait is too long: 503 |
| It starts after the look | **It waits** until the answer has been handed over. Then it is a change after the handing over: 8.4 |

- **Two statements on purpose.** In the accepted mode `READ COMMITTED` each statement sees what was finished when it started. With lock and look in one statement the look saw the old state (trial).
- **End dates** change nothing in the database and take no lock. They are covered by the deadline `rights` (8.3).
- **Price:** a writer waits until the reader's transaction has ended. In the trial a whole read, its closing and the next write took 28 ms together. The most is set by U03's limits: 3,000 ms for a statement, 2,000 ms for an idle transaction.
- **For the security reviewer:** contract U03 r7 lists this very lock as a risk (R-6): a login that holds it can stop every writer. This plan gives no new right; every login can take it today. But it makes its use part of the normal work.
- **Not covered:** an administrator who switches off the triggers. DPT-PLAN-019, section 4, has the same limit.

### 8.3 What U06 gives to U03's `reserve`

| Value | Content |
|---|---|
| `epochs` | The number of 8.1, noted in 5e |
| `t_gate` | The time directly after `final_check` has answered. U03 refuses when it is more than 100 ms old |
| `deadlines` | `request`: arrival + 5,000 ms. `rights`, only if there is an end date: **the time at which the check was sent,** plus (end date − time of the database), rounded down. `selection`: none, because selections have no end date (DPT-PLAN-019, section 4) |
| `request_ref` | The value of the header `DPT-Request-Ref` of this read |

### 8.4 After the handing over: the confirmation looks again

The merged [[Post_PR30_Principal_and_Authorization_Plan]] accepts that bytes cannot be called back: "Rights change after approved enqueue cannot retract bytes already sent". **That is no permission to confirm them later.** So the confirmation asks the database once more:

| No. | Step |
|---|---|
| C1 | **In memory only:** credential, session, form. Handle, session and `request_ref` together fit an open handle. If not: refused, **no database work, nothing is changed** (PH-6) |
| C2 | Wait until the read itself has closed its database connection (at most 1,000 ms, U03's limit). Then take one of the 2 and 8 places. It does not count as one of the 30 reads |
| C3 | New connection of the same login through U03: lock, then `final_check` with the versions that belong to this handle |
| C4 | **In one step, inside the transaction:** something changed: the number rises, and this ends the handle. Then U03's own `confirm`. The answer is `confirmed` only if U03 accepts **and** the look is at most 100 ms old |

- **U03's `confirm` stays as it is.** It reads only its own record (PH-7). The new look reaches it as a changed number, which is one of the events that U03 already knows.
- **If the look is not possible in time,** nothing is confirmed. The handle stays unchanged and ends by itself after at most 2,000 ms.
- **One confirmation at a time for each handle.** A second one at the same moment is refused at once.
- **The versions** (at most 21 for each answer, 16 handles in all) stay in the memory of the service, are never sent or logged, and go with the handle; U03's cleaning runs every second.
- **Why C2 waits:** in the trial a fast confirmation came while its own read was still closing its connection. With another read open at the same time there was no free place, and a good answer was refused. This wait is no queue in the sense of U03, AD-10: it is bound to one handle and ends with it.
- **Time in the trial:** 18 ms in the middle, 20 ms at most, without encryption and password to the database.

### 8.5 What this does not solve

| Open | State |
|---|---|
| A right is withdrawn **after** `confirmed` and before the website has written to the browser | SUS-1, UP-03 and UP-G1: BLOCKED. U07-B. No remaining time is offered for it here |
| The service learns of a change only when it looks. A handle of another answer stays open until then | Its own confirmation looks. It cannot succeed without that |
| The whole way with the finished U05, the real server and the real database in one run | **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED** |
| Is the lock with this number a sufficient epoch in the sense of SUS-1, and is its price acceptable? | **The independent security review of section 8 stays a condition before building** (section 14). Neither the author's trial nor the limit of 100 ms replaces it |

If that review finds the design not sufficient, building stays blocked until another design or a reviewed amendment exists.

### 8.6 Handing over in one step

SUS-1 r8, section 11, rule 3 demands that nothing waits between the last look at the conditions and the handing over to the server. The normal `await send(…)` of Uvicorn 0.54.0 may wait before it writes. In the trial it did: the session ended during the wait, and the complete answer left afterwards.

**Proposed way:** start the server's `send` by hand and let it run only until it would wait.

| What happens | Reported to U03 | What is known about the bytes |
|---|---|---|
| It runs to its end | `accepted` | Handed to the server. **Not:** received |
| It would wait; the call is ended | `would_block` | Nothing was written. The pinned server waits at one place only, before its first write |
| It raises | `raise` | **Unknown.** The service claims nothing |

What follows for the reader is in section 9.2.

- **Start and body follow each other without waiting.** So nothing can come between them. If the conditions fail between the two all the same, no byte of the body is handed over and the connection is closed.
- **It needs no change to the server and no access to its inner parts.** It does rest on how `send` is built. So a test compares the source of `send` with the reviewed one by SHA-256 and checks that there is only one waiting place. **A new version of the server stops the build until somebody has looked again.**
- **If the reader has gone,** the server takes the answer and drops it. U03's watcher ends such a request before. If it comes too late, nobody can confirm the handle, and it ends after 2,000 ms.
- **What was handed over and not yet read** stays in the server's memory and leaves even if the session ends now. The website must not use it: its confirmation fails. This is the known case C5 of SUS-1.
- The way itself is a proposal. It stays subject to the later technical verification.

## 9. Refusals

Fixed sentences and codes of READ-1, at most 512 bytes. No cause, no value, no ID.

### 9.1 Before the reservation

| Case | Code | Status |
|---|---|---|
| No session, ended session, no or wrong credential of the website's server | `authentication_required` | 401 |
| Perfume malformed, unknown, hidden, no longer permitted | `unavailable` | 404 |
| Form, page handle, unknown key, filter, order, compressed body, number or language missing or wrong | `invalid_request` | 400 |
| Body too large | `request_too_large` | 413 |
| Not `application/json` | `unsupported_media_type` | 415 |
| Unknown `schema` | `unsupported_version` | 406 |
| More than 30 reads in 60 seconds, **or no free place** | `rate_limited` | 429 |
| Time limit, database, login stopped by U03, changed since read, does not fit | `temporarily_unavailable` | 503 |

- **One difference to U03's code:** without a free place it says 503. READ-1 says "capacity429", U03's contract (AD-10) allows both. For the two read requests this plan follows READ-1.
- **Before a 404** the service asks U03 once more whether the session is still valid. If not: 401. A fault of the database gives 503 and never 404.

### 9.2 From the reservation to the confirmation

**One table for all late failures.** The states come from U03 r7, section 5B (T-1 to T-6 and the table O-PUB), and from SUS-1 r8, section 11, rules 3 and 4. If they and this table differ, they count.

| What happens | After the reservation, before the start | Between start and body | After the body, before the confirmation |
|---|---|---|---|
| Session ended; login or its credential changed | Lease `INVALIDATED`. **401** | Lease `INVALIDATED`. Connection closed, no body | Handle ended. Confirmation: 401 |
| Session reached its end by time | Lease `EXPIRED`. **401** | Lease `EXPIRED`. Connection closed, no body | Handle ended. Confirmation: 401 |
| Rights or selection changed: the number rose | Lease `INVALIDATED`. **503** | Lease `INVALIDATED`. Connection closed, no body | Handle ended. Confirmation: 503 |
| End date of a permission, deadline of the request, last look older than 100 ms | Lease `EXPIRED`. **503** | Lease `EXPIRED`. Connection closed, no body | End date and deadline: handle ended, confirmation 503. The age of the last look no longer counts |
| Reader gone, request cancelled | Lease `INVALIDATED`. Nobody to answer | Lease `INVALIDATED`. Connection closed | Handle ended |
| All places for handles are taken | Lease `REFUSED`. **503** before any byte | – | – |
| The server would wait | Lease `ABORTED`, handle ended. **503** as an answer of its own | Lease `ABORTED`, handle ended. Connection closed, no body | – |
| The server raises; unknown; time runs out around the call | Lease `ABORTED`, handle ended. **Connection closed, no second answer.** Delivery unknown | The same | – |

- **How 401 or 503 is chosen:** in the step that notices the failure, without waiting. Does U03 still accept this session? No: 401. Yes: 503. So an ended session wins over every other cause that is seen in the same step.
- **401 is never turned into 503.** Revision 2 did that before a 404 and in the confirmation.
- **After "would wait" at the start** nothing of the private answer exists outside, and "no further handoff is attempted for that lease" (SUS-1, rule 4). The refusal holds nothing private and does not belong to that lease. If the pinned server gets no answer at all, it writes a text of its own; the fixed refusal is better.
- **After "raises" at the start** the pinned server closes the connection and writes nothing more (trial).
- **SUS-1 does not say which event gives which code.** Rule 3 reads "`authentication_required` (or the 503 view for a fault)". The split in this table is the reading of this plan: Q20-4.

### 9.3 The confirmation

| What is presented | Answer | The handle |
|---|---|---|
| The right handle, session and `request_ref`, for the first time, nothing changed | 200 | Used up |
| The right handle with **another valid session** or **another `request_ref`** | 503 | **Unchanged. The right one still works afterwards** |
| The same for the second time; an unknown handle; a handle whose answer was not handed over; one that has ended | 503 | None |
| The session has ended | 401 | Ended by the end of the session |
| A perfume of the answer was changed, hidden or ended | 503 | Ended, with every older handle of the login |
| The look is not possible in time; no free place | 503 | Unchanged; ends by itself |
| No or wrong credential of the website's server | 401, before anything else | Unchanged |
| Wrong form | 400, 413, 415 or 406 | Unchanged |

The website handles every answer except 200 as SUS-1, UP-04 says: it throws the perfume data away and does not try again.

## 10. What has to change in U03's code

**Not in Draft [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), and not before its acceptance.** It is correct for what it describes.

| Part of U03 | Change by the building task |
|---|---|
| `app.py`, first check | Three exact paths may have a body. Today every body outside sign-in is refused |
| `app.py`, answers | An own answer class for reading: up to 65,536 and 131,072 bytes, handed over as in section 8.6. The class of U03 stays for its own routes |
| `admission.py`; `admit` in `primitive.py` | The missing place can be told apart from other failures. A second kind of `admit` for the confirmation: it takes a place, but does not count as a read and does not make the session last longer |
| `config.py`, start, first check of every request | The encrypted hop, below |
| All else in `primitive.py`; `broker.py`; `session.py` | **No change.** Both trials used them as published |

### The encrypted hop between website and service

The Owner chose P1: encryption between the website's server and the service, plus a credential inside it, and no plain fallback (Backend ADR r4, section 4.7). SUS-1 needs it for the confirmation. **The published code of U03 has neither, and no merged plan names a unit that builds it.**

**Proposed: the building task of U06-NB builds the service's side,** because there the first private value needs it. This is question P20-2.

**It covers every route of the service,** not only the new ones: sign-in start (both languages), callback, session status, end of the session, list, single perfume and confirmation. The session secret crosses this hop already at sign-in. **There is no unencrypted port at all,** also not for a health check. The service ends the encryption itself, because the trial showed the handing over there, and a helper program in front would leave a plain piece inside.

**The credential:**

| Moment | Rule |
|---|---|
| Made | 32 random bytes, by a step of its own that the Owner authorizes. For tests: invented, made by the test |
| Handed over | A file that can only be read, mounted for service and website. Never in the repository, the image, a command line, an environment listing or a log |
| Start | File missing, unreadable or of the wrong length: the service does not start |
| Each request | Compared in constant time, before session, body and database. Missing and wrong give the same 401 |
| Replaced | From this moment the old one is refused. Never two at once. Because this needs a restart, all sessions and handles end |
| Meaning | It names the website's server, never a person. Alone it gives no data |

**The certificate** comes from the local certificate authority, its key from a mounted file. Missing, unreadable or out of date: the service does not start. The other side checks name and authority; if that fails, the call fails.

**Who does what:**

| Work | U03 | U06-NB | U07-B |
|---|---|---|---|
| The service's side | Stays accepted for what it was accepted for | Builds it | – |
| Tests of the service's side | – | With a test client, invented certificate and credential. **This shows the service, not the website** | – |
| All tests of U03 again, with the hop switched on | The expected results stay the same. Only the way the test client connects may change, and each such change is listed | Runs them | – |
| The changed files of U03 | – | Hands them to an independent reviewer who runs them again, as line D-5 of stage D asks | – |
| The website's side: client, check of the certificate, no fallback | – | Hands over: address, names of headers, certificate authority, test client, the answers kept by T20-12 | Builds it |
| **The real website with the real service** | – | – | Tests it: T20-W10. Only this shows the whole hop |
| Real certificate and real credential | Stage O. **All its conditions stay,** each step with its own authorization | – | – |

If the Owner decides against this at P20-2, the service's side becomes a task of its own between U03 and U06-NB, with the same table. It has to exist before U06-NB is accepted and before stage O.

## 11. What U05 must deliver, and what the website needs

### 11.1 From U05: required

Checked against DPT-PLAN-019 r4. **U06-NB is not accepted if one of these is missing.** Lines I-1 to I-7 and I-9 make exact what that contract already says in its sections 3, 4 and 6. **Line I-8 needs the change of section 7.**

| No. | Requirement |
|---|---|
| I-1 | `list_page` returns the version of each perfume **and of the extra one,** if there is one. DPT-PLAN-019, section 4: the final check covers the perfumes of the answer "with the extra one of section 3". Without its version `has_more` cannot be checked |
| I-2 | The mark comes from the same statement as the rows |
| I-3 | The extra perfume passes the same rule for visibility as the others |
| I-4 | `get_profile` returns the version |
| I-5 | `final_check` takes 0 to 21 versions and returns: all unchanged and visible, or not; the earliest end date or none; the time of the database. **It also works in a later transaction and on another connection of the same login,** because the confirmation needs that |
| I-6 | `final_check` is one statement and does not take the lock itself. Section 8.2 says why |
| I-7 | Every value is complete and within the limits of READ-1. Every interruption is passed on, nothing is repeated |
| I-8 | The rule for the source address in a list (section 7) is part of the statement, before paging |
| I-9 | The search text is used as U06 hands it over: no removing of spaces after the Unicode forms have been made equal |

**A shorter page works with that:** the last look takes the versions of the records sent and of the first one left out, and the next page starts after any ID.

### 11.2 The open points of the website

The frontend work (IMP-WEB-05, session S8) keeps a list of open points for U07-B. It was read on 2026-12-26 at its local commit `e95dead51c09314f2ad831897d4b3ba6864b06bd`, file `2026-12-26_U07-B_Frontend_Open_Points.md`, not published at that time. Four of its points need this service:

| Point | What it says | Answer here | Left for U07-B |
|---|---|---|---|
| FB-05 | The website answers a malformed ID itself. SUS-1, LR-05 sends every ID to the service | **Agreed.** Section 7: like an unknown one, 404. T20-02 | To take out its own check: T20-W3 |
| FB-06 | The website shows five refusals as "temporarily unavailable" with status 200 | **Agreed for the service:** sections 9.1 to 9.3 keep the codes apart. T20-12 and T20-25 show code and status, not a page | To show them as SUS-1, section 9 says, for example 303 to the sign-in: T20-W2 to T20-W6 |
| FB-07 | The website's `ReadAdapter` has no place for session secret, `request_ref`, handle, a cancelled request, a time limit | **Answered:** section 3 (headers; the handle comes in `DPT-Publication-Handle`; `POST /v1/read/confirm`), 5,000 ms, and closing the connection means "cancelled". READ-1 does not change | To give the adapter these arguments and the handle as a result; when to confirm: T20-W7 to T20-W9 |
| FB-10 | Spaces are removed before the Unicode forms are made equal, never after | **Agreed.** Section 7 and I-9. T20-01 | Nothing. The website does it already |

**No point of that list contradicts this plan.** The others (FB-01 to FB-04, FB-08, FB-09, FB-11, FB-12) belong to U07-B alone.

## 12. The building task

Proposed ID **IMP-READ-02,** to be checked when it is assigned. One branch, one PR.

| Part | Content |
|---|---|
| `service/read/` | Requests, page handles, answers, number and lock, handing over, confirmation. One small module for each |
| U03's files | Section 10, nothing else |
| Tests | Section 13, without 13.1. Invented rows, throw-away database and certificates |

**Look first at what exists:** U03's strict parser, error texts, `new_request_ref`, watcher and test helpers; the shared cases in `web/tests/read-1-cases/`. **The shared cases are read from that folder, not copied:** the test container gets it read-only, and each file is compared with its SHA-256 in `cases.json`. All rules of DPT-PLAN-017, section 4.5 (X-15 to X-18) are kept.

## 13. Accepted when

**The sources decide, not this table.** For the late failures and the handles: U03 r7, sections 5B (O-PUB), 5C (PH-1 to PH-12) and 5E (P-1 to P-15); SUS-1 r8, section 11 and APP03-T48, T51 to T56, T68 to T70. For the answers: READ-1, READ-BUDGET-1 and the shared cases. If a row says less than its source, the source counts.

**This table decides the acceptance of U06-NB, and only that. No row waits for a page, a browser or a change of the website.** What only the website can show stands in 13.1. The line between the two is the one of SUS-1, LO-11: the real handing over through the server belongs to U06, "UP-01 to UP-05 in the pages, and UP-G1" to U07. Three of the tests named above speak of both sides: APP03-T48, T52 and T56. U06-NB shows their part inside the service, 13.1 has the rest.

**The integrated service decides, not the trials.** Every row is shown with the finished service: U03's real code, U05's real functions, a real throw-away database, the real server, encrypted. The last column says what the author has seen in a sketch. **It is no pass, and it replaces nothing.**

| No. | Must be shown | Author's sketch |
|---|---|---|
| T20-01 | Every rule for a request, each at its limit and one beyond: body 8,192 and 8,193 bytes, text 128 and 129 characters, 512 and 513 bytes, page size 0, 1, 20, 21, a number as text, `true`, `10.0`, unknown, missing and double keys, depth, order of the fields, media type, compression, version; number and language missing, wrong, double. `en` and `th` give the same answer as section 3 says, and only the values named there may differ. The 25 spaces and the 50 characters of section 7 give the same search as the website | In part: the two sets of characters |
| T20-02 | B-11 complete: malformed, unknown, hidden; also withdrawn, ended, another user's area. Same status, headers and body except `request_ref` | No |
| T20-03 | B-01 to B-12 through the service, with the IDs of the file, on a throw-away database | No |
| T20-04 | Page handle: each binding of section 5 changed alone gives 400; 59,999 ms works, 60,000 ms does not; a handle from an answer that was not handed over does not work | No |
| T20-05 | Shorter pages, S1 to S6: 65,536 bytes are sent, 65,537 are not; over all pages every record comes once, in order, without a gap. The greatest size is calculated from the constants and compared with a record built to that size. With limits lowered for the test, one record does not fit: 503 | In part: calculation, sizes, the website's validator |
| T20-06 | A change after reading (withdrawn, ended, conflict, also undone), **also of the extra perfume,** stops the answer | In part: a changed publisher |
| T20-07 | Last look 99 and 100 ms old: sent; 101 ms: not. End date 1 ms ahead: sent; now: not. A slow answer of the database makes the time shorter, never longer | In part: the limits |
| T20-08 | **Every cell of the table in 9.2,** plain and encrypted, lease, handle, bytes and answer each. The ordinary `await send` fails the same test. For "raises" and "unknown" the test claims nothing about delivered bytes | In part: ended session, deadline, would wait, raises |
| T20-09 | Closing the database connection takes 150 ms: the answer still leaves in time | Yes, with a stand-in for the connection |
| T20-10 | The source of the server's `send` is the reviewed one; another one stops the build | In part: the check, not the build |
| T20-11 | D-01 to D-05 and X-15 to X-18 are never sent, although the website accepts some of them; S-01: a missing credit gives an unavailable brand or a hidden perfume | No |
| T20-12 | **The form of the answers.** The finished service answers all three requests: lists (first, middle, last, shortened and empty page), single perfumes, confirmations, and **each of the eight codes of READ-1** where 9.1 to 9.3 give it. Bytes and status are kept. (a) The website's check, `web/src/read/validate.ts` from `main`, unchanged, accepts every good answer to the two read requests. (b) The same check accepts every refusal and returns **exactly the code** of 9.1 to 9.3. (c) The status is the one of these tables. (d) "Connection closed" is no answer; the test client notes that nothing complete arrived. **No page is opened, and nothing is said about what a visitor sees:** 13.1 | In part: shortened lists |
| T20-13 | 2, 8 and 30: the next one gets 429. After an error or a stop the place is free again. A confirmation takes a place and does not count among the 30 | No |
| T20-14 | **Confirmation, every row of 9.3:** the `request_ref` of the read works, once. Refused: a second time; another valid session; another `request_ref`; the number in the header instead of the body. **After each wrong try the handle is unchanged, and the right one still works.** Also: before the body, after an abort, after a cancel, after the end of the session, after 2,000 ms, after the read's connection is gone | In part: all but "before the body", "cancel" and the header |
| T20-15 | **The encrypted hop on every route of the service:** no plain port; credential wrong, missing and replaced, refused before session, body and database; each fault at the start of section 10; wrong certificate refused by the test client; the credential alone gives no data | No |
| T20-16 | No search text, ID, name, handle, number, version, mark, language, login or secret in a log or error text; the headers of section 3 on every answer | No |
| T20-17 | Reader gone, session ended, time limit, each while a statement runs: no late answer, connection not used again; an ended session gives 401 | In part: session ended between look and handing over |
| T20-18 | A released perfume with an invented note is not found by the name of the note (B-09) | No |
| T20-19 | All tests of U03 and U05 give their expected results, with the hop switched on. Every change of a test client is listed | No |
| T20-20 | **The tests notice a missing rule:** each check in sections 4, 5, 8 and 9 is left out once, also the lock, the first setting of the number and the look of the confirmation, and at least one test fails | In part: lock, look, number |
| T20-21 | 2,000 invented perfumes: full page and single perfume within the limits; times of the four causes of 404 measured, without a promise; time of a confirmation; longest wait of a writer | No |
| T20-22 | **Places for handles** (PH-3, PH-4, PH-8, PH-12): the 5th of a session and the 17th of all are refused before any byte; a place is free again in the same step as confirmation, end or abort; ended after 2,000 ms, and earlier at an earlier end date; the cleaning removes the versions too; after a restart nothing is left | In part: the 5th, 2,000 ms, end date, free places |
| T20-23 | **Rights and selection at the handing over:** a change finished before the lock, under way, and started after the look, each for: withdrawn, taken back, conflict opened and closed, publisher changed by hand. A write that starts after the look waits. Without the lock the test fails | In part: with U03's real connection code and a real database |
| T20-24 | **Rights and selection at the confirmation:** the same changes between handing over and confirmation, also undone; end date reached; another perfume changed: confirmed; database gone, lock not free for 1,000 ms: 503 and nothing confirmed | In part: the same way, without the database gone |
| T20-25 | **401 or 503,** each cause of 9.1 to 9.3 with a valid session and with one that ends at the same moment, also before a 404. No 401 becomes a 503 | In part |
| T20-26 | **Source address in a list:** (a) leaving out is recorded as allowed: in the list, `source_url` null, everything else complete; (b) recorded as not allowed, and (c) nothing recorded: not in the list, not found, no gap, right `has_more`, single perfume complete; (d) only the brand not allowed. After way A: the address stands in the list in all cases | **Not possible today:** the permission record has no such fact |
| T20-27 | **All orders:** P-1 to P-15 and APP03-T48 with the real handing over, the lock and a writer as a further party, under a controlled clock | No |
| T20-28 | **What U05 delivers,** I-1 to I-9: each one missing or wrong is noticed and gives 503, not a wrong answer | No |

Also: an independent functional review and a security review of the finished code.

**How T20-12 (a) and (b) are run:** the tests of the service write each answer into a file. The website's own test program reads the files, as `web/tests/read-1-cases.test.ts` does today with the shared cases. `web/` is read only. If its check refuses an answer, the service is wrong, or it is a finding; the check is not adapted.

### 13.1 What is carried forward to U07-B

**Required, not tested, and not dropped.** U07-B is accepted only with the real website and the real, accepted service, in English and Thai. Its own plan takes over every line. **U06-NB does not wait for any of them, and its acceptance shows none of them.**

| No. | What U07-B must show | Source | What U06-NB shows of it before | The website today |
|---|---|---|---|---|
| T20-W1 | A good answer becomes a page only after its confirmation | UP-02 | T20-12, T20-14 | Shows it; knows no confirmation |
| T20-W2 | `authentication_required`: 303 to the sign-in in the right language, or a view with 401. No hint about what was asked for | SUS-1, section 9 | T20-12, T20-25: 401 | "Temporarily unavailable", 200 |
| T20-W3 | `unavailable`: 307 to the fixed address, then the 404 page in the right language, the same for every cause. **The website asks the service for a malformed ID too** | SUS-1, section 9 and LR-05, with the merged amendment [[Post_PR30_SUS1_Amendment_LR08_Localized_404]], AC-404-1 to -12; H-1, H-2 | T20-02, T20-12: 404 | Answers a malformed ID itself |
| T20-W4 | `invalid_request`: a view with 400 | SUS-1, section 9 | T20-01, T20-04, T20-12: 400 | Own views, "expired" and "refused", 200 |
| T20-W5 | `request_too_large`, `unsupported_media_type`, `unsupported_version`, `rate_limited`: a view each with 413, 415, 406 and 429 | SUS-1, section 9 | T20-01, T20-12, T20-13: the four codes | "Temporarily unavailable", 200 |
| T20-W6 | `temporarily_unavailable`, time limit, service not reachable, **connection closed without a complete answer:** a view with 503. Never a part, an old page or an example | SUS-1, section 9; APP03-T15 | T20-08, T20-12: 503, or the closed connection | "Temporarily unavailable", 200 |
| T20-W7 | Any answer to a confirmation except 200: the data is thrown away, sign-in or 503 is shown, no second try under another identity. **No order of events shows an answer whose confirmation failed** | UP-04; APP03-T48 | T20-14, T20-24, T20-27: the service refuses | No confirmation |
| T20-W8 | The publication handle and the credential of the website's server stand in no answer to the browser and in no log of the website | APP03-T56; section 10 | T20-16: the logs of the service | Not there yet |
| T20-W9 | The visitor leaves: the website closes its request to the service, "best effort" | APP03-T52, LO-03 | T20-17: what the service does then | Not there yet |
| T20-W10 | The encrypted hop with the website's real client: check of name and authority, no fallback | Section 10 | T20-15, with a test client | Not there yet |
| T20-W11 | Nothing private goes to the browser after the session has ended or a right was withdrawn | UP-03, **UP-G1: BLOCKED** | Nothing. T20-23 and T20-24 end at the service | Not there yet |

- **Five shared cases change with it.** They list "temporarily unavailable" as the public result, "the website's rule of today". DPT-PLAN-017, section 4.3: if U07-B builds the views, "it changes these five expected public results in its own plan; the recorded answers stay". U06-NB does not touch them.
- **How a page of the website can answer with 400, 406, 413, 415, 429 or 503** is a question for the plan of U07-B. It is not answered here.
- The other points for U07-B, for example the check of an address before it becomes a link (D-04), stay where they are written.

## 14. When may it be built, and when may it be used?

**MC-2 is in force** since the merge of #61 and #62. This plan adds conditions and takes none away.

| | Build U06-NB: invented rows, throw-away database | Use: the first real perfume is shown |
|---|---|---|
| U05-NB | Accepted and on `main` (MC-2). That includes U03 stage D, U04-NB and DATA-04 | In operation |
| U03 | As above | Stage O complete |
| This plan | Merged; planning review; P20-1 and P20-2 answered | – |
| Source address in lists | The amendment of section 7, way A or B, merged | – |
| Security | Independent review of sections 4, 5, 8, 9 and 10 before the start, of the finished code before acceptance | Independent review of the live state |
| U07 | – (nothing in section 13 waits for it) | U07-B with sign-in, UP-G1, H-1 and H-2, and all of 13.1 |
| Permission, claims, identity | None. Invented rows only | For this record, as in DPT-PLAN-018 and DPT-PLAN-019 |
| Task | An exact task of the Owner | The Owner authorizes the first real perfume by name |

**Today none of the conditions for building is fulfilled except MC-2.**

## 15. The trials behind this plan

**Trials by the author, no acceptance evidence.** On the author's computer, in throw-away containers without a network connection to the outside. Invented data only. U03's published code at `21f73e90774f086e163f7de7d345725445820194` (copy) was used unchanged.

| | For revision 2 | For revision 3 |
|---|---|---|
| Question | Can the pinned server hand over without waiting? | Does the lock close the gap, and does the confirmation notice a change? |
| Real | U03's code, Uvicorn 0.54.0, h11 0.16.0, Python 3.14.11, real connections, plain and encrypted | U03's `Authority` and `Broker`, PostgreSQL 16.15, the project's migrations 001 to 008, and 009 from Draft #43 |
| Stand-ins | The binding of the login, the database connection, the last look | The binding of the login; no encryption and no password to the database, so also the check of the server's version; the sketches for DPT-PLAN-018 and -019; a test emitter instead of the server |
| Result | 20 of 20 expected results plain, 20 of 20 encrypted | 30 of 30, and 5 of 5 for the end of an answer on the real server, plain |

**Seen in the trial for revision 3:**

- **Revision 2 was wrong in substance.** A permission was withdrawn after the handing over, and the answer was still confirmed. With the number and the second look it was refused.
- Without the lock a write was finished between the look and the handing over, and the old answer left. The same at the confirmation. With the lock the writer waited both times.
- Lock and look in one statement do not work: the look saw the old state.
- A change of another perfume did not disturb. A write that lasted too long gave 503 after about 1,000 ms, and nothing was confirmed.
- A wrong session, a wrong `request_ref` and an unknown handle opened no database connection and left the handle usable.
- When the server raised at the start, the connection was closed without a second answer and without the server's own error text.

**Different from the plan:** the trial counted a confirmation among the 30 reads, because U03's code does that today; the counter was emptied between the cases.

**What the trials do not show:** the real server and the real database in one run; U05's finished functions; a running statement that is stopped; many requests at once; the hop with a credential; U07. **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED** until the building task shows it in the real path and somebody else accepts it.

| File, only on the author's computer | SHA-256 |
|---|---|
| r2: `one_step.py`, the way of handing over | `e1c04c54bb5b51fec87ad58e4d991c0b455fa01859184a2aa06f8cecb99ade95` |
| r2: `run.py` | `b847ded66153cf176a1d8beadc1fcdc8d6b448982a6ee5fedeb15ac273df1ce7` |
| r2: `size.py` | `acde49db2b28439a7e988df0b6a959c47ae0aec9b35eab02df33af3b4af65bbf` |
| Source of the server's `send`, as read in the trial | `2c614ef72da05d8260c1c25967c61de767dc56c03d9203074737dca472e06117` |
| r3: `rights.py`, number, lock and confirmation | `c76c9c2cf6aae35845ed23ec861ba8a0ee55ebf02caeace468c3ebd9c05f1b3f` |
| r3: `setup.py`, the database for it | `98e47252fcb79b43162caa3b23739427500fbb6a14ea0824355dc118d1cc5d75` |
| r3: `ends.py`, the end of an answer on the real server | `794e33a956adbb520611283bf56f68be8684884ad4b6a82f458e9cdc77675048` |
| r3: `bound.py`, the greatest size | `4a92ba478558a918f5f0d81965e9ebd0b0e7c774cd281f8b7d5423bb686cdc7f` |
| r3: `spaces.mjs`, the spaces | `ecbb69cf057cb2cc00d1a51c2342190537c8ff000cef056169161738b9a93f0d` |

**Handing over in one step,** so that a reviewer can judge it without the file:

```python
def one_step(send):
    def enqueue(kind, payload):
        if kind == "start":
            msg = {"type": "http.response.start", "status": payload["status"], "headers": payload["headers"]}
        else:
            msg = {"type": "http.response.body", "body": payload, "more_body": False}
        step = send(msg)
        try:
            step.send(None)            # runs to the end, or to the first place where the server would wait
        except StopIteration:
            return "accepted"
        step.close()                   # it wanted to wait: the pinned server waits only before it writes
        return "would_block"
    return enqueue
```

**Last look and step,** shortened from `rights.py`:

```python
await conn.execute("SELECT pg_catalog.pg_advisory_xact_lock_shared(1900147)")
sent, number = clock.now_ms(), authority.epochs[name]
same, ends_in_ms = await final_check(conn, versions)       # a new statement: sees all that was finished before the lock
now = clock.now_ms()
if not same:
    authority.set_epoch(name, authority.epochs[name] + 1)  # ends unfinished answers and open handles with an older number
    return
# from here to the end of emit_body: no await
handle = authority.reserve(lease, epochs={name: number}, t_gate=now, deadlines=..., request_ref=read_ref)
authority.emit_start(lease, enqueue, ...)
authority.emit_body(lease, enqueue, body)
```

## 16. What stays open for others

| Open | Who |
|---|---|
| The amendment for the source address in lists | An own planning text for way A, which the reviewer advises too (Q20-7): DPT-PLAN-021, proposed. The Owner decides |
| UP-G1: the website hands nothing to the browser after the session has ended or a right was withdrawn | U07-B, own trial with an own permission |
| When the website confirms, and that it uses nothing before; what a visitor sees for each refusal | U07-B: 13.1 |
| The website's side of the encrypted hop, and the test of the whole hop | U07-B |
| LO-G1: stopping a statement, in the whole path | T19-14 and T20-17 |
| Notes, year, concentration | The later parts of U04 to U07 |

## 17. Questions

**For the planning reviewer: only Q20-6 is open,** and only for the split between service and website. The others were answered: Q20-2 and Q20-5 in revision 2, and revision 3 did not weaken them; Q20-1, Q20-3 and Q20-4 satisfied as planning in revision 3, with the security review still to come; Q20-7 way A, as advice.

| No. | Question |
|---|---|
| Q20-1 | Does the order in sections 4 and 8 fulfil READ-1, READ-BUDGET-1 and SUS-1 r8, section 11, as far as a plan can? |
| Q20-3 | Is the rule for the source address in section 7 consistent with READ-1 and DPT-PLAN-019, and is the needed change named correctly? |
| Q20-4 | Do number, lock and the look of the confirmation (8.1 to 8.4) keep the epoch conditions of U03 and SUS-1? Is the split between 401 and 503 in 9.2 a permitted reading of rule 3? |
| Q20-6 | Can each row of section 13 be tested as written, and is a requirement of the sources missing? |
| Q20-7 | Way A or way B in section 7: which one should the amendment propose? Advice only, the Owner decides |

**For the security reviewer,** before building: sections 4, 5, 8, 9 and 10. Above all: is the handing over a "controlled enqueue" in the sense of SUS-1, and is a check of the server's source enough to rely on it? Are number and lock a sufficient epoch, and is the use of the lock of R-6 acceptable?

**For the Owner, after the planning review:**

| No. | Question |
|---|---|
| P20-1 | Accept this contract, with the decisions in sections 6 to 9? |
| P20-2 | Shall the building task of U06-NB also build the service's side of the encrypted hop, as section 10 describes it? |

## 18. Revisions

| Revision | Date | Change |
|---|---|---|
| r1 | 2026-12-26 | First version, `0d1551b905aadfad9b182a89bb6df016828c029d`. Never sent to a reviewer |
| r2 | 2026-12-26 | `8c52488e99a928cbedb653d0c7226d08911a55ee`. Two quotes corrected by the author. Reviewed: `CHANGES REQUIRED` |
| r3 | 2026-12-26 | `35204631156e1db6e3c10ce6625f0d2ee5c28c2e`. The seven findings, below. Reviewed: all seven closed, `CHANGES REQUIRED` for one new finding |
| r4 | 2026-12-26 | F20-R3-01, below. Not reviewed |

**F20-R3-01, MEDIUM. Answered is not closed; the reviewer decides that.**

| What was wrong in r3 | Now |
|---|---|
| T20-12 asked that the website "shows the listed result for every refusal". It meant the results that the shared cases list for today's website, but did not say so. These are the results that U07-B has to change, and sections 10 and 11.2 give the pages to U07-B | T20-12 checks bytes, code and status of the service. The pages are T20-W1 to T20-W11 in 13.1, for U07-B |
| **Found by the author with it:** the sources named in section 13 mix the two sides in three more tests, APP03-T48, T52 and T56 | The part of the website is T20-W7, T20-W8 and T20-W9 |

**Changed places in r4:** the text before section 1; section 3, one sentence, and T20-01, because the reviewer pointed out that values made anew cannot be the same in two answers; section 10, two lines; 11.2, three lines; 12, one line; 13; 13.1, new; 14, one line; 16; 17; 18. **Sections 1, 2, 4 to 9, 11.1 and 15 are the same as in r3.**

**The seven findings on r2, closed by the reviewer as planning findings on 2026-12-26.** This is no proof of a running service. The database lock and SUS-1's gate stay open for the security review.

| Finding | What was wrong in r2 | Where it is answered |
|---|---|---|
| F20-01, HIGH | `epochs` stayed empty, and a withdrawn right did not stop a later confirmation | 8.1 to 8.5; C1 to C4; T20-23, T20-24; the security review stays a condition (14) |
| F20-02, MEDIUM | The confirmation had two possible numbers | 3; 8.4, C1; 9.3; T20-14 |
| F20-03, MEDIUM | The source address was always left out | 7; I-8; T20-26; a material change is named, not made; new condition in 14 |
| F20-04, MEDIUM | An ended session could become 503; an uncertain handing over was called "nothing written" | 8.6; 9.1 to 9.3; T20-08, T20-25 |
| F20-05, MEDIUM | The encrypted hop was only named | 10; T20-15, T20-19 |
| F20-06, MEDIUM | A needed value was only a "wish"; the table named the trials, not the sources; the greatest size came from an example | 6.2; 11.1; 13, with T20-22 to T20-28 |
| F20-07, LOW | "The language is not sent" | 3; T20-01 |

**Found by the author while correcting:** a fast confirmation can find no free place (8.4, C2); the end of a session also ended the request (4); U03's tests cannot stay completely unchanged when no plain port exists (10, T20-19); the points of the website are compared in 11.2.
