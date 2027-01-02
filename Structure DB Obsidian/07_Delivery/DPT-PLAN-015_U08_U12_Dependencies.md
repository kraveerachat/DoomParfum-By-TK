---
id: DPT-PLAN-015-U08-U12
project: DoomParfum By TK
type: planning_support
status: proposed
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, real-data, media, matching]
source_of_truth: "../../README.md"
---

# Later features U08 to U13: what they depend on

Planning level. It adds to [[DPT-PLAN-015_Data_and_Media_Inventory]] and [[DPT-PLAN-015_Milestone_Roadmap]]. **Nothing was acquired, imported or authorized.** None of this is needed for the first live catalogue on this computer. The file keeps its old name so that links stay valid; U13 was added on 2026-12-23.

## 1. Overview

| Unit | Feature | Waits for | Database today | Owner decision | First useful step |
|---|---|---|---|---|---|
| **U08** | Take in one permitted image | U02, U03, U04 | `image_assets`, `asset_permissions`, `perfume_images`, `note_images` | Each exact file | DPT-PLAN-027 r1, not reviewed. Permission research for one file |
| **U09** | Show it privately | U06, U07, U08 | The same | Display right, storage time | DPT-PLAN-025 r3, not confirmed |
| **U10** | Data ready for matching | U02, U04 | `perfume_notes`, `note_aliases`, `perfume_accords`, `perfume_families` | Note vocabulary; which records may be matched | DPT-PLAN-022 r2, in force |
| **U11** | One real matching method | U05, U10 | `matching_results`, `comparison_evidence` | The method and its formula | None yet |
| **U12** | Cart list, purchases, own bottles | U06, U07 | `user_lists`, `saved_buying_sources`, `purchase_records`, `inventory_items` | One contract for each part | The cart list: DPT-PLAN-023 r3, not confirmed |
| **U13** | Private deployment | U06, U07 | None of its own | Place, secrets, backup; permission to operate | DPT-PLAN-024 r4, not confirmed |

```text
first live catalogue (U07) ──► U12 cart list ► purchases ► bottles ► dashboard
                            ├─► U13 private deployment
                            └─► U09 ◄── U08 ◄── U04
U04 ──► U10 ──► U11
```

Four separate branches: **images** (U08, U09), **notes and matching** (U10, U11), **collection** (U12) and **deployment** (U13). Beyond the shared units U02 to U07, none of them waits for another one. The arrows follow [[Post_PR30_Dependency_and_Gate_Map]], which decides if the two differ. **All four also need U03**, directly or through U04 and U05.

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
| Note names | One reviewed note for every label (rules: DPT-PLAN-022). The two perfumes use more labels than mint and bergamot | A material is not automatically a note |
| Thai note names | Owner-approved translation; the field exists | READ-1 does not carry it; needs an amendment |
| List of notes for the Notes page | A new READ-1 operation | Today's page is mock only |
| Families and accords | An agreed scheme; the source's labels are not ours | A family is not an accord |
| Descriptions of smell | Permission to reuse the text, or own wording | The publisher wrote these texts |

## 4. Matching

| Needed | Why | State |
|---|---|---|
| Accepted notes for **at least two** perfumes | One record cannot be compared | 0 |
| One vocabulary | "Cedar" and "Cedarwood" must not count as different by accident | None accepted; 43 proposals kept. Rules in DPT-PLAN-022, accepted as planning |
| A rule for incomplete lists | A missing note is not "does not contain" | DATA-04 PENDING |
| Permission for this use | Separate from permission to show | NOT GRANTED |
| One accepted method | No number without a defined meaning | Only synthetic methods exist |

**Honest first version:** list the notes two perfumes share, and say that the lists may be incomplete. No percentage. A score would look like a statement about chemical or real similarity, which the data cannot support.

## 5. Personal collection

**Since 2027-01-01 DPT-PLAN-023 splits this into six parts;** if it is accepted, its table counts instead of this one.

| Part | Content | Must be settled |
|---|---|---|
| 1. Cart list | Perfumes of interest and possible shops | It is a bookmark list, not a checkout |
| 2. Ordered and bought | Entered by hand; price, currency, date | Unknown price is not zero; no link to a Shopee account |
| 3. Bottles | Size, amount left, opened on | Selling or emptying a bottle never deletes the purchase |
| 4. Dashboard | Totals from 1 to 3 | How unknown prices are counted |

All of it is private data: it needs the sign-in from U03 and U07, separation between users, protection against double saving, and rules for keeping and deleting.

## 6. Private deployment

| Dependency | Needed | State |
|---|---|---|
| Finished slice | U06 and U07 accepted | NOT STARTED |
| Place | One private host; only the Owner can reach it | NOT SELECTED |
| Secrets | Where they lie, who can read them, how they are changed | NOT DECIDED |
| Backup | Copy **and** a restore that was really tried, with permissions and origin of the data still right | NOT STARTED |
| Order of work | SEQ-01 | PENDING |
| Operations contract | Its own plan and its own approval | NOT WRITTEN |

U13 does not wait for images, matching or the collection. **It gives no permission for Production,** and PR #8 stays blocked. The preview on this computer is not a deployment.

## 7. What to do now

**Changed on 2027-01-01 by the Owner's direction BIG-01:** the planning texts for these units are in scope, one at a time. The next is U13 (place, backup, a tried restore), because it waits for nobody and decides how long a deleted private note can live in a backup. Then the delivery of an image (U09). Order and reasons: [[BIG-01_Completion_Map]]. For U08, permission research for one file can start when the Owner asks. **Since then written, not confirmed:** U13 (DPT-PLAN-024), U09, delivery (DPT-PLAN-025), and U08, intake (DPT-PLAN-027).
