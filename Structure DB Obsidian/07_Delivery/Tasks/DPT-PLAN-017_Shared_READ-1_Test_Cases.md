---
id: DPT-PLAN-017
project: DoomParfum By TK
type: task
status: acceptance-pending
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, planning, read-contract, test-cases, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-017: shared READ-1 test cases

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-017-shared-read-1-test-cases`, from `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4` |
| PR | Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) at `5adddcca432c024a7071e047e697c31efaef0a80`; S2 LOCAL_ONLY |
| State | **ACCEPTANCE PENDING:** plan r1 published; the review can be commissioned with [[DPT-PLAN-017_r1_Review_Handoff]]; no reviewer, no receipt |
| Production mutation allowed | NO |

ID check on 2026-12-24: no branch, commit, note or PR used `DPT-PLAN-017` or `IMP-READ-01`.

## Goal

One plan for recorded, invented answers that the website and the future read service (U06) are both tested against. **In scope:** cases, expected results, empty states, limits, acceptance, dependencies. **Out of scope:** code, a service, a database, real data, a change of READ-1 or of the website's checks.

**Dependencies:** READ-1 accepted as a design (APP-05, APP-06). Nothing else.

**Accepted when:** a non-author has reviewed the plan, the Owner has answered P17-1, the one receipt is written, and the Owner merges. Building is a task of its own (proposed ID IMP-READ-01).

## Session register

### Session S1: plan r1

State: CLOSED. 2026-12-24. Class B. Starting SHA `b4244759a119996c317bcbb5122ff4a6118e6ff4`.

- **Work:** [[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]] r1 at `4f681a1d5743794909e856c3dbf90d824ed9dc81`, SHA-256 `243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297`.
- **Decisions:** routine agent decisions only (place and form of the files, both open to the review). No Owner or reviewer decision.
- **Checks:** 66 of 66 invented answers gave the listed result with an unchanged copy of the website's reader, in a temporary folder; the search results were equal in Node and Python; documentation validator 10/9 messages, all old links in two overview pages, none from the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** T17-01 to T17-10; B-01, B-02 and B-10 to B-12; the website's own tests (no code changed); independent review.
- **Limits:** the trial was made by the author, and its files were not kept.
- **Correction to the shared report:** 10/9 is the state of the work commit: 8 old links in two overview pages and 2 older messages about test evidence of the database scripts (1 in the second mode). With the two logs of this session the branch has 38/37 messages. All 28 additional ones are old links that already stand on `main`; none comes from the new text. The report is not edited.
- **Next action:** first publication as one Draft PR if the Owner allows it; planning review by a non-author; answer to P17-1; receipt.

### Session S2: publication, request for a review

State: CLOSED. 2026-12-24. Class A. Starting SHA `5adddcca432c024a7071e047e697c31efaef0a80`. Record task of this sprint. Full record: [[2026-12-24_DPT-PLAN-017_S2_Report]]; summary: [[2026-12-24_DPT-PLAN-017_S2_Summary]].

- **Publication event:** Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) at the starting SHA, together with [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) at `c3ffab4`; read back at 15:02:34Z. The authorization has ended.
- **Work:** [[DPT-PLAN-017_r1_Review_Handoff]] at `b6e9feee1eafad6bb197bdaf78f86e89de39a127`. The plan is not edited.
- **Decisions:** the publication (Human Owner). None by a reviewer.
- **Checks:** preflight and read-back passed; all links open; documentation validator 38/37 messages, none from the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** T17-01 to T17-10; independent review.
- **Next action:** the Owner names a reviewer.

## Reports index

| Report | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-24_DPT-PLAN-017_S2_Report]], shared with DPT-PLAN-015 S26 | S2 | `95ca5e128d36f9556635d1e6479b283277359eb014bec4cc424d9ec256e37036` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-017_S2_Summary]], shared with DPT-PLAN-015 S26 | S2 | `58a2748bbace42bbad6d4e03ad9ae7c6c31e64a62bb659c33dbcbb1e9dc73b15` | PUBLIC_SAFE |

The records of S1 are shared with DPT-PLAN-015 (§4.8). **They are not part of this branch or its PR.** Record task: DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `c3ffab4ba01a32eea6745f6032e23e4398773f1f`. Availability: **ON BRANCH**, #50, since 2026-12-24.

| Path from the repository root | Session | SHA-256 |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-24_DPT-PLAN-015_S25_Report.md` | S1 | `aa8e1b2bf4948cf00291ea8a14603958d68a81e7cd173644c19b33cba9e18e0a` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-24_DPT-PLAN-015_S25_Summary.md` | S1 | `a12caef9805b1842d8ba9d53ae6d4d12e9958366cd4613ad231296742df0ae8c` |

## Receipt

NOT CREATED. It is written after the planning review.
