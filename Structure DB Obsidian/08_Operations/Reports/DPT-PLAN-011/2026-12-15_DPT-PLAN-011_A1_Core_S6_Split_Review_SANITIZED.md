---
id: DPT-PLAN-011-A1-CORE-S6-SPLIT-REVIEW-SANITIZED
project: DoomParfum By TK
type: independent_review_record
status: final
owner: human-owner
classification: SANITIZED
updated: 2026-12-15
tags: [doomparfum, planning-amendment, independent-review, p30-u03, sanitized]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Sanitized record: IMP-APP-01 S6 split independent review, Scope A (A1-core)

SANITIZED. `PRIVATE_EVIDENCE_NOT_PUBLISHED`. An Owner-approved private vault holds the original review. Private custody and backup are recorded only in the Owner's private record. This record is written separately and is **not** identical to the original. It reconciles only the Scope A part, under `DEVELOPMENT_WORKFLOW.md` §6.2.1. The original is not modified.

## Original

| Field | Value |
|---|---|
| Title | IMP-APP-01 S6 split independent review |
| Date | 2026-12-15 |
| Reviewer | Continuing independent Codex reviewer from S3–S5. Non-author for S6; no delegate. |
| Bytes | 29 541 |
| SHA-256 | `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c` (recomputed 2026-12-15 before publication; matches the Owner-stated value) |
| Scope A reviewed SHA | `d21dcb8809c99448b6864014f5799801d72f27e5` on `plan/p30-u03-a1-core`, single direct child of `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| Review kind | Focused static review; read-only. Runtime observations come from retained author evidence. |

## Scope A verdict (quoted in substance)

**READY FOR PUBLICATION AS ACCEPTANCE CANDIDATE** at `d21dcb8809c99448b6864014f5799801d72f27e5`. Technically ready for Owner merge, subject to the Owner's publication authorization, verification of the exact published diff, acceptance and merge. Scope A has no dependency on Scope B or Scope C.

The reviewer found:

- the three normative excerpts exact against the reviewed Git blobs (E-SUB-1 1 996 bytes `5ab2f332…2030`; A1-3 1 305 bytes `f5191083…da21`; AT-04-M1 r3 1 164 bytes `8989c27a…d013`), and the supporting necessity paragraph (§3.2) exact against A1 r2 (653 bytes, `363c31a3…4643`);
- four added and four append-only modified Markdown files; no A1, r2 or r3 commit inherited;
- IDX-1 changes only its location, proposing amendment and effective-with attribution;
- the 405 exception, on merge, applies only to the three exact sign-in paths; every other `invalid_request` stays 400;
- 38 validator diagnostics, all traced to pre-existing entries; zero secret-pattern candidates;
- no source, test, migration or accepted-document change.

## Required correction and its disposition

| Finding | Disposition |
|---|---|
| The draft PR description's verification note overstates where its evidence lives: the handoff gives excerpt and input hashes, not a hash for each changed file. The handoff's §1 refers to a task subsection without the head SHA. Put the exact reviewed SHA in the publication metadata and cite the handoff for the hashes it actually gives. The normative candidate needs no correction. | **Applied in the outgoing PR #41 description only** (2026-12-15). The committed draft and handoff stay as committed (historical records). The reviewed tree is unchanged. |

## Observation by this reconciliation (not a review finding)

The original prints the A1-core Git LF blob SHA-256 with 61 hex characters (`62a9d27e…255fe9af88e5…f69c5`). Recomputation at the reviewed SHA gives 18 156 bytes (equal to the review's size) and `62a9d27e4159f5541e4bc8349255fe9cf9af88e5a34075b622f155710f8f69c5`. The printed value drops the three characters `cf9`. Prefix, suffix and size agree. This record treats it as a transcription slip in the original, not as a content difference. The original is not corrected.

## Not accepted by this record

The original also gives Scope B (W-R7: **BLOCKED**, with conditional design recommendations) and Scope C (implementation: **BLOCKED** for acceptance and acceptance-ready publication) verdicts. Neither is reconciled or accepted here. They belong to their own branches and records.

Gate states named by the review, unchanged: B-2 conditional on accepted image evidence; W-R7, T46, C-PUBLIC-H and U03 acceptance BLOCKED; T45 and amended T47 pending; C-PROV unresolved; U01 / G-IND unchanged.

A review is not a gate approval. Only the Human Owner merge makes A1-core effective.
