---
id: DPT-PLAN-011-A1-CORE-S3-NEXT-SESSION-HANDOFF
project: DoomParfum By TK
type: handoff
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-16
tags: [doomparfum, planning-amendment, w-r7, m6-px, imp-app-01, handoff, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 next planning session: W-R7 (A1 r4), M6-PX and IMP-APP-01 after the A1-core merge (2026-12-16)

PUBLIC_SAFE. Read-only recovery made in A1-core S3. **Nothing on the branches below was changed, rebased or published.** Every value is read from local Git objects, `git merge-tree` (no worktree or ref changes) or GitHub, on 2026-12-16. Local branches are `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

## 1. Baseline

- `main` = `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`: the merge of PR #41, with parents `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` and `aa9ff425971d74750487fb33ebf1e8515dd8519a`. Merged 2026-12-15T18:57:15Z by the Human Owner.
- **Effective since that merge:** A1-1 / E-SUB-1, A1-3 (exact success bodies), AT-04-M1 r3 and annex index entry IDX-1 ([[Post_PR30_U03_Amendment_A1_Core]], [[Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index]]). Nothing else.
- Open PRs on GitHub: only #8 (Draft, unrelated). No PR exists for any branch below.

## 2. W-R7: `plan/p30-u03-amendment-a1`

| Field | Value |
|---|---|
| HEAD | `26de43031445a7324e855320add3819daa852577` (A1 r4) |
| Base | merge-base `31fe9ab`; 5 commits ahead, 3 behind `main` |
| Commits | `080706f` A1; `4d1da2e` A1 r2; `d73746f` A1 r3 and the annex index; `8e7cf88` W-R7 S6 status and Owner decision; `26de430` A1 r4 |
| Latest proposal | `Post_PR30_U03_Amendment_A1_r4.md`, Git LF blob SHA-256 `d35617684b1a98792478a8a9d4174c4106ffe0cc70e0ca285faa7d73039e08a7`, status PROPOSED, **W-R7 BLOCKED** |
| Owner selections applied | OD-W7-1 (a) operator superuser compare-and-set; OD-W7-2 (i) recovery order kept, separate sweep and final fence |
| Independent review of A1 r4 | **NONE exists.** The latest independent reviews are the S6 split review (`28ea9993…2d5c`, which reviewed A1 r3's W-R7 and recommended (a) and (i)) and the PR #41 records review (`fb605d66…57ef`, records only). Neither reviews A1 r4 |

**Unsatisfied properties (A1 r4 §9). All three remain OPEN:** no review, Owner decision or evidence has been recorded since 2026-12-15.

| # | Property | Why it is open | What would close it | Decision owner |
|---|---|---|---|---|
| PB-1 | Uninterrupted effective authority between checks | A membership granted and revoked between two guarded transactions leaves no catalog row. A session that used `SET ROLE` under it keeps acting as the LOGIN. The compare-and-set compares end states only. A WAL-based candidate is not validated | A serialized or reliably versioned epoch over all role administration, or a reviewed Owner risk acceptance | Owner |
| PB-2 | Authenticated primary and restore or failover control | The incarnation fields are self-reported. A restored copy at the bound address reports the same `system_identifier` | An authenticated channel to the bound primary, plus C-PROV control of restore and failover | C-PROV |
| PB-3 | Other-subject availability at the signal boundary | The PID-reuse window between the authorization check and `kill()` is inside one server function and cannot be closed through SQL | A reviewed host-side, process-handle signal, or an explicit reviewed Owner risk acceptance | Owner, C-PROV |

Also open, though they do not block the design: the end-to-end validation of the procedure, and independent review of premise P9.

## 3. Removing the duplicate A1-1, A1-3, AT-04-M1 and IDX-1 proposals

A1-core §9 requires that, after its merge, the remaining W-R7 amendment is rebased onto the new `main`, **drops its own copies of A1-1, A1-3, AT-04-M1 and IDX-1, and does not re-propose them.** The copies on the W-R7 branch:

| File (commit) | Duplicate content |
|---|---|
| `Post_PR30_U03_Amendment_A1.md` (`080706f`) | E-SUB-1 and the success bodies, earlier wording |
| `Post_PR30_U03_Amendment_A1_r2.md` (`4d1da2e`) | A1-1, A1-3, the AT-04-M1 annex, earlier wording |
| `Post_PR30_U03_Amendment_A1_r3.md` (`d73746f`) | A1-1, A1-3, AT-04-M1 r3 §6.2: the sources copied byte for byte into A1-core |
| `Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index.md` (`d73746f`) | IDX-1 pointing to A1 r3 §6.2. On `main` the same file is merged with IDX-1 pointing to A1-core §5.1. **Real conflict; `main`'s version must win** |
| A1, A1 r2 and A1 r3 PR description drafts (`08_Operations/Reports/DPT-PLAN-011/`) | Describe the bundled scope |

**Constraint found:** A1 r4 §2 keeps A1 r3 §4 by reference, in particular premises P0 to P8 (A1 r3 §4.3) and the observation and classification mechanics (A1 r3 §4.4 (iii), (iv)). Deleting A1 r3 outright would break A1 r4. A1 r4 §2 and §12 also say A1-core is "not merged", which is now stale.

Options for the next planning session (Owner decision):
- **(a) Recommended:** a fresh branch from `main` carrying a self-contained W-R7 successor that restates the A1 r3 §4 material it relies on. It carries no A1-1, A1-3, AT-04-M1 or IDX-1 and no annex index change. The old branch stays untouched as history.
- **(b)** Rebase the existing branch, take `main`'s annex index, and keep A1 to A1 r3 as superseded history with an explicit statement that their A1-1, A1-3 and AT-04-M1 parts are superseded by the merged A1-core. Larger review surface; history files remain in the PR.

## 4. Predicted rebase conflicts (read-only `git merge-tree --write-tree` against `6c60de3`)

| Branch | HEAD | Overlapping paths with `main` | Predicted conflicts |
|---|---|---|---|
| `plan/p30-u03-amendment-a1` | `26de430` | annex index, DPT-PLAN-011 task note, Agent_Run_Log, Change_Log | all four. The annex index is substantive; the other three are append-at-end log conflicts |
| `plan/p30-u03-m6-prefix-exception` | `6d1ac80` | DPT-PLAN-011 task note, Agent_Run_Log, Change_Log | all three, append-at-end only |
| `feat/p30-u03-disposable-principal` | `11d5d96` | Agent_Run_Log, Change_Log | both, append-at-end only |

When this reconciliation branch (`docs/dpt-plan-011-a1-core-post-merge`) merges, it adds further appends to the same logs and the task note, so each later rebase repeats these log conflicts.

## 5. M6-PX: `plan/p30-u03-m6-prefix-exception`

| Field | Value |
|---|---|
| HEAD | `6d1ac808b6445f29afdbd18f92bafba5c77dfc03`: one commit on `31fe9ab`, 4 files |
| Proposal | `Post_PR30_U03_Amendment_M6_Prefix_Exception.md`, Git LF blob SHA-256 `faf6f291eca75de33a455b67ac557affa474378e794baaaeab6f37a10ed883c7`, PROPOSED, class C, docs-only |
| Contract-open finding | U03 r7 §7.6 row M6 literally fails at migration prefixes 005 and 006. PostgreSQL's default `PUBLIC` EXECUTE holds for every `dpt_guard` routine until migration 007 revokes it. Migrations 001–008 are immutable |
| Proposed exception | Allowed only at 005 and 006, only for the exact sets S005 and S006, and only if all five conditions hold: exact set, provenance, not reachable, raw reporting preserved, later revocation |
| Implementation | `test_M6_raw_execute_literal` stays a CONTRACT-OPEN skip. The condition check passes as non-effective evidence (IMP-APP-01 S7) |
| Review / Owner | No independent review. No publication authorization. Raw M6 stays **CONTRACT-OPEN** |
| Stale wording | It calls A1-core "Draft PR #41"; a successor or note should record the merge |

## 6. IMP-APP-01: `feat/p30-u03-disposable-principal`

| Field | Value |
|---|---|
| HEAD | `11d5d9634cd9035519b73c7f20d364f0f78ea247` (S7 records): 28 commits ahead and 3 behind `main`, 118 files |
| Code / images | Code `d5588397e9d13e7ee5b4a157442590488229ea66`. S7b runtime `sha256:f2a62717e4204e21f15ef727f4d59322781b9d2ef6d080e355abaad99a79dadf`, test `sha256:65738d57c323ba4cfa15c2594f085c8b3e17195d127549401e953970b3e96b99`. Disposable full suite: 330 run, OK, 3 skipped (author evidence) |
| PR | None. No implementation PR exists |
| Independent review of S7 | None |

Acceptance blockers (S7 report §12, updated only for the merge):

| Item | Status after the A1-core merge |
|---|---|
| Implementation verdict | **BLOCKED** until independent closure |
| W-R7 / A1-2 | BLOCKED (PB-1 to PB-3) |
| T45, amended T47, interrupted R8 | AMENDMENT-DEPENDENT |
| T46, C-PUBLIC-H | BLOCKED |
| Raw M6 | CONTRACT-OPEN (M6-PX unreviewed) |
| B-1 | BLOCKED |
| B-2 | **Not satisfied.** The amendment-effective condition is now met; independently reviewed image-bound evidence is still required |
| B-3 | CONDITIONAL |
| C-PROV, U01 / G-IND, Q-F, BatchA | Open |
| Scope A integration (S7 instruction §9) | No longer blocked by the merge, but **not authorized and not performed**. The implementation's conformance to E-SUB-1, A1-3 and AT-04-M1 r3 is now applicable and **not verified** against the effective texts |

## 7. Recommended next session

1. The Owner decides publication of `docs/dpt-plan-011-a1-core-post-merge` (this reconciliation) by a fresh authorization, or a dedicated agent identity is registered (§5.6).
2. Planning session (class C): choose option (a) or (b) of §3 for W-R7, then commission an independent review of the W-R7 successor and of M6-PX. The Owner decides PB-1 and PB-3; C-PROV owns PB-2.
3. Implementation session (IMP-APP-01), only when authorized: rebase onto `main`, run the Scope A integration (conformance to the effective A1-core texts), and request an independent review of S7 and of the image-bound evidence for B-2.

**Do not:** treat the merge as implementation acceptance; reopen A1-1, A1-3, AT-04-M1 or IDX-1; mark any gate PASS or CLOSED; push or open PRs without fresh authorization; perform live database or production operations.
