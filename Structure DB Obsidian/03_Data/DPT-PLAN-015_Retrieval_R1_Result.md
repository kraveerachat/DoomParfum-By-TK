---
id: DPT-PLAN-015-RETRIEVAL-R1
project: DoomParfum By TK
type: evidence_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# Retrieval R1: result

The one retrieval that the Owner approved on 2026-12-22 (choice R1 in [[DPT-PLAN-015_Owner_Decision_Packet_S5]]). It continues [[DPT-PLAN-015_Retrieval_Evidence_Recovery]], which stays unchanged. The files stay private; this note gives names, times and hashes only.

## 1. Result

**All six files were retrieved with real clock times, and all six are identical to the copies of 2026-11-10.** Nothing was imported, published or accepted.

| File | Request sent (UTC) | Last byte received (UTC) | Serves |
|---|---|---|---|
| `LICENSE` | 2026-12-22T14:27:40.114878Z | 2026-12-22T14:27:40.746063Z | Rights |
| `README.md` | 14:27:41.749134Z | 14:27:42.273147Z | Rights, meaning of fields |
| `datapackage.json` | 14:27:43.274795Z | 14:27:43.832619Z | Meaning of fields |
| `houses.csv` | 14:27:44.833807Z | 2026-12-22T14:27:45.330961Z | House `afnan` |
| `materials.csv` | 14:27:46.331753Z | 2026-12-22T14:27:46.862367Z | `mint`, `bergamot` |
| `perfumes.jsonl` | 14:27:47.864603Z | 2026-12-22T14:27:48.469745Z | `afnan-9-am`, `afnan-9-am-dive` |

- **Source:** the public repository `Scento-com/perfume-dataset` on GitHub, revision `086769ecf1add770ea6646bd4d88d39f0e7cddeb`.
- **Clock check:** the server's own time in each answer agrees to the second.
- **Identity check:** HTTP 200, size, SHA-256 and Git hash equal the record of 2026-11-10 for every file.
- **Private record:** `retrieval_manifest.json`, SHA-256 `c508d8b064a47ba7a9e936b1d32025fdd60a3823e5eb74e9bc781d39d7d86f02`. It holds both times, the response headers and the hash of the script.

## 2. Why the retrieval was allowed

| Condition set by the Owner | Finding |
|---|---|
| Sources exactly identified | Yes. The six addresses are in the record of 2026-11-10 |
| Permitted by the source | Yes. Public repository; its licence file states CC BY 4.0. Checked at 2026-12-22T14:27:11Z: still public, not archived, and this revision is still the newest |
| Authorized by the workflow | Yes. Source SRC-01 in [[Source_Registry]], Owner decision OD-01, and this instruction |
| No barrier to pass | Yes. No login, key or limit |

## 3. The five times, kept apart

| Kind of time | Value | May be stored as `retrieved_at`? |
|---|---|---|
| **R1, read from the clock** | Section 1, column "last byte received" | **Yes, for the R1 copies** |
| Retrieval record of 2026-11-10 | 15:19:36Z to 15:19:39Z | Only for the old copies, and only with the note "taken from the saved file" |
| File dates | Various | No |
| Import time, written by the old importer | Various | No |
| Rights check and human review | Rights: licence text read again on 2026-12-22. Human review: **none** | No. They belong in `checked_at` and `reviewed_at`, entered by the person who does them |

R1's times describe R1's copies. They are never written onto the older ones.

## 4. The difference between `perfumes.jsonl` and `perfumes.csv`

The claims for both perfumes name `perfumes.csv`. The approved list of six files contains `perfumes.jsonl` instead. So the CSV was **not** retrieved again.

| Question | Answer |
|---|---|
| Is our CSV the publisher's file? | **Yes.** Its Git hash `4dc99cc840566f98c57be5aa02437960371ca7de` equals the one in the publisher's file list for this revision |
| Do both files say the same? | **Yes.** All 1,479 rows are equal in all 19 fields |
| When was the CSV retrieved? | **Not recorded** |

| Way to close it | Effect |
|---|---|
| **R-CSV: retrieve this one file, with a clock** (recommended) | The claims stay as they are. One small download |
| Use the JSONL file as the capture | No download, but the 26 perfume claims and the U01 manifest would need a changed file reference and a new review |

This does not hold up the human review, because the reviewer compares a claim with the file, not with its retrieval time. It must be settled before U04.

## 5. The five records now

| Record | Retrieval | Still open |
|---|---|---|
| House `afnan` | **ESTABLISHED (R1)** | Identity; permission to store and show |
| `mint` | **ESTABLISHED (R1)** | The same |
| `bergamot` | **ESTABLISHED (R1)** | The same |
| `afnan-9-am` | JSONL **ESTABLISHED (R1)**; CSV open | R-CSV; identity and edition; permission |
| `afnan-9-am-dive` | JSONL **ESTABLISHED (R1)**; CSV open | The same |

## 6. Rights

- The licence file is unchanged: it states CC BY 4.0 and asks for the credit "Scento" with a link to the database.
- GitHub's automatic licence label shows "Other". It does not recognise the short text. The text itself is clear.
- The publisher writes that its facts come from the houses' own pages and from authorized shops. That is its own statement; whether it holds the rights to every field is still NOT VERIFIED.
- Permission to store and to show: **NOT GRANTED** by the project. Images: not covered by this licence.

All 46 claims keep their state: 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
