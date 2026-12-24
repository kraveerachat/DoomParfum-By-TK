---
id: IMP-WEB-03-REVIEW-START
project: DoomParfum By TK
type: review_package
status: ready
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: start here for the functional review (PUBLIC_SAFE)

For the independent reviewer of Mock Catalogue V1.2. **The review is not commissioned yet.** The Human Owner names the reviewer, who must not be an author of this change.

## What to review

| Item | Value |
|---|---|
| Pull request | [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), Draft, head `c68b5b9ac07cbcd3fbe039183cbeb6e0664817da` |
| Code to review | `1f54af83276ca871594c402473c6a69fa2ff3080`. The commits after it change documents only |
| `web/` tree, the same at both | `2eb8ece744bb2575c8c3457dee821047e7844338` |
| Compare with | V1.1 at `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`; 77 files, +3353 / −1115 |

The older notes say that #48 is out of date and on hold. **That is over:** the Owner had it published on 2026-12-22.

## Read in this order

1. This page.
2. [[2026-12-22_IMP-WEB-03_Functional_Review_Handoff]]: commands, places to look at closely, form of the answer.
3. [[2026-12-22_IMP-WEB-03_Functional_Review_Package]]: nine areas with steps and expected results.
4. [[IMP-WEB-03_S7_Screenshot_Index]]: 11 views in English and Thai, phone and desktop width.

## What changed for a visitor since V1.1

| Area | V1.1 | V1.2 |
|---|---|---|
| Records | 12 invented records on one page | 48 invented records, 10 for each page |
| Search | Instant, in the browser, also in descriptions | Sent with a button; brand and name only; the text never appears in the address |
| Filters | Note, family and order | Brand and concentration added; all can be combined |
| Record address | Readable name | A reference without meaning. Old addresses give a 404 |
| Missing data | One text | Different texts for "not recorded", "may be incomplete" and "unavailable" |
| Removed | – | Live result count, the 120-character stop, and a page for a note without a relationship |

The look follows the approved V1.1 design. The Owner approved every Thai text; report a defect, but do not reword.

## Known limits

- **Everything is invented.** No real perfume data, no sign-in, no images, no matching.
- The page memory belongs to one running process, and a page position is valid for 60 seconds. This suits one local user.
- The complete 404 for a missing record works because the mock keeps a list of its records. A live version cannot do this; that is Owner decision L1, outside this review.
- **NOT RUN:** screen reader, physical phone, Firefox, Safari. The specialized security verification is deferred and pending.
- All test results so far are author evidence.

## What acceptance needs

A verdict from the reviewer, answers to any blocking finding, then the Owner's decision to merge. A passed functional review does not replace the pending security verification.
