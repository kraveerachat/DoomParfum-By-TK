---
id: DPT-PLAN-011-AMENDMENT-A1-CORE
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, planning-amendment, application, p30-u03, subprocess, method-rejection, public-safe]
source_of_truth: "../../README.md"
---

# Post-PR30 U03 Amendment A1-core (PROPOSED)

> **PROPOSED. Documentation only. Not effective until it is independently reviewed and the Owner merges it.** A1-core is a standalone, separately reviewable amendment. It carries exactly three items: **A1-1** (exception E-SUB-1), **A1-3** (the three success bodies) and **AT-04-M1 r3** (the 405 method-rejection exception), with the additive annex index entry IDX-1. Each normative text is copied byte for byte from proposed Amendment A1 r3. The Owner authorized this split on 2026-12-14 (IMP-APP-01 S6 instruction). The independent S5 focused delta review found all three items READY on technical review.
>
> Until the merge, the accepted texts stay in force exactly as written: [[Post_PR30_U03_Application_Principal_Contract_r7]], [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], [[Post_PR30_Backend_Stack_ADR_r4]], the frozen [[Post_PR30_First_Readonly_Web_Slice_ADR]] and [[Post_PR30_Owner_Decision_Register]] (r9). `IMPLEMENTATION_OF_A1_CORE_NOT_AUTHORIZED_BEFORE_MERGE=YES`. No live procedure is run or authorized. This is a class **C** amendment (`DEVELOPMENT_WORKFLOW.md` §3.4, §3.5, §3.6) in workstream [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]], raised by task `IMP-APP-01_P30_U03_Disposable_Principal` (IMP-APP-01 branch, local), session S6.

## 1. Scope and exclusions

**In scope, and nothing else:**

| ID | Subject | Accepted or frozen clause affected | Normative text here |
|---|---|---|---|
| **A1-1** | Bounded subprocess exception **E-SUB-1** | Stack ADR r4 §4.6 (adds one exception) | §3.1 |
| **A1-3** | Exact success bodies of the three U03 endpoints | None (new exact schemas) | §4 |
| **AT-04-M1 r3** | Method rejection on the service's sign-in path operations | SUS-1 r8 AT-04 with the frozen ADR status table; linked by annex index entry IDX-1 | §5.1 |

**Expressly excluded.** This amendment contains no text for, decides nothing on and grants no authority for any of the following:
- **A1-2 / W-R7.** No replacement, revision or validation of U03 r7 §5A "R7 window rule W-R7", its R7 row, E18, R-l, R-r or a new R-s. Any W-R7 amendment is a separate, unresolved proposal with its own review on its own branch. Nothing here states that the accepted W-R7 text is sufficient.
- **U03-T45 and an amended U03-T47.** Both stay as accepted; their amended forms belong to the separate W-R7 proposal.
- **U03-T46.** No privilege allowlist is accepted. T46 stays BLOCKED.
- **C-PROV, C-PUBLIC-H, U01 / G-IND.** No approval, no provisioning, no live procedure. C-PUBLIC-H stays BLOCKED.
- **Implementation acceptance or operational authority.** Merging this amendment makes the three texts effective. It does not accept any implementation, image or test evidence, and it authorizes no deployment, credential or live database action.

A clause of A1, A1 r2 or A1 r3 that is not restated here is **not** part of this amendment.

## 2. Inputs and identities

| Input | Identity (SHA-256 of the Git LF blob at `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`, unless stated) |
|---|---|
| U03 application-principal contract r7 | [[Post_PR30_U03_Application_Principal_Contract_r7]] `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| SUS-1 r8 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| Backend Stack ADR r4 | [[Post_PR30_Backend_Stack_ADR_r4]] `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` |
| First read-only web slice ADR (frozen `Post30SafeError.v1`) | [[Post_PR30_First_Readonly_Web_Slice_ADR]] `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5` |
| Owner Decision Register (r9 §19) | [[Post_PR30_Owner_Decision_Register]] `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def` |
| Source of the copied texts: proposed Amendment A1 r3 (not on `main`; not part of this amendment) | branch `plan/p30-u03-amendment-a1` (local), commit `d73746f3a7281aed100036a6bffda2c576da0b30`, file `Post_PR30_U03_Amendment_A1_r3.md`, Git LF blob `4d0b93366154d1c55224e8636ac45aefbd8ac7a770481a51981c0fc4bfaa92a2` (38 085 bytes) |
| Earlier source of A1-1 wording and of the necessity text in §3.2: proposed Amendment A1 r2 | same branch, commit `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d`, Git LF blob `ea71be3925ee9513c15239901aa39501e0d583528a29796360a75900aa535e00` |
| Independent S5 focused delta review (Codex, continuing independent reviewer) | held privately; SHA-256 `440242c86aced9bcc80d86188c78d6aa8418545efef0be492adbcfb9050f589c`, 29 762 bytes; sanitized record `2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record` (IMP-APP-01 branch, local) |
| Implementation evidence cited in §3.3 and §5.3 | branch `feat/p30-u03-disposable-principal` (local), S5 code `92f0d5636fe3083606208b472b4e15a7a78f131a`, S5 records `780f58aae471afa8333da9571b83563504ef139a` |

## 3. A1-1: Exception E-SUB-1 (Stack ADR r4 §4.6)

### 3.1 Normative text (add to Stack ADR r4 §4.6), copied exactly

> **Exception E-SUB-1 (bounded; Amendment A1 r2).** With `PSYCOPG_IMPL=python`, importing `psycopg` 3.3.9 calls the standard-library `ctypes.util.find_library` exactly twice, for `"pq"` and for `"c"`, from psycopg's pure-Python libpq loader. Each call creates exactly one process through `subprocess.Popen` and `os.posix_spawn`, with:
> - executable `/sbin/ldconfig` (no `executable` override), argv exactly `["/sbin/ldconfig", "-p"]`;
> - environment exactly `{"LC_ALL": "C", "LANG": "C"}`;
> - the child's standard input bound to `/dev/null`, standard error to `/dev/null`, standard output a pipe read by the caller;
> - no shell, and no posix_spawn option other than `setsigdef`.
>
> All process creation happens in the **import phase**, before the application is built or accepts a request. There is **zero** process creation in the service phase (service import, PKCE, OIDC parse) and in the serving phase (ASGI lifespan start-up and requests). No other process creation is permitted. `/sbin/ldconfig` must be root-owned and not group- or world-writable; no compiler or linker fallback of `ctypes.util` (`gcc`, `cc`, `ld`, `objdump`) may exist in the runtime image. `subprocess`, `multiprocessing` and `pty` stay forbidden in the service source, and AnyIO's process API stays excluded.
>
> **Enforcement.** A structured probe, run in a fresh process **in the exact final runtime image and in the exact final test image**, records each creation event as data (API, executable, argv, environment, child stdin, stdout and stderr dispositions, shell, the `find_library` name, phase) and asserts the set above exactly, including the call bound of two and the phase. The probe output is bound to the image identifiers. In the same images, the installed distribution set must equal the lock exactly. Any change of psycopg, CPython or the base image that alters these events fails the build. The exception lapses if the service changes to `PSYCOPG_IMPL=c` or `binary` (each a separate ADR decision).

The quoted block above is byte-identical to A1 r2 §3.1 and A1 r3 §3.1 (1 996 bytes without the final line break, SHA-256 `5ab2f3324c6b7978d32696b07f62387090c2c3933228df6e86e406be57382030`, the excerpt bound by the independent S5 review). Its label "Amendment A1 r2" names the revision whose wording the Owner accepted. In this standalone amendment that wording takes effect through A1-core.

### 3.2 Necessity (supporting, not normative; copied from A1 r2 §3.2)

`psycopg.pq.import_from_libpq()` selects from `PSYCOPG_IMPL` (`c`, `binary`, `python`). With `python` (the accepted stack), `misc.find_libpq_full_path()` calls `find_library("pq")` on Linux unconditionally and `_pq_ctypes` calls `find_library("c")`; CPython's `find_library` runs `_findSoname_ldconfig` (`/sbin/ldconfig -p`) first, with no option to skip it. `c` needs the separately built `psycopg_c` extension (a build toolchain and a new compiled dependency); `binary` needs the `psycopg-binary` wheel (a new binary closure with bundled libpq and TLS libraries). Neither is a configuration of the accepted stack, so the exception is necessary for it.

### 3.3 Evidence (supporting; author evidence, not independent acceptance)

- **Mechanism:** the structured probe `service/tests/esub1_probe.py` with `test_E_SUB_1_structured_events`, and the installed-set check against the lock, on the IMP-APP-01 branch.
- **S4 checkpoint** (`d2a5adb45eb7d82709cc56cc41b9ae677707ade5`): runtime image `sha256:7ca8a74935455614756d6729baa4ebb6a9c66c362ed314947d0db00f25ab74c5`, test image `sha256:1fe1a34a8466fd3e95785fa566a74af9524354f9b4a2598ed67600697ba35c17`.
- **S5 checkpoint** (`92f0d5636fe3083606208b472b4e15a7a78f131a`): runtime image `sha256:86394fa7b2889ab8c1fe05ed9b22902811868c86a4386adb7826574bcf7d5c9a`, test image `sha256:e4f02b677c3795083ec5a714d30562ebb7adfe4d55bfbfbe232e7e64b83f5ec4`.
- **Probe output:** SHA-256 `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda`, byte-identical in both images at both checkpoints. It shows four creation events, all in the import phase.
- **Lock parity:** runtime containment `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75`; standalone test-image lock check `77bd49b54708a08f1304e1c0f7d754c3d69659a359c32b98f2363132737ac1ba`.

The independent S5 review found the required scope and image evidence valid at that checkpoint. A later implementation checkpoint must carry its own successor-image evidence.

**Gate effect:** B-2 may be marked satisfied only after this amendment is effective **and** the image-bound evidence of the accepted images is independently reviewed. Merging this amendment does not satisfy B-2 by itself.

## 4. A1-3: Exact success bodies (copied exactly)

The three U03 endpoints return closed JSON objects. There are no other fields, every value has exactly the given type, and the bodies carry no identifier, subject or token. The session credential travels only in the `__Host-dpt-session` cookie. The service already emits exactly these bodies under PROVISIONAL names (test `SuccessBodies_Closed`). If the Owner prefers other names, only the `schema` strings change.

| Endpoint | Status | Body (exact) |
|---|---|---|
| `GET /v1/session` | 200 | `Post30SessionStatus.v1` = `{"schema": "post30.session.status.v1", "active": <boolean>}` |
| `POST /v1/session/end` | 200 | `Post30SessionEnd.v1` = `{"schema": "post30.session.end.v1", "ended": true}` |
| `GET /v1/auth/callback` (success, T5) | 200 | `Post30SignInResult.v1` = `{"schema": "post30.signin.result.v1", "completed": true, "return": "home"\|"explore"\|"notes"\|"about"\|"settings", "lang": "en"\|"th"}` |

**Boundary.** These are **service-level** bodies. SUS-1 r8 AT-07 (the localized, no-store, `Referrer-Policy: no-referrer` interstitial that continues to the return route by same-origin navigation) and the localized AT-08 view remain the **UI server's** obligations (U07), built from these bodies and the frozen error codes. This amendment neither moves them into the service nor relaxes them.

The text above is byte-identical to A1 §5, A1 r2 §5 and A1 r3 §5 (1 305 bytes without the final line break, SHA-256 `f519108352c1ec541a03717abb6323ce8620931e96d9b6b207890ed4650bda21`, the excerpt bound by the independent S4 and S5 reviews).

**Effect:** when this amendment is effective, the PROVISIONAL schema names become final. Route conformance, cookie handling, privacy headers and the U07 obligations remain separately open.

## 5. AT-04-M1 r3: method rejection on the service's sign-in path operations

### 5.1 Normative text (annex AT-04-M1 r3; the frozen text is unchanged), copied exactly

The mismatch: SUS-1 r8 AT-04 requires a wrong method on a sign-in path to be refused with **405** and the exact `Allow` header. The frozen ADR's status table maps `invalid_request` to **400** and has no 405 row.

> **Annex AT-04-M1 (Amendment A1 r3; Owner choice 2026-12-14).** For the service's path operations `POST /v1/auth/start/en`, `POST /v1/auth/start/th` and `GET /v1/auth/callback` only, a request whose method is not the operation's method is refused **before any operation work**: no parameter, cookie or body is parsed, and no lookup, admission, record, budget or state change happens. The refusal is:
> - status **405**, with the header `Allow` equal to the operation's single method exactly;
> - the body: the existing closed `Post30SafeError.v1` envelope with code `invalid_request` and its existing fixed message, with a fresh `request_ref`;
> - the frozen error and privacy headers of the envelope, with no `Set-Cookie` (cookie-neutral).
>
> **This annex expressly authorizes one exception to the frozen code-to-status mapping of the first read-only web slice ADR**: `invalid_request` is paired with 405 for this method rejection only. It applies to no other path, method, code or error class. Every other `invalid_request` stays **400**, and every other row of the frozen table stays as written. Structural refusals stay 400 and are decided before any lookup.

The quoted block above is byte-identical to A1 r3 §6.2 (1 164 bytes without the final line break, SHA-256 `8989c27ad6e288ddafd31f162c395fbd0ee2dc035ae0e69854ae646d2e65d013`). Its label "Amendment A1 r3" names the revision that recorded the Owner's choice. In this standalone amendment the annex takes effect through A1-core.

### 5.2 Routing and the effective link

The frozen ADR bytes are not edited. The effective link from the frozen status-table clause to this annex is entry **IDX-1** of the additive [[Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index]], proposed with this amendment and effective with it. That index is a new note on `main`. Its IDX-1 scope text is identical to the one proposed with A1 r3. Only the annex location, the proposing amendment and the status cell's "effective with" name A1-core instead.

### 5.3 Implementation status

The implementation keeps the S3/S4/S5 behaviour: 405, the exact `Allow`, and the `invalid_request` envelope. This behaviour already coincides with AT-04-M1 r3. It is **not** changed or implemented further before a merge. Conformance stays **amendment-dependent** until this amendment is effective and the matching test evidence (`S4_AT04_APIRoute`, `AT04_Methods`, T39) is bound to the accepted images.

## 6. Source-to-successor equivalence

Each row compares the excerpt in the Git LF blob of this file with the same excerpt in the source blob. The hashes cover the excerpt without its final line break.

| Excerpt | Source (A1 r3 blob `4d0b9336…92a2`) | Bytes | SHA-256 | Here |
|---|---|---|---|---|
| E-SUB-1 normative block | §3.1 (also A1 r2 §3.1) | 1 996 | `5ab2f3324c6b7978d32696b07f62387090c2c3933228df6e86e406be57382030` | §3.1 |
| A1-3 bodies, table and boundary | §5 (also A1 §5, A1 r2 §5) | 1 305 | `f519108352c1ec541a03717abb6323ce8620931e96d9b6b207890ed4650bda21` | §4 |
| AT-04-M1 r3 normative block | §6.2 | 1 164 | `8989c27ad6e288ddafd31f162c395fbd0ee2dc035ae0e69854ae646d2e65d013` | §5.1 |
| Necessity (supporting) | A1 r2 §3.2 (blob `ea71be39…5e00`) | 653 | `363c31a32c32c720e392b1e872e20b1e7bf6cce405463984c02825dad3744643` | §3.2 |

The review handoff for this amendment carries the recomputation commands.

## 7. Owner direction and review record

| Item | Record |
|---|---|
| A1-1 | Owner **ACCEPT** at its A1 r2 wording (2026-12-14). Independent S5 review: **READY** |
| A1-3 | Owner **ACCEPT** of the three bodies, byte for byte (2026-12-14). Independent S5 review: **READY** |
| AT-04-M1 r3 | Owner choice (2026-12-14): 405 + exact `Allow` + closed `invalid_request` envelope with a fresh `request_ref`, privacy headers, cookie-neutral, rejection before operation work; every other `invalid_request` stays 400. Independent S5 review: **READY for separate technical acceptance** |
| Split | Owner authorization (2026-12-14, IMP-APP-01 S6 instruction): prepare a separately reviewable docs-only amendment with exactly these three items, from current `main` and not from the A1 r3 branch |
| Recorded, not amended | AT-08 (uniform 401, frozen `authentication_required` body, cookie neutrality, no timing-equivalence claim); Authlib 1.9.11 with the PKCE-only boundary, the advisory discrepancy (GHSA-2c3j-qwxw-7hg9 lists 1.9.11 both as affected and as patched) and the unverified publisher-attestation limitation; D4 timeouts retained |

**Review.** This amendment needs a fresh, exact-scope, non-author review of this successor before the Owner decides. The S5 review assessed the excerpts in A1 r3. It did not review this successor file. The author cannot accept this amendment, and author verification is not independent closure.

## 8. Gates

| Gate | Effect of this amendment |
|---|---|
| B-2 | Unchanged until merge; afterwards still needs independently reviewed image-bound evidence |
| B-1, B-3 | Unchanged |
| W-R7 / A1-2, T45, amended T47 | Unchanged and outside this amendment |
| T46, C-PUBLIC-H | BLOCKED, unchanged |
| C-PROV, C-REVAL, D-KC-C, D-TLS, U05, U06, UP-G1, LR-08-B, U01 / G-IND, Q-F, BatchA | Unchanged |

## 9. Relation to the A1 r3 branch

- A1, A1 r2 and A1 r3 stay unchanged on `plan/p30-u03-amendment-a1` with their history. None of them is in this branch's history.
- After this amendment merges, a remaining W-R7 amendment must be rebased onto the new `main`. It must then drop its own copies of A1-1, A1-3, AT-04-M1 and IDX-1. It must not re-propose them.
- If the W-R7 amendment were merged first, the overlapping annex index file would conflict. The merge order is the Owner's decision. This amendment depends on no W-R7 text.

## 10. Change record

| Version | Date | Change |
|---|---|---|
| A1-core (proposed) | 2026-12-14 | Standalone split of A1-1, A1-3 and AT-04-M1 r3 from proposed A1 r3, byte for byte, with the additive annex index entry IDX-1. Owner-authorized split; IMP-APP-01 S6 |
