---
id: IMP-APP-01-S4-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
updated: 2026-12-09
tags: [doomparfum, implementation, application, p30-u03, remediation, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S4: targeted remediation of the S3 independent review

PUBLIC_SAFE. Execution report of session S4. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Summary: [[2026-12-09_IMP-APP-01_S4_Summary]]. Review record: [[2026-12-09_IMP-APP-01_S3_Independent_Review_Record]]. Delta-review handoff: [[2026-12-09_IMP-APP-01_S4_Delta_Review_Handoff]]. T46 packet: [[2026-12-09_IMP-APP-01_T46_Successor_Candidate_Packet]]. Draft PR text: [[2026-12-09_IMP-APP-01_PR_Description_Draft_S4]]. Earlier reports are unchanged.

**Verdict carried forward: BLOCKED.** This report is the author's record of corrections. It does not close any finding. Author verification is not independent closure.

## 1. Authority and permissions

- **Instruction.** Owner instruction "IMP-APP-01 S4: Targeted Remediation of Independent Review Findings" (chat, 2026-12-09; a provisional workflow instruction, not an authenticated artifact).
- **Intake.** Implementation corrections (Lane A: R1, R2, R3, R5, R6, R7, R9) are class **A**: same task, branch and future PR. The single bounded successor amendment (Lane B: A1 r2) is class **C**, on the existing amendment branch.
- **Permissions.**
  - Allowed: Git write on the two existing branches only, Obsidian write, implementation in the approved disposable scope, isolated disposable experiments, and private evidence retention for IMP-APP-01.
  - **Not allowed:** push, PR creation, merge, live database access, and production mutation.
- **Owner directions applied.**
  - D1: Authlib 1.9.11 is retained.
  - A1-1: CONDITIONAL. A1-2: REQUEST-REVISION. A1-3: accept the three bodies, copied exactly.
  - AT-08: uniform 401, frozen body, cookie neutrality, no timing-equivalence claim.
  - AT-04: keep 405 and exact `Allow`; the method-rejection policy goes into a versioned amendment and is **not implemented**.
  - D4: timeouts retained.
  - T46: REQUEST-REVISION.
  - Implementation: BLOCKED.

## 2. Hash verification (start of session)

| Item | Expected | Observed |
|---|---|---|
| `origin/main` (fetched; stale local `main` not used) | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` | equal |
| PR #39 head (merged) | `c56033e4c037062b6717e4764e3aeebaef3c22f1` | equal |
| S3 code | `13716b948ed267b36648f5acc31b799ca396ec29` | equal, ancestor of the S3 records |
| S3 records | `bd2ee78bee5565cad9179e2eccc246d1dbbbac65` | equal, clean worktree |
| Amendment A1 | `080706fae43e6d8e87eda3d575423e951b2eaf17` | equal, clean worktree |
| Review (private, read-only) | SHA-256 `02c0ea2f…c503`, 24,653 bytes | equal, checked twice |
| A1 document (Git LF blob) | `07264b93…a75c` | equal; unchanged in S4 |

## 3. Commits (local only)

| Commit | Branch | Content |
|---|---|---|
| `685bc5b` | implementation | S4 opening record: scope, intended files, finding-to-file mapping (before any edit) |
| `ed35f192837124d04b20e00084a689b98268b1b5` | implementation | Code checkpoint 1: R1, R2, R3, R5, R6, R7 corrections and tests |
| `1eae6b9c03167b2786d73879c40275df8d806683` | implementation | Code checkpoint 2: G1 negative controls leave no catalog residue (T19 regression found in `s4db3`) |
| `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` | implementation | Code checkpoint 3: U03-T09 limits test; the mis-named revocation test renamed |
| the S4 records commit (child of `d2a5adb`; see `git log`) | implementation | Records checkpoint (this report and the related notes) |
| `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` | amendment | A1 r2 and its records |

Files beyond the opening list are recorded here and are not claimed as pre-listed:
- `service/tests/esub1_probe.py`;
- `service/tests/support/fence_a1r2.py` and `service/tests/test_db_wr7_a1r2.py` (the A1 r2 experiment; `support/operator.py` and `test_db_wr7_amendment.py` are unchanged);
- `service/tests/test_db_t46_s4.py` and `service/tests/allowlists/t46_candidate_s4.json` (the comparator successor is a new module; `test_db_inventory.py` only marks its superseded binding);
- the T46 packet.

Listed in the opening but not modified: `test_activation.py`, `test_primitive.py`, `test_oidc_routes.py`, `test_db_rotation.py`, `test_t47_irot.py`, `support/operator.py`.

## 4. Finding disposition matrix

| Finding | Correction (files) | Tests and evidence | Status |
|---|---|---|---|
| **R1-a** reload, snapshot currency, refusal wiring | `app.py` `Runtime` is the production wiring used by `main()`. The refusal hook goes to `Authority.stop_binding`, and revocation to `Broker.cancel_leases`. `Runtime.reload` reloads only the bindings whose mount changed, through `Authority.reload_binding`, then runs bootstrap verification. `broker.open` refuses a snapshot superseded during asynchronous admission. Files: `primitive.py`, `activation.py`, `broker.py` | `test_db_s4_runtime`: reload of only the changed binding cancels its work; refusal stops the binding and revokes; superseded snapshot refused; R-q through `Runtime.reload`. `test_db_integrated` T08g now drives `Runtime` | REMEDIATED-PENDING-REVIEW |
| **R1-b** cancellation and cleanup | `Broker.run`: child task managed across timeout, cancellation and exceptions; last deadline check before any result (`now < D` strictly; `late_rejected`). `Broker.cancel`: CANCEL_ACKED only if the operation actually ended within the bound (done-callback time), otherwise DISCARDED; outcome recorded. `discard`: CLOSED only when the close completed and the connection reports closed | `test_db_admission` T10 (corrected test, §6), `test_db_s4_runtime` external cancellation during operation and during acquisition, late completion rejected | REMEDIATED-PENDING-REVIEW |
| **R1-c** startup G1, 009 adoption | `broker._g1_startup` checks M1, M3–M7 and M11 on the bootstrap connection; any failure refuses the bootstrap and stops the binding. `009` never adopts a pre-existing `dpt_catalogue_reader` (fails, no change) | `test_db_s4_runtime` G1 negative controls (each row refused with `g1_<row>`, then restored; full catalog fingerprint unchanged afterwards); `test_009_refuses_preexisting_group_role`. **M2 is not separable at start-up:** the per-connection membership-closure check refuses it first (`test_db_admission` T01) | REMEDIATED-PENDING-REVIEW |
| **R2-a** APIRoutes, session-end Origin and LO-02 | Exact-method FastAPI APIRoutes; guard before work; session end requires the canonical Origin and clears the cookie | `test_s4_routes` `S4_AT04_APIRoute`, `S4_SessionEnd`; T39 negative paths | REMEDIATED-PENDING-REVIEW |
| **R2-b** callback accounting and ownership | Budget-first: a budget-refused callback parses nothing. A malformed cookie is counted after admission. Lookup happens before purge (T8 → T9 at the route). An ASGI receive watcher propagates service-hop disconnect as cancellation | `test_s4_routes` `S4_CallbackOrdering` (5 cases); `test_oidc_transactions` expectation T14 → T9 (§6) | REMEDIATED-PENDING-REVIEW |
| **R2-c** PV-14 and time sampling | `at_hash` requires an actual access token (absent ≠ empty). Wall clock sampled at the claim checks, after any key refresh. Exactly one time source | `test_s4_routes` `S4_PV14_and_time_sampling`; `test_oidc_proof` strict-JSON shape (absent token is `None`) | REMEDIATED-PENDING-REVIEW |
| **AT-08** | No change of behaviour | `S4_AT08_Causes`: each cause with independent records; responses identical apart from `request_ref`; cookie-neutral. No timing-equivalence claim | Owner-directed; recorded |
| **AT-04** | Unchanged (405, exact `Allow`, frozen `invalid_request` body) | `S4_AT04_APIRoute`; T39 | Policy proposed as A1 r2 annex AT-04-M1; conformance AMENDMENT-DEPENDENT |
| **A1-3** | Copied exactly into A1 r2 §5 (the 1,305 bytes of A1 §5, byte-identical), followed by a separate Owner-direction note | Byte comparison with `080706f` | Owner: accept; normative status AMENDMENT-DEPENDENT |
| **R3** E-SUB-1 and lock | Structured probe `esub1_probe.py` (executable, argv, env, child stdin, stdout/stderr, shell, `find_library` name, call bound, phase). `runtime_containment.py` compares the installed set with a mounted lock | §7: identical probe output in both final images; the installed set equals the lock in both | REMEDIATED-PENDING-REVIEW; A1-1 AMENDMENT-DEPENDENT; **B-2 not satisfied** |
| **R3-adv** Authlib advisory metadata | None (D1 retained) | GHSA-2c3j-qwxw-7hg9 (read 2026-12-09 from the Authlib repository advisories): affected `>= 0.13, <= 1.9.11`, patched `1.9.11`. Subject: `OAuth2Client.fetch_token(authorization_response=...)`. The service calls only `create_s256_code_challenge`; `authlib.oauth2.client` is in the loaded import closure but never called | Recorded |
| **R4** A1-2 | A1 r2 ordered-observation fence (amendment) and experiment (`fence_a1r2.py`, `test_db_wr7_a1r2.py`), non-effective | §5 | AMENDMENT-DEPENDENT |
| **R5** T46 | Successor comparator `test_db_t46_s4.py`: mandatory digest binding, full `version()`, qualified identities, prefix inventories, classification, negative controls | T46 packet; `s4db3`; final run | Candidate only; **T46 BLOCKED; C-PUBLIC-H BLOCKED** |
| **R6** coverage and ledger | `support/ledger.py`: an append-only provisioning ledger written by `provision()`/`drop_login()` and by every directly created test LOGIN. The approved set comes from the ledger, never from observed group membership | §8; T47 mapping corrected for R-e, R-l, R-m, R-q | Partly REMEDIATED-PENDING-REVIEW; T36, T45 and the 62-row T47 open |
| **R7** H1 | `backchannel.py`: slot released at the actual thread exit; restored on thread-start failure | `test_h1_backchannel` 60–63 (RED then GREEN, §6); §7 | REMEDIATED-PENDING-REVIEW; **B-3 CONDITIONAL** |
| **R8** | None | Amendment first, then the corrected implementation | Unchanged |
| **R9** | None | §9 | Reproduced |

## 5. Amendment A1 r2: scope, hash and the W-R7 argument

**Scope and identity.**
- Branch `plan/p30-u03-amendment-a1`, commit `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` (parent `080706f`).
- Five Markdown paths: the new `Post_PR30_U03_Amendment_A1_r2.md`, the DPT-PLAN-011 task-note session, the new PR description draft, Change_Log and Agent_Run_Log.
- A1 r2 Git LF blob SHA-256 `ea71be3925ee9513c15239901aa39501e0d583528a29796360a75900aa535e00`.
- A1 unchanged (`07264b93…a75c`). No accepted or frozen document is edited.
- Contents: A1-1 (E-SUB-1, strengthened), A1-2 (W-R7 r2), A1-3 (exact copy), AT-04-M1 (annex). AT-08, D1 and D4 are recorded, not amended. Proposed dispositions are in A1 r2 §7.
- PROPOSED. Not effective until independently reviewed and merged by the Owner.

### W-R7 argument (A1 r2 §4, summary)

- **Population.** A backend can be served as the LOGIN after R8 only if it passed the `rolcanlogin` check before `NOLOGIN` committed. Every such backend is past its VXID insertion before t_N (REL_16_16 `postinit.c` 862 → `xact.c` 2106 → 915/916). It keeps the VXID lock through the database lock (1065), `post_auth_delay` (1208–1209) and `pgstat_bestart` (1237) until commit (1241). So at every instant it holds its VXID, or it is reported in `pg_stat_activity`, or both.
- **Ordered observation.** One observation reads `pg_locks` (L) and then `pg_stat_activity` (A), each statement-bounded. Any process of the population that is alive at the observation is in L or in A; reading L first means a process moving between the two cannot be missed.
- **Identity and resolution.** Members are identified by (pid, vxid) and first-seen t1. A row counts as the member only if its `backend_start` < first-seen t1, so PID reuse is never mistaken for the member. Resolution needs positive evidence: login, other role, not a session, or exited. Unknown blocks the count.
- **Termination.** One identity-checked statement, under a fence role whose only signalling authority is membership in the LOGIN. Another subject's backend is refused by the server (42501).
- **Fail-closed.** A failed or overlong observation, an unresolved set at budget W, an unverifiable V_N, a LOGIN able to log in, or wrong fence privileges each mean R7 is not established. The LOGIN stays NOLOGIN, no ACTIVE record is written, and the binding is disabled.
- **What waiting does not do.** The argument never relies on elapsed time or repeated sampling. The r7 timing condition stays only as an extra conjunction.
- **Residuals.** Availability (an unrelated startup delays R7, then fails closed; no other subject is interrupted). C-PROV open item: the fence role inherits the LOGIN's group privileges and is an indirect member that the direct-member check does not list. Any server version change requires re-verification.
- **Experiment (non-effective).** `s4a1r2a`: 5/5 OK (log `78637333…5a52`, observations `2ff6975b…59ff`). Repeated in `s4db3` (5/5 OK) and in the final run (§7).

## 6. Corrections to tests, RED and GREEN

Only genuinely retained states are reported. No earlier state was reconstructed.

| Area | RED (retained) | GREEN (retained) |
|---|---|---|
| R2 routes (`test_s4_routes`, 15 tests, against the reviewed code) | `red1`/`red2`: failures 12, errors 6 (log `539c14d1…751a`). APIRoute shape, five Origin refusals, cookie clearing, callback ordering (5), PV-14 (4 errors), time sampling, disconnect | `green1`: one remaining case in time-crossing sampling (fixed); `green2`: 15 OK (`41cc57b7…d9b5`) |
| R2 consequences on existing tests (offline suite) | `off1`: 5 failures. Session end without Origin; the closed success-body test without Origin; strict JSON (absent token now `None`); T8 expiry now T9 before purge; the T28 status/end test without Origin | `off2`: 255 run, OK, 57 skipped (`d7309ec1…dfff`). The five tests were changed to send the canonical Origin and to expect the R2 order. No assertion was removed |
| R7 H1 (`test_h1_backchannel` 60–63) | `r7red1`: 4 errors (harness `KeyError`: the measurement field was missing, not a behavioural result). The test was corrected to let the behavioural assertions decide. `r7red2`: failures 3, errors 1: stalled send not bounded as asserted; slot freed before the thread exit (`test_63` 1 ≠ 0); `RuntimeError` on start failure (`e5f69a3e…89ff`) | `r7green3`: 24 OK (`119fb6fd…964e`) |
| T10 bound exceeded | `s4db1`: CANCEL_ACKED recorded although judged after the bound (a broker bug, fixed). `s4db3`/`s4t10a`: CANCEL_ACKED with a 1 ms bound, **correctly**: `run` caps the statement timeout at the remaining deadline, so the server itself ended the query within 1 ms. The test's simulation was invalid | `s4t10b`, `s4t10c`: 20 OK; outcomes `query_canceled` (acknowledged) and `unacknowledged` (an operation that outlives a 50 ms bound) |
| T19 residue | `s4db3`: `database_acl` differed after rollback. The M3 control left an explicit default ACL where `datacl` had been NULL | `s4rt5`: 13 OK. Guarded restoration, and the catalog fingerprint is asserted unchanged; the T19 oracle is unchanged |
| T09 mapping | The S4 test named T09 checked LO-02 revocation (found by the author in S4). `s4rt6`: the first version of the new test errored in its own set-up: one subject holds at most 3 sessions | `s4rt7`: 13 OK. New `test_T09_limits_refuse_before_any_acquisition`; refused attempts: 0 acquisitions and 0 backends each; 3 acquisitions for the admitted reads |
| Runtime fixture | `s4db1`: Runtime-based tests failed only in the full run (`group_members`). A test-created LOGIN was granted the group but not recorded in the ledger | Recorded in the ledger (the operator's record); `s4db3` runtime tests OK |

## 7. Final image pair and H1 evidence

**Build.** From `git -c core.autocrlf=false archive d2a5adb service` (LF-exact export of the committed tree), base `python:3.14.10-slim-trixie@sha256:f57c4c23…0604`.

- Runtime `dpt-u03-svc:s4-runtime` `sha256:7ca8a74935455614756d6729baa4ebb6a9c66c362ed314947d0db00f25ab74c5`.
- Test `dpt-u03-svc:s4-test` `sha256:1fe1a34a8466fd3e95785fa566a74af9524354f9b4a2598ed67600697ba35c17`.
- Every file under `/app/service` in both images was byte-compared with the Git blobs: test image 56 files, runtime image 16 files, 0 differing.
- An earlier build from a `git archive` without `core.autocrlf=false` produced CRLF files (the lock hash differed from the LF blob). It was discarded before any evidence was taken from it.
- Builds of `ed35f19` and `1eae6b9` were superseded by the later commits. The image-bound checks passed on each of them as well (retained privately).
- Run `s4final` (full suite on the `1eae6b9` images) was **stopped deliberately** during the S3 module's intentional wait (exit 137), because `d2a5adb` had superseded it. It is not a result.

| Check (final pair) | Result | Output SHA-256 |
|---|---|---|
| E-SUB-1 probe, runtime image (no network, probe mounted read-only) | 4 events (Popen + posix_spawn for `pq`, then for `c`); `/sbin/ldconfig -p`; env `LC_ALL=C`, `LANG=C`; child stdin `/dev/null`; stdout PIPE, stderr DEVNULL; no shell; import phase only; no other event; served statuses 200, 400; failures [] | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` |
| E-SUB-1 probe, test image | Byte-identical output | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` |
| T29 containment (runtime, lock mounted) | failures []; `installed_equals_lock` missing [] unexpected [] | `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75` |
| Installed set = lock (test image, lock mounted) | `test_static_startup` 17 OK, incl. `test_installed_set_equals_lock` and `test_E_SUB_1_structured_events` | `513f8cc8e407d047f9bf516cb53cfd6b6783a2d2012521cd8fffc161c1e33ef9` |
| T39 custody (running runtime container) | PASS; 18 requests; 10 asserted negative cases (wrong methods with exact `Allow`, foreign/absent Origin, HEAD, trailing slash, encoded path, GET with body); 0 mismatches; log policy json-file 1m×2; only DG-1 lines; no needle; 0 resources left | `40e9383c8e098863ee7fbc8d6c3b47add8baaae485ff37cb752a5f7de922fd2c` |
| Full suite (test image, no mounts), run `s4final2` | **281 run, OK, 2 skipped**, 882 s. Skips:<br>(1) the S3 T46 comparator, by design, because its binding names the superseded 009; the S4 successor compares instead, `differing: []`;<br>(2) the standalone lock test, which needs the mounted lock and passed separately (row above).<br>Includes T19 rollback OK, the A1 r2 experiment 5/5 (non-effective) and the S3 experimental module (preserved). 0 resources left | `b937d6a43bfa859d217a5058ef056eba94f4774db8cc1fdb455a8f3da679e0a6` |

**H1 (final run, `test_h1_backchannel`).** D = 4000 ms. The twelve fault cases have these timings:

- The six deadline cases returned the coroutine 1–5 ms after D and the worker thread 1.199–5.183 ms after D. The four that had a late result discarded it.
- The oversize, redirect and TLS cases failed fast, within 2–3 ms of the start.
- Every case ended with both slots free.

S4 cases:

- **Stalled send** (64 MiB to a peer that does not read): reason `deadline`; thread exit D + 5.062 ms; slot free D + 5 ms.
- **Thread-start failure:** slots 2 afterwards; `start_failures` 1.
- **Two stalled workers:** thread exits D + 5.353 / 5.357 ms; slots free D + 6 ms.
- **Slot until actual exit:** the slot was held at 0 right after the 200 result and freed 201 ms later, when the lingering thread actually exited.

Other cases:

- Cancelled slot released D + 21 ms (S3: 9 ms; inside the 250 ms cleanup ceiling, which is not an acceptance grace).
- Both workers busy: the third request failed fast with `no_worker` (0 ms).
- No descriptor leak (4 → 4).
- Strict boundary: D − 1 ns accepted; exactly D and D + 1 ms rejected (`late_rejected` 1 each).

Measurements SHA-256 `b4b824c263c2858eed5e8c2227e03207eeea4ac3be7163107dd214e056510e7a`.

Acceptance stays strict at D. The 250 ms ceiling bounds cleanup only and is never a response-acceptance grace period. The client was not changed to meet a measurement.

## 8. U03-T01 to T47 matrix

Legend:
- **E**: evidence at the disposable/fixture/synthetic layer (S3, rerun in the final S4 run).
- **E4**: new or corrected in S4.
- **P**: partial.
- **AD**: amendment-dependent.
- **B**: blocked.

Nothing here is acceptance: every row stays subject to independent review and the open blockers.

| Test | Status | Note |
|---|---|---|
| T01–T04 (incl. T03a/b/c) | E | |
| T05 | E4 | Stale snapshot refused before connect; current one admitted, through the runtime |
| T06, T07 | E | |
| T08 | P | (g) corrected through `Runtime.reload` with in-flight work; the rotation fence cases rely on W-R7 (AD) |
| T09 | E4 | Limits refuse with 0 acquisitions in the same case |
| T10 | E4 | Late result rejected; observed ACK and DISCARDED |
| T11 | P | Final-state G1 rows and start-up negative controls (M2 not separable at start-up). Per-prefix G1 comparison not done; prefix inventories cover the T46 surface only |
| T12–T14 | E | |
| T15 | P | Error/log inspection extended (T39, route tests); not yet "after every negative test" |
| T16 | E | |
| T17 | E4 | The production refusal hook stops the binding |
| T18–T27 | E | |
| T28 | E4 / AD | APIRoutes and method allowlist; the 405 body policy depends on AT-04-M1 |
| T29 | E4 | Final runtime image, lock mounted |
| T30–T35 | E | |
| T36 | P | In-process restart fixture only; **genuine process-restart coverage is not demonstrated** |
| T37, T38 | E | |
| T39 | E4 / P | Final pair; 10 asserted negative paths, not every negative test |
| T40, T41 | E4 | Route and proof corrections (R2) |
| T42 | E4 | H1 lifetime, start failure, stalled send, two workers; B-3 CONDITIONAL |
| T43, T44 | E | |
| T45 | AD | r7 mechanics pass; W-R7 r2 is experimental and non-effective |
| T46 | B | Successor candidate only |
| T47 | AD | 61 rows mapped (R-e, R-l, R-m, R-q corrected); R-s (62nd) pending A1 r2 |

**T01–T47 acceptance is not claimed.**

## 9. R9: validator baselines (read-only replays)

The baselines ran in temporary detached worktrees, since removed. The S4 replay ran in the two working trees: the validator writes only when it finds no errors, and it wrote nothing.

| Baseline | Errors | Attribution |
|---|---|---|
| `31fe9ab` (main) | 2 | Stale test-source evidence for `database/local.py` and `database/validate_docs.py` (pre-existing) |
| `bd2ee78` (S3 records) | 41 | 2 baseline + 39 unresolved wiki targets naming JSON files: Project_Status 11, Agent_Run_Log 14, Change_Log 14 |
| `080706f` (A1) | 35 | 2 baseline + 33: DPT-PLAN-011 note 5, Agent_Run_Log 14, Change_Log 14 |
| S4 records / A1 r2 | 41 (implementation records: the same 2 inherited plus 39 pre-existing JSON wiki targets as at `bd2ee78`) and 35 (A1 r2: the same 2 plus 33 as at `080706f`); 0 secret-pattern candidates | |

The wiki counts equal the counts already present in the `origin/main` versions of the same files. They are surfaced only because the files are touched. Unrelated historical documentation was not repaired.

## 10. Environment

- **Private evidence:** retained outside Git in the Owner-designated private location; its path is not published. 260 files (run logs, observations, build logs, image IDs, final-pair outputs, validator replays, PostgreSQL source copies) with manifest SHA-256 `762afd0e633267e6fb5c09a332cc869c2b56c5c82ebe159b15358a2b798a1d60`.

- Only `dpt-u03-<runid>` Compose projects and `dpt-u03-svc:*` image tags were created.
- After every run, 0 containers, volumes and networks remained. The web preview, the project database, live credentials and unrelated containers were not touched.
- Retained images: `s4-runtime`/`s4-test` (final), `s4-*-ed35f19` (superseded, kept for the record), and the earlier S1–S3 tags.

## 11. Blockers (unchanged by this author work)

- The review verdict stays **BLOCKED** until an independent reviewer closes it.
- A1 r2 needs independent review and the Owner's merge before it is effective; no normative change from it is implemented.
- B-1 is BLOCKED for acceptance. B-2 is CONDITIONAL and not satisfied. B-3 is CONDITIONAL.
- T46 and C-PUBLIC-H are BLOCKED.
- C-PROV has a new open item (fence role inheritance).
- Genuine T36 process restart is open. T45 and the 62-row T47 are amendment-dependent.
- U01/G-IND, C-REVAL, D-KC-C, D-TLS, U05, U06, UP-G1 and LR-08-B are unchanged.
- **Draft PR: NOT CREATED. Push: NOT DONE.**
