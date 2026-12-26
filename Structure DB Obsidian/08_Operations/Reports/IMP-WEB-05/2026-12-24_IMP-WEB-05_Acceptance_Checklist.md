---
id: IMP-WEB-05-ACCEPTANCE-CHECKLIST
project: DoomParfum By TK
type: review_form
status: open
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: what is left for the acceptance (PUBLIC_SAFE)

| Part | Who | State on 2026-12-26 |
|---|---|---|
| Three decisions | The Owner | **DONE** |
| A. Look at the four pages (U7A-14) | The Owner | **DONE:** all four pages, both languages, desktop and 375 px, approved for Draft V1 |
| B. Listen, S-1 to S-8 (U7A-09, U7A-11) | A person with a screen reader | **OPEN, NOT RUN:** [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]], one packet with the instructions in both languages and one place for the answers. Voices and pages are ready |
| C. Short second look | The reviewer | OPEN, after A and B. The request is ready, not sent: [[2026-12-26_IMP-WEB-05_Second_Look_Request]] |

An empty field means NOT RUN. Nobody fills in a field for somebody else.

## The Owner's decisions, 2026-12-24

| Question | Decision |
|---|---|
| Phone size | 375 px in a browser is enough for this local preview. A test on a real phone is deferred. **This alone does not accept U7A-14** |
| P16-DN01 | Keep the approved text of a refused search. No change of words or code |
| F-01, U7A-13 | The stand-in container is accepted as equal evidence for the test on this computer, subject to the workflow and the plan. **The accepted demo itself was not stopped on purpose,** and it must not be stopped |

## Part A. The Owner looks at the pages

1. Click each link and look at the whole page, down to the footer.
2. For phone size press F12 in Chrome, then Ctrl+Shift+M, and set the width to 375.
3. Write "ok" or what is wrong.

| Page | What should be there | English, desktop | English, 375 px | Thai, desktop | Thai, 375 px |
|---|---|---|---|---|---|
| Home: [English](http://localhost:3100/), [Thai](http://localhost:3100/th) | Large title and drawing, the button to the catalogue, three layers, "How information gets here" | | | | |
| Catalogue: [English](http://localhost:3100/explore), [Thai](http://localhost:3100/th/explore) | Search field, "No fragrance is ready to be shown yet". No perfume, number or filter | | | | |
| Notes: [English](http://localhost:3100/notes), [Thai](http://localhost:3100/th/notes) | A list is not available yet; how to read notes | | | | |
| About: [English](http://localhost:3100/about), [Thai](http://localhost:3100/th/about) | Purpose, what the notebook offers, what remains future, credits | | | | |

On every page: the line "Local preview — no real fragrance data" under the header, and no word cut off.

**Answer that closes U7A-14,** in the Owner's own words, for example:

> I looked at Home, Catalogue, Notes and About in English and Thai, on the desktop and at 375 px, on ____ (date). I approve them. / I do not approve them, because ____.

Pictures do not replace this look.

### What the Owner has said, 2026-12-24

The Owner has inspected the website in desktop and mobile layouts:

- The website opens and works normally.
- No layout problem was identified.
- The current layout is acceptable for Draft V1.
- No change of design, layout, localization or wording is requested during this development stage. Refinement of design and language is deferred to Version 2 ([[Backlog]]).

**Written confirmation of the Owner, later on 2026-12-24. It answers all 16 fields of the table above and closes U7A-14:**

> I confirm that I inspected Home, Catalogue, Notes and About at http://localhost:3100 in both English and Thai, on desktop and at 375 px. I approve the current website layout for Draft V1. Design, layout and wording refinements are deferred to Version 2. Record U7A-14 as complete.

This was phone size, not a real phone. A real phone stays NOT RUN.

## Part C. The reviewer

Questions and the message to send: [[2026-12-26_IMP-WEB-05_Second_Look_Request]].

- [ ] The listening sheet says who listened, with what and in which language, and has a result for each line
- [ ] U7A-13: the Owner's decision answers F-01, and the record says that the demo itself was not stopped
- [ ] The Owner's written answer for U7A-14 (given, Part A)
- [ ] The reviewed website code is unchanged. `web/` had the tree `dc41e49dced67d5789fb29ef44789946cad311ad` at the review. Since the merge of `main` on 2026-12-25 it is `13399ad81ae9ee1e080f52e5d25e9b3a7adb1020`, only because of the 74 test files of IMP-READ-01 (#58). The merge of `main` on 2026-12-26 did not change it. Two commands to check this: [[2026-12-26_IMP-WEB-05_S8_Report]], section 2
- [ ] Result for the exact final commit, with what was not run

## Result: all 14 criteria on 2026-12-26

**12 of 14 are met.** Evidence of the tests: [[2026-12-24_IMP-WEB-05_S1_Report]], corrected by [[2026-12-24_IMP-WEB-05_S2_Report]]; unit tests, type check and builds again in [[2026-12-25_IMP-WEB-05_S7_Report]]. The website code has not changed since these tests.

| Criterion | What it asks | Result | Based on |
|---|---|---|---|
| U7A-01 | Eight pages answer 200, complete without JavaScript, in the right language | **MET** | Author's tests, Chrome and Edge; source review |
| U7A-02 | The preview line is on every page; every text is an approved one | **MET** | Author's tests; source review |
| U7A-03 | The catalogue in all five cases: no number, record or filter | **MET** | Author's tests; source review |
| U7A-04 | Every perfume address and unknown address gives the 404 page in its language | **MET** | Author's tests; source review |
| U7A-05 | No mock content in the preview, and nothing of the preview elsewhere | **MET** | Search in the finished images, both directions, again on 2026-12-25 |
| U7A-06 | `live` shows only its one message; an unknown mode stops the build | **MET** | Author's tests; source review |
| U7A-07 | A source that fails never gives the empty text | **MET** | Unit test; source review |
| U7A-08 | V1.2 unchanged except the order inside a list card | **MET** | 336 of 336 tests in each browser. One test changed, with its reason |
| **U7A-09** | The perfume name comes first in a list card (WEB-01) | **OPEN.** Conditions 1 to 4 met; condition 5 NOT RUN | **Missing: S-8, English and Thai** |
| U7A-10 | The two missing tests of V1.2, without JavaScript | **MET** | Author's tests; source review |
| **U7A-11** | Screen sizes, keyboard, without JavaScript, **and a person who listens** | **OPEN.** The machine part is met; the listening is NOT RUN | **Missing: S-1 to S-7, English and Thai** |
| U7A-12 | Links, language, Back, reload; no outside request; nothing stored | **MET** | Author's tests; source review |
| U7A-13 | Same protection as V1.2; both sites run side by side | **MET with equal evidence,** accepted by the Owner | The accepted demo itself was not stopped. The reviewer confirms it in Part C |
| U7A-14 | The Owner has looked and approved in writing | **MET** | The Owner's confirmation of 2026-12-24, Part A |

**A test by a machine is not a listening result.** U7A-09 and U7A-11 stay open until a person has written down what was heard.

Stays NOT RUN, not required here: a real phone, Firefox, Safari, a second screen reader.
