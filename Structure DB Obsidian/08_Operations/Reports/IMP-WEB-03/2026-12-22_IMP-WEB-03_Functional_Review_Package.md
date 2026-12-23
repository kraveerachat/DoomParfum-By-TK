---
id: IMP-WEB-03-FUNCTIONAL-REVIEW-PACKAGE
project: DoomParfum By TK
type: review_package
status: ready
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: functional review package, area by area (PUBLIC_SAFE)

A checklist for the independent reviewer. What to review, how to run it and what to answer is in [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]]; that note is unchanged. **Everything in the column "Author evidence" was made by the author and proves no independent review.**

Candidate `1f54af83276ca871594c402473c6a69fa2ff3080`, `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338`. Demo: `http://localhost:3000`.

| Area | Try this | Expected | Criteria | Author evidence |
|---|---|---|---|---|
| **1. Catalogue** | Open `/explore` | 10 records, each marked as mock; no total number | V12-A02, A03, A10 | `mock-catalogue.test.ts`, `catalogue.spec.ts` |
| **2. Search and filters** | Search for part of a name; combine brand, concentration, note and family; reset | Matching records only. The search text never appears in the address. An unknown filter value says "This filter is unavailable" | V12-A02, A07, A08, A17 | `catalogue-state.test.ts`, `catalogue.spec.ts`, `headers.spec.ts` |
| **3. Pages** | Go to the last page in each order; wait more than 60 seconds and press Next | All 48 records once; no Next on the last page; then the "page expired" text, never someone else's page | V12-A03, A04 | `mock-catalogue.test.ts`, `catalogue-state.test.ts` |
| **4. Record page** | Open several records, then a wrong address | Four note layers in order; general notes apart from them; source shown as synthetic; a wrong address gives a 404 in the right language | V12-A06, A09, A10 | `catalogue.spec.ts`, `content.spec.ts`, `locale.spec.ts` |
| **5. Thai and English** | Switch the language on every page type, with a filter set | Same page and filter in the other language; search text and page position dropped; no untranslated text | V12-A11, A12 | `locale.spec.ts` (95 tests) |
| **6. Phone and desktop** | 320, 375, 768, 1024 and 1440 px | No sideways scrolling; menu, filters and paging usable | V12-A12, A13 | `refinement.spec.ts`, `s3-alignment.spec.ts`, `scrollbar.spec.ts` |
| **7. Missing data** | Find a record for each case in the demo guide | "Not recorded", "no notes recorded; may be incomplete" and "unavailable" are three different texts; never 0 or "none" | V12-A05 | `read-contract.test.ts`, `catalogue.spec.ts` |
| **8. Accessibility** | Keyboard only; 200 % zoom; a screen reader if you have one | Everything reachable, focus visible, headings in order | V12-A13 | `access.spec.ts`, `focus-paths.spec.ts`. **Screen reader NOT RUN** |
| **9. Wording** | Compare with the approved list | Thai text exactly as approved, including "โครงสร้างกลิ่น 3 ระดับ" | V12-A16 | `locale.test.ts`; [[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]] |

## Not part of this review

| Topic | State |
|---|---|
| Specialized security verification (request rules, headers, page memory) | PENDING, deferred by the Owner |
| Physical phone, Firefox, Safari | NOT RUN |
| Live data, sign-in, images | Not built |

## Good to know

- Current Chrome logs one warning on every page: it does not know the policy name `browsing-topics` in a header taken over from V1.1. The tests ignore this one text (V12-A14). It is not a defect of this change.
- The published #48 is older than the candidate. Whether it is brought up to date is the Owner's decision P1 ([[2026-12-22_IMP-WEB-03_S6_Report]]).
