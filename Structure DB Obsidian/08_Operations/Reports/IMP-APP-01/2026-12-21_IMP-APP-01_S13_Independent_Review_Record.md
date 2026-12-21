---
id: IMP-APP-01-S13-INDEPENDENT-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: sanitized-tracker
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, w-r7, m6-px, t42, t46, independent-review, sanitized, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S13 consolidated independent runtime verification and delta review: sanitized record and finding ledger

SANITIZED, PUBLIC_SAFE. This record is a tracker and a ledger. It is **not** a review and does **not** replace one. The original is held privately and unedited.

Sanitized for publication:
- reviewer agent identifiers and session names are removed;
- private evidence locations are omitted.

The "independent status" column shows only what the S13 review itself determined. Every S14 correction is the **author's claim**; the next exact-SHA review must verify it.

## 1. Identity

| Item | Value |
|---|---|
| Review | IMP-APP-01 S13 consolidated independent runtime verification and delta review, executed 2026-12-21. Owner-commissioned and non-author. The lead is a continuing non-author reviewer from earlier review passes (a disclosed limitation: a wholly new lead session cannot be attested). It worked with three fresh isolated non-author scopes: backend and B-2; W-R7; M6-PX. No human-review status is claimed, and it is **not** the formal U01 / DPT-GATE-012 G-IND review |
| Original | held privately; 41,431 bytes, SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11` (re-verified in S14) |
| Reviewer evidence | a separate private evidence set with its own manifest: 196 entries, manifest SHA-256 `449d5536081869518730401ff794289c72e497170628d4d9f959fe89ff8a8611`. S14 rehashed all 196: 0 mismatches, 0 missing, 0 extra |
| Reviewed published SHAs | `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`; #43 `fad585680d246bfc56516bf2d0f40347397c900d` (code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`); #44 `248f51749e3b950e440c749e7efca4b63e58e8ed` (r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c`); #45 `7a39324475c6717a132c7fbd9eed23486ee55b32` (r9 `c8203ede210292036285ac433e29e1ecb2dfc6db`); #46 `cf186b4c2ab364900f311b4a32ddfebff3efbfa1` (unchanged) |
| Local successors seen | the PUB-S13 records children `1c11609`, `32bb2c7` and `6e38fb3`. All are records-only and outside the reviewed targets |
| Preflight A1–A4 | A1 Docker: PASS with scoped approvals. A2 pinned images: PASS (exact s13a images and the pinned PostgreSQL 16.16). A3 private evidence: PASS (253 of 253 S13 author files; S12 independent 185 of 185). A4: fresh isolated scopes complete; lead continuity disclosed; no formal qualification asserted |
| Runtime executed by the reviewer | on the exact s13a image IDs, with `--network none` or internal networks and disposable PostgreSQL. See §2 |

## 2. Independent runtime results (as reported by the review)

| Test | Result |
|---|---|
| Full regression | 578 tests: 574 passed, 4 skipped, 0 errors or failures |
| Image checks and parity | 13 of 13; parity 16/16 runtime and 102/102 test |
| Mutation | M0 passes; M1–M8 killed (8/8) |
| T39 phase 1 / phase 2 | PASS: 34 cases (25 asserted) / PASS: 37 cases, including 3 broker cases; 605 synthetic secret checks, 0 hits |
| Broker RED / GREEN | RED on the S12 test image (7 methods, 14 failures); GREEN on s13a (7 of 7, including the 24 matrix subcases) |
| B-2 RED / GREEN | RED on s12d (18 methods, 15 failures); GREEN on s13a (25 methods, including 2 whole-probe controls); closure 131 pins / 63 keys, 0 stale |
| H1 (B-3) on s13a | 40 records (20 cases twice), every bound met |
| W-R7 `wr7-exp7` | reproduced with the author's output hash |
| M6-PX r9 grammar / measurement / controls | 73 of 73 / PASS / 26 of 26 |
| T46 (affected modules) | pass; frozen candidate and the 22 controls unchanged |

The four skips are the same as in S10 to S13, and each was re-examined.

## 3. Verdicts

| Scope | Technical verdict | Formal status |
|---|---|---|
| IMP-APP-01 backend at `d3301de` | **ACCEPT** (technical delta) | S12-BE-01 resolved. #43 stays Draft; U03 BLOCKED |
| B-2 at `d3301de` | REJECT | S13-B2-01 (HIGH) and S13-B2-02 (MEDIUM): flaws in the exclusion proof. No application call to the vulnerable AnyIO API was found; the conditional AnyIO exclusion stays unestablished |
| B-3 on s13a | **ACCEPT** (technical evidence) | eligible for a new Owner decision bound to `d3301de` and the s13a images. The Owner accepted it in S14 (DR-S14-1) |
| OD-T42-S13 (a) | RECOMMEND | Owner approval with the clarified envelope wording. The Owner approved it in S14 (DR-S14-2) |
| W-R7 r14 | REJECT | S12-W7-01 closed; S12-W7-02 and S12-W7-03 partly resolved, with residual contradictions. #44 stays Draft; PB-1/2/3 UNSATISFIED |
| M6-PX r9 | **ACCEPT** (planning readiness) | eligible for the Owner's planning decision; the exception stays proposed until merged |
| T46 preservation | ACCEPT as review input | formal T46 and C-PUBLIC-H BLOCKED |
| PR #46 | the prior ACCEPT is preserved | unchanged; not modified in S14 |

## 4. Finding ledger

Ledger classes:
- **IR**: independently resolved at the reviewed SHA.
- **CA**: corrected by the author in S14; successor review pending.
- **OD**: settled by an Owner decision recorded in S14.
- **OPEN**: open.
- **NA**: not applicable, with the justification given.

S14 correcting SHAs are local and unpushed (`LOCAL_ONLY`) until a separately authorized publication (PUB-S14).

| ID | Sev. | Reviewed SHA | Reference (short) | Defect (short form) | Correcting SHA (S14) | Regression evidence (author, S14) | Class |
|---|---|---|---|---|---|---|---|
| S12-BE-01 | MEDIUM | `d3301de` | `broker.py` connection ownership and quarantine | (S12) second cancellation lost the late connection | none (not reopened) | the broker modules pass in the S14 full regression | **IR** (review §5) |
| S13-B2-01 | HIGH | `d3301de` | `b2_closure_probe.py` binding accumulation and receiver resolution | chained multi-target assignment, a walrus receiver, a constant import-call receiver and `getattr` on it produced no reference and passed the caller gate | `821ff41` | S14 report §5: RED (all four reviewer shapes fail on `d3301de`), GREEN, closure on both images, whole-probe controls, full regression | **CA** |
| S13-B2-02 | MEDIUM | `d3301de` | `shutil_copystat_lookup_constant` gate | rebinding the `lookup` parameter before the pinned `getattr` lines kept both pinned line hashes and passed the gate | `821ff41` | S14 report §5: 5 of 7 rebinding variants pass the S13 gate (RED) and all 7 fail the S14 gate; the real `shutil` decorator mutation fails both gates | **CA** |
| B-3 H1 on s13a | — | `d3301de` (s13a) | H1 measurements | no defect; independent exact-image run complete | none | — | **IR**, and **OD**: Owner acceptance at the s13a binding (DR-S14-1) |
| OD-T42-S13 | — | `d3301de` | `t39_crosswalk.py` NOT_DRIVEN timing rows; T42 manual-clock fixture; `bc_refresh_waiters` | an Owner decision on the evidence combination, with clarified envelope wording | none | — | **OD**: option (a) approved (DR-S14-2) |
| S12-W7-01 | HIGH | `2adcda7` | W-R7 §6.17 (a) (4) | (S12) per-reference completeness | none (not reopened) | — | **IR** (resolved, design) |
| S12-W7-02 (residual) | HIGH | `2adcda7` | W-R7 §6.17 (b), §11 | bypass vocabulary; (F2) against PR-1a; IL-8's survivor; guards asserted after an aborted GT (IL-42 / NC-W7-24, IL-6 (F1)) | W-R7 r15 `27e144b` | design only; traceability counts (W-R7 r15 report) | **CA** |
| S12-W7-03 (residual) | HIGH | `2adcda7` | W-R7 §6.18 (c), §12.2 (5), R-s (8) | counting restarted inside the same epoch after a foreign E change; R-s (8) "not detected" too broad | W-R7 r15 `27e144b` | design only | **CA** |
| S12-M6-01 | HIGH | `c8203ed` | M6-PX grammar | (S12) | none (not reopened) | — | **IR** (resolved); r9 ACCEPT |
| T46 / OD-T46-S11(a) | — | `d3301de` | frozen candidate | — | none | the T46 modules pass in the S14 full regression | **NA**: preserved as review input; formal T46 BLOCKED |
| PR #46 | — | `cf186b4` | records | — | none; not modified | — | **IR** (prior ACCEPT preserved) |

## 5. Next steps named by the review (shortest valid sequence)

1. Owner decisions on OD-T42-S13 (a) and on B-3 at the s13a binding. Both were taken in S14.
2. #45 r9: ready for the Owner's ordinary planning review and merge at its exact published head. After the merge: test-only T11/T46 integration and condition 5 in the same run.
3. #44: fix only the S12-W7-02/03 residual clauses and mappings (done in r15). Then a focused successor review, and the PB prerequisites as separately authorized work.
4. #43: resolve S13-B2-01/02 (done in S14). Then an independent exact successor source, closure and negative-control review. Re-verify B-3 / H1 when the code or image binding changes.
5. #46: may proceed to the Owner's ordinary merge at `cf186b4`.

## 6. Gates (unchanged by this record)

- U03 acceptance BLOCKED.
- B-2 not formally accepted.
- B-3 accepted at the s12d and s13a bindings only (DR-S13-1, DR-S14-1).
- W-R7 BLOCKED; PB-1..3 unsatisfied.
- T45 and the amended T47 amendment-dependent.
- T46 and C-PUBLIC-H BLOCKED.
- Raw M6 CONTRACT-OPEN.
- Keycloak not commissioned.
- U05, U06 and U07 not authorized.
