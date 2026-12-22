---
id: DPT-PLAN-011-M6PX-PR45-FINAL-DESCRIPTION
project: DoomParfum By TK
type: pr_description
status: prepared
owner: human-owner
updated: 2026-12-21
tags: [doomparfum, planning-amendment, p30-u03, m6, pr-description, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# PR #45: final description and Owner merge checklist (prepared in S14)

This is the description prepared for Draft PR #45 under DEVELOPMENT_WORKFLOW §5.3. It replaces the live PR description only when the Owner authorizes publication of the closeout checkpoint. Until then the live description stays the PUB-S13 text.

---

# Planning PR — DPT-PLAN-011 U03 Amendment M6-PX: raw M6 exception for migration prefixes 005/006 (r9, independently reviewed)

## Goal and problem
U03 r7 §7.6 row M6 requires raw `EXECUTE` in `dpt_guard` to equal `principal_id()` only, and U03-T11 repeats that comparison after every migration. At prefixes 005 and 006, PostgreSQL's default `PUBLIC` EXECUTE makes the raw predicate true for every `dpt_guard` routine (24 at 005, 30 at 006). Migration 007 revokes that grant. Migrations 001–008 are immutable published history. This amendment states one narrow, test-checked exception for those two intermediate states and nothing else. Today the T11 raw M6 check at 005/006 is an explicit CONTRACT-OPEN skip.

## Requirements covered
- U03 r7 §7.6 M6;
- U03-T11 (raw and reachable M6 per prefix);
- the U03-T46 cross-reference (the final state is unchanged).

No product requirement (Rxx) changes.

## Proposed / Accepted / Deferred decisions
- **Proposed normative text (effective only on Human Owner merge):** exception M6-PX (§2). It holds only for prefixes 005 and 006, only for the exact routine sets S005/S006, and only for the default `PUBLIC` EXECUTE source (`proacl IS NULL`). All five enforceable conditions must hold:
  1. exact set;
  2. provenance (closed classifier grammar, §2.5);
  3. not reachable (effective, database-wide: M5, system-access fixture, temporary residual, M2, SET-only, no `dpt` USAGE, global M7, full `pg_depend`);
  4. raw reporting preserved;
  5. later revocation at 007, with 007/008 empty and 009/final exactly `principal_id()`, in the same run.
- **Results.** 005/006 report PROVISIONAL until condition 5 passes in the same run. The exception lapses if migration custody changes.
- **OD-M6PX-1 (independent review): delivered.**
  - The S13 consolidated independent review returned ACCEPT for r9 at `c8203ede210292036285ac433e29e1ecb2dfc6db`.
  - The Owner accepted the disclosed reviewer provenance: a continuing non-author lead plus a fresh isolated M6-PX scope.
  - This is not formal G-IND.
- **OD-M6PX-2 (a), the ordinary Human Owner planning merge:** the Owner's direction to proceed toward (a) was conditional on the corrections being verified by independent review. That condition is now met. **The merge decision itself is the Owner's and is pending.** (b), a migration-history rewrite, is not pursued.
- **OD-M6PX-3 (publication):** each publication used a fresh bounded exception (PUB-S10 to PUB-S13), all expired. This closeout checkpoint needs a new one (PUB-S14).

## Major Topics and Subtasks
| Item | State |
|---|---|
| r1–r9 normative text, exact sets, grammar, controls | done; r9 independently ACCEPTED |
| S12-M6-01 (two grammar bypasses) | RESOLVED (independently verified) |
| S11-M6-02 | RESOLVED (independently verified, S12) |
| Final immutable planning receipt | created in the closeout checkpoint (`planning_review_ready`, FINAL_REVIEW_SHA `c8203ed`) |
| Effective T11/T46 test-only integration, condition 5 same run | after merge, on the IMP-APP-01 branch (#43); not in this PR |

## Architecture / Data / UX impact
None at runtime. This is a test-oracle rule for a disposable measurement. It changes no migration, role, grant, schema, data or UI. In a real migration sequence, G and L do not exist at 005/006; the exception governs only the disposable T11 measurement.

## Source licensing and privacy impact
None. The records are public-safe. The raw review and evidence stay in the Owner-approved private vault (`PRIVATE_EVIDENCE_NOT_PUBLISHED`).

## Acceptance criteria for implementation
AC-M6PX-1 to AC-M6PX-12 and negative controls NC-M6PX-1 to NC-M6PX-22, with their lettered variants, of the amendment (§2.3, §2.4). The key ones:
- 005/006 are PROVISIONAL, then `PASS (M6-PX)` only once condition 5 passes at 007, 008 and 009 in the same run;
- raw output is always reported;
- the final state is unchanged.

## Implementation PR breakdown and dependencies
- **Test-only integration on IMP-APP-01 (#43):** replace the CONTRACT-OPEN skip with the effective classifier and condition check. Then verify condition 5 on the exact proposed implementation checkpoint that carries migration 009, before that implementation's merge.
- **Not before:** the Owner merge of this PR, verified on GitHub.
- **Independent of:** W-R7 (#44) and A1-core (merged).
- **Merge order:** relative to W-R7, the Owner's choice.

## Open questions / Known risks
- **No open question for planning.** The review found no new material defect.
- **Status wording in the document:** it keeps `status: proposed`, a PROPOSED heading, and the author's r9-time statement in §15.1 ("r9 has not been independently reviewed"). These are kept byte-identical so that the merged bytes are exactly the reviewed bytes (blob `9cad72ed986a327661032d6d662c40143a86fda8`). The current review status is recorded in the closeout records and the receipt, the same practice as A1-core.
- **Unchanged and not decided here:** T46 and C-PUBLIC-H (BLOCKED), C-PROV, B-1, B-2, B-3, U03 implementation acceptance, U01 / G-IND and every external gate.

## Obsidian files updated
- Normative, reviewed:
  - `06_Engineering/Post_PR30_U03_Amendment_M6_Prefix_Exception.md`;
  - `06_Engineering/Post_PR30_U03_Amendment_M6_Prefix_Exception_System_Access_Fixture.md`.
- Records:
  - the task note `07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md`;
  - the r3–r9 reports and summaries;
  - the S14 closeout report and summary;
  - the sanitized S13 review record;
  - this description;
  - the receipt;
  - `Backlog.md`, `Decision_Log.md`, `Project_Status.md`, `Change_Log.md`, `Agent_Run_Log.md`.

## Verification of docs / links / diffs
At the closeout checkpoint:
- normative blobs equal to FINAL_REVIEW_SHA;
- migrations 001–008, `service/` and existing receipts unchanged against `main` `fdd6c41`;
- `git diff --check` clean;
- `python database/validate_docs.py`: 57 diagnostics = the branch baseline 35 + 22 unresolved `.json` wiki links that already exist on `main` in Project_Status (11), Decision_Log (8) and Backlog (3); these files enter the validator's changed-file scope because this checkpoint appends to them; 0 diagnostics come from added lines;
- added-line privacy and secret scan: 0 private-data or secret hits (the only matches of the name pattern are the public repository URL).

No runtime test is claimed for this docs-only PR. The runtime evidence is the reviewer's and the author's disposable evidence, held privately.

## Owner approval checklist
- [ ] PR head equals the authorized closeout checkpoint, and both normative blobs equal FINAL_REVIEW_SHA `c8203ed` (`9cad72ed…` / `0de4fb23…`).
- [ ] Scope agreed: only prefixes 005/006, only S005/S006, only default `PUBLIC` EXECUTE, all five conditions; final state unchanged.
- [ ] Data policy agreed: no data, migration or live-database effect.
- [ ] Acceptance agreed: AC-M6PX-1..12 and NC-M6PX-1..22; PROVISIONAL until condition 5 in the same run.
- [ ] Reviewer provenance accepted as recorded (not formal G-IND).
- [ ] Mark Ready for Review, then merge planning to `main` (Human Owner only).

IMPLEMENTATION_NOT_STARTED=YES (for implementation under this amendment)
PRODUCTION_MUTATION_PERFORMED=NO

🤖 Generated with [Claude Code](https://claude.com/claude-code)
