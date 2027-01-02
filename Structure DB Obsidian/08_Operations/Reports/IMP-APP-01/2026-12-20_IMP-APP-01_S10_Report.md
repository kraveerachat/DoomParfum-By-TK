---
id: IMP-APP-01-S10-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, implementation, p30-u03, b-2, t46, t39, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S10 report: integrated continuation (delta review, remediation, dependency matrix, publication packet)

PUBLIC_SAFE. Private originals (review outputs, bundles, run evidence, launchers) are held in the Owner's private evidence store and are cited here only by SHA-256. Nothing in this session was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Inputs and starting state

| Item | Value |
|---|---|
| Governance read | `AGENTS.md`, `DEVELOPMENT_WORKFLOW.md`, task notes IMP-APP-01 and DPT-PLAN-011, U03 contract r7, A1-core, IDX-1, Stack ADR r4, the S9 records |
| Original review (private, preserved) | *Post-PR42 Consolidated Independent Technical Review*: 51,166 bytes, SHA-256 `7a59248dfd76fb91f9cc4c480f52c86f48704b4a9a874b3ea8b13893b95cd7fb`. Verified at the start and at the end of S10 |
| `main` | `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` (PR #41 merged) |
| Local heads at start | IMP-APP-01 records `e4dd574` on code `4bee6a8`; W-R7 `5bc80eb`; M6-PX `224cd18`; PR #42 local `e4d2d90` (published head `ebab200`, Draft) |
| PR #8 | not touched |

## 2. Delta review of S9 (round 1)

**Reviewer.** Fresh OpenAI Codex sessions (`gpt-5.6-sol`, Codex CLI 0.144.6), read-only sandbox, ephemeral, one session per scope.
- **Basis.** Mechanically generated evidence bundles, with author records labelled as claims to test.
- **Label.** *Author-commissioned non-author model, bundle-based; NOT independent closure.*
- **Why that label.** No qualified independent reviewer was available in this session, so the independent-review blocker is **retained**. No author verification is presented as closure.

| Scope | Round-1 verdict | Findings raised |
|---|---|---|
| IMP-APP-01 source (BE-1..6, BE-A1) | REJECT | NEW-1 an async operation could begin after D (MEDIUM); NEW-2 setup cancellation not separately bounded (MEDIUM); NEW-3 T39 evidence lacked exact-image/source provenance (MEDIUM) |
| B-2 (B2-1..4) | REJECT | NB2-01 discovery fails open (HIGH); NB2-02 file-level classes over-authorize (HIGH); NB2-03 loaded stdlib process implementations accepted (HIGH); NB2-04 exact-image binding incomplete (MEDIUM) |
| T46 (T46-1, T46-2) | REJECT | S9-N1 lossy routine comparison (HIGH); S9-N2 tautological fixture control (MEDIUM); S9-N3 prefix evidence not row-complete (MEDIUM); S9-N4 source provenance discarded (MEDIUM) |
| W-R7 r9 | REJECT | R9-N1..N6 (two BLOCKER, two HIGH, two MEDIUM): see the W-R7 r10/r11 report (W-R7 branch) |
| M6-PX r4 | REJECT | R4-01..R4-05 (three HIGH, two MEDIUM): see the M6-PX r5/r6 report (M6-PX branch) |
| PR #42 records | ACCEPT | none (PR42-1, PR42-2 CLOSED) |

## 3. Workstream A: backend corrections

| Finding | Correction | Commit |
|---|---|---|
| NEW-1 | `broker._start_before(D, …)` refuses to create or schedule any operation unless `now < D`; a `deadline_unstarted` counter makes the refusal observable; `run()` uses it for every setup phase | `241102423296b11a3f8b08f9a61d0f716b13394f` |
| NEW-2 | `_within` uses `asyncio.wait` with a timeout instead of `wait_for` (which waited for the cancelled task); `_close_late`, `_drain_connect`, cancellation and disposal are each separately bounded | `2411024` |
| NEW-3 | T39 phase 2 (`t39_stack.py`) records the mounted source Git blob ids and requires `provenance_bound`; T39 phase 1 (`t39_driver.py`) records the runtime and test image ids and the running container's image id and requires them equal | `2411024`, `6bf55a6870532ed4ae5e6532b070c5a727d1ee79` (test-only) |

`service/principal/broker.py` is the only runtime file changed in S10. Every other change is a test or probe.

RED on the S9 code with the new tests: 11 tests (7 failures, 4 errors). GREEN on the fix: 82 tests OK, S10 remediation tests 12 OK.

## 4. Workstream B: B-2

| Finding | Correction (`2411024`) |
|---|---|
| NB2-01 | Every import and read failure is a probe failure (`import_failures`, `read_failures`); unclosed reads replaced by a closing helper; the probe output schema is `dpt.b2.closure.s10.v1` |
| NB2-02 | File-level classes replaced by a **site table**: 114 pins keyed by (distribution, file, form, qualname), each with a class, a gate where needed, a reason, and the exact (line, SHA-16 of the line text). An unpinned site, a pin not seen exactly once (stale), a changed line or an added function fails |
| NB2-03 | New gates: `esub1_ldconfig_resolves`, `ctypes_util_test_main_only` and `no_process_api_callers`. The last is a code-only scan of every loaded source outside the defining files for process APIs. It also bans the loaded modules `concurrent.futures.process`, `multiprocessing.pool`/`popen_*`/`forkserver`, `pty` and `anyio._core._subprocesses`. Unknown gates fail |
| NB2-04 | `s10_build.sh` builds from `git archive` of the exact commit (autocrlf off, CR check). `s10_identity.py` binds the image id to the OCI index digest, the platform manifest, the config and the ordered layers, and checks the RootFS diff ids. `s10_checks.sh` runs each check by immutable image id and writes a sidecar with command, exit code and output hashes |

Controls in `test_b2_closure_s9.py` cover:
- an unpinned site;
- a stale pin;
- a changed call;
- an added function;
- a read failure;
- an import failure;
- an unknown gate;
- import aliasing;
- the process-API caller gate.

Positive control: the CPython 3.14.11 variant (§7) makes the probe fail closed on line-shifted stdlib sites.

## 5. T46

| Finding | Correction (`2411024`, new `test_db_t46_s10.py`; `test_db_t46_s9.py` unchanged) |
|---|---|
| S9-N1 | Full-row comparison for project routines: identity, schema, kind, language, SECURITY DEFINER, schema usage and provenance. The expectation is projected from the migration text with a dollar-quote-aware splitter, and `CREATE OR REPLACE` updates the attributes |
| S9-N2 | The fixture-tamper control uses the real loader, with a positive control and exact messages. The static class refuses to run without the nine migrations, which removes S9's vacuous pass |
| S9-N3 | Retained per-prefix full rows for runner, 001..009 (`t46_s10_prefix_rows.json`) and a server identity binding (server_version_num 160016) |
| S9-N4 | Provenance kept per row. The provisioning binding asserts `member_of == [G]`. A language ACL drift is applied and rolled back as a server-side control |

Result (s10a full suite): every prefix runner..009 equals the expectation, and all 10 controls are detected. *Residual, stated:* builtin identities are compared as rendered text, and builtin kind and language have no independent expectation.

**T46 disposition packet (Owner):**
- The S9 candidate is `t46_s9_allowlist_candidate.json`, content SHA-256 `94da9411e65aba4d4e2c1b476410c9ebf06abcb5ecdab9a195c5c3a73bf94e33`. It covers 4 languages, 3,237 routines and 725 types usable by L after 001–009, with 0 explained differences.
- Options:
  - (a) accept it as the U03-T46 allowlist **after** an independent review of the S10 oracle;
  - (b) require a narrower surface, which needs a migration or contract change under its own plan;
  - (c) defer.
- Recommendation: (a), once independently reviewed.
- T46 is **NOT PASSED** and **not accepted**. C-PUBLIC-H stays **BLOCKED** as a separate live blocker, and C-PROV is unchanged.

## 6. Images and regression

Images `s10a`, from `6bf55a6` (git archive):
- **runtime** `sha256:afd59ac34553ff8b5571a97271c81bf2b9649435d9cbb7a0492c8d8de65be918` (11 layers);
- **test** `sha256:85c2a9c6abe155b4ccea1e342b4c71cb2e02d3dc43e16fe883b2e2eea958fdef` (12 layers).

Identity checks pass, and parity with the archived tree is exact: runtime 16/16, test 86/86.

| Check (by image id) | Result |
|---|---|
| E-SUB-1, B-2 closure, non-FIPS, packages (both images) | pass; B-2 `ok` with 114 pins, no stale pin, no import/read failure, no process-API caller; non-FIPS; libpq5 17.12, OpenSSL 3.5.9 |
| T29 containment | pass |
| Static start-up + lock | 17 OK |
| A1-core conformance | 9 OK |
| S10 in-image static set | 45 OK |
| **Full suite** | **440 tests OK, skipped = 3** (S3 comparator superseded; raw M6 CONTRACT-OPEN; lock file not in image), 1,311 s, no container, volume or network left |
| T39 phase 1 (driver) | PASS; 34 cases inspected, 0 failures, 0 transport refusals, `provenance_bound` true |
| T39 phase 2 (running stack) | PASS; 19 cases, 0 failures, 308 sensitive values checked (issuer tokens included), 0 hits, `provenance_bound` true (migrations 001–009 and service blob ids) |
| A1-core mutation controls | 8/8 killed, unmutated tree passes |

### 6.1 Round-2 images `s10b` (from `2aba0256e94812acbf2b06638dcbe0bbbda3272c`)

The images were built with `git archive` of the exact commit: 95 files, 0 CR.
- **runtime** `sha256:3437ae6dd276a29aef026c0c9e7d59c8f8b85c78a4033a20585f0a919b1b539a`;
- **test** `sha256:7c123cfbd07f62782642f1e34d9c2ad695a5d683b0f1ca2796d14a5546223c5b`.

Parity with the archived tree is exact: runtime 16/16, test 87/87.

| Check | Result |
|---|---|
| Fail-closed image checks (`s10r2_checks.sh`: tree verified against the commit before and after; per-check sidecars with commit, tree and mounted-input hashes) | **AGGREGATE PASS**, 12 checks: E-SUB-1, B-2 closure (service sources scanned, 47 attribute imports pinned), non-FIPS and packages on both images; T29; static start-up + lock; A1-core; S10 in-image static |
| Negative control: the same runner on s10vpy (CPython 3.14.11 variant) | **AGGREGATE FAIL**, exit 1 (B-2 on both images and the in-image B-2 tests) |
| **Full suite** | **452 tests OK, skipped = 4**: the three of §6, plus the round-2 `git ls-tree` test that needs a Git checkout, which ran on the host. 1,326 s, no container, volume or network left |
| T39 phase 1 (driver) | PASS; 34 responses with 0 status mismatches; the retained record carries the runtime, test and service-container image ids (`sha256:3437ae6d…`, `sha256:7c123cfb…`) and `containers_started_by_id` true; `provenance_bound` true |
| T39 phase 2 (running stack) | PASS; 19 cases, 0 failures, 308 sensitive values checked (issuer tokens included), 0 hits. `provenance_bound` true: the mounted rows equal `git ls-tree` of `2aba025` for migrations 001–009 and `service/provisioning`, and containers were started by image id |
| A1-core mutation controls | 8/8 killed, unmutated tree passes |

## 7. Dependency decision matrix (B-2/B-3 not promoted; no pin changed)

Variants were built in disposable scratch copies; images ran with `--network none`.

| Item | Current | Candidate | Measured on the variant | Applicability | Recommendation | Approver |
|---|---|---|---|---|---|---|
| CPython | 3.14.10 (`f57c4c23…`) | 3.14.11 (`f184ac05…`, 2026-12-08) | All checks pass except the B-2 probe, which **fails closed**. 15 stdlib sites moved by pure line shifts with identical text, one inert pin vanished, and there is **no new process-API site** | The listed security fixes are unreachable or not applicable on the measured loaded-module set (non-FIPS; no proxy handler; no asyncio TLS termination; own cookie parser) | Adopt in one bounded dependency change: ADR delta, B-2 pin regeneration, full re-run, review | Owner |
| Authlib | 1.9.11 | 1.9.12 (2026-12-16, same requirements) | All checks pass; the startup import-closure guard passes unchanged | GHSA-2c3j-qwxw-7hg9 (`OAuth2Client.fetch_token`) is outside the imported closure (`authlib.oauth2.rfc7636` only) | Optional; bundle it with the CPython change | Owner |
| Combined (both) | — | — | Full suite: 440 tests, failures = 3, skipped = 3, 1,300 s, nothing left. The 3 failures are the two in-image B-2 tests and the T15 sweep re-reporting them (B-2 fails closed on stdlib line shifts); every other test passed | — | Same as CPython | Owner |
| PostgreSQL test image | `ce811508…` (2026-11-24) | tag now `ecbbbb04…` (2026-12-19) | not run | Same PostgreSQL 16.16-1.pgdg13+1, gosu 1.20; test-only base rebuild | Keep the pin | Owner |
| Keycloak (ADR r4 selection; not provisioned) | 26.8.2 (recorded digest `7e66a96e…`; the tag now resolves elsewhere) | 26.8.3 (2026-12-15, index `d4b6ba7b…`) | not applicable | 40 CVE ids fixed, including an account takeover in 26.8.2 (CVE-2026-127227). Not reachable now: nothing is provisioned | Raise the ADR minimum to ≥ 26.8.3, digest-pinned, before any provisioning | Owner |

## 8. Round-2 delta review of the S10 successors (one round only)

Same reviewer class and label as §2. Every round-2 verdict is **REJECT**. The table separates the closure of round-1 findings from the new findings.

| Scope | Successor reviewed | Closure of round-1 findings | New findings |
|---|---|---|---|
| IMP-APP-01 source | `2411024` + `6bf55a6` | NEW-1 **NOT CLOSED** (`operation(conn)` was evaluated before the guard, so a synchronous prefix could run at D); NEW-2 PARTIALLY; NEW-3 PARTIALLY | R2-1 abandoned cancellation-resistant tasks (MEDIUM); R2-2 boundedness oracle excluded loop shutdown (MEDIUM); R2-3 source provenance self-derived (MEDIUM); R2-4 phase-1 artifact without its ids (LOW) |
| B-2 | `2411024` / `6bf55a6` | NB2-01 PARTIALLY; NB2-02 **CLOSED**; NB2-03 NOT CLOSED; NB2-04 **CLOSED** | R2-01 service sources not scanned, so the caller gate was vacuous for application code (HIGH); R2-02 `s10_checks.sh` fails open at the aggregate (HIGH); R2-03 sidecars do not bind mounted inputs to the commit (MEDIUM) |
| T46 | `2411024` / `6bf55a6` | S9-N1 PARTIALLY (name-only privilege targets); S9-N2 **CLOSED**; S9-N3, S9-N4 CANNOT VERIFY FROM BUNDLE | R2-1 reproduction test self-referential (MEDIUM); R2-2 runner provenance not bound to `database/local.py` (MEDIUM) |
| W-R7 r10 | `553ae97` | R9-N3, R9-N5, R9-N6 **CLOSED**; R9-N1, R9-N2, R9-N4 PARTIALLY | R2-01 to R2-04, see the W-R7 r10/r11 report |
| M6-PX r5 | `8f41dd2` | R4-01, R4-05 **CLOSED**; R4-02, R4-04 PARTIALLY; R4-03 NOT CLOSED | R2-01 to R2-04, see the M6-PX r5/r6 report |

Round-2 output SHA-256 (private):
- IMP `dbb46851…b691`;
- B-2 `1933f835…4815`;
- T46 `9c48fc9c…719a`;
- W-R7 `c1a09e1a…2414`;
- M6-PX `9c2e3b0a…ebfc`.

### 8.1 Author corrections after round 2 (not reviewed in S10)

Code commit `2aba0256e94812acbf2b06638dcbe0bbbda3272c`. The runtime change is `service/principal/broker.py`; everything else is a test, probe or launcher.

| Finding | Correction | Evidence |
|---|---|---|
| IMP NEW-1 residual | `run()` hands `_start_before` a factory, `lambda: operation(conn)`. The operation object is created only inside the guarded step, after the `now < D` check, so at D nothing of the operation runs | `R2_NEW1` test: the clock is set to D between scheduling and the guarded step, and the operation is never invoked, with a positive control. RED on `6bf55a6`: the NEW-1 test fails and two tests error, because `abandoned_live` is missing |
| IMP R2-1 / R2-2 | `_abandon(task)` cancels, tracks and drains an abandoned task (`abandoned_live()`); `_within` uses it on timeout or cancellation | `R2_Abandoned` test on a persistent loop: three cancellation-resistant setups, the broker call bounded, close called once, abandoned tasks tracked and drained to 0 |
| IMP R2-3 / NEW-3 | T39 phase 2 compares the mounted rows with `git ls-tree` of the recorded commit (`expected_source_blobs`), requires well-formed ids and requires containers started by image id. Phase 1 starts its containers by image id | provenance tests: a fabricated listing and a malformed id, both accepted by the `6bf55a6` code, are now refused. On the host, the listing equals `git ls-tree` (13 rows) |
| IMP R2-4 | the complete phase-1 result, with its provenance object, is retained | T39 phase 1 on s10b (§6.1) |
| B-2 R2-01 / NB2-01 / NB2-03 | the probe scans the service sources (`/app/service`) as loaded sources, so the caller gates see application code. The 47 attribute imports are pinned (`attribute_import_unreviewed`, `attribute_import_stale`) | end-to-end control: a copied service tree with an added module calling `subprocess.run` fails `gate:no_process_api_callers`; reviewed-set drift fails both ways |
| B-2 R2-02 / R2-03 | new runner `s10r2_checks.sh` (private launcher): exit codes and probe verdicts are accumulated and the run exits 1 on any failure. The archived tree is verified against the commit's `git ls-tree` before and after the checks; a variant may differ only in its declared edits. Each sidecar records the commit, the service tree, the listing hash and the SHA-256 of every mounted input | s10b: AGGREGATE PASS. Negative control s10vpy (CPython 3.14.11 variant): AGGREGATE FAIL, exit 1, on B-2. The runner's first version misread the unittest `-v` flag as a mount and used the wrong verdict key; that run is kept, and the corrected rerun is `checks_r2b` |
| T46 R2-1 | the reproduction test rebuilds the comparison from the serialized artifact, checks the root hash, compares with the live diff, and runs per-section omission controls | `test_db_t46_s10.py` GREEN (15 tests) |
| T46 R2-2 / S9-N1 | privilege targets are matched signature-exactly (exactly one routine). The runner DDL is bound to `database/local.py`: LF hash equal to the fixture's source hash, and the cited constant equal by AST | same; compose mounts `database/local.py` read-only |

GREEN in mount mode on s10a: S10 suites 113 OK, B-2 24 OK, T46 S10 15 OK.

## 9. Per-finding reconciliation (the 26 findings of the original review)

Vocabulary used in the status column:
- **AUTHOR-VERIFIED**: corrected and verified by the author.
- **R1/R2**: the round-1 and round-2 verdicts of the author-commissioned non-author model. They are not independent.
- **INDEPENDENT CLOSURE PENDING**: no qualified independent verdict yet.

No finding is independently closed, Owner-approved or merged.

| ID | Reviewed SHA | Correction SHA(s) | Test evidence | R1 verdict | R2 verdict | Status |
|---|---|---|---|---|---|---|
| BE-1 AD-4 budget ordering | `b844061` | `54be518` | S9 tests; s10a full suite | CLOSED | — | AUTHOR-VERIFIED; INDEPENDENT CLOSURE PENDING |
| BE-2 broker after D | `b844061` | `54be518`, `2411024` (NEW-1/2), `2aba025` | RED → GREEN in both rounds; s10b full suite | PARTIALLY CLOSED | NEW-1 NOT CLOSED; NEW-2 PARTIALLY; R2-1, R2-2 → `2aba025` | INDEPENDENT CLOSURE PENDING |
| BE-3 PH-8/PH-10 on expiry | `b844061` | `54be518` | S9 tests; s10a full suite | CLOSED | — | INDEPENDENT CLOSURE PENDING |
| BE-4 AT-16 terminal retention | `b844061` | `54be518` | S9 tests; s10a full suite | CLOSED | — | INDEPENDENT CLOSURE PENDING |
| BE-5 M7 start-up value | `b844061` | `54be518` | static start-up 17 OK | CLOSED | — | INDEPENDENT CLOSURE PENDING |
| BE-6 T39 scope | `b844061` | `54be518`, `4bee6a8`, `2411024`, `6bf55a6`, `2aba025` | T39 phases 1 and 2 on s10b with commit-bound provenance | PARTIALLY CLOSED | NEW-3 PARTIALLY; R2-3, R2-4 → `2aba025` | INDEPENDENT CLOSURE PENDING |
| BE-A1 residual oracle gaps | `b844061` | `54be518` | A1 residual tests; mutation 8/8 | CLOSED | — | INDEPENDENT CLOSURE PENDING |
| B2-1 exact-image non-FIPS | s8b images | `54be518`; s10a identity binding | non-FIPS by image id | PARTIALLY CLOSED | NB2-04 CLOSED | INDEPENDENT CLOSURE PENDING |
| B2-2 closure scan | `b844061` | `54be518`, `2411024`, `2aba025` | probe `ok` with service sources; controls incl. the service caller | NOT CLOSED | NB2-01 PARTIALLY; NB2-02 CLOSED; NB2-03 NOT CLOSED; R2-01 → `2aba025` | INDEPENDENT CLOSURE PENDING |
| B2-3 dated re-verification | — | §7 matrix | variants s10vpy/s10val/s10vboth | CANNOT VERIFY | — | OWNER DECISION REQUIRED (pins) |
| B2-4 fresh image bindings | — | s10 build/identity/check launchers (NB2-04) | identity ok; parity exact | PARTIALLY CLOSED | NB2-04 CLOSED; R2-02, R2-03 → `s10r2_checks.sh` | INDEPENDENT CLOSURE PENDING |
| T46-1 exact prefix oracle | `b844061` | `54be518`, `2411024`, `2aba025` | all prefixes equal; 10 controls | PARTIALLY CLOSED | S9-N1 PARTIALLY; S9-N3 CANNOT VERIFY; R2-1 → `2aba025` | INDEPENDENT CLOSURE PENDING; T46 acceptance OWNER DECISION REQUIRED |
| T46-2 array ACL attribution | `b844061` | `54be518`, `2411024`, `2aba025` | element ACL provenance; rolled-back control | PARTIALLY CLOSED | S9-N4 CANNOT VERIFY; R2-2 → `2aba025` | INDEPENDENT CLOSURE PENDING |
| C-PUBLIC-H | — | — | — | — | — | BLOCKED |
| M6-1 condition 3 vs M5/M10 | `16fae18` | r4 `7a724b2`/`b8e8f2b`, r5 `8f41dd2`, r6 `25fe844` | `m6px-r5`, `m6px-r6` | PARTIALLY CLOSED | R4-01 CLOSED; R4-04 PARTIALLY; R2-03 → r6 `25fe844` | INDEPENDENT CLOSURE PENDING |
| M6-2 dependency evidence | `16fae18` | r4, r5 `8f41dd2`, r6 `25fe844` | `m6px-r6` (fail-closed), `m6px-r6-grammar` | PARTIALLY CLOSED | R4-02 PARTIALLY; R4-03 NOT CLOSED; R4-05 CLOSED; R2-01, R2-02, R2-04 → r6 | INDEPENDENT CLOSURE PENDING |
| M6-3 effectivity | `16fae18` | r4 | — | CLOSED | — | INDEPENDENT CLOSURE PENDING |
| M6-4 NC-9..20 unrun | `16fae18` | r4 spec; S10 author-run controls | M6-PX r6 controls: 20 fail as specified (`m6px-r6-nc`, NC-2 rerun) | CLOSED (spec) | — | OPEN by design until effective; author-run evidence only |
| Raw M6 at 005/006 | — | — | — | — | — | OWNER DECISION REQUIRED (CONTRACT-OPEN) |
| W7-1 WAL coverage | `bf7e9bc` | r9, r10 `553ae97`, r11 `bb89973` | experiment record | PARTIALLY CLOSED | R9-N5 CLOSED; R2-02 (P16) → r11 `bb89973` | BLOCKED (OD-W7-3) |
| W7-2 authority / Route B | `bf7e9bc` | r9, r10, r11 | — | NOT CLOSED | R9-N1, R9-N2 PARTIALLY; R2-01 → r11 | BLOCKED (OD-W7-3, OD-W7-7; C-PROV) |
| W7-3 recovery / deadlines | `bf7e9bc` | r9, r10, r11 | — | PARTIALLY CLOSED | no new finding | INDEPENDENT CLOSURE PENDING |
| W7-4 clause/oracle synchronization | `bf7e9bc` | r9, r10, r11 | — | NOT CLOSED | R9-N3 CLOSED; R9-N4 PARTIALLY; R2-03, R2-04 → r11 | INDEPENDENT CLOSURE PENDING |
| W7-5 PB-2/PB-3 operational | `bf7e9bc` | r9, r10, r11 | — | PARTIALLY CLOSED | R9-N6 CLOSED | BLOCKED (OD-W7-4, OD-W7-5; C-PROV) |
| PR42-1 validator wording | `8fbaee1` | `e4d2d90` | validator: published and local error sets identical (57) | CLOSED | — | INDEPENDENT CLOSURE PENDING (non-independent ACCEPT) |
| PR42-2 line-count erratum | `8fbaee1` | — | preserved | CLOSED | — | no action |

## 10. S9 errata (the S9 records are not edited)

1. **T39 count.** The S9 report's "308 sensitive values + issuer tokens" should read "308 sensitive values, issuer tokens included" (`t39_stack.py` adds the tokens before counting).
2. **Distribution count.** The S9 report's "20 distributions" should read "21 installed distributions, pip included".
3. **T46 coverage.** The S9 T46 oracle covered prefixes 001–009, not "runner, 001–009". The S10 oracle adds the runner prefix.
4. **Image identity.** S9 called Docker image ids "OCI index digests" without showing it. `s10_identity.py` now demonstrates it: the id equals the saved index digest, which resolves to the platform manifest.
5. **Test-only claim.** The S9 claim that `4bee6a8` is test-only is now shown per commit: it changes only `service/tests/t39_stack.py` and `service/tests/test_s9_t39_stack_detectors.py`.

## 11. Gate status

- U03 implementation acceptance: **BLOCKED**. Every finding remains INDEPENDENT CLOSURE PENDING or Owner-gated. The post-round-2 corrections (§8.1) are author-verified only and were not reviewed in S10.
- B-2 and B-3: not promoted.
- T46: NOT PASSED. C-PUBLIC-H: BLOCKED. C-PROV: unchanged.
- Raw M6: CONTRACT-OPEN (M6-PX PROPOSED r6). W-R7: PROPOSED r11, BLOCKED.
- U05, U06, U07: not authorized.
- Migrations 001–008: unchanged. No receipt was modified.

## 12. Git and publication

| Scope | Branch | Local head (full SHA) | Remote | Status |
|---|---|---|---|---|
| IMP-APP-01 | `feat/p30-u03-disposable-principal` | code `2aba0256e94812acbf2b06638dcbe0bbbda3272c`; the S10 records commit follows it | none | LOCAL_ONLY |
| W-R7 | `plan/p30-u03-wr7-standalone` | `bca729af16f692dcc07c1df4aee972ffdadc93f3` | none | LOCAL_ONLY |
| M6-PX | `plan/p30-u03-m6-prefix-exception` | `bca980ad59a644ecfe9e2a58c495910d87289df8` | none | LOCAL_ONLY |
| PR #42 records | `docs/dpt-plan-011-a1-core-post-merge` | `e4d2d90f6bac25a22188691a3b31bde21fb478bc` | `ebab200` (Draft PR #42) | LOCAL_ONLY (unchanged in S10) |

The only GitHub identity on the machine is the Owner's cached account. S10 grants no authority to use it, and no agent identity exists. Result: `NOT_PUSHED` / `PR_NOT_CREATED` / `AGENT_CREDENTIAL_REQUIRED`. The request is [[2026-12-20_S10_Publication_Authorization_Packet]].

## 13. Evidence (private, by SHA-256)

| Item | SHA-256 |
|---|---|
| Original consolidated review (preserved) | `7a59248dfd76fb91f9cc4c480f52c86f48704b4a9a874b3ea8b13893b95cd7fb` |
| Round-1 review outputs: IMP, B-2, T46, W-R7, M6-PX, PR #42 | `ba8c798e…1904`, `e9524395…7814`, `0dccfca3…3e3a`, `fc72808e…50df`, `0e62ff64…14fa7`, `d3d315ea…fbda1` |
| Round-2 review outputs: IMP, B-2, T46, W-R7, M6-PX | `dbb46851…b691`, `1933f835…4815`, `9c48fc9c…719a`, `c1a09e1a…2414`, `9c2e3b0a…ebfc` |
| Dependency decision matrix | `6dd76ced4b1880d467ed43540cd93b08f24deffa1fd69f5891ba8864ef1d4869` |
| s10a full-suite log | `60717bf3423207e607ef5ab3922b6247d27b0304c6e046eac524845497989916` |
| s10vboth full-suite log (combined variant) | `ee77f9440b329c8d8154949d49a7bcc18b8b6307cdef0020bf1768d0382cbb09` |
| T39 on s10a: phase 1 driver output, phase 2 stack output | `bec0ee09…0779`, `801078bf…b016` |
| Round-2 RED and GREEN logs | `8f0a2693…e152`, `5094beff…e7e` |
| Round-2 GREEN, B-2 and T46 S10 | `d1b93d03…9e9e`, `7101fe9a…5729` |
| s10b fail-closed checks: aggregate; s10vpy negative control aggregate | `f25d6cdb…b224`, `c6f55f4f…7b63` |
| Check runner and tree verifier | `9275c816…1cc6e`, `39608c7b…364b` |
| Mutation output (s10a and s10b, identical) | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` |
| s10b full-suite log | `89c663ca82a7ec158448227770661a67727d6496faba9eb198e07ba1b47174f7` |
| T39 on s10b: phase 1 driver output and running-container record; phase 2 stack output and record | `e306d524…a77d`, `26235ddd…2992`; `801078bf…b016`, `b84d4eb3…b7a6` |

## 14. Tool use

- **Codex CLI 0.144.6:** read-only, ephemeral and bundle-based, for the two review rounds.
- **Docker:** disposable images and PostgreSQL 16.16 clusters, `--network none` for the database runs.
- **Registry metadata:** public reads with `docker buildx imagetools inspect`.
- **Public upstream data:** PyPI, GHSA/OSV, python.org and Keycloak releases, retrieved with `curl`.

Two web-fetch subagent calls were refused by the auto-mode check, because a context hook rewrote their prompts. They were not retried; `curl` to the public APIs was used instead. No credential or account was used, and no production system was touched.
