---
id: IMP-WEB-03-REVIEW-CHECKLIST
project: DoomParfum By TK
type: review_checklist
status: ready-not-commissioned
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Functional review of V1.2: checklist (PUBLIC_SAFE)

One page to work through. For the independent reviewer named by the Owner; **not commissioned yet, and no result is filled in**. The reviewer must not be an author of this change. Background: [[2026-12-22_IMP-WEB-03_Review_Start]].

| Item | Value |
|---|---|
| Code | `1f54af83276ca871594c402473c6a69fa2ff3080`, `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338` |
| Pull request | [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), Draft. The current head and how to check it: [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]], "Which checkpoint to use". The `web/` tree must be the one above |
| Open it | <http://localhost:3000>, in Chrome or Edge. If it does not open: [[IMP-WEB-03_Local_Demo_Guide]] |
| Mark each line | **OK**, **Fault** or **Not checked** |

All records are invented. That is intended.

## Checks

### 1. Navigation

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 1 | Click Explore, Notes, About, Home in the menu | Each opens its page; the current page is marked | | |
| 2 | Window 375 px wide: open Menu, press Escape | The menu opens and closes; focus returns to the button | | |
| 3 | Press Tab once on any page | "Skip to content" appears first | | |

### 2. Search and filters

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 4 | Search `glass` | 3 records. The address does not contain the word | | |
| 5 | Search `หน้าต่าง` | 1 record with a Thai name | | |
| 6 | Search `zzz` | "No records fit this search" and a button that clears it | | |
| 7 | Choose family "Deep study", Apply | 3 records and a label that removes the filter | | |
| 8 | Combine brand, concentration, note and family; then Clear all | Only matching records; then the full list | | |
| 9 | Open `/explore?family=x` | "This filter is unavailable" and a reset button | | |

### 3. Pages of results

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 10 | Open Explore | "Showing items 1–10"; no total number | | |
| 11 | Next page, four times | Items 41–48 on page 5 and no further button | | |
| 12 | Back to first page | Items 1–10 | | |
| 13 | Stay on page 2 for more than 60 seconds, then reload | "This page is no longer available" and a way back | | |

### 4. Perfume page

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 14 | Open "Night ledger study" (search `night`) | Brand, concentration, year; Top, Heart, Base, then General notes | | |
| 15 | Open "About this record" at the end. It is closed at first | Synthetic record, source, version. Nothing suggests a real product | | |
| 16 | Use the browser's Back button | The same place in the list | | |

### 5. Unknown and incomplete information

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 17 | Open "Paper study A" | Heart: "Not recorded". Base: "No notes recorded; this list may be incomplete". Two different texts | | |
| 18 | Look at every field without a value | Never 0, never an empty space, never "none" | | |
| 19 | Look at the picture area | "Image not available"; nothing that looks like a product photo | | |

### 6. Language

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 20 | Press TH on each page type, with a filter set | The same page and filter in Thai; the search text is dropped | | |
| 21 | Read the Thai pages | No English left over, apart from names. "โครงสร้างกลิ่น 3 ระดับ" on the perfume page | | |
| 22 | Compare with the approved Thai texts ([[2026-12-22_IMP-WEB-03_Owner_Localization_Approval]]) | Exactly the approved words. Report a defect; do not reword | | |

### 7. Addresses that do not exist

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 23 | Open `/zz`, `/th/zz`, `/perfume/none`, `/th/perfume/none` | "This page is unavailable" in the right language, status 404, also with JavaScript switched off | | |

### 8. Phone and desktop

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 24 | Widths 320, 375, 768, 1024, 1440 px, English and Thai | No sideways scrolling; menu, filters and paging usable | | |
| 25 | A real phone or Safari, Firefox, if available | The same. **Never tested so far** | | |

### 9. Accessibility

| No. | Do | Expected | Result | Remark |
|---|---|---|---|---|
| 26 | Search, filter, page and open a record with the keyboard only | Everything can be reached; focus is always visible | | |
| 27 | Zoom to 200 % | Nothing is cut off or covered | | |
| 28 | A screen reader, if available | Order and names make sense. **Never tested so far** | | |
| 29 | With the screen reader, or the accessibility view of the browser: a card in the list | Its name begins with "Image not available" and then the perfume. Is that acceptable? | | |

## Result

```text
REVIEWER, DATE:
I am not an author of this change: yes / no
CODE REVIEWED:
FAULTS: <number of the line, what happened, does it block acceptance?>
NOT CHECKED: <lines>
RESULT: ACCEPT | ACCEPT WITH FINDINGS | CHANGES REQUIRED
The specialized security verification was not part of this review.
```

A reviewer who also reads the code uses [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]] and answers criteria V12-A01 to A17 as well. Lines 25, 28 and 29 need tools or devices that not everybody has; "Not checked" is an honest answer.
