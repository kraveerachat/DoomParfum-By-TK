---
id: IMP-APP-01-S1-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-04
tags: [doomparfum, implementation, application, p30-u03, principal, disposable, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S1: P30-U03 disposable application principal (B-1, B-2, B-3)

PUBLIC_SAFE. Agent: Claude Code (Opus 5.5). Intake class B (a new reviewable task). Task note: [[IMP-APP-01_P30_U03_Disposable_Principal]].

**Status: ACCEPTANCE PENDING.** This report records implementation and test evidence only. It is not acceptance, review or gate approval. No receipt is written. Nothing has been pushed and no PR exists.

## Authority

The Owner instruction "Part 2 Implementation Kickoff: P30-U03" (2026-12-04) authorized three things:

- **B-1:** a disposable U03 implementation under the accepted contract.
- **B-2:** exact re-verification of dependencies, digests, the lock, advisories and usage.
- **B-3:** an isolated H1 feasibility demonstration, conditional on B-2.

It also authorized GIT_WRITE on an isolated task branch with local checkpoints, and OBSIDIAN_WRITE.

It did not authorize push, PR creation, live database access, production mutation or merge. The authorization does not extend to live provisioning or to later roadmap units.

Accepted inputs, unchanged by this session:

| Input | SHA-256 |
|---|---|
| U03 contract r7 | `af867de6…b076` |
| SUS-1 r8 | `e6f613a1…8b62` |
| Stack ADR r4 | `4ba92094…e380` |
| Register r9 | §19 |

## TOOL DECISION / EXECUTION

| Tool | Status | Use |
|---|---|---|
| Git (worktree, commits) | AVAILABLE | Isolated worktree and local checkpoints; no push |
| Docker Desktop / Compose v2.38.2 | AVAILABLE (started by this session) | Pinned images, the disposable test topology, the B-2 in-image checks |
| GitHub CLI (`gh`) | AVAILABLE | Read-only PR and merge verification only |
| PyPI JSON API, OSV API, GitHub advisory API | AVAILABLE | Read-only B-2 queries |
| context-mode MCP | AVAILABLE | Indexing of earlier session output (no project data sent out) |
| UI design tools (Taste, Impeccable, UI UX Pro Max, UI Craft) | NOT USED | Not a UI task |
| TOOL-08 postgres skill | NOT USED | The disposable PostgreSQL tests are the authority here |

No tool was installed globally and no harness configuration changed. Pinned dependencies were installed only inside the disposable images.

## 1. Merged baseline verification

| Item | Verified value |
|---|---|
| PR #39 (Part 1 planning) | MERGED 2026-12-04T15:05:34Z; head `c56033e4c037062b6717e4764e3aeebaef3c22f1` preserved; merge `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| PR #40 (IMP-WEB-02 post-merge records) | MERGED 2026-12-04T15:05:21Z; head `25b4bdd` preserved; merge `4cff8ed` |
| `origin/main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` (= TARGET_MAIN_SHA) |
| U03 r7, SUS-1 r8, Stack ADR r4 | SHA-256 MATCH (prefixes above) |
| Register r9 §19 | Read. A-1, A-4 and APP-03 are ACCEPT-DESIGN; §19.10 gates are retained; IV-1 maps to U03-T45 and IV-2 to U03-T40 / APP03-T78 case 3 |

The task note records the merge events and the approved-plan binding. No immutable receipt was changed.

## 2. Task, branch and worktree

| Item | Value |
|---|---|
| Task ID | IMP-APP-01 (no collision with an existing IMP-APP task) |
| Branch | `feat/p30-u03-disposable-principal`, created from `31fe9ab` |
| Worktree | `.local/worktrees/imp-app-01-u03-principal` (repository-relative) |

No other worktree was modified.

Existing containers (`doomparfum-web`, the two p1-04 containers, `doomparfum-p1-01`, `eleuthex-hermes`) were never started, stopped or changed. **Observation:** after this session started Docker Desktop, `doomparfum-web` showed `Exited (255)`. Its exit time is close to this session's Docker activity, so the exit may be a side effect of the engine start. It is reported here, not repaired. At 2026-12-04T16:19Z it was `Up (healthy)`, started at 16:16:16Z with restart policy `no` and restart count 0. No command of this session started it, so it was started outside this session; this session left it as found.

## 3. Changed-file manifest (exact, all inside the §3 allowlist)

| Commit | Files |
|---|---|
| `0dde7f0` docs: task note opened (S1 start) | `Structure DB Obsidian/07_Delivery/Tasks/IMP-APP-01_P30_U03_Disposable_Principal.md` |
| `4707e2d` primitive, admission, H1, lock | `service/Dockerfile`, `service/pyproject.toml`, `service/requirements.lock`, `service/app.py`, `service/config.py`, `service/principal/{__init__,activation,admission,audit,backchannel,clock,errors,primitive,session,startup,strict_json}.py`, `service/tests/__init__.py`, `service/tests/support/{__init__,fakes,issuer,pki}.py`, `service/tests/test_{h1_backchannel,primitive,static_startup,units}.py` |
| `3943488` migration 009, broker, DB tests | `database/migrations/009_application_principal.sql`, `service/compose.yaml`, `service/principal/broker.py`, `service/provisioning/{README.md,provision_subject.sql,deprovision_subject.sql,rollback_009.sql}`, `service/tests/support/{dbharness,pgwire}.py` (new), `service/tests/support/pki.py` (changed), `service/tests/test_db_{admission,iv1,privileges,zz_rollback}.py` |
| `debefcb` activation tests | `service/tests/test_activation.py` |
| S1 records commit | This report, the S1 summary, the PR description draft, the independent-review handoff, the task note, `Agent_Run_Log`, `Change_Log`, `Project_Status` |

Migrations 001–008 are unchanged (`git diff 31fe9ab -- database/migrations/00[1-8]*` is empty).

Untouched: `web/`, `matching_math/`, ETL, image tooling and the other `database/` code.

**Manifest granularity (disclosed).** The pre-write manifest in the task note named exact files for the top-level service files. For `service/principal/`, `service/tests/` and `service/provisioning/` it named only the directory and the planned purposes (`*.py`, `*`); the exact names are recorded here and in the task note at the checkpoint. The planned separate `binding` module was not created, because binding records are parsed in `activation.py`.

## 4. B-2 result: VERIFIED WITH CONDITIONS

**Lock.**

- `service/requirements.lock` (SHA-256 `b2cbb9af…94b6d9`, 361 lines, LF) holds exactly the 20 distributions of ADR r4 §4.1, with every PyPI file hash.
- `pip install --require-hashes --no-deps --only-binary=:all:` and `pip check` pass in the pinned image.
- All 20 pins exist and none is yanked. The OSV and PyPI advisory queries for the pinned versions were clean, except for the Authlib finding below. A positive control (opentelemetry-api 1.44.0) was detected, which shows the queries work.
- idna is pinned at 3.20 per the ADR closure; the resolver alone would choose 3.21. The difference is noted in the lock header.

**Images.** Both digests match the ADR:

| Image | Digest |
|---|---|
| `python:3.14.10-slim-trixie` | `@sha256:f57c4c23…0a604` |
| `postgres:16.16-trixie` | `@sha256:ce811508…dc37a` |

**Non-FIPS condition: VERIFIED in the image.** Python 3.14.10, OpenSSL 3.5.9, `fips_mode` 0, FIPS provider not enabled.

**psycopg / libpq (L2): VERIFIED.**

- libpq5 `17.12-0+deb13u1` comes from the dated Debian snapshot `20261204T000000Z`.
- `PSYCOPG_IMPL=python`, `psycopg.pq.__impl__ == "python"`, `pq.version() == 170012`.

**AnyIO restriction: VERIFIED.**

- GHSA-g36m-r6gw-cj73 is reconfirmed unpatched (affects ≥ 4.5.0 and ≤ 4.16.0).
- The usage scan of the installed closure finds no `run_process` / `open_process` reference outside AnyIO itself (automated in `test_static_startup.py`).
- Service code imports no `subprocess` and no AnyIO process API (T20).

**Conditions and findings reported to the Owner (no pin was changed, no condition relaxed):**

1. **Authlib 1.9.10 has four repository advisories published 2026-12-02, all fixed in 1.9.11:**
   - GHSA-vg67-6p2g-mfhc (high)
   - GHSA-2c3j-qwxw-7hg9 (medium; its range text "<= 1.9.11" and the "patched 1.9.11" label are ambiguous)
   - GHSA-j9px-qhmf-w8c3 (high)
   - GHSA-7j7q-pr24-2r3f (high)

   Mitigation in S1: service code never imports `authlib`. A start-up guard refuses to start if it is imported, and the runtime image test shows the guard holds. **All OIDC work is held** (sign-in start and callback; T24, T28 AT parts, T40, T41, I-AUTH A-1 to A-20, the T42 cache part). A pin change to 1.9.11 is recommended for the Owner's decision; changing the accepted ADR pin is not this session's to make.
2. **psycopg's pure-Python libpq loading runs a stdlib subprocess at import.** `ctypes.util.find_library("pq")` executes `['/sbin/ldconfig', '-p']` twice. The argv is fixed and no shell is involved, and it is not AnyIO, so the AnyIO exclusion still holds. It does contradict the literal ADR §4.6 wording ("uses no AnyIO or standard-library subprocess API at all"). Recorded as a B-2 observation for the Owner. It is pinned by `test_psycopg_libpq_discovery_spawns_ldconfig`, so any change is detected. Not silently accepted.
3. Newer releases (fastapi 0.165.1, cryptography 51.0.1, idna 3.21, opentelemetry-api 1.45.3, uvicorn 0.55.0) carry no new advisory against the pins. No change is proposed.

## 5. B-3 result: H1 DEMONSTRATED

H1 is the stdlib `urllib.request` back-channel with a hardened opener: exactly one HTTPS handler, a pinned CA, TLS 1.2 or later, and no DNS (an address map). Every socket operation is bounded by the one monotonic deadline D = 4000 ms (§6B). There are two workers; a third call fails fast; a late result is discarded.

Results on the final test image (`sha256:a3bbad9e…54bd25a`), 19/19 tests:

| Case group | Result |
|---|---|
| Six deadline cases: slow connect, slow handshake, slow headers, slow drip body, no response, late response | The coroutine returned ≤ 5 ms after D; the worker thread returned ≤ 5.269 ms after D |
| Declared and chunked oversize, redirect, wrong CA, wrong host name, expired certificate | Refused immediately |
| Unknown host (no DNS) and plain `http` | Refused |
| Both workers busy | A third call fails in 0 ms |
| Cancelled call | Its slot stays held until the thread returns; the late result is discarded |
| File descriptors | No leak |
| Proxy environment | Ignored |

H1a was not implemented and not needed.

**NOT RUN:** the T42 cache-owned refresh `D_r` cases, because no provider cache is implemented (held with OIDC).

## 6. B-1 result and implemented features

Implemented, U03-owned only:

| Area | What exists |
|---|---|
| HTTP surface (`app.py`) | A pure-ASGI layer in front of FastAPI with telemetry disabled. Only `GET /v1/session` (status, no private data) and `POST /v1/session/end` exist. Admission limits: target ≤ 2048 B, headers ≤ 16384 B, cookie ≤ 4096 B; no body, no compressed or chunked bodies; method allowlist; response ≤ 4096 B; `no-store`; fixed `Post30SafeError.v1` bodies. **The OIDC start and callback routes are not registered (held).** |
| Authority (`primitive.py`, `session.py`, `admission.py`) | Sessions: 32-byte secret, verifier lookup, idle 15 min, absolute 8 h, ≤ 3 per subject and ≤ 16 in total, no eviction, generation bump. Leases and validity predicate V (gate age ≤ 100 ms inclusive, strict deadlines). Publication records PH-1 to PH-12 (capacity 16 total, 4 per session; TTL 2000 ms; first terminal state wins). O-PUB at P1–P4. Admission AD-1 to AD-11 with rolling 60 s windows. |
| Activation (`activation.py`) | Operator-mounted binding and activation records, strict parsing, custody checks, record-version rollback refusal, UNVERIFIED → VERIFIED promotion only of the same, still-current load sequence, stop on refusal. |
| Broker (`broker.py`) | One dedicated `verify-full` connection per request: SCRAM only (`require_auth`), `channel_binding=require`, no DNS for identity. The §7.4 checks run before any operation statement: `session_user = current_user` = bound LOGIN, role OID, attributes, recursive membership closure = {group}, membership options (TRUE, FALSE, FALSE), group members ⊆ approved, database, server version ≥ 160016, `row_security`, READ COMMITTED READ ONLY, `search_path = pg_catalog, pg_temp`, and `principal_id()` = bound actor. Bootstrap and ordinary checks are kept distinct. Bounds: acquisition 500 ms, statement 3 s, lock 1 s, idle-in-transaction 5 s, cancellation acknowledgement 1000 ms. Any refusal stops the LOGIN. |
| Migration 009 | The NOLOGIN group `dpt_catalogue_reader` with USAGE on `dpt_guard` and EXECUTE on `principal_id()` only. No function, no `SECURITY DEFINER`, no default privileges. It refuses a pre-existing role with other attributes or memberships. |
| Start-up guards (`startup.py`) | Linux container only (W1), libpq ≥ 17 pure-Python, exact opentelemetry-api 1.45.2 with no SDK and no `OTEL_*`, no Authlib import, single-instance lock, exactly one worker. |
| Audit and diagnostics (`audit.py`) | In-memory ring of 10000 × ≤ 512 B with the fixed field set; framework loggers silenced; diagnostics without values (DG-1 to DG-4). |
| Disposable environment (`compose.yaml`) | Internal-only network, no published ports, pinned postgres digest, a per-run throw-away CA and random superuser password in a per-run volume, a `pg_hba` limiting `dpta_*` LOGINs to the one database, and `down -v` afterwards. |
| Provisioning templates | Disposable only. The LOGIN is created NOLOGIN with connection limit 9 and only a SCRAM verifier; there are deprovision and reverse-009 scripts. |

**Implementation choice to review:** the contract fixes no number for the statement and lock timeouts. The broker reuses the existing read profile (3 s statement, 1 s lock; §7.1) and sets idle-in-transaction to 5 s (the request deadline).

## 7. Tests and regression

**Final command:** `docker compose -p dpt-u03-<runid> -f service/compose.yaml up -d --wait db`, then `run --rm --no-deps tests` (pattern `test_*.py`), then `down -v --remove-orphans`.

**Result: 121 tests, 120 passed, 1 skipped, 0 failed, in 60.3 s** (log SHA-256 `9d8f1996…1046f`). The run left 0 containers, 0 volumes and 0 networks.

The skip is the installed-set-equals-lock comparison: the lock file is not copied into the image, and the build enforces the same property with `--require-hashes` and `pip check`.

Runtime image `sha256:fa379ae4…f35c733` (T29, run manually): it contains only `app.py`, `config.py` and `principal/*.py`, runs as uid 10001, and has no tests, issuer or provisioning files.

**Mutation checks (the tests have teeth):**

| Mutation | Result |
|---|---|
| Record invalidation disabled | 35 failures |
| Gate age set to 101 ms | 5 failures |
| Record-version rollback check removed | Failure |
| File-level custody check removed | 3 failures, after a coverage gap found by this same check was closed |

| ID | Status | Evidence / note |
|---|---|---|
| T01 | PASS | 8 cases: each `dpt_*` role, a non-`dpt` role, `pg_read_all_data`, and a two-step path. Refused before any operation statement, and the LOGIN was stopped |
| T02 | PASS | SUPERUSER, BYPASSRLS, CREATEROLE, CREATEDB, REPLICATION |
| T03a / T03b / T03c | PASS | The server refuses `SET ROLE`. Admission refuses SET TRUE, ADMIN TRUE and INHERIT FALSE. With SET TRUE the server permits `SET ROLE`, and admission detects it |
| T04 | PASS | Two subjects, six interleaved requests with failures; own `session_user` each; four distinct backends |
| T05 | PASS | No connection is attempted for a missing or UNVERIFIED snapshot. Stale or other-LOGIN bindings are disabled at load (T37 cases) |
| T06, T07 | PASS (in-process) | Rotation on authentication is held with OIDC |
| T08 | PARTIAL | (b) and (c) against the server pass (test_db_iv1 case 6). (d) is shown as DISCARDED with a simulated 1 ms bound (T10). (a), (e), (f) and (g) are NOT RUN as an integrated rotation through the service |
| T09 | PASS | In-flight 2 per session and 8 global; read rate 30 per rolling 60 s |
| T10 | PASS | Acquisition 501.0 ms; statement timeout 315 ms (bound set to 300 ms in the test); lock timeout 216 ms (bound set to 200 ms in the test); cancellation acknowledged (321 ms path), with no late result. The acknowledgement bound being exceeded is simulated |
| T11 | PASS (M1–M7, M9, M11–M13 asserted) | Evidence `t11_g1_manifest.json`. 47 tables have FORCE RLS. Only `principal_id()` is executable and definer-reachable. Ownership and default ACLs are empty. M8 is enumerated in T46, not asserted here. M10 is covered only through T12 (`pg_authid` refused; catalog read R-8); another role's `pg_stat_activity` query text was not tested |
| T12 | PASS | 15 expected refusals (14 by privilege, replication refused). Residuals R-1 to R-9 observed. R-1 to another database is refused here by `pg_hba`. One persistent large object was created by the raw credential (R-3) |
| T13 | PASS | `principal_id()` = the bound actor; an unbound LOGIN gets NULL and is refused |
| T14, T16 | PASS | — |
| T15 | PARTIAL | HTTP responses inspected for secrets, identifiers, SQLSTATE and tracebacks. Log inspection after every negative test is T39, NOT RUN |
| T17 | PASS | An attribute change after admission is refused next time, and the LOGIN is stopped |
| T18 | PASS | Exactly +1 role (NOLOGIN, limit 9), +1 user, +1 `user_private` scope; existing rows byte-identical (md5) |
| T19 | PASS | Refused while members remain. After deprovisioning 43 test LOGINs and reversing 009, the catalog fingerprint equals the pre-009 one (`b45430b2…2f0c`). Re-applying 009 reproduces the post-009 fingerprint (`a4de4d38…7307`) |
| T20 | PASS | Static imports; the closure scan; 1 sub-check skipped (see above) |
| T21, T22, T23, T26 | PASS | T22 simulates a non-Linux platform; T23 also simulates `PSYCOPG_IMPL=binary` and libpq 16 |
| T24 | NOT RUN | Held: OIDC and the Authlib B-2 condition |
| T25, T30, T31, T32, T33, T44 | PASS | Deterministic in-process matrix with a synthetic enqueue. **This is not U06 transport evidence** |
| T27 | PASS | 16.16 meets the floor; a floor of 160017 is refused (simulated below-floor server) |
| T28 | PARTIAL | Method allowlist and size boundaries pass. Start-time session disposition (AT-04, AT-11) is held with OIDC |
| T29 | RUN (manual) | Runtime image file list, as above; not automated |
| T34 | PASS | Read-only transaction refusals (25006) for `CREATE TEMP`, `CREATE TABLE`, `lo_create` and `lo_from_bytea`. DML on `dpt.users` is refused with 42501: G1 refuses first, because the LOGIN has no table privilege (recorded as observed). No temp table on service connections; settings as specified |
| T35 | PASS | A control role with an explicit grant commits a write under the same harness |
| T36 | NOT RUN | A restart or crash at every R1–R8 boundary through the running service |
| T37 | PARTIAL | Service-side record cases pass (`test_activation.py`, 10 tests): malformed or missing record or marker, every mismatch, binding ahead of the secret, activation ahead of both, stale secret remount, same-generation older record, custody, R-p superseded promotion. The role-OID mismatch (a re-created LOGIN) and refusal of an UNVERIFIED snapshot pass in the DB tests. A coherent stale set restored after R1 and R8 is shown only through the server refusals of case 6 |
| T38, T47 I-PUB P-1 to P-15, T47 I-ADM F-1 to F-8 | PASS | — |
| T39 | NOT RUN | Container log custody inspection |
| T40, T41 | NOT RUN | Held: OIDC. IV-2 is not executed |
| T42 | PARTIAL | B-3 transport and worker cases pass; the cache `D_r` cases are NOT RUN |
| T43 | PASS | Installed `dpt_guard`: 35 distinct signatures, 29 `SECURITY DEFINER` (each with a fixed `search_path`), 0 procedures. This equals the static counts |
| T45 | PARTIAL | IV-1 premise measured (§8). Initial activation follows W-R7 (the first check is not counted; two counted zero checks come strictly after t_N + timeout). The operator-procedure cases (re-enable without rotation, ambiguous R8 probe, interrupted R8, restore) belong to C-PROV and are NOT RUN |
| T46 | CANDIDATE PRODUCED | 3237 routines (3236 by the `PUBLIC` default, 1 by the group grant), 725 types; languages `c` and `internal` (untrusted, `PUBLIC` USAGE by default, unusable for function creation without superuser) and `plpgsql`, `sql` (trusted). Candidate SHA-256 `eb253029…f115`. An exact match against a **reviewed** allowlist is impossible until the Owner or a reviewer accepts the candidate |
| T47 I-ROT | PARTIAL | R-p, R-q and the R-r boundary predicate pass. The other rows need the integrated rotation (T36 / T45 operator) |
| T47 I-AUTH A-1 to A-20 | NOT RUN | Held: OIDC |

**Reused contracts (P30-SEC, APP03 service side):** NOT RUN beyond the U03 rows above, because they depend on the held OIDC routes.

## 8. IV-1 and IV-2

**IV-1 (U03-T45, disposable PostgreSQL 16.16): EXECUTED. Premise holds with one material qualification.**

1. An authentication in progress when the LOGIN becomes `NOLOGIN` is refused at session establishment (`28000`, "is not permitted to log in").
2. Startup visibility: during authentication the backend is **not listed** in `pg_stat_activity` at all. After authentication it is listed with `usename` = the LOGIN. So a usename-based fence cannot see an in-flight authentication, and W-R7's wait is necessary.
3. `authentication_timeout` (2 s) ended an in-flight authentication at 2.0 s.
4. **Material finding.** A reload during an in-flight authentication does **not** change that authentication's timeout. It keeps the value in force when its backend started: started at 6 s and reloaded to 2 s, it ended at 6.0 s; started at 2 s and reloaded to 6 s, it ended at 2.0 s.

   Consequence for W-R7 (ii), "the value the operator reads from the server at that transition": if `authentication_timeout` was **lowered** shortly before t_N, an authentication that began earlier may outlive t_N + the newly read value. The operator procedure (C-PROV) should therefore use the largest value in force during the preceding window, or forbid changing `authentication_timeout` around a rotation.

   This is reported for an Owner or C-PROV decision. The accepted contract is not changed.

Rotation server behaviour (T08 b/c): old secret after R1 refused (`NOLOGIN`); a connection held from before R1 is still served after R1 and R5 (PostgreSQL behaviour); the R7 fence terminated it (1 termination over 6 checks); after R8 the old secret is refused by the password check and the new one accepted.

**IV-2: NOT EXECUTED.** It needs the held OIDC service side (U03-T40) and APP03-T78 case 3. It stays at its owning tests.

## 9. Preserved gates and boundaries

All of the following remain as they were:

- C-PUBLIC-H **BLOCKED** for live provisioning; the residuals R-2 and R-3 are measured and evidenced, not resolved.
- C-REVAL, D-KC-C, D-TLS, C-PROV, UP-G1 and every U01 gate.
- Scope C and PR #8.

No live database, real Keycloak, real subject, real credential or real data was touched. No live PostgreSQL upgrade, deployment or global Docker prune took place, and no unrelated volume, network or preview was modified.

U01, U04, U05, U06 and U07 are **not** complete, and nothing here claims they are. The synthetic enqueue is not U06 transport evidence.

## 10. Remaining blockers

- **Authlib advisory condition (B-2 #1).** An Owner decision on the pin is needed before any OIDC work (T24, T28 AT, T40, T41, I-AUTH, the T42 cache part, IV-2).
- **psycopg `ldconfig` subprocess observation (B-2 #2).** An Owner decision against ADR §4.6 is needed.
- **IV-1 finding 4.** It needs C-PROV or Owner handling of the W-R7 timeout value.
- **T46 candidate.** It needs review before it can become the allowlist.
- **NOT RUN:** T36, T39, the integrated rotation cases of T08, T45 and I-ROT, and the operator procedure (C-PROV).
- **Statement and lock timeouts.** The values used (3 s and 1 s) need Owner confirmation.
- **Independent review.** It has not been commissioned (handoff prepared).
- **Publication.** No push and no PR; separate publication authorization is required.
- **Evidence retention.** The raw evidence JSON and logs are in a session-temporary directory outside the repository (hashes below). Durable private retention is `PRIVATE_RETENTION_NOT_CONFIGURED` for this session. The evidence is synthetic and reproducible with the command in §7.

## 11. Git checkpoints

Branch `feat/p30-u03-disposable-principal`. Commits: `0dde7f0`, `4707e2d`, `3943488`, `debefcb`, then the S1 records commit (its SHA is in the task note).

LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.

## 12. Next eligible units

No later roadmap unit becomes eligible through this session:

| Unit | Depends on | Why not eligible |
|---|---|---|
| P30-U04 | U01, U02, U03 | U01 BatchA is unauthorized and G-IND is not satisfied |
| P30-U05 | U03, U04 | U04 is not eligible |
| P30-U08 | U02, U03, U04 | U04 is not eligible |

The next eligible work is U03's own remainder:

1. Owner decisions on the B-2 conditions and the IV-1 finding.
2. The held OIDC part, after the Authlib decision.
3. An independent review of this branch.
4. Publication (a Draft PR) under a separate authorization.

## 13. Evidence hashes (final run; raw files kept outside the repository)

| File | SHA-256 |
|---|---|
| `final_run.log` (121 tests) | `9d8f1996100c610b80593daa6a88bc00bb3068a6632aa85eb772a57d4b01046f` |
| `h1_measurements.json` | `043033dc305eea8cb653288ceb8ebca7c334ccaab093ae7421d72c152c17baee` |
| `iv1_observations.json` | `09959c90f232a7b14924111d0f275647ace643966637004461248c9f259e5b74` |
| `db_admission_observations.json` | `1393d6a1c1108e54ee6fe432a467751674305aee4eec8fc88a767c26af639bbd` |
| `t11_g1_manifest.json` | `24d82ed898a9bc254512698e7078c64107e8533ea2f4bdc08eba042fc675cb64` |
| `t12_raw_credential.json` | `420b43259c42835677ba5bb0fca80e3bfe25fd84979eddd4fac7956cc06a913c` |
| `t18_provisioning_dry_run.json` | `bc6738cae72852763ac98db5f0b9cf45209ffdfb98e41723af8bb234dd4b0721` |
| `t19_rollback.json` | `79b13c512f07622a1cd2ac64feae657499a9a55934d238c1aa94bc73e3361f7b` |
| `t34_g2.json` | `133e7693e6577bf01d79aa187f26c87501b4bf6cdb49291f371eeb0df457ebe9` |
| `t43_dpt_guard_inventory.json` | `277282e5d09e93b25ce09ba81c79d0cbfd8007185cd38b87f6b72a00a5dc4b9d` |
| `t46_allowlist_candidate.json` | `cc306b9492761d4af54d021cef32596ac6f3c1fc28d0216c58ee7b5eba133aee` |
| `service/requirements.lock` (LF) | `b2cbb9af0d7bd73db3861e09b67a3ffad761325952eb9f939ced0c18a794b6d9` |
| test image / runtime image | `sha256:a3bbad9ecf7bf3989ea95a7f04e0a513e265d3e2b738365aa82d1f9be54bd25a` / `sha256:fa379ae43c00c0fe0d99ff79c4b78014e8d9d3f7078328cb7efbcf046f35c733` |

Disposable resources: every container, volume and network named `dpt-u03-*` was removed after each run (verified 0/0/0). The two local images `dpt-u03-svc:s1-test` and `dpt-u03-svc:s1-runtime` remain for review and can be removed with `docker image rm`.
