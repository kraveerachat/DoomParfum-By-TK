---
id: IMP-WEB-03-FUNCTIONAL-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: functional review handoff (PUBLIC_SAFE)

**A reviewer without access to this computer uses [[2026-12-23_IMP-WEB-03_External_Functional_Review_Package]] instead. One file, same code.**

For the independent reviewer of Mock Catalogue V1.2. The reviewer must not be an author of this change. The Human Owner commissions the review; it has not been commissioned yet.

## What to review

| Item | Exact value |
|---|---|
| Code candidate | `1f54af83276ca871594c402473c6a69fa2ff3080` |
| `web/` tree | `2eb8ece744bb2575c8c3457dee821047e7844338` |
| Baseline (accepted V1.1) | `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`, `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` |
| Approved plan | [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]], criteria V12-A01 to V12-A17 |
| Running image | `sha256:ba6c6701a90d52b75db49beb4b95f0278b1a34b37cae6eef2e99332f0849c1b3`, container `doomparfum-web`, `127.0.0.1:3000` only |
| Change | 77 files under `web/`, +3353 / −1115 |

### Which checkpoint to use

| Item | Value |
|---|---|
| Pull request | [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), Draft |
| Published head when this handoff was updated, 2026-12-23 | `b43d8bef8e765200599fa72bda2483d755f42cef` |
| After that | `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4` merged at `9293215d686b6a7e103a3bf69677ef6a0c6899b3` (validator tool and documents), and records. `web/` unchanged |

A later head is fine as long as its `web/` tree is the one above: `git rev-parse <head>:web`. **If the tree differs, stop and ask.** Older heads named in earlier documents (`e0e5c51`, `c68b5b9`, `96d0200`, `2facfd2`) are history; use this table.

## What is already established, and by whom

| Class | Content | Weight |
|---|---|---|
| **Approved by the Owner** | All Thai text, including T1 to T7 and "โครงสร้างกลิ่น 3 ระดับ". Limits: 10 records per page, 60-second page lifetime. [[2026-12-22_IMP-WEB-03_Owner_Decisions]], [[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]] | Final. Report a defect, but do not reword |
| **Verified by the author** | 215 unit tests; Edge 330 of 330; Chrome 330 of 330; image output scan; V12-A01 to A17 marked Met. [[2026-12-22_IMP-WEB-03_S4_Report]] | Author evidence only. Rerun or sample it |
| **Verified independently** | Nothing | None |
| **Still open** | This functional review; the specialized security verification, which the Owner deferred; screen reader, physical phone, Firefox and Safari | Pending |

## Suggested order

1. Confirm the two tree hashes with `git rev-parse <commit>:web`.
2. Read the plan's criteria, then the diff of `web/` from the baseline to the candidate.
3. Rerun the checks below.
4. Work through [[2026-12-22_IMP-WEB-03_Functional_Review_Checklist]], with [[IMP-WEB-03_Local_Demo_Guide]], in English and Thai, once on a wide window and once at 375 px.
5. Look closely at the places where a defect is most likely or most costly:
   - `src/proxy.ts`: the one accepted POST, and the value that lets the proxy recognize its own forward.
   - `src/server/search-form.ts`: what is refused, and that a refusal never repeats the search text.
   - `src/server/page-handles.ts` and `src/mock/cursor.ts`: expiry, a changed filter, an altered value.
   - `src/read/validate.ts`: every result passes through it before a page uses it.
   - The five note states. "Not recorded", "no notes recorded; may be incomplete" and "unavailable" must stay distinguishable in both languages.

```powershell
cd web
npm ci --ignore-scripts
npm test
npm run typecheck:gen
npm run lint
$env:E2E_CHANNEL = "msedge"   # or "chrome"
npx playwright test
```

The browser tests use `http://localhost:3000`. Set `E2E_ORIGIN` to test another loopback address.

## Accessibility observation, needs the reviewer's opinion

**A card in the list is announced with its picture text first, then its name.** Seen by the author in Chrome's accessibility data on 2026-12-22, on the first page of the list. No screen reader was used.

| Page | Name of the link | Cards |
|---|---|---|
| `/explore` | "Image not available Ash pencil study" | 10 of 10 |
| `/th/explore` | "ไม่มีภาพให้แสดง Ash pencil study" | 10 of 10 |
| `/`, `/th`, selected cards | "Glass study H", without picture text | Not affected |

- **Cause:** picture area and title are one link, and the picture area comes first (`src/components/catalogue-entry.tsx`).
- **Effect:** somebody who moves from link to link hears the same words before every name. The name is not missing, each name is also a heading of its own, and the automatic accessibility check reports nothing.
- **Question:** acceptable for a mock, or a finding? If it is a finding, does it block acceptance?
- **Nothing was changed.** A correction would alter the approved code, so it needs a finding of the review or a decision of the Owner. Line 29 of the checklist asks the same question.

## What the answer should contain

- The exact commit and tree reviewed, the date, and a statement that the reviewer is not an author.
- For each criterion V12-A01 to A17: confirmed, not confirmed, or not checked.
- Each finding with file and line, how to reproduce it, and whether it blocks acceptance.
- One verdict: ACCEPT, ACCEPT WITH FINDINGS, or CHANGES REQUIRED. State separately that the specialized security verification was not part of the review.

## Known and accepted limits

- The page memory belongs to one process. It suits one local user, not a shared deployment.
- In a build without mock mode the unavailable view has HTTP status 200. The live task decides that together with LR-08.
- Name order and all filters exist only in the mock. The accepted read contract has neither.
