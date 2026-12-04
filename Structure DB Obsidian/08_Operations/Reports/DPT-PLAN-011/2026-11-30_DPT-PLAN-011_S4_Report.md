---
id: DPT-PLAN-011-S4-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-11-30
tags: [doomparfum, planning, application, owner-decisions, app-03, p30-u03, keycloak, report]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S4 execution report: targeted SUS-1 and U03 corrections, Keycloak evaluation, dependency and advisory verification

PUBLIC_SAFE full report; no private copy. Session: Claude Code `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`, `claude-opus-5-5`, 2026-11-30 (Asia/Bangkok). Owner instruction: "Final Targeted Application Contract Corrections and Keycloak Evaluation". Documentation, technical research and static contract preparation only.

## TOOL DECISION

```text
TASK: SUS-1 r3, stack ADR r2 (incl. Keycloak evaluation), U03 contract r2, register r2, static validation
WORKING_PATH: <repo>/.local/worktrees/post30-app-decision-preparation
REQUESTED_TOOL: NONE (Claude Code itself)
SELECTED_TOOLS: Claude Code file tools; git (local); gh CLI read-only (PR state, GitHub Advisory DB, Keycloak advisories/releases, code search); sha256sum; Python scripts making read-only public requests (PyPI JSON, OSV API, python.org, Docker Hub, quay.io, keycloak.org guides, raw tag-pinned source on GitHub, postgresql.org, Debian, psycopg docs)
TOOL_STATUS: AVAILABLE
EXECUTION_MODE: EXISTING
GIT_WRITE: YES (local commit only)
OBSIDIAN_WRITE: YES (DPT-PLAN-011 application records only)
PRODUCTION_MUTATION: NO
FRONTEND DESIGN TOOLS: NOT APPLICABLE (no UI work)
```

## 1. Intake and routing

Class A (continuation of DPT-PLAN-011) on the existing branch `plan/post30-app-decision-preparation`, existing worktree, base `main` `a926385`, start checkpoint `39acbbd` (verified clean; two commits ahead of `main`, neither on the remote). No new task, branch, ID or planning branch. Remote state verified read-only: `origin/main` = `a926385dee376cb3172ce756cbe16e77dfc589ad`; PR #38 MERGED 2026-11-28T11:48:57Z at that commit; no PR and no remote branch for this branch; the only open PR is #8 (Draft, preserved); repository visibility PUBLIC. The primary checkout's unrelated matching-planning files and every other worktree were not touched. DPT-GATE-012 (`docs/dpt-gate-012-u01-continuation` at `a19257a`) was not read for writing and not modified.

## 2. Verified inputs and frozen bindings

Canonical hashes are of Git LF bytes (`git show HEAD:<path>`); the Windows checkout stores the frozen packet files with CRLF, the S2–S4 files with LF.

| Binding | Expected | Observed | Result |
|---|---|---|---|
| POST30-ODP-1 r1 | `e828e094…ed27c` | same (Git LF); working tree CRLF `1c2ef18f…` | MATCH |
| 9 normative annexes | freeze manifest | 9/9 match; packet and annexes unchanged since `a926385` | MATCH |
| SUS-1 r1 | `62a60760…d54c` | same | MATCH |
| SUS-1 r2 | `077238c7…5f3b` | same | MATCH |
| POST30-STACK-ADR-1 r1 | `150201b7…bb23` | same | MATCH |
| POST30-U03-CONTRACT-1 r1 | `c0bcfe72…e8` | same | MATCH |
| Register r1 | `b46b7bce…d9d7` | same | MATCH |

## 3. Owner direction recorded

Exact Thai wording and the three-state table (direction / exact acceptance / operational authorization) are in [[Post_PR30_Owner_Decision_Register]] §6 (register revision 2). Directions recorded: ST-D1 to ST-D7, U03-D1 to U03-D9, self-hosted OIDC with Keycloak as the primary evaluation candidate. Not given: acceptance of any exact contract or stack; any installation, implementation, push, PR, database access or real-data binding. The six APP ACCEPT-DESIGN rows are retained; APP-03 stays REQUEST-REVISION / NOT ACCEPTED; DATA-01 to DATA-05, MEDIA-01, MEDIA-02 and SEQ-01 stay UNANSWERED (DATA-01, DATA-04, SEQ-01 in the U01 BatchA gate).

## 4. Revised candidates (PROPOSED, not accepted)

| ID | Revision | File | SHA-256 (LF) | Bytes |
|---|---|---|---|---|
| POST30-APP03-SUS-1 | 3 | `06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r3.md` | `e6a4cf75d0da95f778baa7595c8b0b404cbd0bc66a298eac8080f89d7c4e83b1` | 107687 |
| POST30-STACK-ADR-1 | 2 | `06_Engineering/Post_PR30_Backend_Stack_ADR_r2.md` | `ed089af50b063351ab12e2f729015f8c8bfe82b162aa56bf686cdf2f08f7a3a1` | 46559 |
| POST30-U03-CONTRACT-1 | 2 | `06_Engineering/Post_PR30_U03_Application_Principal_Contract_r2.md` | `6fbcfa74db479ea1519d1f3ccbca192d41f949d6fee9824399e1c770820cdbe3` | 60308 |
| Owner decision register | 2 | `06_Engineering/Post_PR30_Owner_Decision_Register.md` | `152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84` | 17785 |

SUS-1 r3 was built from r2 by targeted section edits: §1, §6 to §10B, §12 and §17 are byte-identical to r2 (checked). U03 r2 was built from r1 the same way: §2, §3, §6, §7 intro, §7.1 to §7.3 and §10 byte-identical. Revisions 1/2 of SUS-1, revision 1 of the ADR and revision 1 of the U03 contract are unchanged.

## 5. Finding status (none closed by its author)

| Finding | Status |
|---|---|
| SUS-IR-01 | ADDRESSED IN PROPOSED TEXT (start POST + `Origin`; exact method allowlist with verified Next.js 16.4.6 auto-HEAD/OPTIONS, Starlette auto-HEAD, FastAPI exact methods; AT-11 start-time session disposition; AT-12 concurrency; AT-13 account switch with `prompt=login`; AT-14 closed parameter sets incl. Keycloak `session_state`; AT-15 logging/referrer; §4B PV-01 to PV-18). Keycloak runtime behaviour NOT VERIFIED |
| SUS-IR-02 | ADDRESSED IN PROPOSED TEXT (cases C1–C5; publication-commit invariant under one lock shared with revocation, so C2 is discarded and the 100 ms bound is not a grace period; UI publication check UP-01 to UP-03). UP-G1 (placement in Next.js) **BLOCKED** pending a demonstration; invariant PROPOSED / NOT DEMONSTRATED; Owner acceptance of the C4/C5 residual required |
| SUS-IR-03, -04, -06 | Carried forward unchanged from r2 |
| SUS-IR-05 | ADDRESSED IN PROPOSED TEXT for the Keycloak topology only; mechanisms OPEN |
| U03-IR-01 | ADDRESSED IN PROPOSED TEXT (§7.6 effective-privilege manifest M1–M13, S/D/L labelling); NOT VERIFIED until disposable tests |
| U03-IR-02 | ADDRESSED IN PROPOSED TEXT (r1 claim withdrawn; §5A R1–R8 lifecycle with lease tracking; §5B primitive) |
| U03-IR-03 | ADDRESSED IN PROPOSED TEXT (U03-T03a/b/c) |

## 6. Normative-conflict dispositions (SUS-1 r3 §20)

N-1: service level **compatible clarification** (frozen `Post30SafeError.v1` itself carries a per-request `request_ref`); UI document level **unresolved pending implementation evidence** (literal byte identity would be a material amendment). N-2: **compatible clarification** (start and session end are same-origin; the callback's CSRF contract is the transaction binding; a conjunctive reading would contradict the annex's own one-callback OIDC flow). N-3: **compatible clarification** (session cookie unchanged). N-4: **compatible clarification** (a packet-defined `SEPARATE-UI-SERVER(new contract)` alternative). Each needs Owner confirmation (D-APP03).

## 7. Keycloak recommendation

Keycloak **26.8.2** (published 2026-11-05; the only maintained stream: community fixes go to the current `major.minor`), image `quay.io/keycloak/keycloak@sha256:7e66a96e4739239070aeaf72e4c5decf0f7f682cfc725b9f7ea2b336eaba38b3` (observed, not pulled), OpenJDK 21 inside the image, PostgreSQL 14–18 supported. No advisory applicable to 26.8.2 in the checked sources (one OSV range artefact resolved). 26.8.1 and 26.8.2 list 22 and 33 security-fix entries: a patch obligation is part of the choice. Dedicated PostgreSQL instance for Keycloak (K1). Separate identity origin, one canonical issuer, allowlisted public paths only, administration loopback-only, no Internet egress. Remaining exact-provider decisions KC-D1 to KC-D7 (stack ADR r2 §7.7). Source-verified at tag 26.8.2: PKCE method attribute, ID-token algorithm attribute, RFC 9207 `iss` by default, `session_state` always added, `max_age` parameter, `AUTH_TIME` note, token-type constants; runtime behaviour NOT VERIFIED.

## 8. Dependency compatibility and advisory coverage

Sources per exact version: OSV `/v1/query`, GitHub Advisory Database (`affects=`), PyPI `vulnerabilities`; Keycloak repository advisories, OSV Maven (9 artifacts), GHSA DB, release notes; postgresql.org security page; Debian security tracker. Positive controls detected known advisories. Not covered: image OS packages and Java libraries (no image pulled); CPython beyond its release list and repository advisories; anything after 2026-11-30T08:27Z. No runtime test of any component.

Findings that change candidates: (1) `opentelemetry-api` must be exactly **1.45.2** (FastAPI's floor 1.44.0 admits two 2026 parsing advisories, GHSA-xcq7-p3pf-p88h and GHSA-mf5v-w3w3-f6cg); FastAPI's native telemetry is inert without an SDK provider but is disabled explicitly anyway. (2) The last recorded DoomParfum PostgreSQL server is **16.15** (repository evidence 2026-11-11); 16.16 (2026-11-12) fixes row-security, security-barrier, `pg_temp` and authenticated code-execution CVEs, so provisioning and live integration are **BLOCKED** until ≥ 16.16 (live NOT REVALIDATED). (3) L2: psycopg 3.3.9 pure-Python with Debian `libpq5 17.12-0+deb13u1`; psycopg-binary removed from the Linux runtime; native Windows libpq ≥ 17 NOT VERIFIED (last documented Windows bump 16.4) → decision D-WIN. (4) Uvicorn **0.54.0** recommended over 0.55.0 (equal advisory status; 0.55.0's changes do not apply to a one-worker h11 service; 0.55.0 was two days old). (5) Authlib 1.9.10's `auth_time` check is presence/type only and accepts booleans → service-side PV rules; its ready-made clients need `httpx` → decision D-HTTP. Candidate closure of 20 distributions derived from metadata; **no lock file and no resolver run**.

## 9. Remaining blockers by stage

Consolidated, deduplicated list: register §7. **A** (before contract acceptance): D-APP03, D-STACK, D-HTTP, D-WIN, D-S2S, D-KC-A, D-U03, D-PUBLIC. **B** (before disposable implementation): B-1 implementation authorization (test issuer, throw-away test CA, disposable PostgreSQL ≥ 16.16), B-2 re-verification and lock. **C** (before real provisioning or live integration): D-PG (≥ 16.16), C-REVAL, D-KC-C, D-TLS, C-PROV. **D** (deferred): U05 policies and repository; U06 final-gate content and epochs; U07 LR-08-B spike, UP-G1 spike, C4 window, UI and editorial approvals.

## 10. Independent application-contract review prompt (prepared, NOT commissioned)

```text
Independent application-contract review — DoomParfum By TK, DPT-PLAN-011 (read-only)

Reviewer independence: you must not be the author (Claude Code session 86cba1eb… or aeca52c3…),
and preferably not the same model family. Do not modify the repository or vault; deliver your report
separately with its own SHA-256. This is an application-security design review. It is NOT the
DPT-GATE-012 / U01 G-IND review and cannot satisfy it.

Repository: kraveerachat/DoomParfum-By-TK, branch plan/post30-app-decision-preparation at the S4
checkpoint commit named in the S4 task-note record (base main a926385dee376cb3172ce756cbe16e77dfc589ad).
Verify every hash on Git LF bytes before reviewing:
  POST30-APP03-SUS-1 r3   e6a4cf75d0da95f778baa7595c8b0b404cbd0bc66a298eac8080f89d7c4e83b1
  POST30-STACK-ADR-1 r2   ed089af50b063351ab12e2f729015f8c8bfe82b162aa56bf686cdf2f08f7a3a1
  POST30-U03-CONTRACT-1 r2 6fbcfa74db479ea1519d1f3ccbca192d41f949d6fee9824399e1c770820cdbe3
  Owner decision register r2 152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84
Controlling frozen inputs: POST30-ODP-1 r1 e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c
and its 9 annexes per Post_PR30_Packet_Freeze.json (principal plan, first-slice ADR in particular).

Review, with clause citations:
1. SUS-1 r3 §4A/§4B: login CSRF at start and callback; the exact method allowlist against the cited
   framework source (Next.js v16.4.6 auto-implement-methods.ts; Starlette 1.10.0; FastAPI 0.165.0);
   AT-11 start-time session disposition and fail-closed cases; PV-01..PV-18 completeness (max_age,
   auth_time, nbf, token type, algorithm confusion, keys, issuer/RFC 9207, aud/azp, substitution);
   closed parameter sets and logging/referrer rules.
2. SUS-1 r3 §11: whether the publication-commit invariant really orders every revocation before or
   after commit (C1–C5), whether UP-01..UP-03 meet the frozen "Publish UI only if session/view/request
   generation is still current", whether UP-G1 is correctly BLOCKED, and whether the C4/C5 residual is
   within the frozen "cannot retract bytes already sent" or needs an annex amendment.
3. SUS-1 r3 §20 N-1..N-4 classifications against the exact frozen clauses.
4. U03 r2 §7.6 manifest M1–M13: completeness of effective privileges (PUBLIC, defaults, predefined
   roles, recursive memberships and options, ownership, security definer, search_path/pg_temp,
   read-only transactions); §5A rotation lifecycle (lease states, same-role vs operator termination,
   fail-closed recovery); §5B primitive; U03-T03a/b/c oracle consistency; §14 exact values.
5. Stack ADR r2: exact-version evidence, advisory coverage statement and its stated limits, the
   OTel 1.45.2 pin, PostgreSQL ≥ 16.16 blocker, L2 libpq method, Uvicorn 0.54.0 choice, D-WIN, D-HTTP,
   D-S2S, and the Keycloak evaluation (release/support, protocol table, topology, storage K1/K2,
   reachability, administration, KC-D1..KC-D7). Re-check advisories at review time.
6. Cross-document consistency with the register r2 §7 consolidated list (no duplicated or missing
   decision; stages A–D correct; directions vs acceptance vs authorization kept separate).

Report per finding: ID, severity (HIGH/MEDIUM/LOW), file and clause, problem, required correction,
whether a frozen-annex amendment is required, verification status. State explicitly anything you
could not verify. Do not mark any contract accepted; acceptance is an Owner decision.
```

## 11. Files changed (this branch, S4)

New: `06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r3.md`, `06_Engineering/Post_PR30_Backend_Stack_ADR_r2.md`, `06_Engineering/Post_PR30_U03_Application_Principal_Contract_r2.md`, `08_Operations/Reports/DPT-PLAN-011/2026-11-30_DPT-PLAN-011_S4_Report.md`, `08_Operations/Summaries/DPT-PLAN-011/2026-11-30_DPT-PLAN-011_S4_Summary.md`. Modified: `06_Engineering/Post_PR30_Owner_Decision_Register.md` (register revision 2, additive), `07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md` (S4 row and section), `08_Operations/Decision_Log.md`, `Change_Log.md`, `Agent_Run_Log.md` (S4 row; S3 commit recorded), `Tool_Usage_Log.md`. No packet, annex, earlier candidate revision, `web/`, `database/`, receipt, security-branch or private-vault path.

## 12. Checks

Recorded in the task note S4 section (frozen bytes, hashes, changed paths, section identity, cross-references, decision consistency, validator baseline, sensitive-content scan, `git diff --check`).

## 13. Git and publication

One local commit on `plan/post30-app-decision-preparation`; its SHA is recorded by the next session (a commit cannot contain its own SHA). `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

## 14. TOOL EXECUTION REPORT

```text
USED: git (status, show, diff, ls-remote, add, commit — local); gh read-only (pr view/list, repo view, advisories, Keycloak releases and security advisories, code search, git refs); sha256sum; Python scripts making read-only public GET/POST queries (PyPI JSON, OSV, python.org, Docker Hub, quay.io, keycloak.org, raw.githubusercontent.com tag sources, postgresql.org, Debian, psycopg docs) with a generic client name and no project data; Claude Code Read/Write/Edit
REQUESTED_BUT_NOT_USED: NONE
INSTALLED_OR_CHANGED: NONE (no package, Java, Keycloak, image, container, network, volume, realm, credential, key or certificate)
VERSIONS_OR_REFS: main a926385; start 39acbbd; candidates per §4
FILES_CHANGED: §11
OBSIDIAN_UPDATED: YES
GIT_BRANCH_AND_PR: plan/post30-app-decision-preparation, local commit; NOT PUSHED; PR NOT CREATED
CHECKS_AND_EVIDENCE: task note S4
BLOCKERS_AND_NEXT_ACTION: independent application-contract review (§10, not commissioned) and Owner decisions of register §7 stage A
```
