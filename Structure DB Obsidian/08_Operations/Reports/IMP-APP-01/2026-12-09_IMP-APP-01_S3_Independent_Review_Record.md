---
id: IMP-APP-01-S3-INDEPENDENT-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-09
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S3: consolidated independent review, sanitized record

PUBLIC_SAFE. This record imports, in sanitized form, the S3 consolidated independent review, and tracks its findings. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Remediation: [[2026-12-09_IMP-APP-01_S4_Report]].

The original review is retained, unmodified, in the Owner-designated private review-output location. Its location is not published here. This file is a sanitized import, not the review. It does not replace the review, and it closes nothing.

## Binding of the original

| Property | Value |
|---|---|
| Title | IMP-APP-01 — S3 consolidated independent review |
| Date | 2026-12-09, Asia/Bangkok |
| Size | 24,653 bytes |
| SHA-256 | `02c0ea2f1ef98631af6a0079c40d553487990585fcd9e9389d998bba0503c503` |
| Verified | 2026-12-09, twice in S4 (at session start and again before this record). The original was opened read-only and never edited. |

## Reviewer provenance (as stated in the review)

- **Reviewer:** a fresh, isolated Codex reviewer session with no inherited conversation. The reviewer authored or edited none of the reviewed implementation, tests, evidence or amendment, and had no prior involvement.
- **Model:** GPT-6 family. The exact serving variant and a separate session UUID were not available.
- **Coordinating parent:** GPT-6.2-sol. It had prior involvement in the Part 1 S8 planning review and no authorship of the reviewed material. It independently checked custody, contract hashes and R3/R4/R7–R9, and it consolidated the findings.
- **Classification:** D, a read-only review under DEVELOPMENT_WORKFLOW §§6.2–6.2.1.

## Bound refs (as stated in the review)

| Ref | SHA |
|---|---|
| PR #39 planning head | `c56033e4c037062b6717e4764e3aeebaef3c22f1` |
| PR #39 merge, bound `origin/main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| S3 code | `13716b948ed267b36648f5acc31b799ca396ec29` |
| S3 records | `bd2ee78bee5565cad9179e2eccc246d1dbbbac65` |
| Amendment A1 | `080706fae43e6d8e87eda3d575423e951b2eaf17` |

## Verdict (as stated in the review)

- Implementation is **BLOCKED**.
- Amendment A1 is **BLOCKED** for approval and merge.
- T46 is **BLOCKED** for allowlist acceptance.
- A1-3 can receive a separate, positive, body-only design disposition.

This verdict stands until an independent reviewer closes it. Remediation by the author does not close it.

## Finding tracker

Status values: **REMEDIATED-PENDING-REVIEW** means an author correction exists and awaits independent delta review. **AMENDMENT-DEPENDENT** means it awaits the A1 r2 review and the Owner's merge. **OPEN** means it is not addressed. **RETAINED** means it is preserved unchanged by Owner direction.

| ID | Severity | Finding (short) | S4 status |
|---|---|---|---|
| R1-a | HIGH | Runtime reload bypasses the per-binding authority transition; stale snapshot accepted; refusal hook unwired | REMEDIATED-PENDING-REVIEW |
| R1-b | HIGH | Cancellation and cleanup: undrained child work, missing last deadline check, unconfirmed ACK/CLOSED | REMEDIATED-PENDING-REVIEW |
| R1-c | HIGH | Startup G1 M1–M7 check missing; 009 adopts a pre-existing role | REMEDIATED-PENDING-REVIEW (M2 not separable; see report) |
| R2-a | HIGH | Raw ASGI dispatch instead of APIRoutes; session-end Origin and LO-02 clearing | REMEDIATED-PENDING-REVIEW |
| R2-b | HIGH | Callback AD-4 accounting, T11 before parse, T8→T9 vs T14, service-hop disconnect | REMEDIATED-PENDING-REVIEW |
| R2-c | MEDIUM | PV-14 substituted empty access token; wall-clock sampled before key refresh | REMEDIATED-PENDING-REVIEW |
| AT-08 | ruling | Uniform 401, frozen body, cookie neutrality | Owner-directed: kept; no timing-equivalence claim |
| AT-04 | ruling | 405 with exact Allow vs a body defined for 400 | 405 and Allow kept; method-rejection policy proposed in A1 r2 §6, **not implemented** (AMENDMENT-DEPENDENT) |
| A1-3 | design | Three service bodies | Owner: accept, copied exactly from `080706f` (AMENDMENT-DEPENDENT for normative status) |
| R3 | MEDIUM | A1-1 CONDITIONAL: structured E-SUB-1 assertions; final-image lock | REMEDIATED-PENDING-REVIEW; A1-1 still AMENDMENT-DEPENDENT; B-2 not satisfied |
| R3-adv | note | Authlib GHSA-2c3j-qwxw-7hg9 range includes 1.9.11 while the same advisory marks 1.9.11 patched | Recorded; D1 RETAINED |
| R4 | BLOCKER | A1-2 sampled-set fence insufficient | A1 r2 ordered-observation fence proposed (AMENDMENT-DEPENDENT); experiment non-effective |
| R5 | HIGH | T46 comparator binding, qualification, prefixes, classification | Successor candidate prepared; T46 stays BLOCKED; C-PUBLIC-H BLOCKED |
| R6 | HIGH | T01–T47 coverage; R-e/R-l/R-m/R-q; ledger independent of observed membership | REMEDIATED-PENDING-REVIEW in part; T36 genuine restart and T45/62-row T47 open |
| R7 | MEDIUM | H1 slot tied to actual thread exit; start-failure restore; stalled send; two workers | REMEDIATED-PENDING-REVIEW (B-3 CONDITIONAL) |
| R8 | — | Merge order | No change; amendment first, then the implementation checkpoint |
| R9 | LOW | Validator baselines kept distinct | Reproduced and attributed in the S4 report |

The S4 report gives the details, tests and evidence for each row.
