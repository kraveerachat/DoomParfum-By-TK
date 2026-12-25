---
id: DPT-PLAN-015-RETRIEVAL-R-CSV
project: DoomParfum By TK
type: evidence_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# Retrieval R-CSV: `perfumes.csv`

The one retrieval that the Owner approved on 2026-12-22 (choice R-CSV in [[DPT-PLAN-015_Owner_Decision_Packet_S6]]). It closes the open point in [[DPT-PLAN-015_Retrieval_R1_Result]], section 4, which stays unchanged. The file stays private. This note gives names, times, hashes and comparison results, never a source value.

## 1. Result

**`perfumes.csv` was retrieved once, with real clock times, and is identical to the pinned file.** The retrieval time is now known for all five records. Nothing was imported, published or accepted.

| Item | Value |
|---|---|
| Source | `Scento-com/perfume-dataset` on GitHub, revision `086769ecf1add770ea6646bd4d88d39f0e7cddeb` |
| Request sent | 2026-12-22T15:07:38.318283Z |
| **Last byte received** | **2026-12-22T15:07:39.022053Z** |
| Server's own time | 15:07:39 GMT, equal to the second |
| Answer | HTTP 200, 780,683 bytes |
| SHA-256 | `726a1a2af8aef42d801b424b086415b50f6ca33dd2189d6fbd2bcbcb442bf8e5` |
| Git hash | `4dc99cc840566f98c57be5aa02437960371ca7de` |
| Private record | Manifest, SHA-256 `9da9fb69b82cdb38bc6f1f61ee87f29b47c892eb0edba38274b0b2aa739d75c2` |

## 2. Why it was allowed

| Condition | Finding |
|---|---|
| Source identified | Exact file, repository and revision are in our record |
| Permitted by the source | Public repository. Its licence file states CC BY 4.0. Checked at 15:07:16Z: still public, not archived, and this revision is still the newest |
| Authorized by the project | Source SRC-01 in [[Source_Registry]], OD-01 and the Owner's instruction. One attempt, now used |
| No barrier passed | No login, key or limit |

GitHub's automatic licence label reads "Other", because it does not recognise the short licence text.

## 3. Comparison

| Compared with | Result |
|---|---|
| Hash in our claim packet | Equal |
| Git hash in the publisher's own file list | Equal |
| Our historical copy | Equal, byte for byte |
| `perfumes.jsonl` from R1 | 1,479 rows and 19 fields: 0 of 28,101 cells differ |
| Row 644 and row 645 | Each key occurs once. The house key and house name match row 3 of `houses.csv` |
| Release year in both rows | Empty, as recorded in claims 005 and 018 |

Row numbers do not count the header line.

## 4. What this proves, and what it does not

| Proven | Not proven |
|---|---|
| When this copy was retrieved | When the older copy was retrieved |
| That the file is the publisher's file | That its content is true |
| That the claims point to existing cells | That a claim is accepted. No claim was reviewed |
| What the licence file states | That the publisher holds the rights to every field |

The times above belong to this copy only. They are never written onto the older one. `checked_at` and `reviewed_at` stay empty until a person checks and reviews.

## 5. Evidence for all five records

This replaces section 5 of [[DPT-PLAN-015_Retrieval_R1_Result]] and of [[DPT-PLAN-015_First_Record_Evidence_Packet]].

| Record | Claims | File, row | Retrieved (last byte, UTC) | Transcription | Identity | Edition | Source rights | Store | Show |
|---|---|---|---|---|---|---|---|---|---|
| House `afnan` | 027 to 032 | `houses.csv`, 3 | **2026-12-22T14:27:45.330961Z** | Not reviewed: 5 DEFER, 1 UNKNOWN | UNVERIFIED | Does not apply | CC BY 4.0 stated; rights to each field NOT VERIFIED | NOT GRANTED | NOT GRANTED |
| `afnan-9-am` | 001 to 013 | `perfumes.csv`, 644 | **2026-12-22T15:07:39.022053Z** | Not reviewed: 12 DEFER, 1 UNKNOWN | UNVERIFIED | UNVERIFIED | The same | NOT GRANTED | NOT GRANTED |
| `afnan-9-am-dive` | 014 to 026 | `perfumes.csv`, 645 | **2026-12-22T15:07:39.022053Z** | Not reviewed: 12 DEFER, 1 UNKNOWN | UNVERIFIED | UNVERIFIED | The same | NOT GRANTED | NOT GRANTED |
| `mint` | 033 to 039 | `materials.csv`, 257 | **2026-12-22T14:27:46.862367Z** | Not reviewed: 7 DEFER | UNVERIFIED; a material, not yet a note | Does not apply | The same | NOT GRANTED | NOT GRANTED |
| `bergamot` | 040 to 046 | `materials.csv`, 46 | **2026-12-22T14:27:46.862367Z** | Not reviewed: 7 DEFER | UNVERIFIED; a material, not yet a note | Does not apply | The same | NOT GRANTED | NOT GRANTED |

**Totals:** 46 claims, 43 DEFER, 3 UNKNOWN, 0 ACCEPT. 28 feed the first page, 18 come later. Images: none retrieved, none permitted.

## 6. What changes

- U04 no longer waits for a retrieval time. It still waits for U01, U02, U03 and permission.
- The 26 perfume claims keep their reference to `perfumes.csv`. No claim has to be rewritten.
- In [[DPT-PLAN-015_Claim_Review_Register]] the entry "CSV open" is replaced by this note. The register itself stays as it was.
