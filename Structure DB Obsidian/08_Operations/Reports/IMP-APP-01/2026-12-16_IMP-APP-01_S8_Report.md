---
id: IMP-APP-01-S8-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-16
tags: [doomparfum, implementation, application, p30-u03, a1-core, conformance, images, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S8: post-A1-core integration, conformance and successor images

PUBLIC_SAFE. This report covers the author's work. **Author verification is not independent closure.** The implementation verdict stays **BLOCKED**. Everything in S8 is local: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED` / `AGENT_CREDENTIAL_REQUIRED`.

## 1. Authority and permissions

| Kind | Items |
|---|---|
| Instruction | the Owner's "Integrated Development Continuation: Post-PR42" (chat, 2026-12-16), topic B (B1 to B4) |
| Standing authority | the Owner's "Part 2 Implementation Kickoff: P30-U03" (2026-12-04): B-1 disposable implementation, B-2 dependency/digest/lock/advisory re-verification, B-3 isolated H1 demo; local Git only |
| Authorized | local Git, Obsidian, disposable tests and images, private evidence, non-author review preparation |
| Not authorized | push, PR, merge, live database or Keycloak, real users or credentials, production mutation, migrations 001–008, W-R7 or M6-PX semantics, U05/U06/U07, web, catalogue |
| Class | **A**: continuation of IMP-APP-01 on its existing branch (`DEVELOPMENT_WORKFLOW.md` §3.6). No new task, branch or PR |

## 2. Start state

| Item | Value |
|---|---|
| Branch | `feat/p30-u03-disposable-principal`, head `11d5d96` (S7 records), clean |
| Remote `main` | `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`: the Owner merged PR #41 (Amendment A1-core) on 2026-12-15. A1-1 (E-SUB-1), A1-3 (success bodies), AT-04-M1 r3 and IDX-1 are therefore **effective** |
| PR #42 | OPEN, Draft, head `ebab200`, CLEAN; not a prerequisite for this work |

## 3. B1: integrate `main`

`git merge --no-ff origin/main` → **`cd7e980ca1c73c7bdbdc1885333a1d06a7694170`**.
- **Conflicts:** only `Change_Log.md` and `Agent_Run_Log.md`, one hunk each. Both were resolved by keeping both sides, with 0 lines of either parent missing and CRLF preserved.
- **No change** to `service/` or `database/`.
- `git diff --check` clean.
- The S1–S7 evidence (reports, private runs) is untouched.

## 4. B2: A1-core conformance (targeted TDD)

**Method.** The service was read against A1-core §4 (A1-3) and §5 (AT-04-M1 r3) and the frozen envelope, and a test was written for each normative statement.

**Finding.** The implementation **already conforms**. No behaviour defect was found, so no source behaviour was changed:
- the router rejects a wrong method before any endpoint runs;
- `_render` always adds the privacy headers;
- `error_body` creates a fresh `request_ref`;
- a 405 sets no cookie;
- size admission (U03 r7 §6) refuses structurally with a 400 before routing.

| Commit | Change |
|---|---|
| **`e8a04529201ea45fa2a4898ce9e61802812234da`** | **New** `service/tests/test_a1_core_conformance.py`, 9 tests (below). `service/app.py` and `service/tests/test_error_envelope.py`: comments and docstrings only, citing the now-effective A1-core instead of "provisional". AST equality excluding docstrings was verified for `app.py` |

Tests (class `A1Core_AT04M1`):
- the exact 405 envelope: header names exactly `cache-control`, `referrer-policy`, `content-type`, `allow`, `content-length`; one `Allow`; body keys exactly `schema`, `code`, `message`, `request_ref`; a 22-character base64url ref, fresh per response; ≤ 512 bytes;
- rejection before cookie, query or body parsing: a duplicate transaction cookie, a malformed session cookie, a malformed query and a body; 0 `receive` calls; state unchanged;
- the same inputs under the right method are parsed;
- structural refusals stay 400 and come first: an oversized cookie, an oversized target and `transfer-encoding`, with no `Allow`;
- the annex applies to the three sign-in operations only: the session paths and unknown paths give 404, with no `Allow`;
- without OIDC configuration no authentication operation is mounted.

Tests (class `A1Core_SuccessBodies`):
- the exact bytes of `post30.session.status.v1` (active false and true);
- `post30.session.end.v1` with the clearing cookie;
- `post30.signin.result.v1` for every language (en, th) × return target (home, explore, notes, about, settings): exact bytes, the session cookie equal to the issued secret, every other cookie the transaction-cookie clear, and no secret or transaction value in the body.

**RED/GREEN record.**
- **First run: 9 run, FAILED (failures = 6).** All six were subtests of `test_no_oidc_configuration_mounts_no_auth_operation`. The cause was a **test defect**: the request carried a `content-length` body on a non-authentication path, which correctly triggers the U03 r7 §6 "no body" structural 400. The test was corrected: it sends origin-only headers and asserts the body case as a separate 400. This failed run is retained as evidence of a test-input error, not of an implementation defect.
- **GREEN:** 9 OK, exit 0.

**Mutation controls (the new tests detect violations).** Each mutation was applied to a scratch copy, never committed:

| Mutation | Result (run, failures) |
|---|---|
| baseline | (9, 0) |
| M1: fixed `request_ref` | (9, 1) |
| M2: `referrer-policy` removed | (9, 36) |
| M3: wrong status schema name | (9, 1) |
| restored | (9, 0) |

**Review-driven strengthening: `b84406117c142d08c5e3937d23c47b40d8e8a595`.** The test file is the only change. A non-author model review of `e8a0452` (§7) found that the conformance proof was weaker than claimed (R-02 to R-05). The changes:
- **Order of refusal (R-02).** Recording spies now wrap the cookie parser, the single-header reader, the start-body parser, the origin check and the authority's `start` and `callback`. A 405 or a structural 400 must record **no call**. The contrast test sends the *same* malformed inputs under the right method, and they must be observed: parsed, then refused with 400 or 401.
- **Independent oracles (R-03).** The envelope literals, the session `Set-Cookie` pattern and the two clearing cookies are now fixed test-local values, not production constants or the response itself. The state snapshot also covers the authority: sessions, audit ring and overflow, bindings, leases, records, epochs, refusals and binding epoch.
- **Structural precedence (R-04).** Adds oversized aggregate headers and `content-encoding`.
- **Accurate test name (R-05).** The contrast test is renamed `test_same_inputs_with_the_right_method_are_parsed_and_refused`.

The module still has 9 tests, and still passes: 9 OK.

**Mutation controls for the strengthening.** Eight seeded defects, each on a scratch copy and never committed, were run against the new tests and the `e8a0452` tests:

| Mutant | New tests | `e8a0452` tests |
|---|---|---|
| M0 unmutated | pass | pass |
| M1 cookies parsed during admission | killed (36 failures) | survived |
| M2 origin checked during admission | killed (36) | survived |
| M3 wrong `SameSite` on the transaction clear | killed (10) | survived |
| M4 changed invalid-request message | killed (79) | survived |
| M5 `content-encoding` check removed | killed (3) | survived |
| M6 aggregate-header check removed | killed (3) | survived |
| M7 extra cookie on session end | killed (1) | killed |
| M8 session cookie `Max-Age` changed | killed (10) | survived |

Result: the new tests kill 8 of 8 mutants; the old tests kill 1 of 8. Private evidence, SHA-256: new `cdcac476…f341`, old `7b20c1f4…ee99`.

**E-SUB-1** is enforced by `esub1_probe.py`, `test_E_SUB_1_structured_events` and `runtime_containment.py` (T29), and was re-run on the successor images (§6).

## 5. B3: completion matrix (U03 implementation)

| Area | Class | Evidence / reason |
|---|---|---|
| Migration 009, group role G, `principal_id()` grant | conforming | T11 final state, T43 |
| Provisioning dry run, rollback (T18, T19) | conforming (disposable) | S8 suite |
| OIDC sign-in, callback, session status and end | conforming | S2–S7 tests; A1-3 exact bodies (S8) |
| Error envelope, AT matrix, AT-04-M1 r3 | conforming | S8 conformance module |
| E-SUB-1, runtime containment (T29), static start-up | conforming | §6 |
| Audit custody (T39) | conforming | T39 running-container check on the s8b pair (§6) |
| T36 restart boundaries, T15 sweep, T11 except raw M6 | conforming (disposable) | S7, S8 suite |
| Activation R1–R8 under the **accepted** W-R7 text | implemented as accepted | S2–S7 |
| T45 remaining cases, amended T47 (62 rows), interrupted-R8 restart cases | **contract-blocked** | need the W-R7 successor to be effective (W-R7 BLOCKED, PB-1 to PB-3) |
| Raw M6 at prefixes 005/006 (T11) | **contract-blocked** | CONTRACT-OPEN; needs M6-PX to be effective |
| T46 allowlist, C-PUBLIC-H | **contract-blocked** | the Owner's allowlist decision |
| B-1 live provisioning, C-PROV, U01 / G-IND, Q-F, BatchA, U05/U06/U07 | outside this scope | not authorized |
| Defects found in S8 | none in the implementation | the review found four gaps in the test proof (R-02 to R-05); fixed in the tests only, `b844061` |
| Missing work that can be implemented now | none | every remaining item depends on an amendment or Owner decision above; W-R7 and M6-PX semantics are not implemented ahead of their merge |

## 6. B4: successor images and regression

| Item | Value |
|---|---|
| Source | `git -c core.autocrlf=false archive e8a04529 service`; 81 files, 0 with CR |
| Runtime image | `dpt-u03-svc:s8-runtime` = `sha256:071c5b5296ee3027c050c9f087e7320ff74953cb4012df79e257dedac1a9955a` |
| Test image | `dpt-u03-svc:s8-test` = `sha256:a4a5457058c794727204bc6b8f4de375e6f94c8f70d145f15fff3ec79ea0632d` |
| Base, pins, lock | unchanged: `python:3.14.10-slim-trixie@sha256:f57c4c23…0604`; `requirements.lock` blob `d45d7b9e…cb48`; `Dockerfile` blob `2572582c…b986` |
| Why the runtime ID changed from S7b | `app.py` changed (comments only), so its layer differs; installed distributions are identical (T29) |
| Byte parity | runtime 16 and test 73 files equal the commit's Git blob IDs, 0 differ. The test image has 3 files more than S7b: the new conformance module and the two T46 fixture files of `1cb9289` (not read by any test) |
| E-SUB-1 probe, both images | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda`, exit 0; byte-identical to S4–S7 |
| T29 containment (runtime, lock mounted) | `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75`, exit 0, 13 of 13 checks; byte-identical to S7 (installed = lock) |
| Static start-up, lock mounted (test image) | 17 OK, 0 skipped, log `39392c9f…3d5f` |
| A1-core conformance in the test image | 9 OK, log `ec103182…ab00` |
| Full suite `s8final` (unmounted S8 test image) | 339 tests, OK (skipped = 3), 1061.8 s, exit 0; run log `2802af17…b878`; project torn down (`down.log`) |
| Launcher | a private copy of the S7b launcher, changed only in its evidence directory and header comment (`c5ed2a35…122e`); not edited during the run |

**s8b pair, built from `b844061`** (this pair supersedes the S8 pair as the session's acceptance candidate):

| Item | Value |
|---|---|
| Source | `git -c core.autocrlf=false archive b8440611 service`; 81 files, 0 with CR |
| Runtime image | `dpt-u03-svc:s8b-runtime` = `sha256:91a42abfb1585f3f956bf424ee9dd246167f22791195648a3e0e3b50ed71f015` |
| Test image | `dpt-u03-svc:s8b-test` = `sha256:087ec2be78b43a359a12592e6887097296274907c722cb51b776170bdb2b79d3` |
| Why the runtime ID differs from S8 although nothing in it changed | Docker Desktop's containerd image store reports the OCI index digest, and that index includes a provenance attestation that changes with every build. The platform manifest `sha256:ec12af88…1d3d` and config `sha256:6687c2c7…dd9d` are **equal** for S8 and s8b, and so are the 11 layers. The runtime content is therefore identical |
| Byte parity | runtime 16 and test 73 files equal the Git blob IDs at `b844061`, 0 differ. The runtime file set equals S8's. The test set differs from S8's only in `test_a1_core_conformance.py` |
| E-SUB-1 probe, both images | `9b9fd143…7cda`, exit 0; byte-identical to S8 |
| T29 containment (runtime, lock mounted) | `8de019ae…ad75`, exit 0; byte-identical to S8 |
| Static start-up, lock mounted | 17 OK |
| A1-core conformance in the test image | 9 OK |
| Full suite `s8bfinal` (unmounted s8b test image, same launcher `c5ed2a35…122e`) | **339 tests, OK (skipped = 3), 1063.7 s, exit 0**; run log `2db6920c…7d582`; 0 containers, 0 volumes and 0 networks left |
| T39 running-container check (s8b pair) | result PASS. 34 cases driven and inspected, 25 with an asserted status, case map matched. No per-case failure, no transport refusal, no uncovered class. No sensitive value in the streams or the persisted log; only DG-1 lines; log policy as expected; 0 malformed persisted records; 0 containers left. Result file `fd6b3a29…be96`, driver log `7c6aa6bf…2dc4` |

**Not claimed:**
- B-2 acceptance: an independent, image-bound review is still required.
- B-3 acceptance.
- U03 acceptance.

These results are author evidence.

## 7. Review

**Non-author model review of `e8a0452`.**
- **Reviewer.** OpenAI Codex CLI 0.144.6, model `gpt-5.6-sol`, `--sandbox read-only --ephemeral`, in a detached clean worktree.
- **Method.** The Windows sandbox helper is missing, so the model ran no command. It reviewed an author-assembled bundle: the diff, source and test excerpts, and logs.
- **Provenance.** Author-commissioned, non-author model. It is not an independent human review, not B-2 acceptance and not gate approval.
- **Private evidence (SHA-256).** Report `83178bc52b3812d25d6637d43021dac34b8ae1559acb50c33f9437001204ddd7`; bundle `48a9655bd05b8b66e064b022ca96857c4243a8682270021f281200a2a048e4c0`; prompt `1a15d76531a222a685adb35d0af7500a2281463d63de89c72072e6bf43325e88`.
- **Verdict: REJECT.** It found no violation of A1-core §4 or §5.1 in `service/app.py`. It confirmed that the `app.py` and `test_error_envelope.py` changes are comments only. It rejected the *proof*.

| Finding | Severity | Disposition |
|---|---|---|
| R-01 the A1-core document header still says PROPOSED | MAJOR | **No change, by constraint.** The merged A1-core file and its historical header must not be modified. A1-core is effective by the Owner's merge of PR #41 (`6c60de3`), which this report and the task note record. A correction would need its own Owner-authorized documentation change |
| R-02 the ordering test does not observe parsing | MAJOR | Fixed in `b844061` (spies); mutants M1 and M2 |
| R-03 non-independent oracles | MAJOR | Fixed in `b844061` (test-local literals); mutants M3, M4 and M8 |
| R-04 incomplete structural precedence | MINOR | Fixed in `b844061`; mutants M5 and M6 |
| R-05 the contrast test name overstates | MINOR | Fixed in `b844061` (same inputs, renamed) |

`b844061` and the s8b pair have **not** been reviewed. The handoff for an independent, image-bound review (B-2) is [[2026-12-16_IMP-APP-01_S8_Review_Handoff]].

## 8. Validator, privacy

- Validator `database/validate_docs.py` against `origin/main`: 41 errors = 2 inherited (stale test source) + 39 pre-existing (unresolved wiki links already present in `origin/main`'s version of the same files); **0 new**; 0 secret hits.
- Privacy and secret scan of the added lines and new files: 0 hits.
- `git diff --check`: clean.

## 9. Environment and private evidence

- Only `dpt-u03-<runid>` projects and containers and `dpt-u03-svc:*` tags were used. At the end: 0 `dpt-u03` containers, networks or volumes. The image tags `s8-*` and `s8b-*` are kept as evidence, as earlier sessions' tags are.
- No live database, Keycloak, credential, push, PR, merge, install or settings change.
- Private evidence (IMP-APP-01 S8) holds the image evidence, runs, launcher, mutation outputs, review prompts, bundles and outputs. Its location is not recorded publicly.

## 10. Blockers (unchanged by this author work)

| Item | Status |
|---|---|
| Implementation verdict | **BLOCKED** until independent closure |
| W-R7 / A1-2 | BLOCKED (PB-1 to PB-3); the standalone successor W-R7 r8 (`bf7e9bc`) is PROPOSED on `plan/p30-u03-wr7-standalone` |
| T45, amended T47, interrupted R8 | AMENDMENT-DEPENDENT |
| T46, C-PUBLIC-H | BLOCKED |
| Raw M6 | CONTRACT-OPEN; M6-PX r3 (`16fae18`) PROPOSED |
| B-1 | BLOCKED |
| B-2 | author evidence complete for the s8b pair; independent image-bound review PENDING |
| B-3 | CONDITIONAL |
| C-PROV, U01 / G-IND, Q-F, BatchA, C-REVAL | open |
