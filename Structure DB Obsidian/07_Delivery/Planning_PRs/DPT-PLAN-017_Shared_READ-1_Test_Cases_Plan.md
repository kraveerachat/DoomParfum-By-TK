---
id: DPT-PLAN-017-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-24
revision: r1
tags: [doomparfum, planning, read-contract, test-cases, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Shared READ-1 test cases for the website and the future read service

**Planning only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-017_Shared_READ-1_Test_Cases]]. Nothing here is in force before the Owner merges it.

## 1. Goal

The website already checks every answer it reads. The service that will send real answers (U06) does not exist yet and will be written in another language. **One set of recorded, invented answers, with the expected result for each, lets both sides be tested against the same thing.** A mistake then shows up in a test and not when both are connected.

This brings no real perfume closer by itself: U01 to U03 still decide that. It removes one piece of work from U06 and needs no database, no sign-in and no real data.

## 2. What exists, and the gap

| Exists on `main` | What it covers |
|---|---|
| [[Post_PR30_First_Readonly_Web_Slice_ADR]], "Strict proposed read transport" and the budget table | **The contract:** POST30-READ-1 and POST30-READ-BUDGET-1, accepted as a design (APP-05, APP-06, [[Post_PR30_Owner_Decision_Register]]) |
| [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]], sections 5 and 6 | How the website uses it, and the marking of invented records |
| `web/src/read/` | Contract types, strict validator, reader |
| `web/tests/read-contract.test.ts`, `catalogue-state.test.ts`, `mock-catalogue.test.ts` | About 30 kinds of refusal, request limits, public results, page states, search and paging of the mock |

**The gap:** these tests change a mock answer in TypeScript while they run. No recorded answer exists that a Python service could read, almost none carries the origin record that real data will have, and nothing lists the expected result for both sides.

**Not repeated here:** the contract text, the request limits, and the tests above. They stay as they are. If this plan and the contract differ, the contract is right.

## 3. The contract in short, for reading the cases

- **List answer:** up to 20 records, each with id, name, brand, concentration and year; whether more follow; a token for the next page. No total number.
- **Detail answer:** the requested fields in a fixed order, and four fixed statements: no matching, no confidence value, no evidence query, no image.
- **A field** is a value with its origin record, or `unknown`, or `unavailable`. **A note list is never complete:** it is `incomplete`, `unknown` or `unavailable`.
- **Error answer:** one of eight codes with its fixed sentence, and nothing else.
- **What a visitor's page can receive** (public result): `ok`, `unavailable`, `invalid_request` or `temporarily_unavailable`. A refused answer always becomes `temporarily_unavailable`, never a partial page.

### Five states that must not be mixed up

| State | Answer | Page today |
|---|---|---|
| Nothing released yet | `ok`, empty list, no search text | Empty catalogue |
| Search finds nothing | `ok`, empty list, with search text | No results |
| Record missing or hidden | `unavailable` | Not found, 404 |
| Next-page token old or foreign | `invalid_request` | Page expired |
| Service failed or answer refused | `temporarily_unavailable` | Temporarily unavailable |

**A failed service must never look like an empty catalogue.**

## 4. The recorded answers

60 answers, each with one expected public result, and 6 known differences (section 5). Unless stated otherwise: origin `live`, 10 records asked, all eight detail fields asked.

### Accepted

| No. | Answer | Result |
|---|---|---|
| C-01 | Empty list | `ok` |
| C-02 | One record with name and brand, the rest `unavailable` | `ok` |
| C-03 | Year `unknown`, brand `unavailable` | `ok` |
| C-04 | 20 of 20 asked, a next page follows | `ok` |
| C-05 | 2 of 10 asked, last page | `ok` |
| C-06 | Thai name and Thai house | `ok` |
| C-07 | Name of 256 characters, years 1000 and 9999, token of 1,024 characters | `ok` |
| C-08 | List answer of exactly 65,536 bytes | `ok` |
| C-09 | List with outcome `unavailable` | `unavailable` |
| P-01 | Detail page with all fields | `ok` |
| P-02 | Detail page with name and brand only. **This is what the first real perfume will look like** | `ok` |
| P-03 | Empty `incomplete` note list, and one `unknown` | `ok`. It means "not known", never "has no notes" |
| P-04 | Two of eight fields asked | `ok` |
| P-05 | Name `unavailable` | `ok` |
| P-06 | Four note lists of 64 | `ok` |
| P-07 | Outcome `unavailable` | `unavailable` |

### Errors

| No. | Answer | Result |
|---|---|---|
| E-01 to E-08 | The eight codes, in the order of the contract, each with its sentence | `unavailable` and `invalid_request` as themselves; the other six `temporarily_unavailable` |
| E-09 | Known code with another sentence | `temporarily_unavailable` |
| E-10 | An additional detail beside the code | `temporarily_unavailable` |

### Refused: always `temporarily_unavailable`

| No. | List answer | No. | List or detail answer |
|---|---|---|---|
| X-01 | 21 records, 20 asked | X-18 | Empty page that announces a next page |
| X-02 | 11 records, 10 asked | X-19 | The same key twice |
| X-03 | 65,537 bytes | X-20 | Text cut off |
| X-04 | Unknown key (`total`) | X-21 | Year as text |
| X-05 | Another version | X-22 | Year as `true` |
| X-06 | Key missing | X-23 | Source link with `http` |
| X-07 | Wrong operation | X-24 | Name of 257 characters |
| X-08 | Data beside `unavailable` | Y-01 | Detail of another record |
| X-09 | Record without a usable name | Y-02 | Fields in another order |
| X-10 | Value without origin record | Y-03 | One field missing |
| X-11 to X-13 | Origin without publisher, review date or permission date | Y-04 | Note list marked as complete |
| X-14 | Record marked as invented, in `live` | Y-05, Y-06 | A matching value; a confidence value |
| X-15 | The same record twice | Y-07, Y-08 | Evidence items; an image |
| X-16 | More records, no token | Y-09 | 65 notes in one list |
| X-17 | Token, but no more records | Y-10 | Missing note list with the wrong closing mark |

For U06, "refused" means: **the service never sends it.**

## 5. Known differences: the contract refuses, the website accepts today

Found while preparing this plan. They are recorded, not repaired: the website's validator is not changed by this task.

| No. | Answer | Who must take care |
|---|---|---|
| D-01 | Records not in ascending order of id | U06 |
| D-02 | Impossible date, `2026-13-45T99:99:99Z` | U06 |
| D-03 | Year written as `2016.0` | U06 |
| D-04 | Source link `https:example.test/a`, without the two slashes. On a page served with `https` it would lead back to our own website | **U06, and U07-B before a real link is shown** |
| D-05 | Error answer over 512 bytes, filled with spaces | U06 |
| D-06 | Required licence or credit is empty. READ-1 allows an empty value, because only the service knows what is required | U06, before sending |

The set holds these six with two results: `contract: refuse` and `website today: accept`. If the website becomes stricter later, its test shows it at once.

**One more, without a case:** the service's own JSON reader (Draft #43) counts fewer parts than the contract does. It matters only if U06 uses it to check its own answers. #43 is not changed here.

## 6. Behaviour: one small invented catalogue

24 records, three houses. The names begin with `Invented Sample 01` to `24`, the houses are `Example House North`, `Example House South` and `บ้านตัวอย่างทดสอบ`. **22 are listed;** no. 23 has no usable name, no. 24 is hidden. No. 5 has no brand. The three houses take turns. After the number each name has one of twelve endings, used twice in this order: `Lantern`, `Lantern`, `lantern`, `Harbour`, `Harbour`, `Meadow 100%`, `Meadow_Road`, `ตัวอย่างโคมไฟ`, `ตัวอย่างสวน`, `Café Row` (stored with a separate accent), `Quiet Hall`, `Ｗｉｄｅ Gate` (stored with wide letters).

| No. | Request | Expected |
|---|---|---|
| B-01 | Browse, 10 per page | 10, 10, 2; every record once, ascending ids |
| B-02 | Browse, 11 per page | 11, 11, and **no** announcement of a third page |
| B-03 | Empty catalogue | `ok`, empty |
| B-04 | `LANTERN` | 6: no. 1, 2, 3, 13, 14, 15 (large and small letters are equal) |
| B-05 | `house north` | 8, found by house name |
| B-06 | `โคมไฟ` | 2: no. 8, 20 |
| B-07 | `%` and `_` | 2 each: no. 6, 18 and no. 7, 19. These are ordinary characters, not wildcards |
| B-08 | `café` and `wide` | 2 (no. 10, 22) and 1 (no. 12), although the stored names use another Unicode form |
| B-09 | `Example note`, `zzz`, `.*` | None: `ok`, empty. Notes are not searched |
| B-10 | Token after 60 seconds, or with another search | `invalid_request` |
| B-11 | Detail of no. 24 (hidden), of an id that does not exist, and of a malformed id | **The same answer, byte for byte, except the request number** |
| B-12 | No. 23 | Not in the list, not counted, and no gap in the page |

**P17-1, one question for the Owner.** READ-1 says which fields are searched, but not how letters are compared. Proposed: exactly as in the mock today, that is part of a name, without regard to large and small letters, and with Unicode forms made equal (NFKC). The merge of this plan answers it with yes.

## 7. How the cases are stored

**Place:** `web/tests/read-1-cases/`. It is the only place that the present tests reach without any change to a build file, because the container of the website sees only `web/`. U06 decides in its own plan whether it reads this folder or takes a copy with a hash check.

- `cases.json`, the list: number, title, operation, origin, request, file, size, SHA-256, expected public result, and the rule of the contract it belongs to. For section 5: both results.
- `catalogue.json`: the small catalogue and B-01 to B-12.
- `answers/`: one file for each answer, exactly the bytes that would be sent. No template and no program that builds them, so that both languages read the same thing.
- `README.md`, half a page: what this is, and that everything is invented.

**Invented data only.** Ids `00000000-0000-4000-8000-…`, addresses only under `example.test`, `Example publisher`, `Example licence`. The origin records look like real ones because the contract demands it; `README.md` says that no review and no permission stands behind them. They never enter `web/src/`, a build or a database.

## 8. Who uses them

| Consumer | When | What it proves |
|---|---|---|
| **Website** | This task, IMP-READ-01 | The unchanged reader gives the listed result for all 66 answers; the page state is right for the five states of section 3; the website's text comparison finds the listed records |
| **Read service, U06** | Later, with its own plan | It accepts and refuses alike before sending, also D-01 to D-06; B-01 to B-12 with invented rows in a test database; the hidden record; the required credit |

**Left to the plan of U06, because no website test can answer it:**

1. "Not available" can be written in two ways, as an outcome or as an error code. The website treats both alike. U06 must use **one** for every cause; otherwise the difference tells that a record exists. Recommended: the error code, because the sign-in part already answers this way.
2. A page of 20 complete records with long credits can exceed 64 KiB: with credits of 300 characters only 19 fit. May the service then send fewer records and a next page, or must it fail? Ten records fit with a credit of 1,024 Latin characters (62 KB), but not with 1,024 Thai characters (144 KB).

## 9. The building task

**Proposed ID IMP-READ-01. Not created.** Branch `test/imp-read-01-shared-read-1-test-cases`, from the newest `main`, after the merge of this plan.

| Allowed | Not allowed |
|---|---|
| `web/tests/read-1-cases/**`, new | Anything in `web/src/`, existing tests, build and package files |
| `web/tests/read-1-cases.test.ts`, new | `service/`, `database/`, #43, #44 |
| Its own records | Files of IMP-WEB-05; real perfumes, houses or credits; a network or database connection |

**Dependencies:** only the merge of this plan. It shares no file with IMP-WEB-05 apart from the logs, so both can run side by side; whichever is merged second takes in `main` and repeats all tests. It waits for neither U01 to U05 nor a permission for data, and it replaces none of them.

### Acceptance

| No. | Criterion |
|---|---|
| T17-01 | Every listed file exists once, with the listed size and hash; no file is unlisted; every number is unique |
| T17-02 | All 66 answers give the listed website result, through the unchanged reader |
| T17-03 | Each of the six differences is tested with today's result and names the contract's result |
| T17-04 | B-03 to B-09 and B-12: the listed records are found with the website's own text comparison. B-01, B-02, B-10 and B-11 are only checked for completeness; their test belongs to U06, and the result says so |
| T17-05 | The five states of section 3 lead to five different page states |
| T17-06 | Counter-test: one changed byte, one wrong expected result and one unlisted file each make the test fail |
| T17-07 | No name matches the list of real houses in `web/src/mock/denylist.ts`, which is only read; no address outside `example.test` |
| T17-08 | All existing tests, type check, lint and the build in the container pass. No existing test is changed |
| T17-09 | The finished website contains nothing from the folder |
| T17-10 | The comparison with `main` shows only the allowed files |

**Stop and report** if an answer gives another result than listed, if a criterion needs a change in `web/src/`, or if a real name seems necessary. A result is never adjusted to make a test pass.

**Review:** a non-author reads the cases against the contract. No security review is needed, because no control is changed. No receipt exists before that.

## 10. What was tried for this plan

All 66 answers were built from invented data in a temporary folder outside the repository and read with an unchanged copy of the website's reader from `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4`: **66 of 66 as listed.** The search results of section 6 were computed in Node and in Python and are equal.

This was the author's trial. It is not the implementation, the files were not kept, and nothing of T17-01 to T17-10 is fulfilled. B-01, B-02 and B-10 to B-12 were not run.

## 11. Not part of this task

A service, a database, sign-in, a change of READ-1, repairs in the website, real data, matching, images, a new page. No gate, claim or permission changes: 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
