---
id: DPT-PLAN-011-S3-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-11-29
tags: [doomparfum, planning, application, owner-decisions, app-03, p30-u03, report]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S3 execution report: Owner APP decisions, SUS-1 revision 2, stack ADR and U03 contract

PUBLIC_SAFE full report; no private copy. Session: Claude Code `aeca52c3-529a-41df-a2d5-900da7b960b6`, `claude-opus-5-5`, 2026-11-28/29 (Asia/Bangkok). Owner instruction: "Owner APP Decisions, Targeted SUS-1 Revision and U03 Contract Preparation". Documentation and contract preparation only.

## TOOL DECISION

```text
TASK: Record Owner APP decisions; SUS-1 revision 2 (SUS-IR-01..06); pinned stack ADR; P30-U03 contract
WORKING_PATH: <repo>/.local/worktrees/post30-app-decision-preparation
REQUESTED_TOOL: /impeccable (12 design commands), /ui-craft, /ui-ux-pro-max:brand
SELECTED_TOOLS: Claude Code file tools; git (local); sha256sum; read-only public metadata requests (PyPI JSON, python.org, GitHub releases, psycopg docs, Debian, Docker Hub, postgresql.org)
TOOL_STATUS: AVAILABLE
EXECUTION_MODE: EXISTING
GIT_WRITE: YES (local records commit only)
OBSIDIAN_WRITE: YES
PRODUCTION_MUTATION: NO
REQUESTED_BUT_NOT_USED: all design commands and skills — the instruction's protected scope forbids design-tool invocation and UI/UX refinement, and the project rule limits them to UI tasks
```

## 1. Intake and routing

Class A (continuation of DPT-PLAN-011 decision preparation) on the existing branch `plan/post30-app-decision-preparation`, worktree unchanged, base `a926385`, start checkpoint `c8bed26` (verified clean). No new task, branch or ID. The DPT-GATE-012 record is kept on its own branch (S12 there).

## 2. Verified inputs

| Check | Result |
|---|---|
| `origin/main` | `a926385dee376cb3172ce756cbe16e77dfc589ad`; PR #38 MERGED; only PR #8 open; neither local branch exists on the remote |
| `web/` tree | `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c`; preview GET 200 (not touched) |
| POST30-ODP-1 r1 | `e828e094…ed27c` = Owner-supplied value = freeze manifest; 9/9 annexes match |
| SUS-1 revision 1 | `62a60760…d54c` = Owner's expected SHA-256; file unchanged after this session |
| Decision brief | `48d734d7…ae53`, unchanged |
| Continuation proposal (security branch) | `e0fd59cd…2173`, unchanged |

## 3. Work performed

1. **Owner decisions recorded** in a new versioned register, separate from the frozen packet: [[Post_PR30_Owner_Decision_Register]] (register revision 1; `b46b7bce92571a9b008abd1a922432fa5a4db0d78e8ad71184a488b98896e9d7`, 7312 B). Owner wording reproduced exactly; decision time NOT CONFIRMED; recording time 2026-11-28T16:52Z; no signature claimed. Counts: 6 ACCEPT-DESIGN, 1 REQUEST-REVISION, 8 UNANSWERED.
2. **SUS-1 revision 2**: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2]] (`077238c79b722b35d204ff7cf036c1fd4f62bcfbbca7c8e88dc432a28bfd5f3b`, 64238 B), built as a copy of revision 1 with exact section replacements; §1 and §6 byte-identical, §17 identical apart from trailing whitespace; new §4A, §10A, §10B, §18 dispositions and §19 change map.
3. **Stack ADR**: [[Post_PR30_Backend_Stack_ADR]] (POST30-STACK-ADR-1; `150201b74f1f37d3671630e0d5e411cdd835209570e03eb4234a4cbf5ec8bb23`, 14298 B).
4. **U03 contract**: [[Post_PR30_U03_Application_Principal_Contract]] (POST30-U03-CONTRACT-1; `c0bcfe72c766841b5e8d52dd18ddc69638f69c6403ae10be62041cbff22736e8`, 29481 B), from the pinned principal annex and a static reading of migrations 001–008 and `database/matching_input.py`.
5. DPT-PLAN-011 task note: session register row and S3 section; logs.

## 4. SUS-IR disposition summary

| Finding | Severity | Status |
|---|---|---|
| SUS-IR-01 authentication callback and cookie | HIGH | ADDRESSED IN PROPOSED TEXT (§4A); provider-dependent gates AT-G1, AT-G2 open |
| SUS-IR-02 logout, revocation, in-flight | HIGH | ADDRESSED IN PROPOSED TEXT (§11); multi-instance coordination BLOCKED; render-deadline window LO-G1 open |
| SUS-IR-03 live-data 404 | MEDIUM | ADDRESSED IN PROPOSED TEXT (§10B evaluation); stable single-root outcome NOT DEMONSTRATED |
| SUS-IR-04 404 uniformity | MEDIUM | ADDRESSED IN PROPOSED TEXT (§10A oracle); frozen-annex reading needs Owner confirmation |
| SUS-IR-05 TLS and egress | MEDIUM | ADDRESSED IN PROPOSED TEXT (§13); mechanisms OPEN (Owner selections) |
| SUS-IR-06 Notes and mock isolation | MEDIUM | ADDRESSED IN PROPOSED TEXT (BJ-07, §12) |

None is independently resolved; the findings are not G-IND findings.

## 5. Normative tensions identified (not resolved here)

| ID | Tension | Handling |
|---|---|---|
| N-1 | The frozen ADR requires "identical unavailable … fixed body and privacy headers"; fresh CSP nonces make UI documents differ | SUS-1 r2 §10A reads "identical" as identical outside defined per-request values, as the frozen service error already carries a per-request `request_ref`. Proposed as a clarification; **Owner confirmation needed**; if read literally, a new reviewed annex version would be required |
| N-2 | The frozen principal plan says login "require[s] exact same-origin/CSRF contract"; a provider callback is a cross-site navigation | SUS-1 r2 keeps sign-in **start** and logout same-origin and defines the callback's CSRF contract as the transaction binding (§4A). Read as satisfying the annex's "exact … CSRF contract"; **Owner confirmation needed** |
| N-3 | The frozen principal plan fixes the session cookie at SameSite=Strict | Kept. The new transaction cookie is SameSite=Lax but is not the session secret; AT-07 handles the first request after login. Not a change to the session profile |
| N-4 | The frozen ADR says no dedicated Next.js server is required | Unchanged from revision 1: chosen, not required; APP-03 still NOT ACCEPTED |

## 6. Stack evidence summary

Exact releases verified from PyPI metadata and release pages: FastAPI 0.165.0 (requires Python ≥ 3.11; new mandatory `opentelemetry-api` dependency), 0.164.0 body limits, 0.162.6 Python 3.10 drop and 0.162.7 cancellation fix (release notes); Pydantic 2.14.4 / pydantic-core 2.50.5; Starlette 1.10.0; Uvicorn 0.54.0 (0.55.0 same-day, not evaluated); psycopg and psycopg-binary 3.3.9 (cp313 and cp314 wheels for Windows and manylinux); Authlib 1.9.10, joserfc 1.8.0, cryptography 50.0.2; CPython 3.14.10 (bugfix branch) and 3.13.18 (security branch); Debian 13 `libpq5` 17.12; `python:3.14.10-slim-trixie` tag present. psycopg docs verified: Windows needs a non-Proactor event loop. **Not verified:** the libpq bundled in psycopg-binary 3.3.9, Uvicorn's settings (page unreachable), Authlib's framework-integration pages (404), security advisories.

## 7. Files changed (this branch)

- New: `06_Engineering/Post_PR30_Owner_Decision_Register.md`, `06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2.md`, `06_Engineering/Post_PR30_Backend_Stack_ADR.md`, `06_Engineering/Post_PR30_U03_Application_Principal_Contract.md`, this report, the S3 summary
- Changed: `07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md`; `08_Operations/{Decision_Log,Agent_Run_Log,Change_Log,Tool_Usage_Log}.md`
- Unchanged: the frozen packet and annexes, SUS-1 revision 1, the decision brief, `web/`, `database/`

## 8. Checks

In the task note S3, with exact commands and results. Not executed: any installation, runtime, database, container or browser test; the LR-08-B spike; independent review of the new documents.

## 9. Git and publication

One local records commit; `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.

## 10. TOOL EXECUTION REPORT

```text
USED: git (fetch, status, show, add, commit — local); gh read-only (pr list/view); sha256sum; Python scripts making read-only public metadata requests; Claude Code Read/Write/Edit
REQUESTED_BUT_NOT_USED: /impeccable commands, /ui-craft, /ui-ux-pro-max:brand (protected scope: no design-tool invocation or UI/UX refinement)
INSTALLED_OR_CHANGED: NONE
VERSIONS_OR_REFS: main a926385; packet e828e094…ed27c; SUS-1 r1 62a60760…d54c; r2 077238c7…5f3b
FILES_CHANGED: §7
OBSIDIAN_UPDATED: YES
GIT_BRANCH_AND_PR: plan/post30-app-decision-preparation, local commit; NOT PUSHED; PR NOT CREATED
CHECKS_AND_EVIDENCE: task note S3
BLOCKERS_AND_NEXT_ACTION: Owner review of SUS-1 r2, the stack ADR and the U03 contract (decisions U03-D1..D9, ST-D1..D7, SUS-1 r2 §16)
```
