---
id: IMP-WEB-05-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05 S1: the no-data preview is built (PUBLIC_SAFE)

2026-12-24. Claude Code, author. Base `c90600ff07617132afad9e1c05c135057b57896c`, code complete at `b51a976b85f8cbb553318f5362ee8ef5b4064046` (`web/` tree `dc41e49dced67d5789fb29ef44789946cad311ad`). LOCAL_ONLY. **Result: PARTIAL.** The code and all automatic tests are done. The checks by people, the functional review and the Owner's acceptance are open, so the state is ACCEPTANCE PENDING and there is no receipt.

## Tools

| | |
|---|---|
| Decided at the start | Class B, one task, own branch and worktree. No production change |
| Used | Git, GitHub CLI (read only), Docker, Node.js 24, Playwright 1.65.1 with axe in Chrome and Edge, Python. Design: UI Craft (`ui-craft-editorial`), only as a guide for the craft; its fonts and colours are overruled by the approved design |
| Available, not used | Taste Skill, Impeccable, UI UX Pro Max: one design tool is enough (AGENTS.md §4). Codex: excluded by the Owner |
| Installed or changed outside `web/` | Nothing. Local Docker images and containers only |

## What was built

- **A third build, `nodata`,** for this computer only: `http://localhost:3100`, beside the demo on port 3000. Home, Catalogue, Notes, About and the 404 page in English and Thai. PN-1 is on every page.
- **Mock and preview are kept apart when the image is built.** `src/nodata/` takes the place of the mock modules. The catalogue has an empty source behind the same strict check that real data would have to pass.
- **WEB-01:** in the mock the title of a list card now comes first for a screen reader; the picture stays above it on the screen.
- **The two missing tests of V1.2** (U7A-10), and tests for all three builds.
- `live` stays closed. No dependency, header, method, form check, session or approved text was changed.

Commits: `3c5325a` (steps 1 to 5), `dda918b` (WEB-01, tests), `7835aff` (one V1.2 test), `b51a976` (README).

## Test results

| Check | Result |
|---|---|
| V1.2 on the unchanged code | 215 of 215 unit tests; 330 of 330 browser tests in Chrome and in Edge |
| Unit tests, type check, lint, build, in each of the three builds | 223 of 223 (215 of V1.2 without any change, 8 new); exit 0 |
| **V1.2 suite on the new code** | **336 of 336 in Chrome and in Edge** (330 of V1.2, 6 new) |
| Preview suite | 92 of 92 in Chrome and in Edge |
| `live` suite | 14 of 14 in Chrome |
| Wrong value of `DPT_UI_MODE` | The build stops, no image |
| Search in the finished images | See U7A-05 |
| Do the tested images hold the committed code? | Yes. All three were built again from an export of the commit `7835aff`: same layers. The later README is not part of an image |

## The 14 criteria

| ID | Result | Evidence |
|---|---|---|
| U7A-01 | PASSED | `pages.spec.ts`, `noscript.spec.ts`; Chrome and Edge |
| U7A-02 | PASSED | 37 texts and PN-1 equal the plan (unit test); every text on the pages and in the windows is an approved one; PN-1 is not in `mock` and `live` |
| U7A-03 | PASSED | `pages.spec.ts`, all five cases, both languages |
| U7A-04 | PASSED | `pages.spec.ts`, `noscript.spec.ts`, `headers.spec.ts`; the conditions of section 3.1 hold |
| U7A-05 | PASSED | `nodata`: 0 of 510 mock texts, 72 of 72 preview texts, 4 drawings. `mock` and `live`: 510 of 510, 0 of 72, 18 drawings. Planted content was found in both directions |
| U7A-06 | PASSED | `live/closed.spec.ts`, 14 tests; stopped build |
| U7A-07 | PASSED | `nodata.test.ts`, with a source that fails, answers wrongly and sends a mock value |
| U7A-08 | PASSED | 330 of 330 in both browsers. One test changed, see below |
| U7A-09 | **NOT RUN: condition 5** | Conditions 1 to 4 PASSED (`web-01.spec.ts`, comparison of pictures). Nobody has listened with a screen reader |
| U7A-10 | PASSED | `web-01.spec.ts`, two tests without JavaScript |
| U7A-11 | **NOT RUN: S-1 to S-8** | Screen sizes, keyboard, contrast and N-1 to N-7 PASSED in both browsers. Nobody has listened with a screen reader |
| U7A-12 | PASSED | `pages.spec.ts`: links, language, Back, reload, jump links, no outside request, nothing stored |
| U7A-13 | PASSED, one part by a stand-in | Headers and refused methods equal V1.2 (`headers.spec.ts`). Stopping and starting the preview left the demo as it was; starting the demo left the preview as it was. **Stopping the accepted demo on purpose: NOT RUN,** because it is protected. A second container of the same image was started and stopped instead; the preview did not change |
| U7A-14 | **NOT RUN** | The Owner has not looked yet. 66 screenshots are ready |

## The one changed V1.2 test (C16-04)

"T4: the first catalogue picture starts at or above 560px", four cases in `e2e/locale.spec.ts`. The first full run gave 332 of 336; these four failed in both browsers. They took the first child of the link for the picture, and that is now the title. The picture has not moved: same position and size before and after at 375, 768, 1280 and 1440 px in both languages. The test now looks for the picture itself. The limit is unchanged, and the changed test also passes on the unchanged code.

**Look before and after WEB-01:** five addresses at three widths compared pixel by pixel. 14 of 15 were identical at once. `/th` at 768 px differed; in 12 repeats the unchanged code itself switched between the same two renderings that the new code shows. The difference does not come from WEB-01.

## Faults and corrections in this session

1. **The demo was down twice.** Before the session it had been stopped (exit 143, since 2026-12-23T18:54Z); it was started again at 13:18:55 UTC. It stopped once more at 13:26:13 UTC when Docker Desktop itself was restarted. No command of this session was aimed at it; who restarted Docker Desktop is not known. As the plan says, the preview was stopped, the demo started again at 13:42:52 UTC, and then the preview. It is the same container and the same image `sha256:ba6c6701a90d52b75db49beb4b95f0278b1a34b37cae6eef2e99332f0849c1b3` throughout.
2. **A wrong statement of the author.** At about 13:32 UTC the author noted "demo untouched" while it was down. The check looked only at identity and start time. It now also looks at the running state and asks for a page.
3. **A time-out, probably from load.** With six workers for each browser one axe test ran out of time in each, on a different page. Alone it takes 2 to 4 seconds. With four workers, the setting of the project, both runs were clean.
4. Test faults corrected before the final runs: six tests of the first preview run expected something that V1.2 does not do either, or were too strict.

## Seen, not changed

- **P16-DN01,** for the Owner: the text of a refused search mentions options that the preview does not have.
- On About, the list at the side keeps the last mark when the visitor scrolls back to the top. V1.2 does the same.
- PR #54 (DPT-GOV-WORKFLOW-002) was merged by the Owner at 2026-12-24T13:57:18Z, `b4244759a119996c317bcbb5122ff4a6118e6ff4`. The base of this branch was not changed.

## Not run

S-1 to S-8; the look by the Owner; the functional review; stopping the accepted demo; Firefox, Safari, a real phone, a second screen reader; any security review. No Thai voice is installed on this computer.

## Local things that remain

Running: the demo (3000) and the preview (3100). Images: `doomparfum-web:nodata`, `imp-web-05-mock`, `imp-web-05-live`; `imp-web-05-baseline` was built again; the image of the demo has the extra name `rollback-1f54af8`. Screenshots and test logs are kept locally and are not in the repository. The test containers were removed.

## Next

[[2026-12-24_IMP-WEB-05_Checks_by_People]] and [[2026-12-24_IMP-WEB-05_Functional_Review_Handoff]]. Publication as a Draft PR needs the Owner's permission.

`PRODUCTION_MUTATION_PERFORMED=NO`
