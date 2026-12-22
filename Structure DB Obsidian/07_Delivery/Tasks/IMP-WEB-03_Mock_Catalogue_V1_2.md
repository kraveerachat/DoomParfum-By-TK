---
id: IMP-WEB-03
project: DoomParfum By TK
type: implementation_task
status: in-progress
owner: human-owner
updated: 2026-12-22
requirements: [R01, R03, R04, R13, R14, R21]
planning_pr: 47
tags: [doomparfum, implementation, frontend, catalogue, mock-only]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03 — Mock Catalogue V1.2

## Current Task

- **State:** S3 complete 2026-12-22. Owner corrections applied. ACCEPTANCE PENDING: independent review; the Owner confirms the exact Thai of seven C5 texts.
- Type: IMPLEMENTATION, mock only. Agent: Claude Code. Intake class B.
- ID check: no `IMP-WEB-03` branch, PR or task note existed in any ref; the ID appeared only as the proposed name in the merged plan.
- Branch `feat/imp-web-03-mock-catalogue-v1-2`, worktree `.local/worktrees/imp-web-03-mock-catalogue-v1-2`.
- Starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1` (PR #47 merge, equal to remote `main`). Starting `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` (the accepted V1.1).
- Approved plan: [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]] (PR #47 MERGED 2026-12-22; planning checkpoint `56e17cb8cced2d1170215a835946201c5e8e3a14`, specification `7e6fa9b425f187a3469dc0d3739ce238f7d086f2`; both verified as ancestors of `main`).
- Implementation PR: NOT CREATED. LOCAL_ONLY / NOT_PUSHED until the Owner authorizes publication.
- Production mutation allowed: NO.

## Goal / Why

A demonstrable bilingual perfume catalogue on synthetic data, whose presentation layer is the one an authorized backend will later feed.

## In Scope

`web/` within DPT-PLAN-014, the local preview on the loopback interface, and this task's vault records.

## Out of Scope / Do-not-touch

Live mode, a service client, database, authentication, matching, media, real records, deployment, U01 to U13, PRs #8 and #43 to #46, existing receipts, other worktrees.

## Dependencies

PR #47 merged (verified). No U01 to U06 output is needed.

## Acceptance Criteria + Evidence Needed

V12-A01 to V12-A17 of the plan. Author evidence; not an independent acceptance.

| Criterion | Status | Evidence |
|---|---|---|
| V12-A01 | Met | `tests/read-contract.test.ts`: genuine results pass; 30 mutated results, duplicate keys, size, depth and foreign provenance fail |
| V12-A02 | Met | `scan:output` on the running image: no reference, name, contract or cursor text in the 21 client scripts |
| V12-A03 | Met | 48 records once each in all three orders (unit); all five pages in EN and TH (browser) |
| V12-A04 | Met | Malformed, foreign, altered and expired cursors and handles (unit); expired page and restart (browser) |
| V12-A05 | Met | All 49 record pages read in both languages: five states, five different texts |
| V12-A06 | Met | Layer order at 320, 768 and 1440 px; general notes outside the layers |
| V12-A07 | Met | A reader with only READ-1 capabilities pages and searches with no filters and no name order (unit, at state level) |
| V12-A08 | Met | Unoffered values, repeated values and undeclared keys (unit and browser) |
| V12-A09 | Met | 404 in the page's language for unknown, old-slug and malformed references |
| V12-A10 | Met | Dataset validator with 12 negative controls |
| V12-A11 | Met | Language switch keeps filters and order, drops the handle, works without scripting |
| V12-A12 | Met | V1.1 suite rerun in Chrome and Edge with the changed tests listed in the S1 report |
| V12-A13 | Met (automated part) | axe on every new state; keyboard-only search, filter and paging. Screen reader and physical phone: NOT RUN |
| V12-A14 | Met | Only `form-action` differs in the policy; methods, `Allow`, `no-store` and noindex checked per route |
| V12-A15 | Met | JS at most 200 KiB and CLS at most 0.1 on five routes in both languages |
| V12-A16 | Met for the 52 reviewed texts; seven C5 texts open | The Owner answered the batch on 2026-12-22 and the answers are applied and tested ([[2026-12-22_IMP-WEB-03_Owner_Decisions]]). The C5 texts follow the approved meaning and stay `draft` until the Owner confirms their Thai wording |
| V12-A17 | Met | 23 refusal cases (unit); real requests, no echo, no search text in address, headers or container log (0 lines) |

## Task Map

CP0 baseline · CP1 contract and port · CP2 synthetic data and mock adapter · CP3 catalogue · CP4 detail · CP5 language and Owner batch · CP6 verification.

CP0 to CP5 done. CP6 done except independent review. All evidence was repeated on the S3 candidate.

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Build, verify and demonstrate V1.2 | CLOSED | PARTIAL (Owner and independent review open) | code `fe046df4d8c8cefb518ca6aa8f8600796614dc1e`; the records commit is on top | [[2026-12-22_IMP-WEB-03_S1_Report]] |
| S2 | Publish the S1 checkpoint | CLOSED | Draft #48 | `e0e5c51` | Publication event below |
| S3 | Apply the Owner corrections | CLOSED | COMPLETE (independent review open) | code `9864eb69ae6e75017c502434f32dad4f2139b1a5`; records on top | [[2026-12-22_IMP-WEB-03_S3_Report]] |

### Session S1: build, verify and demonstrate V1.2

State: CLOSED. Agent: Claude Code (author). Started and ended 2026-12-22. Intake class B. Starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`. PR NOT CREATED.

- **Plan, scope, expected evidence, do-not-touch:** as in the sections above.
- **Work, files, defects, tests, tests not run, tools:** [[2026-12-22_IMP-WEB-03_S1_Report]].
- **Decisions:** none by the Owner in this session. Interface choices C1 to C6 are proposed in [[2026-12-22_IMP-WEB-03_Owner_Review_Batch]].
- **Result:** PARTIAL.
- **Security and privacy:** one new accepted request type (the search form), as merged in D-V12-1. Search text stays in process memory. Specialized security verification is deferred, not performed.
- **Known limitations:** listed in the report.
- **Next action:** Owner answers the review batch; then independent review of the exact candidate; then publication, if authorized.

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-22_IMP-WEB-03_S1_Report]] | S1 | `17acfe2e72d1e76949b2f1551d21fc457a047e7f6edfd53b8e47ad657f4cb5d6` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S1_Summary]] | S1 | `4d12a2a216ca4855082a28285d23d9ef7278947cf986f82cee1f9a864ed65848` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Owner_Review_Batch]] | S1 | `d97badb2e55271e59c50e2b823e2f5f370c7b6baa19e86100647c04c7ef03c10` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S3_Report]] | S3 | `49f7f28d9061cce811d91e123aea321d35dce08694c1db35ff879ca0cca8f480` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_S3_Summary]] | S3 | `9bfd7bc2724fe830807e2e85e9fcf55b71bd20cb1b67863792b3748e758c30bb` | PUBLIC_SAFE |
| [[2026-12-22_IMP-WEB-03_Owner_Decisions]] | S3 | `f5f92c517a3c0c89ac188b0b382b396df1032cda9d69e0e4b54ef18d61645227` | PUBLIC_SAFE |
| [[IMP-WEB-03_Local_Demo_Guide]] | S1 | living guide, no fixed hash | PUBLIC_SAFE |

## Latest Git Checkpoint / SHA

Code `fe046df4d8c8cefb518ca6aa8f8600796614dc1e`. LOCAL_ONLY / NOT_PUSHED.

## Publication event (2026-12-22, S2)

Supersedes the `NOT_PUSHED` and `PR NOT CREATED` entries above for state only.

- The Owner authorized one publication of this exact checkpoint. The authorization is used and has expired.
- Published head `e0e5c515b4151b270285c1a09eabbe3917798e57`, Draft [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48), base `main` `fd8404e`, MERGEABLE at creation. Remote head and Draft state verified after creation.
- Preflight: scope, `git diff --check`, scan of all newly exposed commits (0 secrets, 0 private paths), 33 inherited validator diagnostics, and migrations, receipts and test evidence identical to `main`.
- This entry is LOCAL_ONLY. It is a successor of the published head and must not be pushed without a new authorization.
- Next: Owner review batch (V12-A16), then independent review. Acceptance stays pending; no receipt.

### Session S3: Owner corrections

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `736a3f0b8bb3de6291f41a90e6a5acf97df7bb0e`.

- **Plan and scope:** the Owner's instruction of 2026-12-22, Workstream A; `web/` texts and tests, and these records.
- **Work, tests, failures, tools:** [[2026-12-22_IMP-WEB-03_S3_Report]].
- **Decisions:** [[2026-12-22_IMP-WEB-03_Owner_Decisions]].
- **Security and privacy:** no change. Specialized security verification stays deferred.
- **Next action:** independent review of `9864eb69ae6e75017c502434f32dad4f2139b1a5`. Publication needs a new authorization.
