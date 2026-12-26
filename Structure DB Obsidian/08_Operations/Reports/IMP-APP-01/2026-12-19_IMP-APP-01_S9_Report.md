---
id: IMP-APP-01-S9-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-19
tags: [doomparfum, implementation, p30-u03, b-2, t46, t39, review-remediation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S9: independent review remediation (Post-PR42 consolidated review)

PUBLIC_SAFE. This is the author's report for S9 on `feat/p30-u03-disposable-principal`. It is not a review, a gate approval or an Owner decision. **The verdict on U03 acceptance stays BLOCKED.**

## 1. Authority and classification

- **Instruction:** Owner instruction "DoomParfum By TK — Integrated Development S9: Independent Review Remediation", Topics A, B, E, G and H. This report covers the IMP-APP-01 scope. W-R7 (Topic C) and M6-PX (Topic D) have their own reports. PR #42 records (Topic F) are recorded on their own branch.
- **Classification (DEVELOPMENT_WORKFLOW §3.6):** B. The work corrects defects and closes evidence gaps inside the accepted U03 r7, SUS-1 r8 and Stack ADR r4 contracts, under the existing disposable-development authority, with the same task, branch and (not yet created) PR. No contract changes, so no class C amendment was needed for this scope.
- **Input:** *Post-PR42 Consolidated Independent Technical Review*, by fresh non-author reviewers, held privately. Size 51,166 bytes; SHA-256 `7a59248dfd76fb91f9cc4c480f52c86f48704b4a9a874b3ea8b13893b95cd7fb`. It was verified at the start and the end of S9 and preserved byte-for-byte. Backend verdict: **BLOCKED for acceptance**. B-2: **INSUFFICIENT EVIDENCE**. T46: **INSUFFICIENT EVIDENCE**.
- **Constraints kept:**
  - disposable resources and synthetic values only;
  - no new runtime dependency and no pin change;
  - migrations 001–008 byte-for-byte;
  - no W-R7 or M6-PX semantics ahead of their merge;
  - no use of the Owner's cached GitHub account; no push, PR, merge or self-approval.

## 2. Start state

| Item | Value |
|---|---|
| Branch tip at start | `10e633e09fd65239724553a50d7aa08f5665e20f` (S8 records) on `b84406117c142d08c5e3937d23c47b40d8e8a595` (S8 code) |
| Integrated main | `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` (PR #41 merge, second parent of `cd7e980`) |
| RED baseline | the new S9 tests against `10e633e` code: 14 failures, 3 errors (reproduction of findings 1–5) |

## 3. Commits (S9)

| Commit | Content |
|---|---|
| `54be518df114482fda6a95ddb5b4bed571cfcc04` | Fixes for findings 1–5 (`app.py`, `broker.py`, `oidc.py`, `primitive.py`, `session.py`). New tests: `test_s9_review_remediation.py` (23), `test_db_s9_remediation.py` (2), `test_s9_a1_oracle_residuals.py` (8), `test_s9_dependency_applicability.py` (4), `test_b2_closure_s9.py` (12). The T46 S9 oracle `test_db_t46_s9.py` and candidate `allowlists/t46_candidate_s9.json`. B-2 probes `b2_closure_probe.py` and `fips_probe.py`. T39 stack driver `t39_stack.py` |
| `4bee6a820b6cecc6c665e5bf2c812f45a0d780ac` | Test-only. T39 driver fixes: the `http` helper shadowed the module, and the pacing timestamp was wrong. The pure log oracle `case_findings` and its controls `test_s9_t39_stack_detectors.py` (9). **This is the image source and the code checkpoint under review.** |
| records commit | This report, the summary, the review handoff, the publication packet, the task note, Change_Log and Agent_Run_Log |

`requirements.lock`, `Dockerfile`, migrations 001–008 and the A1-core conformance module are unchanged since `b844061`.

## 4. Topic A: backend findings (reproduce → regression test → fix → verify → negative controls)

| # | Finding (review) | Sev. | Reproduced (RED on `10e633e`) | Fix | Regression tests |
|---|---|---|---|---|---|
| 1 | AD-4 budget ordering: callback body presence classified before admission | MEDIUM | yes | `app.py` passes body presence as a callable. `oidc.py` evaluates it only after `admit_callback`, inside the exactly-once cleanup (`try/finally`) that releases or converts the slot. | `S9_F1_CallbackAdmissionOrder`: 5 tests, including a budget refusal that classifies nothing, a probe failure still converting once, the structural refusal first, and a positive control |
| 2 | Broker can start operation work after D | MEDIUM | yes | `broker.py`: one absolute deadline per request (context variable). Every setup phase is capped by the remaining budget (`_before`). Acquisition waits only the remaining budget. A fresh `now < D` check runs immediately before the operation is scheduled. No connection attempt at or after D. | `S9_F2_BrokerDeadline` (5) and the DB test `test_F2_operation_never_starts_after_D_on_the_real_driver` |
| 3 | PH-8/PH-10 record transitions diverge on session expiry | MEDIUM | yes | `session.py` gets an `on_expired` hook. `primitive.py`: `_session_expired` and the `revoke_login` sweep cover records whose session already left the store. Confirm classifies an expiry-only end as EXPIRED, and INVALIDATED takes precedence when revocation came first or in the same step. | `S9_F3_RecordTransitions`: 8 tests covering both orders, the same step, the wrong owner and the capacity slot |
| 4 | AT-16 terminal retention | MEDIUM | yes | `oidc.py` `_terminal`/`_compact`: an atomic terminal transition keeps only the terminal metadata. Verifier, nonce, state, intent and owner are purged. Lineage keeps only bounded session references under serial renewal. | `S9_F4_TerminalRetention` (4) |
| 5 | M7 start-up check weaker than the bound function profile | MEDIUM | yes | `broker.py` M7 compares the exact fixed value `search_path=pg_catalog,dpt,pg_temp` (migration 005:14–16). The shipped definition is unchanged. | `S9_F5_M7StartupValue`, and the DB negative `test_F5_m7_refuses_an_unexpected_fixed_value` |
| 6 | T39 scope: predetermined handles could not show matched-transaction or issued-session failures | MEDIUM | n/a (evidence gap) | New `tests/t39_stack.py`. It runs a fully provisioned disposable stack: PostgreSQL 16.16, a synthetic HTTPS issuer, and the **running runtime container** under the fixed DG-4 log policy. 19 cases drive real matched failures and issued-session failures, as in §5. | §5 |
| A1-res | LOW residual A1 test-oracle gaps | LOW | n/a | Test only. Frozen size limits 2048/16384/4096 with exact boundaries. Deep value snapshots. 405 leaves state unchanged. Query-parser and admission spies for a malformed duplicate transaction cookie: admitted, never classified, no provider call, failure counted, nothing outstanding. | `test_s9_a1_oracle_residuals.py` (8) |
| A4 | Preserve A1-3 and AT-04-M1 r3 | — | — | No change to the A1-core conformance module. | `test_a1_core_conformance` (9 OK, in the image) and the 8/8 mutation controls (§6) |

**Not changed:**
- the A1-core contract;
- migrations 001–008;
- the runtime dependency set and `requirements.lock`;
- the `Dockerfile`.

The current malformed-cookie path still runs the query parser before classification. This was observed and asserted, and it is within AT-20, because the parser runs after admission and touches no state.

## 5. T39 on the running container (finding 6)

**Method (`tests/t39_stack.py`, run on the host):**
- One disposable stack per run, with uniquely named, labelled resources:
  - an internal network with no egress;
  - throw-away PKI;
  - PostgreSQL 16.16 at the pinned digest with TLS and SCRAM;
  - migrations and provisioning from the exact LF source tree;
  - a synthetic HTTPS OIDC issuer (test image) with a verified synthetic subject;
  - the **runtime image** as the service, under the fixed DG-4 log policy (`json-file`, `max-size 1m`, `max-file 2`), with a read-only root, all capabilities dropped and `no-new-privileges`.
- Each case runs as a short-lived driver container.
- After **each** case, the host checks the service's new stdout/stderr (`case_findings`) against:
  - the closed DG-1 shape (only periodic events while requests are handled);
  - the static needles;
  - every sensitive value that case used: transaction handles, state, codes, nonces, PKCE challenges and issued session secrets.
- At the end it also checks every token the issuer minted, and the persisted json-file logs.
- Pacing keeps the frozen start rate (10/60 s) and failed-attempt budget (5/60 s) from refusing a case. Each failure case is followed by a successful sign-in, which proves the budget still admits callbacks.

**Cases (19, 13 classes):**
- Positive sign-in.
- **Matched-transaction failures:** back-channel deadline, bad signature, concurrent-in-exchange, expired token, `invalid_grant`, `iss` mismatch, provider denial, completed-transaction replay (tombstone), state mismatch, token endpoint 500, unbound subject, unknown `kid`, wrong audience, wrong nonce.
- **Issued-session paths:** AT-06 fixation revoked, AT-11 start revokes, session end and reuse (LO-01/LO-02), issuance cap failure.

| Run | Images | Result | Cause / note |
|---|---|---|---|
| `t39s-a` | `s9a` | FAIL | driver defect: the `http()` helper shadowed the `http` module, so every case errored. Fixed in `4bee6a8`. |
| `t39s-b` | `s9a` | FAIL | 1 case (`m_invalid_grant`): the second start got 429. Pacing stamped requests before the driver started and pruned them too early. Fixed in `4bee6a8`. No service defect: the limiter behaved as specified. |
| `t39s-c` | `s9a` | **PASS** | 19/19 cases, 0 step failures, 308 sensitive values + issuer tokens with 0 hits, only DG-1 lines, persisted logs equal the streams, log policy matched, 0 resources left |
| ``t39s-final`` | **`s9b`** | **PASS** | 19/19 cases, 13 classes, 0 step failures, 308 sensitive values + issuer tokens (34 token requests), 0 hits, only DG-1 lines, persisted logs equal the streams, log policy matched, 0 resources left |

The oracle's sensitivity is proven separately. `test_s9_t39_stack_detectors` (9) plants a sensitive value, every static needle, an extra field, a duplicate key and a non-periodic lifecycle event, and requires a failure for each. A clean-window control passes. The S8 34-case refusal-class driver `t39_driver.py` (phase 1) was re-run on the `s9b` pair: PASS (34 cases inspected, case map matches, no uncovered class).

## 6. Topic B: B-2 exact-image evidence

### 6.1 Images

| Pair | Source | Runtime index digest | Test index digest | Runtime platform manifest / config |
|---|---|---|---|---|
| `s9a` (intermediate) | `54be518` (91 files, 0 CR) | `sha256:e64716e5a7167ad4cdecc20539929ebe8de869d2cb9a45a337268da12c58a790` | `sha256:4bfa0e44400aab69f1bcb316225ee1ff901786a776a1fbd670d086d70b3b9d45` | `bd559184a475d8114b5fb3df04daf03c69b2242a2c5f96b8e5f51e9af5e87483` / `389f6eebfea0e119f80be541a00466b45b29d2a0d1fc84f977ccd536eb73685e` |
| **`s9b` (final)** | `4bee6a8` (92 files, 0 CR) | `sha256:b5d8952476234c256d5a10957ca4216c2a68bf7918406a7a40a9cfd1874c89c0` | `sha256:0cbc6b577b6221cece5ee6197abfbe256b9d10e439ea06872b3150bb04c01cb9` (platform manifest `377908655894f94c2ee9c7cf6f1a3b4b46ad0b05d76f2a955da7b2b876e0959f`) | `bd559184a475d8114b5fb3df04daf03c69b2242a2c5f96b8e5f51e9af5e87483` / `389f6eebfea0e119f80be541a00466b45b29d2a0d1fc84f977ccd536eb73685e` (identical to `s9a`) |

Base images: `python:3.14.10-slim-trixie` and the PostgreSQL 16.16 test database, both at their pinned digests, plus the unchanged hash-enforced 20-package lock. The runtime content is identical for `s9a` and `s9b` (same platform manifest and config). The image IDs differ only by build attestation.

### 6.2 B1: non-FIPS on the exact images

`tests/fips_probe.py` runs inside each image (`--network none`):
- **CPython:** OpenSSL 3.5.9 (`libcrypto.so.3`). `_hashlib.get_fips_mode()` = 0, `EVP_default_properties_is_fips_enabled` = 0, and no FIPS provider is available. There is no FIPS module file in `MODULES_DIR` and no FIPS directive in the configuration.
- **cryptography:** OpenSSL 4.0.3, `_fips_enabled` false.
- **Kernel:** no FIPS flag.
- **Control:** with an `OPENSSL_CONF` that sets `fips=yes`, 4 indicators trip.

Result: `non_fips = true` on both images.

### 6.3 B2: complete dependency closure (ADR r4 §4.6)

`tests/b2_closure_probe.py` runs inside each image:
- **Completeness:** every RECORD path and hash of every installed distribution. Unclaimed site-packages files are refused, except `README.txt`.
- **Process-reference forms:** subprocess, os spawn/exec/fork/popen, multiprocessing, ctypes `find_library`, platform helpers, `uuid1`/`getnode`, logging queue handlers and similar. These are searched across the full resolved source set.
- **Runtime closure:** the AST imports of `app.py`, `config.py` and `principal/*.py`, including deferred imports. The probe imports them all and loads `uvicorn.Config(...).load()`.
- **Classification:** every hit is classified as `definition`, `esub1`, `gated` or `text`. A gate failure, an unclassified hit or a stale classification fails the probe.
- **Native modules:** every native extension's undefined ELF symbols are checked for process creation.
- **Gates:** Linux platform; no `dictConfig` queue (only the pinned uvicorn callers, `log_config=None`); no platform-spawning callers; no forking server; no `uuid1`/`getnode` callers (only a pinned pydantic docstring); authlib PKCE-only (the service imports only `rfc7636.create_s256_code_challenge`; no `OAuth2Client`/`fetch_token` caller); uvicorn single-process.

**Result on both final images (`s9b-runtime` and `s9b-test`):**

| Check | Result |
|---|---|
| `ok` | true |
| Completeness | 20 distributions, every RECORD path present with an equal hash, no unclaimed file (`README.txt` allowed) |
| Runtime closure | 671 modules |
| Hits | 144 definition, 24 E-SUB-1, 33 gated, 19 text, 172 not loaded (outside the runtime closure). 0 unclassified, 0 stale (classification table: 23 entries). |
| E-SUB-1 set | exactly `psycopg/pq/_pq_ctypes.py`, `psycopg/pq/misc.py` and stdlib `ctypes/util.py` |
| Native modules | `cffi`, `cryptography` (`_rust.abi3.so`) and `pydantic-core`: no process-creation symbol |
| Gates | all ok |

`test_b2_closure_s9` (12 tests, in the image with the lock mounted) also passes. Its controls inject an unclassified hit, a stale classification, a gate failure (`sys` namespace `darwin`), a missing or mismatched or unclaimed file, native-symbol detection (`libpython` and `_posixsubprocess`), and uvicorn `workers=2`. The probe detects each one.

### 6.4 B3: dated re-verification of pins, digests and advisories (2026-12-19)

No pin changed. Each row has an explicit disposition, and any change is an Owner pin decision.

| Item | Pinned | Newer | Finding | Reachability (exact image) | Disposition |
|---|---|---|---|---|---|
| CPython | 3.14.10-slim-trixie (index digest unchanged) | 3.14.11 (released 2026-12-08; image tag pushed 2026-12-19) | gh-160923 / CVE-2026-119170, hashlib `-fips` property fetch for `usedforsecurity=True`. The changelog says: "only affects Python 3.14.10". | SHA-256 is used, but the impact needs FIPS mode. B1 shows FIPS off on the exact images. | **Not reachable under the verified non-FIPS posture.** That posture is now load-bearing. **Owner decision:** adopt 3.14.11 as a deliberate pin change before B-2 promotion (recommended). |
| CPython | 3.14.10 | 3.14.11 | gh-150751, http.client Content-Length and chunk-size grammar | The back channel parses responses from the configured provider over verified TLS | Low (trusted peer). Same Owner decision. |
| CPython | 3.14.10 | 3.14.11 | gh-158907 (proxy auth on 407), gh-160898 (getaddrinfo NUL), cookies, tar/zip/imaplib items | No proxy handler (an `OpenerDirector` with exactly one handler). Hosts come from validated configuration. No such modules are used. | Not reachable |
| Debian python3.14 | — | — | Debian python3.14 advisories | The image uses `/usr/local/bin/python3.14`; no `python3*`/`libpython3*` package is installed (in-image check) | Not applicable |
| OpenSSL (Debian) | 3.5.9-1~deb13u1 | — (trixie current) | CVE-2026-121481 (EVP_EncodeBlock near INT_MAX); CVE-2026-95690 (DTLS) | No attacker-sized encode path; no DTLS | Not reachable. `openssl-provider-legacy` is installed but not loaded (noted). |
| libpq5 | 17.12-0+deb13u1 | — | none open | — | Retained |
| PostgreSQL test image | 16.16-trixie at the pinned digest | tag re-pushed 2026-12-19 (new digest) | rebuild of the same tag | disposable test database only | Pinned digest retained |
| anyio | 4.16.0 | — | GHSA-g36m-r6gw-cj73 (≤ 4.16.0, high, no patch) | Affected API not used (S8 analysis, unchanged) | Not reachable; monitor |
| authlib | 1.9.11 | 1.9.12 (2026-12-16) | GHSA-2c3j-qwxw-7hg9 (range "≤ 1.9.11" while "patched 1.9.11"; self-inconsistent) | `OAuth2Client.fetch_token` unused (B-2 gate `authlib_pkce_only`) | Not reachable. Owner decision on 1.9.12. |
| starlette | 1.10.0 | 1.11.1 (2026-12-18; trailing-newline route fix) | `%0A` route suffix | `_admit` refuses raw ≠ decoded path before routing; `test_s9_dependency_applicability` shows `%0A` → 404 with no handler | Not reachable (verified) |
| psycopg | 3.3.9 | 3.3.10 (bug fixes) | no advisory | — | Retained |
| cryptography, fastapi, idna, opentelemetry-api, uvicorn | 50.0.2, 0.165.0, 3.20, 1.45.2, 0.54.0 | 51.0.1, 0.168.3, 3.22, 1.46.2, 0.58.0 | no advisory (OSV, PyPI, GHSA) | — | Retained |
| Other lock pins | annotated-doc 0.0.7, annotated-types 0.8.0, cffi 2.1.1, click 8.5.1, h11 0.16.0, joserfc 1.8.0, pycparser 3.12, pydantic 2.14.4, pydantic-core 2.50.5, typing-extensions 4.16.0, typing-inspection 0.4.5 | — | no advisory | — | Retained |
| Keycloak (provider design pin; outside the image) | 26.8.x | 26.8.3 (2026-12-15) | 37 CVE fixes, including CVE-2026-119605 (forged authorization code detaches another client's session, at the token endpoint), PAR fixes, and weakness #53927 (ECDSA trailing bytes accepted) | No provider is commissioned. The service verifies ID tokens itself. | **Owner/operational decision** at commissioning. 26.8.3 recommended as the minimum. Not an image change. |

OSV does not index GitHub repository advisories, so GHSA was queried separately.

### 6.5 B4: rebuild, parity, regression

All checks below ran on the **final `s9b` pair** built from `4bee6a8`, with `--network none` unless a disposable stack is named.

| Check | Result |
|---|---|
| Git-to-image parity (git blob hash of every file under `/app/service`) | runtime 16 of 16 equal; test 84 of 84 equal; 0 mismatch, 0 extra. The runtime excludes exactly `Dockerfile`, `compose.yaml`, `provisioning`, `pyproject.toml`, `requirements.lock` and `tests`. |
| E-SUB-1 (both images) | no failures; output byte-identical to S8 (`9b9fd143…`) |
| T29 runtime containment (lock mounted) | no failures; installed set equals the lock; output byte-identical to S8 |
| Static start-up with the lock mounted | 17 OK |
| A1-core conformance in the image | 9 OK |
| S9 static modules in the image (`test_b2_closure_s9`, `test_s9_dependency_applicability`, `test_s9_a1_oracle_residuals`) | 24 OK |
| B1 FIPS probe (both images) | `non_fips = true` |
| B2 closure probe (both images) | `ok = true` (§6.3) |
| Mutation controls (A1-core conformance, 8 mutants) | M0 passes; M1–M8 all killed; output byte-identical to S8 |
| T39 phase 2 (`t39_stack.py`, running container) | PASS (§5) |
| T39 phase 1 (`t39_driver.py`, 34 refusal cases) | PASS: 34 inspected, 25 asserted statuses, case map matches, no uncovered class, only DG-1 lines, persisted logs equal the streams |
| **Full suite** on the unmounted `s9b-test` image, disposable project `s9b-final` | **Ran 406 tests, OK (skipped = 3)**, 1,105 s; 0 containers, volumes or networks left |

**Skips:**
1. The superseded S3 T46 comparator. The S9 oracle replaces it.
2. CONTRACT-OPEN raw M6 at 005/006, pending M6-PX.
3. The lock comparison inside the test image. The lock is not copied into the image, so this is covered by the static start-up run with the lock mounted.

**Development runs before the final images:**
- The working tree with mounts: 373 OK, skipped = 3.
- The S9 DB tests: 11 OK.
- RED on `10e633e`: 14 failures and 3 errors.

## 7. Topic E: T46 independent prefix oracle

`tests/test_db_t46_s9.py` and `tests/allowlists/t46_candidate_s9.json`:
- **Expectation:** for every prefix (runner, 001–009), an independent, statement-ordered parse of the migrations gives the project routine ACLs and schema USAGE. Built-ins come from the source-defined S7 fixture `t46_expected_s7.json`, which is refused unless its migration hashes equal the repository's LF hashes.
- **Observation:** row-level effective ACLs. For a true array type, the effective ACL and its provenance come from the **element type** (`typelem`, `array_subscript_handler`). The source is reported as `self` or `element:<type>`.
- **Comparison:** raw and reachable are compared separately at every prefix. No observation-derived digest is used.

| Prefix | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 |
|---|---|---|---|---|---|---|---|---|---|
| Routines total | 3236 | 3236 | 3236 | 3236 | 3260 | 3266 | 3236 | 3236 | 3237 |
| Project routines raw / reachable | 0/0 | 0/0 | 0/0 | 0/0 | 24/0 | 30/0 | 0/0 | 0/0 | 1/1 |
| Project types (incl. the runner ledger) | 28 | 40 | 64 | 106 | 106 | 106 | 110 | 112 | 112 |

Differences against the independent expectation: **none at any prefix**. All **10 negative controls** are detected: raw missing; raw made reachable; raw extra with reachable 0; altered provenance; type prefix mislabel; built-in missing; built-in type provenance; language flip; fixture-binding tamper; and a rolled-back array-attribution probe (effective element ACL versus the S4 self-ACL attribution).

**Candidate:** `t46_candidate_s9.json`. File SHA-256 `21599cdc25dda3cb8698d37200dec771948a5a874c9f7da3ac360b5fb13bb777`; content SHA-256 `94da9411e65aba4d4e2c1b476410c9ebf06abcb5ecdab9a195c5c3a73bf94e33`. It holds 3,237 routines, 725 types and 4 languages, with `explained_differences` empty and status **CANDIDATE**.

**Status:** T46 is **not accepted**. Acceptance needs an independent review and the Owner's disposition. **C-PUBLIC-H stays BLOCKED** as a separate live blocker.

## 8. Topic G: per-finding reconciliation

Statuses use the instruction's vocabulary. AUTHOR-ADDRESSED means corrected and verified by the author. INDEPENDENT CLOSURE PENDING means that, plus an exact-SHA handoff prepared. No finding is marked INDEPENDENTLY VERIFIED, because no independent review of the S9 corrections exists yet.

| ID | Track | Reviewed SHA | Severity | Source | Correction commit | Regression evidence | Disposition | Closure status |
|---|---|---|---|---|---|---|---|---|
| BE-1 AD-4 budget ordering | IMP-APP-01 | `b844061` | MEDIUM | `app.py:348–374`, `oidc.py:407–425` | `54be518` | `S9_F1_*` (5); RED→GREEN; full suite | fixed | INDEPENDENT CLOSURE PENDING |
| BE-2 broker after D | IMP-APP-01 | `b844061` | MEDIUM | `broker.py:197–260,325–350` | `54be518` | `S9_F2_*` (5) + real-driver DB test | fixed | INDEPENDENT CLOSURE PENDING |
| BE-3 PH-8/PH-10 on expiry | IMP-APP-01 | `b844061` | MEDIUM | `primitive.py:412–476`, `session.py:76–108` | `54be518` | `S9_F3_*` (8) | fixed | INDEPENDENT CLOSURE PENDING |
| BE-4 AT-16 terminal retention | IMP-APP-01 | `b844061` | MEDIUM | `oidc.py:78–104,232–242,277–291,327–389` | `54be518` | `S9_F4_*` (4) | fixed | INDEPENDENT CLOSURE PENDING |
| BE-5 M7 start-up value | IMP-APP-01 | `b844061` | MEDIUM | `broker.py:102–108` | `54be518` | `S9_F5_*` + DB negative | fixed | INDEPENDENT CLOSURE PENDING |
| BE-6 T39 scope | IMP-APP-01 | `b844061` | MEDIUM | `t39_driver.py` | `54be518` + `4bee6a8` | `t39_stack.py` PASS on the final images (§5) | evidence added | INDEPENDENT CLOSURE PENDING |
| BE-A1 residual oracle gaps | IMP-APP-01 | `b844061` | LOW | `test_a1_core_conformance.py` | `54be518` | `test_s9_a1_oracle_residuals.py` (8) | tests added | INDEPENDENT CLOSURE PENDING |
| B2-1 no exact-image non-FIPS probe | IMP-APP-01 / B-2 | s8b images | gap | review §B-2 | `54be518` | `fips_probe.py` on the final images | evidence added | INDEPENDENT CLOSURE PENDING |
| B2-2 closure scan incomplete (ADR r4 §4.6) | IMP-APP-01 / B-2 | `b844061` | gap | `test_static_startup.py:53–64` | `54be518` | `b2_closure_probe.py` + `test_b2_closure_s9` (12) | evidence added | INDEPENDENT CLOSURE PENDING |
| B2-3 no dated re-verification | IMP-APP-01 / B-2 | — | gap | review §B-2 | records commit | §6.4 table (2026-12-19) | recorded; CPython 3.14.11, authlib 1.9.12 and Keycloak minimum raised | OWNER DECISION REQUIRED (pins) |
| B2-4 fresh image bindings after code change | IMP-APP-01 / B-2 | — | gap | review gate dispositions | `4bee6a8` | §6.1 and §6.5 | evidence added | INDEPENDENT CLOSURE PENDING |
| T46-1 exact prefix oracle unwired | IMP-APP-01 / T46 | `b844061` | HIGH | `test_db_t46_s4.py:221–259`, `test_db_t46_s5.py:70–100` | `54be518` | `test_db_t46_s9.py`, all prefixes equal, 10 controls | oracle wired | INDEPENDENT CLOSURE PENDING; T46 acceptance OWNER DECISION REQUIRED |
| T46-2 array ACL attribution | IMP-APP-01 / T46 | `b844061` | MEDIUM | `test_db_t46_s4.py:69–75` | `54be518` | element-ACL provenance + rolled-back control | fixed | INDEPENDENT CLOSURE PENDING |
| C-PUBLIC-H | live blocker | — | blocker | U03 r7 | — | — | unchanged | BLOCKED |
| M6-1 condition 3 vs M5/M10 | M6-PX | `16fae18` | HIGH | amendment §2 | `7a724b2`, `b8e8f2b` | `m6px-r4` measurement | corrected in design | INDEPENDENT CLOSURE PENDING |
| M6-2 dependency evidence incomplete | M6-PX | `16fae18` | HIGH | `m6px_r3_measure.sh:53–57`, `test_db_s6_t11_prefixes.py:161–176` | `7a724b2` | `m6px-r4` full `pg_depend` | corrected in design | INDEPENDENT CLOSURE PENDING |
| M6-3 effectivity circularity | M6-PX | `16fae18` | MEDIUM | §2.1, §5.1 | `7a724b2` | — | corrected | INDEPENDENT CLOSURE PENDING |
| M6-4 NC-9..20 unrun | M6-PX | `16fae18` | spec | §2.4 | `7a724b2` | — (test-only after effective) | re-specified with diagnostics | OPEN (by design until effective) |
| Raw M6 at 005/006 | U03-T11 | — | contract | M6-PX | — | — | unchanged | OWNER DECISION REQUIRED |
| W7-1 WAL coverage | W-R7 | `bf7e9bc` | BLOCKER | §6.9, C-11 | `81e3fa8`, `be09ecb` | — (design) | corrected in design; PB-1 open | BLOCKED (OD-W7-3) |
| W7-2 authority / Route B | W-R7 | `bf7e9bc` | BLOCKER | §6.11 | `81e3fa8` | — | corrected in design | BLOCKED (OD-W7-3, OD-W7-7; C-PROV) |
| W7-3 recovery / deadlines | W-R7 | `bf7e9bc` | HIGH | §6.7, §7 | `81e3fa8` | — | corrected | INDEPENDENT CLOSURE PENDING |
| W7-4 clause/oracle synchronization | W-R7 | `bf7e9bc` | HIGH | §6.3, §7, §12 | `81e3fa8`, `be09ecb` | — | corrected; 62-row T47 binding open | INDEPENDENT CLOSURE PENDING |
| W7-5 PB-2/PB-3 operational | W-R7 | `bf7e9bc` | BLOCKER | §9 | `81e3fa8` | — | kept operational | BLOCKED (OD-W7-4, OD-W7-5; C-PROV) |
| PR42-1 validator attribution wording | PR #42 records | `8fbaee1` | LOW | S3 Report §8 | `e4d2d90` | validator 57 → 57 | appended clarification (46 → 57 = Project_Status's 11) | INDEPENDENT CLOSURE PENDING |
| PR42-2 line-count erratum (214 → 408) | PR #42 records | `8fbaee1` | no issue | S3/S5 | — | — | preserved | no action |

## 9. Topic H: roadmap reassessment

The planned slice order is still P30-U03 → U05 → U06 → U07 (Backlog; Post-PR30 dependency and gate map). S9 changes none of its gates. **U05, U06 and U07 are not authorized**: passing U03 corrections do not authorize them, and none of them was started.

| Step | Depends on | State after S9 | Who acts |
|---|---|---|---|
| 1. Independent delta review of IMP-APP-01 S9 (`4bee6a8`, s9b images) | this handoff | ready | Owner commissions a non-author reviewer |
| 2. Owner pin decisions: CPython 3.14.11 (gh-160923), authlib 1.9.12, PostgreSQL test image re-pin; Keycloak 26.8.3 minimum at commissioning | B3 table | recommendations recorded; nothing changed | Owner |
| 3. If any pin changes, rebuild the images and repeat B1–B4, parity, T29, T39 and the full suite on the new exact images | step 2 | not started | author, under the existing disposable authority |
| 4. B-2 acceptance; then B-3 (H1 on the measured profile) | steps 1–3 | not promoted | Owner |
| 5. M6-PX r4 independent review, then the planning merge | M6-PX report §7 | ready for review | Owner |
| 6. W-R7 r9 review; OD-W7-3..7; C-PROV planning (OD-W7-5 (a)) | W-R7 report §4 | BLOCKED (PB-1..3) | Owner |
| 7. Apply the effective M6-PX semantics: raw M6 prefix pass/fail and NC-M6PX-1..20b (test-only) | step 5 merged plus scope authorization | not started | author |
| 8. Apply the effective W-R7 semantics: final T45, amended T47 (62 rows), interrupted/ambiguous R8 T36 | step 6 merged plus C-PROV | not started | author |
| 9. T46 Owner disposition on the candidate; C-PUBLIC-H stays a separate live blocker | step 1 (oracle review) | candidate only | Owner |
| 10. U03 acceptance | steps 4, 7, 8, 9 and the Human merge of the implementation PR | BLOCKED | Owner |
| 11. U05 → U06 → U07 | U03 accepted, U01 gates (G-IND, BatchA, 0/169), UP-G1, C-PUBLIC-H, separate planning and authorization | not authorized | Owner |

**Implementable now without new authority:** the step 3 rework if the Owner changes a pin, and any correction a delta review returns. Everything else waits on a review, an Owner decision or an amendment merge.

## 10. Validator and privacy

| Check | Result |
|---|---|
| Validator `database/validate_docs.py` (records working tree) | 41 errors. That is the unchanged branch baseline, with 0 new, 0 in the new files and 0 secret-pattern candidates. |
| Privacy and secret scan (added lines, records against `4bee6a8`) | 0 hits (vault path, local paths, accounts, e-mail, tokens, scratch paths) |
| `git diff --check` | clean (each commit) |
| Private review file (input) | re-verified at the end of S9: 51,166 bytes, SHA-256 `7a59248d…cd7fb`, unchanged |

## 11. Private evidence (hashes; available through the Owner)

The author produced all of this evidence. A reviewer should re-derive what they rely on. The private manifest (`SHA256SUMS.txt`, 244 files) hashes to `5a410a9f72be37b46434b7a01d0276f826e02890de07252b61e2e1419960d8cd`.

| Evidence | SHA-256 |
|---|---|
| Full suite `s9b-final` run log | `4ce7b81aa4f6387ae27f71b20769e988ebc646093bdba91b8db3160fa5f4cff4` |
| T39 phase 2 final (`s9b`) / run c (`s9a`) | `483488941898f1ea28f3b6c3dd986a177c2084a46bf9a5330cc95cfc5dd4f295` / `7115e361afcb09aa72464f8eacff193e7c2b2212c51bc382f7ec1a8815efa3d5` |
| T39 failed runs a / b (kept) | `85a52130829f2d989aafe254925089079d859fe7ccd9963d007de748c553a4de` / `2eb7c0d3d236058ce3d8dc1b14a860027afa6e6e8ae10f4db5cad19b6375f564` |
| T39 phase 1 final | `b49ff235d863adbccabd8e0724712fe8079eb900ff5fad8793498a0c83c65a04` |
| E-SUB-1 / T29 / static start-up / A1-core in image | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` / `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75` / `4b6feb372810bf46a93f4d3bec69c60b5d23b279063f32858ca088163e370085` / `6ac915df9ff0fea1629d8568493e1b6b373fd1dd149e8400060113298e0e70fa` |
| B1 FIPS probe (both images, identical) | `f7bb8fb118f0b6ae1f116516ade5f803445e7f92cfbc0be8bf021511c26af9c5` |
| B2 closure probe (both images, identical) | `86a00a23482f86eefaa7c8542bb3e0253698e981aa42e5c3f1ab5403c4bfe1ad` |
| B3 disposition table | `c00c0a93edbe9adc5516a8471feca7c7b4bbf1456d262ac52cc8171d9e8f69a7` |
| Mutation controls | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` |
| Parity / runtime manifests / test manifests | `04b9a30ff5936b2778f58da33604fb50828588f178e09f108d94715aa88b1bd6` / `4e93faa3a577e0f53dcb094ef155c6fc8541ad29ba12524b171c505b64322259` / `a6c574e30fb543dc647afbcd683b57b23eb9cba101d49f94c82ce1bbf64089e7` |
| Launchers: run / build / checks / parity / mutation | `00cc07301cb820c0a22d32edbf02e50d9cd796d6ddbc62cc68d4eaecaf0a378b` / `c30c5d5575bb3cdc4b87a8bdf889b06f76314fbe9e2f1ff5b9fb8f80c2f055c1` / `8cffc7195eab0de67989d3937aebeb1836ed591086002a9cedadae24ae23a43b` / `634cc57226f3f332cb41d50169b9affdacd32b246f88b8fa31c339175fda8530` / `778c5f031e7b1353050549c5dcc5e7153166aba43cff1acca4ae6a7615881aab` |
| Post-PR42 consolidated review (input, unchanged) | `7a59248dfd76fb91f9cc4c480f52c86f48704b4a9a874b3ea8b13893b95cd7fb` (51,166 bytes) |

## 12. Status

- **IMP-APP-01 / U03:** acceptance verdict **BLOCKED**. The author has addressed every source finding in this scope. Independent closure is pending for all of them. The contract-blocked items (W-R7, raw M6, T46 / C-PUBLIC-H) are unchanged.
- **B-2:** evidence complete for author review: B1, B2, B3, B4 and parity. **Not promoted**, and it depends on an independent review and the Owner's decision, including the CPython 3.14.11 pin decision. **B-3:** conditional and dependent on B-2; not promoted.
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.
- **Next:** the exact-SHA delta review ([[2026-12-19_IMP-APP-01_S9_Review_Handoff]]) and the Owner's pin and publication decisions.
