---
id: DPT-PLAN-011-S2-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-11-28
tags: [doomparfum, planning, application, app-decisions, report]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S2 execution report: APP-01 to APP-07 decision preparation and APP-03 SEPARATE-UI-SERVER contract proposal

PUBLIC_SAFE full report; no private copy. Session: Claude Code `aeca52c3-529a-41df-a2d5-900da7b960b6`, `claude-opus-5-5`, 2026-11-28 (Asia/Bangkok). Owner instruction: "DoomParfum By TK — Post-PR38 Security and Backend Preparation", Workstream B (preparation only).

## TOOL DECISION

```text
TASK: POST30-ODP-1 APP-01..07 decision preparation; APP-03 SEPARATE-UI-SERVER contract proposal (Workstream B)
WORKING_PATH: <repo>/.local/worktrees/post30-app-decision-preparation
REQUESTED_TOOL: NONE (frontend design skills excluded by the instruction)
SELECTED_TOOLS: Claude Code native file tools; git (local); gh (read-only); three read-only web-fetch sub-agents for primary documentation
TOOL_STATUS: AVAILABLE
EXECUTION_MODE: EXISTING
GIT_WRITE: YES (local branch and local commit only)
OBSIDIAN_WRITE: YES
PRODUCTION_MUTATION: NO
```

## 1. Intake (DW §3.6)

- Task: **DPT-PLAN-011** (owner of POST30-ODP-1 and its 15 decisions; PR #31 merged 2026-11-17 at `183f1d857d83b64819762a2237c908fb95e36cb4`). No new task ID allocated.
- Class: the decision brief is a **class A** continuation of DPT-PLAN-011's decision-preparation scope. The APP-03 `SEPARATE-UI-SERVER` contract is a "new contract" that the merged plan does not contain, and it departs from the ADR note that no dedicated Next.js server is required, so it is a **class C planning amendment** (docs only). Both are carried on one successor docs-only Planning branch because the brief depends on the contract and they need the same Owner gate. If the Owner prefers a distinct planning ID for the amendment, one must be allocated by the Owner (no collision found for the next free DPT-PLAN number, but none is taken here).
- Branch `plan/post30-app-decision-preparation` from `origin/main` `a926385dee376cb3172ce756cbe16e77dfc589ad`, isolated worktree. Not combined with the DPT-GATE-012 security records (separate branch `docs/dpt-gate-012-u01-continuation`).

## 2. Verified inputs

| Check | Result |
|---|---|
| POST30-ODP-1 r1 packet, Git LF bytes on `a926385` | `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` = freeze manifest |
| 9 normative annexes of the freeze manifest | 9/9 MATCH; unchanged since freeze checkpoint `53555db` |
| Owner status | 15/15 PROPOSED / UNANSWERED (`owner_answer: null`) |
| PR #38 | MERGED 2026-11-28T11:48:57Z at `a926385`; `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` = candidate `53d01265962059655764f8d65be5b71329e600c4` |
| Preview `127.0.0.1:3000` | GET `/` 200 with `private, no-store, max-age=0`; GET `/th/perfume/nope` 404. Not rebuilt or recreated |
| Dependency map edges used | U04 ← U01, U02, U03; U05 ← U03, U04; U06 ← U05; U07 ← U06; U03 has no U01 prerequisite |

## 3. Primary documentation research (read-only, 2026-11-28)

Three read-only web-fetch sub-agents read public pages; no project data was sent.

| Source | Findings used |
|---|---|
| fastapi.tiangolo.com release notes and version policy | Newest 0.165.0 (2026-11-18); 0.164.0 "configurable request body size limits", 0.162.6 drops Python 3.10, 0.162.5/0.162.7 cancellation cleanup fixes — **from a summary of a long page, to be re-verified**; pin exact versions |
| pydantic.dev strict mode, JSON, ConfigDict | Duplicate JSON keys: last value wins, no reject option stated; `extra` default `'ignore'`; `allow_inf_nan` default `True`; date/time accept strings even in strict mode; no nesting limit stated |
| psycopg.org (docs 3.3.10.dev1) | Current release 3.3.9; `cancel_safe(timeout)` since 3.2, non-blocking with libpq ≥ 17; task cancellation "does not guarantee that the operation will not complete"; pool uses one fixed conninfo, commits or rolls back on return, discards broken connections, does not actively check idle connections |
| nextjs.org (pages dated 2026-08 to 2026-11; no version string displayed) | DAL + `server-only` + minimal DTOs; taint APIs experimental; fetch "auto no cache" but a static route fetches once at build; `prefetch={false}` disables viewport and hover prefetch; `global-not-found.js` still experimental; `notFound()` keeps status 200 once streaming has started; Proxy checks are optimistic only |

## 4. Work performed

1. Wrote [[Post_PR30_APP_Decision_Brief]] (POST30-APP-DECISION-BRIEF-1; 25164 B LF; SHA-256 `48d734d79dbf5bc343a60efd1c1defaded38ef337331cc4c4993cef5b1ffae53`): architecture, trust boundaries, flows, deployment concept, FastAPI evaluation with gaps and mitigations, exact APP-01 to APP-07 matrix, traceability, dependency-aware sequence, tests, prerequisites.
2. Wrote [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1; 26678 B LF; SHA-256 `62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c`): responsibilities, origin and internal boundaries, session propagation, no-DB and no-bundle rules, caching and prefetch, error mapping, the live-record 404 contract (LR-01 to LR-08, mechanism options), logout, route preservation, Docker concept, secret handling, tests APP03-T01 to T18, Owner decisions. This hash is the value an APP-03 answer would bind.
3. Appended S2 to the [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]] task note, including the PR #31 merge record that the note lacked.

## 5. Findings and discrepancies

| ID | Finding | Handling |
|---|---|---|
| S2-F1 | The DPT-PLAN-011 task note still shows PR #31 as OPEN/Draft; GitHub shows it MERGED 2026-11-17T14:02:10Z at `183f1d8` | Additive post-merge record in the task note S2 |
| S2-F2 | The IMP-WEB-02 next-slice packet's suggested order (step 2) lists SEQ-01 and DATA-01 to DATA-05 together, while DATA-01, DATA-04 and SEQ-01 sit inside the U01 BatchA gate (Contract r14 §7 A2) | Flagged in the brief §11; the U01 gate governs those three |
| S2-F3 | The ADR's first-slice route IDs (`/sign-in`, `/catalogue`, `/perfumes/:id`, `/settings`) differ from the V1.1 paths, and V1.1 uses slugs while POST30-READ-1 takes a canonical UUID | SUS-1 §10 LR-01 and §12 map them; new sign-in and settings screens need UI approval |
| S2-F4 | Framework gaps against POST30-READ-1: duplicate-key acceptance, no depth limit, NaN accepted by default, timestamp-string coercion in strict mode | Brief §6: mandatory strict pre-parse and DTO configuration |
| S2-F5 | The mock CSP has `form-action 'none'`; a live logout POST needs `form-action 'self'` | SUS-1 §3 item 4 |
| S2-F6 | Mock client components filter a catalogue passed to the client | Allowed for synthetic fixtures only; live search and paging are server-side (SUS-1 BJ-02) |

## 6. Files changed (this branch)

- `Structure DB Obsidian/06_Engineering/Post_PR30_APP_Decision_Brief.md` (new)
- `Structure DB Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal.md` (new)
- `Structure DB Obsidian/07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md` (append S2)
- `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-11-28_DPT-PLAN-011_S2_Report.md` (this file; new topic folder, none existed)
- `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-011/2026-11-28_DPT-PLAN-011_S2_Summary.md`
- `Structure DB Obsidian/08_Operations/{Decision_Log,Agent_Run_Log,Change_Log,Tool_Usage_Log}.md` (appends)

Not changed: the frozen packet, its nine annexes, `web/`, `Project_Status.md` (deferred to avoid a second append conflict with the DPT-GATE-012 branch).

## 7. Checks

In the task note S2 with exact commands and results. Not executed: any runtime, framework, dependency, Docker, database or browser test; Markdown rendering; independent review of this brief.

## 8. Decisions

None accepted. Proposed: `SEPARATE-UI-SERVER(new contract)` for APP-03 (differs from the packet recommendation); the packet recommendations for APP-01, -02, -04, -05, -06 and -07 unchanged.

## 9. Git and publication

Local commit only: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`. Prepared Draft PR body: `.local/pr-bodies/DPT-PLAN-011_APP_Decision_Preparation_Draft_PR_Body.md` (ignored, not committed).

## 10. TOOL EXECUTION REPORT

```text
WORKING_PATH: <repo>/.local/worktrees/post30-app-decision-preparation
USED: git (worktree add, show, ls-tree, diff, add, commit — local only); gh pr view/list (read-only); sha256sum over Git blobs;
      curl GET of the local preview (read-only); 3 web-fetch sub-agents (public documentation, read-only); Claude Code Read/Write/Edit
REQUESTED_BUT_NOT_USED: frontend design skills (excluded by the instruction)
INSTALLED_OR_CHANGED: NONE
VERSIONS_OR_REFS: main a926385; packet e828e094…ed27c; candidate versions in §3 are observations, not selections
FILES_CHANGED: §6
OBSIDIAN_UPDATED: YES
GIT_BRANCH_AND_PR: plan/post30-app-decision-preparation, local commit; PR NOT CREATED; NOT PUSHED
CHECKS_AND_EVIDENCE: task note S2
BLOCKERS_AND_NEXT_ACTION: Owner answers APP rows; Owner publication authorization and identity
```
