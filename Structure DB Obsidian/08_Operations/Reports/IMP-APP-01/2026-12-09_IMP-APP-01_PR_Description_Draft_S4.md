---
id: IMP-APP-01-PR-DRAFT-S4
project: DoomParfum By TK
type: pr_description_draft
status: draft
owner: human-owner
updated: 2026-12-09
tags: [doomparfum, implementation, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Draft PR description: IMP-APP-01 after S4 (not published)

PUBLIC_SAFE. **Unpublished draft.** No push and no PR were made. Publication needs separate Owner authorization, and it waits until the amendment is effective and an independent reviewer has closed the S3 findings. Status: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`. It supersedes [[2026-12-06_IMP-APP-01_PR_Description_Draft_S3]] as the current draft; that file is unchanged.

---

**Title:** feat(service): P30-U03 disposable application principal (IMP-APP-01), S4 remediation

**Branch:** `feat/p30-u03-disposable-principal`. Final code checkpoint `d2a5adb45eb7d82709cc56cc41b9ae677707ade5`. **Draft. Not acceptance-ready.**

## Summary

This draft adds the S4 corrections for the S3 consolidated independent review (verdict BLOCKED until independent closure) to the disposable U03 principal implementation (planning PR #39):

- **Runtime reload, refusal and start-up.** Reload and refusal are wired through the per-binding authority transition, with snapshot currency checked around admission. The start-up G1 check is added, and 009 no longer adopts a pre-existing role.
- **Database work.** Cancellation, late-result rejection and observed ACK/CLOSED dispositions.
- **HTTP.** Exact-method FastAPI routes, session-end Origin checks and LO-02 cookie clearing, budget-first callback accounting, T8 → T9 before purge, disconnect propagation, PV-14 and claim-time sampling.
- **E-SUB-1.** Structured probe; installed set vs lock on the final image pair.
- **T46.** A successor comparator and candidate (not accepted).
- **Coverage.** A provisioning ledger independent of observed group membership; runtime tests for R-e, R-l, R-m, R-q, T05, T09 and T17; corrected T47 mappings.
- **H1.** Worker slots tied to the actual thread exit and restored on start failure; stalled-send and two-worker measurements.

No normative change from the unmerged Amendment A1 r2 is implemented. The 405 + `Allow` behaviour is the S3 behaviour, and the A1 r2 W-R7 fence exists only as an experimental, non-effective test module.

## Tests

Final image pair (runtime `sha256:7ca8a749…74c5`, test `sha256:1fe1a34a…5c17`):
- 281 run, OK, 2 skipped (run `s4final2`);
- E-SUB-1 probe identical in both images;
- installed set = lock in both images;
- T29 containment OK;
- T39 PASS (10 asserted negative cases).

RED/GREEN history and every run hash: [[2026-12-09_IMP-APP-01_S4_Report]] §6–§7.

## Gates (unchanged)

- B-1 BLOCKED. B-2 CONDITIONAL and not satisfied. B-3 CONDITIONAL.
- T46 and C-PUBLIC-H BLOCKED.
- T36 genuine restart not demonstrated. T45 and T47 depend on the amendment.
- U01/G-IND, C-REVAL, D-KC-C, D-TLS, C-PROV, U05, U06, UP-G1 and LR-08-B unchanged.

## Merge order

1. Independent review of A1 r2, then the Owner's merge of the amendment (separate docs-only PR).
2. Integrate the effective amendment.
3. Independent delta review of this branch ([[2026-12-09_IMP-APP-01_S4_Delta_Review_Handoff]]).
4. The Owner's review and merge.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
