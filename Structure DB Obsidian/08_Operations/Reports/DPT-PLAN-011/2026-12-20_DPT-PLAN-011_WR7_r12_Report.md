---
id: DPT-PLAN-011-WR7-R12-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, w-r7, rotation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment W-R7 r12 (S11)

PUBLIC_SAFE. The review original is held in the Owner's private evidence store and is cited by SHA-256 only. Nothing was pushed, opened or merged in this session. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S11 Integrated Technical Remediation and Integration", §2 (OD-W7-3 to OD-W7-7 directions) and §5 (W-R7 r12). Classification C: a continuation on branch `plan/p30-u03-wr7-standalone` and Draft PR #44. No new task and no new PR.
- **Boundaries kept:**
  - design revision only, with no runtime implementation, no C-PROV and no operator procedure;
  - the copied blocks §4.1, §6.3 and §8.1 stay byte-identical;
  - A1-core and IDX-1 are untouched;
  - PB-1, PB-2 and PB-3 stay unresolved.

## 2. Review addressed

The Owner commissioned the S10 consolidated independent technical review of r11 at `bb899733a7d592436a5aee62a01d88e198f4e226` (records `bca729af16f692dcc07c1df4aee972ffdadc93f3`). Its original is held privately: 55,524 bytes, SHA-256 `28dc24b66b97bf48a5ce2020c55226540322ada453d373e7f32e2b61360a7c2e`. Verdict on W-R7 r11: **REJECT**. It raised five findings:
- S10-W7-01 (BLOCKER): the locked WAL frontier;
- S10-W7-02 (BLOCKER): admission authority;
- S10-W7-03 (HIGH): stale emergency authority;
- S10-W7-04 (HIGH): isolation claims;
- S10-W7-05 (HIGH): T47 bindings.

## 3. r12 (`30271bc`)

The corrections are collected in the new normative §6.16, which takes precedence over §6.13 to §6.15:
- **(a) S10-W7-01.** T is the insertion frontier `pg_current_wal_insert_lsn()`, captured once after the lock. A bounded wait follows until the flush position reaches T, then continuous readable coverage of [E-lsn, T) is required for both W-3 and W-3b. A timeout or a gap quarantines the run. Corrected in place: P16, W-3, W-3c, C-11 and §6.15 (d). New: IL-42 and NC-W7-24.
- **(b) S10-W7-02.** A C-PROV admission epoch, with corrections in place to B-0 extended, B-S by restart and IL-27. New: PR-1b, IL-43 to IL-46 and NC-W7-25. It has these parts:
  - AE-1, admission close;
  - AE-2, a host-attested drain that matches every backend process to a published `pg_stat_activity` row;
  - AE-3, refusal when authority is unknown;
  - the gate G-ADM, which admits only the run's operator session and its recorded retirement probes;
  - a C-12 recheck bound to E-inc.
- **(c) S10-W7-03.** GT-4a applies in every GT, the emergency GTs included: current ledger ownership, and no newer generation or run. A stale run issues no mutation and leaves recovery to the current owner, or the binding stays quarantined. New: PR-2a, IL-31 (b) and NC-W7-26.
- **(d) S10-W7-04.** Standalone predicate tests are separated from full-flow controls:
  - in the NC table, C-4, C-6 and C-7 are now "unit predicate only";
  - NC-W7-22 and NC-W7-23 are predicate tests, each with a full-flow refusal control at E recording;
  - NC-W7-17 is a predicate test on an independent WAL fixture;
  - IL-21 and NC-W7-17b are combined controls;
  - W-3e is corrected.
- **(e) S10-W7-05.** Every §11 row names its U03-T47 binding:
  - IL-12, IL-22 and IL-26 bind to R-h;
  - IL-15 binds to R-l and R-r (4);
  - IL-16 binds to R-h;
  - IL-17 binds to R-r (1), and IL-18 to R-r (2);
  - IL-19 binds to R-s (8).

  §12 U03-T47 is corrected accordingly. The semantic verification of all 62 rows stays open.
- **(f) Owner directions** of 2026-12-20, recorded in §15 (design revision only):
  - OD-W7-3: W + P + B;
  - OD-W7-4: H after qualification, otherwise N;
  - OD-W7-5: preserve (a);
  - OD-W7-6: continue Draft PR #44;
  - OD-W7-7: B-H with proven history, otherwise a qualified B-S.
- §10.4 lists the new specified-not-run items. That includes the author's re-reading of the REL_16_16 source lines the review cites, which is open.
- Document: 979 lines, 175,465 bytes, Git LF SHA-256 `d95643e8207e5ed59c7ac4b76b640b32b4c10e1edf5ebfe2ce6a3d3adc62b994`.

## 4. Integration

`origin/main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` (the PR #42 merge) is merged into the branch as `cce037f`. It is a non-destructive merge with no force-push. The conflicts were append-only record sections (the DPT-PLAN-011 task note, Agent_Run_Log and Change_Log), and both sides were kept in full; a line check showed no line of either side missing. The merge does not touch the amendment.

## 5. Checks

- The copied sections §4.1, §6.3 and §8.1 are byte-identical to r11 (checked by section hash before and after the edit). The S10 review had confirmed their four A1 r3 block hashes.
- `database/validate_docs.py`: 35 errors, unchanged from the branch baseline (the inherited diagnostics).
- `git diff --check`: clean.
- Privacy and secret scan of the added lines: no private paths, no account details, no credential patterns.

## 6. Gate status

W-R7 / A1-2 stays **BLOCKED**. PB-1, PB-2 and PB-3 are **unsatisfied**. U03-T45 and the amended U03-T47 are AMENDMENT-DEPENDENT. r12 has **not** been reviewed, and an exact-SHA independent re-review is required. No independent closure is claimed.

## 7. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-wr7-standalone` |
| r12 commit | `30271bc` |
| Merge of `origin/main` | `cce037f` |
| Records commit | follows this report |
| PR | Draft #44 (published head `bca729af`). r12 is `LOCAL_ONLY` / `NOT_PUSHED`, and pushing it needs a fresh bounded authorization (PUB-S11 packet) |
