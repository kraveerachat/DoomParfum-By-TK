---
id: IMP-APP-01-S5-FOCUSED-DELTA-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S5: focused independent delta review, sanitized record

PUBLIC_SAFE. This record imports the S5 focused independent delta review in sanitized form and tracks its findings.
- Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].
- Previous record: [[2026-12-14_IMP-APP-01_S4_Focused_Delta_Review_Record]].
- Remediation: [[2026-12-14_IMP-APP-01_S6_Report]].

The original review is retained, unmodified, in the Owner-designated private review-output location, which is not published here. This file is a sanitized import, not the review. It does not replace the review. The only closures recorded here are the ones the reviewer stated.

## Binding of the original

| Property | Value |
|---|---|
| Title | IMP-APP-01 S5 focused independent delta review |
| Size | 29,762 bytes |
| SHA-256 | `440242c86aced9bcc80d86188c78d6aa8418545efef0be492adbcfb9050f589c` |
| Verified | In S6: at session start and again before this record. The original was opened read-only and never edited. |

## Reviewer provenance (as stated in the review)

- **Reviewer:** Codex, continuing the independent reviewer of S3 and S4.
- **Authorship:** it authored none of the S5 code, amendment or author evidence. No other reviewer was delegated.
- **Independence:** independent static review is satisfied **for this checkpoint**. U01 G-IND is separate and stays open.
- **Basis:** runtime observations are retained **author** evidence. The reviewer checked their integrity, scope and correspondence to source. It found that all 233 entries in the S5 private manifest matched.

## Bound refs (as stated in the review)

| Ref | SHA |
|---|---|
| GitHub `main`, approved planning PR #39 merge | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| S4 code / S4 records | `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` / `43357d48b01723fdcb69173aaf546668fa65bc6b` |
| S5 code / S5 records | `92f0d5636fe3083606208b472b4e15a7a78f131a` / `780f58aae471afa8333da9571b83563504ef139a` |
| A1 r2 / A1 r3 | `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` / `d73746f3a7281aed100036a6bffda2c576da0b30` |

## Verdict (as stated in the review)

- **A1-2: REQUEST-REVISION.** Bundled A1 r3 is **BLOCKED** for publication as an acceptance candidate and for Owner merge. Three things are missing:
  - an enforceable continuity condition through R8;
  - a consistent recovery order;
  - a resolution of the signalling guarantee.
- **A1-1, A1-3 and AT-04-M1 are READY on technical review.** A standalone docs-only package is **CONDITIONAL**. It needs Owner authorization, a fresh exact diff review and Human Owner merge.
- Implementation publication as acceptance-ready is **BLOCKED**, and U03 acceptance is **BLOCKED**.
- **T46 BLOCKED. C-PUBLIC-H BLOCKED.** The reviewer makes no allowlist recommendation.
- Gate states:
  - B-1: **BLOCKED**;
  - B-2: **CONDITIONAL**, not satisfied;
  - B-3: **CONDITIONAL**.
- No gate is advanced by the review.

## Finding tracker

Status values:
- **CLOSED (by review):** closed by the reviewer, not by the author.
- **REMEDIATED-PENDING-REVIEW:** an S6 author correction exists and awaits independent delta review.
- **PARTIAL:** part of the minimum remaining action was done in S6; the rest is listed.
- **AMENDMENT-DEPENDENT:** it awaits an effective amendment.
- **OPEN:** not addressed in S6.
- **BLOCKED:** stays blocked.

No BLOCKED item is reclassified here, and author verification is not independent acceptance.

| ID | Finding (short) | S5 review status | S6 status |
|---|---|---|---|
| R1-a | Stale-generation refusal stops the current binding | **CLOSED (by review)** | CLOSED (by review); evidence preserved |
| R1-c | L/G ownership negatives; T11 per-prefix G1 comparison and raw M6 reading | CLOSED for the L/G ownership negatives; OPEN for the T11 prefixes | T11: REMEDIATED-PENDING-REVIEW for the exact per-prefix G/L comparison. The raw M6 EXECUTE reading is **CONTRACT-OPEN**: 24 and 30 raw entries at 005 and 006, 0 reachable. Resolving it is an ordinary governance question, and S6 does not decide it |
| R2 / callback | Revoke issued sessions whose cookie did not reach the ASGI send; bound the disconnect drain; test the remaining windows | OPEN, narrower | REMEDIATED-PENDING-REVIEW (code `82683c0`) |
| R2 / AT-04 | 405 annex | READY as design; AMENDMENT-DEPENDENT for conformance | AMENDMENT-DEPENDENT: moved into the proposed standalone A1-core, not yet effective |
| R3 / E-SUB-1 | Evidence closed; A1-1 not yet effective | AMENDMENT-DEPENDENT | AMENDMENT-DEPENDENT: A1-core proposed; the S6 image pair was re-verified |
| R3-adv | Authlib advisory discrepancy and attestation limitation | Retain | RETAINED |
| R4 / W-R7 | Continuity through R8, recovery order, availability | OPEN (REQUEST-REVISION) | **BLOCKED**: an Owner design decision is requested, and no speculative revision was written |
| R5 / T46 | Image descriptor chain, independent expected membership, allowlist disposition | BLOCKED | BLOCKED. The descriptor chain was verified offline in S6. The independent built-in membership is still not supplied |
| R6 | T11, T15, T36 and T39 gaps; T45 and T47 dependent on W-R7 | OPEN | T11, T15, T39: REMEDIATED-PENDING-REVIEW. T36: OPEN, not addressed in S6. T08: CONDITIONAL, preserved. T45, T47: AMENDMENT-DEPENDENT |
| R7 / H1 | Strict result boundary | Evidence CLOSED; B-3 CONDITIONAL | Repeated on the S6 pair; strict rejection at D preserved |
| R8 | Amendment routing | BLOCKED bundled; CONDITIONAL separately | Split done under Owner instruction: A1-core proposed, and W-R7 stays on its own branch. Both are local only |
| R9 | Evidence and scope deviations | Baselines verified; deviations retained | Retained. Filenames were recorded in advance in every S6 worktree. Each run used a fixed, read-only launcher copy, and no launcher was edited while its run was active |
| A1-1 / A1-3 / AT-04-M1 | Docs-only items | READY on technical review | In proposed A1-core; byte equality was verified |
| AT-08 | Uniform 401 | Retain | RETAINED |
| B-1 / B-2 / B-3 | Gates | BLOCKED / CONDITIONAL unsatisfied / CONDITIONAL | Unchanged |

The S6 report gives the details, tests and evidence for each row.
