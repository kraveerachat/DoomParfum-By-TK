---
id: IMP-APP-01-S6-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, application, p30-u03, remediation, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S6: split amendment delivery and focused closure

PUBLIC_SAFE. Author report for S6, the Owner-instructed remediation of the S5 focused independent delta review.
- Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].
- Review record and finding tracker: [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]].
- Handoff: [[2026-12-14_IMP-APP-01_S6_Review_Handoff]].
- Summary: [[2026-12-14_IMP-APP-01_S6_Summary]].

**Verdict: still BLOCKED.** Nothing in this report closes a finding. Author verification is not independent acceptance.

## 1. Authority and permissions

The Owner's S6 instruction authorized:
- local Git writes, plus one new local docs branch for the standalone amendment;
- Obsidian writes;
- implementation inside the existing accepted disposable scope;
- disposable test operations and private evidence retention.

It did **not** authorize push, PR creation, merge, live database access or production mutation. None of those happened. Stale local `main` was not used: origin `main` was verified at `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` before branching.

Intended filenames were recorded privately in every worktree **before** its first edit. One erratum was also recorded before its file was edited: the T39 driver path is `service/tests/t39_driver.py`. Each disposable run used its own immutable, read-only copy of the launch template, and no launcher was edited while a run was active.

## 2. Scopes and outcomes

| Scope | Branch | Local commit(s) | Outcome |
|---|---|---|---|
| A: standalone docs-only amendment A1-core (A1-1, A1-3, AT-04-M1) | `plan/p30-u03-a1-core` (from `31fe9ab`) | `d21dcb8809c99448b6864014f5799801d72f27e5` | PROPOSED; publication candidate awaiting exact-scope independent review and the Owner's publication authorization |
| B: A1 W-R7 continuity (B1) and recovery order (B2) | `plan/p30-u03-amendment-a1` | `8e7cf885a869f152857949a2058790e6a304487c` | **BLOCKED**; Owner design decision requested (no speculative revision) |
| C: callback publication, T11/T15/T36/T39, T46 | `feat/p30-u03-disposable-principal` | code `82683c05bb0c87edd9c89bb8db73ba483b588d88`, then the test-only fix `7b8eb851c5ed0c20722aa6e57aff88304a122d81` (§9.1); records: the child of `7b8eb85` (see `git log`) | Remediated pending review; T36 open; T46 BLOCKED |

## 3. Review import

The S5 focused independent delta review (Codex, continuing reviewer) was verified at session start and again before import: 29,762 bytes, SHA-256 `440242c8…589c`. It is held unmodified in private, and its sanitized record is [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]]. **R1-a is CLOSED by the reviewer**, and its evidence is preserved. All other blockers are preserved.

## 4. Scope A: A1-core (summary)

Full detail is in `Post_PR30_U03_Amendment_A1_Core` and its review handoff, on the A1-core branch.
- **History:** one commit on `main` `31fe9ab`, with 4 files added and 4 modified, append-only.
- **Contents:**
  - A1-1 (E-SUB-1, 1,996 bytes, `5ab2f332…2030`);
  - A1-3 (1,305 bytes, `f5191083…da21`);
  - AT-04-M1 r3 (1,164 bytes, `8989c27a…d65d013`).

  Each was verified byte-equal to the A1 r3 blob `4d0b9336…92a2`.
- **Untouched:** the five accepted inputs (U03 r7, SUS-1 r8, ADR r4, the first-slice ADR, the Register).
- **Excluded:** A1-2/W-R7, T45/T47, the T46 allowlist, C-PROV, C-PUBLIC-H, U01/G-IND and every operational authority.
- **Validator:** 0 new errors against the main baseline. The 36 pre-existing `.json` wiki diagnostics are in the touched logs. Secrets: 0.

## 5. Scope B: W-R7 (summary)

Full detail is in `2026-12-15_DPT-PLAN-011_A1_WR7_S6_Status_and_Owner_Decision`, on the amendment branch. PostgreSQL REL_16_16 sources and a disposable 16.16 experiment show three facts:
- role DDL fires no event triggers;
- `ALTER ROLE` takes no lock on the role object;
- the scoped non-superuser fence role cannot see `pg_authid` or its row version.

So continuous authority through R8 cannot be established within the accepted trust boundary.

A compare-and-set R8 (a) is enforceable but needs Owner trust-boundary authority. It locks the role catalogs and then checks the server incarnation, the role row version, the verifier, the memberships and the zero-backend state before `ALTER ROLE … LOGIN`.

A two-role recovery resolution (a recovery sweep plus a final fence) is compatible with the accepted recovery order and is described for review only.

The Owner decisions requested are OD-W7-1 (trust boundary for R8) and OD-W7-2 (recovery order). **A1-2 stays BLOCKED**, and T45 and the amended T47 stay pending.

## 6. Scope C1: callback publication (R2)

**Defects (S5 code `92f0d56`):**
- The handler decided "published" when it **returned** the 200 response, before the ASGI send. A failed or cancelled `http.response.start` or body send, or a 503 that replaced the success, left an issued session live with no cookie delivered.
- On disconnect the handler waited for its child without a bound. A slow-cancelling or non-cooperative child held the request open past the deadline.

**Correction (code `82683c0`, `service/app.py`):**
- **Publication owner.** The outermost `U03Service` layer now owns publication through a per-request `_Publication` record, held in the ASGI scope under `dpt.signin_publication`.
- **What counts as published.** A sign-in is published only when both sends complete:
  - `http.response.start` with status 200 and a `__Host-dpt-session=` Set-Cookie;
  - the final body.
- **Revocation.** `settle()` runs in the service's `finally`. It stops the callback control and, if a session was issued but not published, revokes **that exact session** with reason `signin_unpublished`. It is idempotent.
- **Callback wait.** The callback waits for the child and for the disconnect watcher together, bounded by the remaining deadline plus the drain allowance. A known disconnect wins over a finished child, because the server's send succeeds silently after a disconnect.
- **Failure handling.** A cancelled child, an exception, a failed result, a lost control or overrunning the bound all return the closed failure.
- **Drain.** The child drain stays shielded and bounded.

**RED → GREEN.** The new `test_s6_callback_publication` has 9 tests in two classes:
- `S6_PublicationBoundary`: failed start send, cancellation during the start send, cancellation during the body send, a 200 replaced by 503, a completed send (control), and only-the-issued-session;
- `S6_BoundedDisconnect`: a slow-cancelling child on disconnect, a cooperative disconnect (control), and a deadline with a non-cooperative child.

| Run | Image / mount | Result | Log SHA-256 |
|---|---|---|---|
| `c1-red` | S5 code | 9 run, **7 failures** (all behavioural), 0 errors, 2 controls OK | `bbd105df…db1d4` |
| `c1-green` | S6 code (mounted) | 9 run, OK | `696e8aa4…d7` |
| `c1-nodb-regress` | S6 code, 15 no-DB modules (mounted) | 213 run, OK, 1 skip | `b243ec8c…2d375` |

**Recorded measurements and qualifications:**
- **Slow disconnect on S5 code:** the request was held 0.602 s against a 0.3 s bound.
- **Deadline case on S5 code:** the wait was 0.747 s against a 0.4 s bound.
- **Frozen-clock artifact:** the S5 deadline case also returned 200 only because the test clock was frozen. With a real clock the strict issuance-deadline check refuses issuance. The genuine defect was the unbounded wait.
- **No force-stop:** `asyncio` cannot force a non-cooperative child to stop. The bound limits the **response**, and the child's later result is refused because its control is no longer live.

## 7. Scope C2: acceptance coverage (R6)

### 7.1 T11: exact per-prefix G1 comparison (`test_db_s6_t11_prefixes`)

The test measures M1–M13 for both G and L at every migration prefix 001–009 (sub-queries M2 members/closure/db-owner, M4 usage/create, M6 raw/reachable, M8 languages/trusted, M11 ACL dependencies, M13 policies/force).

Expected values are written from the contract text, not from observation:
- L connection limit 9;
- `dpt_guard` USAGE and `principal_id()` only from 009;
- languages {c, internal, plpgsql, sql}, of which trusted {plpgsql, sql};
- G ACL dependencies [pg_namespace, pg_proc] at 009;
- forced-RLS counts parsed from the migration sources.

Run `s6t11c`: 4 run, OK, 1 skip.
- **Rows:** every compared row matches for G and L at 001–009.
- **Negative controls:** a mutated comparator and a scratch database with an extra GRANT are both detected.
- **CONTRACT-OPEN:** the literal raw M6 EXECUTE comparison deliberately skips, because raw and reachable differ at 005 (24) and 006 (30), with 0 reachable. This is the reviewer's intermediate raw-grant question. It needs a contract reading under ordinary governance, and S6 does not decide it.
- **Hashes:** log `82ae67aa…3922`; evidence `s6_t11_prefixes.json`.

### 7.2 T15: whole negative population and every response (`test_db_t15_sweep`)

- **Population.** It is now **derived**: every `TestCase` class with tests in `service/tests/test_*`. The 15 exclusions each carry a reason:
  - the sweep itself and its controls;
  - population fixtures and T19 rollback;
  - the W-R7 experiments;
  - the T46 suites;
  - T36 process restart, T47 traceability and T20 static imports.

  The old named list is kept and is asserted to be a subset. A population test fails on a stale exclusion.
- **Response oracle.** A response tap records every ASGI message. Every error response must have:
  - exactly the closed field set, with schema `post30.error.v1`;
  - the fixed message;
  - the mapped status, or 405 with `Allow` for `invalid_request`;
  - no Set-Cookie and no sensitive needles;
  - a 22-character base64url request reference.

  Negative controls prove that each violation is detected.
- **Run `s6t15a`:** 4 run, OK. Coverage: 51 classes, 271 tests, 216 responses, 136 error responses checked. Results: 0 capture hits, 0 oracle violations, 1 skip (the T11 CONTRACT-OPEN case). Log `3e45be5b…fb6`.

### 7.3 T39: all negative cases and the persisted log (`service/tests/t39_driver.py`)

**New cases.** There are 16 new cases:
- AT-01 Origin: missing or cross-site;
- start: query string, wrong content type, oversize body, bad return target, duplicate transaction cookie, gzip;
- callback: missing state, no transaction, error parameter, duplicate code;
- a 17 KB header (recorded only);
- session end: without a cookie, same-site;
- session with a query string (404).

**PASS now requires**, for every persisted log file, the base file and any `.N` rotations:
- the file is readable;
- 0 malformed lines;
- DG-1 shape only;
- no needles;
- persisted lines equal to stream lines.

The run on the S5 images (driver check) and the run on the S6 images both returned **PASS**: 34 cases, 25 status-asserted, 0 mismatches, one persisted file, 0 leftovers. S6 evidence: `t39_running_container.json` `d862b4b8…950f`.

### 7.4 T36: OPEN

S6 did not add separate R2/R3/R4 restart boundaries. They need a test-only step hook in the child's reload path. The interrupted-R8 restart outcomes also depend on the Scope B decision (OD-W7-2). The S5 process-restart evidence is preserved.

### 7.5 T08, T45, T47

- T08 stays CONDITIONAL; its independent case is preserved.
- T45 and the amended T47 stay AMENDMENT-DEPENDENT until an effective W-R7 amendment.
- AT-04-M1 is **not** implemented as an effective normative change before A1-core merges. The existing 405 behaviour is unchanged.

## 8. Scope C3: T46 (BLOCKED)

**Preserved:**
- the canonical inventory `153d8c734ec29269121a03aa2b1e055e2001c7caf7578692bc306f2e7c1576f2`;
- its counts: 3,237 routines; 725 types with USAGE; 613 reachable; 112 without schema USAGE; 4 languages.

**Image descriptor chain, verified offline** (`docker save` of the pinned reference, no registry access):

| Level | Media type | Digest | Size |
|---|---|---|---|
| OCI image index (the committed pin, and the local image ID under the containerd store) | `application/vnd.oci.image.index.v1+json` | `sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` | 10,237 |
| Platform manifest (linux/amd64; equals the running container's `ImageManifestDescriptor`) | `application/vnd.oci.image.manifest.v1+json` | `sha256:e8a7960781a4aeb21928aa4565124f0e469bd27e0bcc4321d8b9102145312f84` | 3,440 |
| Image config | `application/vnd.oci.image.config.v1+json` | `sha256:a026aff735540e5492c2ac4a782edd7dffa9b3b816dbda710d63b7a84f2c9b82` | 10,165 |

**Chain checks:**
- the 13 layers match the 13 config `diff_ids`;
- every blob hash matches;
- `PG_VERSION` is `16.16-1.pgdg13+1`;
- the three classes are distinct.

The chain record's SHA-256 is `3058c7c7…9a53`. The launcher now records the container's manifest descriptor in every run.

**Still missing:** an **independently bound exact built-in membership** for the allowlist. The S5 comparator still derives the built-in universe from the observed catalog. T46 stays **BLOCKED**, C-PUBLIC-H stays **BLOCKED**, and no allowlist recommendation is made.

## 9. Final image pair (S6b) and final evidence

### 9.1 Incident: T26 isolation in the first full run (`s6final`)

The first full suite on the unmounted S6 test image (code `82683c0`) finished with 319 run, **1 error**, 3 skipped, in 1,053.9 s. The log SHA-256 is `9dc0887e3f25cebb5a9b933825be15c940c4b40d4313dddaead37363552b3e28`, and 0 resources remained.
- **Error:** `test_static_startup.T21_T22_T23_T26_Startup.test_T26_single_instance`, which raised `StartupRefused` on its own first acquisition.
- **Cause, in S6's own test change:** the derived T15 population (§7.2) now includes that class. The sweep therefore runs T26 in-process first, and that run takes the process-global single-instance lock and never releases it. The real T26 run later in the same process is then refused.
- **Not affected:** the production single-instance rule.
- **Correction:** a test-only `addCleanup` that closes the lock descriptor, in commit `7b8eb85`. The filename was recorded as a private erratum before the edit.
- **RED → GREEN:** running T26 twice in one process gives `[(1,0,0),(1,1,0)]` on the S6 image and `[(1,0,0),(1,0,0)]` with the fix.
- **After the fix:** the image pair was rebuilt and the full suite re-run under a new read-only launcher copy. The failed run is retained as evidence.

### 9.2 S6b image pair

- **Source:** both images were built from an LF-exact export of `7b8eb85` `service/` (`git -c core.autocrlf=false archive`, 0 CR files).
- **Byte parity with the commit:** runtime 16 files and test 69 files, 0 different.
- **Change from the S6 pair:**
  - runtime content: identical;
  - test content: differs only in `test_static_startup.py`;
  - image IDs: differ, because of build metadata.

| Item | Value |
|---|---|
| Runtime image | `dpt-u03-svc:s6b-runtime` = `sha256:02a2e85602ab98cae5fd733e5ba6344fbfabb933bae833e330a726ac00cf2fd7` (OCI index, 856 B) |
| Test image | `dpt-u03-svc:s6b-test` = `sha256:68ad7f778016046455b163ac83251b780673aaeb99eb501262c336951c0ff0a1` (OCI index, 856 B) |
| Superseded S6 pair (retained) | runtime `sha256:672b81620cebbac5960f54fbdef49183f0354f2c43c6b12e8bcffc826a12ac5f`; test `sha256:005a96e32f68f35dd8fcaa3fd8f5c829a88925d8ae771795162bc5a488c761ba` |
| E-SUB-1 probe, both S6b images | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda`, no failures, identical to S4, S5 and S6 |
| T29 containment (S6b runtime) | `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75`; installed = lock |
| Static startup with lock mounted (S6b test) | 17 OK, log `dd56df1b…a573` |
| T39 (S6b pair) | PASS: 34 cases, 25 asserted, 0 mismatches, persisted log readable / DG-1 only / equal to the stream, 0 leftovers; `t39_running_container.json` `d5de0720…06f7` |
| Full suite (unmounted S6b test image, run `s6bfinal`) | **319 run, OK, 3 skipped**, 1,054.5 s, exit 0, 0 resources left. Log `74ea0fdf5210ab49998d78b894a8e6e4d3ebb37e99dd0ecb5b735b24f1ea146f`. Launch record `1e3e44e7…a731`: server 16.16, with the container manifest descriptor `e8a79607…2f84`. Skips: (1) the S3 T46 comparator bound to the superseded 009; (2) the T11 raw-M6 CONTRACT-OPEN case; (3) the mountless installed-set case, which passed with the lock mounted |
| H1 | Strict acceptance boundary held: D−1 ns accepted, exactly D rejected (`deadline`), D+1 ms rejected; slots were freed every time. Worker lifetime and slot controls passed. The 250 ms ceiling is cleanup only, not acceptance. `h1_measurements.json` `17cdd7b7…8434`. Its cases appear twice because the T15 sweep also runs the H1 class in-process |

## 10. U03-T matrix changes in S6

| Test | S6 status |
|---|---|
| T08 | CONDITIONAL (preserved) |
| T11 | REMEDIATED-PENDING-REVIEW; raw M6 CONTRACT-OPEN |
| T15 | REMEDIATED-PENDING-REVIEW |
| T36 | OPEN |
| T39 | REMEDIATED-PENDING-REVIEW |
| T45, T47 | AMENDMENT-DEPENDENT |
| T46 | BLOCKED |

Every other row is unchanged from [[2026-12-14_IMP-APP-01_S5_Report]] §8.

## 11. Validator baselines (R9)

`database/validate_docs.py` (workstation PyYAML), run on each branch's final tree:

| Branch | Errors | Baseline | New | Secret candidates |
|---|---|---|---|---|
| `feat/p30-u03-disposable-principal` (this branch) | 41 | 41 (S4, S5) | 0 | 0 |
| `plan/p30-u03-amendment-a1` | 35 | 35 (S4, S5) | 0 | 0 |
| `plan/p30-u03-a1-core` | 38 | main baseline 2 + 36 inherited `.json` wiki diagnostics in the touched logs | 0 | 0 |

The sorted error sets are identical to the S5 retained outputs for the first two branches. The validator writes no repository artifact.

## 12. Environment and private evidence

- **Environment:**
  - Docker 28.3.2 with the containerd image store;
  - PostgreSQL `postgres:16.16-trixie@sha256:ce811508…c37a` (server 16.16), no network;
  - synthetic roles and data only.
- **Isolation:** every run used a unique disposable Compose project and was torn down. No live database, real credential, existing preview or unrelated resource was touched.
- **Evidence:** all S6 originals are held privately in a new S6 area, alongside the earlier sessions' evidence, which was not overwritten. They are bound by a private manifest whose SHA-256 is given in the handoff.

## 13. Blockers (unchanged by this author work)

- A1-2 / W-R7 BLOCKED until the Owner decides OD-W7-1 and OD-W7-2, a revision is written, and that revision is independently reviewed.
- A1-core needs an exact-scope independent review, then Owner publication authorization and merge.
- T46 BLOCKED; C-PUBLIC-H BLOCKED.
- B-1 BLOCKED; B-2 CONDITIONAL, not satisfied; B-3 CONDITIONAL.
- Also open:
  - C-PROV, C-REVAL, D-KC-C, D-TLS;
  - U05, U06, UP-G1, LR-08-B;
  - U01/G-IND (0/169), Q-F, BatchA.
- The Authlib advisory discrepancy and the attestation limitation are retained.

**LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.**
