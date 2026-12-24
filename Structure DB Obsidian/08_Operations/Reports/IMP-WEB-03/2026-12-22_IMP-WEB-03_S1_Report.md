---
id: IMP-WEB-03-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03 S1: execution report (PUBLIC_SAFE)

## Result

The bilingual mock catalogue is built and runs locally in Docker. 16 of 17 acceptance criteria are met on the author's evidence. V12-A16 waits for the Owner, and independent acceptance has not taken place. `ACCEPTANCE_PENDING`. No receipt is written.

- Branch `feat/imp-web-03-mock-catalogue-v1-2`, base `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`.
- Code candidate `fe046df4d8c8cefb518ca6aa8f8600796614dc1e`, `web/` tree `7367f815d59d57d7a1bf6ca8e07c9ad03a3283ab`. LOCAL_ONLY / NOT_PUSHED / PR NOT CREATED.
- Image `sha256:f6c4b06fa78b04fff10ec4d75f910cb90c080ee2015bb535e9e50a35e4efcf90`, container `doomparfum-web`, `127.0.0.1:3000` only.
- `PRODUCTION_MUTATION_PERFORMED=NO`

## What was built

- **Contract and port** (`web/src/read`): the accepted READ-1 shapes, a strict validator and one server-only reader. Every result is checked before a page uses it.
- **Mock data** (`web/src/mock`): 48 listed records and one unlisted record, a dataset validator and an adapter that searches, filters, orders and pages on the server.
- **Catalogue:** search by form, filters and orders the reader declares, 10 records per page, and separate states for no match, empty, unavailable filter, refused search, expired page and unavailable catalogue.
- **Record page:** address by reference, note layers, general notes, placeholder, provenance, and the mock-only additions set apart.
- **Mode setting:** `DPT_UI_MODE`. Only `mock` is implemented; any other build shows the unavailable view.

## Acceptance

| Criterion | Status | Evidence |
|---|---|---|
| V12-A01 | Met | `tests/read-contract.test.ts`: genuine results pass; 30 mutated results, duplicate keys, size, depth and foreign provenance fail |
| V12-A02 | Met | `scan:output` on the running image: no reference, name, contract or cursor text in the 21 client scripts |
| V12-A03 | Met | 48 records once each in all three orders (unit); all five pages in EN and TH (browser) |
| V12-A04 | Met | Malformed, foreign, altered and expired cursors and handles (unit); expired page and restart (browser) |
| V12-A05 | Met | All 49 record pages read in both languages: five states, five different texts |
| V12-A06 | Met | Layer order at 320, 768 and 1440 px; general notes outside the layers |
| V12-A07 | Met | A reader with only READ-1 capabilities pages and searches with no filters and no name order (unit, at state level) |
| V12-A08 | Met | Unoffered values, repeated values and undeclared keys (unit and browser) |
| V12-A09 | Met | 404 in the page's language for unknown, old-slug and malformed references |
| V12-A10 | Met | Dataset validator with 12 negative controls |
| V12-A11 | Met | Language switch keeps filters and order, drops the handle, works without scripting |
| V12-A12 | Met | V1.1 suite rerun in Chrome and Edge with the changed tests listed in the S1 report |
| V12-A13 | Met (automated part) | axe on every new state; keyboard-only search, filter and paging. Screen reader and physical phone: NOT RUN |
| V12-A14 | Met | Only `form-action` differs in the policy; methods, `Allow`, `no-store` and noindex checked per route |
| V12-A15 | Met | JS at most 200 KiB and CLS at most 0.1 on five routes in both languages |
| V12-A16 | **PENDING** | Needs the Owner's answers to the review batch |
| V12-A17 | Met | 23 refusal cases (unit); real requests, no echo, no search text in address, headers or container log (0 lines) |

## Checks

| Check | Result |
|---|---|
| Baseline on unchanged V1.1 | 122 unit tests, typecheck, lint and build pass; 305 of 305 in Chrome after the warning filter (first run: 91 of 305) |
| Unit tests, typecheck, lint, production build | Pass, 214 of 214 tests; repeated inside the image build |
| Chrome on the final container | 329 of 329 |
| Edge on the final container | 328 of 329. One click timed out while 16 browsers ran; the same test then passed 15 of 15 repeats |
| Output scan of the image | No violation |
| Build with `DPT_UI_MODE=live`, six pages | Unavailable view, no mock text |
| Visual check, 15 screenshots, 1440, 1280 and 375 px, EN and TH | No open layout defect; files stay in `web/.artifacts/shots/v12` (not in Git) |
| `python database/validate_docs.py` | Exit 1 with 33 diagnostics, all inherited: 31 older unresolved links in the three appended logs and 2 stale test-source entries. None names an IMP-WEB-03 file |
| Impeccable detector 0.1.27, three rendered pages | One finding, the ivory background. It is the approved token, so nothing changed |

NOT RUN: screen reader, physical phone, Firefox and Safari, independent review, specialized security verification.

## Changed V1.1 tests

- **Removed with the feature (C12-02, C12-03, C12-05):** instant results, the live count announcement, search in descriptions, the 120-character stop, and the page for a note without a supplied relationship.
- **Changed expectation:** addresses by reference instead of slug (C12-01); 10 records per page instead of 12 on one page; the record sheet has three fields; note states follow the read contract (C12-04); `form-action 'self'` and POST on the two catalogue addresses (C12-07); the filter bar has five controls in two rows.
- **Moved:** the render-failure test now uses Notes, because the catalogue is rendered on the server.
- **Browser warning filter:** the current Chrome warns that it does not know `browsing-topics` in an accepted V1.1 header. The tests ignore exactly that sentence. The header is unchanged.

## Defects found and fixed

- The form was refused on the running server although its unit tests passed. When Next.js is bound to 127.0.0.1 it sends a rewrite back to itself, and the proxy then refused its own request. The proxy now recognizes its own forward by a value that is new for each process.
- A build in another mode showed the unavailable view, but the response still carried mock text from Home, Notes and About. It no longer does.
- The first record started at 603 px instead of the approved 560 px; the facts of a record were 4 px too wide at 320 px with 200% text; the link to Notes was missing on the record page.

## Reconciliations and limits

- Plan sections 7 and 8.3 mention "usable" note lists. READ-1 has none, so every note list is "incomplete".
- In a non-mock build the unavailable view has HTTP status 200, not 503. The live task must decide this together with LR-08.
- The page memory holds at most 2,048 handles for 10 minutes and belongs to one process. It suits one local user, not a shared deployment.
- "Vesk" is no longer offered as a filter, because no listed record has it.

## Deferred, with the gate that owns it

- **Independent review of this candidate:** required before acceptance. It should include the POST exception, the proxy forward value and the cursor handling.
- **Specialized security verification:** deferred, not performed and not claimed.

## TOOL EXECUTION REPORT

- USED: Bash, PowerShell (start Docker Desktop), Docker Compose, Playwright with Chrome and Edge, axe, `gh` and `git fetch` (read only), Impeccable `detect`.
- UI TOOLS: Impeccable AVAILABLE, used as the audit tool. UI Craft, Taste Skill and UI UX Pro Max AVAILABLE, NOT USED: the approved design already fixed the direction.
- INSTALLED_OR_CHANGED: `node_modules` in this worktree with `npm ci --ignore-scripts`; image tag `doomparfum-web:rollback-v1-1` for the earlier preview.
- OBSIDIAN_UPDATED: YES. GIT_WRITE: local commits only.
