---
id: DPT-PLAN-030-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-01
revision: r1
tags: [doomparfum, planning, frontend, live-pages, read-service, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Live pages: connection, sign-in and honest errors (U07-B)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-030_U07-B_Live_Pages_Connection]]. In force only after an independent planning review, the Owner's answers in section 15 and the Owner's merge. It gives no permission to show a perfume, and it starts no code.

## 1. Goal

**A signed-in visitor opens the catalogue or one perfume and gets one complete, confirmed page, or an honest refusal with the right status.** In English and Thai, readable without JavaScript, in the design that is already approved.

| Inside | Outside |
|---|---|
| How a page asks the read service, confirms the answer and sends it | The read service itself: U06 ([[DPT-PLAN-020_Read_Service_Name_and_Brand]]) |
| Sign-in page, sign-in start, return, sign-out, as the website's side | Accounts, sessions, the provider: U03 |
| Every error view and the 404 | The mechanism for UP-G1. It stays **BLOCKED** (section 9) |
| Credits, dates, paging, texts | Notes, year, concentration, images: "Not available" |
| The live build without mock content | Personal lists, matching, images: U08 to U12 |

**What did not fit so far:** a page of Next.js 16.4.6 can answer only with 200, 307, 308, 404 or 500 (open point FB-13). SUS-1, section 9 asks for 303, 400, 404, 406, 413, 415, 429 and 503. Section 3 solves this.

**Numbers:** questions are P030 and Q030, tests T030, because "P30" already means another series in this project.

**Sources:** SUS-1 means [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] with [[Post_PR30_SUS1_Amendment_LR08_Localized_404]]. FB-01 to FB-17 are the open points of the website, `08_Operations/Handoffs/2026-12-26_U07-B_Frontend_Open_Points.md` in [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56).

## 2. Two parts

| Part | Content | Starts when |
|---|---|---|
| **U07-B1** | Everything on the website's side, tested with an **invented service** on one computer | This plan is merged, the Owner says yes to P030-3 and gives the task |
| **U07-B2** | The same website with the real, accepted service | U07-B1 is accepted, and the conditions in section 13 are fulfilled |

**U07-B1 needs a change of the dependency map.** Today the map allows for U07-B "Only the list of open points" ([[DPT-PLAN-015_U04_U07_Task_Proposals]], section 11). The change is called **MC-3,** is limited, and is a question of its own (P030-3):

| Edge in force | With MC-3 |
|---|---|
| U03, U06 → U07-B, building | **U07-B1** may be built without them. It uses an invented service, an invented certificate and invented sessions |
| U03, U06-NB, UP-G1, permission to show → U07-B, use | **Unchanged.** They are conditions of U07-B2 and of the first real perfume |

- MC-2 stays word for word. U07-B2 still waits until U06-NB is accepted and on `main`.
- **U07-B1 alone opens nothing:** no real value, no real account, no published address, no production. Its acceptance says nothing about the real service.
- **Why now:** the answers of the service are already fixed in two merged texts, READ-1 and DPT-PLAN-020. **The risk:** if U05 or U06 changes one of them while it is built, a part of U07-B1 has to be changed too.

## 3. The way of a page

**Chosen: the gate.** The address of a private page is a *route handler* and not a page. A route handler can send any status and notices when the visitor leaves.

| No. | Step | If it fails |
|---|---|---|
| G1 | Check method, address and form of the cookie. No cookie: no question to the service | 405, 404, 303 |
| G2 | Ask the service **once** | The view for its refusal (section 5) |
| G3 | **Draw the complete page,** nothing sent yet. The handler asks an inner address of the same process, and the ordinary React components draw it | 503 |
| G4 | Ask for the confirmation (UP-02) | Page and data are thrown away: 303 or 503 |
| G5 | Send status, headers and the complete page with its length | Connection closed |

- **Title and page come from one read** (FB-04, AC-404-10).
- **The visitor leaves:** the signal of the request ends the question to the service (FB-16, LO-03).
- **No second try,** not after G2 and not after G4 (UP-04).
- **Home, Notes, About and the sign-in page stay ordinary pages.** They ask nothing and hold nothing private.

### The inner address

| Rule | Reason |
|---|---|
| The data goes through the memory of the process, under a random key that is used once. It is removed when the page is drawn, also after an error | LO-05 and PC-07: nothing is kept after the request |
| Only the handler can open the inner address: a secret made at each start, checked in the proxy, and a key that must exist, checked in the page. From outside it is an unknown address, the same 404 as every other | One forgotten check opens nothing |
| The inner request gets no cookie, no address of the visitor and no query | The code of the sign-in return stays out (AT-15) |
| It goes to `127.0.0.1` only, and its answer must be complete, with status 200 and below a size limit | |
| One process. Two processes of one container do not share the memory | Starting more than one is refused |

**Times, start values, measured in U07-B1:** question 5,500 ms (the service has 5,000 and should answer first), drawing 1,000 ms, confirmation 2,500 ms. A handle lives 2,000 ms, so drawing has to be faster than that. The building task may change a value with a measurement in its note. It may not remove a limit.

### Why not another way

| Way | Why not |
|---|---|
| A page with `redirect()` and `notFound()` | The statuses are missing. A page has no signal when the visitor leaves |
| The proxy rewrites and sets the status | The status is lost, 200 arrives (trial, FB-13) |
| Error views at fixed addresses | The address changes; reloading does not try again |
| An own server around Next.js | Our image uses `standalone`, which cannot be used with it |
| Status 200 for every error view | Needs a weaker contract |

**Price of the gate:** two requests inside the process for each page, and a full load when a private page is opened, without the soft change of pages. The accepted appearance stays.

## 4. What the browser may do

| Rule | Reason |
|---|---|
| **Every link inside the live website is a plain link.** The framework's link asked the service twice in the trial, a plain one once | READ-BUDGET-1: 30 reads in 60 seconds. PC-04, PC-07 |
| The address of the page is given to the components by the server. A hook that reads it from the browser may be used only after the start | Otherwise React reports an error, because the page was drawn at the inner address (trial) |
| No component that runs in the browser gets a record. A test searches page and page data for an address that is not shown | FB-17, BJ-02 |
| No `experimental` routing option in `live` | APP03-T18, FB-12 |
| No proxy rewrite for a 404 | It adds a header that shows the difference (trial) |

## 5. Every answer and its view

| Service says | Visitor gets | Status |
|---|---|---:|
| Good answer, confirmed | The page | 200 |
| `authentication_required`, at the question or the confirmation | Forward to the sign-in page in the same language. Address and page do not say what was asked for | 303 |
| `unavailable` | The 404 page, section 6 | 404 |
| `invalid_request` for a page link that has ended | "This page is no longer available", with a way to the first page | 400 |
| `invalid_request` for a search or anything else | "This search was not accepted" in the list. "This request could not be processed" elsewhere. **Never the 404** (FB-15) | 400 |
| `request_too_large`, `unsupported_media_type`, `unsupported_version` | "This request could not be processed" | 413, 415, 406 |
| `rate_limited` | "Too many requests" | 429 |
| `temporarily_unavailable`, out of time, not reachable, broken or wrong answer, unknown code, a refused confirmation that is not 401 | "Temporarily unavailable" | 503 |

- SUS-1 leaves the choice between 303 and a view with 401 open. **303,** because a visitor then sees the sign-in at once.
- **The website's validator stays the judge of every answer.** What it refuses is 503.
- **Every ID goes to the service,** malformed ones too (LR-05, FB-05). Only an address that cannot be decoded is answered without it.
- The five shared cases that list "temporarily unavailable" as the public result get their new results in U07-B1, as DPT-PLAN-017, section 4.3 allows. The recorded answers stay.

## 6. The 404

The merged amendment chose option R: the address of a missing perfume answers 307 and sends the browser to one fixed address, which answers 404. It says itself: "If the live task finds a way to send no address at all, H-1 and H-2 are not needed."

**The gate is such a way.** In the trial the 404 stood at the address of the record, complete, in both languages and without JavaScript. Status, headers and page were the same for a missing, hidden and malformed record and for an unknown address, and the requested address appeared nowhere.

| Option | What the visitor sees | What it needs |
|---|---|---|
| **a. 404 at the address of the record** (advice) | One answer. Reloading tries the same perfume again | The text below, P030-2. H-1 and H-2 not needed |
| **b. 307 to the fixed address, sent by the gate** | Two answers, the address changes | A smaller change of LR-08, because the gate has no `redirect()` and no single root layout. H-1 and H-2 not needed |
| **c. As in force** | As b | H-1 and H-2, an eligible reviewer, and another solution for the other statuses |

**Option a is what SUS-1 r8 asked for in the first place.** R was chosen because the page itself could not do it.

### Text that comes into force with a yes to P030-2

It replaces these places of the merged amendment, section 5.1. **SUS-1 r8 is not edited.** Everything not named here stays, with section 10A, LR-01, LR-02, LR-04, LR-05, LR-07 and UP-G1.

| Place | Text |
|---|---|
| **Section 9, row `unavailable`** | The text of r8: localized not-found page, status **404,** at the requested address |
| **LR-03** | The text of r8. Added: the page is complete in the first answer, also without scripts |
| **LR-06** | The text of r8 |
| **LR-08** | The method is the gate of DPT-PLAN-030, section 3. Records and unknown addresses get the same drawn 404 page. No `experimental.*` routing option, no data access in the proxy, no list of records, no status 200, no redirect. **The live 404 remains BLOCKED** until SP-01 to SP-04 of section 10B, as amended here, have passed and the result is accepted. There is no silent fallback to LR-08-A or LR-08-C |
| **Section 10, option table, LR-08-B** | Not used. One root layout is no condition any more |
| **Section 10B, "Unknown records"** | The handler draws the 404 page after the service returned `unavailable` and before any output |
| **Section 10B, "Unknown routes"** | A handler for all remaining addresses draws the same page |
| **Section 10B, "Why this is still only a candidate"** | The gate was tried by the author with invented data. It is not demonstrated until SP-01 to SP-04 have passed and the result is accepted |
| **SP-01** | Unknown route and unknown record, English and Thai, JavaScript off: each returns 404 in the first response line, with the right `<html lang>`, visible content and the no-store headers |
| **SP-03** | The text of r8 |
| **SP-08** | A delayed answer of the service still gives a 404 in the first response line. Never a streamed 200, never a redirect |
| **Blocker rule** | Unchanged |
| **APP03-T10** | The text of r8 |
| **AC-404-1, -2, -4, -5, -7, -8** | "307, then 404" is read as "404". AC-404-4 compares all causes and the unknown route. AC-404-7: the address stays and Back returns to the page before. AC-404-8 falls away, because there are no fixed addresses |

**H-1 and H-2 are then withdrawn, not approved.** If the test for LR-06 finds the requested address in an answer, they are back, and the live 404 stays blocked.

## 7. Sign-in and sign-out

The service decides everything. The website passes on and shows (SUS-1, section 4A; service routes of U03 in [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), not accepted yet).

| Address | Method | What it does |
|---|---|---|
| `/sign-in`, `/th/sign-in` | GET, HEAD | A page with one form. Optional `return`: `home`, `explore`, `notes` or `about`. Creates nothing |
| `/sign-in/start`, `/th/sign-in/start` | POST only | Checks the origin, passes the form on, answers 303 to the provider |
| `/sign-in/callback` | GET only | Passes the return on. Good: a page "You are signed in" with a link, and it moves on by itself. Bad: "Sign-in could not be completed" |
| `/sign-out`, `/th/sign-out` | POST only | Ends the session in the service, then 303 to the sign-in page |

- **405 for every other method, `HEAD` and `OPTIONS` written out.** Next.js would otherwise run the GET handler for a HEAD and use up the sign-in (AT-04).
- **Cookies pass byte for byte.** The website reads from a request only the two `__Host-` cookies, forwards only these, and adds nothing (SP-04). A failed return never carries a cookie (AT-08).
- **The address of the provider** must be exactly the configured origin and path, else 503. `form-action` gets exactly this origin, only on the sign-in page.
- **The page after the return and its failure page hold no script at all** and send no `Referer` (AT-07, AT-15). Their address holds the code. No log of the website holds an address with its query.
- **Every failed return gives the same page with 401,** also when the service cannot be reached (AT-08: "one fixed" answer). A refused **start** gets its view from section 5: 400, 413, 429 or 503.
- **A perfume is never a return target.** The list is closed (AT-14). After signing in from a perfume the visitor is in the catalogue.
- **`settings` is not offered.** The first slice has no settings page. The Profile window gets "Sign in" or "Sign out". Whether a session cookie is present decides only which of the two is drawn (SP-05). `switch` (another account) is not offered either.
- **Sign-out clears the page links of this session** (FB-11).

**One contradiction in SUS-1, for the reviewer (Q030-4).** LO-07 wants the website to clear the cookie if the service cannot be reached. SP-04 says that clearing cookies "are produced by the service". **Proposed reading:** in this single case the website sends one fixed clearing header without a value. It answers 503 and says "Signed out on this device only". In all other cases SP-04 holds.

## 8. The list, the page and the credits

| Point | Rule |
|---|---|
| **Search** | A form with POST, then 303 to an address with a random page link. The search text is in no address. Without a session cookie: 303 to the sign-in, nothing stored |
| **Page link** (FB-11, BJ-06) | Bound to the session by a hash of its secret. At most 64 for each session and 2,048 in all, 10 minutes. Of another session: the same answer as an unknown one. The service's own handle inside ends after 60 seconds; then "This page is no longer available" |
| **Counting** (FB-14) | "Showing items 9 to 18" counts the records really shown. The page link carries the number |
| **Credits** (FB-01, FB-02, DPT-PLAN-021) | **Every differing credit of a shown value is shown,** on list, search and perfume: publisher, credit text, licence, and both addresses as links if they are there. Equal credits once. **If a demanded notice cannot be shown, the value is not shown.** DPT-PLAN-021 ([#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64)) is not merged. Until then a list carries no source address and READ-1 applies as written; afterwards the merged text counts, for T20-26 its section 4 |
| **Address before it becomes a link** | `https` only, a host, no user name, at most 2,048 signs. Otherwise the value is treated as one whose notice cannot be shown. Links open without `Referer` |
| **Note of changes** | READ-1 has no field for it. If a licence demands one, it has to stand in the credit text that is stored with the permission. **For U04-NB and the permission, not for the website** |
| **Dates of a brand** (FB-03) | **No dates for the brand.** The dates of the name keep their labels, and a line says that they are for the name |
| **About** | It stays public and asks nothing. So the line LT-23 stands with the data and not on About. That differs from section 6 of the task proposals |
| **"Mock" and the extra block** (FB-08) | Not in `live` |
| **Names** | As recorded, with their language mark, never translated |

## 9. UP-G1 stays blocked

After the confirmation the website still has to send the page. If the session ends in that moment, the page goes out all the same. UP-03 forbids it, and the gate does not solve it.

**What the gate changes:** before the first byte there is one complete page of known size. SUS-1 names as candidate M1 that "the service relays the UI server's completed, size-checked response". Until now no such response existed.

**Sketch of a trial, nothing selected:** the browser talks to the service, which passes the request on to the website. The website gives back the finished page and the handle. The service takes the last look and hands the page over in one step, as in DPT-PLAN-020, sections 8.2 and 8.6. The confirmation becomes part of that step.

| Question for the trial | |
|---|---|
| Does a page stay back if session, right or request ends at any point before the handing over? | APP03-T38, T75 |
| Which parts see the public address, and what does that do to section 2 of SUS-1? | Own review |
| How large is the largest page, and does one step still take it? | Measured in U07-B1 |

It touches service and website, so **both workstreams do it together, with a permission of its own** (P030-4 asks only whether it may be prepared as a text). SUS-1 asks for a "separately authorized spike". If no mechanism is shown, the live pages stay closed, whatever U07-B1 has reached.

**In U07-B1** the sending (G5) stands in one small module. If M1 is chosen later, only that module changes.

## 10. Build, secrets and the channel

| Part | Rule |
|---|---|
| **Third set of modules** | `web/tsconfig.live.json` and `web/src/live/`, in the way `nodata` has it. No mock text, no mock record, no list of references (FB-09, BJ-07). Checked on the finished build |
| **Shared parts first** | Components, styles and the approved texts are used again. A new component only where none fits: sign-in, credits, error view |
| **Client of the service** | One module for the server only. TLS with the given certificate authority and a check of the name. No plain connection, no redirect, no proxy, no fallback. Sizes are limited before parsing: 65,536 bytes for a list, 131,072 for a perfume, 512 for a refusal. `DPT-Request-Ref` is new for each question and compared with the answer |
| **Credential and certificate authority** | Two mounted files, read at the start. Missing, unreadable or of the wrong length: the website does not start. Never in the image, a log, an environment listing or the repository. Tests make their own |
| **Settings** | Address of the service, own public origin, origin of the provider. No default. One missing: no start |
| **Logs** | Status, kind of view, duration. No address of a record, no search text, no cookie, no handle, no credential |
| **The other two builds** | `mock` and `nodata` keep their behaviour. Their tests pass unchanged, or the difference is listed with its reason |
| **Package** | Next.js 16.4.6, as today. No new runtime package is planned |

## 11. Design and texts

The appearance stays as accepted (DPT-PLAN-012, DPT-PLAN-013). New are four things: the sign-in page, the two pages of the return, the error view, and the credits. They use the existing frame, type, colours and buttons. **No picture, no new colour, no new movement.**

The Owner approves appearance and words **before U07-B1 is accepted,** not now. Proposed words, English and Thai: [[DPT-PLAN-030_Live_Text_Owner_Table]] (P030-5).

## 12. The building task U07-B1

Proposed ID **IMP-WEB-06,** to be checked when it is assigned. One branch, one PR, base: `main` **after the merge of #56,** because it uses the modules of IMP-WEB-05 again. Own port, this computer only.

| No. | Step |
|---|---|
| 1 | Invented service: the 70 recorded answers of IMP-READ-01, every refusal of DPT-PLAN-020, section 9, confirmation, sign-in routes, TLS. Lies under `web/tests/`, never in an image |
| 2 | Third build, settings, start checks, client of the service |
| 3 | Gate, inner address, error views, 404 |
| 4 | List, search, page links, perfume, credits |
| 5 | Sign-in, return, sign-out, Profile window |
| 6 | Tests, measurement, preview for the Owner |

It may not touch `service/`, `database/` or the recorded answers. It may correct the known fault A08 in `web/e2e/helpers.ts`, a test helper.

### Tests, all SPECIFIED, NOT RUN

| No. | Shows | Takes from |
|---|---|---|
| T030-01 | Every row of section 5: status, language, complete page, English and Thai, also as the answer to the confirmation | T20-W2 to -W7, APP03-T15 |
| T030-02 | Connection cut, half an answer, wrong type, too large, slow, unknown key, wrong `request_ref`: 503, never a part | T20-W6 |
| T030-03 | 404: missing, hidden, malformed, denied, withdrawn, ended, unknown address, inner address. Section 10A. A difference put in on purpose is found | AC-404-1 to -12, APP03-T10, T34 |
| T030-04 | One question and one confirmation for each page, also with the title; no second try | AC-404-10 |
| T030-05 | No byte leaves before the confirmation. The confirmation is refused: nothing of the data is in the answer | T20-W1, -W7 |
| T030-06 | The visitor leaves during the question, the drawing, the confirmation: the question ends, the memory is empty | T20-W9, LO-03 |
| T030-07 | 60 requests at once with different sessions: no mixing. The memory is empty afterwards | APP03-T16 |
| T030-08 | The inner address from outside, with guessed headers, with a used key | Section 3 |
| T030-09 | Handle, credential and unshown addresses are in no answer, page data or log | T20-W8, FB-17, APP03-T56 |
| T030-10 | TLS: wrong name, wrong authority, out of date, plain service, redirect. Start with a missing file or setting | T20-W10 |
| T030-11 | Sign-in: all methods, origin, closed fields, sizes, cookies byte for byte, no cookie after a failure, wrong provider address | APP03-T14, T35, T36, T43, T45, T73 |
| T030-12 | The two pages of the return: no script, no `Referer`, no code in page or log | APP03-T40, T41 |
| T030-13 | Sign-out: order, cleared page links, service not reachable, Back shows nothing private. Chrome and Edge | APP03-T11, T13, T30 |
| T030-14 | Page link of another session, the 65th, after 60 seconds, after 10 minutes, after sign-out | BJ-06 |
| T030-15 | Counting after a page with 8 records | FB-14 |
| T030-16 | Credits: one, two different, none, unsafe address, missing demanded notice. List, search, perfume | FB-01, FB-02 |
| T030-17 | The finished build: no mock text or module, no `experimental` option, no address of the service, no framework link | BJ-07, APP03-T06, T09, T18 |
| T030-18 | Readable without JavaScript; no error in the console; every script has the nonce | AC-404-5, -11 |
| T030-19 | Keyboard, focus, axe, 375 and 1440 px, both languages | APP03-T17 |
| T030-20 | Duration and size: ordinary page, list with 20 records at their limits | Section 3, 9 |
| T030-21 | `mock` and `nodata`: their tests as before | |

**U07-B1 is accepted when** T030-01 to T030-21 pass, a technical reviewer who is not the author has read sections 3, 7 and 10 in the code and found nothing serious open, the Owner has accepted pages and words, one listener has heard the sign-in, an error page and the 404 once, the one receipt is written, and the Owner merges.

## 13. U07-B2 and the first real page

| Condition | For U07-B2 with invented rows | For the first real perfume |
|---|---|---|
| U07-B1 | Accepted, on `main` | The same |
| U03 | Stage D accepted | Stage O complete |
| U06-NB, with U04-NB and U05-NB | Accepted, on `main` (MC-2) | In operation |
| The encrypted hop | Service's side from U06-NB | Real certificate and credential, stage O |
| UP-G1 | – | Shown and accepted |
| 404 | – | SP-01 to SP-04 accepted |
| Security | – | Independent review of the live state |
| Permission, claims, identity | – | For this record, as in DPT-PLAN-018 and DPT-PLAN-019 |
| Task | An exact task of the Owner | The Owner authorizes the first real perfume by name |

**U07-B2 is accepted** with T20-W1 to T20-W11 of DPT-PLAN-020, section 13.1, the real website and the real service, English and Thai. **No test with the invented service replaces one of them.** T20-W11 needs UP-G1. U07-B stays open until then.

U07-B is name and brand only. U07 as a whole needs the notes too.

## 14. The trial behind this plan

Author's trial, 2026-12-26, one computer, Next.js 16.4.6 in the project's Docker image without network, invented data, invented service. **It is no acceptance evidence.**

| Looked at | Result |
|---|---|
| Statuses 200, 303, 400, 404, 406, 413, 415, 429, 503 with a complete page, both languages | As expected |
| 404 for seven kinds of address | The same bytes, except the nonce |
| One question, one confirmation for each page; the same when the page has a title | As expected |
| Own time limit; visitor leaves | Ended after about 1,010 ms (limit 1,000); after 262 ms |
| 60 requests at once | No mixing |
| Duration, middle / 95 % | Ordinary page about 4 / 6 ms; gate about 8 / 11 ms |
| Chrome, Edge, with and without JavaScript | Readable, no error in the last run |
| **All checks of the last run** | **55 of 55** |

**Three faults found on the way** are rules now: the proxy's rewrite adds a visible header; the address must come from the server; a framework link asks twice.

**Not tried:** the real service, the code of our website in this form, TLS, sign-in, sign-out, page links, credits, UP-G1, load, another browser. The sketch lies only on the author's computer.

## 15. Questions

### To the Owner

| No. | Question | Advice |
|---|---|---|
| **P030-1** | Accept the gate (section 3) as the way for private pages? | Yes |
| **P030-2** | May a missing perfume answer 404 at its own address, in place of the redirect (option a, text in section 6)? | Yes |
| **P030-3** | Accept MC-3: may U07-B1 be built now with an invented service, on this computer only? | Yes. It brings the website as far as it can come without U03 and U06 |
| **P030-4** | May the trial for UP-G1 be prepared as a text together with the core workstream? Running it needs another permission | Yes. It is the largest open risk for the live pages |
| **P030-5** | The words in the text table | Not now; before U07-B1 is accepted |

A no to P030-1 or P030-2 needs a new revision before the merge. A no to P030-3 leaves the plan valid; then U07-B1 waits for U06-NB.

### To the planning reviewer

| No. | Question |
|---|---|
| Q030-1 | Does the gate meet LR-03 to LR-06, UP-01, UP-02, UP-04, LO-03, LO-05 and PC-07 as a plan? |
| Q030-2 | Does the text in section 6 name every place that has to change, and nothing else? Is it right that H-1 and H-2 fall away? |
| Q030-3 | Does MC-3 loosen a condition without saying so? |
| Q030-4 | Section 7: is the reading of SP-04 and LO-07 right? Is a part of section 4A left out or changed? |
| Q030-5 | Does section 13 carry every line of T20-W1 to T20-W11, and does the plan say plainly that UP-G1 stays blocked? |
| Q030-6 | Do the credits fulfil the duty in DPT-PLAN-021, section 3? |

**Not part of the planning review:** the security of the inner address, the sign-in relay and the channel. That is for the technical reviewer.

## 16. What others get from here

| For | Point |
|---|---|
| **U03** | The website relays as in section 7. The form of the two cookies on the way to the browser is used as the service sends it. Nothing in U03 has to change for it |
| **U04-NB, permission** | A demanded note of changes has to be part of the stored credit text (section 8) |
| **U06-NB** | No new wish. The limit for a page in section 3 assumes its 5,000 ms |
| **UP-G1** | Section 9 |
| **U09, U11, U12** | Private pages and forms can go the same way. Each needs its own plan |

## 17. Revisions

| Revision | Date | Change |
|---|---|---|
| r1 | 2027-01-01 | First text |
