---
id: DPT-PLAN-016-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r3
tags: [doomparfum, planning, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Pages without mock data (U07-A): final planning specification

**Planning only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-016_Pages_Without_Mock_Data]]. Nothing here is in force before the Owner merges it. r3 answers the planning review of r2 and closes three more gaps found on the way; only the changed parts are listed in [[DPT-PLAN-016_r3_Successor_Review_Package]]. r2 stands at `7ed0f7a61d7b21ac7fb3b24b38bb56a10ecee1a5`, r1 at `84301f51f912a57bdef689361d40be25a6f80be2`.

## 1. Goal

The website gets a second build that contains **no invented perfume and no real one**: the **no-data preview**. Home, Catalogue, Notes and About work in English and Thai and say honestly that nothing is released yet. This settles the texts, the empty states and the removal of the mock before the first real record exists.

**It is not the live website, and every page says so** (PN-1, section 5.6). It runs on one computer, asks no service, has no sign-in and stores nothing. It does not bring the first real record closer; U01 to U03 decide that.

## 2. What it is based on

| Source | What it says | State |
|---|---|---|
| [[Post_PR30_Dependency_and_Gate_Map]], P30-U07 | A presentation part on own invented content may run beside the other units "after its separate exact UI approval"; real data still needs U06 | Merged |
| [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], §12, BJ-07, LR-07, APP03-T09, T18, T33 | Home: fixed text only. Catalogue: honest empty state. Notes: approved text, no list. About: fixed text. No mock module in such a build | Accepted design |
| [[Post_PR30_SUS1_Amendment_LR08_Localized_404]], r5 | How a missing **live** record will be answered. For planning only; the live 404 stays blocked (H-1, H-2, UP-G1) | Merged with #51, `902cf08` |
| [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]], §5.5, §5.6, §17 | One setting chooses the build; list of what leaves with the mock | Merged; V1.2 is on `main` since `540d049` |
| [[DPT-PLAN-012_Luxury_Frontend_Editorial]], [[DPT-PLAN-013_Frontend_V1_1_Amendment]] | Colours, fonts, lines, header, routes | Merged; **unchanged here** |
| 44 texts, LT-01 to LT-44 | Approved word for word by the Owner on 2026-12-23 (TXT-1); copied in section 12 | Approved wording |
| D-LIVE-1 | Home, Notes and About start without perfume data | Owner, in principle, 2026-12-23 |
| WEB-01 and two missing tests of V1.2 | Moved to U07 by the Owner on 2026-12-23 | Open |

## 3. The Owner's planning directions

Given on 2026-12-23 **for the planning closeout only.** They do not allow anybody to build. The merge of this plan does that, through a task of its own.

| ID | Question | Direction |
|---|---|---|
| **P16-1** | An own build, with `live` closed? | **Yes.** A separate local no-data preview. The restrictions of the `live` build stay as they are |
| **P16-2** | The experimental 404 function also here? | **Yes, with conditions:** section 3.1 |
| **P16-3** | Keep the search field over an empty catalogue? | **Yes,** with honest feedback: section 5.1 |
| **P16-4** | Fix WEB-01 in the shared card? | **Yes,** with the complete V1.2 tests afterwards: section 6 |

**Added by the Owner for r3, also for planning only:** the preview notice PN-1 in both languages; the 44 approved texts stay as they are; the text about paging (LT-17) is left out of the preview until paging exists; the V1.2 demo keeps port 3000 and the preview gets port 3100; the branch is named by the workflow.

### 3.1 The 404 page: conditions and stop rule

The localized 404 of V1.2 uses `experimental.globalNotFound`. The Owner allowed it for the local mock. For the no-data preview it is **proposed** under these conditions, which all have to hold:

1. Only the no-data preview, only on this computer (`127.0.0.1`), never published.
2. Only Next.js 16.4.6, the version it was tested with. Another version needs a new check.
3. **Not extended to live or production.** The ban for a real live build (r8, T18) stays. Today the setting is also switched on in the closed `live` build. This plan neither uses nor changes that; U07-B has to settle it.
4. Protection headers, no-store, noindex and the refusal of other methods stay as in V1.2.
5. Each 404 has the status 404. The first HTTP response already holds the complete page in the right language, so that it can be read without JavaScript.

**Stop rule.** If one condition fails, the 404 part is `BLOCKED`. The task reports it with evidence, does not weaken a condition, and is not accepted (U7A-04) until the Owner has decided.

**Alternative to propose in that case, without an experimental function:** one ordinary route handler, a stable function of Next.js, answers every unknown address with a small complete page: status 404, English or Thai, texts LT-33 and LT-34, no script. *Price:* a plainer page with its own copy of the frame. The other candidate is the single root layout of r8 §10B, which would also change the structure of V1.2. **Neither has been tested for this purpose.**

## 4. The three builds

| | `mock` | **`nodata`, new** | `live` |
|---|---|---|---|
| Name in this plan | Mock V1.2 | No-data preview | Closed live build |
| Shows | 48 invented records and invented notes | The pages of this plan, no record at all | Only "The catalogue is temporarily unavailable" |
| How a visitor recognizes it | Mock notice on top, "Mock" at every record | **PN-1 on top of every page,** LT-28 below it; the catalogue says LT-41 | That one message on every page |
| Texts in the build | V1.2 | Approved texts of this plan, no mock text | As today, without PN-1 |
| Address | `localhost:3000` | `localhost:3100` | Only for tests |
| Source | Invented data | Empty source | None |
| Changed here | Only the spoken order of a list card (WEB-01) | New | **Nothing.** Opened later by U07-B |

- `DPT_UI_MODE` is fixed when the website is built. An unknown value stops the build, as today. The default stays `mock`, so nobody gets the preview by accident.
- **The accepted V1.2 demo is not touched.** It stays on port 3000 with container `doomparfum-web` and image `doomparfum-web:preview`. The preview has its own Compose file and project, container `doomparfum-web-nodata`, image `doomparfum-web:nodata` and port 3100. Both can run at the same time, both only on `127.0.0.1`. The usual start command in `web/` still means the mock.
- **One source for each build, never a fallback.** `nodata` answers each question with a valid, empty READ-1 page that passes the existing validator under the rules for real data. A mock value would be refused there. `live` never uses this empty source: **a failed service must not look like an empty catalogue.**
- `nodata` contains no service address, no credential, no code for a service and **no real catalogue data.** The dataset, the 46 claims of the pilot (43 DEFER, 3 UNKNOWN, 0 ACCEPT) and the private files of U01 are not used, copied or named in it.

## 5. Pages

The layout, colours, fonts, header and footer of V1.2 stay. New sections use patterns that V1.2 already has; no new colour, font or component style. Every page exists in English and, under `/th`, in Thai.

| Page | Top to bottom | Left out |
|---|---|---|
| **Home** `/` | Title (as today), LT-01, button LT-02, drawing with LT-03 and LT-04; three layers with LT-05 to LT-07; new section LT-08, LT-09 | Featured, families, articles |
| **Catalogue** `/explore` | LT-35, LT-39, search field; heading LT-41, text LT-42, link LT-38 | Filters and order (READ-1 offers none), list, paging |
| **Notes** `/notes` | Title, LT-10; section LT-11 with LT-12 to LT-14 | List of notes, search, letters, links |
| **About** `/about` | Title and purpose (as today), LT-15; LT-16 with LT-18 only; "What remains future" with LT-19, LT-20; LT-21, LT-22 | **LT-17,** because the preview has no result pages; articles, "following a note", LT-23 |
| **Every page** | PN-1 at the top, LT-28 below it; LT-24 to LT-27 and LT-29 to LT-31 in header, footer and windows | The word "Mock" and its marker |
| **Perfume address** | Always the 404 page, because no record exists: LT-33, LT-34 | The record page |
| **Page failed** | LT-32; if even the frame fails, section 5.2 | |

### 5.1 Catalogue: every search state

| Visitor does | Page shows |
|---|---|
| Opens the catalogue | LT-41, LT-42, link LT-38 |
| Searches for anything, on the page or in the search window | **The same.** The search text stays in the field. No "nothing found", because that would suggest that there is something to find |
| Sends a search that is refused, for example over 128 characters | "This search was not accepted" with its V1.2 explanation |
| Opens an old address of a search | LT-41, LT-42, with an empty search field. The V1.2 explanation speaks of pages of results, which do not exist here |
| Opens an address with a filter or order of the mock | LT-41, LT-42. The filter does not exist here. With JavaScript it also leaves the address |

The rule "a search without a result says LT-41" belongs **only to this build.** The mock keeps "No records fit this search", and so will the later live website, where it is true.

### 5.2 Other states

| State | Where in this build | Words |
|---|---|---|
| **Not available yet** | Notes: no list of notes | LT-10 |
| **Unknown and unavailable values** | Explained on Notes. The values themselves appear with the first record | LT-14: "Not recorded" and "Not available" have different meanings |
| **Source failed** | Cannot happen here; shown by the `live` build | "The catalogue is temporarily unavailable" (approved with V1.2) |
| **Even the frame failed** | `global-error.tsx`, one page for both languages | PN-1, the V1.2 title "This page could not be shown", LT-32 and the V1.2 buttons, each in English and Thai. Today two sentences about "this mock" are written directly in that file; they do not appear in the preview |

### 5.3 Images

No record, so no record image. The placeholder of V1.2 (first letter, "Image not available") stays in the shared list card for later records and is not visible in this build. **No picture of a product, a shop or the dataset is added or linked;** that belongs to U08 and U09. Of the 18 project drawings, four are used: the large drawing and the three layers of Home. The other 14 belong to invented perfumes and families and are **left out of the finished build,** not only unlinked.

### 5.4 Language

- Every visible text is an approved one: LT-01 to LT-44, PN-1, or a V1.2 text without a mock word. **No other new text is needed.** A check of all 180 texts in the text files found 21 more with a mock word; each belongs only to a part that is left out. Two more stand outside the text files (section 5.2).
- The words for the same thing are the same on every page: โน้ต, ท็อปโน้ต, ฮาร์ตโน้ต, เบสโน้ต, แคตตาล็อก, แบรนด์.
- The language links lead to the same page in the other language, also without JavaScript. They keep a jump target only with JavaScript, as in V1.2.
- PN-1 and LT-28 together need more room than the line they replace. This is checked at 320 and 375 px.
- **"Reviewed" is a promise.** Seven texts say that information is reviewed (LT-01, -09, -10, -15, -18, -28, -42). They are true while nothing is shown. Before real data, U06 and the permissions must enforce them.

### 5.5 Screen sizes, keyboard and screen reader

| Topic | Requirement |
|---|---|
| **Screen sizes** | 320, 375, 768, 1024, 1280 and 1440 px, both languages. No sideways scrolling, also at 400 % zoom and with wider text spacing. Thai marks are not cut off |
| **Keyboard** | Skip link first, then header, page, footer. Everything can be reached and used, with a visible focus. The menu, search and profile windows keep the focus inside, close with Escape and give the focus back |
| **Targets** | At least 44 px |
| **Screen reader** | Right language for the page and for foreign words; one main heading and no skipped level; the large drawing is described by LT-03; ornaments are silent; the search field has a name and a help text; LT-41 is a heading, so the result of a search can be found. **A person listens:** section 10.2 |
| **Without JavaScript** | Reading, moving between pages, searching, changing the language and the 404 all work: section 10.1. Menu, search and profile windows are an extra that needs JavaScript |
| **Settings of the visitor** | Reduced motion and forced colours are respected |

### 5.6 The preview notice PN-1

| | Text |
|---|---|
| English | Local preview — no real fragrance data |
| Thai | ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง |

Wording by the Owner, 2026-12-23. It is **not** one of the 44 live texts and has its own number so that nobody carries it into the later live website.

- It is the first text of the content on **every** page of the preview: the four pages, each search state, the 404 page and the failed pages.
- It is in the page itself, also without JavaScript, visible without any action, cannot be closed, and does not depend on colour or an icon.
- It appears in no other build. The mock keeps its own notice; `live` shows neither.

## 6. WEB-01: the spoken name of a list card

**Today** the picture text comes first in the link, so a screen reader probably says "Image not available" before the perfume name. **Proposed:** in the page source the title comes first and the placeholder second; on the screen the picture stays above the title.

The no-data preview has no card, so WEB-01 is built and tested **in the mock.** Done when all five conditions of V1.2 are met:

1. The perfume name comes first in the spoken name, in English and Thai.
2. The visible picture text stays, and the card looks the same.
3. The comment in the code describes the real behaviour.
4. A test checks the spoken name and the keyboard order.
5. **A person has listened to one list page with a screen reader.** An automatic test does not replace this.

Afterwards the complete V1.2 tests run again. **The accepted evidence and the receipt of V1.2 are not changed;** the new results belong to the new task.

## 7. Scope

| In scope | Out of scope |
|---|---|
| The `nodata` build, its empty source, PN-1, separate text lists for each build | Any connection to a service or database; **real catalogue data**; import |
| Home, Catalogue, Notes, About and the 404 in both languages | Sign-in, session, sign-out (U07-2); record pages with real values |
| A check that no mock content is in the finished build | Opening the `live` build; status 503 and the redirect for missing records (U07-5, LR-08) |
| WEB-01 | New design, images, matching, collection, cart |
| The two missing tests of V1.2 | Publication outside this computer |

### Changes to accepted behaviour, in force only after the merge of this plan

| ID | Change | Why |
|---|---|---|
| C16-01 | `DPT_UI_MODE` accepts `nodata` | P16-1 |
| C16-02 | The rule "any mode but mock shows no page content" becomes "`live` shows no page content" | The preview has pages |
| C16-03 | The experimental 404 function is also used by the local `nodata` build, under section 3.1 | P16-2 |
| C16-04 | Spoken order of a list card, also in the mock | P16-4 |

## 8. Keeping mock and real apart

1. **By build:** each build includes only its own source, texts, record addresses and drawings. An unused import is not proof. The browser receives the complete text list today, so hiding a text is not enough.
2. **Checked on the finished `nodata` build,** server and browser parts, by a search for every invented record, house, note, article sentence, reference, drawing and mock text. The search list is made from the mock files, the V1.2 text files and the two sentences written directly in `global-error.tsx`, so new mock content is covered automatically. A text that is the same in both lists is not mock text and is left out of the search.
3. **The check must be able to fail:** the same search on a `mock` build has to find them.
4. **The other direction:** neither the `mock` nor the `live` build contains the empty source, PN-1 or another text that only the preview has. The same search on the `nodata` build has to find them.
5. No build contains a service address or credential. The existing checks for secrets, computer paths, outside addresses and storage run on all three.

U7A-05 is met only when both directions and both counter-checks pass.

**Not judged here:** the closed `live` build still carries mock code and mock texts inside, as today. Nobody sees them. U07-B removes them under BJ-07.

*Suggested way, not binding:* one small module for each build, chosen by an alias in `next.config.ts`. The installed Next.js 16.4.6 has this option. Whether it removes everything is shown by check 2 and not assumed.

## 9. Acceptance criteria

All are SPECIFIED, NOT RUN. "Build" says where a criterion is tested.

| ID | Criterion | Build |
|---|---|---|
| U7A-01 | The eight pages (four, in two languages) answer 200. The first HTTP response already holds the complete page in the right language, with one main heading and the approved title, and needs no JavaScript | nodata |
| U7A-02 | **PN-1 is on every page named in section 5.6 and in no other build.** Every text written for the website, visible or spoken, equals an approved one, character by character: section 5.6, section 12 or the V1.2 list. LT-17 does not appear. Not compared: what the visitor types, numbers and names the website fills in, and messages of the browser | nodata; PN-1 also in mock and live |
| U7A-03 | The catalogue behaves as in section 5.1 in all five cases. No count, record or filter appears | nodata |
| U7A-04 | Every perfume address, also those of the mock, and every unknown address gives the localized 404 under the conditions of section 3.1. No redirect, no search for a record | nodata |
| U7A-05 | Section 8 in both directions: no mock content in the preview, nothing of the preview in the other two builds. Each search finds its content where it belongs | nodata, mock, live |
| U7A-06 | Only "The catalogue is temporarily unavailable" is shown, in both languages, and never LT-41 or PN-1. An unknown value of the setting stops the build | live |
| U7A-07 | A source that fails, answers wrongly or sends a mock value leads to "temporarily unavailable", never to the empty text | Unit test with a false source, because the empty source cannot fail |
| U7A-08 | V1.2 is unchanged except C16-04: all its existing tests pass; a changed test is named with its reason | mock |
| U7A-09 | WEB-01: conditions 1 to 4 pass; condition 5 is recorded with program, version, page, language and the person's role | mock |
| U7A-10 | The two missing tests, without JavaScript: the language switch keeps filters and order; a wrong filter is explained in Thai | mock |
| U7A-11 | Section 5.5: screen sizes and keyboard; all cases without JavaScript (10.1); all observations by a person with a screen reader (10.2). A part that nobody carried out is NOT RUN and keeps this criterion open | nodata; card pages in mock |
| U7A-12 | Every link works; the language switch keeps the page; Back, reload and jump links work; no outside request; nothing stored in the browser | nodata |
| U7A-13 | Protection headers, no-store, noindex and the refusal of other methods are the same as in V1.2. The demo on port 3000 and the preview on port 3100 run at the same time, and starting or stopping one leaves the other as it was | nodata, mock |
| U7A-14 | The Owner has looked at the four pages in both languages, on the desktop and in phone size, and approved them in writing. What counts as phone: section 10.3 | nodata |

### Check of the 14 criteria against each other

By the author, 2026-12-23. Not an independent review.

| Found in r1 | Solved in r2 |
|---|---|
| Several criteria did not say which build they mean. U7A-10 needs filters, which the preview does not have | Column "Build" |
| U7A-06 needs a finished `live` build, but the tests named only two builds | Three builds in section 10 |
| U7A-07 asks for a failure that cannot happen in the preview | Unit test with a false source |
| U7A-03 said "any search does the same", but V1.2 refuses some searches and lets addresses expire | Section 5.1 |
| "Nothing found" could have changed for the later live website too | Section 5.1: only this build |
| U7A-04 covered perfume addresses only | Every unknown address |
| U7A-05: a text used by both builds would be reported as a mock text | Section 8, check 2 |
| U7A-09: the preview has no card to listen to | Section 6: in the mock |
| Unused drawings would still be in the finished build | Section 5.3 |

| Found in r2, by the review or while answering it | Solved in r3 |
|---|---|
| The preview could be taken for an empty live website | PN-1, U7A-02 |
| Two texts, LT-17 and the one for an old search, describe result pages that the preview does not have | Sections 5 and 5.1 |
| The page for a failed frame has mock sentences outside the text files | Sections 5.2 and 8 |
| The jump target in the language links needs JavaScript | Section 5.4 |
| U7A-05 checked only one direction | Section 8, all three builds |
| "Without JavaScript" and "screen reader" had no list of cases; "phone" was not defined | Sections 10.1 to 10.3 |

No criterion contradicts another one, an approved text or a rule of r8 that applies to this local build.

## 10. Functional tests

| Kind | What | Where |
|---|---|---|
| Unit | Empty source through the validator; empty, refused and failed kept apart; refused mock value; separate text lists; texts equal section 12 and PN-1; both failed pages; perfume addresses; WEB-01 order in the source | Node, inside the Docker build |
| Build | `mock`, `nodata` and `live` can be built; a wrong value stops; section 8 in both directions with both counter-checks | Output folder of the Docker images |
| Browser, preview | U7A-01 to -04, -11 to -13 | Chrome and Edge, against the Docker build |
| Browser, live | U7A-06: the four pages in both languages, and the 404 as today | Chrome |
| **Regression, mock** | **The complete V1.2 suite.** Starting point from its receipt: 215 unit tests and 330 browser tests in each browser, all passed. Plus U7A-09 and U7A-10 | Chrome and Edge |
| Look | Phone 375, tablet 768, desktop 1280 and 1440 px, English and Thai; one list page of the mock before and after WEB-01 | Screenshots for the Owner |

**Accessibility (target WCAG 2.1 AA, no claim of conformity):** no axe finding on all pages and windows, and section 5.5 by hand with the keyboard.

**Named as NOT RUN unless somebody does it:** Firefox, Safari, a real phone, a second screen reader.

### 10.1 Without JavaScript

Every case in English and Thai, at 375 and 1280 px, in Chrome and Edge, with JavaScript switched off.

| Case | Must work |
|---|---|
| **N-1** Four pages | Complete text, PN-1, LT-28, one main heading, the large drawing with its description |
| **N-2** Moving | The four links in the header and the links in the footer. The menu button is not shown |
| **N-3** Search from the catalogue page | LT-41, LT-42 and the link LT-38; the search text stays in the field |
| **N-4** Refused search (129 characters) | "This search was not accepted" with its explanation; the way back works |
| **N-5** Old address of a search; address with a filter of the mock | LT-41, LT-42 |
| **N-6** Language links | On the four pages, after a search and on the 404 page, to the same page in the other language. The search text is not carried over, as in V1.2 |
| **N-7** 404 | A perfume address of the mock, another perfume address, an unknown and a damaged address: status 404, right language, PN-1, LT-33, link LT-34 |

**Extras that need JavaScript and are not part of these cases:** the menu, search and profile windows; the search and profile buttons in the header, which do nothing without it, as in V1.2; giving the focus back; the jump target in language links; removing an unknown filter from the address; "Try again" on a failed page. Nothing is lost: the catalogue page has the search field, and the profile window only says that there is no profile.

### 10.2 With a screen reader, by a person

Automatic tools and the keyboard test do not replace this. Suggested: Narrator with Edge, or NVDA with Chrome. **Recorded for each line:** program, version, browser, voice, page, language, the words heard, the person's role, and whether it is as expected.

| Line | Do | Expected |
|---|---|---|
| **S-1** | Open Home in both languages | Right page title and language; PN-1 is read before the main heading |
| **S-2** | List the headings of the four pages | One main heading, no skipped level; LT-41 is in the list of the catalogue |
| **S-3** | Read past the drawings on Home | LT-03 once; ornaments are silent |
| **S-4** | Go to the search field and send a search | Its name and help text are read; LT-41 can be found afterwards |
| **S-5** | Open and close the menu, search and profile windows | Their names are read; Close is reachable; afterwards the focus is back on the button |
| **S-6** | Open a wrong address | Title, PN-1, LT-33 and the link LT-34 are read |
| **S-7** | Listen to the brand name and the language links | Foreign words are read in their own language, as far as a voice is installed |
| **S-8** | **In the mock:** one list page in each language | The perfume name comes before the picture text (WEB-01, condition 5) |

If no Thai voice is installed, the Thai part is NOT RUN and stays open.

### 10.3 What "phone" means in U7A-14

The preview answers only on this computer (section 3.1, condition 1), so a real phone cannot open it, and that limit is not loosened for a test. The Owner therefore looks at it in a browser window of phone size (375 px). The record says **"phone size, not a real phone"**; a real phone stays NOT RUN. **Whether phone size is enough, the Owner says in writing at the acceptance.** Without that answer U7A-14 stays open. The merge of this plan does not need it.

## 11. Proposal for the implementation task

**Proposed ID IMP-WEB-05. Not created.** It starts only after this plan is reviewed, approved and merged, with a task note, branch and Draft PR of its own.

| Item | Proposal |
|---|---|
| Goal | Sections 3 to 9, nothing more |
| Branch | `feat/imp-web-05-pages-without-mock-data` (workflow §3.3, §5.1), from the `main` that contains this plan |
| Agent | Claude Code, unless the Owner names another one |
| **Not needed** | U01, U02, U03, UP-G1, H-1, H-2: no real data, no session, no redirect. They stay open and stay required for U07-B |
| Review | A functional review by somebody who did not write it: the exact commit; the evidence for U7A-01 to U7A-13; section 8 in both directions; the record of the person with the screen reader; every changed V1.2 test. The answer names what was not run. **No security approval follows from this task** |

### Steps

0. Run the V1.2 tests on the unchanged code, as the starting point. 1. Three builds, empty source, `live` unchanged; the preview on port 3100 beside the demo. 2. The two parts that can stop the task: the 404 under section 3.1, and section 8 in both directions. 3. Separate text lists and PN-1. 4. The four pages and the search states. 5. Leave out 14 drawings. 6. WEB-01 and the two missing tests. 7. All tests of section 10, screenshots, demo for the Owner. 8. Functional review, corrections, records, one receipt.

### Files, all under `web/`

| Files | Why |
|---|---|
| `next.config.ts`, `src/server/mode.ts` | Third value of the setting |
| `src/server/reader.ts`, `src/server/catalogue.ts`, new files for the empty source | One source for each build |
| `src/i18n/messages.ts`, `catalogue-messages.ts`, `client.tsx`, new text list | Separate texts |
| `src/views/home.tsx`, `notes.tsx`, `about.tsx`, `explore.tsx`, or new views beside them | The pages and section 5.1 |
| `src/components/root-shell.tsx`, `mock-label.tsx` | C16-02; PN-1 and LT-28 instead of the mock notice |
| `src/app/global-error.tsx` | Section 5.2, only for the preview |
| `src/proxy.ts` | **Only** where it takes the known perfume addresses from: none in this build |
| `src/components/catalogue-entry.tsx`, if needed `image-placeholder.tsx`, `src/app/globals.css` | WEB-01, same look |
| `Dockerfile`, a second Compose file, `README.md` | Build and start the preview with its own names on port 3100; leave out 14 drawings. `compose.yaml` keeps starting the mock |
| `scripts/scan-output.ts` | Section 8 |
| `tests/`, `e2e/` | New tests. **Expected to change:** in `tests/boundaries.test.ts` the test "5.5: in any mode but mock…" (C16-02) and perhaps "5.6: the mock is reached only…" (new modules). Any other changed test needs its own reason |
| **Not changed** | `src/read/contract.ts`, `src/read/validate.ts`, `src/server/catalogue-state.ts`, `search-form.ts`, `page-handles.ts`, `src/fixtures/`, `src/mock/` data, `src/app/global-not-found.tsx` unless section 3.1 stops, dependencies, `database/`, V1.2 records and receipt |

### When to stop or go back

| What happens | What to do |
|---|---|
| A condition of section 3.1 fails | Stop the 404 part, report, wait for the Owner |
| The work needs a change to headers, methods, form checks or sessions | Stop and ask |
| Mock content is found in the finished preview and cannot be removed | Do not accept; the preview is not shown as finished |
| A V1.2 test fails for another reason than C16-02 or C16-04 | Take that change back. Do not adapt the test |
| `live` shows anything but its one message | Take the change back at once |
| The card looks different after WEB-01 | Take WEB-01 back; it stays open |
| PN-1 is missing on a page of the preview, or appears in another build | Do not show the preview; correct it first |
| The demo on port 3000 was stopped or replaced | Stop the preview, start the accepted demo again from `main`, report it |
| A fault is found after the merge | Build with `mock` again, or the Owner merges a revert of the one implementation PR. Then the V1.2 tests run again |

Going back touches no data, account or setting outside `web/`. To remove the preview, its own container and image are deleted; the demo keeps running.

**Risks:** mock text left in a shared file (section 8); the preview taken for a finished live website (PN-1 on every page); a changed test hiding a fault (U7A-08).

### What is needed before what

| Before | Needed | State |
|---|---|---|
| Merge of this plan | V1.2 merged; #51 merged; directions P16-1 to P16-4 | Done |
| Merge of this plan | Planning review of r2: READY WITH CHANGES | Done; answered in r3 |
| Merge of this plan | Check of the changed parts of r3, the one receipt, the Owner's merge | Open |
| Building | This plan merged; the task of its own | Open |
| Acceptance of the build | Functional review; the person with the screen reader (10.2, with condition 5 of WEB-01); U7A-14 with the Owner's answer about phone size | Open |

## 12. The approved texts

Copied by script from `DPT-PLAN-015_Live_Text_Owner_Table.md` (PR #50, commit `cd1492c0dd7fbc30637f4acbc836e76d0190c30a`), so that this plan does not depend on that PR. **If the two ever differ, the Owner table wins.** "Key" is the place in the V1.2 text files; all 37 existing keys were found. **All 44 pairs are unchanged in r3;** 37 of them appear in this build. PN-1 stands apart, in section 5.6.

| No. | Place | Key | English | Thai | In this build |
|---|---|---|---|---|---|
| LT-01 | Text under the title | `home.lead` | A private notebook for reading about fragrance. It shows what has been reviewed and says when something is not known. | สมุดบันทึกน้ำหอมส่วนตัวที่แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และบอกตรงไปตรงมาเมื่อยังไม่ทราบข้อมูล | Yes |
| LT-02 | Main button | `home.cta` | Open the catalogue | เปิดแคตตาล็อก | Yes |
| LT-03 | Description of the large drawing, for screen readers | `home.heroAlt` | Abstract drawing: a folded paper sheet and a dark slab crossed by contour lines. | ภาพวาดนามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน | Yes |
| LT-04 | Line under the large drawing | `visual.caption` | Abstract drawing, not a product | ภาพวาดนามธรรม ไม่ใช่ภาพผลิตภัณฑ์ | Yes |
| LT-05 | Three layers: Top | `home.folioTop` | What a source lists first. It names notes, not amounts. | โน้ตที่แหล่งข้อมูลระบุไว้เป็นลำดับแรก บอกชื่อโน้ต ไม่ได้บอกปริมาณ | Yes |
| LT-06 | Three layers: Heart | `home.folioHeart` | What a source lists in the middle. If nothing was recorded, the page says so. | โน้ตที่แหล่งข้อมูลระบุไว้ในระดับกลาง หากไม่มีการบันทึกข้อมูล หน้าน้ำหอมจะระบุไว้ตามจริง | Yes |
| LT-07 | Three layers: Base | `home.folioBase` | What a source lists last. An empty list means that no notes have been recorded there yet, not that there are none. | โน้ตในระดับสุดท้ายของพีระมิดกลิ่น หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต | Yes |
| LT-08 | New section, heading | `new` | How information gets here | ข้อมูลในสมุดบันทึกนี้มาจากไหน | Yes |
| LT-09 | New section, text | `new` | Each piece of information comes from a named source and is checked by a reviewer. It appears only when we may show it. The catalogue may still be empty. | ข้อมูลแต่ละส่วนมาจากแหล่งที่ระบุไว้ ผ่านการตรวจทานโดยผู้ตรวจทาน และแสดงเฉพาะเมื่อได้รับอนุญาต แคตตาล็อกอาจยังไม่มีรายการ | Yes |
| LT-10 | Text under the title | `notes.lead` | A list of notes is not available yet. Notes appear on a fragrance's page once they have been reviewed. | ยังไม่มีรายการโน้ตในส่วนนี้ โน้ตจะแสดงในหน้าน้ำหอมแต่ละรายการเมื่อผ่านการตรวจทานแล้ว | Yes |
| LT-11 | New section, heading | `new` | How to read notes here | วิธีอ่านโน้ตในสมุดบันทึกนี้ | Yes |
| LT-12 | New section, 1st paragraph | `new` | A source may sort notes into top, heart and base, or give one general list. We keep them as the source gives them and do not fill gaps. | แหล่งข้อมูลอาจแบ่งโน้ตเป็นท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต หรือให้มาเป็นรายการเดียว เราแสดงตามที่แหล่งข้อมูลระบุ และไม่เติมส่วนที่ขาด | Yes |
| LT-13 | New section, 2nd paragraph | `new` | A note is an impression that a source names. It is not a list of ingredients. | โน้ตกลิ่นที่ระบุในแหล่งข้อมูลบอกถึงกลิ่นที่รับรู้ได้ ไม่ใช่รายการส่วนผสม | Yes |
| LT-14 | New section, 3rd paragraph | `new` | "Not recorded" means that the source gives no information. "Not available" means that we cannot show it. A list may be incomplete. | “ไม่ได้บันทึกข้อมูล” หมายถึงแหล่งข้อมูลไม่ได้ให้ข้อมูลไว้ “ไม่สามารถแสดงข้อมูลได้” หมายถึงเราไม่สามารถแสดงข้อมูลนั้น รายการโน้ตอาจไม่ครบถ้วน | Yes |
| LT-15 | Text under the title | `about.lead` | DoomParfum By TK is a private place to read about fragrance. It is built in steps. Each step shows only what has been reviewed and approved. | DoomParfum By TK เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม พัฒนาทีละส่วน โดยแต่ละส่วนแสดงเฉพาะข้อมูลที่ผ่านการตรวจทานและได้รับอนุมัติแล้ว | Yes |
| LT-16 | Heading of the feature list | `about.demonstrates` | What this notebook offers | สิ่งที่มีในสมุดบันทึกนี้ | Yes |
| LT-17 | Feature list, 1st item | `catalogue.aboutDemo` | Searching the catalogue by name or brand and paging through the results. | การค้นหาในแคตตาล็อกจากชื่อหรือแบรนด์ และเปิดดูผลลัพธ์ทีละหน้า | No: until paging exists |
| LT-18 | Feature list, 2nd item | `about.demo2` | Reading the notes of a fragrance by layer, once they have been reviewed. | การอ่านโน้ตของน้ำหอมตามระดับ เมื่อข้อมูลผ่านการตรวจทานแล้ว | Yes |
| LT-19 | Future section, 1st paragraph | `about.scopeText1` | These parts are not available yet: images, scent matching, the list of notes, places to buy, the personal cart list and the collection. Each needs approval before it is built. | ส่วนต่อไปนี้ยังไม่เปิดใช้งาน: ภาพประกอบ การจับคู่กลิ่น รายการโน้ต แหล่งซื้อ ตะกร้าส่วนตัว และคอลเลกชัน แต่ละส่วนต้องได้รับการอนุมัติก่อนพัฒนา | Yes |
| LT-20 | Future section, 2nd paragraph | `about.scopeText2` | The notebook is private. It asks search engines not to index it, and that request is not a security control. | สมุดบันทึกนี้ใช้งานเป็นการส่วนตัว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย | Yes |
| LT-21 | Heading of the credits | `about.credits` | Credits | เครดิต | Yes |
| LT-22 | Credits, text | `about.creditsText` | The drawings were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license. | ภาพวาดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC | Yes |
| LT-23 | Credits, new line for the data | `new` | Fragrance information: {attribution}, {licence}. Changes are noted with each record. | ข้อมูลน้ำหอม: {attribution}, {licence} โดยระบุการเปลี่ยนแปลงไว้ในแต่ละรายการ | No: needs a record |
| LT-24 | Page description in the browser and search tools | `site.description` | A private fragrance notebook. | สมุดบันทึกน้ำหอมส่วนตัว | Yes |
| LT-25 | Header, search button | `nav.search` | Search the catalogue | ค้นหาในแคตตาล็อก | Yes |
| LT-26 | Header, profile button | `nav.profile` | Profile is not available yet | โปรไฟล์ยังไม่เปิดใช้งาน | Yes |
| LT-27 | Profile window | `profile.text` | No profile settings are available yet. | ยังไม่มีการตั้งค่าโปรไฟล์ให้ใช้งาน | Yes |
| LT-28 | Line at the top of the pages | `notice` | Only reviewed information is shown. It says clearly when information is not known or cannot be shown. | แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และระบุอย่างชัดเจนเมื่อข้อมูลยังไม่ทราบหรือไม่สามารถแสดงได้ | Yes |
| LT-29 | Footer, link | `footer.scope` | Scope | ขอบเขตของเว็บไซต์ | Yes |
| LT-30 | Footer, link | `footer.credits` | Credits | เครดิต | Yes |
| LT-31 | Footer, text | `footer.text` | A private fragrance notebook, not a shop. If something is not known, it says so. | สมุดบันทึกน้ำหอมส่วนตัว ไม่ใช่ร้านค้า หากข้อมูลใดยังไม่ทราบ เราจะระบุไว้ตามจริง | Yes |
| LT-32 | Page that failed to load | `errors.renderText` | This page failed to load. Try again, or return to the catalogue. | หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อก | Yes |
| LT-33 | 404 page, text | `errors.unavailableText` | The page you asked for cannot be shown. The link may be incomplete. | ไม่สามารถแสดงหน้าที่คุณต้องการได้ ลิงก์อาจไม่ครบถ้วน | Yes |
| LT-34 | 404 page, button | `errors.unavailableAction` | Return to the catalogue | กลับไปยังแคตตาล็อก | Yes |
| LT-35 | Catalogue, title | `titles.explore` | Explore fragrances | สำรวจน้ำหอม | Yes |
| LT-36 | Perfume page, browser tab | `titles.detail` | {name} · Fragrance | {name} · น้ำหอม | No: record page |
| LT-37 | Catalogue, heading of the list, for screen readers only | `explore.listHeading` | Fragrances | น้ำหอม | No: needs records |
| LT-38 | Empty catalogue, link | `explore.noDataLink` | About this notebook | เกี่ยวกับสมุดบันทึกนี้ | Yes |
| LT-39 | Catalogue, text under the title | `catalogue.lead` | Search for a name or a brand. | ค้นหาจากชื่อน้ำหอมหรือแบรนด์ | Yes |
| LT-40 | Catalogue, nothing found | `catalogue.noResultsText` | The search covers names and brands only. | ระบบค้นหาเฉพาะชื่อและแบรนด์ | No: replaced by LT-41, LT-42 |
| LT-41 | Empty catalogue, heading | `catalogue.empty` | No fragrance is ready to be shown yet | ยังไม่มีน้ำหอมที่พร้อมแสดง | Yes |
| LT-42 | Empty catalogue, text | `catalogue.emptyText` | A fragrance appears here after its information has been reviewed and approved for display. | น้ำหอมจะแสดงที่นี่เมื่อข้อมูลผ่านการตรวจทานและได้รับอนุมัติให้แสดง | Yes |
| LT-43 | Perfume page, line at the three layers | `detail.layersNote` | Note names only. Amounts of ingredients are not given. | แสดงเฉพาะชื่อโน้ต ไม่ได้ระบุปริมาณของส่วนผสม | No: record page |
| LT-44 | Perfume page, link back | `detail.back` | Back to the catalogue | กลับไปยังแคตตาล็อก | No: record page |
