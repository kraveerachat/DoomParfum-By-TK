---
id: DPT-PLAN-019
project: DoomParfum By TK
type: task
status: planning_review_ready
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
| PR | [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), **MERGED** by the Owner on 2026-12-25 at 15:43:09 UTC, merge commit `d2adca8b2bc2944f83346797ddc75918f867ef2a` |
| State | **Planning finished.** r4 is on `main`; P19-1 and P19-3 are in force. MC-2 (P19-2) is in force too, since the merge of #62 on 2026-12-25 at 16:51:16 UTC (`6816fd1`). **No building task may start** |
| Production mutation allowed | NO |

ID check on 2026-12-25: no branch, commit, note or PR used `DPT-PLAN-019` or `IMP-DB-03`.

## Goal

One plan for reading a checked perfume name and its brand: which records are visible, how the database enforces it, what the service of U06 gets. **In scope:** contract, tests to be written, MC-2. **Out of scope:** code, a migration, a login, real data, notes, U06 and U07 themselves, a permission.

**Why it is needed:** DPT-PLAN-018, section 8, keeps U05 behind the whole of U04, notes included, "unless another change of the map" is merged. No contract for notes exists. So the way "name and brand first" ends at the storage today.

**Dependencies:** for the merge none that is open; DPT-PLAN-015 (#50), the two stages of U03 (#59), DPT-PLAN-018 (#60) and the shared test cases (#58) are on `main`. For building, section 9 of the plan.

**Accepted when:** a planning reviewer who is not the author has given a verdict on the final revision, the Owner has answered P19-1, P19-2 and P19-3, the one receipt is written, and the Owner merges. The security review of sections 2, 4, 5 and 7 is needed before building starts.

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

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, session S37, branch `docs/dpt-plan-015-post-merge-records`, commit `a8ca040ee86ff81c1d1d29724b631a011f6b53d5`. Availability: **ON BRANCH,** Draft [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), since 2026-12-25. The overview logs are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S37_Report.md` | `512daf2b3aca59160054cb35f8ec2ca61792c8e001489097b123aa22362df975` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S37_Summary.md` | `d51f1daa6c9d17cd29a37fbaff671327377fe91b6abd6906a757c964b457dc23` |

### Session S2: plan r3, answers to the planning review

State: CLOSED. 2026-12-25. Class A, same task, branch and PR. Starting SHA `19ab7e9dd4d76ee1324ab5f4b7278a4253449be8`.

- **Publication (Human Owner, "Publish both"), done before this session:** Draft [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at the starting SHA. Read back on 2026-12-25 at 13:43 UTC. The permission has ended.
- **Independent reviewer decision:** ChatGPT on r2 (`bed1e3d9f1858a001ac48613c78546f202de0230`): **CHANGES REQUIRED,** F19-01, F19-02 and F19-03 MEDIUM, F19-04 LOW; Q19-1 and Q19-4 satisfied; **MC-2 ACCEPT AS PLANNING.** Planning only, nothing run, no security approval. [[2026-12-25_DPT-PLAN-019_r2_Planning_Review]].
- **Owner decisions:** none. P19-1 and P19-2 stay open. **New: P19-3,** about letters in the search.
- **Work:** [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] **r3** at `d7072748a7b83f41c73df2cbc29ffb6de474e587`, SHA-256 `7f4f4d89214ddcd4664a949e1dcbf9a2defb2c1c34edc37c375671859bc00376`; the review record and the request [[DPT-PLAN-019_r3_Delta_Review_Request]] at `93afb372c0ddc625bf912a316cacdc59670cd8dc`; the request got one more point (A2) in the last commit of this session. Sections 7, 9 (MC-2), 10 and 15 have the same bytes as in r2.
- **Routine decisions of the agent,** with reasons in the plan: all four findings accepted; any change ends open page handles (4); the source address is one of the conditions for a brand (2); the requirement about letters stays and is marked as not satisfied (11a).
- **Found by the author:** r2 said that the values behind a version cannot change. That was wrong for the publisher of a source (16).
- **Checks:** 139 of 139 expected results with invented rows, in new PostgreSQL 16.15 without network, removed afterwards. **Author's trial, no acceptance evidence.** Tests of the documentation validator 27 of 27; documentation validator 1 message (`--task IMP-P1-02`), the same as before, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T19-01 to T19-19 as acceptance tests; the existing database tests and U03's tests (no code changed); review of r3; security review.
- **Limits:** T19-18 is **not satisfied.** The sketch is not reviewed and lies only on the author's computer; hashes in section 12 of the plan.
- **Next action:** publication of the new commits to #61, if the Owner allows it; then the short review of r3.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, session S38, branch `docs/dpt-plan-015-post-merge-records` ([#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62)), commit `d08d7b230fe34be9e1f51bdd4dd860d2eb5e143a`. Availability: **ON BRANCH,** Draft [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), since 2026-12-25. The overview logs are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S38_Report.md` | `88c1ed386c771da0699d34d3a51d39b725872e2d1f174097de9f2780e9a88fbb` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S38_Summary.md` | `5fc4a884e1d605b202b0a3fae6a21dfbd86dcfabc6f18a8677c5892bb6d4ffad` |

### Session S3: plan r4, two last points

State: CLOSED. 2026-12-25. Class A, same task, branch and PR. Starting SHA `7afcfa050992eaffb925901c1adacd8453bebb80`.

- **Publication (Human Owner, "Publish both"), done before this session:** [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at the starting SHA, with its description. Read back on 2026-12-25 at 14:39 UTC. The permission has ended.
- **Independent reviewer decision:** ChatGPT on r3 (`d7072748a7b83f41c73df2cbc29ffb6de474e587`): **F19-01 to F19-04 CLOSED,** Q19-2 satisfied, Q19-3 satisfied as a planning specification, MC-2 stays ACCEPT AS PLANNING; **CHANGES REQUIRED,** limited to F19-R3-01 (MEDIUM) and F19-R3-02 (LOW). Planning only, nothing run, no security approval. [[2026-12-25_DPT-PLAN-019_r3_Delta_Review]].
- **Owner decisions:** none. P19-1, P19-2 and P19-3 are prepared on one page, [[DPT-PLAN-019_Owner_Decision_Packet]], to be answered after the confirmation of r4.
- **Work:** [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] **r4** at `6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`, SHA-256 `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd`; review record, request [[DPT-PLAN-019_r4_Confirmation_Request]] and decision page at `3b97ccc638187ea8ad54ac1c8bfa86d705af23ce`. Only sections 2, 11, 11a, 12, 14 and 16 of the plan changed.
- **Routine decisions of the agent,** with reasons in the plan: the exception about letters is named by its cause (11a, 14); the comparison set stands in the plan as a listing with SHA-256 (11a); "present" is defined with the rule the database already has (2).
- **Found by the author:** r3 said that all 8 differing texts have the one letter U+0295; four have U+02E4. E4 had not been tried on its own; the sketch takes a credit of only spaces as present.
- **Checks:** E4: 42 of 42 expected results with invented rows, in new PostgreSQL 16.15 without network, removed afterwards. Letters: 1,702,055 texts, 8 differ, all expected; the set was built again from the listing in the plan with the same SHA-256. **Author's trial, no acceptance evidence.** Tests of the documentation validator 27 of 27; documentation validator 1 message (`--task IMP-P1-02`), the same as before, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** T19-01 to T19-19 as acceptance tests; the 139 cases of r3 (the sketch is unchanged); the existing database tests and U03's tests (no code changed); review of r4; security review.
- **Limits:** T19-18 is **not satisfied.** The sketch is not reviewed and lies only on the author's computer; hashes in section 12 of the plan.
- **Next action:** publication of the new commits to #61, if the Owner allows it; then the confirmation of r4; then P19-1 to P19-3, the receipt and the merge by the Owner.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, session S39, branch `docs/dpt-plan-015-post-merge-records` ([#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62)), commit `4ae632cd2f24122423fa11f93466fb379d5ee4fa`. Availability: **ON BRANCH,** Draft [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), since 2026-12-25. The overview logs are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S39_Report.md` | `dec026dd2215886bc11a6c358f39b628111290a4476d53e12a70874c2098e99c` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S39_Summary.md` | `d10bc3bece54b2184cfae48d93f27bcbf9850da05d6b39ae0074f5ab05c892c3` |

### Session S4: r4 accepted as planning, Owner decisions, receipt

State: CLOSED. 2026-12-25. Class A, same task, branch and PR. Starting SHA `794a925888c4c6321d5390fc9c458583d21ce3a1`.

- **Publication (Human Owner, "Publish both"), done before this session:** [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at the starting SHA, with its description. Read back on 2026-12-25 at 14:59 UTC. The permission has ended.
- **Independent reviewer decision:** ChatGPT on r4 (`6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`): **ACCEPT AS PLANNING.** F19-R3-01 and F19-R3-02 CLOSED, Q19-5 satisfied as a test specification, no new finding, MC-2 unchanged. Planning only, nothing run, no security approval. [[2026-12-25_DPT-PLAN-019_r4_Confirmation]], commit `2ad672cfa913f5ac7c6f45fcbf223ac866220c7d`.
- **Human Owner decisions,** asked and answered together before 15:23:47Z: **P19-1 yes; P19-2 yes (MC-2); P19-3 yes, only the two named exceptions.** Exact words and limits: owner decision register, revision 13, section 23, on the branch of [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62). MC-2 is in force when #61 and that revision are both on `main`.
- **Work:** review record, decision page, receipt. **The plan was not changed after the review.** The one receipt: `08_Operations/Receipts/2026-12-25_222517_DPT-PLAN-019_Read_Contract_Planning.md`.
- **Checks:** tests of the documentation validator 27 of 27, run on the branch of #62 with the same validator and test file; documentation validator 2 (`IMP-P1-01`) and 1 (`IMP-P1-02`) messages, known from before, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits. No trial was repeated.
- **Not run:** T19-01 to T19-19 as acceptance tests; database tests and U03's tests (no code changed); security review.
- **Limits:** T19-18 is **not satisfied** until the building task has shown it. No building task may start.
- **Next action:** publication of the new commits and Ready for Review, if the Owner allows it; then the merge by the Owner.

**The report and summary are shared (§4.8) and not part of this branch or PR.** Record task DPT-PLAN-015, session S40, branch `docs/dpt-plan-015-post-merge-records` ([#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62)), commit `f0e05b82f6066460fa387c5862f8c31d9323a40d`. Availability: **ON BRANCH,** Draft [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), since 2026-12-25. The register and the overview logs are updated on that branch only.

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S40_Report.md` | `80f6130da9b2a713f997cec3bc55d4d49579538616eea4393bad5b0cb9952238` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-25_DPT-PLAN-015_S40_Summary.md` | `dd8ec4f32152a165932f4cd2dc59b1d57232ccc52da3b90abfe56ecbd021698f` |

### Session S5: merge recorded, request for the security review

State: CLOSED. 2026-12-25. Class A. On the branch `docs/dpt-plan-015-post-merge-records` ([#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62)), not on the merged one. LOCAL_ONLY.

- **Publication (Human Owner, "Publish both"):** [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at `f12efe9ec4a54d957f0a2523d8de4bec38758c05`, Ready for Review, 2026-12-25, 15:30 UTC.
- **Merge (Human Owner):** 2026-12-25, 15:43:09 UTC, `d2adca8b2bc2944f83346797ddc75918f867ef2a`. The plan on `main` has the SHA-256 of the reviewed r4, `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd`. The receipt is unchanged.
- **New:** [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]] for sections 2, 4, 5 and 7. It replaces part B of the r2 request. Written by the author; it closes nothing. **The plan is unchanged.**
- **Open point, handed to that reviewer (R5-1):** for an ended permission or an open conflict the row rules do not hide the stored name. Only the view does, and the missing right to use the schema keeps the login from the table.
- **Not run:** T19-01 to T19-19; any security review. T19-18 stays NOT SATISFIED.
- **Next action:** the Owner names a technical reviewer (S1-R). Building (IMP-DB-03) waits for section 9 of the plan.

| Record, shared with DPT-PLAN-015 (S41) | SHA-256 | Class |
|---|---|---|
| [[2026-12-25_DPT-PLAN-015_S41_Report]] | `8a48009f10f8632c1466b738333fba5e7c7a076755bcc78ce9247b052c440b2f` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S41_Summary]] | `99b3e50ec56a1e295d2e0a59e4c63d024dd17aa665f5d99e8d0d9e8853f3f154` | PUBLIC_SAFE |
