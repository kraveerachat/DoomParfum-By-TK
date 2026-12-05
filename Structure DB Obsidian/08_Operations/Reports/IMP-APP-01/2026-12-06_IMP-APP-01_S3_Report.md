---
id: IMP-APP-01-S3-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S3: implementation closure and bounded amendment preparation

PUBLIC_SAFE. Full execution report of session S3. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Summary: [[2026-12-06_IMP-APP-01_S3_Summary]]. Review handoff: [[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]]. Earlier reports ([[2026-12-04_IMP-APP-01_S1_Report]], [[2026-12-05_IMP-APP-01_S2_Report]]) are unchanged.

## Authority

- **Instruction.** Owner instruction "IMP-APP-01 S3: Implementation Closure and Bounded Amendment Preparation" (chat, 2026-12-06).
- **Intake.** The implementation work is class **A** (same task, branch and future PR). The D2/D3 normative corrections are class **C**: a separate docs-only Planning Amendment worktree from verified `main`.
- **Permissions:**
  - YES: implementation (existing U03 scope), local Git checkpoints, Obsidian, disposable test operations, private evidence retention.
  - NO: live database, push, PR, merge, production mutation.
- **Governing documents (Git LF SHA-256, re-verified in S3):**
  - U03 r7 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076`
  - SUS-1 r8 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62`
  - Stack ADR r4 `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380`
  - first-slice ADR (POST30-READ-1, frozen) `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5`
  - Register r9 `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def`

  The Windows working copies differ only by CRLF conversion (`core.autocrlf=true`); the committed bytes match.

## TOOL DECISION / EXECUTION

- **Tools used:** Claude Code (`claude-opus-5-5`) with its native file and search tools, Git, Docker Desktop and Compose (disposable `dpt-u03-*` projects only), Python 3.14 in the project images, the workstation Python for `database/validate_docs.py`, and context-mode for large outputs.
- **Not used:** frontend design tools (no UI work), external MCP services, and network fetches other than the PostgreSQL REL_16_16 source files.
- **No changes to the environment:** nothing installed, no configuration or hook changed, no credentials or paid service used.

## 1. Starting state

HEAD `934b82171005f924c758f5a589bbe25140444011`, clean, ancestor of `origin/main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` (verified with `git ls-remote`; the local `main` ref is stale and was not used). The S3 opening commit `23251d3` recorded the exact intended filenames before any edit (task note, S3 section). Docker Desktop was started for the session. The preview container `doomparfum-web` was observed exited right after the engine started; this is recorded only and it was not touched.

## 2. Error envelope, AT-08 and success bodies

### 2.1 Conformance to the frozen `Post30SafeError.v1`

**Finding (S3).** The S2 service emitted `{"schema": "Post30SafeError.v1", "code": …}`. That does **not** match the frozen envelope of POST30-READ-1, which is exactly `{schema: "post30.error.v1", code, message, request_ref}`: eight codes, each with its fixed message, and the frozen status mapping. The implementation was corrected; the envelope was not amended.

`service/principal/errors.py` is now the one constructor of a public error body:

- the eight frozen codes, the fixed message of each, and the status mapping 401 / 404 / 400 / 413 / 415 / 406 / 503 / 429;
- `request_ref` is 22 base64url characters from 16 random bytes, fresh per response, never logged, stored or derived from the request;
- an unknown code or a malformed `request_ref` is refused before any body exists;
- error JSON is at most 512 bytes.

`service/app.py` uses it on every failure path. Over-cap responses fall back to the frozen `temporarily_unavailable` body with no route header. The AT-04 `405` keeps its `Allow` header and the frozen `invalid_request` body.

Tests (`test_error_envelope.py`):

- `Envelope_Unit` (frozen tables exact; every code closed; `request_ref` fresh and grammatical; negative controls on the constructor and on the closed-schema oracle);
- `Envelope_App` (every failure path in the running ASGI app; rate-limited body; callback failure independent of cause; over-cap fallback);
- `SuccessBodies_Closed`.

`test_oidc_routes.py` and `test_static_startup.py` were updated to assert the frozen envelope.

### 2.2 AT-08: decision

**Compatible clarification; no amendment.** Every callback failure is HTTP 401 with the frozen `authentication_required` body and no `Set-Cookie`. The response does not vary with the internal cause: the bodies are identical apart from the fresh `request_ref` (test `test_callback_failure_independent_of_cause`, five distinct causes: no cookie, unknown cookie, bad state, empty query, provider denial). AT-20 state ownership, the budget treatment (T11) and cookie neutrality are unchanged. The frozen text says "proposed HTTP401"; using that value is compatible.

The localized browser view of AT-08 (and the AT-07 interstitial) belongs to the UI server (U07), not to this service. The service-level semantics are kept separate from that presentation. Reviewer flag: the AT-04 `405` has no row in the frozen status table (amendment §6).

### 2.3 Success bodies

Proposed in the amendment (A1-3) as the smallest exact schemas. The service emits them under PROVISIONAL names:

- `post30.session.status.v1` `{schema, active: boolean}`;
- `post30.session.end.v1` `{schema, ended: true}`;
- `post30.signin.result.v1` `{schema, completed: true, return, lang}`.

None of them carries an identifier, subject or token. `SuccessBodies_Closed` asserts the exact key sets and types.

## 3. D1 to D5

| Direction | S3 outcome |
|---|---|
| D1 | Additive record [[2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record]]: a compatible dependency patch. Only the PEP 740 attestation digest was compared; the Sigstore signature was **not** cryptographically verified. `test_installed_set_equals_lock` run with the lock mounted read-only: OK in the test and runtime images. |
| D2 | **No supported configuration avoids the subprocess.** psycopg 3.3.9 selects its implementation with `PSYCOPG_IMPL` (`c`, `binary`, `python`). `c` and `binary` need `psycopg_c` or `psycopg_binary`, which are not installed and are not in the ADR r4 closure. The `python` implementation's Linux libpq lookup always calls `ctypes.util.find_library("pq")`, which runs `/sbin/ldconfig -p`. Adding a binary wheel would itself be a dependency change outside the accepted closure. The exact bounded exception **E-SUB-1** is in the amendment (A1-1). B-2 stays VERIFIED WITH CONDITIONS until the Owner decides. |
| D3 | The S2 bound was **re-examined against the PostgreSQL 16.16 source and withdrawn** (§4). The W-R7 correction **A1-2** (startup-set drain, fail-closed) is in the amendment. No live procedure was run, and the binding stays disabled whenever R7 is not established. |
| D4 | Timeouts retained as accepted (observations in the full run, `d4_timeouts.json`). |
| D5 | The T46 candidate is bound to its inputs and a review packet is written: [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]]. Live content = candidate `9e902bad…1d73b` in the disposable database. **T46 is not passed; C-PUBLIC-H stays BLOCKED.** |

## 4. D3: W-R7 against the actual PostgreSQL behaviour

Source files from REL_16_16, with SHA-256: `timeout.c` `cc0b9f33…a497a`, `pgsleep.c` `dbcb70e8…6d3d4`, and the earlier `postinit.c`, `postmaster.c`, `guc_tables.c`, `postgres.c`, `miscinit.c` and `backend_status.c` (hashes in the amendment §3.2 and §4.1).

- **Normal path: bounded.** `disable_timeout()` leaves the interval timer armed, and `pg_usleep` (`nanosleep`) is not resumed after a signal. So the authentication alarm ends a client-requested `post_auth_delay` at authentication start + `authentication_timeout`. Measured: a 6 s request was established after 2.0 s.
- **Gap (a): a reduction in flight.** The backend keeps its old alarm. Reproduced: the accepted fence completed after 2.5 s, and an old-secret authentication was then **established**.
- **Gap (b): a lock wait past the alarm.** After an untimed wait on a database-object lock, `post_auth_delay` (PGC_BACKEND, up to 2147 s) runs in full. Reproduced: established 8.0 s after the lock was released, never listed while waiting, and **served after R8** under both the accepted rule and the S2 rule.
- **Correction.** A backend in startup is listed in `pg_locks` (`virtualxid`) and absent from `pg_stat_activity`. A1 records that startup set S_N at t_N. A zero check counts only once S_N has drained. A member that reports as the LOGIN is terminated. A set that does not drain within the operator budget W gives `R7_unestablished` and then quarantine.
- **Validation** (EXPERIMENTAL, `test_db_wr7_amendment.py`, run `s3wr7a`): **8/8 OK**. Under `a1` the hidden backend drained at t_N + 11.27 s, was terminated, and two zero checks followed. After R8 the old backend was refused (AdminShutdown). With W = 6 s the run failed closed with quarantine.
- **Separation.** These tests are kept apart from the accepted-contract tests and are excluded from the T47 mapping (`test_no_experimental_evidence`). The accepted-contract rotation tests (`test_db_rotation.py`) were rewritten to test the **accepted r7 rule only** (bound t_N + V_N); the S2 L + V_max wait was removed from them.

**Failure evidence preserved:**

- `s3full1` (whole suite): T08 (g) and T36 failed at their first bootstrap. `DbAdmission` runs earlier in the same disposable cluster and leaves its operator-provisioned LOGINs in the group, and the integrated module's approved set held only its own LOGINs. So the broker correctly refused admission (`group_members`, U03-T01). Test-isolation defect: the module now seeds its approved set with the group's members at class start, using the broker's own membership query. The broker is unchanged. Verified in `s3ord1` (same order) and `s3full2`. Log `6c18ba2e…8cb4`.
- `s3a1it1`, the first S3 design: the premise that the delay simply outlives the alarm was falsified, which led to the redesign. Observations `877e65c1…1ade`.
- `s3db2`: 4 errors in the redesigned module from a test-harness defect (a duplicated `autocommit` argument), corrected with an explicit `BEGIN` / `ROLLBACK`. Log `d724850a…6fe4`. The same run's T36 failure (`before_R1` not admissible, because the broker refused group members the test had not approved) was corrected in the test and verified in `s3t36b` and `s3t36c`.

## 5. Closed PARTIAL tests

| Test | S3 evidence |
|---|---|
| **T08 (g)** another subject stays active throughout | `test_db_integrated.Integrated.test_T08g_other_subject_unaffected_through_R1_to_R8`: a second subject is checked admissible at every step R1 (a) to R8 (c) of the first subject's rotation, in a live service stack (activation manager, authority and broker) on the disposable database |
| **T36** restart at every boundary | `test_db_integrated.Integrated.test_T36_restart_at_every_boundary`: a fresh stack is booted at each boundary. Results: `before_R1` admissible; `R1a_before_R1b` bootstrap_failed; `after_R1b` … `R8b_before_R8c` disabled_record; `during_R6_active_record_out_of_step` mismatch; `stale_generation_1_mount` bootstrap_failed; `after_R8c` admissible |
| **T45** remaining cases | `test_db_rotation.T45_Procedure`: (f) version change without R5 refused; (g) R8 bound exceeded leads to quarantine; (h) restore of database + mount leads to quarantine of both logins, generations 1 and 2 refused and generation 3 accepted; (i) interrupted initial R8; plus (a) to (e) re-run under the accepted rule |
| **T47** one-to-one | `test_t47_traceability`: every row of I-PUB P-1 to P-15, I-ROT R-a to R-r, I-AUTH A-1 to A-20 and I-ADM F-1 to F-8 (**61**) maps to named, existing tests; none is experimental. New: `test_t47_iauth` (A-1 to A-20, 20 tests) and `test_t47_irot` (R-c, R-m, R-q). R-s exists only in the proposed amendment and is not mapped |

**Mutation controls (S3), all killed:**

| Mutation | Failing tests |
|---|---|
| M1 old envelope restored | 18 |
| M2 fixed `request_ref` | 2 |
| M3 T4 not burned | 4 |
| M4 T2a without supersede (A-17) | 1 |
| M5 a T47 row removed | 1 |
| M6 reload without revoke (R-m) | 1 |

## 6. H1 recheck (H1-1 to H1-7)

| Item | S3 |
|---|---|
| H1-1 one deadline | unchanged code path; D = admission + 4000 ms shared by every back-channel step |
| H1-2 no DNS / pinned CA | unchanged; cases 01, 22 to 27 pass in the full run |
| H1-3 per-operation remaining time | unchanged; cases 10 to 14, 20, 21 pass |
| H1-4 two workers, slot held until return | 30, 31 pass |
| H1-5 late result discarded | 15, 40, 50 pass; acceptance is strict at D (`test_50`: at D discarded, at D − 1 ns accepted) |
| H1-6 containment measured | `s3full2`: the six deadline cases' thread return − D is 1.282 to 5.045 ms and the coroutine is ≤ 5 ms; the slot was released 9 ms after D; the fail-fast cases ended about 4 s before D; all ≤ 250 ms |
| H1-7 blocker rule | not triggered |

**The S1 overrun versus the S2 bound.**

- **What S1 measured.** The worker thread returned at most **5.269 ms after D**. That is an observation of when a blocked socket operation actually returns once its per-operation timeout fires. It is not a grace period, and no result is accepted after D (H1-5).
- **What the S2 constant is.** `THREAD_GRANULARITY_MS = 250` bounds **resource containment only** (H1-6): how long a worker slot may remain occupied after D before the test fails. It was set as a ceiling well above the measurement to absorb scheduler and TLS-close jitter on a loaded host. It never extends acceptance.
- **What S3 measured.** In `s3full2` the worker threads of the six deadline cases returned 1.282 to 5.045 ms after D (S1: ≤ 5.269 ms), and the cancelled slot was released 9 ms after D. The measurement is stable across S1 and S3 and far inside the 250 ms containment bound. Acceptance stayed strict at D (`test_50` passed). No H1a handoff is needed.

## 7. Test runs

Images (local, disposable tags):

- test `dpt-u03-svc:s3-test` `sha256:c9314710063f61f0da67f69e88fc412173c09e8e0d50230e420b5f769dee6a64`;
- runtime `dpt-u03-svc:s3-runtime` `sha256:66d3e8f27cbf8fd903bc6dd28937a8c7ebdc80be46abddeffcc90cf2889a41d1`.

These are the final builds after the integrated-test fix, used by `s3full2`, T29 and T39; the first S3 builds (test `877592f3…7f74`, runtime `bf54158e…5dc7`) were used by `s3full1`. The 12 changed files inside the final test image were byte-compared with the committed tree: equal.

Both are built from `python:3.14.10-slim-trixie@sha256:f57c4c23…0604`. The database is `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`. Lock (Git LF) `0a4fe0d6973eefb3a746054be572709461d0a152e0877210614885922f3a62f7`. The S1 and S2 images are kept.

| Run | Scope | Result | Evidence (SHA-256) |
|---|---|---|---|
| offline1 | every suite without the database (S2 test image with the worktree mounted read-only) | 236 run, OK, 57 skipped (56 database tests and `test_installed_set_equals_lock`) | kept privately |
| lock check | `test_installed_set_equals_lock` with the lock mounted read-only, S2 test and runtime images | OK, OK | kept privately |
| mutations M1 to M6 | one defect at a time | all killed (§5) | kept privately |
| `s3a1it1` | first amendment module design | premise falsified (failure kept) | `877e65c1…1ade` (observations) |
| `s3db2` | rotation, integrated, inventory, IV-1, T46 and amendment modules | 31 run: rotation, inventory, IV-1 and T08 (g) OK; T36 1 failure (test defect); amendment module 4 errors (harness defect) | `d724850a…6fe4` |
| `s3t36a` / `s3t36b` / `s3t36c` | integrated module, fix iteration | a: 1 failure (same defect); b and c: OK | kept privately |
| `s3wr7a` | amendment module (EXPERIMENTAL) | **8 run, OK**, 712 s | `85ec9935…c123` |
| `s3full1` | whole suite, first S3 build (test `sha256:877592f3…7f74`) | **236 run, 2 failed, 1 skipped (exit 1)**, 820 s: T08 (g) and T36 (test-isolation defect, below) | `6c18ba2e7aa221cfe13d4ccabe3fb0c1500b12227f3ef4bab5083930158d9cb4` |
| `s3ord1` | admission, integrated, inventory and IV-1 modules in full-suite order, fix mounted | 33 run, OK | kept privately |
| **`s3full2`** | **whole suite, final code, S3 test image (no mount)** | **236 run, 235 passed, 1 skipped, 0 failed (exit 0)**, 824.6 s | `e811416c1fba250a55e9c90d9416187b10651bb7379ffb920bcfcae05e96d45a` |
| T29 | probe in the S3 runtime image | PASS, 12 checks, 0 failures (output byte-identical to the S2 record) | `4c9572c3b7c75ab3a1229fbed9294e9d8775e7a1ce94cfbb6da22595b1db2a9d` |
| T39 | running S3 runtime container | PASS; statuses 200, 401, 401, 400, 303, 405, 405, 400, 404; stdout, stderr and the persisted json log hold only DG-1 lines; log policy json-file / 1m / 2; 0 resources left | `1d403e06a2ebdf92c1a4810566b3276c8595d8bb97d8e11d69a682159ef00562` |

**The one skipped test.** `test_installed_set_equals_lock` skips in a normal run because the images do not contain `requirements.lock`, and it says so in its skip message. It was run separately with the lock mounted read-only and passed in both images. The build itself installs with `--require-hashes --no-deps --only-binary=:all:` and runs `pip check`.

## 8. Traceability delta (against the S2 matrix, report §5)

| ID | S2 | S3 |
|---|---|---|
| T08 | PARTIAL | **PASS** ((g) added, §5) |
| T15, T28, T40 | PASS | PASS, now with the frozen envelope (§2) |
| T36 | PARTIAL | **PASS** (integrated restart at every boundary) |
| T45 | PARTIAL | **PASS** (cases f to i added; accepted rule only) |
| T46 | CANDIDATE | **CANDIDATE**, bound, review packet written; not passed |
| T47 | PARTIAL | **PASS** (61 rows one-to-one, checked by test) |

Every other row is unchanged from S2 and was re-run in `s3full2`. No row is an acceptance.

## 9. File manifest reconciliation

- **Code checkpoint, all pre-listed in the S3 opening commit:**
  - modified: `service/principal/errors.py`, `service/app.py`, `service/tests/support/operator.py`, `service/tests/test_db_rotation.py`, `service/tests/test_oidc_routes.py`, `service/tests/test_static_startup.py`;
  - new: `service/tests/test_error_envelope.py`, `test_db_integrated.py`, `test_db_wr7_amendment.py`, `test_t47_iauth.py`, `test_t47_irot.py`, `test_t47_traceability.py`.

  Nothing outside the list changed.
- **`operator.py` changes:**
  - the A1 rule (`a1`) beside the accepted rule (`r7`) and the S2 rule (`d3_s2`);
  - an `admin_db` parameter, so the experimental module's administrative connections do not touch the application database while it is locked;
  - ledger file handles are now closed (two `ResourceWarning`s in `s3db2`; none in `s3wr7a`).
- **`test_db_wr7_amendment.py`** was redesigned after `s3a1it1` (§4).
- **`test_db_integrated.py`** seeds its approved set from the existing group members after `s3full1` (§4).
- **S2 reconciliation** (recorded in the S3 opening): `principal/session.py` and `principal/activation.py` changed in S2 without being listed at file level. They lie inside the S1-authorized `service/principal/` boundary.
- **Unchanged:** migrations 001 to 009 (001 to 008 identical to `main`), `web/`, `matching_math/`, ETL and media tooling, data, accepted and frozen documents, receipts, and every S1/S2 record.

## 10. Amendment A1 (separate worktree)

Branch `plan/p30-u03-amendment-a1` from `31fe9ab`, local commit `080706f`, 5 files, docs only: `Post_PR30_U03_Amendment_A1` (on that branch). It contains:

- A1-1 E-SUB-1;
- A1-2 W-R7 (A1) with the affected U03 r7 clauses (R7 row, E18, R-l, R-r, new R-s, T45, T47 = 62 rows);
- A1-3 the success bodies;
- AT-08 and D1 recorded as compatible;
- proposed Owner dispositions;
- an unpublished Draft PR description.

`validate_docs.py` gave baseline-equivalent results: 35 errors = 33 pre-existing unresolved `.json` wiki links in the touched logs and task note + the 2 baseline stale-evidence entries. The amendment itself has no errors; no secret candidates; the owner-decision and historical-hash checks are unchanged. `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

## 11. Private retention

- **Where.** The S3 evidence is in the Owner's private vault, outside every Git repository, in the IMP-APP-01 area beside the S1 and S2 sets. The path is recorded only in the Owner's private records.
- **How it was copied.** 227 files went into a new S3 folder; nothing existing was overwritten, which was checked before copying. Every copy was hashed against its source.
- **Manifest.** The SHA-256 manifest (`S3_SHA256SUMS.txt`) was written and verified with `sha256sum -c`. Manifest SHA-256 `5770bba1d0d7195ca18fba15047f2da144ff9d98cd2b050f562e0af7f54c798f`.
- **Contents:**
  - every S3 run directory, including the failing runs `s3a1it1`, `s3db2`, `s3t36a` and `s3full1`;
  - the offline log;
  - the six mutation logs;
  - the PostgreSQL source files;
  - the build and validation outputs;
  - the T46 classification.
- **Secrets.** Generated secrets were throw-away synthetic values inside disposable containers; none appears in any public record.

## 12. Checkpoints

Branch `feat/p30-u03-disposable-principal`, local only:

- `934b821` (S2 records);
- `23251d3` (S3 opening, manifest);
- **`13716b948ed267b36648f5acc31b799ca396ec29`** (S3 code: the tree `s3full2`, T29 and T39 ran on);
- the S3 records commit (this report; see `git log`).

Nothing is pushed.

## 13. Remaining blockers

1. **Non-author review** of the branch and of Amendment A1 ([[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]]). The author cannot accept its own work.
2. **Owner dispositions** on A1-1 (E-SUB-1 → B-2), A1-2 (W-R7; W fixed at C-PROV) and A1-3 (schema names).
3. **T46 review**; C-PUBLIC-H BLOCKED until then.
4. **Publication**, which needs a separate authorization: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

## 14. Gates (unchanged)

C-PUBLIC-H BLOCKED; C-REVAL, D-KC-C, D-TLS, C-PROV; U05 gates; U06 NOT DEMONSTRATED; UP-G1 BLOCKED; LR-08-B pending; all U01 gates; G-IND NOT SATISFIED; Q-F PENDING; U01 BatchA unauthorized; U01 acceptance 0/169. No receipt written (one immutable receipt per task, at acceptance only).
