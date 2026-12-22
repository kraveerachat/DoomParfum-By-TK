---
id: DPT-PLAN-011-M6PX-R3-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-16
tags: [doomparfum, planning-amendment, p30-u03, m6, t11, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011: amendment M6-PX r2 and r3 (raw M6 exception at prefixes 005 and 006)

PUBLIC_SAFE. Author's report. **Author verification is not independent acceptance.** M6-PX stays **PROPOSED**, raw M6 stays **CONTRACT-OPEN** and T46 stays **BLOCKED**. Everything is local: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED` / `AGENT_CREDENTIAL_REQUIRED`.

## 1. Authority and classification

| Item | Value |
|---|---|
| Instruction | the Owner's "Integrated Development Continuation: Post-PR42" (chat, 2026-12-16), topic D |
| Class | **C**: continues the existing M6-PX proposal on its own branch (`DEVELOPMENT_WORKFLOW.md` §3.4, §3.6); no new task and no new PR |
| Authorized | local Git and Obsidian work, read-only source checks, disposable local measurement, preparing an independent review |
| Not authorized | push, PR, merge, changes to migrations 001–008 (immutable), live roles, grants or policies, production changes |

## 2. Start state

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-m6-prefix-exception`, head `6d1ac808b6445f29afdbd18f92bafba5c77dfc03` (r1), based on `main` `31fe9ab` |
| Remote `main` | `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` (the PR #41 merge), checked with `git ls-remote` |
| Worktree | clean |

## 3. Commits

| Step | Commit | Result |
|---|---|---|
| Merge `main` | `b6408ef` (merges `6c60de3`) | Conflicts only in the append-only task note, `Agent_Run_Log` and `Change_Log`, one hunk each. Resolved with `main`'s entries first, then this branch's. A line-multiset check found no line of either parent missing. CRLF kept. The amendment, migrations and service files are unchanged. |
| M6-PX r2 | `5f314895e26692f3d31d2e9d41d9cec64dee690c` | Changes the amendment only. See §4. |
| M6-PX r3 | `16fae186eaa238fa94920b4f7f02aa66a5ed4a86` | Changes the amendment only. LF Git blob SHA-256 `1016f29225e0639166e69463220fd7201c239c4947d9df8fef20492e0f1f830e`, 31 083 bytes. See §5. |
| Records | this commit | This report, the summary, the task note, `Change_Log` and `Agent_Run_Log`. |

## 4. r2 (`5f31489`)

- **Wording.** A revision record. The A1-core merge status replaces the out-of-date "Draft PR #41" wording.
- **New structure.**
  - §2.2 check matrix, one row per condition.
  - AC-M6PX-1 to 9.
  - NC-M6PX-1 to 8.
  - §5.1 dependency analysis. It depends on U03 r7 §7.6, on T11 and T46, on custody of 001–008 and on 009 (not merged). It is independent of A1-core and W-R7. It unblocks neither T46, C-PUBLIC-H nor C-PROV.
- **§3.1 static source check** of migrations 001–009:
  - 001 revokes schema `dpt_guard` from `PUBLIC`.
  - 005 creates 24 `dpt_guard` functions and 006 creates 6 more.
  - No `GRANT` names `dpt_guard` before 007.
  - 007 runs its schema-wide revoke after creating its functions.
  - 008 revokes its three functions explicitly.
  - 009 grants only to G.
  - No migration contains `ALTER DEFAULT PRIVILEGES`.
- **§3.2 migration custody.** Defined by the Git blob identities of 001–008, which are unchanged since `aa59b3d`. Aggregate SHA-256 `25c6c000b904ece29a9acbf676caf3a4c68562a1d2ee2b35e89d104e3d7a72b2`.
- **Coverage gap.** The r1 candidate check has no negative control specific to M6-PX. The NC-M6PX controls are specified only; they are implemented as test-only changes on the IMP-APP-01 branch after the amendment takes effect.

## 5. Review of r2 and the r3 revision

**Review of r2.**
- **Reviewer.** OpenAI Codex CLI 0.144.6, model `gpt-5.6-sol`, `--sandbox read-only --ephemeral`, in a detached clean worktree at `5f31489`.
- **Method.** The Windows sandbox helper is missing, so the model ran no command and reviewed an author-assembled bundle. Verdict **REJECT**, with 1 BLOCKER, 3 MAJOR and 1 MINOR.
- **Provenance.** Author-commissioned, non-author model. It is not an independent human review and not gate approval.
- **Private evidence (SHA-256).**
  - report `95f1b0a162603a193eb3ac04515c7d67830b20510614165efd5f25c978248998`
  - bundle `fdfa6ee96ec5ba469631c224e36ea7251b754550ebae10f0ebb75aeea09ad84d`
  - prompt `1095b1ef65d4ee6001d5870961b182370d089d6e460647679a5bc04aefa25d0d`
- **Findings.** M6PX-01 to 05. All five are accepted; the dispositions are in the amendment §8.

**r3 changes.** They tighten the conditions and never loosen them.
- **Condition 1** fixes the M6 domain to `dpt_guard` and counts another overload of a member's name as an extra routine.
- **Condition 2** also covers `GRANT` built by dynamic SQL, and identifiers in any quoting or letter case.
- **Condition 3** requires effective, database-wide M5 and M7 checks, plus no USAGE on `dpt`.
- **AC-M6PX-5** is bound to the exact dependent fixture, so the earlier "reviewer-recorded recount" escape is gone.
- **Negative controls.** NC-M6PX-3 is replaced by a `dpt_guard` overload. NC-M6PX-9 to 14 cover reachability: relation privilege, dependent-schema USAGE, a security-definer wrapper, `PUBLIC`, membership, and a view path. NC-M6PX-15 to 17 are scanner fixtures. NC-M6PX-18 to 20 test the comparator with custody held constant.
- **§3.1 scan.** Records every occurrence of the word "grant" in 005 and 006, all of them comments or error-message strings. Also records every dynamic SQL format string; none builds a `GRANT`.
- **Revision record.** Corrects r2's claim of "no change to the meaning".

## 6. Disposable measurement `m6px-r3` (author-run; not U03-T11)

**Setup.**
- Image `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`, server 16.16.
- `--network none`; trust authentication inside the container only, so no secret was used.
- Migrations 001–006 were taken from Git blobs. Each was applied in its own transaction with `ON_ERROR_STOP`.
- A custody check came first: the blob identities of 001–008 are equal at this branch's head and at `6c60de3`.
- The probe was a membership-free `NOLOGIN` role.
- The container and its anonymous volume were removed afterwards; 0 left behind.

| Measure | 005 | 006 |
|---|---|---|
| Role memberships of the probe | 0 | 0 |
| Raw EXECUTE on `dpt_guard` routines / all `dpt_guard` routines | 24 / 24 | 30 / 30 |
| `dpt_guard` routines with a non-default ACL | 0 | 0 |
| USAGE on `dpt_guard` / on `dpt` | no / no | no / no |
| Schemas with USAGE | `information_schema`, `pg_catalog`, `public` | same |
| Reachable M6 | 0 | 0 |
| Security-definer routines in the database: raw EXECUTE / reachable | 17 / 0 | 23 / 0 |
| Relations outside the system schemas with any table, column or sequence privilege | 0 of 47 | 0 of 47 |
| Dependents of `dpt_guard` routines | none | `pg_trigger` 196 |

**Trigger identity list at 006** (`relation|trigger|function regprocedure`, sorted, newline-joined).
- 196 lines on 47 relations, using 13 distinct functions, all in `dpt_guard`.
- SHA-256 `9d1f62fc40558b7821c4d14aeb6f5d77b4796feb90b1cc33e16249741694f3ee`.
- No non-internal trigger uses a function outside `dpt_guard`.

**Private evidence (SHA-256).**
- Output manifest `ec0d82dddc9193fefa7a7d76db8f88a5d22b7fcf56d24bcf8a10a29b9e1c5a10`.
- Script `7e9419031dbde9ff614b1f34db8b6442a2086b4a68026ba6e95b38a9d28a8812`.
- The first run stopped at the final trigger query (an `ORDER BY` collation error). Its container was removed by the script's exit trap. The script was fixed and the whole measurement rerun from a fresh cluster; the figures above come from the rerun.

**Limits.**
- The probe stands in for G's state of holding only `PUBLIC` privileges. It is not G or L, which do not exist at 005 and 006.
- This measurement does not replace the U03-T11 per-prefix measurement.
- No NC-M6PX control has been implemented.

## 7. Checks

| Check | Result |
|---|---|
| `git diff --check` (each commit) | clean |
| Validator `database/validate_docs.py` | 35 errors = 2 inherited (stale test source) + 33 pre-existing (unresolved wiki links already in `origin/main`); 0 new; 0 secret hits |
| Privacy and secret scan (added lines) | 0 hits (vault path, local paths, accounts, e-mail, tokens, scratch paths) |
| Migrations 001–008 changed | no; this branch changes no migration file, and the custody check passed |

## 8. Review handoff (for an independent reviewer)

**Target.**
- Commit `16fae186eaa238fa94920b4f7f02aa66a5ed4a86`.
- File `Structure DB Obsidian/06_Engineering/Post_PR30_U03_Amendment_M6_Prefix_Exception.md`, SHA-256 `1016f292…830e`.
- A review bound to any other commit or hash is not a review of this text.

**Questions.**
1. Are conditions 1–5 stricter than r2 and nowhere weaker?
2. Is condition 3's database-wide predicate set complete for every path by which a trigger could fire?
3. Can NC-M6PX-1 to 20 each be implemented, and does each one fail exactly one condition?
4. Is the fixture binding in AC-M6PX-5 correct against the migration sources?
5. Does any text widen the exception beyond prefixes 005 and 006 or beyond S005 and S006?

**Out of scope.** W-R7, A1-core, implementation acceptance, and changes to any migration.

**Expected output.** Findings with severity, a verdict, and the reviewer's provenance. A review report is not gate approval.

## 9. Status and next actions

| Item | Status |
|---|---|
| M6-PX | PROPOSED; not in effect |
| Raw M6 (U03-T11 at 005 and 006) | CONTRACT-OPEN |
| T46, C-PUBLIC-H | BLOCKED |
| Publication | `LOCAL_ONLY`; needs the Owner to authorize a publishing identity (`AGENT_CREDENTIAL_REQUIRED`) |

**Next.**
1. An independent review bound to `16fae18`, using §8.
2. The Owner's decision on M6-PX.
3. Once M6-PX is in effect, implement NC-M6PX-1 to 20 as tests on the IMP-APP-01 branch.

The merge order relative to the W-R7 successor is the Owner's choice; neither depends on the other.
