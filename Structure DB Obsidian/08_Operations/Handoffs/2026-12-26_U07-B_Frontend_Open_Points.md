---
id: U07-B-FRONTEND-OPEN-POINTS-2026-12-26
project: DoomParfum By TK
type: handoff
status: open
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, read-service, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# What the website can take from the read service, and what is still missing (PUBLIC_SAFE)

For the core workstream (U03, U05, U06), and later for the author of the U07-B plan. Written by the frontend workstream, IMP-WEB-05 session S8.

**This is the list of open points that [[DPT-PLAN-015_U04_U07_Task_Proposals]], section 11, permits for U07-B. It is not a plan, not a review and no permission to build.** U07-B stays BLOCKED by U03, U06, H-1, H-2, UP-G1 and the permission to show, and it needs its own merged plan. MC-2 changes only the edge from U06.

**How it was found:** the code of `web/` (tree `13399ad81ae9ee1e080f52e5d25e9b3a7adb1020`) was read against READ-1, [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] (SUS-1), [[Post_PR30_SUS1_Amendment_LR08_Localized_404]] and [[DPT-PLAN-019_Read_Contract_Name_and_Brand]]. The unchanged pages were also given invented READ-1 answers in a throw-away copy, in English and Thai. No service, database or real data was used, and no website code was changed.

## 1. In short

- **The form of the data fits.** An answer with only a name and a brand passes the validator and is shown honestly in both languages.
- **The connection does not fit yet.** `ReadAdapter` carries the question and the answer, but nothing about the session, the publication check or a cancelled request (FB-07).
- **For the plan of U06, now:** FB-05, FB-06, FB-07 and FB-10. The other points are work of U07-B.
- **One correction:** the table "What can be reused" in the task proposals, section 5, says "None" for changes to `read/contract.ts`, `read/validate.ts` and `read/reader.ts`. That holds for `validate.ts`. For `contract.ts` and `reader.ts` it does not (FB-05, FB-07). The page belongs to the core workstream and was not changed here.

## 2. Ready to be used

| Part | State |
|---|---|
| Form, limits and safe errors of READ-1 | Checked by the website's own validator. All 70 recorded answers of IMP-READ-01 give the listed result in all three builds |
| A record with only a name and a brand | Shown. Every other field reads "Not available", without a reason |
| Brand `unavailable` (DPT-PLAN-019, E1 to E4) | Shown the same way; the perfume stays visible |
| Capabilities of READ-1 | Filters and order disappear by themselves, because READ-1 does not offer them |
| Empty list, nothing found, expired page, refused search, service not available | A page for each, in both languages |
| A refused page token | Leads to the "expired" page, not to an error |
| Size and origin of an answer | Too large, unknown field, wrong version, invented origin: refused as "temporarily unavailable" |

**Place of the connection:** `web/src/server/reader.ts`. In mode `live` it uses a closed reader today.

## 3. What the backend must provide first

| Unit | Needed by the website |
|---|---|
| **U03,** stage D, then stage O | Sign-in, session, sign-out; the private channel between the website's server and the service |
| **U04-NB, U05-NB** | Name and brand with their complete origin, stored and readable |
| **U06-NB** | List and one record as READ-1 answers; the publication handle beside the answer; `confirm-publication`; the end of a session; the behaviour cases B-01 to B-03 and B-09 to B-12 |
| **Beside them** | H-1, H-2 (404), UP-G1, the permission to show |

**What the website cannot notice, so the service must prevent it:** wrong order (D-01), an impossible date (D-02), a year written as `2016.0` (D-03), a source address without the two slashes (D-04), an error answer of more than 512 bytes (D-05), a missing credit (S-01).

## 4. Open points

| No. | What the website does today | What is asked | Who |
|---|---|---|---|
| **FB-01** | A perfume page shows **one** origin, that of the first field that has one (`views/detail.tsx:236`). A value from a second source appears, its credit does not | Every credit that differs must be shown. For name and brand E2 makes them equal, so nothing is missing there. **Must be solved before a third field is shown** | U07-B |
| **FB-02** | `source_url` and `license_url` arrive but are never shown, in English and Thai. The list shows name and brand without a credit | The credit prepared for the first record asks for both links and a note of changes ([[DPT-PLAN-015_First_Record_Evidence_Packet]]). An address needs a check before it becomes a link (D-04). Whether the list needs a credit is open | U07-B; Owner for the texts |
| **FB-03** | The page shows the dates of the name, never those of the brand | DPT-PLAN-019, section 2, already says that "Reviewed on" and "Rights checked on" promise too much for a brand. Either new words or no date for the brand | Owner, in U07-B |
| **FB-04** | A perfume page asks the reader **twice,** for the title and for the page (`detailMetadata`, `DetailView`) | AC-404-10: one service read for each request | U07-B |
| **FB-05** | A malformed reference is answered by the website, without asking the service (`read/reader.ts:52`) | SUS-1 LR-05: every reference goes to the service. **U06 must accept a malformed reference and answer `unavailable`,** the same as for a missing one | **U06 plan,** then U07-B |
| **FB-06** | "Authentication required", "too large", wrong media type, wrong version and "too many requests" are all shown as "temporarily unavailable", with status 200 | SUS-1, section 9: 303 or 401, 400, 413, 415, 406, 429 and 503. **U06 must keep the codes apart** | **U06 plan,** then U07-B |
| **FB-07** | `ReadAdapter` (`catalogue`, `profile`) has no place for: the session secret, a `request_ref` made by the website (the validator checks its form, not that it is the same one), the publication handle, a cancelled request, a time limit | SUS-1 SP-02, UP-01, UP-02, LO-03. **U06 decides where the handle is in the response start and which call confirms it.** The adapter then gets one more argument and one more result; READ-1 itself does not change | **U06 plan,** then U07-B; security review |
| **FB-08** | Every list card says "Mock" (`catalogue-entry.tsx:50`), not only the perfume page | The proposals name only the perfume page (`MockMarker`, `ExtrasBlock`). The list card must lose it too | U07-B |
| **FB-09** | The `live` image holds all 510 mock texts, unseen | BJ-07: none. IMP-WEB-05 has built the pattern for this, `web/tsconfig.nodata.json` with its own modules. A third set of modules is needed | U07-B |
| **FB-10** | The website removes spaces at the edges of a search, and only then the text is normalized (NFKC). 50 characters, for example `´` and `¨`, get a space at the edge only by that | The service must not remove spaces again after normalizing, or P17-1 and T19-18 give another result than the website | **U05 and U06** |
| **FB-11** | A page link is kept in memory for 10 minutes, 2048 for all visitors together (`server/page-handles.ts`) | BJ-06: bound to the session and checked; cleared at sign-out; a limit for each session | U07-B, with U06 |
| **FB-12** | `globalNotFound` is experimental and permitted for the preview only; the proxy holds a list of mock references; the search form accepts only this computer as host | Off in `live`; no list (LR-02); the configured host | U07-B |

## 5. Texts

| State | Texts |
|---|---|
| **Approved, waiting for a live page** | LT-17 (paging), LT-23 (credits), LT-36, LT-37, LT-40, LT-43, LT-44 |
| **Not written yet, the Owner approves them** | Sign-in, signed out and session ended; names for the source link and the licence link; the dates of a brand (FB-03); own words for 400, 413, 415, 406 and 429, if they shall differ |
| **Known, decided for the preview only** | The page of a refused search names "filters", which READ-1 does not have (P16-DN01). For live it has to be decided again |

No text is proposed here. Texts are part of the U07-B plan.

## 6. Order until the first live page

```text
U03 stage D ──► U04-NB ──► U05-NB ──► U06-NB ──► U07-B ──► first live page
                                        ▲          ▲         ▲
       FB-05, FB-06, FB-07, FB-10 ──────┘          │         └── U01, U02, U03 stage O, permission to show
       H-1, H-2, UP-G1, own plan, texts ───────────┘
```

## 7. How to use this list

- The author of the U06 plan answers FB-05, FB-06, FB-07 and FB-10 there, or says why not. No answer to the frontend is needed.
- The author of the U07-B plan takes over the rest. A point is closed only in a merged plan or by its test.
- Questions about the website's side: [[IMP-WEB-05_Pages_Without_Mock_Data]]. The way for all frontend tasks: [[Frontend_Draft_V1_Task_Map]].
