---
id: IMP-WEB-03-S3-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03 S3: Owner corrections, execution report (PUBLIC_SAFE)

## Result

All Owner corrections are applied and verified. `ACCEPTANCE_PENDING`: independent review has not taken place. No receipt is written.

- Technical candidate `9864eb69ae6e75017c502434f32dad4f2139b1a5`, `web/` tree `5f1cdd586e1b9b7365bdaffaa0c9286229c14628`. Commits: `f497125` (corrections), `9864eb6` (one test expectation).
- Image `sha256:9329da76ac6ceb7989f6170cd7af26a4cd412c78e9109269e8517707bc2fed17`, container `doomparfum-web`, `127.0.0.1:3000` only.
- Start: `736a3f0` (local). Published head is still `e0e5c51`. LOCAL_ONLY / NOT_PUSHED.
- `PRODUCTION_MUTATION_PERFORMED=NO`

Exact texts and decisions: [[2026-12-22_IMP-WEB-03_Owner_Decisions]].

## Changed files

`src/i18n/catalogue-messages.ts`, `src/i18n/messages.ts`, `src/fixtures/data.ts`, `src/fixtures/th.ts`, `tests/locale.test.ts`, `e2e/catalogue.spec.ts`, `e2e/locale.spec.ts`. No layout, style, contract, security or data-state change.

A comparison with the published version shows only: 19 Thai replacements, 1 English text (33), the C5 texts, and 32 removed strings per language.

## Checks on the final candidate

| Check | Result |
|---|---|
| Unit tests, typecheck, lint, build | Pass, 215 of 215; repeated in the image build |
| Edge, complete suite, Docker container | **330 of 330**, 8 browsers at once |
| Chrome, complete suite, Docker container | **330 of 330**, 16 browsers at once |
| Accessibility (axe) and keyboard tests | Part of both suites, pass |
| Output scan of the image | No violation |
| Search terms in the container log | 0 lines |
| Visual check, 15 captures, 1280 and 375 px, EN and TH | No defect; in `web/.artifacts/shots/v12b` (not in Git) |

**History of failures.**
- In S1, Edge had one click timeout with 16 browsers (328 of 329). It has not come back: Edge ran twice in full in S3 with 8 browsers. The likely cause is load on this computer.
- The first S3 run on `f497125` had one failure in both browsers: a test still expected the old Thai label for the release year. The page was right. The test was corrected and both suites were run again in full.

NOT RUN: screen reader, physical phone, Firefox, Safari, independent review, specialized security verification (deferred). Impeccable, UI Craft, Taste Skill and UI UX Pro Max: AVAILABLE, NOT USED, because no design changed.

## Tests

- New: the 52 reviewed strings are pinned; the Thai pages show the Owner's texts; no text calls an empty note list an answer.
- Changed: the V1.1 text test now pins the texts that are unchanged and names the C5 drafts. Its former digest (`5638f83b…`) belongs to the 192 texts of 2026-11-28.

## Open points

- The Owner has not yet confirmed the exact Thai of the seven C5 texts (T1 to T7).
- "Layer" is "ชั้น" in the Owner's text 39 and "ระดับ" in the approved V1.1 texts. Both are kept as approved. The C5 texts use "ระดับ", like the texts around them.

## TOOL EXECUTION REPORT

- USED: Bash, TypeScript language service, Docker Compose, Playwright with Chrome and Edge, axe, `gh` (read only).
- INSTALLED_OR_CHANGED: image `doomparfum-web:preview` rebuilt; the S1 image kept as `doomparfum-web:rollback-fe046df`.
- OBSIDIAN_UPDATED: YES. GIT_WRITE: local commits only.
