---
id: IMP-APP-01-S6-SPLIT-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: sanitized-tracker
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, imp-app-01, p30-u03, independent-review, sanitized, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S6 split independent review: sanitized record and finding tracker

SANITIZED, PUBLIC_SAFE. This record is a tracker. It does **not** replace the review, and it is **not** a review. The original review is held privately and has not been edited. This record restates its verdicts and findings in short form and maps each one to its disposition in IMP-APP-01 S7. A disposition marked "addressed" is the author's claim, and the next independent review must verify it.

## 1. Identity

| Item | Value |
|---|---|
| Review | IMP-APP-01 S6 split independent review, 2026-12-15, a focused static review by the continuing independent reviewer of S3 to S5. The reviewer authored none of the S6 work; no delegate took part |
| Original | held privately, 29 541 bytes, SHA-256 `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c` |
| Reviewed SHAs | `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`; Scope A `d21dcb8809c99448b6864014f5799801d72f27e5`; Scope B `8e7cf885a869f152857949a2058790e6a304487c`; Scope C code `82683c05bb0c87edd9c89bb8db73ba483b588d88`, test correction and final image source `7b8eb851c5ed0c20722aa6e57aff88304a122d81`, records `f09936d4495d23faade747d1dd86adc28fb20001` |
| Evidence verified by the reviewer | S6 manifest `447ab297…6fef` (250 entries) and addendum `a678c886…14be` |
| Scope A sanitized record | published separately on the A1-core branch (`2026-12-15_DPT-PLAN-011_A1_Core_S6_Split_Review_SANITIZED`) |

## 2. Verdicts

| Scope | Verdict |
|---|---|
| A: A1-core | READY FOR PUBLICATION AS ACCEPTANCE CANDIDATE at `d21dcb8`. Publication was later authorized separately; Draft PR #41 is open and **not merged** |
| B: W-R7 | **BLOCKED.** The review recommends OD-W7-1 (a) and OD-W7-2 (i) as conditional design directions |
| C: implementation | **BLOCKED** for acceptance and for acceptance-ready publication |

## 3. Scope C findings and S7 dispositions

| # | Finding (short form) | Review status | S7 disposition (author claim; see the S7 report) |
|---|---|---|---|
| C1 | Request deadline: the no-disconnect path could consume D, then a fallback period, then a further full drain. The 250 ms test tolerance could not exclude the extra window | OPEN, medium | **Addressed.** `service/app.py` now uses one absolute cleanup cutoff. The drain cutoff is fixed once, as `min(cutoff, now + drain)`. A new regression module, `test_s7_deadline_cutoff.py`, was RED on the S6 code and GREEN on the fix |
| R1-a, R2 publication, R2 disconnect | Broker generation; publication before response send; disconnect drain | CLOSED | Preserved. The disconnect bound is unchanged |
| T11 / raw M6 | At 005 and 006 the raw predicate shows 24 and 30 PUBLIC EXECUTE results, none reachable. The review recommends keeping the literal raw rule, or seeking a narrow planning amendment | OPEN | **Routed to a separate planning amendment** (M6-PX, docs-only, own local branch, no PR). The raw rule stays the acceptance baseline. The raw skip and its counts are kept |
| T11 samples | M3, M7, M8, M9, M10 and M13 were only partly measured | OPEN | **Addressed (test-only):** M3 for every database plus `pg_hba`, M7 fixed search path and return binding, M8 for every type, and the M9, M10 and M13 dynamic controls |
| T15 | The 405 path accepted any `Allow`; reference freshness and duplicate JSON keys were unchecked; privacy headers were required; the T36 exclusion needed a cross-reference | OPEN | **Addressed (test-only):** exact AT-04 paths, methods and `Allow`; fresh string references; duplicate-key rejection; privacy headers; exact `Content-Length`; the T36 cross-reference added |
| T36 | No real kill and restart at each separate R2, R3 and R4 boundary | OPEN | **Addressed (test-only):** a real process is paused at each of R2, R3 and R4, then SIGKILLed and restarted, and the exact state is asserted. Interrupted R8 stays **AMENDMENT-DEPENDENT** (W-R7) |
| T39 | The DG-1 predicate permitted extra fields; there was no per-negative mapping | OPEN | **Addressed (test-only):** the closed DG-1 shape, a case-to-class map, required-class coverage and in-image suite checks |
| T45, amended T47 | — | AMENDMENT-DEPENDENT | Unchanged |
| T46 | The built-in populations come from the observed catalog, so zero differences cannot ratify membership. The OCI verifier compares the layer **count** and does not recompute the uncompressed diff IDs | BLOCKED | **Review package prepared**, with membership defined from upstream sources and migrations. It has **no** approval effect. T46 and C-PUBLIC-H stay **BLOCKED**. The OCI limitation is recorded as stated |
| B-1 / B-2 / B-3 | Acceptance blockers and conditions | BLOCKED / CONDITIONAL | Unchanged |

## 4. Scope B (W-R7)

- **Review conditions** for OD-W7-1 (a):
  - one authenticated server and operation epoch;
  - reverted transient changes must be covered;
  - state is verified at the signal and compare-and-set boundaries;
  - bounded locks and acknowledgement;
  - a compare-and-set failure does not prove `NOLOGIN`;
  - the zero-backend condition is preserved;
  - other-subject availability is unproved.
- **Review conditions** for OD-W7-2 (i):
  - positive startup evidence for the pre-R5 sweep;
  - phase-specific deadlines and custody.
- **S7 disposition:** proposed successor A1 r4 on the local branch `plan/p30-u03-amendment-a1`. **W-R7 stays BLOCKED** on PB-1, PB-2 and PB-3. Nothing is effective.

## 5. Gates restated by the review (unchanged)

The following stay as the review restated them:
- C-PROV, C-REVAL, D-KC-C, D-TLS, U05, U06, UP-G1, LR-08-B;
- U01 / G-IND, Q-F, BatchA;
- W-R7, T46, C-PUBLIC-H and U03 acceptance: blocked;
- T45 and the amended T47: pending.

Obsidian synchronization of this review: **this record** (S7).
