---
id: DPT-PLAN-011-S9-FOCUSED-REVIEW-SANITIZED
project: DoomParfum By TK
type: independent_review_record
status: final
owner: human-owner
classification: SANITIZED
updated: 2026-12-04
tags: [doomparfum, planning, application, review, s9-focused-review, sanitized]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S9 focused review of `1988e17` (SANITIZED record)

> [!IMPORTANT]
> **SANITIZED. This is not the original report and does not have its hash.** The original is a read-only reviewer report delivered outside the repository (DEVELOPMENT_WORKFLOW §6.2.1). This record omits its local machine paths, its working-path line, the location of the original and the reviewer's session-transcript metadata beyond the facts below; every finding, verdict and limitation is kept. `PRIVATE_EVIDENCE_NOT_PUBLISHED`. Private retention: **PRIVATE_RETENTION_NOT_VERIFIED** (no copy was made by the recording session; custody and backup PENDING with the Owner).

## Original identity

| Item | Value |
|---|---|
| Report | "DPT-PLAN-011 — S9 focused review of `1988e17` (read-only)", 2026-12-04 (Asia/Bangkok) |
| Original bytes / SHA-256 | 18619 bytes, LF, one terminal LF; `d939102bb4f0c37f116ce92ddc030087a7f34dbec76dc5363c70be7b93f1cc67`. **VERIFIED** 2026-12-04 by the S10 recording session at the input location the Owner's instruction named |
| Reviewer | Claude Code session `441c2107-3a7a-4117-a162-8ee7509942cc`, model `claude-opus-5-5`. Started by `/clear` in the client where the review prompt had first been submitted to the S9 author session `1735d64a`; **not** a resumed author session; **not** an author of any reviewed candidate, register revision or report. The project's Claude Code auto-memory was inherited and the authors' memory notes were consulted; same model family as every authoring session |
| Classification | **NON-AUTHOR / NON-ISOLATED REVIEW.** Meets the S9 report §8 requirement "a non-author"; does not meet the stated preferences for a fresh isolated reviewer and a different model family. Not fully isolated, not fully independent; **not** DPT-GATE-012 / U01 G-IND; no independent acceptance claimed |
| Reviewed checkpoint | Branch `plan/post30-app-decision-preparation`, HEAD `1988e17b5f3a0509e66c9970620b19cabd8033d6` (parent `aecc07a`), base `a926385` |
| Reviewed inputs | U03 r7 `af867de6…b076` (186912 B); SUS-1 r8 `e6f613a1…8b62` (189043 B); register r8 `52b161e9…3dbc` (86457 B); stack ADR r4 `4ba92094…e380` (59340 B); POST30-ODP-1 r1 `e828e094…d27c` and 9 annexes; the S9 report; the S8 focused review (10361 B, `5da9117c…3bb`, VERIFIED by the reviewer) |
| Recording | Imported by DPT-PLAN-011 S10, which the same session performed under a separate Owner instruction; the original is not modified |

## Verdicts (as stated)

| Item | Verdict |
|---|---|
| U03 r7 | **READY FOR DESIGN ACCEPTANCE** on content; no material finding |
| SUS-1 r8 | **READY FOR DESIGN ACCEPTANCE** on content; no material finding |
| Stack ADR r4 | ACCEPT-DESIGN as recorded (A-2); unchanged; not re-reviewed |
| A-1 and A-4 readiness | CONDITIONAL on the reviewer provenance and on findings F-2 and F-3 |
| APP-03 | CONDITIONAL: separate, after A-4; finding F-1 |
| Scope A | CONDITIONAL (Draft only; not ready to merge while A-1, A-4 and APP-03 are open) |
| Scope B | CONDITIONAL (publication authority and an authorized identity only) |

Material contract contradictions: **none**. The content verdicts are separate from the provenance limitation.

## Evidence checked by the reviewer (static only)

HEAD, base ancestry, Scope B and Scope C refs; neither delivery branch on the remote; open PRs: only #8; PR #31 MERGED 2026-11-17; PR #38 MERGED 2026-11-28T11:48:57Z at `a926385`. The four candidate bindings MATCH. The frozen packet and 9 annexes are 10/10 on Git LF bytes at HEAD and at `a926385` (the CRLF working copies match after LF normalization). 18/18 earlier candidate revisions are byte-identical `aecc07a` → HEAD. The S9 change set is 14 paths. The S9 added lines contain no local path, e-mail, key or token pattern. The Part 1 final review was not re-verified.

## Answers to S9 Q1–Q8 (as stated)

| Q | Result |
|---|---|
| Q1 / G1 | **RESOLVED.** T-4 covers lease state and enqueue only; PH-10 is the single record rule; the `cancel` and `revoke` rows, O-PUB P3, P-15, U03-T33, T47 and APP03-T56 give one outcome; SUS-1 §11 rules 2 and 4, LO-02 and LO-03 unchanged and consistent |
| Q2 / G2 | **RESOLVED.** W-R7: one anchor, one strict predicate, two counted checks; every listed clause refers to it; the replaced phrases survive only as marked quotations; the frozen principal plan has no `authentication_timeout` clause |
| Q3 / G3a | **RESOLVED.** Rule (f) is mutually exclusive and exhaustive (no non-current `PENDING` record can exist); consistent with AD-4; A-18 to A-20 and APP03-T78 aligned |
| Q4 / G3c | **RESOLVED.** A provider denial is always T4, never T3; cookie neutrality, terminal ownership and tombstone immutability intact |
| Q5 / refused starts | **Existing reading; compatible with the frozen requirements; no policy decision needed.** Frozen principal plan: "Login/session-end require exact same-origin/CSRF contract; cookie presence is not proof" (a refusal that ended the session would turn a refused cross-site start into a cross-site logout) and rotation "on successful authentication and explicit reauthentication". Consequence: a refused start, including an account-switch start, leaves the current session signed in |
| Q6 / A-2, A-3 | **CORRECT.** Restated within register r7 §17.3, not repeated or widened |
| Q7 / regression | **NONE.** After normalizing reference renames, every changed line is marked *(r7)* / *(r8)* or is identity text, a template, a new disposition table or a change map; G4, the bootstrap boundary, PH-1 to PH-12 (PH-10 marked), AT-16 to AT-19, §11 rules 2 and 4, LO-02 and LO-03 unchanged |
| Q8 / validator | **VERIFIED.** 62 diagnostics at `1988e17` and 62 at `aecc07a`, set-identical; S9 introduced 0; the erratum is accurate |

## Findings (as stated; all LOW, all in register r8 §18.5 proposed texts)

| ID | Controlling requirement | Conflict | Smallest correction |
|---|---|---|---|
| F-1 | SUS-1 r8 §16 item 3, "Confirmation of the N-1 to N-6 dispositions (§20)", and the register's staged list | The APP-03 text covered only the residuals; A-4 covered only N-5 and N-6 | Add N-1 to N-4 dispositions to APP-03; state SUS-1 §16 items 4 and 5 as open |
| F-2 | U03 r7 clauses cite SUS-1 r8; the recommended order "A-1 and A-4 → APP-03" | A-1 accepted "the whole contract" with no condition on A-4 | Decide A-1 and A-4 together, or make SUS-dependent clauses conditional on A-4 at the exact hash |
| F-3 | The SUS-1 r8 change map (AT-05, AT-06, AT-08, AT-11, AT-14, AT-20 amended) | A-4 named only AT-20, AT-06 and PV-27, and its basis lacked a reviewer and independence statement | Add AT-05, AT-08, AT-11 and AT-14 as amended in revision 8, and the reviewer statement |

Disposition: resolved in the decision wording of register revision 9 §19.4 (S10); no contract change.

## Non-blocking notes and implementation-time verification (as stated)

- **N-a.** The S9 report's working-tree frozen-hash claim holds on Git LF bytes; the raw working copies are CRLF.
- **N-b.** AT-11 / T0 list (d) among refusals "decided before any state change"; correct because the accepted-start step is atomic.
- **N-c.** AD-4's "(including parameter failures before record lookup)" reads as an ordering statement; outcomes are identical to rule (f).
- **N-d.** AT-14 (r8) "otherwise T9, T10 or T14" omits T11; rule (f) step 1 governs.
- **IV-1.** W-R7's PostgreSQL premise: the post-authentication startup phase and a reload of `authentication_timeout` during an in-flight authentication are not bounded by the timeout; not verified against PostgreSQL source; for U03-T45 on PostgreSQL ≥ 16.16.
- **IV-2.** Exact Keycloak behaviour of each AT-14 callback shape stays NOT VERIFIED at runtime.

None of N-a to N-d is a material finding.

## Recommendations and Owner actions (as stated at the time; superseded for current use by register revision 9 §19)

A-1 and A-4 ACCEPT-DESIGN in one reply with F-2 and F-3 applied; APP-03 ACCEPT-DESIGN `SEPARATE-UI-SERVER` with SUS-1 r8 only if the Owner accepts the UI-server confidentiality-boundary, C5 and LO-07 residuals and confirms N-1 to N-6, stating that UP-G1 and U06 remain unmet requirements. Residual obligations as listed in register revision 9 §19.10. Owner actions: decide on reliance on this review or commission a clean isolated reviewer; authorize the import; apply F-1 to F-3; decide A-1 and A-4, then APP-03; give separate publication instructions for Scopes A and B.

## Not performed by the reviewer

No runtime, database or security acceptance test; no repository, vault or memory write; no push, PR or merge. The validator ran through a write-blocking wrapper and once in a throw-away clone outside the repository.
