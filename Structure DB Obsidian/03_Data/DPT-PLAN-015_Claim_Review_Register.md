---
id: DPT-PLAN-015-CLAIM-REGISTER
project: DoomParfum By TK
type: review_register
status: draft-not-authorized
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# Review register for the 46 claims

One table for the reviewer and the Owner. **It records no answer.** The questions for each claim are in [[DPT-PLAN-015_Field_Review_Batch_Outline]] section 6; the use of each field is in [[DPT-PLAN-015_Field_to_Page_Mapping]].

| Total | Number |
|---|---|
| Claims | 46 |
| DEFER | 43 |
| UNKNOWN (missing in the source) | 3 |
| ACCEPT / REJECT | 0 / 0 |
| Needed for the first live page | 28 |
| Later | 18 |

"Later" is an order of work only. Those claims stay in the batch, are not rejected and keep their state. UNKNOWN stays UNKNOWN: it never becomes zero, an empty list or "none".

Column "Retrieval" is evidence point E1 from [[DPT-PLAN-015_Retrieval_Evidence_Recovery]]; it waits for the Owner's choice R1, R2 or R3. "Still needed" uses the codes E1 to E8 of the outline; E8 (permission for the exact use) applies to every claim that will be shown.

| Claim | Record | Field | State | Stage | Used as | Sitting | Retrieval | Still needed | Answer |
|---|---|---|---|---|---|---|---|---|---|
| 001 | afnan-9-am | `id` | DEFER | **First page** | Identity | 2 | JSONL recorded; CSV open | E1, E2 | NONE |
| 002 | afnan-9-am | `name` | DEFER | **First page** | Name | 2 | JSONL recorded; CSV open | E2 | NONE |
| 003 | afnan-9-am | `house_id` | DEFER | **First page** | Brand | 2 | JSONL recorded; CSV open | E3 | NONE |
| 004 | afnan-9-am | `house` | DEFER | **First page** | Brand | 2 | JSONL recorded; CSV open | E3 | NONE |
| 005 | afnan-9-am | `year` | UNKNOWN | **First page** | Year | 2 | JSONL recorded; CSV open | E2, E4 | NONE |
| 006 | afnan-9-am | `concentration` | DEFER | **First page** | Concentration | 2 | JSONL recorded; CSV open | E2, E5 | NONE |
| 007 | afnan-9-am | `family` | DEFER | Later | Not shown | 2 | JSONL recorded; CSV open | E5 | NONE |
| 008 | afnan-9-am | `secondary_family` | DEFER | Later | Not shown | 2 | JSONL recorded; CSV open | E5 | NONE |
| 009 | afnan-9-am | `top_notes` | DEFER | **First page** | Note layer | 2 | JSONL recorded; CSV open | E2, E6 | NONE |
| 010 | afnan-9-am | `heart_notes` | DEFER | **First page** | Note layer | 2 | JSONL recorded; CSV open | E2, E6 | NONE |
| 011 | afnan-9-am | `base_notes` | DEFER | **First page** | Note layer | 2 | JSONL recorded; CSV open | E2, E6 | NONE |
| 012 | afnan-9-am | `notes` | DEFER | **First page** | General notes | 2 | JSONL recorded; CSV open | E2, E6 | NONE |
| 013 | afnan-9-am | `url` | DEFER | **First page** | Source line | 2 | JSONL recorded; CSV open | E1 | NONE |
| 014 | afnan-9-am-dive | `id` | DEFER | **First page** | Identity | 3 | JSONL recorded; CSV open | E1, E2 | NONE |
| 015 | afnan-9-am-dive | `name` | DEFER | **First page** | Name | 3 | JSONL recorded; CSV open | E2 | NONE |
| 016 | afnan-9-am-dive | `house_id` | DEFER | **First page** | Brand | 3 | JSONL recorded; CSV open | E3 | NONE |
| 017 | afnan-9-am-dive | `house` | DEFER | **First page** | Brand | 3 | JSONL recorded; CSV open | E3 | NONE |
| 018 | afnan-9-am-dive | `year` | UNKNOWN | **First page** | Year | 3 | JSONL recorded; CSV open | E2, E4 | NONE |
| 019 | afnan-9-am-dive | `concentration` | DEFER | **First page** | Concentration | 3 | JSONL recorded; CSV open | E2, E5 | NONE |
| 020 | afnan-9-am-dive | `family` | DEFER | Later | Not shown | 3 | JSONL recorded; CSV open | E5 | NONE |
| 021 | afnan-9-am-dive | `secondary_family` | DEFER | Later | Not shown | 3 | JSONL recorded; CSV open | E5 | NONE |
| 022 | afnan-9-am-dive | `top_notes` | DEFER | **First page** | Note layer | 3 | JSONL recorded; CSV open | E2, E6 | NONE |
| 023 | afnan-9-am-dive | `heart_notes` | DEFER | **First page** | Note layer | 3 | JSONL recorded; CSV open | E2, E6 | NONE |
| 024 | afnan-9-am-dive | `base_notes` | DEFER | **First page** | Note layer | 3 | JSONL recorded; CSV open | E2, E6 | NONE |
| 025 | afnan-9-am-dive | `notes` | DEFER | **First page** | General notes | 3 | JSONL recorded; CSV open | E2, E6 | NONE |
| 026 | afnan-9-am-dive | `url` | DEFER | **First page** | Source line | 3 | JSONL recorded; CSV open | E1 | NONE |
| 027 | house afnan | `id` | DEFER | **First page** | Brand | 1 | Recorded | E1, E3 | NONE |
| 028 | house afnan | `name` | DEFER | **First page** | Brand | 1 | Recorded | E3 | NONE |
| 029 | house afnan | `country` | DEFER | Later | Not shown | 1 | Recorded | E3, E5 | NONE |
| 030 | house afnan | `founded` | UNKNOWN | Later | Not shown | 1 | Recorded | E3, E4 | NONE |
| 031 | house afnan | `type` | DEFER | Later | Not shown | 1 | Recorded | E5 | NONE |
| 032 | house afnan | `url` | DEFER | Later | Not shown | 1 | Recorded | E1 | NONE |
| 033 | mint | `id` | DEFER | **First page** | Note identity | 4 | Recorded | E1, E7 | NONE |
| 034 | mint | `name` | DEFER | **First page** | Note identity | 4 | Recorded | E7 | NONE |
| 035 | mint | `aliases` | DEFER | Later | Not shown | 4 | Recorded | E7 | NONE |
| 036 | mint | `material_family` | DEFER | Later | Not shown | 4 | Recorded | E5, E7 | NONE |
| 037 | mint | `origin` | DEFER | Later | Not shown | 4 | Recorded | E5 | NONE |
| 038 | mint | `smell` | DEFER | Later | Not shown | 4 | Recorded | E5, E8 | NONE |
| 039 | mint | `url` | DEFER | Later | Not shown | 4 | Recorded | E1 | NONE |
| 040 | bergamot | `id` | DEFER | **First page** | Note identity | 4 | Recorded | E1, E7 | NONE |
| 041 | bergamot | `name` | DEFER | **First page** | Note identity | 4 | Recorded | E7 | NONE |
| 042 | bergamot | `aliases` | DEFER | Later | Not shown | 4 | Recorded | E7 | NONE |
| 043 | bergamot | `material_family` | DEFER | Later | Not shown | 4 | Recorded | E5, E7 | NONE |
| 044 | bergamot | `origin` | DEFER | Later | Not shown | 4 | Recorded | E5 | NONE |
| 045 | bergamot | `smell` | DEFER | Later | Not shown | 4 | Recorded | E5, E8 | NONE |
| 046 | bergamot | `url` | DEFER | Later | Not shown | 4 | Recorded | E1 | NONE |

## Order for the 28 first-page claims

1. **House:** 027, 028. Both perfumes depend on them.
2. **First perfume:** 001 to 004, then 005, 006, 009 to 013.
3. **Second perfume:** 014 to 017, then 018, 019, 022 to 026.
4. **Note concepts:** 033, 034, 040, 041.

The two perfumes list more notes than mint and bergamot. Each other note label needs its own reviewed note before it can appear, and this batch has no claim for them.

A smaller first result is possible: with only 001, 002, 003, 004, 027 and 028 accepted, one perfume can appear with its name and brand, and every other field as "unavailable".
