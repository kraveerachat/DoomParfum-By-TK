---
id: IMP-APP-01-S2-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-05
tags: [doomparfum, implementation, application, p30-u03, oidc, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S2: U03 implementation completion (OIDC sign-in, D1–D5, remaining tests)

PUBLIC_SAFE. Raw evidence, logs and custody paths are kept in the Owner's private vault (path not recorded here); only names and SHA-256 values appear below. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Summary: [[2026-12-05_IMP-APP-01_S2_Summary]]. Review handoff: [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]]. PR draft: [[2026-12-05_IMP-APP-01_PR_Description_Draft_S2]].

**U03 is NOT complete and NOT accepted.** Independent review, the T46 review and the Owner's D2/D3 amendment decisions are outstanding; several tests stay PARTIAL (matrix below). Nothing was pushed; no PR was created.

## Authority

- Owner instruction "DoomParfum By TK — IMP-APP-01 S2: U03 Implementation Completion" (chat, 2026-12-05; a provisional workflow instruction, not an authenticated artifact). Intake class **A** (continuation of IMP-APP-01: same branch, same future PR).
- Permissions: Git write on the existing task branch; Obsidian write; implementation within the disposable U03 scope; disposable test operations; private evidence retention. **Push, PR creation, merge, live database access, production mutation: NO.**
- Bindings verified: PR #39 merged (planning head `c56033e4c037062b6717e4764e3aeebaef3c22f1`), `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`; U03 r7, SUS-1 r8 and Stack ADR r4 hashes as recorded in S1; Register r9 §19.

## TOOL DECISION / EXECUTION

```text
TOOL DECISION
TASK: IMP-APP-01 S2 (U03 completion: OIDC sign-in, D1–D5, remaining tests, records)
WORKING_PATH: <repo>/.local/worktrees/imp-app-01-u03-principal
REQUESTED_TOOL: NONE
SELECTED_TOOLS: Claude Code built-ins (Read/Edit/Write/Bash/PowerShell); Docker Desktop + Compose (disposable
  dpt-u03-* resources only); GitHub REST read-only queries for advisories (S2 start); PyPI JSON/provenance (read-only)
TOOL_STATUS: AVAILABLE
EXECUTION_MODE: EXISTING
GIT_WRITE: YES (existing task branch, local commits only)
OBSIDIAN_WRITE: YES
PRODUCTION_MUTATION: NO
```

No UI work: the frontend design tools were not applicable and not used. context-mode was used only for local output handling.

## 1. Starting checkpoint verification

- Worktree `.local/worktrees/imp-app-01-u03-principal`, branch `feat/p30-u03-disposable-principal`, HEAD `7c64ac68f2236cd76cbe066027d097abd7fc2aa8` = the expected checkpoint `7c64ac6`; the six S1 commits `0dde7f0`, `4707e2d`, `3943488`, `debefcb`, `f4d4adc`, `7c64ac6` sit on `31fe9ab`.
- S2 opened with commit `0459555` (task note: S2 IN PROGRESS and the exact intended file manifest, written before any code).
- The S1 images `dpt-u03-svc:s1-test` and `dpt-u03-svc:s1-runtime` are preserved. The preview container `doomparfum-web` was observed running ("Up 59 minutes (healthy)" at about 17:15Z on 2026-12-04, i.e. started near 16:16Z as S1 recorded); recorded only, not inspected further and not modified. No cause is inferred.

## 2. D1–D5 disposition and classification

### D1 — Authlib 1.9.10 → 1.9.11: APPLIED (bounded patch update), conditions verified

| Advisory | Severity | Affected | Fixed | Applies to the accepted usage? |
|---|---|---|---|---|
| GHSA-vg67-6p2g-mfhc | high | ≥ 0.13, < 1.9.11 | 1.9.11 | No: RFC 7591 client-metadata URIs; not imported |
| GHSA-2c3j-qwxw-7hg9 | medium | metadata "≥ 0.13, ≤ 1.9.11" | "1.9.11" | No: `OAuth2Client.fetch_token` state check; not imported. The wheel diff shows the fix is in 1.9.11, so "≤ 1.9.11" is a metadata error |
| GHSA-j9px-qhmf-w8c3 | high | ≥ 1.7.0, < 1.9.11 | 1.9.11 | No: `claims_options` validation hooks; JWT claims are validated by service code |
| GHSA-7j7q-pr24-2r3f | high | ≥ 1.0.0, < 1.9.11 | 1.9.11 | No: JWS JSON serialization with unbounded signatures; JWS is verified by joserfc |

- All four were published 2026-12-02 in the repository advisory database (the global advisory API and OSV returned none at query time).
- Release: wheel uploaded 2026-12-02T15:18:08Z, not yanked, `requires_dist` unchanged (`cryptography>=45.0.1`, `joserfc>=1.6.8`), so the dependency closure is unchanged.
- Hashes in the lock: wheel `sha256:d1948a155562ffe4090ff68f3475d1708f141fc3774ae7d45ccfb3fdaa8fa5b0`, sdist `sha256:be5949a75d1b6c561098f2d4c79bba58ccfd162efdf94848331378c75de99636`.
- Provenance: a PEP 740 attestation names publisher GitHub `authlib/authlib`, workflow `pypi.yml`, environment `pypi-release`, and its subject digest matches the wheel. **The Sigstore signature itself was not cryptographically verified** (limitation).
- 1.9.10 → 1.9.11 diff: 7 files (constants; `jose/rfc7515/jws.py` MAX_SIGNATURES = 16; `oauth2/claims.py`; `oauth2/client.py`; `rfc7591/claims.py`; `rfc7592/endpoint.py` (a `print` removed); `oidc/core/grants/_legacy.py`). The RFC 7636 primitive is unchanged.
- Compatibility: `pip install --require-hashes --no-deps --only-binary=:all:` and `pip check` pass in the image; the installed set equals the lock (T20).
- **Library boundary reconciled.** The S1 rule "Authlib is not imported" is replaced by an exact allowlist: `startup.check_authlib()` requires version 1.9.11, imports `authlib.oauth2.rfc7636` and refuses start-up if any Authlib module outside the 42-module closure of that primitive is loaded. Tests: version mismatch refused, an extra Authlib module refused, every runtime import of Authlib is exactly `authlib.oauth2.rfc7636`, and a fresh-process closure check.
- No other authentication library was added and no architecture was substituted. Lock SHA-256 (LF): `0a4fe0d6973eefb3a746054be572709461d0a152e0877210614885922f3a62f7`.
- **Classification:** implementation-time patch update within ADR r4 (patch version, same API surface, same closure). The ADR's pinned version text still says 1.9.10; recording 1.9.11 there is a docs-only follow-up for the Owner (not made here: accepted documents are not rewritten).

### D2 — psycopg `ldconfig` subprocess: BOUNDED EXCEPTION CANDIDATE (not accepted; B-2 not marked fully satisfied)

Facts, measured in the runtime image with a Python audit hook (test `test_D2_subprocess_events_exact_and_import_only`):

- Provenance: `psycopg/pq/__init__` imports `_pq_ctypes`. Its `misc.find_libpq_full_path()` calls the standard library `ctypes.util.find_library("pq")`, and `_pq_ctypes` also calls `find_library("c")`. On Linux each call runs `_findSoname_ldconfig`.
- Invocation: exactly two `posix_spawn('/sbin/ldconfig', ['/sbin/ldconfig', '-p'])`:
  - environment `{'LC_ALL': 'C', 'LANG': 'C'}`, `stdin` set to `DEVNULL`, no shell;
  - fixed argv; no input from a request, configuration or environment variable.
- Context and boundary:
  - Import time only. **Zero** process-creation events occur after the psycopg import, through the whole service import, the PKCE primitive and an OIDC parse pass.
  - `/sbin/ldconfig` is root-owned and not group- or world-writable.
  - The gcc / cc / ld / objdump fallbacks of `ctypes.util` do not exist in the image; they would run only if `ldconfig` failed.
  - psycopg offers no override for this lookup.
  - The service itself still has no subprocess import (static test T20; `subprocess`, `multiprocessing` and `pty` stay forbidden), and the AnyIO process API exclusion is unchanged (closure scan).
- **Smallest amendment proposed for ADR r4 §4.6** (docs-only; Owner decision; not applied):

  > Exception E-SUB-1 (bounded): the standard-library `ctypes.util.find_library` call made by psycopg 3.3.9's pure-Python libpq loader at import time may execute `/sbin/ldconfig -p` (fixed argv, environment `LC_ALL=C LANG=C`, no shell, no application input), at most twice per process, before the application accepts any request. No other process creation is permitted. The service imports no subprocess API; AnyIO's process API stays excluded. A regression test asserts the exact events, their provenance and zero process creation after import; any change in psycopg, Python or the base image that alters them fails the build.

- Regression tests kept: `test_psycopg_libpq_discovery_spawns_ldconfig` (S1), `test_D2_subprocess_events_exact_and_import_only`, `test_D2_fixed_binary_and_no_fallback_toolchain`; the runtime-image probe T29 repeats the ownership and toolchain checks.
- **Classification:** material amendment of an accepted ADR rule (literal text "uses no AnyIO or standard-library subprocess API at all"), bounded. Pending review and Owner decision.

### D3 — IV-1 / W-R7: CORRECTION PREPARED, fail-closed preserved

- The PG 16.16 finding stands: an in-flight authentication keeps the `authentication_timeout` that was in force when its backend started. S1 measured this: started at 6 s, reloaded to 2 s, it ended at 6.0 s.
- Bound implemented in the disposable operator (`tests/support/operator.py`): **B = max(t_N + V_N, L + V_max)**.
  - t_N: server time observed right after the latest effective transition to NOLOGIN.
  - V_N: the value read at t_N.
  - L: `pg_conf_load_time()` read on a new connection, i.e. the postmaster's last configuration load.
  - V_max: the server-reported `pg_settings.max_val` for the setting (600 s, unit `s`), not a remembered or historical maximum.
- Why it covers pre-existing authentications:
  - an authentication that started after L used V_N, so it ends by t_N + V_N;
  - one that started before L used at most V_max, so it ends by L + V_max.
- Stability control: every fence check re-reads `pg_conf_load_time()`. Any change restarts the count and sets B to max(B, L′ + V_max′).
- Fail-closed rules:
  - If t_N, V_N, L or V_max cannot be read and validated, or if B is beyond the operator's wait budget, the fence is not established, the LOGIN stays NOLOGIN, the binding stays disabled (quarantine) and the ledger records the reason.
  - Retained: the latest-NOLOGIN anchor, the strict boundary (t > B), two consecutive counted checks, operator-only T2 termination, the ledger and quarantine.
- Evidence (T45 / T47 I-ROT, disposable): see §6.
- **Classification:**
  - implementation-time enforcement in the disposable operator and tests;
  - a **material, bounded docs-only amendment** of U03 r7 §5A W-R7 (ii), and therefore of R-l/R-o/R-r and E18, which C-PROV must adopt before any live use.
  - Proposed text for W-R7 (ii): "the bound is B = max(t_N + V_N, L + V_max) with V_N read at t_N, L the server's last configuration load time read at t_N and V_max the server-reported maximum of `authentication_timeout`; a configuration reload during the window restarts the count with B = max(B, L′ + V_max); if any of these cannot be read, R7 is not complete and the binding stays disabled".
  - No live rotation was authorized or executed.

### D4 — Timeouts: APPLIED (the accepted U03 r7 §5 values, not new policy)

- Values: acquisition 500 ms; statement 3000 ms, `SET LOCAL` per operation to min(3000, time remaining to the request deadline); lock 1000 ms; idle-in-transaction 2000 ms (S1 had 5000 ms); request total 5000 ms (absolute deadline, counting acquisition and the admission checks); cancellation acknowledgement 1000 ms.
- `test_D4_accepted_timeouts` (disposable DB) checks:
  - the constants;
  - `SHOW` values on a live service connection;
  - the cap with a 1200 ms deadline;
  - that a 60 s request stays within the 5000 ms total (the 3000 ms statement bound fires first);
  - that idling inside a transaction for more than 2000 ms ends the session.
- The S1 docstring that called the 3 s / 1 s values "reused from the read profile" is corrected.

### D5 — T46 inventory: PREPARED FOR REVIEW (T46 NOT passed; C-PUBLIC-H BLOCKED)

- `tests/test_db_inventory.py` enumerates every routine, type and language usable by L after 001–009, with the provenance of each privilege. Provenance kinds: `PUBLIC(default)` (built-in default ACL), explicit `PUBLIC`, `GROUP` (`dpt_catalogue_reader`), `L`, `member:<role>`, and owner.
- Result: 3237 routines (3236 `PUBLIC(default)`, 1 `GROUP` = `dpt_guard.principal_id()`), 725 types, 4 languages (`c` and `internal` untrusted; `plpgsql` and `sql` trusted; all `PUBLIC(default)`).
- Binding: server 16.16 (`160016`), database image `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`, the nine migration names with their SHA-256 values. Content SHA-256 (canonical JSON): `9e902bade94cb0c49cd85432e11b02a3971fd06c80bf7dc415e37f84c3c1d73b`.
- Committed as `service/tests/allowlists/t46_candidate.json` (status text "CANDIDATE - pending independent review; NOT an accepted allowlist; U03-T46 NOT PASSED"; one row per line for review; file SHA-256 `6c8757337d5f5b0f37ca2ea19250612af3be009e680073fe328b4a0130c5ef31`).
- The deterministic comparison checks the live inventory against the committed candidate (exact; additions, removals and provenance changes fail; binding mismatches fail). The inventory is identical for a second, independently provisioned LOGIN. Negative control: a `GRANT EXECUTE … TO dpt_catalogue_reader` inside a rolled-back transaction is detected as an added `GROUP` row.
- **Not self-approved.** The comparison passing means "matches the candidate", not "T46 passed".

## 3. Implementation changes

- **Sign-in** (`principal/oidc.py`, new):
  - AT-01 to AT-20 with the exact rule (f) callback order (T11 → T14 → T8 → T9 → T10 → T4/T3) and rule (g) start classification (T0/T1/T2/T2a).
  - Lineages and generations; tombstones until creation + 300 s; ≤ 64 records; AT-11 start-time session disposition.
  - AT-17 compare-and-issue (1)–(6), including PV-27 (exact thumbprint) and the binding-registry epoch.
  - AD-4 budget: reservation, success release, failure conversion exactly once (also on cancellation).
  - Cookie neutrality; `__Host-` cookies.
- **Proof** (`principal/proof.py`, new):
  - PV rules in service code: strict parsing with size caps; header members {alg, kid, typ}; RS256 only; key eligibility; RFC 7638 thumbprint.
  - The PV-24 cache: fresh 300 s, transient fallback 900 s, discovery hard cutoff 3600 s, unknown-kid refresh at most once per 60 s, single-flight, cache-owned refresh with the D_r discard.
  - joserfc 1.8.0 verifies signatures only.
- **HTTP** (`app.py`):
  - `POST /v1/auth/start/{en,th}`: AT-01 Origin (missing refused) and Sec-Fetch-Site; AT-14 urlencoded body ≤ 256 B and no query; 303 with `Location`.
  - `GET /v1/auth/callback`; AT-04 405 + `Allow` before any lookup.
  - One fixed 401 failure with no `Set-Cookie` (AT-08), including T11.
  - The 5000 ms request deadline.
  - `Referrer-Policy: no-referrer` and `Cache-Control: no-store` on every response.
  - `build_auth` wires the H1 back channel (pinned CA, fixed address map, two workers).
  - `main()` now loads the bindings, verifies them at lifespan start, runs a 1 s purge loop and reloads on SIGHUP. These were S1 gaps.
- **Config** (`config.py`): a closed `oidc` section (https-only endpoints; the client secret by file path only) and `logins`.
- **D-items:** `startup.py` (D1 allowlist); `broker.py` (D4); `backchannel.py` (H1-5 strict result acceptance at D; the `late_rejected` counter).
- **Bookkeeping:** `session.py` (side-effect-free `peek`); `primitive.py` (binding epoch, last-change per LOGIN, unique subject lookup); `activation.py` (`on_change`).
- **Deps:** `pyproject.toml` and `requirements.lock` (D1).
- **Compose:** `compose.yaml` passes `DPT_DB_IMAGE` (T46 binding) to the tests.
- **Tests:**
  - new suites: `test_oidc_proof.py`, `test_oidc_transactions.py`, `test_oidc_routes.py` (incl. IV-2), `test_db_rotation.py`, `test_db_inventory.py`;
  - new support: `support/oidc_issuer.py`, `support/operator.py`, `runtime_containment.py` (T29), `t39_driver.py` (T39), `allowlists/t46_candidate.json`;
  - updated: `test_static_startup.py` (D1, D2), `test_db_admission.py` (D4; the T34 expectation follows D4), `test_h1_backchannel.py` (acceptance boundary).
- **Manifest reconciliation:**
  - Beyond the pre-write list: `principal/session.py` and `principal/activation.py`.
  - Listed but not changed: `Dockerfile`, `principal/{audit,errors}.py`, `tests/{test_db_privileges,test_units}.py`, `tests/support/{dbharness,issuer,pki}.py`.
  - The S1 manifest-granularity limitation stays recorded as it was.
- **Error envelope** (recorded, not changed): the frozen `Post30SafeError.v1` of the first read-only web-slice ADR is `{schema:"post30.error.v1", code, message, request_ref}`; S1/S2 emit `{"schema":"Post30SafeError.v1","code":…}`. This is a conformance question for the reviewer and the U05/U07 owner.

## 4. B-1 / B-2 / B-3 status

- **B-1:** U03 implemented in the disposable scope, sign-in included. **ACCEPTANCE PENDING** (review; PARTIAL tests below).
- **B-2:** VERIFIED WITH CONDITIONS → D1 resolved (1.9.11, verified, allowlist); D2 **open** (bounded exception candidate). Not marked fully satisfied.
- **B-3:** H1 DEMONSTRATED (S1, 19 tests) + S2 `test_50_result_acceptance_boundary`. H1-1 to H1-7 review:

  | Rule | Tests |
  |---|---|
  | H1-1 one deadline | `_run_fault` D = admission + 4000 ms in every fault; the callback shares `bc_deadline` across discovery, key set and token |
  | H1-2 no DNS / pinned CA | 01 proxy ignored, 23 wrong CA, 24 wrong host, 25 expired, 26 unknown host, 27 plain HTTP, 22 redirect |
  | H1-3 per-operation remaining time | 10 to 14 (connect, handshake, headers, body drip, no response), 20/21 oversize |
  | H1-4 two workers, slot held until return | 30, 31 |
  | H1-5 late result discarded, sockets closed | 15, 40, **50** |
  | H1-6 containment measured | every fault case records thread return − D ≤ 250 ms |
  | H1-7 blocker rule | not triggered |

  - **Result acceptance vs worker completion.** Acceptance is strict at D with no grace: a completed result whose acceptance step runs at exactly D is discarded, and at D − 1 ns it is accepted (`test_50`). Worker-completion granularity (≤ D + 250 ms, measured) bounds resource containment only and never extends acceptance. Cleanup: the slot returns with the thread; no fd leak (test 40).
  - H1 is demonstrated, so no H1a handoff is needed. The client was not changed.

## 5. Traceability matrix U03-T01 to T47

Legend: PASS = executed in S2 (or S1, unchanged code path) with the stated evidence; PARTIAL = some cases executed, the rest named; CANDIDATE = mechanism only, review pending; NOT RUN = not executed, reason given. No row is an acceptance.

| ID | Status | Evidence (suite :: tests) / gap |
|---|---|---|
| T01–T05 | PASS | `test_db_admission` (T01, T02, T03a/b/c, T04, T05) |
| T06 | PASS | `test_units` T06 (idle, absolute, cap, generation); rotation on authentication: `test_oidc_transactions` T1/T2a/T3 (AT-11, AT-06) |
| T07 | PASS | `test_units` T07 (in-memory store; restart ends every session); no persistence exists |
| T08 | PARTIAL | (b), (c): `test_db_iv1` 6 and `test_db_rotation` b; (e) R8 probe: `test_db_rotation` c; (a), (d), (f): `test_primitive` T32/T47 and `test_db_admission` T10 (in-process and broker); (g) another subject active throughout: NOT RUN as a DB case |
| T09 | PASS | `test_units` T38 / read admission |
| T10 | PASS | `test_db_admission` T10 ×3 + D4 |
| T11 | PASS | `test_db_privileges` T11 (M1–M7, M9, M11–M13) + `test_db_inventory` M8, M10 (S2) |
| T12, T13 | PASS | `test_db_privileges` T12, `test_db_admission` T13 |
| T14 | PASS | `test_units` T14 |
| T15 | PASS | `test_static_startup` T15, `test_oidc_routes` T15/AT-15, T39 running container |
| T16 | PASS | `test_units` T16 |
| T17–T19 | PASS | `test_db_admission` T17, `test_db_privileges` T18, `test_db_zz_rollback` T19 |
| T20–T23, T26 | PASS | `test_static_startup` (T20 incl. D1/D2) |
| T24 | PASS | `test_oidc_proof` (APP03-T42 rows: header, alg, typ, kid, claims, at_hash, signature, size) |
| T25 | PASS | `test_primitive` T25 |
| T27 | PASS | `test_db_admission` T27 |
| T28 | PASS | `test_oidc_routes` AT04 (405 + Allow, no lookup), AT01/AT14 refusals; `test_oidc_transactions` T1 AT-11 (a)–(d) |
| T29 | PASS | `runtime_containment.py` in the final runtime image: 12 checks, 0 failures |
| T30–T35 | PASS | `test_primitive` T30–T33; `test_db_admission` T34 (updated for D4), T35 |
| T36 | PARTIAL | service-side record states at each boundary (`test_activation`); no integrated crash/restart at every R1–R8 boundary with the running service: NOT RUN |
| T37 | PASS | `test_activation` T37, `test_db_admission` bootstrap and role OID |
| T38 | PASS | `test_units` T38 |
| T39 | PASS | `t39_driver.py`: stdout/stderr DG-1 only, persisted log read, no needle, log policy json-file/1m/2 |
| T40 | PASS | `test_oidc_transactions` (APP03-T58–T64, T71–T73) + `test_oidc_routes` AT08 |
| T41 | PASS | `test_oidc_proof` (APP03-T65, T66, T74, T76, T77) + PV-27 issuance test |
| T42 | PASS | `test_h1_backchannel` 20 tests + `test_oidc_proof` T77 |
| T43 | PASS | `test_db_privileges` T43 |
| T44 | PASS | `test_primitive` T44 |
| T45 | PARTIAL | initial activation, rotation fence, ambiguous R8, interrupted R8 (R-o), unverifiable facts, D3 premise, reload in window (`test_db_rotation`); NOT RUN: binding/scope change without R5, R8 bound exceeded, restore of database + mount |
| T46 | CANDIDATE | `test_db_inventory`; review pending |
| T47 | PARTIAL | I-PUB P-1–P-15 (`test_primitive`), I-ADM F-1–F-8 (`test_units`), I-AUTH via the AT-20 rows (`test_oidc_transactions`; the A-1–A-20 row numbering was not mapped one-to-one), I-ROT R-e/k/l/o/r (DB) and R-m/n/p/q (`test_activation`); R-b/c/d/f/g/h/i/j not each run as a named case |

## 6. Tests

Images (local, disposable tags): test `dpt-u03-svc:s2-test` `sha256:c90f4be7a2c4cc0523791f9c5dcb38c7bf155fbd11f7b6a1b0b516d78bf0ad60`; runtime `dpt-u03-svc:s2-runtime` `sha256:49e872a5f6859768e98bf089eb81511665abdf998abe7aac7ad7778484d5d4d1`. Database `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`. The S1 images are kept.

| Run | Scope | Result | Evidence (SHA-256 of the private original) |
|---|---|---|---|
| offline2 | every suite without the database (earlier image) | 187 run, OK, 45 DB tests skipped | run log retained privately |
| mutation M1–M6 | six deliberate defects, one at a time (T4 not burned; extra header member; acceptance grace; budget after lookup; Authlib guard removed; PV-27 thumbprint ignored) | **all six killed** (5, 5, 1, 2, 1, 2 failing tests) | six logs retained privately |
| full1 (`dpt-u03-s2full1`) | whole suite, disposable PostgreSQL 16.16 | **186 run, 2 failed, 1 error, 1 skipped (exit 1)** | `run.log` `d0454ecbd63a0997ce76f9469070235d37d0a855bbfed96de216b5adf07f73d2` |
| full2 (`dpt-u03-s2full2`), final code | whole suite, disposable PostgreSQL 16.16 | **187 run, 186 passed, 1 skipped, 0 failed (exit 0)**, 697.6 s | `run.log` `4e3b6fdf8e4587e4e45381fafd47158c09c3be5ed88c0277d690c54e2ea46bb0` |
| T29 | probe in the final runtime image | PASS, 12 checks, 0 failures | `4c9572c3b7c75ab3a1229fbed9294e9d8775e7a1ce94cfbb6da22595b1db2a9d` |
| T39 | running final runtime container (`dpt-u03-s2t39c-*`) | PASS; statuses 200, 401, 401, 400, 303, 405, 405, 400, 404; stdout/stderr and the persisted json log hold only DG-1 lines; log policy json-file / 1m / 2 | `9c38da48f4d6f040ea788e04e0108154b44e8c0bf1399ffae6ba4ebdf17e418c` |

**full1 failures (preserved, not hidden):**

1. `T11_M8_M10.test_M10_catalogs_authid_and_activity`: the test filtered `pg_stat_activity` on `state` and `backend_type`, which PostgreSQL hides from L for another role's backend, so it saw no row. Test defect; fixed to filter on `usename` and `pid` only.
2. `T46_Inventory.test_deterministic_comparison_with_committed_candidate`: the diff helper subtracted a set from a map (`TypeError`). Test defect; fixed. The content hashes were already equal in that run.
3. `T45_Procedure.test_z_D3_reload_during_window`: the earlier D3 premise test had just reloaded the configuration, so at this test's anchor L + V_max lay beyond the wait budget. The operator refused (fail-closed, correct) **before** it examined the reload, so the reload was never recorded. Corrected in the disposable operator: reload detection now runs before the budget check and is written to the ledger (`R7_reload_restart`) even when the fence is then refused. The test now also asserts the ledger order `anchor → R7_reload_restart → R7_unestablished → quarantine`. Refusal behaviour is unchanged.

After the fixes, full2 ran every suite on the final code with no failure. The mutation runs predate fix 3, which touches only test support.

Selected full2 observations:

- **D4:** `SHOW` gives (`3s`, `2s`) at full deadline and (`1186ms`, `2s`) with a 1200 ms deadline; the capped slow statement ended at 1205.5 ms; a 60 s request ended at 3015.9 ms (the 3000 ms statement bound fires first; the total stays under 5000 ms); idling more than 2000 ms in a transaction ended the session.
- **T46:** live content SHA-256 = committed candidate `9e902bad…1d73b`; diff empty in all three classes; the negative control was detected and rolled back.
- **M10:** catalogs readable as PUBLIC allows; `pg_authid` refused (42501); another role's query text shown only as `<insufficient privilege>`; the marker was not visible.
- **D3 premise (`test_y`)** — an authentication was started under a 30 s timeout, the value was then reduced to 2 s, then R1 and R5 ran:
  - naive rule (the value at t_N only): the fence "completed after 9 checks" and the old secret's in-flight authentication was then **established**. That is the hazard;
  - D3 bound: the fence was unestablished (bound beyond budget), the LOGIN was quarantined and stayed NOLOGIN, and the old secret's authentication was **refused (28000)**;
  - in both cases the in-flight authentication was not visible in `pg_stat_activity`.
- **Reload in window (`test_z`):** history recorded one reload (`v_s` 2); ledger `anchor → R7_reload_restart → R7_unestablished → quarantine`.
- **Unverifiable facts (`test_e`):** an unreadable load time, an unreadable maximum and a unit mismatch each failed closed.
- **Resources:** after each run 0 `dpt-u03` containers, 0 volumes, 0 networks. The preview container was observed "Up 2 hours (healthy)" at 18:08Z; recorded only.

## 7. IV-1 / IV-2

- **IV-1:** the S1 measurements stand (an in-flight authentication keeps the timeout in force when it began and is not listed in `pg_stat_activity`). S2 adds the D3 premise test (§6): under the naive rule, an old-secret authentication begun before R1 was established after a "complete" fence; under the D3 bound the fence was refused, the LOGIN quarantined and the same authentication refused.
- **IV-2: executed** (disposable synthetic issuer over real TLS on loopback through the production `build_auth` wiring and H1 back channel). The full sign-in completed (discovery, key set, token; 200 with the session cookie); an issuer certificate from an untrusted CA failed closed (401, no `Set-Cookie`, no issuer request completed). No live Keycloak.

## 8. T46 binding

See §2 D5. Binding = server version 16.16 / `160016`, database image digest above, migrations 001–009 with SHA-256, content SHA-256 `9e902bad…1d73b`; reviewed by nobody yet.

## 9. Private retention

- The private vault exists outside every Git repository and is not inside the OneDrive folder (Documents is not redirected). Its folder ACL also grants a local sandbox-users group read and execute; this is recorded for the Owner and not changed. Path: recorded only in the Owner's private records.
- S1 originals: all 11 S1 evidence files were found in the S1 session scratch area and copied unchanged. Each SHA-256 equals the value in the S1 report §13. None was missing; nothing was overwritten.
- S2: 85 files were copied without overwriting (no mismatch, nothing missing) and a SHA-256 manifest was written and verified: SHA-256 `75cad7fbab90fb19086553d74ec804d7ae540e3dd5686a9f53840fb353c599fe`. They are:
  - the D1 advisory, release and provenance records with both wheels;
  - the D2 probe;
  - the offline, inventory, full1 (including its failures) and full2 run evidence;
  - the final T29 and T39 records;
  - the six mutation logs and mutants.
- Generated secrets were throw-away synthetic values inside disposable containers; none is in any record.

## 10. Checkpoint SHA and changed files

- Branch `feat/p30-u03-disposable-principal`, local only: `0459555` (S2 opening, manifest) → **`c9b7045bdcbf8cf1d7835386d5f418c72a523788`** (S2 code; the tree that full2, T29 and T39 ran on) → the S2 records commit (this report; see `git log`). Nothing pushed.
- Code commit: 26 files, 7728 insertions, 63 deletions.
  - New (13): `service/principal/{oidc,proof}.py`; `service/tests/{test_oidc_proof,test_oidc_transactions,test_oidc_routes,test_db_rotation,test_db_inventory,runtime_containment,t39_driver}.py`; `service/tests/support/{oidc_issuer,operator}.py`; `service/tests/allowlists/t46_candidate.json`.
  - Modified (13): `service/{app.py,config.py,compose.yaml,pyproject.toml,requirements.lock}`; `service/principal/{activation,backchannel,broker,primitive,session,startup}.py`; `service/tests/{test_db_admission,test_h1_backchannel,test_static_startup}.py`.
- Records commit: this report, [[2026-12-05_IMP-APP-01_S2_Summary]], [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]], [[2026-12-05_IMP-APP-01_PR_Description_Draft_S2]], the task note, `Agent_Run_Log`, `Change_Log` and `Project_Status`.
- Unchanged: migrations 001–009, `web/`, `matching_math/`, ETL and media tooling, data, the accepted contracts and receipts, and every S1 record.

## 11. Remaining blockers

1. Independent review (handoff written; reviewer not commissioned; the author cannot review).
2. D2 decision (ADR §4.6 exception E-SUB-1, docs-only amendment).
3. D3 decision (W-R7 (ii) amendment; C-PROV adoption before live use).
4. T46 review (C-PUBLIC-H BLOCKED until then).
5. PARTIAL tests: T08 (g), T36 integrated restarts, T45 remaining cases, T47 named-row mapping.
6. Provisional names (success schemas; callback failure status) and the error-envelope conformance question.
7. Publication: needs a separate Owner authorization (LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED).

## 12. Gates (unchanged)

C-PUBLIC-H BLOCKED; C-REVAL, D-KC-C, D-TLS, C-PROV; U05 gates; U06 NOT DEMONSTRATED; UP-G1 BLOCKED; LR-08-B pending; all U01 gates; G-IND NOT SATISFIED; Q-F PENDING; U01 BatchA unauthorized; U01 acceptance 0/169; Scope C and PR #8 unchanged. No receipt written (one immutable receipt per task, at acceptance only).
