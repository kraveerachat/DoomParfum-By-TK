---
id: IMP-WEB-03-SECOND-READING
project: DoomParfum By TK
type: review_record
status: recorded
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, frontend, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Mock Catalogue V1.2: second reading and focused check

Code `1f54af83276ca871594c402473c6a69fa2ff3080`. Section 1 is the reviewer's result; sections 2 and 3 are the author's work and **not** an independent review.

## 1. Second reading by a non-author

**RESULT: ACCEPT WITH FINDINGS.** ChatGPT, 2026-12-23, received through the Owner as a summary. There is no separate original file, so no hash.

| Item | Statement |
|---|---|
| Read | The six source files and three test files named in [[2026-12-23_IMP-WEB-03_Acceptance_Decision_and_Second_Reading]], section 4, at the exact commit, and supporting sources |
| Supported by reading | V12-A01, A03, A04, A07, A08, A10 |
| **Finding on V12-A11** | The implementation is supported. The combination "no JavaScript + filters + sort order" was not fully established by the tests it read |
| Kind of review | Ordinary function and tests only. Continued session, **not fresh**, not isolated |
| Not run, not claimed | Tests, Docker, running website, security approval, G-IND |

The reading part of ACC48 option B is done. V12-A02, A05, A06, A09 and A12 to A17 were not part of it and rest on author evidence.

## 2. The finding was right

No existing test covers the combination in one piece:

| Existing test | What it shows | What was missing |
|---|---|---|
| `e2e/locale.spec.ts`, language link with filters | The address keeps filters and order | JavaScript was on |
| The same file, switch without JavaScript | The switch works | Only on Notes, without filters |
| `e2e/catalogue.spec.ts`, filter that is not offered | The message appears | Only in English |

## 3. Focused check by the author

It ran against the Docker container with synthetic data on this computer only. **The website and its tests are unchanged.**

| What was done | Expected and seen |
|---|---|
| Filter and "name, Z to A", then page 2, then the language switch | Same filter, order and entries in the other language, back on page 1; the page handle is gone |
| Search text, two filters and an order through the form, then the switch, then back | Filters and order stay both times. The search text is dropped, as V12-A11 asks |
| Filter that is not offered, repeated, or empty; order that is not offered | The message in English and in Thai, no entries, and a working reset link (V12-A08) |
| Page handle used without its filter, with another filter, with another order | "Expired" view, no entries, in both languages (V12-A04) |

The first two rows ran with JavaScript off and on, at 375 and 1280 px, from the header and the footer, in both directions. The other two ran with JavaScript off and on, at one width each.

| Browser | Result |
|---|---|
| Chrome 159.0.8154.113 | **40 of 40** |
| Edge 159.0.4402.72 | **40 of 40** |

**Can the check fail?** The first row compares the list with the same page without the filter and without the order. Both must differ, so a lost filter or order would be noticed. No faulty version of the website was built to test the check.

**Exact code again:** a new image from a clean export of `1f54af8` passed type check, lint, **215 of 215** unit tests and the production build. It was then removed. The demo container still runs the S4 image `sha256:ba6c6701a90d52b75db49beb4b95f0278b1a34b37cae6eef2e99332f0849c1b3` of the same code.

| Evidence file in `Test_Evidence/IMP-WEB-03/S13/` | SHA-256 |
|---|---|
| `focused-check.mjs.txt` | `92ae49a4a646f69563809316a3b7aa29222dd84d476b51b4384eaa41b518a8cc` |
| `chrome.json` | `96aec674f8d2dc696641e291f2a39b8229ebd8723e5fef461236998f7eb512a9` |
| `msedge.json` | `7f1514b9530d7ab7f7df4ab0f0e5cc13804344cb2ef1d6cb7bb62a563d5cf038` |

## 4. Limits

- **A gap in the automatic tests stays.** The combination is checked once, not in the regular test suite, because `web/` was not to change. U07 should add it.
- V12-A07 (a reader without filters or name order) is tested below the page level. How the page then looks was only read in the code.
- Not run: complete browser suites (last run on this code in S4, 330 of 330 in Chrome and in Edge), screen reader, real phone, Firefox, Safari, security check.

## 5. Acceptance

| Condition | State |
|---|---|
| V12-A01 to A17 | Met on author evidence. Six are also supported by the second reading |
| Independent review of the exact code, and of what the tests mean | Two readings by a non-author: ACCEPT WITH FINDINGS |
| Finding on A11 | Answered in section 3 by the author |
| WEB-01 (LOW) | OPEN, deferred to U07 by the Owner |
| Specialized security check | OPEN. Needed before live or shared use; DPT-PLAN-014 does not make it a condition for the mock |

The conditions for the mock are met, so the one receipt can be written. **This is not an approval for live data, shared use or deployment.**
