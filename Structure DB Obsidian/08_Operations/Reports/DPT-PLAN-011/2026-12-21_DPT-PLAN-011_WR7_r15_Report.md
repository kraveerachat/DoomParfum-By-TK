---
id: DPT-PLAN-011-WR7-R15-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, planning-amendment, p30-u03, w-r7, rotation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment W-R7 r15 (S14)

PUBLIC_SAFE. The review original is held in the Owner's private evidence store and is cited by SHA-256 only. Nothing was pushed, opened or merged in this session. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S14 Targeted Remediation and M6-PX Planning Closeout", Workstream C. Classification A: a continuation on branch `plan/p30-u03-wr7-standalone` and Draft PR #44, with no new task and no new PR.
- **Boundaries kept:**
  - planning revision only: no runtime implementation, no C-PROV, no operator procedure and no experiment;
  - the copied blocks §4.1, §6.3 and §8.1 stay byte-identical;
  - S12-W7-01's accepted resolution (§6.17 (a) (4)) is preserved unchanged;
  - A1-core, IDX-1, the revision history, OD-W7-1 to OD-W7-7 and C-PROV's status (not authorized) are untouched;
  - PB-1, PB-2 and PB-3 keep their actual state: unsatisfied;
  - no precedence layer: every correction is made at the clause that governs its topic.

## 2. Review addressed (sanitized)

The S13 consolidated independent runtime verification and delta review covered r14 at `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c`. The original is held privately: 41,431 bytes, SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11`. Its evidence manifest has 196 entries (SHA-256 `449d5536081869518730401ff794289c72e497170628d4d9f959fe89ff8a8611`), and all 196 were re-verified at the start of S14. Verdict on W-R7 r14 planning readiness: **REJECT**.

| Finding | Status after the review | Residual named by the review |
|---|---|---|
| S12-W7-01 (HIGH) | **Resolved** (design). The reviewer reproduced `wr7-exp7`'s r13 and r14 predicates with the same output hash | none |
| S12-W7-02 (HIGH) | Partly resolved | The bypass vocabulary conflicted: "only IL-6 (F2)" against NC-W7-25's removal of AE-2 and the per-check controls' removed C-k. IL-6 (F2)'s bypass omitted PR-1a. IL-8's survivor was not accounted for. IL-42 / NC-W7-24 and IL-6 (F1) asserted guards after the GT had already aborted |
| S12-W7-03 (HIGH) | Partly resolved | §6.18 (c) and §12.2 (5) restarted counting inside the same epoch after a foreign E change. R-s item (8)'s "not detected" was broader than the predicate fixture and the bypassed PB-1 residual |

**Owner decision recorded with this review (S14 instruction):** the Owner accepts the disclosed continuing non-author lead reviewer provenance, subject to the governing independent-review requirements and the verified fresh isolated reviewer scopes. No strict fresh-lead eligibility and no formal U01 G-IND are claimed.

## 3. r15 (`27e144bd3d4e78581adccabdf6feafe623c38156`)

**S12-W7-02, corrected in place:**
- **§6.6:** C's checks run in the listed order (C-6b between C-6 and C-7). After the first failure, no later check runs.
- **§6.17 (b) (ii):** every full-flow control lists its guards in the run's order and states its **first actual refusal**. The harness asserts three things: every guard before it ran and passed; the refusal is the stated one; nothing after it ran. A guard after the first refusal is never asserted of that run: its verdict is a counterfactual, taken from its predicate fixture or from a weakened run in which it actually runs.
- **§6.17 (b) (iii):**
  - A **target weakening** (the subject of a negative control) is distinct from a **collateral bypass**.
  - A collateral bypass is allowed only for a second session of an approved operator identity: (F2) and the controls that reuse its writer, and the operator-overlap controls (IL-9, IL-28, IL-31, NC-W7-26). Its list is always {G-ADM (1) with PR-1a; the C-12 admission attestation}.
  - **Void rule:** a weakened run asserts a wrong R8 (a) only when every guard other than the target actually runs and passes.
- **IL-42 / NC-W7-24:** the guards are ordered. C-11 is the first actual refusal, and C-12 and C-13 do not run. AE-3 and the C-12 attestation are counterfactual in the unweakened run and actually run in NC-W7-24's weakened run. The insertion-frontier target T, the flush wait to ≥ T, both variants (asynchronous commit and rollback) and quarantine on timeout are stated.
- **IL-6 to IL-8 (F1):** a non-approved writer reaches the server only with a session from before AE-1, and its authority then fails PR-1's check in the run's first GT. G-ADM or the first GT is therefore the first actual refusal, and C-7 and C-11 are not reached.
- **IL-6 to IL-8 (F2):**
  - The writer is S2, a second session of an approved operator identity O, and the bypass now includes PR-1a.
  - The control states its order (open after the first GT, the net-zero write, end and verified absence before the next GT), the guards that pass, the baseline R8 (a) "only under the bypass" and option W's first refusal, C-11.
  - **IL-8's survivor:** an ordinary role U whose session predates AE-1. Under B-H, the baseline reaches R8 (a) under the bypass. Under B-S, C-12's boundary item refuses first (with W, C-11).
- **NC-W7-25:** AE-2 is the target weakening, with no other guard disabled. The held startup is of a role of known, unrelated authority, under B-H. The unweakened first refusal is AE-2, and the void rule applies.
- **§11:** the IL-6 to IL-9, IL-21, IL-25, IL-28, IL-31 and IL-42 rows; NC-W7-1 to NC-W7-12 (the removed C-k is the target); NC-W7-16, NC-W7-20, NC-W7-24 and NC-W7-25; and the per-check rows:
  - **C-8:** isolated only by the dropped-role variant. The extra-superuser and second-operator variants are refusal controls.
  - **C-9:** a unit fixture only, because W-R7-F and G-ADM refuse first.
  - **C-11:** ordered.

**S12-W7-03, corrected in place:**
- **§6.1, §6.4 (vi), §6.18 (c) E guard, §12.2 (5):**
  - After a foreign change of E, the GT that sees it aborts at GT-4.
  - The run refuses and recovers through F-0, F-1 and F-2: authenticated primary, exact LOGIN identity and GT-4a, then the emergency `NOLOGIN` GT. A run that fails GT-4a issues no mutation.
  - The epoch is then closed, and nothing of it counts again. A retry counts only in a fresh trusted epoch, recording E anew with B-0 after an attested drain, and with fresh anchors as §6.14 gives.
- **R-s item (8):** "not detected" is scoped to the baseline predicates on a fixture and to the bypassed PB-1 residual. (F1)'s first refusal and (F2)'s option-W refusal are stated.

**Records of revision:** the header, §1 inputs, the §6.18 (b) record and (d) topic map, §12 U03-T45 and U03-T47, §12.1 (no row moves; 62 rows), §13.2 (row r14 → r15), the §16 row and the §16.10 dispositions.

**Author observation, raised for the successor review and not corrected:** IL-1, IL-2 and NC-W7-14 hold a LOGIN startup in progress across B-0 or R5. Under AE-1, AE-2 and G-ADM, such a startup holds the drain before the first GT or is refused before the exchange. These cases lie outside the S13 residuals (§16.10).

**Document:** 1,363 lines, 258,615 bytes, Git LF SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db`, blob `9e562e135aae0c3f73fefafb277531ccaa6da7ec`.

## 4. Checks

- §4.1, §6.3 and §8.1 are byte-identical to r14; the edit script asserts this on the section ranges.
- 49 single-occurrence edits, each asserted to match exactly once.
- Mechanical traceability: 49 IL rows (IL-1 to IL-49), each with a binding in the last column; NC-W7-1 to NC-W7-28 with NC-W7-17b; per-check rows C-1 to C-12; §12.1 counts 15 + 20 + 8 + 10 + 4 + 3 + 1 + 1 = 62.
- `database/validate_docs.py`: 35 errors, against a branch baseline of 35 (the inherited diagnostics).
- `git diff --check`: clean.
- Privacy and secret scan of the added lines: no private paths, no account details, no credential patterns.

## 5. Gate status

W-R7 / A1-2 stays **BLOCKED**. PB-1, PB-2 and PB-3 are **unsatisfied**, and C-PROV is not authorized. U03-T45 and the amended U03-T47 are AMENDMENT-DEPENDENT. r15 has **not** been reviewed. A focused, exact-SHA, non-author successor review of the r15 changes is required, and commissioning it is the Owner's decision. No independent closure is claimed.

## 6. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-wr7-standalone` |
| r15 commit | `27e144bd3d4e78581adccabdf6feafe623c38156` (on the PUB-S13 records commit `32bb2c7`) |
| Records commit | follows this report |
| PR | Draft #44 (published head `248f517`). `32bb2c7`, r15 and these records are `LOCAL_ONLY` / `NOT_PUSHED`. Pushing needs a fresh bounded authorization (PUB-S14 packet) |
