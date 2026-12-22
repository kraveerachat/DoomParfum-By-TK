---
id: DPT-PLAN-015-U08-U12
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, media, matching]
source_of_truth: "../../README.md"
---

# Later features U08 to U12: what they depend on

Planning level. It adds to [[DPT-PLAN-015_Data_and_Media_Inventory]] and [[DPT-PLAN-015_Milestone_Roadmap]]. **Nothing was acquired, imported or authorized.** None of this is needed for the first live catalogue.

## 1. Overview

| Unit | Feature | Waits for | Database today | Owner decision | First useful step |
|---|---|---|---|---|---|
| **U08** | Take in one permitted image | U02, U03, U04 | `image_assets`, `asset_permissions`, `perfume_images`, `note_images` | Each exact file | Permission research for one file |
| **U09** | Show it privately | U06, U07, U08 | The same | Display right, storage time | None yet |
| **U10** | Data ready for matching | U02, U04 | `perfume_notes`, `note_aliases`, `perfume_accords`, `perfume_families` | Note vocabulary; which records may be matched | A vocabulary proposal |
| **U11** | One real matching method | U05, U10 | `matching_results`, `comparison_evidence` | The method and its formula | None yet |
| **U12** | Cart list, purchases, own bottles | U06, U07 | `user_lists`, `saved_buying_sources`, `purchase_records`, `inventory_items` | One contract for each part | Start with the cart list |

```text
first live catalogue (U07) ──► U12 cart list ► purchases ► bottles ► dashboard
                            └─► U09 ◄── U08 ◄── U04
U04 ──► U10 ──► U11
```

U12 does not wait for images or matching.

## 2. Images

| Dependency | Needed | State |
|---|---|---|
| Subject | The accepted perfume and edition, or the accepted note | None accepted |
| Permission | For this exact file: copy, show, change, pass on. Each on its own | NOT GRANTED for any file |
| Proof | Creator, source page, licence text, date checked | Two unapproved leads for bergamot; none for the others |
| File | PNG original, hash, size, width, height; kept unchanged | No file acquired |
| Storage | A private place with backup, outside Git | NOT SELECTED (OD-04, deferred) |
| Text | Description for screen readers in English **and** Thai | The table has one field only. U09 has to settle this |
| End of permission | The image disappears and the placeholder returns | Rule exists; delivery not built |

The database also lists JPEG, WebP and AVIF; the accepted intake is PNG originals only. **Cleanest source:** the Owner's own photographs of the Owner's own bottles, still with a permission record.

## 3. Notes and scent information

| Information | Needed first | Trap |
|---|---|---|
| Note names | One reviewed note for every label. The two perfumes use more labels than mint and bergamot | A material is not automatically a note |
| Thai note names | Owner-approved translation; the field exists | READ-1 does not carry it; needs an amendment |
| List of notes for the Notes page | A new READ-1 operation | Today's page is mock only |
| Families and accords | An agreed scheme; the source's labels are not ours | A family is not an accord |
| Descriptions of smell | Permission to reuse the text, or own wording | The publisher wrote these texts |

## 4. Matching

| Needed | Why | State |
|---|---|---|
| Accepted notes for **at least two** perfumes | One record cannot be compared | 0 |
| One vocabulary | "Cedar" and "Cedarwood" must not count as different by accident | None accepted; 43 proposals kept |
| A rule for incomplete lists | A missing note is not "does not contain" | DATA-04 PENDING |
| Permission for this use | Separate from permission to show | NOT GRANTED |
| One accepted method | No number without a defined meaning | Only synthetic methods exist |

**Honest first version:** list the notes two perfumes share, and say that the lists may be incomplete. No percentage. A score would look like a statement about chemical or real similarity, which the data cannot support.

## 5. Personal collection

| Part | Content | Must be settled |
|---|---|---|
| 1. Cart list | Perfumes of interest and possible shops | It is a bookmark list, not a checkout |
| 2. Ordered and bought | Entered by hand; price, currency, date | Unknown price is not zero; no link to a Shopee account |
| 3. Bottles | Size, amount left, opened on | Selling or emptying a bottle never deletes the purchase |
| 4. Dashboard | Totals from 1 to 3 | How unknown prices are counted |

All of it is private data: it needs the sign-in from U03 and U07, separation between users, protection against double saving, and rules for keeping and deleting.

## 6. What to do now

Nothing for U09 to U12. For U08, permission research for one file can start when the Owner asks. The effort is better spent on the way to U07.
