---
id: DPT-PLAN-015-I1-RESULT
project: DoomParfum By TK
type: evidence_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# I1: manufacturer reference for `afnan-9-am`

The Owner approved I1 on 2026-12-22: use official manufacturer references to check identity and edition; photos are not required. This note says what was found. **It accepts nothing.** The decision belongs to U02 ([[DPT-PLAN-015_U02_Task_Proposal]]), after U01.

## 1. Result

| Question | Finding | Strength |
|---|---|---|
| Is there a real house? | **Yes:** Afnan Perfumes LLC, United Arab Emirates | **Good.** Its own site, read directly, and an independent trade-fair list that links to this site |
| Is `afnan.com` its official site? | **Yes** | **Good.** The same two sources |
| Is there a real product "9 AM"? | Yes, an Eau de Parfum with its own page | **Medium.** Known only through a search engine's text of the maker's page. The page itself refused our request |
| Which product does our record describe? | **"9 AM", not "9 AM – Pour Femme" and not "9 AM Dive"** | Medium, for the same reason. See section 3 |
| Which edition? | No edition wording and no year seen. One size, 100 ml | **Open.** "Not seen" is not "does not exist" |

**New:** the maker sells a third product, "9 AM – Pour Femme". The dataset does not contain it. Our earlier notes compared only with "Dive".

## 2. Sources and access

| Source | Access | Time (UTC, last byte) |
|---|---|---|
| `afnan.com/robots.txt` | Read. Product pages are not blocked | 2026-12-22T16:13:57.899249Z |
| `afnan.com/policies/terms-of-service` | Read | 2026-12-22T16:14:00.400082Z |
| `afnan.com/pages/about-us` | Read | 2026-12-22T16:14:02.861336Z |
| Beautyworld Dubai, exhibitor entry of Afnan Perfumes LLC | Read. Links to `afnan.com` | 2026-12-22T16:14:08.745034Z |
| `afnan.com/products/9-am` and the pages of the two other products | **Refused, HTTP 429.** Tried once each, then the first one again after ten minutes. Stopped; no way around it was used | 2026-12-22T16:25:06Z (second refusal) |
| Search engine text of the maker's product pages | Read as search results | 2026-12-22 |

**Terms of the site.** Copying any part needs written permission. The site also says that its content should not be the only basis for a decision. So we keep facts, addresses and times, but no page, text or image. The terms name a related US company and US law, also on the global site.

Private record: `evidence.json`, SHA-256 `c946c53a8c58e0dcaaa3cdb3888317ff6671f87fcfe8de7488460a991cd1d98a`.

## 3. Comparison with our record

| Field | `afnan-9-am` | `afnan-9-am-dive` |
|---|---|---|
| Name (002, 015) | Equal | Equal |
| House (004, 017) | Equal | Equal |
| Concentration (006, 019) | Equal in meaning | Equal in meaning |
| Year (005, 018) | None on either side | None on either side |
| Note labels in the three layers | 12 on each side, same layers. **9 equal, 3 more general or different words** | 11 on each side, same layers. 10 equal, 1 different word |
| Overlap with "Pour Femme" | 2 of its 8 notes | 1 of its 8 notes |

The maker's text is search-engine text in all rows. Values are not repeated here.

**What the different words mean:** the dataset sometimes replaces the maker's word with a similar one. In U01 the claim can still be a faithful copy *of the dataset*. In U02 and DATA-05 the difference counts: a note must not be shown as the maker's wording if it is not. No label was changed.

## 4. Effect on the claims

| Claims | Effect |
|---|---|
| 001 to 004, 027, 028 | Evidence for U02 now exists. Still DEFER |
| 006 | Supported by the maker's text. Still DEFER |
| 009 to 012 | Three labels need a decision in U02. Still DEFER |
| 005 | Stays UNKNOWN |
| 029, 030 | The house's own page names a country and a founding year. The dataset field 030 is empty, so claim 030 **stays UNKNOWN**; the year could become a separate, new observation later. Not needed for the first page |

Totals: 43 DEFER, 3 UNKNOWN, 0 ACCEPT. Store and show: NOT GRANTED. The maker's site grants no right to use its texts or images.

## 5. What is still missing

1. **One look at the product page by a person,** in a normal browser: `https://afnan.com/products/9-am`. Note the time, the exact name, "Eau de Parfum", the size, and any edition wording. It takes the place of the refused request and turns "medium" into "good".
2. A second person's review, because DATA-02 asks for *independently reviewed* identity.
3. The U02 rule for products without an edition statement.

## 6. The whole catalogue

The five-record pilot is a sample to test the process. It does not replace the catalogue.

| Item | Count | Checked on 2026-12-22 |
|---|---:|---|
| Perfumes | 1,479 | Counted in the retrieved file; all keys unique |
| Houses | 160 | Counted; every one is used by a perfume |
| Materials | 420 | Counted |
| Brand candidates | 226 | Read from the audit record on `main`; the private lists were not counted again |

- Only **one pair** of keys is equal without its hyphens: `afnan-9pm` and `afnan-9-pm`. They are different products by name. Matching by exact key is enough for the rest.
- Only **two pairs** have the same house and name. One differs in concentration; the other needs an edition check.
- **No record states an edition, and 1,399 have no year** ([[Catalogue_and_Brand_Completeness_Audit]]). So the U02 rule on missing editions decides about the whole catalogue, not only about the first perfume.
- Manufacturer pages can refuse automated requests. A later check of many houses needs permission or a person for each, and should not be planned as automatic collection.
