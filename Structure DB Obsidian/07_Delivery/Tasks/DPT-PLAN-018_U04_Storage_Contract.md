---
id: DPT-PLAN-018
project: DoomParfum By TK
type: task
status: planning-draft
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, database, storage, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-018: storage contract for name and brand (U04, first part)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-018-storage-contract`, from `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` |
| PR | NOT CREATED; LOCAL_ONLY |
| State | **DRAFT, r1 complete, not reviewed** |
| Production mutation allowed | NO |

ID check on 2026-12-25: no branch, commit, note or PR used `DPT-PLAN-018`.

## Goal

One plan for writing a checked perfume name and brand into the database, with its input, refusals, undo and write role. **In scope:** contract, tests to be written, a proposed change of the dependency map (MC-1). **Out of scope:** code, a migration, a login, real data, notes and materials, a permission.

**Dependencies:** for the merge, the accepted policy for names and brands (DPT-PLAN-015, r4). For building, section 8 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, section 7 has a security review (before building is accepted at the latest), the Owner has answered P18-1 and P18-2, the one receipt is written, and the Owner merges.

## Session register

### Session S1: plan r1

State: CLOSED. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `88576b24f4ec5b0d827b0a86b7161b12e33d32e3`.

- **Work:** [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]] r1 at `c5182056450c344b0d37d9331490a6c92238ed82`, SHA-256 `d4c479748b52eb159ec11a67d29ff22047657b371cb351fa5b0dc90e1aae4da5`. It starts from sections 2, 9 and 15 of `DPT-PLAN-015_U04_U07_Task_Proposals.md` (branch of #50).
- **Decisions:** DIR-25 (Human Owner): continue with core planning where it is allowed. It accepts nothing here. Routine agent decisions: name and brand only; a narrower write role than DB-2; MC-1 as a separate question. None by a reviewer.
- **Checks:** trial with invented rows, 51 of 51 expected results, once with migrations 001 to 008 and once with `009` of #43; new PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** Validator tests 27 of 27; documentation validator 2/1 messages, both on `main` already, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T18-01 to T18-16 as acceptance tests; the existing database test suite (no code changed); planning review; security review.
- **Limits:** the sketch is not reviewed and lies only on the author's computer; hashes in section 11 of the plan.
- **Next action:** publication as one Draft PR, if the Owner allows it; then part E of the one review request, `2026-12-25_Core_Sprint_Consolidated_Review_Request.md` (branch of #50, commit `fd1b55c6c876a0a126ab3a600563b5fbb07aca2d`).

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `b2f3c7390e9978475c9e6e295c228204496d0da3`. Availability: **LOCAL_ONLY.**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Report.md` | `8964380f7eaa7ab97ef2c7fd09c0aeab812156db689173a05d0f7dde5d9815c8` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S32_Summary.md` | `1461cf69f42c87e72c0e2151c4aaa7450acf7bb6cbba508faba309c072250036` |

The overview logs are updated on the branch of the record task only.
