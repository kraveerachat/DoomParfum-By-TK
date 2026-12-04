---
id: DPT-PLAN-011-S5-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-11-30
tags: [doomparfum, planning, application, s4-review, remediation, p30-u03, report]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S5 execution report: bounded remediation of the S4 application-contract review

PUBLIC_SAFE full report; no private copy. Session: Claude Code `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`, `claude-opus-5-5`, 2026-11-30 (Asia/Bangkok). Owner instruction: "DPT-PLAN-011 S5: Bounded S4 Review Remediation". Documentation remediation only. The same session authored the S4 candidates, so this remediation is **author work**, not review.

## TOOL DECISION

```text
TASK: Remediate S4-01..S4-10 in SUS-1 r4, STACK-ADR-1 r3, U03 r3, register r3
WORKING_PATH: <repo>/.local/worktrees/post30-app-decision-preparation
REQUESTED_TOOL: NONE
SELECTED_TOOLS: git (local); sha256; Python static assembly and checks (scratch scripts outside the repository); Claude Code Read/Write/Edit
TOOL_STATUS: AVAILABLE
EXECUTION_MODE: EXISTING
GIT_WRITE: YES (one local commit)
OBSIDIAN_WRITE: YES (DPT-PLAN-011 records only)
PRODUCTION_MUTATION: NO
```

## 1. Intake and verified state

Class A continuation of DPT-PLAN-011 on `plan/post30-app-decision-preparation`. Verified: HEAD `c62e29623e44b93c6ae126a4aa06095e89e7eea4` (clean); `origin/main` `a926385dee376cb3172ce756cbe16e77dfc589ad`; branch not on the remote; security branch at `a19257a` (not touched). Candidate bindings on Git LF bytes: SUS-1 r3 `e6a4cf75…83b1`, stack ADR r2 `ed089af5…a3a1`, U03 r2 `6fbcfa74…dbe3`, register r2 `152a6024…0a84`: 4/4 MATCH. POST30-ODP-1 r1 and its 9 normative annexes: 10/10 MATCH.

## 2. S4 review intake (sanitized record; not the original)

- **Report availability:** the review report was **not** supplied with the instruction, and a read-only search of the repository checkouts found no file whose normalized SHA-256 equals the Owner-supplied `15c039f4cac3520ee373cd4e55c7c179e78cc75ec2912fe3277f2b22311ae5d3` (29358 bytes). The integrity binding is therefore **NOT VERIFIED**, and the reviewer's original wording is not reproduced. The S5 instruction's explicit requirements for S4-01 to S4-10 defined the corrections.
- **Provenance (as stated by the Owner):** Codex, 2026-11-30; a bounded non-author technical review in an existing conversation, not a fresh clean-room session; independence from every earlier contribution not established; not DPT-GATE-012 / U01 G-IND.
- **Verdicts and findings (as stated):** SUS-1 r3 BLOCKED; stack ADR r2 CONDITIONAL; U03 r2 BLOCKED; 4 HIGH, 5 MEDIUM, 1 LOW; all static. None downgraded or closed here. Register revision 3 §8.3 holds the same intake record.

## 3. Revised candidates (PROPOSED, not accepted)

| ID | Revision | File (`06_Engineering/`) | SHA-256 (LF) | Bytes |
|---|---|---|---|---|
| POST30-APP03-SUS-1 | 4 | `Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r4.md` | `5bc49ea9172bc02a87a6ab3af492ec83a5a15743b385c20de2f534523f7d97d0` | 126422 |
| POST30-STACK-ADR-1 | 3 | `Post_PR30_Backend_Stack_ADR_r3.md` | `8b9ea19ec6e4415781edcb41e53f66c3124014b5dabd9a832a7d0d9eda2d70d3` | 49813 |
| POST30-U03-CONTRACT-1 | 3 | `Post_PR30_U03_Application_Principal_Contract_r3.md` | `abd969ae3460589acffa19d7f114b1e34e8ffd86fb5a776bf0e6bc18996aafb8` | 87590 |
| Owner decision register | 3 | `Post_PR30_Owner_Decision_Register.md` | `0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc` | 28751 |

Each successor was assembled from its predecessor by section- and row-level replacement with exact-match assertions; unchanged sections are byte-identical (SUS-1 r4: §1, §2, §4 outside §4A/§4B, §5 to §10B, §12, §14, §17; U03 r3: §2, §3, §6 table, §7.2 to §7.4, §8, §10; ADR r3: §3, §3A, §4 to §4.4, §4.9, §4.10, §5, §6, §7 to §7.4, §7.6). Prior revisions are unchanged.

## 4. S4-01 to S4-10 disposition matrix

No finding is closed by its author. Severity as stated by the Owner's S5 instruction.

| Finding | Severity | Original finding (as stated in the S5 instruction) | Corrected clauses | Required future tests | Frozen amendment required? | Remaining blocker | Owning unit | Status |
|---|---|---|---|---|---|---|---|---|
| S4-01 actual publication boundary | HIGH | A memory flag called `PUBLISHED` after an authorization check is not publication; pre-publication window; lock vs transport I/O | SUS-1 r4 §11 (PB-1 to PB-7, emission rule, revocation barrier, UP-01 to UP-05, C4 withdrawn); U03 r3 §5B (authorization/reservation primitive, synthetic enqueue) | APP03-T28, T29, T37, T38, T39, T51 to T55, T57; U03-T25, T30 to T32 | No, if N-5 is confirmed; if "immediately" is read as forbidding bounded completion of committed emission, yes | U06 actual-enqueue demonstration; UP-G1 | U03 (primitive); U06; U07 | ADDRESSED IN PROPOSED TEXT (U03 part); **BLOCKED** (U06, U07 parts: not demonstrated) |
| S4-02 publication handle | MEDIUM | Handle must not alter the frozen envelope; separate lease cleanup from record retention; full record lifecycle | SUS-1 r4 UP-01, UP-02; U03 r3 §5C PH-1 to PH-9 | APP03-T56; U03-T33 | No (N-6: new implementation binding) | U06 transport binding; U07 consumption | U03; U06; U07 | ADDRESSED IN PROPOSED TEXT |
| S4-03 effective PostgreSQL privileges | HIGH | ACL/RLS vs read-only behaviour vs raw-credential residuals conflated; incomplete inventory; "no writes" overclaim | U03 r3 §7.6 (G1 M1 to M13, G2, G3 R-1 to R-9, threat boundary, conflict) | U03-T11, T12 (rewritten), T34, T35 | **Yes for live use** unless R-2/R-3 are removed: C-PUBLIC-H | **Least-privilege conflict R-2 (`TEMPORARY`) and R-3 (large-object writes)** | U03; separate migration amendment | **BLOCKED** for live provisioning; ADDRESSED IN PROPOSED TEXT for disposable scope |
| S4-04 restart-safe rotation | HIGH | In-memory `ROTATING` lost on restart; activation inferred from secrets | U03 r3 §5A (activation model, T2, restart table) | U03-T08 (amended), T36, T37 | No | None in the contract; operator procedure not executed | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-05 concurrent authentication completion | HIGH | Consumption before async exchange does not make the attempt current at issuance | SUS-1 r4 AT-05, AT-06, AT-09, AT-11, AT-12, AT-16 to AT-19 | APP03-T58 to T64; U03-T40 | No | Runtime NOT VERIFIED | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-06 strict provider-proof parsing | MEDIUM | Strict, duplicate-free, bounded parsing at every provider boundary; 4096-byte proof; JWKS rules | SUS-1 r4 PV-16, PV-19 to PV-26 | APP03-T65, T66; U03-T41 | No | Keycloak header set NOT VERIFIED | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-07 H1 deadline and resources | MEDIUM | Socket timeouts are not a total deadline; abandoned threads are not cancelled | Stack ADR r3 §4.6 (H1-1 to H1-7); U03 r3 §6B (BC-1 to BC-8); SUS-1 r4 §13, PV-25 | APP03-T67; U03-T42 | No | H1 demonstration (else H1a evaluation) | U03 | ADDRESSED IN PROPOSED TEXT; H1 conditional |
| S4-08 admission and rate limits | MEDIUM | Fixed windows contradict the frozen rolling read limit; forwarded-address keys | U03 r3 §6A (AD-1 to AD-10), §14 E1, E2; SUS-1 r4 AT-09 | U03-T38 | No | None | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-09 audit custody | MEDIUM | Audit to stdout becomes a persistent log | U03 r3 §5D (AU-1 to AU-5, DG-1 to DG-4), §14 E6 | U03-T16 (amended), T39 | No | None | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-10 static inventory precision | LOW | Function counts conflated; register candidate references | U03 r3 §7.1, §7.6 M6, M7; register r3 §10 | U03-T43 | No | None | U03; register | ADDRESSED IN PROPOSED TEXT |

## 5. Genuinely unresolved normative conflicts

1. **Raw-credential least privilege (S4-03).** The frozen principal plan requires "No … broad CREATE/TEMP privileges … or arbitrary function execution" for the per-subject LOGIN. `TEMPORARY` and large-object writes come from `PUBLIC` and cannot be removed for one role without changing `PUBLIC`, which the Owner directed not to do now. **Live provisioning is BLOCKED** until a separately reviewed `PUBLIC`-hardening migration amendment or an annex-procedure decision (C-PUBLIC-H). Disposable implementation is not blocked.
2. **N-5, revocation barrier.** Compatible as a new implementation binding if the frozen "immediately at the trusted authority" allows bounded completion of already-committed emission while everything uncommitted is invalidated at once; otherwise a material amendment. Needs Owner confirmation (A-4).
3. **N-6, publication handle as internal metadata.** Compatible as a new implementation binding; a material amendment only if every service → UI datum must live inside the envelope (A-4).
4. Runtime evidence gaps (not conflicts): U06 actual enqueue through Uvicorn; UP-G1 in Next.js; Keycloak runtime behaviour; H1 deadline enforcement.

Revision 3's offer of a C4 pre-publication window is withdrawn; no weaker publication or privilege requirement is proposed for acceptance.

## 6. U03-owned versus deferred boundaries

| U03 owns (disposable scope) | U06 (deferred) | U07 (deferred) |
|---|---|---|
| Authentication transaction, lineage and compare-and-issue; proof validation and strict provider parsing; back-channel deadline and worker budget (H1 or, if BLOCKED, H1a after evaluation); session authority; authorization and reservation primitive with **synthetic** enqueue; `REVOKING` and the barrier; publication records and confirmation; admission and rolling limits; audit ring and diagnostics; activation model and rotation lifecycle (operator steps not executed); role boundary migration 009; effective-privilege measurement | Actual PB-4/PB-5 handoff through the ASGI server (BLOCKED / NOT DEMONSTRATED); rights and selection epochs and expiry; backpressure; the 100 ms bound in the real path; handle transport binding; cursors; read response caps | UP-01 to UP-05 in pages; UP-G1 spike; Δ_UI measurement; LR-08-B; APP-03 disposition; UI and editorial approvals; CSP `form-action` |

U03 can be accepted and implemented disposably without U06 or U07 being implemented. Live provisioning needs stage C.

## 7. Remaining Owner decisions (deduplicated; register revision 3 §9)

- **A — U03 exact design acceptance:** A-1 U03 r3; A-2 stack ADR r3; A-3 KC-D1 (with the critical-advisory clause), KC-D3, KC-D4; A-4 confirmation of N-5 and N-6.
- **B — disposable U03 implementation:** B-1 implementation authorization; B-2 re-verification and lock; B-3 H1 demonstration (H1a decision only if BLOCKED).
- **C — live provisioning and PostgreSQL maintenance:** C-PG (≥ 16.16), C-REVAL (with `pg_hba`), **C-PUBLIC-H (blocker)**, D-KC-C, D-TLS, C-PROV.
- **D — deferred:** U05, U06, U07 items, including the APP-03 disposition for SUS-1 r4.

## 8. Fresh non-author delta-review handoff (prepared, NOT commissioned)

```text
Delta review — DoomParfum By TK, DPT-PLAN-011 S5 remediation of the S4 review (read-only)

Reviewer: a fresh session that authored none of SUS-1 r1–r4, STACK-ADR-1 r1–r3, U03 r1–r3 and did not
perform the S4 review; preferably a different model family; a clean session. Do not modify the
repository; deliver a separate report with its own SHA-256. Not DPT-GATE-012 / U01 G-IND.

Repository kraveerachat/DoomParfum-By-TK, branch plan/post30-app-decision-preparation, at the S5
checkpoint named in the task note (parent c62e29623e44b93c6ae126a4aa06095e89e7eea4; base main
a926385dee376cb3172ce756cbe16e77dfc589ad). Verify on Git LF bytes:
  SUS-1 r4      5bc49ea9172bc02a87a6ab3af492ec83a5a15743b385c20de2f534523f7d97d0
  STACK-ADR r3  8b9ea19ec6e4415781edcb41e53f66c3124014b5dabd9a832a7d0d9eda2d70d3
  U03 r3        abd969ae3460589acffa19d7f114b1e34e8ffd86fb5a776bf0e6bc18996aafb8
  Register r3   0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc
  Predecessors: SUS-1 r3 e6a4cf75…83b1, ADR r2 ed089af5…a3a1, U03 r2 6fbcfa74…dbe3 (diff against them)
Controlling frozen inputs: POST30-ODP-1 r1 e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c
and 9 annexes (Post_PR30_Packet_Freeze.json); in particular the principal plan (session policy, request
sequence steps 7–8, pool/cancellation/logout, least-privilege paragraph) and the first-slice ADR
(Post30ReadEnvelope.v1, Post30SafeError.v1, "Revocation / delivery" row, unavailable rule).

For each finding, decide RESOLVED / PARTIALLY RESOLVED / NOT RESOLVED / NEW ISSUE, with clause citations:
 S4-01 SUS-1 r4 §11 (PB-1..PB-7, emission rule, barrier, UP-01..UP-05, cases C1..C5) and U03 r3 §5B:
       is every revocation ordered before or after the actual handoff; is any lock held across I/O;
       are U06/UP-G1 correctly BLOCKED rather than assumed; is N-5 a compatible binding or an amendment?
 S4-02 UP-01/UP-02 and U03 r3 §5C PH-1..PH-9: envelope unchanged; lifecycle, capacity, replay,
       wrong-session, post-lease-cleanup confirmation; is N-6 compatible?
 S4-03 U03 r3 §7.6: completeness of G1 (PUBLIC, defaults, cross-database CONNECT, TEMPORARY, large
       objects, types/languages, functions, ownership, default ACLs, SECURITY DEFINER, catalogs, role
       settings); correctness of the G3 residual list R-1..R-9; test split U03-T11/T12/T34/T35; is the
       reported conflict (C-PUBLIC-H) stated correctly?
 S4-04 U03 r3 §5A activation model and restart table; U03-T36/T37.
 S4-05 SUS-1 r4 AT-05, AT-06, AT-09, AT-11, AT-12, AT-16..AT-19; APP03-T58..T64.
 S4-06 SUS-1 r4 PV-16, PV-19..PV-26; APP03-T65/T66.
 S4-07 ADR r3 §4.6 H1-1..H1-7; U03 r3 §6B BC-1..BC-8; APP03-T67, U03-T42; is H1 honestly conditional?
 S4-08 U03 r3 §6A AD-1..AD-10, §14 E1/E2; U03-T38 (rolling vs fixed windows).
 S4-09 U03 r3 §5D AU-1..AU-5, DG-1..DG-4; U03-T39.
 S4-10 U03 r3 §7.1 counts (37 statements, 35 distinct signatures, 30/29 definer); register r3 §10.
Also: cross-document consistency with register r3 §9 (stages A–D, no duplicated or missing decision),
prior-revision preservation, and any new issue introduced by the remediation.
Residual risks to weigh: the barrier's bounded delay of revocation commit; the single global admission
key (availability); Python thread containment without hard interruption; raw-credential residuals.
Report per finding: ID, severity, clause, problem, required correction, frozen-amendment need,
verification status. State what you could not verify. Acceptance remains an Owner decision.
```

## 9. Files changed (S5)

New: `06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r4.md`, `06_Engineering/Post_PR30_Backend_Stack_ADR_r3.md`, `06_Engineering/Post_PR30_U03_Application_Principal_Contract_r3.md`, this report, `08_Operations/Summaries/DPT-PLAN-011/2026-11-30_DPT-PLAN-011_S5_Summary.md`. Modified: `06_Engineering/Post_PR30_Owner_Decision_Register.md` (register revision 3, additive), the DPT-PLAN-011 task note, `08_Operations/Decision_Log.md`, `Change_Log.md`, `Agent_Run_Log.md`, `Tool_Usage_Log.md`.

## 10. Checks, Git and TOOL EXECUTION REPORT

Checks are recorded in the task note S5 section. One local commit; its SHA is recorded by the next session. `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

```text
USED: git (rev-parse, status, show, diff, ls-remote, add, commit — local); sha256; Python static assembly and checks; Claude Code Read/Write/Edit
REQUESTED_BUT_NOT_USED: NONE
INSTALLED_OR_CHANGED: NONE
VERSIONS_OR_REFS: start c62e296; main a926385; candidates per §3
FILES_CHANGED: §9
OBSIDIAN_UPDATED: YES
GIT_BRANCH_AND_PR: plan/post30-app-decision-preparation, local commit; NOT PUSHED; PR NOT CREATED
CHECKS_AND_EVIDENCE: task note S5
BLOCKERS_AND_NEXT_ACTION: fresh non-author delta review (§8, not commissioned); Owner stage-A decisions; C-PUBLIC-H before any live provisioning
```
