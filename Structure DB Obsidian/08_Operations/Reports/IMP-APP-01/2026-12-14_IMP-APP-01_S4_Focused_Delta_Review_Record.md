---
id: IMP-APP-01-S4-FOCUSED-DELTA-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S4: focused independent delta review, sanitized record

PUBLIC_SAFE. This record imports the S4 focused independent delta review in sanitized form and tracks its findings.
- Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].
- Previous record: [[2026-12-09_IMP-APP-01_S3_Independent_Review_Record]].
- Remediation: [[2026-12-14_IMP-APP-01_S5_Report]].

The original review is retained, unmodified, in the Owner-designated private review-output location, which is not published here. This file is a sanitized import, not the review. It does not replace the review, and it closes nothing.

## Binding of the original

| Property | Value |
|---|---|
| Title | IMP-APP-01 S4 focused independent delta review |
| Date | 2026-12-14 |
| Size | 24,397 bytes |
| SHA-256 | `f271df2dc85faaf61c34497682cefcca01396483ad9e24ddbfdc58da988c130a` |
| Verified | 2026-12-14, in S5: at session start and again before this record. The original was opened read-only and never edited. |

## Reviewer provenance (as stated in the review)

- **Reviewer:** Codex, continuing the original S3 independent review session. It coordinated the S3 review and independently reviewed the S4 delta.
- **Authorship:** it authored none of the S4 implementation, amendment or author evidence. No delegate took part.
- **Independence:** the review states that independence is satisfied **for this review**. U01 G-IND is a separate gate and stays open.
- **Basis:** a static review. The runtime and PostgreSQL experiment results it cites are retained **author** evidence, whose files and bindings the reviewer checked.

## Bound refs (as stated in the review)

| Ref | SHA |
|---|---|
| GitHub `main`, approved planning PR #39 merge | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| S3 code / S3 records | `13716b948ed267b36648f5acc31b799ca396ec29` / `bd2ee78bee5565cad9179e2eccc246d1dbbbac65` |
| S4 code / S4 implementation records | `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` / `43357d48b01723fdcb69173aaf546668fa65bc6b` |
| A1 / A1 r2 | `080706fae43e6d8e87eda3d575423e951b2eaf17` / `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` |

## Verdict (as stated in the review)

- A1 r2 publication as an acceptance candidate is **BLOCKED**, and Owner merge readiness is **BLOCKED**. A1-2 does not establish that all earlier-credential authentications are accounted for before R8.
- Implementation publication as acceptance-ready is **BLOCKED**, and U03 acceptance is **BLOCKED**.
- T46 is **BLOCKED**, with no reviewed allowlist recommendation. C-PUBLIC-H stays **BLOCKED**.

This verdict stands until an independent reviewer closes it. Author remediation does not close it.

## Finding tracker

Status values:
- **REMEDIATED-PENDING-REVIEW:** an author correction exists and awaits independent delta review.
- **AMENDMENT-DEPENDENT:** it awaits an effective amendment.
- **OPEN:** not addressed.
- **RETAINED:** preserved by Owner direction.
- **CLOSED (by review):** closed by the reviewer, not by the author.

No BLOCKED item is reclassified as closed here.

| ID | Severity | Finding (short) | Review status | S5 status |
|---|---|---|---|---|
| R1-a / stale refusal | HIGH | A snapshot superseded during the awaited checks yields a refusal whose hook stops the **current** binding | OPEN | REMEDIATED-PENDING-REVIEW |
| R1-b | — | Cancellation, late results, observed close | CLOSED (by review) | — |
| R1-c / T11 M2 | MEDIUM | Database ownership by L or G has no separate negative; full T11 G1 prefixes open | OPEN | REMEDIATED-PENDING-REVIEW (DB-local prefix limitation stated) |
| R2 / callback teardown | MEDIUM | Cancelling the endpoint during the outer wait can leave the exchange child running | OPEN | REMEDIATED-PENDING-REVIEW |
| R2 / AT-04 annex | procedure | Owner choice and versioned annex needed | OPEN | Owner chose 405 JSON; annex AT-04-M1 r3 in A1 r3 (AMENDMENT-DEPENDENT); not implemented beyond existing behaviour |
| R3 | — | E-SUB-1 evidence | CLOSED for evidence (by review); AMENDMENT-DEPENDENT for conformance | Owner: ACCEPT A1-1 at r2 wording; S5 image pair re-verified |
| R3-adv | note | Authlib advisory metadata inconsistent | Retain a qualified record | RETAINED (Owner) |
| R4 / A1-2 | HIGH, blocker | No enforceable old-verifier cutoff; completion, identity, authority and continuity gaps | OPEN | A1 r3 W-R7 r3 proposed (AMENDMENT-DEPENDENT); A1 r2 counterexample reproduced; experiment non-effective |
| R5 / T46 | — | Image-label trust, prefix scope, effective-privilege allowlist disposition | OPEN | Independent expected surface and launcher evidence added; T46 BLOCKED; C-PUBLIC-H BLOCKED |
| R6 | — | T08, T11, T15, T36, T39, T45–T47 limitations | OPEN, AMENDMENT-DEPENDENT | T08, T11, T15, T36, T39: REMEDIATED-PENDING-REVIEW; T45, T47: AMENDMENT-DEPENDENT |
| R7 / H1 | — | Worker lifetime, stalled send, strict cutoff | CLOSED for the H1 finding (by review); B-3 CONDITIONAL | Repeated on the S5 pair |
| R8 | — | Docs-only routing; frozen bytes | AMENDMENT-DEPENDENT | Unchanged |
| R9 | — | Validator baselines 41 / 35 | CLOSED for delta reconciliation (by review) | Reconciled again in S5 |
| A1-1 | disposition | E-SUB-1 narrow proposal | Recommend technical acceptance | Owner: ACCEPT (r2 wording) |
| A1-3 | disposition | Three bodies | Ready as written, effective only when merged | Owner: ACCEPT (byte-identical in A1 r3) |
| AT-08 | ruling | Uniform 401 | Retain | RETAINED (Owner) |
| B-1 / B-2 / B-3 | gates | — | BLOCKED / CONDITIONAL unsatisfied / CONDITIONAL | Unchanged |

The S5 report gives the details, tests and evidence for each row.
