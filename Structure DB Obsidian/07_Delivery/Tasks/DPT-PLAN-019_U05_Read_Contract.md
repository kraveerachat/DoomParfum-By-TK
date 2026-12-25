---
id: DPT-PLAN-019
project: DoomParfum By TK
type: task
status: planning-draft
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, database, read, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-019: read contract for name and brand (U05, first part)

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6. It proposes one change of the dependency map (MC-2), which the Owner accepts or refuses separately |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-019-read-contract`, from `main` `508fb9faa42fa40b7f7c298f759bf12926da48a1` |
| PR | NOT CREATED. LOCAL_ONLY |
| State | r2 written, **not reviewed** |
| Production mutation allowed | NO |

ID check on 2026-12-25: no branch, commit, note or PR used `DPT-PLAN-019` or `IMP-DB-03`.

## Goal

One plan for reading a checked perfume name and its brand: which records are visible, how the database enforces it, what the service of U06 gets. **In scope:** contract, tests to be written, MC-2. **Out of scope:** code, a migration, a login, real data, notes, U06 and U07 themselves, a permission.

**Why it is needed:** DPT-PLAN-018, section 8, keeps U05 behind the whole of U04, notes included, "unless another change of the map" is merged. No contract for notes exists. So the way "name and brand first" ends at the storage today.

**Dependencies:** for the merge none that is open; DPT-PLAN-015 (#50), the two stages of U03 (#59), DPT-PLAN-018 (#60) and the shared test cases (#58) are on `main`. For building, section 9 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P19-1 and P19-2, the one receipt is written, and the Owner merges. The security review of sections 2, 4, 5 and 7 is needed before building starts.

## Session register

### Session S1: plan r1 and r2

State: CLOSED. 2026-12-25. Class B, part of a sprint (§4.8). Starting SHA `508fb9faa42fa40b7f7c298f759bf12926da48a1`.

- **Work:** [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] r1 at `c157aa68d9e55ad708ea83b8fdad9cf88984b24c`, then **r2** at `bed1e3d9f1858a001ac48613c78546f202de0230`, SHA-256 `9597c88399cad08aa074d62d8284f0aba18e8174481f9129b8ba6cdb6402670c`; review request [[DPT-PLAN-019_r2_Review_Request]]. It starts from section 3 and section 15 of [[DPT-PLAN-015_U04_U07_Task_Proposals]].
- **Decisions of the Owner or a reviewer:** none. **Routine decisions of the agent,** with reasons in the plan: name and brand only; one view with the caller's rights instead of a function (5); one mark for the whole area for page handles, and a final check of one answer only (4); the later rule of DPT-PLAN-018 counts where DB-5 differs (2); MC-2 as a separate question (9).
- **Found:** a correct read migration would stop U03's service at its start (7). The first sketch was too slow for the real size of the dataset (8). In r1 the final check read the whole area; r2 corrects that (4).
- **Checks:** 91 of 91 expected results with invented rows, in new PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** Tests of the documentation validator 27 of 27; documentation validator 1 message (`--task IMP-P1-02`), about a tool file that this branch does not change, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T19-01 to T19-19 as acceptance tests; the existing database tests and U03's tests (no code changed); planning review; security review.
- **Limits:** the sketch is not reviewed and lies only on the author's computer; hashes in section 12 of the plan.
- **Next action:** publication as one Draft PR, if the Owner allows it; then the planning review.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, session S37, branch `docs/dpt-plan-015-post-merge-records`, commit `a8ca040ee86ff81c1d1d29724b631a011f6b53d5`. Availability: **LOCAL_ONLY.** The overview logs are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S37_Report.md` | `512daf2b3aca59160054cb35f8ec2ca61792c8e001489097b123aa22362df975` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S37_Summary.md` | `d51f1daa6c9d17cd29a37fbaff671327377fe91b6abd6906a757c964b457dc23` |
