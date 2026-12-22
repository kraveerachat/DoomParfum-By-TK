---
id: DPT-PLAN-015-RETRIEVAL-EVIDENCE
project: DoomParfum By TK
type: evidence_report
status: proposed
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, provenance]
source_of_truth: "../../README.md"
---

# Retrieval evidence for the five records

Search of the authorized local project records on 2026-12-22, read-only. Nothing was downloaded, and no website was opened. The source files and logs stay private; this note gives file names, hashes and times only. It continues section 1 of [[DPT-PLAN-015_Five_Record_Source_and_Rights_Register]] and option A in section 5 of [[DPT-PLAN-015_Field_to_Page_Mapping]].

## 1. Result

**A retrieval record from 2026-11-10 was found.** It covers all five records, with one difference for the two perfumes. It is good evidence, but not perfect, so the Owner decides whether it may serve as the database's `retrieved_at`.

| Record | File in the retrieval record | Recorded time (UTC) | Same bytes as the pinned file? | Finding |
|---|---|---|---|---|
| House `afnan` | `houses.csv` | 2026-11-10T15:19:36.956780Z | Yes | RECORDED |
| Material `mint` | `materials.csv` | 2026-11-10T15:19:37.803399Z | Yes | RECORDED |
| Material `bergamot` | `materials.csv` | 2026-11-10T15:19:37.803399Z | Yes | RECORDED |
| Perfume `afnan-9-am` | `perfumes.jsonl` | 2026-11-10T15:19:36.062785Z | Different file, same 19 field values at the same position (644) | RECORDED for the JSONL file. The pinned CSV file has **no recorded time** |
| Perfume `afnan-9-am-dive` | `perfumes.jsonl` | 2026-11-10T15:19:36.062785Z | Different file, same 19 field values at the same position (645) | As above |

The earlier statement "NOT ESTABLISHED" was correct for what had been searched then. It is refined here, not rewritten.

## 2. What the retrieval record says

`acquisition_manifest.json`, SHA-256 `be5549f1ea30ea1c31cc7cfe5f0015689923f76a40a130c202c132c76a8be2d2`, is part of a private data package made on 2026-11-10. For each of six files it records the full source address at dataset revision `086769ecf1add770ea6646bd4d88d39f0e7cddeb`, HTTP status 200, size, SHA-256, the Git blob hash (expected and found, all equal) and a field named `retrieved_at_utc`. The licence, readme and descriptor files are included.

| File | SHA-256 |
|---|---|
| `perfumes.jsonl` | `695d9e7b5a61bb482ab84e04ae82806ca684bd26fab95b2c8e2931b6d561dfe2` |
| `houses.csv` | `f076db1629fc1c07fe417811a55891bbfe70991319bf5c520766253f80cc9c18` |
| `materials.csv` | `9b342c803f0b370e96106a4dff0ae56f1f5340bdc82c6e32d180473a9f31764c` |

**Its weakness.** Every recorded time equals the modification time of the saved file, to the microsecond. So the value was very probably read from the saved file and not from a clock at the moment of the request. It shows when the download was written to disk.

**Why it is still more than a file date.** It was written down as a retrieval record in the same work session, next to the address, HTTP status and hashes. Two other recorded times surround it:

| Time (UTC, 2026-11-10) | Event | Basis |
|---|---|---|
| 15:12:07 | Plan merged; the record quotes it | GitHub event time |
| 15:17:51 | Session folder named | Folder name `20261110-221751` (local time, +07:00) |
| **15:19:36 to 15:19:39** | **Six files retrieved** | `retrieved_at_utc` |
| 15:30:40 | Package closed, all files hashed | `created_at_utc` in the package manifest |

Even without the exact seconds, the retrieval lies between 15:17:51 and 15:30:40 UTC.

## 3. Everything found, by kind of evidence

| Evidence | Time | Kind | Usable as a retrieval time? |
|---|---|---|---|
| Agent run log, entry RUN-20261110-P1: six files of the same revision fetched to a temporary folder | 2026-11-10, no clock time | Log written at the time | Date only. Those copies no longer exist |
| `acquisition_manifest.json` (section 2) | 2026-11-10T15:19:36Z to 15:19:39Z | Retrieval record made in the same session | **Yes, if the Owner accepts its basis** |
| Second retained copy, with `perfumes.csv` and `VERIFIED_SOURCE_PROVENANCE.json` (SHA-256 `e6b41a99cf2363ace1c297efd83b5f2f5ad241cfd9332ec73117fcef2fc2945c`): "downloaded pinned GitHub URL" | No time field | Provenance without a time | No |
| File dates of that second copy | 2026-11-11, about 18:48 (+07:00) | File modification date | **No** |
| Snapshot audit | 2026-11-11 | Audit date | **No** |
| Package and handoff manifests | 2026-11-10 and later | Report or packaging date | **No** |
| `retrieved_at` in the first local test database | Import time | The importer `database/scento_etl.py` fills it with the database clock | **No** |

The last row matters for U04: **the existing importer must not be reused for this field.** It would store the import time under the name of a retrieval time. It fills `checked_at` (rights) and `reviewed_at` (selection) the same way, so a rights check or human review would also get a false time.

Session transcripts of the earlier agent may contain the exact command time. They lie outside the project records and were not opened.

## 4. Report for each record

### Perfume `afnan-9-am` (claims 001 to 013)

- **Established:** revision, address, HTTP status, hash and recorded time for `perfumes.jsonl`; all 19 fields equal the pinned CSV row.
- **Not established:** when the pinned `perfumes.csv` was retrieved.
- **Choice:** cite the JSONL file as the capture, or retrieve again (section 5). The claims in U01 name the CSV file, so citing JSONL needs a stated change of reference.

### Perfume `afnan-9-am-dive` (claims 014 to 026)

- The same as `afnan-9-am`. Position 645 in both files.

### House `afnan` (claims 027 to 032)

- **Established:** revision, address, HTTP status, hash and recorded time for exactly the pinned file.
- **Not established:** that the time was read from a clock during the request.

### Material `mint` (claims 033 to 039)

- The same as the house, for `materials.csv`, position 257.

### Material `bergamot` (claims 040 to 046)

- The same as `mint`. Position 46 in the same file.

A retrieval time says when the data was copied. It says nothing about whether the values are right, which edition they describe, or whether they may be shown. All 46 claims keep their state.

## 5. Proposal: one new retrieval with a real clock

NOT AUTHORIZED. Nothing below has been done.

| Step | Rule |
|---|---|
| Scope | The same six files at the same revision, from the same public address. No other page, image or record |
| Before | The Owner approves this exact list. The licence text is checked again and dated |
| During | For each file, note the clock time before the request and after the last byte, in UTC, with the HTTP status and response date header |
| After | Size, SHA-256 and Git blob hash must equal the recorded ones. If one differs, stop and report; do not replace the old copy |
| Record | A new manifest, kept privately, with both clock times. `retrieved_at` is the time after the last byte |
| Old evidence | Kept. The new time describes the new copy and is never written onto the old one |

It takes six small downloads and gives one uniform basis for all five records.

## 6. Decision for the Owner

| Choice | Effect |
|---|---|
| **R1. Approve the new retrieval in section 5** (recommended) | One clean basis for all five. The 2026-11-10 record stays as support |
| R2. Accept the 2026-11-10 record as it is | No download. For the perfumes, the capture reference changes to the JSONL file. The stored basis must say "time taken from the saved file" |
| R3. Leave it open | Review can go on, but nothing can be stored |

R1 and R2 answer evidence point E1 only. The review of claims can start before this is decided; U04 cannot.
