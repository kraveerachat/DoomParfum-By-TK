---
id: IMP-WEB-03-EXTERNAL-REVIEW
project: DoomParfum By TK
type: review_package
status: ready-not-commissioned
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, frontend, catalogue, mock-only, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Mock Catalogue V1.2: functional review package for an outside reviewer

**For a reviewer who has only this file and the public repository**, for example ChatGPT. It needs no access to the development computer. Written by the author of the code (Claude Code). **It is not a review, and every result in it is author evidence.** The Human Owner commissions the review.

## 1. Your task

Decide whether V1.2 does what its approved plan asks for, as far as you can check it. The website is a perfume catalogue in English and Thai. **All records are invented on purpose.**

| Item | Value |
|---|---|
| Code to review | `1f54af83276ca871594c402473c6a69fa2ff3080` |
| `web/` tree | `2eb8ece744bb2575c8c3457dee821047e7844338` |
| Compare with | V1.1, `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1` |
| Pull request | [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), Draft. Commits after the code change records only |
| All changes | [77 files, +3353 / −1115](https://github.com/kraveerachat/DoomParfum-By-TK/compare/fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1...1f54af83276ca871594c402473c6a69fa2ff3080) |
| Screenshots | [44 pages](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b43d8bef8e765200599fa72bda2483d755f42cef/Structure%20DB%20Obsidian/08_Operations/Test_Evidence/IMP-WEB-03/S7/IMP-WEB-03_S7_Screenshot_Index.md): 11 views, English and Thai, 375 and 1440 px |
| Plan | [DPT-PLAN-014](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f54af83276ca871594c402473c6a69fa2ff3080/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-014_Mock_Catalogue_V1_2_Plan.md), criteria V12-A01 to A17 |

If the Owner gave you the ZIP file, it holds the same code, the differences, the screenshots, the plan and the approved Thai text.

### Three levels, so that you can say what you really did

| Level | What you need | What it can show |
|---|---|---|
| **1. Read** | Code and screenshots | Logic, texts, states, layout at two widths |
| **2. Unit tests** | Node 24, npm 11, internet for `npm ci` | The 215 unit tests, types, lint |
| **3. Use it** | A computer with Docker, or somebody who clicks for you | Behaviour in a browser, keyboard, 330 browser tests |

**Level 1 alone is a valid review.** Mark everything else "not checked". Do not infer that a test passes because this file says so.

```text
cd web
npm ci --ignore-scripts
npm test
npm run typecheck:gen
npm run lint
```

## 2. What to check

Paths are below `web/`. "Shots" are screenshot numbers.

| Area | What must be true | Read | Shots | Author's tests |
|---|---|---|---|---|
| **Catalogue and pages** | 48 records, each exactly once, in all three orders; 10 on a page; no total number; no "next" on page 5; a page older than 60 seconds says so and never shows another page's items | `src/mock/adapter.ts`, `src/mock/cursor.ts`, `src/server/page-handles.ts`, `src/server/catalogue-state.ts`, `src/views/explore.tsx` | 02, 03 | `tests/mock-catalogue`, `tests/catalogue-state`, `e2e/catalogue` |
| **Search, filters, order** | Search covers name and brand only; the text never reaches the address; all filters combine; a value that is not offered gives "This filter is unavailable"; a refused search never repeats the text | `src/server/search-form.ts`, `src/app/catalogue-search/route.ts`, `src/proxy.ts`, `src/components/catalogue-form.tsx` | 04, 05, 06 | `tests/catalogue-state`, `tests/proxy`, `e2e/catalogue`, `e2e/headers` |
| **Perfume page** | Top, heart and base in order; general notes never inside a layer; the source is named as synthetic; an unknown address gives a 404 in the right language | `src/views/detail.tsx`, `src/mock/refs.ts` | 07, 09 | `e2e/content`, `e2e/locale` |
| **English and Thai** | Same content and filters in both; the switch drops search text and page position; Thai exactly as approved | `src/i18n/catalogue-messages.ts`, `src/i18n/messages.ts`, `src/components/language-links.tsx` | all `th` | `tests/locale`, `e2e/locale` |
| **Missing and incomplete data** | "Not recorded", "No notes recorded; this list may be incomplete" and "Not available" are three different texts. Never 0, blank or "none" | `ScalarValue` in `src/components/catalogue-entry.tsx`, `src/views/detail.tsx`, `src/read/contract.ts` | 08 | `tests/read-contract`, `e2e/catalogue` |
| **Phone and desktop** | No sideways scrolling; menu, filters and paging usable | `src/app/globals.css`, `src/views/explore.tsx` | 375 against 1440 | `e2e/refinement`, `e2e/s3-alignment`, `e2e/scrollbar` |
| **Accessibility** | Headings in order, visible focus, everything reachable by keyboard | `src/components/*` | – | `e2e/access`, `e2e/focus-paths` |
| **Honest data path** | Every result passes the strict validator before a page uses it; a build without mock mode shows "unavailable" and no mock text | `src/read/validate.ts`, `src/read/reader.ts`, `src/server/reader.ts`, `src/server/mode.ts` | – | `tests/read-contract`, `tests/boundaries` |

**Where a fault would cost most:** `src/proxy.ts` (129 lines), `src/server/search-form.ts` (67), `src/server/page-handles.ts` (54), `src/mock/cursor.ts` (35), `src/read/validate.ts` (243).

## 3. Author evidence, 2026-12-22

| Check on the exact code | Result | Not covered |
|---|---|---|
| Unit tests | 215 of 215 | – |
| Browser tests against the Docker container | Chrome 330 of 330, Edge 330 of 330 | Firefox, Safari, a real phone |
| Types, lint, production build, output scan | Pass | – |
| 44 pages: status, language, sideways scrolling, automatic accessibility check | No finding | **No screen reader was used** |
| Documentation validator on this branch, 2026-12-23 | Complete run, 44 of 44 screenshots searched. **33 messages, all inherited** from text on `main`; in the second mode 32, one of them the expected stale-evidence message. None new; not a clean result | It does not test the website |
| Demo started again on 2026-12-23, 13 addresses | Expected status and language | Not a test suite |

The Owner approved all Thai text on 2026-12-22. Report a defect, but do not reword.

## 4. Questions on which your opinion is needed

1. **Card announcement.** Picture area and title of a list card are one link, and the picture text comes first. A screen reader would probably say "Image not available, Ash pencil study" for each of the 10 cards. Seen in Chrome's accessibility data, not heard. Acceptable for a mock, or a finding? Does it block acceptance? The code comment above `CatalogueEntry` says that the title names the link. Is the comment right?
2. **Page memory.** Result pages live in the memory of one process and expire after 60 seconds. The Owner accepted this for one local user. Is the message to the visitor clear enough?
3. **Removed on purpose** (approved in the plan): instant search, search in descriptions, readable addresses. Does something important get lost without a replacement?

## 5. Not part of this review

- **Security.** The specialized verification of the form exception, page memory and headers is deferred. If you notice something, list it separately.
- Live data, sign-in, images, matching: not built.
- In a build without mock mode the "unavailable" page has status 200. Known; it belongs to the live task.
- Home, Notes and About still read mock files directly. Known; same task.

## 6. Answer form

```text
REVIEW: IMP-WEB-03 Mock Catalogue V1.2, functional review
REVIEWER: <name, or model and version>          DATE:
AUTHORSHIP: I did not write this code. <yes / no>   EARLIER INVOLVEMENT: <e.g. planning advice, or none>
CODE REVIEWED: <full SHA>                        LEVEL REACHED: 1 | 2 | 3
COMMANDS RUN AND THEIR OUTPUT: <or NONE>
CRITERIA V12-A01 to A17: each  CONFIRMED | NOT CONFIRMED | NOT CHECKED, with one line of reason
FINDINGS: <number, severity, file and line, how to reproduce, blocks acceptance yes/no>
ANSWERS TO SECTION 4: 1 … 2 … 3 …
FOR THE SECURITY REVIEWER: <list, or none>
RESULT: ACCEPT | ACCEPT WITH FINDINGS | CHANGES REQUIRED
Security was not part of this review.
```

## 7. After the answer

| Result | Next |
|---|---|
| ACCEPT, or findings that do not block | The author records it. If level 3 was not reached, the Owner decides whether the author's browser tests are sufficient, as in OPS1, or clicks through the [29-line checklist](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b43d8bef8e765200599fa72bda2483d755f42cef/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-WEB-03/2026-12-22_IMP-WEB-03_Functional_Review_Checklist.md). Then receipt and the Owner's merge |
| A finding changes the code | New candidate; the changed parts are reviewed again |
