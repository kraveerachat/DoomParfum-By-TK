---
id: IMP-APP-01-S3-CONSOLIDATED-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Consolidated non-author review handoff: IMP-APP-01 (S1 to S3) and U03 Amendment A1

PUBLIC_SAFE. This handoff covers the whole implementation branch after S3 and the separate docs-only Amendment A1. It replaces nothing: [[2026-12-04_IMP-APP-01_Independent_Review_Handoff]] and [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]] stay as written. Full session report: [[2026-12-06_IMP-APP-01_S3_Report]]. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].

**Reviewer independence.**
- The author of S1 to S3 and of A1 (Claude Code, `claude-opus-5-5`) **cannot independently accept its own work** and must not review it.
- The Owner commissions a reviewer who took no part in IMP-APP-01, with read-only access and no inherited conversation.
- A review report is evidence for the Owner; it is never a gate approval. Only a verified Owner decision is.
- **G-IND** (the U01 independence gate) is unaffected and stays NOT SATISFIED. This review neither satisfies nor touches it, and no U01 artifact is in scope.

## 1. Bound identities (verify first)

| Item | Identity |
|---|---|
| Repository | `kraveerachat/DoomParfum-By-TK` |
| Base `main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| Implementation branch | `feat/p30-u03-disposable-principal` (LOCAL_ONLY until publication is authorized; the reviewer needs a bundle or the pushed branch) |
| Checkpoints | S1 `0dde7f0` → `4707e2d` → `3943488` → `debefcb` → `f4d4adc` → `7c64ac6`; S2 `0459555` → `c9b7045` (code) → `934b821` (records); S3 `23251d3` (opening) → **`13716b948ed267b36648f5acc31b799ca396ec29`** (code; the tree every final S3 run used) → S3 records (see `git log`) |
| Review range | `31fe9ab..` the S3 records commit |
| Amendment branch | `plan/p30-u03-amendment-a1`, commit `080706f` (parent `31fe9ab`), docs only, 5 files |
| U03 r7 | `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| SUS-1 r8 | `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| Stack ADR r4 | `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` |
| First-slice ADR (frozen `Post30SafeError.v1`) | `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5` |
| Register r9 | `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def` |
| Lock `service/requirements.lock` (Git LF) | `0a4fe0d6973eefb3a746054be572709461d0a152e0877210614885922f3a62f7` |
| Database image | `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` |
| Base image | `python:3.14.10-slim-trixie@sha256:f57c4c23…0604` (full digest in `service/Dockerfile`) |
| S3 test / runtime images (local) | `sha256:c9314710063f61f0da67f69e88fc412173c09e8e0d50230e420b5f769dee6a64` / `sha256:66d3e8f27cbf8fd903bc6dd28937a8c7ebdc80be46abddeffcc90cf2889a41d1` (rebuild and compare; image IDs are local) |
| T46 candidate file `service/tests/allowlists/t46_candidate.json` | file `6c8757337d5f5b0f37ca2ea19250612af3be009e680073fe328b4a0130c5ef31`; content `9e902bade94cb0c49cd85432e11b02a3971fd06c80bf7dc415e37f84c3c1d73b` |
| Migrations | 001 to 009 unchanged in S3; 001 to 008 identical to `main` |
| T47 traceability | `service/tests/test_t47_traceability.py`: 61 rows (P 15, R 18, A 20, F 8) |
| Private evidence manifest | S3 manifest SHA-256 `5770bba1d0d7195ca18fba15047f2da144ff9d98cd2b050f562e0af7f54c798f` (227 files) (held by the Owner; path not published). S1 and S2 manifests per their reports |

## 2. Review scope

| # | Area | Files | What to decide |
|---|---|---|---|
| 1 | Frozen error envelope | `principal/errors.py`, `app.py`, `tests/test_error_envelope.py` | Exact conformance to `Post30SafeError.v1` (fields, 8 codes, messages, status mapping, `request_ref` grammar, 512 B); closed-schema and negative-control tests; no implementation drift accommodated by changing the envelope |
| 2 | AT-08 and success bodies | `app.py`, `tests/test_error_envelope.py` (`test_callback_failure_independent_of_cause`, `SuccessBodies_Closed`), `tests/test_oidc_routes.py` | That the 401 never varies with the internal cause; AT-20 ownership, budget and cookie neutrality unchanged; the three PROVISIONAL bodies are minimal and closed; the localized AT-07/AT-08 views remain U07 obligations |
| 3 | T47 one-to-one | `tests/test_t47_*.py` | That each of the 61 rows maps to a test that really exercises it; no experimental test used as evidence |
| 4 | T08 (g), T36, T45 | `tests/test_db_integrated.py`, `tests/test_db_rotation.py`, `tests/support/operator.py` | Integrated restart and other-subject behaviour at every R1 to R8 boundary; the accepted r7 rule alone in the accepted-contract tests |
| 5 | D2 / E-SUB-1 | amendment §3; `tests/test_static_startup.py` | That no supported configuration avoids the import-time `ldconfig -p`, and that the exception text is the smallest |
| 6 | D3 / W-R7 (A1) | amendment §4; `tests/test_db_wr7_amendment.py` (EXPERIMENTAL); `operator.py` rule `a1` | Check the PostgreSQL 16.16 source reasoning (gaps (a) and (b)), the startup-set predicate, the residuals and fail-closed behaviour; whether R-s and the T45/T47 deltas are complete |
| 7 | T46 | [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]] | Accept, amend or reject the candidate; only an accepted list makes T46 pass. C-PUBLIC-H stays BLOCKED until then |
| 8 | D1 | [[2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record]] | Hash pin and allowlist; whether a cryptographic Sigstore check is wanted |
| 9 | H1 | `principal/backchannel.py`, `tests/test_h1_backchannel.py`, S3 report §6 | Strict acceptance at D versus the 250 ms containment bound |
| 10 | Whole-branch S1 and S2 scope | per the S2 handoff, areas 1 to 9 | Unchanged S1/S2 questions remain open, because no review has been commissioned yet |
| 11 | Public-safe history | the whole range and the amendment | No secret, raw evidence, private path or absolute custody path in any commit |

## 3. Questions for the reviewer

1. Is every failure body byte-shape-identical to the frozen envelope, and does any path still emit a non-frozen body or status (besides the flagged AT-04 405)?
2. Can any AT-08 observable (status, body other than `request_ref`, headers, timing class, cookies) reveal the internal cause?
3. Are the three success schemas the smallest closed bodies that U03 needs, and is nothing UI-facing placed in the service?
4. Does the A1 predicate close gaps (a) and (b) for PostgreSQL 16.16? Is there another path by which an authenticated backend of the LOGIN escapes both `pg_stat_activity` and the startup set? Is the process-ID-reuse residual acceptable in its stated fail-closed direction?
5. Is E-SUB-1 necessary, and is it bounded enough (fixed argv, import-time only, at most two spawns)?
6. Are the T47 mappings genuine, especially I-AUTH A-1 to A-20 (new in S3) and the R rows mapped to DB tests?
7. List separately every finding that needs a docs-only amendment, apart from code findings.

## 4. How to reproduce (disposable only)

As in the S2 handoff. The S3 additions:

```text
# whole suite (≈ 15 min: two modules wait past L + V_max on purpose)
DPT_TEST_PATTERN=test_*.py
# experimental amendment validation only
DPT_TEST_PATTERN=test_db_wr7_amendment.py
# the lock check that skips in a normal run
docker run --rm -v <abs>/service/requirements.lock:/app/service/requirements.lock:ro \
  --entrypoint python dpt-u03-svc:<tag>-test -m unittest \
  service.tests.test_static_startup.T20_StaticImports.test_installed_set_equals_lock
```

Use a unique run id; only `dpt-u03-*` resources; never run a global Docker cleanup. No live database, identity provider or rotation.

## 5. Not to be reviewed as accepted

- T46 is a candidate; C-PUBLIC-H stays BLOCKED.
- Amendment A1 is PROPOSED and has no effect until the Owner merges it.
- These gates stay as they are: C-REVAL, D-KC-C, D-TLS, C-PROV, the U05 gates, U06 (NOT DEMONSTRATED), UP-G1 (BLOCKED), LR-08-B, every U01 gate, G-IND (NOT SATISFIED), Q-F (PENDING), U01 acceptance 0/169.
- No receipt exists; one is written only at acceptance.
