---
id: IMP-WEB-05-FUNCTIONAL-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: functional review handoff (PUBLIC_SAFE)

For the reviewer of the pages without mock data. The reviewer must not have written this change. The Human Owner commissions the review; it is **not commissioned yet**. The tests below were run by the author and are no acceptance.

## What to review

| Item | Exact value |
|---|---|
| Code | `b51a976b85f8cbb553318f5362ee8ef5b4064046`, `web/` tree `dc41e49dced67d5789fb29ef44789946cad311ad` |
| Base | `c90600ff07617132afad9e1c05c135057b57896c`, `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338` (the accepted V1.2 code) |
| Plan | [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]] r3, criteria U7A-01 to U7A-14 |
| Branch | `feat/imp-web-05-pages-without-mock-data`; not on GitHub until the Owner allows it |
| Preview | `http://localhost:3100`, only on the Owner's computer |

## Read these first

| Place | Why |
|---|---|
| `web/next.config.ts`, `web/tsconfig.nodata.json` | Which modules the preview uses instead of the mock ones |
| `web/src/nodata/` | Everything that only the preview has |
| `web/src/server/mode.ts`, `web/src/components/root-shell.tsx` | The rule "`live` shows no page content" (C16-02) |
| `web/src/components/catalogue-entry.tsx` | Title first in the source, picture first on the screen (WEB-01, C16-04) |
| `web/scripts/scan-output.ts` | The search in both directions |

## Questions to answer

1. Does each criterion U7A-01 to U7A-13 have evidence that really shows it? The table is in [[2026-12-24_IMP-WEB-05_S1_Report]].
2. Would the search of section 8 find mock content in the preview, and preview content in the other builds? Try it with a planted text.
3. **One V1.2 test was changed.** "T4: the first catalogue picture starts at or above 560px" (`web/e2e/locale.spec.ts`) looked for the first child of the link. The title is now first, so it measured the title. It now looks for the picture itself. Is the reason C16-04, and does the test still check the same thing? The limit of 560 px is unchanged, and the changed test also passes on the unchanged code.
4. Is every text one that the Owner approved?
5. Do the conditions for the 404 page (plan, section 3.1) still hold?

## How to run it

The commands are in `web/README.md`. The preview test: `E2E_BUILD=nodata`, port 3100. V1.2: a `mock` image on another port than 3000. **Do not run `docker compose up` with `compose.yaml` or `compose.dev.yaml` while the demo is up;** it would replace the accepted demo. More than four workers for each browser led to a time-out on the author's computer.

## The answer should give

The exact commit; a result for each criterion; findings with place and effect; and what was **not** run. No security approval follows from this task.
