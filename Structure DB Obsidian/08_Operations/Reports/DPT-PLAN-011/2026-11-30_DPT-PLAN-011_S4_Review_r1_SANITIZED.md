---
id: DPT-PLAN-011-S4-REVIEW-R1-SANITIZED
project: DoomParfum By TK
type: independent_review_record
status: final
owner: human-owner
classification: SANITIZED
updated: 2026-12-01
tags: [doomparfum, planning, application, review, s4-review, sanitized]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S4 application-contract review r1 (SANITIZED record)

> [!IMPORTANT]
> **SANITIZED. This is not the original report and does not have its hash.** The original is held outside the repository as an Owner-supplied historical input. No copy is kept in any private vault for DPT-PLAN-011, and this record does not publish one: `PRIVATE_EVIDENCE_NOT_PUBLISHED`. The S6 formal pass of 2026-12-01 wrote this record under DEVELOPMENT_WORKFLOW §4.7 and §5.7, because the repository is public. Removed: local absolute paths, verbatim report text, and the reviewer's tool-environment details. Kept: provenance, integrity binding, verdicts and each finding's substance in paraphrase. Its own SHA-256 is listed in the DPT-PLAN-011 task note.

## Original identity

| Item | Value |
|---|---|
| Report | "S4 Application Contract Review — revision 1", dated 2026-11-30, Asia/Bangkok |
| Original bytes / SHA-256 | 29358 bytes; `15c039f4cac3520ee373cd4e55c7c179e78cc75ec2912fe3277f2b22311ae5d3` (UTF-8, verified against the supplied file on 2026-12-01; first verified in the pre-instruction S6 pass) |
| Reviewer | Codex, in an **existing** conversation (not a clean-room session). The available history showed no authorship of the reviewed candidates. Independence from every earlier contribution was **not** established. The reviewer itself classed it as a bounded non-author technical review |
| Reviewed checkpoint | Branch `plan/post30-app-decision-preparation`, HEAD `c62e29623e44b93c6ae126a4aa06095e89e7eea4`, base `main` `a926385dee376cb3172ce756cbe16e77dfc589ad` |
| Reviewed inputs | SUS-1 r3 `e6a4cf75…83b1`; stack ADR r2 `ed089af5…a3a1`; U03 r2 `6fbcfa74…dbe3`; register r2 `152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84`; frozen POST30-ODP-1 r1 `e828e094…d27c`; 9/9 annexes |
| G-IND | Not DPT-GATE-012 / U01 G-IND |
| Use in S5 | The S5 remediation author did **not** have this report; S5 worked from the Owner's summary and recorded the binding as NOT VERIFIED. That record stays as history |

## Verdicts (as stated)

| Candidate | Verdict |
|---|---|
| POST30-APP03-SUS-1 r3 | BLOCKED |
| POST30-STACK-ADR-1 r2 | CONDITIONAL |
| POST30-U03-CONTRACT-1 r2 | BLOCKED |

Design-review verdicts only; not Owner acceptance or implementation authorization.

## Findings (paraphrased; all static, none a reproduced exploit)

| ID | Severity | Substance | Smallest correction (reviewer's) | Frozen amendment |
|---|---|---|---|---|
| S4-01 | HIGH | A logical "published" flag set before asynchronous transport send is not an atomic enqueue; revocation could land between them; tests paused at the wrong point | Define the controlled enqueue boundary; an honest U03 authorization/reservation primitive; U06 coordinates actual bounded enqueue; do not hold the revocation lock across socket I/O | None if the frozen before-enqueue guarantee is restored |
| S4-02 | MEDIUM | A publication handle added to the closed read envelope; incomplete handle lifecycle | Keep the DTO; separate internal transport metadata; separate DB-lease cleanup from bounded record retention; ownership, expiry, single use, cleanup | Only if the envelope gains a field |
| S4-03 | HIGH | Service read-only transactions overstated as an effective privilege boundary; PUBLIC defaults remain | Separate database ACL/RLS guarantees from service-transaction guarantees; inventory PUBLIC/system privileges; split tests | No automatic global revoke; a narrowed threat model needs Owner review |
| S4-04 | HIGH | Rotation quarantine in memory does not survive restart | Restart-safe fail-closed admission; operator-controlled recovery; choose T1 or T2 | None |
| S4-05 | HIGH | A superseded authentication completion could still issue a session | Attempt/generation ownership with a final compare-and-issue; stale completion mints nothing | None |
| S4-06 | MEDIUM | Provider proof parsing, key selection and cache expiry not exact | Strict duplicate-free bounded decoding, explicit token cap, critical-header policy, unique key selection, bounded cache | None for existing limits |
| S4-07 | MEDIUM | No enforceable total deadline for the blocking back-channel client | One monotonic deadline, capped reads, bounded workers, slot held until the worker returns | None |
| S4-08 | MEDIUM | Admission-key provenance and window type ambiguous | Trusted key or one global key for the loopback pilot; rolling read windows preserved | Only if reads moved to fixed windows |
| S4-09 | MEDIUM | Audit to stdout could persist through runtime log capture | Memory-only ring or an explicit Owner retention policy | None |
| S4-10 | LOW | Function declaration counts confused with installed functions | Label as static counts; catalog inventory authoritative | None |

The reviewer also gave reassessments of earlier findings (SUS-IR-01 to -06, U03-IR-01 to -03), interpretations of N-1 to N-4 (all compatible clarifications), and a bounded advisory check of the stack. That check found no applicable advisory for the 20 Python candidates on the queried feeds, which is not proof of absence, and supported OpenTelemetry API exactly 1.45.2, Keycloak 26.8.2 and PostgreSQL 16.16. These are recorded in the S5 report and register §8.3.

## Executed versus not run (as stated)

Executed: hash bindings, freeze-annex parity, base ancestry, static migration and source inspection, bounded metadata/advisory/source checks. Not run: every application, authentication, rotation, privilege, Keycloak and browser test; dependency installation; image scanning; database access. No files changed, no Git or GitHub write.

## Where it was handled

S5 (SUS-1 r4, stack ADR r3, U03 r3); re-reviewed by the S5 delta review ([[2026-11-30_DPT-PLAN-011_S5_Delta_Review_SANITIZED]]); further corrected in S6 (SUS-1 r5, stack ADR r4, U03 r4).
