---
id: IMP-APP-01-S12-INDEPENDENT-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: sanitized-tracker
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, w-r7, m6-px, t46, independent-review, sanitized, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S12 consolidated independent runtime verification and delta review: sanitized record and finding ledger

SANITIZED, PUBLIC_SAFE. This record is a tracker and a ledger. It is **not** a review and does **not** replace one. The original is held privately and unedited.

Sanitized for publication:
- reviewer agent identifiers are removed;
- private evidence locations are omitted.

The "independent status" column shows only what the S12 review itself determined. Every S13 correction is the **author's claim**; the next exact-SHA independent review must verify it.

## 1. Identity

| Item | Value |
|---|---|
| Review | IMP-APP-01 S12 consolidated independent runtime verification and delta review. Executed 2026-12-20, finalized 2026-12-21. Owner-commissioned and non-author, with no author-led loop. A continuing non-author parent (coordination, exact-image execution, synthesis; its continuity is a disclosed limitation) and four fresh isolated non-author child reviews (backend; W-R7; M6-PX; B-2). No human-review status is claimed, and it is **not** the formal U01 / DPT-GATE-012 G-IND review |
| Original | held privately; 49,895 bytes, 203 lines, SHA-256 `8d58ec55280d8cf564c18944ba7f1a07a509ee8240deccc0108b6c11209d55c7` (re-verified in S13) |
| Reviewer evidence | a separate private evidence set with its own manifest: 185 files, manifest SHA-256 `a77011bb088e2adee0ddeb51705ed6ed420717864664d4676256cff9341a829d`. S13 rehashed all 185 entries: 0 mismatches |
| Reviewed published SHAs | `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`; #43 `4adbfa48abb3fe469a323eda1bb3884852824e08` (code `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96`); #44 `b7aa2a992fc39ad1f2c5811626eca0abc0774776` (r13 `e2560089fe7f44a99d101a14e7c9aaf029f5eedf`); #45 `69a610ee7cc81244a8582e7bc5a5326254dd1b98` (r8 `3eb3f469441e93c60f9af8a00b61d2007b683187`); #46 `cf186b4c2ab364900f311b4a32ddfebff3efbfa1` |
| Local successors seen | the PUB-S12 records children `0245209`, `9001c1b` and `23f05dc`, and #46's `c20b5e7`. All records-only |
| Preflight A1–A4 | A1 Docker: PASS with scoped approvals. A2 pinned images: PASS. A3 private evidence: PASS (615 of 615 S12 manifest entries equal). A4 independence: PASS for the fresh child scopes, with the parent-continuity limitation disclosed |
| Runtime executed by the reviewer | on the exact s12d image IDs (not tags), with `--network none` or internal networks and disposable PostgreSQL 16.16 at the pinned digest. See §2 |

## 2. Independent runtime results (as reported by the review)

| Test | Result |
|---|---|
| Full regression | 546 tests: 542 passed, 4 skipped, 0 errors or failures |
| Image checks and parity | 12 of 12, reconciled after the reviewer's own launcher retry on the two package checks; parity 16/16 runtime and 100/100 test |
| Mutation | M0 passes; M1–M8 killed (8/8); output byte-equal to the author's |
| T39 phase 1 / phase 2 | PASS: 34 cases (25 asserted) / PASS: 37 cases, 31 classes, 3 in-flight broker cases, 605 sensitive synthetic values checked, 0 hits |
| H1 (B-3) | 40 cases, every bound met |
| W-R7 `wr7-exp6` | 7 of 7 |
| M6-PX grammar / measurement / controls | 58 of 58 and the pin control / PASS / 26 of 26 (result `29b1bd…4226`) |
| T46 (affected modules in the full regression) | pass; the frozen candidate is unchanged |

The four skips are the same as in S10 to S12, and each was re-examined.

## 3. Verdicts

| Scope | Technical verdict | Formal status |
|---|---|---|
| IMP-APP-01 backend | REJECT at `8e01a0c` | #43 stays Draft; U03 BLOCKED |
| B-2 | REJECT | closure passes on the exact images (129 pins), but the alias-collision false exemption S12-B2-01 is reproduced; the conditional AnyIO exclusion is still incomplete |
| B-3 | **ACCEPT** (technical evidence) | an independent exact-image H1 run passes. S13 §3 records the Owner's acceptance at those bindings; see the S13 decision records |
| W-R7 r13 | REJECT | #44 stays Draft; PB-1/2/3 UNSATISFIED |
| M6-PX r8 | ACCEPT-WITH-CHANGES | #45 stays Draft for two bounded grammar corrections; raw M6 CONTRACT-OPEN |
| T46 | ACCEPT as review input (OD-T46-S11(a)) | formal T46 and C-PUBLIC-H BLOCKED |
| PR #46 | the prior ACCEPT is preserved | eligible for the Owner's records-only merge decision at `cf186b4`; **not merged** at S13 start |

## 4. Finding ledger

Ledger classes:
- **IR**: independently resolved, at the reviewed SHA.
- **CA**: corrected by the author in S13; successor review pending.
- **OPEN**: open.
- **EU**: evidence unavailable.
- **NA**: not applicable, with the justification given.

S13 correcting SHAs are local and unpushed (`LOCAL_ONLY`) until a separately authorized publication (PUB-S13).

| ID | Sev. | Reviewed SHA | Reference (short) | Defect (short form) | Correcting SHA (S13) | Regression evidence (author, S13) | Class |
|---|---|---|---|---|---|---|---|
| S11-BE-01 (original) | MEDIUM | `8e01a0c` | `broker.py` disposal and quota | (S11) failed close counted as disposal; concurrent quota | none (not reopened) | — | **IR** for the original failed-close and quota defects (review §5); the remainder is S12-BE-01 |
| S12-BE-01 | MEDIUM | `8e01a0c` | `broker.py` `_settle`, `_quarantine`, `_reap`; U03 r7 §5 | A second owner cancellation, while the shielded connect drain still runs, quarantined the slot without the connect task. The drain's later quarantine returned early, so the reaper never adopted the late connection (closed False, 0 close calls, slot held) | `5224bf0` | RED at `8e01a0c`: 14 failures (the preserved controls pass). GREEN: 54 lifecycle tests OK; the new module is stable over 5 repetitions. In image: checks 13/13 and the full regression on s13a (S13 report) | **CA** |
| S11-BE-02 | MEDIUM | `8e01a0c` | T39 stack cases and predicates | (S11) fault reachability, predicates, envelopes | none (not reopened) | T39 phases 1 and 2 re-run on s13a (S13 report) | **IR** (technical correction ACCEPT) |
| T42 refresh-timing boundary | — | `8e01a0c` | `t39_crosswalk.py` NOT_DRIVEN timing rows; T42 manual-clock fixture | The review asks the Owner to either accept the 9-case manual-clock fixture plus the running-stack two-waiter demonstration, or commission exact timing tests on the running stack | none | — | **OPEN**: Owner decision OD-T42-S13 (S13 decision records) |
| S11-B2-01 (original) and the 16 `os.py` pins | HIGH | `8e01a0c` | `b2_closure_probe.py`; `20a0870` | (S11) aliased and multi-line imports | none (not reopened) | the 16 pins are each still observed exactly once in the s13a closure | **IR** (the original forms are corrected and the 16 pins reviewed); the remainder is S12-B2-01 |
| S12-B2-01 | HIGH | `8e01a0c` | `b2_closure_probe.py` `ast_process_refs`; Stack ADR r4 §4.6, U03 T20 | One module-wide last-binding map per name: a name bound to a process module and rebound elsewhere (main-guard re-import, a second function, a sibling from-import) hid process-API uses from the closure and the `no_process_api_callers` gate | `eeaad1e` | RED at s12d: 18 tests, 15 failures. GREEN: 53 OK (unit) and 79 OK (with the S11/S12 scanner and S9 closure suites and their controls). The s13a closure adds exactly 2 loaded sites (stdlib `shutil.copystat.lookup`, lines 431 and 436), pinned and accepted only through a new AST gate. Checks 13/13 (S13 report) | **CA** |
| B-3 H1 | — | `8e01a0c` (s12d) | H1 measurements | no defect; independent exact-image run complete | none | the H1 rerun on s13a is part of the S13 full regression (S13 report) | **IR** at the s12d binding. Owner acceptance recorded at that binding. For s13a: successor verification pending |
| S11-W7-01 → S12-W7-01 | HIGH | `e2560089` | W-R7 §6.17 (a) (4) | per-reference completeness: distinct-record comparison lets one omitted K reference of a multi-block record pass | W-R7 r14 `2adcda7` | `wr7-exp7` 6/6 (r13 accepts the omission; r14 refuses it, a foreign reference and truncation) | **CA** |
| S11-W7-02 → S12-W7-02 | HIGH | `e2560089` | W-R7 §6.17 (b), IL-42, NC-W7-24, IL-6 | authority-guard overlap: unrelated guards (C-12 attestation, PR-1a, AE-3) can mask the WAL detector | r14 `2adcda7` | design only | **CA** |
| S11-W7-03 → S12-W7-03 | HIGH | `e2560089` | W-R7 §12 R-r | the R-r timing semantics contradict §6.4 (v) and §6.3 (vi) (no `authentication_timeout` offset) | r14 `2adcda7` | design only; the 62 rows re-reviewed (§12.1) | **CA** |
| S11-W7-04 | LOW | `e2560089` | W-R7 §10.4 | (S11) erratum | none | — | **IR** (CLOSED) |
| S11-M6-01 → S12-M6-01 | HIGH | `3eb3f46` | M6-PX §2.5, AC-M6PX-3 | (1) nested comment before `UESCAPE` hides a custom escape; (2) the padded `%I` marker loses identifier adjacency | M6-PX r9 `c8203ed` | RED on r8: 10 of 15 wrong; GREEN: 73 of 73; measurement and 26 of 26 controls with the unchanged r8 runners | **CA** |
| S11-M6-02 | MEDIUM | `3eb3f46` | AC-M6PX-8, NC-8b/8c/11b | (S11) literal 009 fallback, control inventory | none (not reopened) | the S13 control run is byte-equal (`29b1bd…4226`) | **IR** (RESOLVED) |
| S10-BE-02 | — | `8e01a0c` | terminal retention | (S10) | none | session and OIDC files unchanged in S13 | **IR** (preserved) |
| OD-T46-S11(a) / T46 | — | `8e01a0c` | frozen candidate `4d33c5ee…` | — | none | the T46 modules in the s13a full regression (S13 report) | **NA**: preserved as review input; formal T46 BLOCKED |
| PR #46 | — | `cf186b4` | records | — | none; not modified | — | **IR** (prior ACCEPT preserved) |
| Housekeeping: T39 anonymous volume custody | — | `8e01a0c` | `t39_driver.py`, `t39_stack.py` teardown | `docker rm -f` left the PostgreSQL image's anonymous data volume | `d3301de` (`docker rm -fv`) | the S13 T39 runs, plus a dangling-volume count before and after (S13 report) | **CA** |
| Housekeeping: the captured review volume | — | — | one anonymous T39 database volume from the review run | removal blocked while Docker Desktop was stopped | none (environment action) | S13: inspected, confirmed unattached, removed by exact identity, with a private receipt | **NA**: cleanup done (S13 decision records) |
| Housekeeping: unlisted S12 compiled caches | — | — | the private S12 launch folder | two pre-existing interpreter caches not listed in the S12 manifest | none | not used, changed or deleted; the S12 manifest is not rewritten | **NA**: inventory note |

## 5. Optional follow-ups and Owner decisions named by the review

1. PR #46 can proceed to the Owner's records-only merge decision at `cf186b4`.
2. #45: the targeted grammar fixes (done in r9), then a qualified successor review and the Owner's planning merge when ready.
3. #44: the targeted §6.17 and §12 corrections (done in r14), then a successor review. PB-1/2/3 and C-PROV remain separately Owner-authorized operational work.
4. #43: the bounded broker and scanner corrections (done in S13), new images, the affected regressions, H1 and T46. Plus the T42 boundary decision (OD-T42-S13).
5. Formal T46 after M6 is effective; U03 stays BLOCKED until every gate and the formal Owner approvals are met.

## 6. Gates (unchanged by this record)

- U03 acceptance BLOCKED.
- B-2 not formally accepted.
- B-3 accepted only at the s12d binding.
- W-R7 BLOCKED, PB-1..3 unsatisfied.
- T45 and the amended T47 amendment-dependent.
- T46 and C-PUBLIC-H BLOCKED.
- Raw M6 CONTRACT-OPEN.
- Keycloak not commissioned.
- U05, U06 and U07 not authorized.
