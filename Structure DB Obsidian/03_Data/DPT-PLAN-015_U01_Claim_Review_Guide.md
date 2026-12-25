---
id: DPT-PLAN-015-U01-CLAIM-GUIDE
project: DoomParfum By TK
type: review_guide
status: proposed
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data, data-review]
source_of_truth: "../../README.md"
---

# U01: guide for the person who reviews the 46 claims

Written by an author session after the planning review of contract r14 ([[2026-12-25_U01_r14_Planning_Review]]). It answers findings U01-PR14-01, -02, -03 and -05. **It explains contract r14 and changes no rule of it; where they differ, the contract wins.** It starts no review, names no reviewer and answers no claim.

**The only question:** does the recorded value repeat exactly what the pinned source file says? Whether it is true, which product it means and whether we may use it are other questions.

## 1. The two things you compare

| | **A. The source** (decides) | **B. The recorded value** (is checked) |
|---|---|---|
| What it is | One cell of the pinned dataset file | The value our preview program kept for the same claim |
| File | `perfumes.csv` `726a1a2af8aef42d801b424b086415b50f6ca33dd2189d6fbd2bcbcb442bf8e5`; `houses.csv` `f076db1629fc1c07fe417811a55891bbfe70991319bf5c520766253f80cc9c18`; `materials.csv` `9b342c803f0b370e96106a4dff0ae56f1f5340bdc82c6e32d180473a9f31764c` | The private preview, 33,953 bytes, `16d1d1af8a875d342756b4431da0844eef65787d81de130372250d9a0a387cf9` |
| Dataset revision | `086769ecf1add770ea6646bd4d88d39f0e7cddeb` | The same, written in the preview |
| How to find it | Row by its key **and** its number, column by the field name. Row 1 is the first row after the header | The entry with the same file, key, number and field: `raw_value`; for lists also `occurrences` |

**What ties A to B:** the provenance tuple (file, key, row number, field, state, file hash, revision, transform, schema). It is the same in the manifest, in the preview and in your record.

1. Check both file hashes first. If one differs, stop.
2. Open the source file itself. **Never compare A with A, or B with B.** Running our program again only shows that it repeats itself.
3. The preview never replaces the source file. If they differ, the source file is right and the recorded value is wrong.
4. Use a tool that does not change values. Spreadsheet programs may alter dates, zeros and letters.

## 2. How exact is "exactly"

| Case | Rule |
|---|---|
| Text | Character by character: capitals, spaces, accents and punctuation count. Only the quotation marks that belong to the CSV format are removed |
| Lists (`top_notes`, `heart_notes`, `base_notes`, `notes`, `aliases`) | Same entries, **same order, same repeats.** Spaces around an entry are kept |
| Empty cell | The preview says `MISSING` and holds no value |
| Not allowed | Correcting spelling, joining similar names, sorting, removing repeats, deciding which product or note is meant |

## 3. The four answers

| Answer | Use it when | Not for |
|---|---|---|
| `ACCEPT` | You compared A and B yourself, and they are the same | "It looks right", or "the fact is true" |
| `REJECT` | You compared them, and they differ. Say where | A fact you believe is false although it was copied correctly |
| `REQUEST_EVIDENCE` | You tried and cannot decide, because something is missing. Name it. This fetches nothing | Work you have not started |
| `DEFER` | No decision yet | A hidden "no" |

**Claims 005, 018 and 030 have an empty cell.** Only `DEFER` or `REQUEST_EVIDENCE` is allowed. Empty never means zero, "none" or "complete". A wrong answer is corrected by a new record that replaces the old one; the old one stays.

## 4. A valid record is not yet a review

| Level | What it shows | What it does not show |
|---|---|---|
| 1. The record has the right form | A program can read it | That anybody looked |
| 2. The evidence is named | Which source and which recorded value | That they were compared |
| 3. **You compared them and say so** | The decision | – |

For `ACCEPT` and `REJECT` this guide asks for all three:

- **Evidence:** two references, `sha256:` with the hash of the source file and `sha256:` with the hash of the preview. The contract asks for at least one; one alone does not show both sides. A reference to a claim number is no evidence. Row and field are already in the provenance tuple.
- **Reason,** in your own words: that you opened both, what you compared, and the result. For lists: the number of entries, the order and repeats. For `REJECT`: the difference. The reason stays private.

No research outside these two files is needed.

## 5. Who may answer

The packet asks for an "**Owner-designated independent human reviewer**" ([[Post_PR30_Canonical_Field_Review_Packet]], step M0). **Nobody is designated.**

| Option | What it needs | Effect |
|---|---|---|
| **A. Another person** | The Owner names a person who wrote none of the preview, the contract or the plans | Fits the present wording. **Recommended** |
| **B. The Owner** | First a written Owner decision that changes the word "independent" for these 46 claims, entered in [[Post_PR30_Owner_Decision_Register]] | Possible, but the claims then have **no independent check,** and every page about them must say so |

**Correction:** earlier pages said that a claim record "says `OWNER_SELF`". Contract r14 uses that mark only for reviews of the contract and of the program. **A claim record has no field for it.** With option B the mark could stand only in the private reason and in the Owner's private list of reviewers. A mark that a program checks would need a new contract revision.

## 6. When this happens

**Not inside BatchA.** BatchA approves the way of working. It accepts no claim.

| Step | What | Claims |
|---|---|---|
| 1 | Security review of the contract; the Owner accepts that reviewer (Q-F) | – |
| 2 | **BatchA:** DATA-01, DATA-04, SEQ-01, the design | None answered |
| 3 | Planning PR for U01, merged by the Owner | – |
| 4 | **BatchB,** then the Owner's signing setup; the checking program is built, reviewed and accepted; a separate computer for checking | – |
| 5 | The Owner signs the empty ledger | None answered |
| 6 | **The claim review,** under its own task from the Owner. It names the person, this guide with its SHA-256, the intended use, and permission to open the private preview and to calculate its hash. No such permission exists today | Answers are written |
| 7 | The Owner signs the ledger with the answers; the program reads them | **Only now an `ACCEPT` counts** |
| 8 | Identity (U02) and rights (U04, U05): separate decisions | – |

A record written before step 5 is a draft without authority. **From this list, building U04-NB with invented rows needs steps 1 to 3 and a named claim reviewer, but no answered claim** (MC-1). Its other conditions are in [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]], section 8. The first real row needs all steps.

## 7. What no answer does

An `ACCEPT` stores nothing and shows nothing. It decides no product, house, edition, meaning, spelling, completeness or matching, and gives no right. All 46 claims stay in the batch, even if seven are reviewed first.

**Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT. BatchA is not authorized.
