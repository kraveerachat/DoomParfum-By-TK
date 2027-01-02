---
id: IMP-APP-01-S11-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, implementation, p30-u03, b-2, b-3, t46, t39, review-remediation, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S11 report: integrated technical remediation and integration

PUBLIC_SAFE. Private originals (the review, run evidence, launchers) are held in the Owner's private evidence store and are cited here only by SHA-256. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority, inputs and starting state

- **Authority:** Owner instruction "DoomParfum By TK — S11 Integrated Technical Remediation and Integration". Continuation of IMP-APP-01 on `feat/p30-u03-disposable-principal` and Draft PR #43. No new task, no new PR.
- **Review addressed:** the S10 consolidated independent technical review (held privately; 55,524 bytes, 263 lines, SHA-256 `28dc24b66b97bf48a5ce2020c55226540322ada453d373e7f32e2b61360a7c2e`, re-verified). Sanitized record and finding ledger: [[2026-12-20_IMP-APP-01_S10_Consolidated_Review_Record]].
- **Start:** local tip `d9dabeb7384c3907d94af0b34e1302a67155f893` (records on code `2aba025`); published Draft PR #43 head `0239cfb8`. `origin/main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0` (PR #42 merge, 2026-12-19T20:56:58Z).
- **Preserved unchanged:**
  - the unpublished records commits `d9dabeb`, `d84d9a3`, `82f939f` and `56ed822`;
  - A1-core and IDX-1;
  - migrations 001–008 (identical blobs);
  - every immutable receipt.

## 2. Backend corrections (RED → fix → GREEN)

| Finding | Commit | RED (on the unfixed tree) | GREEN |
|---|---|---|---|
| S10-BE-01: broker cancellation lifecycle | `8707609` | the new `test_s11_broker_lifecycle` fails on `d9dabeb`. Close overlaps live work at the forbidden boundary; persistent resistance is not fail-closed | 100 tests OK (1 skip) |
| S10-BE-02: identifier-only tombstone | `5ea01fa` | `test_s11_tombstone_identifier` fails with the BE-01 fix applied but not BE-02 | 107 tests OK |
| S10-BE-03: T39 negative population | `12d7600` | `t39_crosswalk` on `2aba025`: 8 tests, 1 failure, 1 error (T10 DB, T17 admission and the BC-42 classes not driven) | final-image phase 1 and phase 2 PASS (§5) |
| S10-B2-01: scanner polarity and process-API callers | `9e6bcdb` | scanner fixtures on `2aba025`: 13 tests, 8 failures, 25 errors | 37 tests OK; final-image closure PASS (§5) |

Design notes:
- **BE-01.** One owner per connection (`_ConnLife`) governs connect, setup, operation, cancellation and close. No close or discard starts while work on that connection is still running. Cleanup that cannot be proved within the bound quarantines the connection, and admission fails closed while the quarantine limit is reached. The absolute request deadline is preserved.
- **BE-02.**
  - `TxnRecord` keeps `session_id` only.
  - The live session is resolved from the store (`SessionStore.by_id`).
  - Logout, expiry, restart and serial-renewal tests assert that no tombstone references an ended Session.
- **Author regression found and fixed in-session (`5fe7069`).** The first full run on the `s11a` images (`cc1ef73`) failed: 499 tests, 1 failure, 9 errors, 4 skips.
  - The 9 errors were in `test_t47_iauth`, which still read the removed `TxnRecord.session`.
  - The T15 sweep failure was caused solely by those errors; its report shows 88 targets and 0 violations.
  - The tests were updated to the identifier-only shape. The I-AUTH group is GREEN (56 tests OK).
  - The failing run is kept as evidence.

## 3. Dependencies (Owner directions of 2026-12-20, `8c0afc4`)

| Item | Direction | Applied |
|---|---|---|
| CPython | 3.14.11 | `python:3.14.11-slim-trixie@sha256:f184ac0582d6fbb935f7398493e0e2dc0a378afb0ee0ce9fe9cf42529e419f76`; the asyncio closure pins are re-derived from evidence at the new line positions, and the vanished `ctypes/util.py` pin is removed |
| Authlib | 1.9.12 | hash-pinned; the startup exact-version guard is updated. No claim that 1.9.12 fixes GHSA-2c3j-qwxw-7hg9 |
| AnyIO | keep 4.16.0, conditionally | unchanged. The condition (corrected security-exclusion evidence) rests on the S10-B2-01 fix and the final-image closure below; independent confirmation is pending |
| PostgreSQL test image | keep | `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` |
| Keycloak | commissioning minimum ≥ 26.8.3, digest-pinned at commissioning | recorded only. **Not commissioned**; no image pulled |

No other dependency changed.

## 4. T46 (S10-T46-01, `cc1ef73`)

- Frozen committed candidate `service/tests/allowlists/t46_candidate_s11.json` (rows_sha256 `4d33c5ee…`).
- Built-in routine kind and language, and type attribution, now come from an independent oracle (`derive_t46_builtin_attrs_s11.py`) built from the retained REL_16_16 sources.
- `test_db_t46_s11.py` enforces full-row equality across all fields and all ten prefixes, with negative controls. Static run: 10 OK (3 DB skips). Disposable-PG run: 10 OK.
- On the final image it is part of the full regression (`t46_s11_frozen_full_row.json`, `t46_s11_negative_controls.json`).
- **T46 acceptance deferred** per Owner direction. T46 and C-PUBLIC-H stay **BLOCKED**. Owner handoff: [[2026-12-20_IMP-APP-01_S11_Review_Handoff]] §4.

## 5. Final images and verification (`s11b`)

The images are built from `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94`, the merge of `origin/main` into `5fe7069`. Service tree `62a15ddd2a194647b51518256a60344803c68f59`. Source: `git -c core.autocrlf=false archive`, 104 files, 0 with CR.

| Image | OCI index ID | Platform manifest |
|---|---|---|
| runtime `dpt-u03-svc:s11b-runtime` | `sha256:092d9298af51cf32610f1d232c36ca1bc86b9b9c90503d4ec78b7f8cb5d2bb40` | `sha256:8641d67ca71f6b5dd7eb6c80304751e028c734630847d27d70e82cab5e3e231b` (linux/amd64) |
| test `dpt-u03-svc:s11b-test` | `sha256:40f9e2d582876821303143c195eca1aa2c6d35285e8c33d403083a2b02e559f4` | `sha256:969c086c001c41b9422011effe061bbb7e53153b014e75692237d41e006b4ac6` |

Installed versions (from the containment check):
- Python 3.14.11;
- Authlib 1.9.12, AnyIO 4.16.0, psycopg 3.3.9, cryptography 50.0.2, h11 0.16.0, idna 3.20;
- OpenSSL 3.5.10 (Debian 3.5.10-1~deb13u1); libpq5 17.12.

| Check | Result |
|---|---|
| Parity, Git vs image | runtime 16/16 equal, test 96/96 equal, 0 mismatches, 0 extra |
| Tree verification before and after the checks | OK, 104 files, no difference |
| E-SUB-1 (runtime and test) | PASS: 4 events, 2 served statuses, 0 other events |
| B-2 closure (runtime and test) | PASS: 671 closure modules, 225 loaded hits, 113 pinned sites, **0 stale classifications**, 0 failures, 0 import failures |
| Non-FIPS | PASS: fips provider unavailable, default properties not FIPS, no FIPS directives or module files |
| Packages, native and process | PASS |
| T29 containment | PASS: installed set equals lock; non-root; no toolchain, tests or test dependencies; RS256 only |
| Static startup and lock | PASS |
| A1-core conformance | PASS |
| S11 in-image static modules (scanner fixtures, T39 crosswalk) | PASS |
| Aggregate | **PASS** (12 checks) |
| Mutation (A1-core conformance) | M0 unmutated passes; M1–M8 all killed (8/8) |
| T39 phase 1 (running runtime container) | **PASS**: 34 cases, 25 status-asserted, 0 failures, 0 uncovered classes, DG-1 lines only, persisted log readable and matching, provenance bound, no leftover resources |
| T39 phase 2 (real stack: disposable DB, synthetic issuer, running service) | **PASS**: 33 cases, 27 classes, 0 per-case failures, 0 driver errors, 0 static or secret hits (573 secrets checked), source blobs bound to `ac0a4e3`, no leftover resources |
| Full regression | **499 tests in 1,369.6 s: OK, 495 passed, 0 failures, 0 errors, 4 skipped** |
| B-3 / H1 (`h1_measurements.json`) | D = 4,000 ms; coroutine slack 100 ms; thread granularity bound 250 ms. Every case was rerun on the final image: |
| | • slow connect, handshake, headers, body, no response and late response: returned at D+0..5 ms (thread +0.70..5.31 ms) |
| | • oversize, redirect and TLS cases: refused in 1–3 ms |
| | • both workers busy: fails fast; a slot held after cancel is released at D+21 ms |
| | • stalled send: thread exit D+1.6 ms; two stalled workers: exits D+5.0 ms |
| | • slot held until exit: freed 202 ms after the result; FD baseline restored |
| | • acceptance boundary: D−1 ns accepted, exactly D rejected |

**Skips, all four explained; the same set as in S10:**
1. **S3 T46 candidate.** Bound to the superseded 009 and covered by the S4, S9 and S11 successors.
2. **Raw M6 at intermediate prefixes (005 G/L = 24; 006 G/L = 30).** A genuine CONTRACT-OPEN gap, **not a pass**. It is routed to the M6-PX amendment (r7, Draft PR #45).
3. **T39 provenance listing.** Needs the Git checkout, which is not in the images. The equivalent binding is asserted on the host by T39 phase 2, whose source blobs are bound to `ac0a4e3`.
4. **Installed set equals lock.** The lock is not in the image. Equality is measured by the T29 containment check (installed set equals lock) and by `pip check` at build.

Two launcher-usage attempts are kept as evidence:
- the first mutation call failed on the image entrypoint, with no test executed;
- the first T39 phase-2 call passed the wrong source root and stopped before creating any resource.

These numbers are author-run results. Nothing is promoted on author results alone. No result is carried over from the S10 baseline (452 / 448 / 4 / 0).

## 6. Integration

`origin/main` `fdd6c41` is merged as `ac0a4e3`, non-destructively and with no force-push. The conflicts were in append-only record sections (Project_Status prepend, Agent_Run_Log, Change_Log), and both sides were kept, main's section first. A line check found 0 non-blank lines missing from either side across all 7 files. The service tree is unchanged by the merge.

## 7. Next steps: AT-04-M1, T45 and T47

| Item | Executable now | Conditional |
|---|---|---|
| AT-04-M1 r3 (effective since PR #41) | yes, and executed: A1-core conformance PASS, the T15 405 checks in the full run, mutation 8/8 | none |
| U03-T45 (rotation) | the existing non-W-R7 observations only (`t45_rotation_observations.json` in the full run) | the W-R7-specified IL-1..46 and NC-W7-1..26: **AMENDMENT-DEPENDENT**, after W-R7 r12 is reviewed and merged and PB-1..3 are satisfied under separately authorized C-PROV work |
| Amended U03-T47 (62 rows) | the rows not bound to W-R7: the I-AUTH and I-ADM unit groups ran GREEN in the full run | the W-R7-bound rows (r12 §12 bindings) and the open semantic verification of all 62 rows: **AMENDMENT-DEPENDENT** |

## 8. Gate status

- **U03 acceptance BLOCKED.** It needs an independent exact-SHA re-review of S11 plus the formal gates, W-R7, T45/T47, T46, C-PUBLIC-H and raw M6 resolution.
- **B-2:** corrections made and the final-image closure passes. **Not promoted**, pending independent review.
- **B-3:** H1 rerun on the final image; pending independent re-verification and an Owner decision.
- W-R7 BLOCKED. T46 and C-PUBLIC-H BLOCKED. Raw M6 CONTRACT-OPEN.
- Keycloak not commissioned. U05, U06 and U07 not authorized.

No independent closure is claimed.

## 9. Git and publication

| Item | Value |
|---|---|
| Branch | `feat/p30-u03-disposable-principal` |
| S11 code commits | `8707609`, `5ea01fa`, `12d7600`, `9e6bcdb`, `8c0afc4`, `cc1ef73`, `5fe7069` |
| Merge of `origin/main` | `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94` (the code checkpoint under review) |
| Records | the S11 records commit after `ac0a4e3` |
| Publication | `LOCAL_ONLY` / `NOT_PUSHED`. Draft PR #43 is still at `0239cfb8`. `AGENT_CREDENTIAL_REQUIRED`: PUB-S10 expired and the cached account was not used. One consolidated request: [[2026-12-20_S11_Publication_Authorization_Packet]] |

## 10. Evidence (private, by SHA-256)

| Evidence | SHA-256 |
|---|---|
| s11b full regression log | `b81d8fa913039ec3c4cfd40759420b90ac06f7423f94492b531738c4ba5a2e30` |
| s11b H1 measurements | `fe1dba65a7710bb18d26217765d401b52d81f4b1205ca1bf6476863796fa55b9` |
| s11b checks aggregate | `042735ba20d95dfac36aed561326a3f25a46b714415426eff773ccd68c0d7a97` |
| s11b parity | `1afd06495b24d95a95d2ff2cdcd36c5f778cbfb85c42fa829031f2195bda61c0` |
| mutation output | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` |
| T39 phase 1 | `56bdac111d8bc79f5bd95af5b6994a8de7a49d2efa3bfa19299a2f7a50e9d4f7` |
| T39 phase 2 | `1fe96908bf47d360f527e9b7e30b1f70c838a81179fd69d82e3cb6a6d9d89a61` |
| s11a full run (failing; author regression evidence) | `8ead726d680098a362dd0c881aa8a411e6b938cb0b062e78638f1b23dbca12ec` |
| RED BE-01 / BE-01b summary | `b0e8a366…b950` / `05e5de4f…5c85` |
| GREEN BE-01 | `f537ee88…f8b` |
| RED BE-02 summary / GREEN BE-02 | `008af7e9…0b55` / `74c77759…10e6` |
| RED BE-03 crosswalk | `f72aa5e3…d1` |
| RED B2-01 scanner / GREEN B2-01 | `8453a175…d9a8` / `1f05f2cf…a513` |
| T46 static GREEN / T46 disposable-PG | `5332204a…f3ad` / `28853712…0e10` |
| T47 I-AUTH GREEN | `eddd872d…c8fe` |

Every evidence file is listed in the private S11 `SHA256SUMS`.
