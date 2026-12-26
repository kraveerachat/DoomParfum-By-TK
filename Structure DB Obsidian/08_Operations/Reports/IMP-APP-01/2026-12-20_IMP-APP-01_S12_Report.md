---
id: IMP-APP-01-S12-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, t39, t46, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S12 report: targeted remediation and acceptance readiness

PUBLIC_SAFE. Every result here is **author-run**; nothing is promoted on author results alone. Private evidence is cited by SHA-256 only. **PRODUCTION_MUTATION_PERFORMED = NO.**

## A. Authority, inputs and starting state

- **Authority:** Owner instruction "DoomParfum By TK — S12 Targeted Remediation and Acceptance Readiness". Classification A: continuation of IMP-APP-01 on `feat/p30-u03-disposable-principal` and Draft PR #43, and of the W-R7 (#44) and M6-PX (#45) planning amendments. No new task and no new PR.
- **Review addressed:** the S11 consolidated independent delta review, held privately: 51,949 bytes, 233 lines, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2` (re-verified). Sanitized record and finding ledger: [[2026-12-20_IMP-APP-01_S11_Consolidated_Review_Record]].
- **Starting state (verified):** `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`; #43 at `7a5cf77c` (local records successor `b3ba687c`); #44 at `be05a983` (local `9d0749f1`); #45 at `007478ec` (local `ccd3d560`); #46 at `cf186b4c`, **not merged**, and not modified by S12.
- **Owner decisions applied:** OD-T46-S11(a), the candidate accepted as review input only. CPython 3.14.11, Authlib 1.9.12, conditional AnyIO 4.16.0, the PostgreSQL image digest and Keycloak ≥ 26.8.3 (commissioning minimum only) are preserved. No dependency changes.
- **Not reopened:** S10-BE-02 and S10-T46-01, which the S11 review resolved independently.

## B. Backend corrections (RED → fix → GREEN)

| Finding | Commit | RED (on the pre-fix tree) | GREEN |
|---|---|---|---|
| S11-BE-01 (failed close counted as disposal; concurrent quota) | `9ea3d82` | new `test_s12_broker_disposal`: the failed-close, concurrent-reservation and default-limit classes fail (one class hangs to its timeout) | 54 tests OK (1 skip) |
| S11-BE-02 (T39 fault reachability, predicates, envelopes, T42 waiters) | `6a89927` | new predicate and crosswalk tests: 16 errors, 2 failures; the T42 waiter test passes on the old code (added coverage) | 51 tests OK. A first GREEN attempt failed one S9 detector that still expected 33 case classes (now 37); kept |
| S11-B2-01 (aliased and multi-line process-API imports) | `805bbff`, `20a0870` | `test_s12_b2_scanner` on the old probe: 17 tests, 20 failures; the four benign controls pass on both | 30 tests OK (S12 plus S11 scanner tests) |
| Stale test doubles (found by the full regression) | `825a7b4` | the s12b full run: T05 and T09 of `test_db_s4_runtime` error (T15 flags both) | `test_db_s4_runtime` 13 OK; `test_db_admission` 20 OK |
| T39 bootstrap lock-wait observation (found by T39 phase 2 on s12c) | `8e01a0c` | s12c T39 phase 2: `activation:verification_waited_on_lock` fails for `db_t10_lock_timeout` and `db_t37_bootstrap_frozen_db` (a single late sample, 0 lock waiters) | s12d T39 phase 2 PASS; lock wait observed 1,941 ms and 1,678 ms after the watcher started |

- **S11-BE-01.** A disposal counts only after a close that completed and reports the connection closed (`_ConnLife.proven()`). A failed, raising or unfinished close keeps the slot reserved and the connection quarantined, re-observed at each admission, until it is proven closed or the operator stops the service. The quota is checked and reserved in one synchronous step, so concurrent requests cannot all pass the check before any is counted. A refused request acquires nothing. The default limit is 9. Session retention, callback admission, absolute deadlines, A1-core and E-SUB-1 are unchanged.
- **S11-BE-02.** T39 phase 2 adds three in-flight broker cases on the running stack: a statement timeout, a lock timeout, and an unacknowledged cancellation, where the cancel request is held past the acknowledgement bound while the request is running. It also adds a refresh-waiter case (`bc_refresh_waiters`, T42). Each case has explicit precondition, activation, fault or drain, and response predicates in its per-case and aggregate verdicts. A failed precondition or a non-drained backend fails the case. Every response is checked against the full fixed envelope.
- **T39 lock-wait observation (`8e01a0c`).** The new activation predicate failed closed on s12c: the lock-wait sample was taken once, by a freshly started operator container, after the reload, and missed the 1,000 ms wait. The watcher now starts **before** the remount and reload, polls `pg_stat_activity` (`wait_event_type = 'Lock'` for the login role) every 20 ms inside one connection for up to 8 s, and reports the waiters, the sample count and when the wait was first seen. The predicate is unchanged; only the observation window moved.
- **S11-B2-01.** The scanner resolves process-API references through the AST: `import os as x` with `x.system(…)`, `from os import (system,)` across lines, `posix`, and `pty` spawn and fork. Each referencing line is reported once. Resolution only adds hits; nothing is exempted. It made 16 stdlib `os.py` definition sites visible, for example `os.execl` calling `execv`. Each was reviewed line by line and pinned by line and text hash as a `definition` site (`20a0870`). The first rebuild (s12a, from `805bbff`) failed closure on exactly those 16 sites, and that failure is kept as evidence.

## C. Final images and checks (`s12d`)

Built from `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96`, service tree `21b98a848dec8c29ca708955b131c4764f49b8c0`, via `git -c core.autocrlf=false archive`: 108 files, 0 with CR. Base `python:3.14.11-slim-trixie@sha256:f184ac05…` (unchanged).

| Image | OCI index | Platform manifest | Config |
|---|---|---|---|
| runtime `dpt-u03-svc:s12d-runtime` | `sha256:1a5bb5842d4af9a360758abd26bff33acc4d76598631f16ed026eac7c75b9daf` | `sha256:64c7a2aee1d72a15655f800571bbdfd7399a9f0d4c3fad790b7075faa3f5c13d` | `sha256:c89f7dd63ef4032ad25c68693be36bee3d76d7147117dc7b33096130c04dad0b` |
| test `dpt-u03-svc:s12d-test` | `sha256:6086841dbdd725f03b0a4e40392f77c6f72ede852e554afa3218968904a21701` | `sha256:f53f54bb1275187e46db0233b6c050b619ae99c1480d131fbdecfa3c905b9e27` | `sha256:8ed6506325cad402c393b463c12fe0a5a7e9444e906359a3d57fb68b30f07763` |

The runtime platform manifest and config equal those of s12b and s12c. Only the tag-annotated index differs, because `825a7b4` and `8e01a0c` change tests only.

| Check | Result |
|---|---|
| Parity, Git vs image | runtime 16/16 equal, test 100/100 equal, 0 mismatches, 0 extra |
| E-SUB-1 (runtime, test) | PASS |
| B-2 closure (runtime, test) | PASS: 671 closure modules, 241 loaded hits, 178 not loaded, **129 pinned sites** (113 + 16), 0 stale classifications, 0 failures, 0 import or read failures, all 10 gates true; 21 distributions, 0 missing or hash mismatch |
| Non-FIPS (runtime, test) | PASS |
| Packages, native and process (runtime, test) | PASS |
| T29 containment | PASS |
| Static startup and lock | PASS |
| A1-core conformance | PASS |
| In-image static modules (scanner fixtures, T39 crosswalk) | PASS |
| Aggregate | **PASS** (12 checks) |
| Mutation (A1-core, s12d runtime) | M0 passes; M1–M8 all killed (8/8). Output byte-equal to S11 (`cdcac476…f2f341`) |
| T39 phase 1 (running runtime container) | **PASS**: 34 cases, 25 asserted, 0 failures, 0 uncovered; provenance bound to `8e01a0c` |
| T39 phase 2 (real stack) | **PASS**: 37 cases, 31 classes covered, 3 in-flight broker cases run; 0 step, predicate or per-case failures; 0 driver errors; secret scan over 605 artifacts, 0 hits; no leftover containers, networks or volumes |
| Full regression | **546 tests in 1,518.4 s: OK, 542 passed, 0 failures, 0 errors, 4 skipped** (S11: 499; the difference is the tests added in S12) |
| B-3 / H1 | D = 4,000 ms; coroutine slack 100 ms; thread bound 250 ms. Two full sequences of 20 cases (suite and repeated sweep), 40 in all. Deadline cases returned at D+0..5 ms (threads +0.56..5.22 ms); oversize, redirect and TLS refused in 2–4 ms; both workers busy fails in 0 ms; a slot held after cancel is released at D+25 / D+11 ms; stalled send thread exit D+5.1 / D+6.4 ms; two stalled workers exit D+5.4..5.7 ms; D−1 ns accepted, exactly D and D+1 ms rejected; slot held until exit, freed 200 / 202 ms after the result; thread start failure restores both slots; FD 4→4 both. Every bound met |

**Skips:** the same four as in S10 and S11, each explained:
1. **S3 T46 candidate.** Bound to the superseded 009 and covered by the S4, S9 and S11 successors.
2. **Raw M6 at intermediate prefixes (005 G/L = 24; 006 G/L = 30).** A genuine CONTRACT-OPEN gap, **not a pass**, routed to M6-PX (r8, Draft PR #45).
3. **T39 provenance listing.** Needs the Git checkout, which is not in the images. T39 phase 2 asserts the equivalent binding on the host (source blobs bound to `8e01a0c`).
4. **Installed set equals lock.** The lock is not in the image. The T29 containment check measures the equality, and `pip check` runs at build.

**Superseded image attempts, kept as evidence:**
- **s12a** (`805bbff`): parity exact; AGGREGATE FAIL on `b2_closure_runtime`, `b2_closure_test` and the in-image static modules, because of the 16 newly visible `os.py` sites (113 ≠ 129 pins). Corrected by `20a0870`.
- **s12b** (`20a0870`): AGGREGATE PASS; mutation 8/8. The full regression found the two stale test doubles: 546 tests, 1 failure, 2 errors, 4 skips. Corrected by `825a7b4`.
- **s12c** (`825a7b4`): AGGREGATE PASS; full regression 546 OK; T39 phase 1 PASS. **T39 phase 2 FAIL**: `activation:verification_waited_on_lock` for `db_t10_lock_timeout` and `db_t37_bootstrap_frozen_db` (every other case and predicate passed). Corrected by `8e01a0c`.
- Two mutation launches on s12d stopped before execution: the shell rewrote the bind-mount path ("invalid mount path", exit 125). They are kept as launch-error records; the third launch, with path conversion disabled, is the result above.

## D. B-3

The H1 design is unchanged, and no code touches the H1 path. The measurements were rerun on the final image (§C). Formal B-3 eligibility needs an independent exact-image run and an Owner decision, and stays **INSUFFICIENT EVIDENCE** until then.

## E. T46 (Workstream E)

- **OD-T46-S11(a) recorded.** The candidate `t46_candidate_s11.json` (rows SHA-256 `4d33c5ee…a6f`) is preserved byte-for-byte as review input. T46 is **not** accepted and C-PUBLIC-H is **not** PASS.
- **Regression:** every T46 test passed in the s12d full regression (and in s12c): `test_db_t46_s11` 10, `test_db_t46_s10` 15, `test_db_t46_s9` 9, `test_db_t46_s5` 4, `test_db_t46_s4` 7, on disposable PostgreSQL 16.16 (pinned digest). The S3 candidate test is the explained skip 1
- **Impact:** none. S12 changes no migration, no T46 oracle and no candidate.

## F. W-R7 and M6-PX (Workstreams C and D)

- **W-R7 r13** on #44: `2026-12-20_DPT-PLAN-011_WR7_r13_Report` (on its own branch). It includes the REL_16_16 re-verification: all 16 hashed copies match §1, and the cited lines were re-read.
- **M6-PX r8** on #45: `2026-12-20_DPT-PLAN-011_M6PX_r8_Report` (on its own branch).

## G. Environment readiness

[[2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness]]: the reproduction targets, the minimum environment, a read-only preflight, and access gaps A1–A4 for the Owner. No privilege was changed and nothing was bypassed.

## H. Gate status

- **U03 acceptance BLOCKED.** It needs the exact-SHA independent review of S12 plus every formal gate.
- **B-2:** correction made; final-image closure passes. **Not promoted**, pending independent review.
- **B-3:** INSUFFICIENT EVIDENCE until an independent exact-image run and an Owner decision.
- **T39:** author PASS on s12d (phases 1 and 2); pending independent review.
- **W-R7 BLOCKED** (PB-1..3 unsatisfied). T45 and the amended T47 are AMENDMENT-DEPENDENT.
- **T46 and C-PUBLIC-H BLOCKED.** Raw M6 CONTRACT-OPEN.
- Keycloak not commissioned. U05, U06 and U07 not authorized.

## I. Git and publication

| Item | Value |
|---|---|
| Branch | `feat/p30-u03-disposable-principal` |
| S12 code commits | `9ea3d82`, `6a89927`, `805bbff`, `20a0870`, `825a7b4`, `8e01a0c` (code checkpoint `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96`) |
| Records | the S12 records commit after `8e01a0c` |
| Publication | `LOCAL_ONLY` / `NOT_PUSHED`. Draft PR #43 is still at `7a5cf77c`. `AGENT_CREDENTIAL_REQUIRED`: PUB-S11 expired and the cached account was not used. One request: [[2026-12-20_S12_Publication_Authorization_Packet]] |

## J. Evidence (private, by SHA-256)

| Evidence | SHA-256 |
|---|---|
| s12d full regression log | `263774b288c92c1d4c02155c363ca7d9ad05f24a7bfe874343b9970b2829127f` |
| s12d H1 measurements | `d859cd80028bf684552920aa0329b736c852843ee96152591a7b8b8b75e157da` |
| s12d checks aggregate | `741f74cdf4617f18b5852d63e42775c7b4841ff59501f34049eca1120b668e38` |
| s12d parity | `0dc27527ab42978d923044c83588d17694a8f1adddfdbe5b5849a95e72822b1e` |
| s12d identities (runtime / test) | `1893f775815296318fbd9fe92acc79ab0346008a7ff8417584eadb069a49147e` / `bd4273854a00ed19eef806b00ec0c088f049bc181d53b7565f869d60e76fc6ca` |
| s12d T39 phase 1 (result JSON / stdout) | `037e3c8fe8bfb9e2c5c21f4e04826926e2de87c3d8aeba58d20554f849fdc562` / `427829ad1d403bc63305b567439c0ad09b5ca600546fce9a35bda032e083e193` |
| s12d T39 phase 2 (result JSON / stdout) | `e6de65e670c2e23bb45ccd427561769985f64e6eb713dbf1e9935260b9860335` / `5a58770162baf6400bfdcb7475fb028d757d46768f507b03801ae6747211a03b` |
| s12d mutation output (byte-equal to s12b and S11) | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` |
| s12c full regression log / H1 (superseded) | `1db75e26bc3931bacf19ddb82f99a2ae13630d50fe124bab4ea7b26ff1846628` / `a828bf1599fff2751de74c17491969a847fe824ee7434569bf5350154f2af46e` |
| s12c checks aggregate (PASS, superseded) | `4fd2c988a4492b6efab7c496043e47c874d7cebf3fb554a8710a6ec3e73d42a6` |
| s12c T39 phase 1 (PASS) JSON / stdout | `9f192abb89ae4e6bbac43cc1c4e883cb1b89121d1c4d07f069689323afcd69ed` / `04f478ca40230b1ecf6dbebb19b3db85f205be4b6d7ce94c8bf79728cb621cd2` |
| s12c T39 phase 2 (FAIL, kept) JSON / stdout | `297361aa35b7098e4a5f8c7d58f330804a863eae4ed40f77462e154b882979a5` / `74373be884dcb61791883b657c1df9ff9bdafad2185842982b4f6cacbc9e6e8c` |
| s12b full run (failing; author regression evidence) | `884c32ad5755f6794bf549d787b99a4b2325fd279cc7a8e5d3cea70c9ffb1ba3` |
| s12b / s12a checks aggregate | `cb922828…b2a3` / `f962bd6e…c5f6` (FAIL, kept) |
| RED BE-01 summary / GREEN BE-01 | `556cd45c…5964` / `2d3088a6…7fca9` |
| RED BE-02 / RED T42 waiter / GREEN BE-02 | `fb3bd5e0…8bce` / `9809c6e5…ee98` / `f47e791e…8d89` |
| RED B2-01 / GREEN B2-01 | `1910127c…811f` / `6d5ca4ba…7c20` |
| S4 runtime / admission after `825a7b4` | `a13c8733…9631` / `916ba5da…0499` |

Every evidence file is listed in the private S12 `SHA256SUMS`.

## K. Custody note

The S11 review noted two pre-existing compiled-cache files in the private S11 launch folder that its manifest does not list. S12 neither uses, changes nor deletes them, and the S11 manifest is not rewritten. The S12 manifest lists only S12 files.

## L. Next action

1. Owner decision PUB-S12 ([[2026-12-20_S12_Publication_Authorization_Packet]]).
2. Owner commissions the exact-SHA independent review of S12 ([[2026-12-20_IMP-APP-01_S12_Review_Handoff]]), closing access gaps A1–A4 first.
3. PR #46 remains eligible for the Owner's records-only merge decision at `cf186b4`.
