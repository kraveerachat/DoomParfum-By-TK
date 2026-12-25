---
id: DPT-PLAN-020-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-26
revision: r2
tags: [doomparfum, planning, service, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Read service for the name and the brand of a perfume (U06, first part)

**Planning only, revision 2.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-020_U06_Read_Service]]. Nothing here is in force before the Owner merges it. The merge starts no building task and allows no real perfume to be shown.

## 1. Goal

**The website can ask for a page of the list or for one perfume, and gets exactly one complete answer or one fixed refusal.** An answer leaves the service only if, at the moment it is handed over, the session is valid and each perfume in it may still be shown.

| Included | Not included |
|---|---|
| The two requests of READ-1, the page handle, the limits, the refusals | Which perfumes are visible, and the last look at them: U05 ([[DPT-PLAN-019_Read_Contract_Name_and_Brand]]) |
| The order of the steps, and the handing over of an answer | Session, sign-in, database connection: U03 |
| The confirmation request that the website needs (SUS-1, UP-02) | When the website uses it, and UP-G1: U07-B |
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
| `POST /v1/read/confirm` | `{"schema":"post30.confirm.request.v1","handle":…}` | 200, `{"schema":"post30.confirm.v1","confirmed":true}` |

**Why `POST` for reading:** a search text and an ID do not belong into an address, because addresses get into logs.

| Header from the website's server | Rule |
|---|---|
| `Cookie: __Host-dpt-session=…` | The session secret, as on U03's routes |
| `Authorization: Bearer …` | The credential of the website's server (section 10). It never stands for a user |
| `DPT-Request-Ref` | 22 characters of base64url, new for each call. The answer repeats it. SUS-1, SP-02 lets the website's server create it; READ-1's requests have no key for it |
| `Content-Type: application/json`, `Content-Length` | Both required |

- **The language of the visitor is not sent.** No answer depends on it.
- The answer carries `DPT-Publication-Handle` only with 200 on the first two requests. It is no key of the answer, so READ-1 stays closed. The website's server removes it.
- Every answer: `Cache-Control: no-store, private`; no compression, no cookie, one complete body with its length.

## 4. The order of the steps

One deadline for everything: 5,000 ms from the arrival of the request.

| No. | Step | If it fails |
|---|---|---|
| 1 | U03's limits for address, headers and cookie; the credential of the website's server | 400 or 401 |
| 2 | Session and places: U03's `admit` and `authorize` (2 at once per session, 8 in all, 30 in 60 seconds) | 401, 429 or 503 |
| 3 | Body: at most 8,192 bytes, read before it is parsed; U03's strict parser; the closed form of READ-1 | 413, 415, 406 or 400. **Only the form of an ID is different:** section 7 |
| 4 | Page handle, if there is one: section 5 | 400 |
| 5 | **Inside U03's database step** (`Broker.run`), with its connection: | |
| 5a | `list_page` or `get_profile` | 503; nothing found: 404 |
| 5b | List with a page handle: the mark of the new page equals the one in the handle. **Before any row is used** | 400, rows thrown away |
| 5c | Choose the records that fit, build the answer, check its size: section 6 | 503 |
| 5d | `final_check` with the versions of all perfumes in the answer and of the extra one | 503, answer thrown away |
| 5e | Deadlines, reservation, start and body: section 8. **No waiting from the end of 5d to the end of 5e** | 503, or the connection is closed |
| 6 | U03 closes the database connection. A new page handle becomes usable only if 5e succeeded | – |

**Why 5e lies inside the database step.** U03 closes the connection before `Broker.run` returns, and this may take up to 1,000 ms. The last look may be at most 100 ms old. In the trial, a slow close of 150 ms made every answer too old when it was sent after `Broker.run`; sent inside, it left. The code of U03 needs no change for this.

**No second try.** READ-BUDGET-1 allows to repeat the last look or to throw the answer away. This service always throws it away. The visitor loads the page again. A repeat would need its own limits and saves nothing in a service for one person.

**An answer without perfumes** has nothing to look at in 5d. The checks of the session stay.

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

**Chosen: the page gets shorter, before anything is sent.** The service takes the longest run of complete records from the start of the page that fits, sets `has_more` to true, and the page handle continues after the last record shown.

| Why this is no cutting | |
|---|---|
| READ-1: "0–20" items | The page size is an upper limit |
| READ-1: `has_more` only from "an additional independently authorized projected item" | It is the first record left out. It was read in the same statement, and the last look includes it |
| READ-1: "never a truncated success" | Every record in the answer is complete, and the answer says that more follows |

**What speaks against it.** The whole sentence of READ-1 is: "A failure to produce a bounded successful projection returns temporarily_unavailable, never a truncated success." Somebody can read it so that a page of the asked size that does not fit **is** such a failure. This plan reads it differently: the size is known before the answer is built, the shorter page is a bounded projection of its own, and only if that fails too is the answer 503. **Because both readings are possible, the reviewer is asked (Q20-2).** If the strict reading is right, the shorter page needs an amendment of READ-1, and until then the answer is 503.

**The alternative was 503.** Then a page with long credits could never be opened, and the visitor could do nothing about it.

**One record always fits,** so there is never an empty page with a next page. Measured with invented values:

| Content of each record | One record | 10 records | 20 records | Records on a page of 20 |
|---|---:|---:|---:|---:|
| Ordinary texts | 1,646 | 14,273 | 28,263 | 20 |
| Credit of 1,024 Thai letters | 7,662 | 74,433 | 148,583 | 8 |
| Every text at the limit of READ-1 | 18,200 | 179,813 | 359,343 | 3 |

Bytes of the whole answer. The website's unchanged validator accepted all shortened pages.

**A single perfume** has at most two of these fields filled and stays far below 131,072 bytes. If it did not fit: 503.

## 7. What an answer contains

- **A malformed ID is answered like an unknown one:** 404, the same bytes except `request_ref`. All other mistakes in the form are 400.
- **The four causes** malformed, unknown, hidden and no longer permitted cannot be told apart by status, headers or body. The malformed ID does not reach the database and is answered faster. That says nothing about any perfume. Times are measured, and no equal times are promised.
- **Origin:** a new random `reference` for each field and answer; times with whole seconds and `Z`. A credit is never shortened.
- **What U05 returns is checked once more** against the limits of READ-1. A violation is a defect: 503, no repair. This also keeps D-01 to D-05 and X-15 to X-18 of the shared cases from being sent. A missing credit is already handled by U05 (its rules A2 and E4).

### Found: READ-1 says two things about the source address in a list

| Place in READ-1 | Text |
|---|---|
| `Post30CatalogueItem.v1` | "No source URLs" |
| `Post30Provenance.v1`, used by the same fields | `source_url`: "authorized safe HTTPS attribution URL or null" |

The shared cases C-02 to C-08 have a source address in list items, and nobody has noticed the difference so far. **Proposed: in a list `source_url` is always null.** The special rule for list items wins, null is allowed by both texts, and the website accepts it. Publisher, licence name, licence address and credit stay. The page of the perfume shows the source address. The shared cases stay correct as tests of the website, because its validator may accept more than this service sends. **For the reviewer:** Q20-3. If a licence demands the source address beside every mention, this proposal is wrong.

## 8. The last look and the handing over

**The three facts at the end, and who knows them:**

| Fact | From |
|---|---|
| Each perfume of the answer is unchanged and visible | `final_check` of U05 |
| Session, generation, login and credential are unchanged; the request is not cancelled | U03, inside each of its steps |
| No deadline has passed | U03 compares, U06 supplies |

**What U06 gives to U03's `reserve`:**

| Value | Content |
|---|---|
| `t_gate` | The time directly after `final_check` has answered. U03 refuses when it is more than 100 ms old |
| `deadlines` | `request`: arrival + 5,000 ms. `rights`, only if there is an end date: **the time at which the check was sent,** plus (end date − time of the database), rounded down. `selection`: none, because U05 has none |
| `epochs` | **Empty** |

**Why `epochs` stays empty.** This is the point that DPT-PLAN-019 left open. U03 compares each named mark with a value in the memory of the service. The mark of the catalogue lives in the database, and a change there reaches this memory only when somebody asks. A name that nobody has set refuses every answer (trial). A name that is set to the last mark seen would add no safety, because each answer has its own last look, and it would refuse good answers when two requests overlap with a write. **What this does not cover:** a permission withdrawn after the handing over, before the website has confirmed (at most 2,000 ms). The merged [[Post_PR30_Principal_and_Authorization_Plan]] accepts it: "Rights change after approved enqueue cannot retract bytes already sent". READ-BUDGET-1 says the same in other words. The end of a session is covered, because U03 ends the handle in the same step.

**Handing over in one step.** SUS-1 r8, section 11, rule 3 demands that nothing waits between the last look at the conditions and the handing over to the server. The normal `await send(…)` of Uvicorn 0.54.0 may wait before it writes. In the trial it did: the session ended during the wait, and the complete answer left afterwards.

**Proposed way:** start the server's `send` by hand and let it run only until it would wait.

| What happens | Result for U03 | Then |
|---|---|---|
| It runs to its end | `accepted` | Next step |
| It would wait | `would_block`; the call is ended. The pinned server waits at one place only, before its first write, so nothing has been written | Start: the fixed 503 follows in the ordinary way; it holds nothing private. Body: the connection is closed |
| It raises | Uncertain (U03: `raise`) | The connection is closed |

- **Start and body follow each other without waiting.** So nothing can come between them. If the conditions fail between the two all the same, no byte of the body is written and the connection is closed.
- **It needs no change to the server and no access to its inner parts.** It does rest on how `send` is built. So a test compares the source of `send` with the reviewed one by SHA-256 and checks that there is only one waiting place. **A new version of the server stops the build until somebody has looked again.**
- **"Accepted" means handed to the server, not received.** If the reader has gone, the server takes the answer and drops it. U03's watcher ends such a request before. If it comes too late, nobody can confirm the handle, and it ends after 2,000 ms.
- **What was handed over and not yet read** stays in the server's memory and leaves even if the session ends now. The website must not use it: its confirmation fails. This is the known case of SUS-1, not a new one.

**A 404** needs no reservation. Directly before it, U03's `commit` must still say that the session is valid, else 503.

## 9. Refusals

Fixed sentences and codes of READ-1, at most 512 bytes. No cause, no value, no ID.

| Case | Code | Status |
|---|---|---|
| No session, ended session, no or wrong credential of the website's server | `authentication_required` | 401 |
| Perfume malformed, unknown, hidden, no longer permitted | `unavailable` | 404 |
| Form, page handle, unknown key, filter, order, compressed body | `invalid_request` | 400 |
| Body too large | `request_too_large` | 413 |
| Not `application/json` | `unsupported_media_type` | 415 |
| Unknown `schema` | `unsupported_version` | 406 |
| More than 30 requests in 60 seconds, **or no free place** | `rate_limited` | 429 |
| Time limit, database, changed since read, does not fit, cannot be handed over | `temporarily_unavailable` | 503 |

- **One difference to U03's code:** without a free place it says 503. READ-1 says "capacity429", U03's contract (AD-10) allows both. For the two read requests this plan follows READ-1.
- **The confirmation** has one refusal for every cause: 503. SUS-1, UP-04 lets the website handle every other answer alike.

## 10. What has to change in U03's code

**Not in Draft [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), and not before its acceptance.** It is correct for what it describes.

| Part of U03 | Change by the building task |
|---|---|
| `app.py`, first check | Three exact paths may have a body. Today every body outside sign-in is refused |
| `app.py`, answers | An own answer class for reading: up to 65,536 and 131,072 bytes, handed over as in section 8. The class of U03 stays for its own routes |
| `admission.py` | The missing place can be told apart from other failures |
| `config.py`, start | The encrypted hop, below |
| `primitive.py`, `broker.py`, `session.py` | **No change.** The trial used them as published |

### Found: nobody builds the encrypted hop

The Owner chose P1: encryption between the website's server and the service, plus a credential inside it, and no plain fallback (Backend ADR r4, section 4.7). SUS-1 needs it for the confirmation. **The published code of U03 has neither, and no merged plan names a unit that builds it.** The first private answer would cross this hop, and so does the session secret at sign-in.

**Proposed: it belongs to the building task of U06-NB,** with an own test part (T20-15), because there the first private value needs it. It must also exist before stage O of U03. The website's side of it belongs to U07-B. This is question P20-2.

## 11. Does U05 deliver what is needed?

Checked against DPT-PLAN-019 r4, sections 3, 4, 6 and 13. **No change of that contract is needed.**

| U06 needs | There |
|---|---|
| Rows, "one more exists", mark | `list_page`, one statement |
| A shorter page | Versions belong to single perfumes. The last look takes those of the records shown and of the first one left out. The next page starts after any ID |
| Last look on the same connection | `final_check`; the connection is open until 5e has ended |
| End date and time of the database | `Check` |
| Stopping | The functions pass every interruption on |

**One wish for the building task of U05, no change:** the version of the extra perfume must be part of `Page`, because section 4 there includes it in the last look.

## 12. The building task

Proposed ID **IMP-READ-02,** to be checked when it is assigned. One branch, one PR.

| Part | Content |
|---|---|
| `service/read/` | Requests, page handles, answers, handing over. One small module for each |
| U03's files | Section 10, nothing else |
| Tests | Section 13. Invented rows, throw-away database and certificates |

**Look first at what exists:** U03's strict parser, error texts, `new_request_ref`, watcher and test helpers; the shared cases in `web/tests/read-1-cases/`. **The shared cases are read from that folder, not copied:** the test container gets it read-only, and each file is compared with its SHA-256 in `cases.json`. All rules of DPT-PLAN-017, section 4.5 (X-15 to X-18) are kept.

## 13. Accepted when

"Yes" means: seen in the author's trial with a sketch. It is not a pass.

| No. | Must be shown | Trial |
|---|---|---|
| T20-01 | Every rule for a request, each at its limit and one beyond: body 8,192 and 8,193 bytes, text 128 and 129 characters, 512 and 513 bytes, page size 0, 1, 20, 21, a number as text, `true`, `10.0`, unknown, missing and double keys, depth, order of the fields, media type, compression, version | No |
| T20-02 | B-11 complete: malformed, unknown, hidden; also withdrawn, ended, another user's area. Same status, headers and body except `request_ref` | No |
| T20-03 | B-01 to B-12 through the service, with the IDs of the file, on a throw-away database | No |
| T20-04 | Page handle: each binding of section 5 changed alone gives 400; 59,999 ms works, 60,000 ms does not; a handle from an answer that was not handed over does not work | No |
| T20-05 | Shorter pages: 65,536 bytes are sent, 65,537 are not; over all pages every record comes once, in order, without a gap; the largest possible record fits | In part: sizes, and the website's validator |
| T20-06 | A change after reading (withdrawn, ended, conflict, also undone) stops the answer | No |
| T20-07 | Last look 99 and 100 ms old: sent; 101 ms: not. End date 1 ms ahead: sent; now: not. A slow answer of the database makes the time shorter, never longer | Yes, except the last sentence |
| T20-08 | Handing over, plain and encrypted: with unread answers in front nothing is written and the 503 follows; session ended before the start, and between start and body; the ordinary `await send` fails the same test | Yes |
| T20-09 | Closing the database connection takes 150 ms: the answer still leaves in time | Yes, with a stand-in for the connection |
| T20-10 | The source of the server's `send` is the reviewed one; another one stops the build | In part: the check, not the build |
| T20-11 | D-01 to D-05 and X-15 to X-18 are never sent, although the website accepts some of them; S-01: a missing credit gives an unavailable brand or a hidden perfume | No |
| T20-12 | The website's unchanged reader accepts every good answer and shows the listed result for every refusal | In part: shortened lists |
| T20-13 | 2, 8 and 30: the next one gets 429. After an error or a stop the place is free again | No |
| T20-14 | Confirmation: works once; refused the second time, for another session or `request_ref`, after 2,000 ms, after the session ended, without the credential | In part: once and not twice |
| T20-15 | Encrypted hop: no plain connection; wrong, missing and replaced credential refused before anything else; wrong certificate refused by the website's side in the test; the credential alone gives no data | No |
| T20-16 | No search text, ID, name, handle, mark or secret in a log or error text; the headers of section 3 on every answer | No |
| T20-17 | **With U03's real connection code and a real database:** reader gone, session ended, time limit, each while a statement runs: no late answer, connection not used again | No |
| T20-18 | A released perfume with an invented note is not found by the name of the note (B-09) | No |
| T20-19 | All tests of U03 and U05 pass unchanged | No |
| T20-20 | **The tests notice a missing rule:** each check in sections 4, 5 and 8 is left out once, and at least one test fails | No |
| T20-21 | 2,000 invented perfumes: full page and single perfume within the limits; times of the four causes of 404 measured, without a promise | No |

Also: an independent functional review and a security review of the finished code.

## 14. When may it be built, and when may it be used?

**MC-2 is in force** since the merge of #61 and #62. This plan adds conditions and takes none away.

| | Build U06-NB: invented rows, throw-away database | Use: the first real perfume is shown |
|---|---|---|
| U05-NB | Accepted and on `main` (MC-2). That includes U03 stage D, U04-NB and DATA-04 | In operation |
| U03 | As above | Stage O complete |
| This plan | Merged; planning review; P20-1 and P20-2 answered | – |
| Security | Independent review of sections 4, 5, 8 and 10 before the start, of the finished code before acceptance | Independent review of the live state |
| U07 | – | U07-B with sign-in, UP-G1, H-1 and H-2 |
| Permission, claims, identity | None. Invented rows only | For this record, as in DPT-PLAN-018 and DPT-PLAN-019 |
| Task | An exact task of the Owner | The Owner authorizes the first real perfume by name |

**Today none of the conditions for building is fulfilled except MC-2.**

## 15. The trial behind this plan

**Author's trial, no acceptance evidence.** 2026-12-26, on the author's computer, in two throw-away containers without network; only the container's own loopback was used. The image was the existing test image of U03. Invented data only.

- **Unchanged and real:** U03's published code at `21f73e90774f086e163f7de7d345725445820194` (copy), Python 3.14.11, Uvicorn 0.54.0, h11 0.16.0, Starlette 1.10.0, FastAPI 0.165.0, real connections, plain and encrypted.
- **Stand-ins:** the binding of the login (U03's own test helper), the database connection, and the last look.
- **Result:** 20 of 20 expected results plain and 20 of 20 encrypted. In the control case the ordinary way of sending let an answer out after the session had ended, on both.
- **Seen beside it:** four good answers that nobody confirms fill the places of one session for 2 seconds; the fifth is refused. U07-B must confirm every answer that it takes.

| File, only on the author's computer | SHA-256 |
|---|---|
| `one_step.py`, the way of handing over | `e1c04c54bb5b51fec87ad58e4d991c0b455fa01859184a2aa06f8cecb99ade95` |
| `run.py` | `b847ded66153cf176a1d8beadc1fcdc8d6b448982a6ee5fedeb15ac273df1ce7` |
| `size.py` | `acde49db2b28439a7e988df0b6a959c47ae0aec9b35eab02df33af3b4af65bbf` |
| Source of the server's `send`, as read in the trial | `2c614ef72da05d8260c1c25967c61de767dc56c03d9203074737dca472e06117` |

**The way of handing over, in full,** so that a reviewer can judge it without the file:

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

**What the trial does not show:** a real database, a running statement that is stopped, two processes, many connections at once, U07. **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED** until the building task shows it in the real path and somebody else accepts it.

## 16. What stays open for others

| Open | Who |
|---|---|
| UP-G1: the website hands nothing to the browser after the session has ended | U07-B, own trial with an own permission |
| When the website confirms, and that it uses nothing before | U07-B |
| The website's side of the encrypted hop | U07-B |
| LO-G1: stopping a statement, in the whole path | T19-14 and T20-17 |
| Notes, year, concentration | The later parts of U04 to U07 |

## 17. Questions

**For the planning reviewer:**

| No. | Question |
|---|---|
| Q20-1 | Does the order in section 4 fulfil READ-1, READ-BUDGET-1 and SUS-1 r8, section 11, as far as a plan can? |
| Q20-2 | Are the two decisions in section 6 covered by the text of READ-1, or do they change it? |
| Q20-3 | Is `source_url: null` in lists the right reading of READ-1 (section 7)? |
| Q20-4 | Is an empty `epochs` right (section 8), or does a merged text demand a value? |
| Q20-5 | Does section 10 put the encrypted hop into the right task? |
| Q20-6 | Can each row of section 13 be tested as written? |

**For the security reviewer,** before building: sections 4, 5, 8 and 10. Above all: is the proposed handing over a "controlled enqueue" in the sense of SUS-1, and is a check of the server's source enough to rely on it?

**For the Owner, after the planning review:**

| No. | Question |
|---|---|
| P20-1 | Accept this contract, with the decisions in sections 6 and 7? |
| P20-2 | Shall the building task of U06-NB also build the service's side of the encrypted hop? |

## 18. Revisions

| Revision | Date | Change |
|---|---|---|
| r1 | 2026-12-26 | First version, `0d1551b905aadfad9b182a89bb6df016828c029d`. Never sent to a reviewer |
| r2 | 2026-12-26 | Found by the author when comparing the quotes with their sources: section 6.2 left out the half sentence of READ-1 that speaks against the shorter page; section 8 named the wrong source for a quote. The proposals and the tests are unchanged. Not reviewed |
