---
id: DPT-PLAN-017-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-25
revision: r3
tags: [doomparfum, planning, read-contract, test-cases, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Shared READ-1 test cases for the website and the future read service

**Planning only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-017_Shared_READ-1_Test_Cases]]. Nothing here is in force before the Owner merges it. Revision 2 answers the planner findings F17-01 to F17-05, revision 3 the findings F17-R2-01 and F17-R2-02; what changed is listed in [[DPT-PLAN-017_r2_Findings_Response]].

## 1. Goal

The website already checks every answer it reads. The service that will send real answers (U06) does not exist yet and will be written in another language. **One set of recorded, invented answers, with the expected result for each, lets both sides be tested against the same thing.** A mistake then shows up in a test and not when both are connected.

This brings no real perfume closer by itself: U01 to U03 still decide that. It removes one piece of work from U06 and needs no database, no sign-in and no real data.

## 2. What exists, and the gap

| Exists on `main` | What it covers |
|---|---|
| [[Post_PR30_First_Readonly_Web_Slice_ADR]], "Strict proposed read transport" and the budget table | **The contract:** POST30-READ-1 and POST30-READ-BUDGET-1, accepted as a design (APP-05, APP-06, [[Post_PR30_Owner_Decision_Register]]) |
| [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]], sections 5 and 6 | How the website uses it, its public results, and the marking of invented records |
| `web/src/read/` | Contract types, strict validator, reader |
| `web/tests/read-contract.test.ts`, `catalogue-state.test.ts`, `mock-catalogue.test.ts` | About 30 kinds of refusal, request limits, public results, page states, search and paging of the mock |

**The gap:** these tests change a mock answer in TypeScript while they run. No recorded answer exists that a Python service could read, almost none carries the origin record that real data will have, and nothing lists the expected result for both sides.

**Not repeated here:** the contract text, the request limits, and the tests above. They stay as they are. If this plan and the contract differ, the contract is right.

## 3. The contract in short, for reading the cases

- **List answer:** up to 20 records, each with id, name, brand, concentration and year; whether more follow; a token for the next page. No total number.
- **Detail answer:** the requested fields in a fixed order, and four fixed statements: no matching, no confidence value, no evidence query, no image.
- **A field** is a value with its origin record, or `unknown`, or `unavailable`. **A note list is never complete:** it is `incomplete`, `unknown` or `unavailable`.
- **Error answer:** one of eight codes with its fixed sentence, and nothing else.
- **Public result:** what the website's reader gives to a page: `ok`, `unavailable`, `invalid_request` or `temporarily_unavailable`. This is a rule of the website (DPT-PLAN-014), not a field of READ-1. A refused answer always becomes `temporarily_unavailable`, never a partial page.

### Five states that must not be mixed up

| State | Request | Public result | Page today | Case |
|---|---|---|---|---|
| Nothing released yet | List, no search text | `ok`, empty list | Empty catalogue | C-01 |
| Search finds nothing | List, with search text | `ok`, empty list | No results | C-10 |
| Record missing or hidden | Detail | `unavailable` | Not found, 404 | E-02, P-07 |
| Next-page token old or foreign | List, with token | `invalid_request` | Page expired | E-03 |
| Service failed or answer refused | Any | `temporarily_unavailable` | Temporarily unavailable | E-07, X-03 |

**A failed service must never look like an empty catalogue.** The first two states have the same answer; only the request tells them apart. A **list** with the result `unavailable` (C-09) shows the page "temporarily unavailable", because a list has no single record that could be missing.

## 4. The recorded answers

70 answers: 64 on which the contract, or an additional rule named here, and the website agree (this section), 5 known differences and 1 duty of the service (section 5).

### 4.1 How to read the tables

**Request.** Every case has a complete request. Unless the table says otherwise:

| Operation | Request |
|---|---|
| List (C, X, S-01; E except E-02 and E-11; D except D-05) | `query_text=""`, `filters={}`, `page_size=10`, `cursor=null`, `sort="canonical_id_asc"` |
| Detail (P, Y, E-02, E-11, D-05) | `profile_id` of record 1, all eight `projection_fields` in the order of the contract |

**Origin** is always `live`: a value carries the origin record that READ-1 demands. **One reason only:** each refused answer differs from an accepted one in exactly the point its row names, so that no other mistake can cause the refusal.

**Characters** are Unicode scalar values, not UTF-16 units. **Bytes** are the UTF-8 bytes of the whole file, without byte order mark and without a final line break. Cases at a size limit are filled with spaces after the last bracket. The list and detail cases among them contain Thai text, so that counting characters instead of bytes gives a wrong result.

**Three separate size limits** (READ-BUDGET-1, row "Response"). None replaces another:

| Answer | Limit | At the limit | One byte more |
|---|---:|---|---|
| List | 65,536 bytes | C-08 | X-03 |
| Detail | 131,072 bytes | P-08 | Y-11 |
| Error | 512 bytes | E-11 | D-05, a known difference |

**Basis** says how far the expected result is a rule of READ-1:

| Mark | Meaning |
|---|---|
| **R** | READ-1 or READ-BUDGET-1 says it in words. The row names the place |
| **F** | It follows from two statements of READ-1 read together; there is no sentence of its own |
| **Z** | **Additional rule, proposed here.** READ-1 does not say it. Section 4.5 |

Places in the contract: *Request* = `Post30CatalogueRequest` or `Post30ProfileRequest`; *Envelope*, *Page*, *Item*, *Profile*, *Field*, *Values*, *States*, *Origin*, *Error* = the rows of the same meaning; *Closed* = the paragraph "All objects are closed"; *Budget: …* = the row of the budget table.

### 4.2 Accepted

| No. | Answer | Request, if different | Result | Basis |
|---|---|---|---|---|
| C-01 | Empty list | | `ok` | R, Page: 0 to 20 items |
| C-02 | One record with name and brand, the rest `unavailable` | | `ok` | R, Item, States |
| C-03 | Year `unknown`, brand `unavailable` | | `ok` | R, States |
| C-04 | 20 records, a next page follows | `page_size=20` | `ok` | R, Page |
| C-05 | 2 records, no next page | | `ok` | R, Page |
| C-06 | Thai name and Thai house | | `ok` | R, Values |
| C-07 | Two records. Names: 256 characters of four bytes each, 1,024 bytes; and a short one. Years 1000 and 9999. Token of 1,024 ASCII characters | `page_size=2` | `ok` | R, Budget: Text, Page and cursor; Values |
| C-08 | List of exactly 65,536 bytes | | `ok` | R, Budget: Response |
| C-09 | List with outcome `unavailable`, `data` null | | `unavailable` | R, Envelope |
| C-10 | Empty list | `query_text="zzz"` | `ok` | R, Page |
| P-01 | Detail with a value in seven fields; `notes.general` is `unavailable` | | `ok` | R, Profile |
| P-02 | Name and brand only. **This is what the first real perfume will look like** | | `ok` | R, States |
| P-03 | Empty `incomplete` list in `notes.top`; `notes.heart` is `unknown` | | `ok`. It means "not known", never "has no notes" | R, States |
| P-04 | Two fields | `name`, `notes.base` | `ok` | R, Request |
| P-05 | Name `unavailable` | | `ok` | R, States |
| P-06 | Four note lists of 64, together 256 | | `ok` | R, Budget: Collections |
| P-07 | Outcome `unavailable`, `data` null | | `unavailable` | R, Envelope |
| P-08 | Detail of exactly 131,072 bytes | | `ok` | R, Budget: Response |

### 4.3 Errors

The form of the answer is a rule of READ-1. **The public result is the website's rule of today.** The accepted design for the live pages ([[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], section 9) gives sign-in, too large, wrong type, wrong version and too many requests a view of their own. If U07-B builds that, it changes these five expected public results in its own plan; the recorded answers stay.

| No. | Answer | Request, if different | Result | Basis |
|---|---|---|---|---|
| E-01 | `authentication_required` | | `temporarily_unavailable` | R, Error |
| E-02 | `unavailable` | Detail | `unavailable` | R, Error |
| E-03 | `invalid_request` | `cursor="token-1"` | `invalid_request` | R, Error |
| E-04 | `request_too_large` | | `temporarily_unavailable` | R, Error |
| E-05 | `unsupported_media_type` | | `temporarily_unavailable` | R, Error |
| E-06 | `unsupported_version` | | `temporarily_unavailable` | R, Error |
| E-07 | `temporarily_unavailable` | | `temporarily_unavailable` | R, Error |
| E-08 | `rate_limited` | | `temporarily_unavailable` | R, Error |
| E-09 | `invalid_request` with another sentence: refused | | `temporarily_unavailable` | R, "Unknown safe-code/message combinations are rejected" |
| E-10 | `invalid_request` with an additional key: refused | | `temporarily_unavailable` | R, Error: "Exactly" |
| E-11 | `unavailable`, exactly 512 bytes | Detail | `unavailable` | R, Budget: Response |

### 4.4 Refused: always `temporarily_unavailable`

| No. | List answer | Request, if different | Basis |
|---|---|---|---|
| X-01 | 21 records | `page_size=20` | R, Page: 0 to 20 items |
| X-02 | 11 records | `page_size=10` | F, Request `page_size` with Page |
| X-03 | 65,537 bytes | | R, Budget: Response |
| X-04 | Additional key `total` beside `data` | | R, Closed |
| X-05 | `schema` is `post30.read.response.v2` | | R, Closed: unknown versions |
| X-06 | Key `coverage` missing | | R, Closed |
| X-07 | `operation` is `profile` in a list answer | | R, Closed: wrong discriminator |
| X-08 | A page in `data` beside outcome `unavailable` | | R, Envelope: null otherwise |
| X-09 | Name `unavailable` | | R, Item: name must be usable |
| X-10 | Usable brand, `provenance` null | | R, States |
| X-11, X-12, X-13 | `publisher`, `reviewed_at`, `rights_checked_at` null | | R, Origin: these three have no "or null" |
| X-14 | Origin record of an invented record, `synthetic_fixture` | | R, Origin: one fixed `kind` |
| X-15 | Record 1 twice | | **Z** |
| X-16 | One record, `has_more` true, `next_cursor` null | `page_size=1` | **Z** |
| X-17 | One record, `has_more` false, `next_cursor` set | | **Z** |
| X-18 | Empty list, `has_more` true, `next_cursor` set | | **Z** |
| X-19 | Key `coverage` twice, with the same value | | R, Closed: duplicate keys |
| X-20 | The last ten bytes are missing | | R, Budget: Response, no truncation |
| X-21 | Year `"2016"`, as text | | R, Closed: no coercion; Values |
| X-22 | Year `true` | | R, Closed: booleans as integers |
| X-23 | `source_url` begins with `http:` | | R, Origin: HTTPS |
| X-24 | Name of 257 ASCII letters | | R, Budget: Text |

| No. | Detail answer | Basis |
|---|---|---|
| Y-01 | `profile_id` of record 2 | F, Request `profile_id` with Profile |
| Y-02 | `brand` before `name` | R, Profile: fixed order |
| Y-03 | `notes.general` was requested and is not there | F, Profile: requested entries, with States: a missing value is `unavailable` |
| Y-04 | `notes.top` is `usable` | R, States: no usable note list in v1 |
| Y-05 | `matching.fit` is 0.8 | R, Profile |
| Y-06 | `data_confidence.value` is 1 | R, Profile |
| Y-07 | One entry in `pairwise_evidence.items` | R, Profile |
| Y-08 | `image.asset` is `/a.png` | R, Profile |
| Y-09 | 65 notes in `notes.top` | R, Budget: Collections |
| Y-10 | `notes.general` is `unavailable` with `closure` `not_applicable` | R, States |
| Y-11 | 131,073 bytes | R, Budget: Response |

**Who refuses:** the result in this section is the website's. In the cases marked R or F, READ-1 refuses the answer too. In X-15 to X-18 it does not: there READ-1 says nothing, and only the additional rule of section 4.5 refuses.

**For U06,** an answer that READ-1 refuses is never sent; X-15 to X-18 are expectations (section 4.5). READ-1 also says what the service does instead: if no bounded, complete answer can be made, it returns `temporarily_unavailable`, "never a truncated success".

### 4.5 The four additional rules

READ-1 has no sentence for these. The website refuses all four today.

| No. | Nearest statement in READ-1 | Why the rule is proposed |
|---|---|---|
| X-15 | The only order is `canonical_id_asc`. Whether an id may stand twice is not said | One perfume would be shown twice |
| X-16 | `next_cursor` is text or null, `has_more` is true or false. How the two belong together is not said | The visitor is told of a next page that cannot be opened |
| X-17 | The same | The two values contradict each other |
| X-18 | `has_more` is calculated "only from an additional independently authorized projected item". An empty page is not mentioned | A record that exists would belong on this page |

**They are proposed rules of this test set, not rules of READ-1,** and READ-1 is not amended. For the website nothing changes. For U06 they are expectations; its own plan may drop one with a reason, and then the case is corrected there. **No separate design decision of the Owner is necessary:** the rules only make an answer narrower that READ-1 already allows, they touch no protection, data or right, and they decide none of the open points in section 8. Whoever merges this plan accepts them with this mark.

## 5. Where contract, service and website differ

### 5.1 Known differences: the contract refuses, the website accepts today

They are recorded, not repaired: the website's validator is not changed by this task.

| No. | Answer | Website today | Basis | Who must take care |
|---|---|---|---|---|
| D-01 | Record 2 before record 1 | `ok` | F, Request `sort` with Page | U06 |
| D-02 | `reviewed_at` is the impossible date `2026-13-45T99:99:99Z` | `ok` | R, Origin: RFC 3339 | U06 |
| D-03 | Year written as `2016.0` | `ok` | R, Budget: Numerics, no float | U06 |
| D-04 | `source_url` is `https:example.test/a`, without the two slashes. On a page served with `https` it would lead back to our own website | `ok` | F, Origin: "safe HTTPS attribution URL"; an `https` address has two slashes | **U06, and U07-B before a real link is shown** |
| D-05 | Error `unavailable` of 513 bytes, filled with spaces; detail request | `unavailable` | R, Budget: Response | U06 |

The set holds these five with two results: `contract: refuse` and `website today`. If the website becomes stricter later, its test shows it at once.

### 5.2 One duty of the service that an answer cannot show

| No. | Answer | Contract, form | Website | Duty of U06 |
|---|---|---|---|---|
| S-01 | `license_label`, `license_url` and `attribution` are null | **Accept:** each of the three is "or null" | `ok` | If the permission for this value requires a licence notice or a credit, it must be in the answer; if it is missing or does not fit, the **field** is sent as `unavailable` (READ-1, Origin: "otherwise field unavailable") |

Revision 1 called this case D-06, a difference. **It is none:** contract and website both accept the form. Neither can see in the answer whether the permission required a credit. Only the service knows that, so only a test of the service with an invented permission can check it. The number D-06 is not used again.

**One more, without a case:** the service's own JSON reader (Draft #43) counts fewer parts than the contract does. It matters only if U06 uses it to check its own answers. #43 is not changed here.

## 6. Behaviour: one small invented catalogue

24 records, three houses. The names begin with `Invented Sample 01` to `24`, the houses are `Example House North`, `Example House South` and `บ้านตัวอย่างทดสอบ`. **22 are listed;** no. 23 has no usable name, no. 24 is hidden. No. 5 has no brand. The three houses take turns. After the number each name has one of twelve endings, used twice in this order: `Lantern`, `Lantern`, `lantern`, `Harbour`, `Harbour`, `Meadow 100%`, `Meadow_Road`, `ตัวอย่างโคมไฟ`, `ตัวอย่างสวน`, `Café Row` (stored with a separate accent), `Quiet Hall`, `Ｗｉｄｅ Gate` (stored with wide letters).

**What can be shown, and when:**

| Kind | Meaning | When |
|---|---|---|
| **Text** | The website's own text comparison is run over the 22 names and houses that the file marks as listed. It shows which records match. It shows nothing about paging, and nothing about leaving out no. 23 and 24, because the file already says so | IMP-READ-01 |
| **Complete** | The case stands in the file, with request, expected records and basis, and every **expected** record exists in the invented catalogue. An id in a **request** may be absent or malformed on purpose, as in B-11; the file marks it so. **Its behaviour is not tested** | IMP-READ-01 |
| **Service** | The behaviour itself, with invented rows in a test database | U06, own plan |

| No. | Request | Expected | Basis | IMP-READ-01 | U06 |
|---|---|---|---|---|---|
| B-01 | Browse, 10 per page | 10, 10, 2; every record once, ascending ids | R, Request, Page | Complete | Service |
| B-02 | Browse, 11 per page | 11, 11, and **no** announcement of a third page | R, Page: `has_more` | Complete | Service |
| B-03 | Browse, no record released | `ok`, empty | R, Page | Complete. The answer is C-01 | Service |
| B-04 | `LANTERN` | 6: no. 1, 2, 3, 13, 14, 15 | P17-1 | Text | Service |
| B-05 | `house north` | 8: no. 1, 4, 7, 10, 13, 16, 19, 22, found by house name | R for the searched fields; P17-1 | Text | Service |
| B-06 | `โคมไฟ` | 2: no. 8, 20 | P17-1 | Text | Service |
| B-07 | `%` and `_` | 2 each: no. 6, 18 and no. 7, 19 | R, Request: literal text, so these are no wildcards; P17-1 for a part of a name | Text | Service |
| B-08 | `café` and `wide` | 2 (no. 10, 22) and 1 (no. 12), although the stored names use another Unicode form | P17-1 | Text | Service |
| B-09 | `Example note`, `zzz`, `.*` | None: `ok`, empty. Notes are not searched, and `.*` is no pattern | R, Request | Text. The answer is C-10 | Service |
| B-10 | Token after 60 seconds, or with another search | Refused, `invalid_request` | R, Budget: Page and cursor, for the refusal; DPT-PLAN-014, 5.3, for the code | Complete. The answer is E-03 | Service |
| B-11 | Detail of no. 24 (hidden), of an id that does not exist, and of a malformed id | **The same answer, byte for byte, except the request number** | R, "share identical unavailable" | Complete | Service |
| B-12 | Browse; no. 23 has no usable name | Not in the list, not counted, and no gap in the page | R, Item: excluded before paging | Complete | Service |

**P17-1, decided by the Owner on 2026-12-25: YES** ("P17-1: yes"; task note, session S4). READ-1 says which fields are searched, but not how letters are compared. Decided: exactly as in the mock today, that is part of a name or house, without regard to large and small letters, and with Unicode forms made equal (NFKC). `cafe` without the accent does not find `café`.

## 7. How the cases are stored

**Place:** `web/tests/read-1-cases/`. It is the only place that the present tests reach without any change to a build file, because the container of the website sees only `web/`. U06 decides in its own plan whether it reads this folder or takes a copy with a hash check.

- `cases.json`, the list. For each answer: number, title, operation, origin, **the complete request with every key,** file, size in bytes, SHA-256, basis (`R`, `F` or `Z`) with its place in the contract, and **three results that are never merged into one:** `contract`, what READ-1 says (`accept`, `refuse` or `not_stated`); `additional_rule`, what this test set expects beyond READ-1 (`refuse` or null); `website`, the public result of today. **X-15 to X-18, and only they, have `contract: not_stated` and `additional_rule: refuse`;** they are never called refusals of READ-1. S-01 also has the text of the service duty.
- `catalogue.json`: the small catalogue and B-01 to B-12, each with request, expected records, basis and kind (`text` or `complete`).
- `answers/`: one file for each answer, exactly the bytes that would be sent. No template and no program that builds them, so that both languages read the same thing.
- `README.md`, half a page: what this is, and that everything is invented.

**Invented data only.** Ids `00000000-0000-4000-8000-…`, addresses only under `example.test`, `Example publisher`, `Example licence`. The origin records look like real ones because the contract demands it; `README.md` says that no review and no permission stands behind them. They never enter `web/src/`, a build or a database.

## 8. Who uses them, and what stays open for U06

| Consumer | When | What it proves |
|---|---|---|
| **Website** | This task, IMP-READ-01 | The unchanged reader gives the listed public result for all 70 answers; the five states of section 3 stay apart; the website's text comparison finds the records of B-04 to B-09 |
| **Read service, U06** | Later, with its own plan | It sends no answer that the contract refuses, also D-01 to D-05; S-01 with an invented permission; B-01 to B-12 with invented rows in a test database |

**What READ-1 already decides,** and what no case weakens: every cause for a missing record gets one identical answer; an answer that would be too large is never cut; a failure becomes `temporarily_unavailable`; a required credit that does not fit makes the field `unavailable`.

**What READ-1 leaves open. Both points are PENDING and belong to the plan of U06.** No case of this set decides them, and this plan recommends nothing:

| | Open point | Why no case decides it |
|---|---|---|
| 1 | "Not available" can be written in two ways: outcome `unavailable`, or the error code `unavailable`. READ-1 demands one identical answer for every cause, but does not name the form | C-09, P-07 and E-02 accept both forms. B-11 only demands that the three answers are equal |
| 2 | A list whose complete records do not fit into 65,536 bytes. Example, measured: ten records with a credit of 1,024 Thai characters in every field have about 142,500 bytes. READ-1 forbids cutting, and a failure is `temporarily_unavailable`. It does not say whether the service may plan a shorter, complete page with a next page beforehand | No case holds fewer records than requested **and** a next page, except the empty page X-18. C-07 asks for two and gets two |

**Neither point blocks this plan or IMP-READ-01,** because the recorded answers are correct whichever way U06 chooses.

## 9. The building task

**Proposed ID IMP-READ-01. Not created, and not authorized before the merge of this plan.** Branch `test/imp-read-01-shared-read-1-test-cases`, from the newest `main`.

| Allowed | Not allowed |
|---|---|
| `web/tests/read-1-cases/**`, new | Anything in `web/src/`, existing tests, build and package files |
| `web/tests/read-1-cases.test.ts`, new | `service/`, `database/`, #43, #44 |
| Its own records | Files of IMP-WEB-05; real perfumes, houses or credits; a network or database connection |

**Dependencies:** only the merge of this plan. It shares no file with IMP-WEB-05 apart from the logs, so both can run side by side; whichever is merged second takes in `main` and repeats all tests. It waits for neither U01 to U05 nor a permission for data, and it replaces none of them.

### Acceptance

| No. | Criterion |
|---|---|
| T17-01 | Every listed file exists once, with the listed size and hash; no file is unlisted; every number is unique; 70 answers (C 10, P 8, E 11, X 24, Y 11, D 5, S 1) and 12 behaviour cases |
| T17-02 | All 70 answers give the listed public result, with the listed request, through the unchanged reader |
| T17-03 | D-01 to D-05 are tested with today's result and name `contract: refuse`. S-01 names `contract: accept` and the duty of the service, and is not counted as a difference. X-15 to X-18, and no other case, name `contract: not_stated` and `additional_rule: refuse` |
| T17-04 | **Text:** for B-04 to B-09 the website's own text comparison finds exactly the listed records among the 22 |
| T17-05 | **States:** C-01, C-10, E-03 and E-07 lead to four different page states. The fifth, a missing record, is checked as the public result `unavailable` of a detail request; that this gives the 404 page is shown by the existing browser tests, not here |
| T17-06 | Counter-test: one changed byte, one wrong expected result and one unlisted file each make the test fail |
| T17-07 | No name matches the list of real houses in `web/src/mock/denylist.ts`, which is only read; no address outside `example.test` |
| T17-08 | All existing tests, type check, lint and the build in the container pass. No existing test is changed |
| T17-09 | The finished website contains nothing from the folder |
| T17-10 | The comparison with `main` shows only the allowed files |
| T17-11 | **Complete:** B-01, B-02, B-03, B-10, B-11 and B-12 have every key, and every **expected** record exists in the invented catalogue. The absent and the malformed id in the request of B-11 are valid input of a negative case, are marked as such and are no error. The test output and the report say that their behaviour is **not tested** and belongs to U06 |

**Stop and report** if an answer gives another result than listed, if a criterion needs a change in `web/src/`, or if a real name seems necessary. A result is never adjusted to make a test pass.

**Review of the building task:** a non-author reads the cases against the contract (`DEVELOPMENT_WORKFLOW.md` §3.3 step 8, §6.2). No security review is needed, because no control is changed. No receipt exists before that.

## 10. What was tried for this plan

**The author's trial, not an acceptance test.** On 2026-12-25 all 70 answers were built from invented data, with the requests of section 4, in a temporary folder outside the repository, and read with an unchanged copy of the website's code from `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4`.

| Part | Result | Is it evidence for a criterion? |
|---|---|---|
| 70 answers through the reader | 70 of 70 public results as listed; sizes at the limits as listed | No. T17-02 needs the files in the repository |
| Page states | `empty`, `no-results`, `expired`, `unavailable`; the detail request gives the public result `unavailable` | No |
| Text comparison, **B-04 to B-09 only** | The listed records, equal in Node and in Python | No |
| **B-01, B-02, B-03, B-10, B-11, B-12** | **NOT RUN.** No service exists that could run them | – |
| T17-01 to T17-11 | **NOT RUN.** Nothing is fulfilled | – |

**Limits:** the author wrote the website's validator, this plan and the trial. The trial shows that the list fits the website, not that the list or the website fits READ-1. That is why the basis of every case is named and why a non-author reads it. The trial files are not part of the repository. The trial of revision 1 had 66 answers; its numbers are replaced by these.

## 11. Not part of this task

A service, a database, sign-in, a change of READ-1, repairs in the website, real data, matching, images, a new page. No gate, claim or permission changes: 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
