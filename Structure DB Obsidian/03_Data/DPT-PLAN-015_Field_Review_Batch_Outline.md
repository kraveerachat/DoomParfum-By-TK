---
id: DPT-PLAN-015-FIELD-REVIEW-OUTLINE
project: DoomParfum By TK
type: review_outline
status: draft-not-authorized
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, data-review, provenance, planning]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Outline: one review batch for the 46 claims

A working outline for the human reviewer. **The review has not started and is not authorized.** Every answer column is empty on purpose. The outline does not replace the U01 contract; where they differ, the contract wins.

> **Correction, 2026-12-25:** contract r14 asks only whether a value was copied correctly. How to compare, what the four answers mean and when the review happens: [[DPT-PLAN-015_U01_Claim_Review_Guide]]. It replaces the older, wider meanings that stood here.

Sources: [[Post_PR30_Canonical_Field_Review_Packet]], [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]].

## 1. Before the first answer

1. U01 contract accepted, BatchA answered, and the later steps done, up to the signed empty ledger.
2. DATA-01 answered formally; DATA-04 answered, because it fixes what "missing" means.
3. The reviewer named. The packet asks for an independent person; the Owner can answer only after a separate written decision.
4. The exact intended use stated. Proposed in r14: `SOURCE_FIDELITY_REVIEW` (Q-C, open). Display is not a use of this review.
5. The private source values available to the reviewer on this computer. They are not copied into this public repository.
6. A decision on how to collect new evidence. Looking things up on outside sites needs its own approval.

## 2. Evidence

**The claim review needs only the pinned source file and the private preview, which belong to E1.** E2 to E8 are for the later decisions about identity (U02), storing (U04) and showing (U05, U07). Most evidence serves several claims, so collect it in this order.

| Code | Evidence | Claims it serves | Known today |
|---|---|---|---|
| E1 | Capture: dataset revision, file hash, row, and the original retrieval time | All 46 | Revision, hash and row recorded. **Retrieval time NOT ESTABLISHED** |
| E2 | Product and edition: an independent statement that names product, house and edition | Both perfumes | Missing |
| E3 | House identity: an independent statement about the house | 003, 004, 016, 017, 027 to 030 | Missing |
| E4 | A dated statement for the exact year asked | 005, 018, 030 | Missing |
| E5 | The source's own definition of the field or label | Concentration, family, type, country, category, origin, smell | Missing |
| E6 | Note vocabulary: what each label means, its order, whether the list is complete | 009 to 012, 022 to 025 | Missing. Completeness UNKNOWN |
| E7 | Material and note: whether the material is the same concept as the note | 033 to 036, 040 to 043 | Missing |
| E8 | Permission for the exact use, field by field | Every claim to be shown | Private unselected preview only |

If E1 cannot be completed, record that as a finding. Canonical intake needs a real retrieval time, so accepted facts would still wait.

## 3. Possible answers

| Answer | Use it when | Effect |
|---|---|---|
| ACCEPT | You compared the source cell with the recorded value, and they are the same | The claim can go on to identity mapping. It writes nothing and shows nothing |
| REJECT | You compared them, and they differ | The source value stays on record; the recorded value is not used |
| DEFER | No decision yet | Stays as today |
| REQUEST_EVIDENCE | You tried and cannot decide, because something is missing | Name it. This does not approve collecting it |

- A missing value (005, 018, 030) has nothing to accept. It stays UNKNOWN unless new evidence brings a value, which is then a new claim.
- Accepting a note list says that these entries stand in the source, in this order and with any repeats. It does not say that the list is complete.
- One answer covers one claim. "Accept all" is not valid.
- A corrected answer is added as a new entry; the old one stays.

## 4. What to write for each answer

Claim ID · packet version and hash · evidence with its location and hash · intended use · answer · reason in one sentence · open conflict or hold · reviewer · date and time.

## 5. Suggested sittings

| Sitting | Claims | Why together | Number |
|---|---|---|---|
| 1. House | 027 to 032 | Both perfumes depend on it | 6 |
| 2. First perfume | 001 to 013 | Sets the pattern | 13 |
| 3. Second perfume | 014 to 026 | Same questions; check that the two products and editions are not mixed up | 13 |
| 4. Materials | 033 to 046 | Same seven questions, twice | 14 |

Within a perfume, start with `id`, `name`, `house_id` and `house`. Every claim is still answered alone: whether the product is the right one is decided in U02, not here.

## 6. Answer sheet

"Now" is the recorded state. "Needs" refers to section 2; E1 and E8 apply to every claim. IDs are written `P30-CL-nnn` in the packet.

| Claim | Record | Field | Now | Question | Needs | Answer |
|---|---|---|---|---|---|---|
| 001 | afnan-9-am | `id` | DEFER | Does this source key belong to exactly one product and edition? | E1, E2 | |
| 002 | afnan-9-am | `name` | DEFER | Is this the product name, for this house and edition? | E2 | |
| 003 | afnan-9-am | `house_id` | DEFER | Does this key point to the house Afnan? | E3 | |
| 004 | afnan-9-am | `house` | DEFER | Is the house label right, and does it agree with `house_id`? | E3 | |
| 005 | afnan-9-am | `year` | MISSING / UNKNOWN | Is there a release year for this exact edition? | E2, E4 | |
| 006 | afnan-9-am | `concentration` | DEFER | What does the publisher mean, and for which edition? | E2, E5 | |
| 007 | afnan-9-am | `family` | DEFER | What does this label mean in the source? | E5 | |
| 008 | afnan-9-am | `secondary_family` | DEFER | What does the second label mean, on its own? | E5 | |
| 009 | afnan-9-am | `top_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 010 | afnan-9-am | `heart_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 011 | afnan-9-am | `base_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 012 | afnan-9-am | `notes` | DEFER | Is the general list used, or the layers? Not both | E2, E6 | |
| 013 | afnan-9-am | `url` | DEFER | Is this the captured address? | E1 | |
| 014 | afnan-9-am-dive | `id` | DEFER | Does this source key belong to exactly one product and edition? | E1, E2 | |
| 015 | afnan-9-am-dive | `name` | DEFER | Is this the product name, for this house and edition? | E2 | |
| 016 | afnan-9-am-dive | `house_id` | DEFER | Does this key point to the house Afnan? | E3 | |
| 017 | afnan-9-am-dive | `house` | DEFER | Is the house label right, and does it agree with `house_id`? | E3 | |
| 018 | afnan-9-am-dive | `year` | MISSING / UNKNOWN | Is there a release year for this exact edition? | E2, E4 | |
| 019 | afnan-9-am-dive | `concentration` | DEFER | What does the publisher mean, and for which edition? | E2, E5 | |
| 020 | afnan-9-am-dive | `family` | DEFER | What does this label mean in the source? | E5 | |
| 021 | afnan-9-am-dive | `secondary_family` | DEFER | What does the second label mean, on its own? | E5 | |
| 022 | afnan-9-am-dive | `top_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 023 | afnan-9-am-dive | `heart_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 024 | afnan-9-am-dive | `base_notes` | DEFER | Is each label a known note, in this order? | E2, E6 | |
| 025 | afnan-9-am-dive | `notes` | DEFER | Is the general list used, or the layers? Not both | E2, E6 | |
| 026 | afnan-9-am-dive | `url` | DEFER | Is this the captured address? | E1 | |
| 027 | house afnan | `id` | DEFER | Does this key belong to exactly one house? | E1, E3 | |
| 028 | house afnan | `name` | DEFER | Is this the name of the house? | E3 | |
| 029 | house afnan | `country` | DEFER | Does it mean origin, seat or market? Which ISO code? | E3, E5 | |
| 030 | house afnan | `founded` | MISSING / UNKNOWN | Is there a founding year, and what does it refer to? | E3, E4 | |
| 031 | house afnan | `type` | DEFER | What does the type mean in the source? | E5 | |
| 032 | house afnan | `url` | DEFER | Is this the captured address? | E1 | |
| 033 | mint | `id` | DEFER | Does this material key belong to one note concept? | E1, E7 | |
| 034 | mint | `name` | DEFER | Is the material name the note we mean? | E7 | |
| 035 | mint | `aliases` | DEFER | What does each alias mean, in which language? Any collision? | E7 | |
| 036 | mint | `material_family` | DEFER | What does the category mean in the source? | E5, E7 | |
| 037 | mint | `origin` | DEFER | What does "origin" mean in the source? | E5 | |
| 038 | mint | `smell` | DEFER | Is the meaning clear, and may the text be reused? | E5, E8 | |
| 039 | mint | `url` | DEFER | Is this the captured address? | E1 | |
| 040 | bergamot | `id` | DEFER | Does this material key belong to one note concept? | E1, E7 | |
| 041 | bergamot | `name` | DEFER | Is the material name the note we mean? | E7 | |
| 042 | bergamot | `aliases` | DEFER | What does each alias mean, in which language? Any collision? | E7 | |
| 043 | bergamot | `material_family` | DEFER | What does the category mean in the source? | E5, E7 | |
| 044 | bergamot | `origin` | DEFER | What does "origin" mean in the source? | E5 | |
| 045 | bergamot | `smell` | DEFER | Is the meaning clear, and may the text be reused? | E5, E8 | |
| 046 | bergamot | `url` | DEFER | Is this the captured address? | E1 | |

Totals today: 43 DEFER, 3 UNKNOWN, 0 ACCEPT, 0 REJECT.

## 7. After the batch

The answers go to U01's record. Next is U02 (identity and mapping), then U04 (writing), each with its own approval. No answer here grants display, image or storage rights.
