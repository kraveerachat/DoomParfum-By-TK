---
id: IMP-APP-01-S7-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-for-independent-review
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, p30-u03, review-handoff, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S7: independent review handoff

PUBLIC_SAFE. This is a handoff, not a review. The author cannot accept this work. The verdict stays **BLOCKED** until an independent review closes it.

## 1. Exact review targets (local branches, not pushed)

| Target | Branch | SHA |
|---|---|---|
| Scope C code and tests | `feat/p30-u03-disposable-principal` | `1e28c0933f0e1fb32f56ccbec96635fb0bc7966b` (C1 fix), `3089b9c` and `17b5e33` (T15, T36, T39, T11), `d5588397e9d13e7ee5b4a157442590488229ea66` (test fix; **final image source**), `1cb9289` (T46 fixture), then the S7 records commit (see `git log`) |
| Scope B: A1 r4 | `plan/p30-u03-amendment-a1` | `26de43031445a7324e855320add3819daa852577`; handoff `2026-12-15_DPT-PLAN-011_A1_r4_Review_Handoff` (on `plan/p30-u03-amendment-a1`) |
| Raw M6: M6-PX | `plan/p30-u03-m6-prefix-exception` | `6d1ac808b6445f29afdbd18f92bafba5c77dfc03` |
| Scope A: A1-core | Draft PR #41, head `d21dcb8` | not changed in S7 |

Base for Scope C: S6 records `f09936d4495d23faade747d1dd86adc28fb20001`. Migrations 001–009 are unchanged.

## 2. Questions

1. **C1.** Does `service/app.py` now bound every post-deadline wait by one absolute cutoff, including the cancel wait, the anomaly fallback and the drain? Is the S6 disconnect bound preserved? Do `test_s7_deadline_cutoff.py` and the RED/GREEN evidence demonstrate this?
2. **T11.** Are the M3, M7, M8, M9, M10 and M13 comparisons exact? Is the raw-M6 skip correctly kept as CONTRACT-OPEN?
3. **T15.** Does the oracle now bind exact AT-04 paths, methods and `Allow`, fresh references, duplicate-key rejection, privacy headers and the closed shape?
4. **T36.** Are the R2, R3 and R4 pause points genuine, independent boundaries? Do the post-restart assertions match the restart table?
5. **T39.** Is the closed DG-1 oracle correct? Does the case-to-class map cover every applicable negative case?
6. **Incident (§7 of the report).** Is the `test_signature` correction test-only and sufficient?
7. **T46.** Re-derive the source-defined membership ([[2026-12-15_IMP-APP-01_S7_T46_Allowlist_Review_Package]]). This needs no decision on approval, which is the Owner's.
8. **A1 r4 and M6-PX:** see their handoffs and texts.

## 3. Evidence available on request (held privately)

- The runs: `c1-red`, `c1-red2`, `c1-green`, `c1-nodb-regress`, `t15-controls`, `t36a`, `t11a` (failed), `t11b`, `wr7-exp1` (failed), `wr7-exp2`, `s7final` (failed, incident) and `s7bfinal`.
- The incident probes.
- The final-image checks: parity, E-SUB-1, T29, static start-up and T39.
- The T46 render evidence and the PostgreSQL REL_16_16 source copies.
- A SHA-256 manifest of all of these.

## 4. Gates kept

The following gates are unchanged:
- W-R7 BLOCKED;
- T45, the amended T47 and interrupted R8 AMENDMENT-DEPENDENT;
- T46 and C-PUBLIC-H BLOCKED;
- raw M6 CONTRACT-OPEN;
- B-1 BLOCKED, B-2 CONDITIONAL (not satisfied), B-3 CONDITIONAL;
- C-PROV, U01 / G-IND, Q-F and BatchA open.
