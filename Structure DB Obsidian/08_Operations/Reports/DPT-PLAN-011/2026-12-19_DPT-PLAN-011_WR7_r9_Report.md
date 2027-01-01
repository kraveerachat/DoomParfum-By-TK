---
id: DPT-PLAN-011-WR7-R9-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-19
tags: [doomparfum, planning-amendment, p30-u03, w-r7, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011: standalone W-R7 r9 (S9), finding-by-finding correction and Owner decisions

PUBLIC_SAFE. This is the author's report for the S9 session on `plan/p30-u03-wr7-standalone`. It is not a review or a gate approval, and it is not an Owner decision.

## 1. Authority and classification

- **Instruction:** Owner instruction "DoomParfum By TK — Integrated Development S9: Independent Review Remediation", Topic C.
- **Classification:** C (DEVELOPMENT_WORKFLOW §3.6). The work continues the standalone W-R7 planning amendment on its existing branch. No new task, branch or PR.
- **Input:** the Post-PR42 consolidated independent technical review of r8 at `bf7e9bc`. Fresh non-author reviewers wrote it, and it is held privately and preserved byte-for-byte. Its W-R7 verdict is **BLOCKED**: three BLOCKER findings and two HIGH.
- **Boundaries kept:**
  - A1-core (effective; PR #41 merge `6c60de3`) and IDX-1 are not restated or changed.
  - No backend implementation of W-R7.
  - No C-PROV, provisioning or live work.

## 2. Commits

| Commit | Content |
|---|---|
| `81e3fa84599e930fd90c79bf670e8776ae7bc212` | r9 |
| `be09ecb837fce592cad8a4084426c34b889180e6` | r9 precedence clause in §6.13; nothing else |
| records commit | this report, the review handoff, the summary, the task note, Change_Log and Agent_Run_Log |

**What r9 contains:**
- W-3/W-3b use the target T.
- New W-3c (coverage), W-3d (rewrites and decoder) and W-3e (detector isolation).
- F-0, F-2 identity verification, F-3 immediate disable and sweep, and GT-3b verified release. The §7 crash row is replaced.
- §6.13 (a)–(e) and the §6.14 scenario table.
- §12 R-r/R-o/T45/T47 deltas.
- OD-W7-3..7 updated, plus a change-record row and the §16.4 dispositions.

**Final document:** `Structure DB Obsidian/06_Engineering/Post_PR30_U03_Amendment_WR7_Standalone.md` at `be09ecb`, Git LF SHA-256 `2bd01b7463e665687ae5296a60fc33c3369a18facee8c732048f59631058815f`, 118,239 bytes. The intermediate r9 at `81e3fa8` was `7df1616d0581b493ec9aabd943f43721248e0d414b56a97a1c1ef259fe2bec10`, 117,940 bytes. The r8 baseline is `15db2f70f80c03d3cf6ca4064ddd5a969ad72dead881ea82aeeaf01134ad11ea`, 100,154 bytes.

## 3. Finding-by-finding correction

| # | Finding (r8) | Severity | r9 correction | Status after r9 |
|---|---|---|---|---|
| 1 | PB-1 option W cannot prove complete WAL coverage | BLOCKER | W-3c locks one target T and requires complete readable and flushed WAL coverage through T, with quarantine. W-3d handles full K through a qualified decoder or conservative rejection, with bounded WAL configuration and own-transaction classification. W-3e gives one test per detector. | Corrected in design. **PB-1 open** until it is validated and independently accepted. |
| 2 | Authority and Route B cannot be inferred from sampled sessions | BLOCKER | §6.13 (b) covers: admission in progress, effective and inherited roles, the P9 profile restriction, walsender exclusion, a prohibition on parallel and derivative workers, a C-PROV authority epoch with versioned custody and invalidation events, B-H/B-S preconditions and availability preservation. Adds IL-27..29. | Corrected in design. Operating premise stays a **C-PROV dependency**. |
| 3 | Recovery and deadline inconsistencies | HIGH | F-0 separates verified pre-commit failure from an unknown commit outcome. F-2 verifies the primary and the exact LOGIN OID before any emergency mutation. F-3 disables immediately and sweeps before a fresh R5. GT-3b requires verified release. Side effects are recorded. Adds IL-30..34. The blanket "nothing changed" is removed; it remains only for verified pre-commit cases. | Author-addressed. |
| 4 | Effective clause and oracle synchronization | HIGH | §6.14 is one scenario/anchor/deadline table (initial activation, normal rotation, emergency sweep, final fence, interrupted recovery), with E18 R8 (a)–(c) kept separate. Also: R-r stimulus and result, R-o, T45/T47 deltas, NC-W7-17b, and unit predicates separated from the whole-flow GT-4. `be09ecb` states that §6.13/§6.14 take precedence. | Author-addressed. Full semantic binding of the 62 T47 rows stays **open**. |
| 5 | PB-2 and PB-3 remain operational | BLOCKER | PB-2 stays at C-PROV with bound evidence. H's host, postmaster, namespace and identity requirements now have rejection tests. N is a bounded cooperative drain. S needs its own risk decision. | **PB-2 and PB-3 unsatisfied** (operational). |

## 4. Owner decisions OD-W7-3..7 (restated; none made here)

| ID | Question | Options | Author recommendation | Consequence of deferral |
|---|---|---|---|---|
| OD-W7-3 | How PB-1 is satisfied | W + P + B; P + B; A (risk acceptance, which changes A1 r4's gate) | W + P + B as a conditional design, with strict readable WAL to one target, full-K decoding or conservative rejection, a bounded witness, a complete authority audit and the B boundary. It carries the highest database evidence burden. | PB-1 open; W-R7 BLOCKED |
| OD-W7-4 | How PB-3 is satisfied | H (process handle, needs PR-6); N (no operator termination); S (SQL signal with risk acceptance) | H only if the host identity and least-authority mechanism can be operated and independently qualified; otherwise N after a deterministic bounded-drain qualification. | PB-3 open |
| OD-W7-5 | PB-2 route and gate | (a) keep A1 r4's gate and authorize C-PROV planning for PR-3; (b) allow a planning merge that is explicitly non-operational until PB-2 | (a). Only the Owner can choose (b), because it changes the gate. | W-R7 cannot merge under (a) |
| OD-W7-6 | Publication and review | authorize one Draft Planning Amendment PR, plus an independent review bound to the exact SHA | Authorize both now that r9 is reviewable. | The review must use a bundle |
| OD-W7-7 | Epoch-boundary route | B-H; B-S by a controlled restart; B-S by ending other subjects' pre-epoch sessions | B-H only with independently complete authority history; otherwise a B-S restart with admission isolation and a verified clean server epoch. | C-12 unsatisfied |

## 5. Checks

| Check | Result |
|---|---|
| `git diff --check` (each commit) | clean |
| Diff to `main` `6c60de3` | documentation only: the amendment, the task note, Change_Log, Agent_Run_Log, reports and summaries |
| A1-core and IDX-1 | unchanged; no A1-core file in the diff |
| Validator `database/validate_docs.py` (records working tree) | 35 errors: the unchanged baseline of 2 inherited (stale test source) plus 33 pre-existing (unresolved wiki links already in `origin/main`). 0 new, 0 in the new files, 0 secret-pattern candidates. |
| Privacy and secret scan (added lines, records against `be09ecb`) | 0 hits |

## 6. Status

- **W-R7:** PROPOSED r9, still **BLOCKED**. PB-1, PB-2 and PB-3 are unsatisfied, and U03 r7 §5A stays in force exactly.
- **Not done here:** no experiment was re-run in S9. The r9 changes are design text. The earlier disposable experiments (E-f, E-g) are predecessor evidence for their own scope only.
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.
- **Next:** OD-W7-6 (publication and an exact-SHA independent review, using [[2026-12-19_DPT-PLAN-011_WR7_r9_Review_Handoff]]), then OD-W7-3/4/5/7 by the Owner.
