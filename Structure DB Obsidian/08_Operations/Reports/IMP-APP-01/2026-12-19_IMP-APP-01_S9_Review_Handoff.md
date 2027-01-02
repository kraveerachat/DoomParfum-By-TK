---
id: IMP-APP-01-S9-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-19
tags: [doomparfum, review-handoff, implementation, p30-u03, b-2, t46, t39, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: IMP-APP-01 S9 delta (Post-PR42 consolidated review remediation)

PUBLIC_SAFE. The author wrote this for a reviewer who is **not** the author. It commissions nothing by itself; the Owner chooses the reviewer. This handoff asks for a **delta review**: the S9 corrections against the Post-PR42 consolidated independent technical review of `b844061` / `10e633e`.

## 1. Exact binding

| Item | Value |
|---|---|
| Branch | `feat/p30-u03-disposable-principal` (`LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`) |
| Delta base | `10e633e09fd65239724553a50d7aa08f5665e20f` (S8 records on code `b84406117c142d08c5e3937d23c47b40d8e8a595`) |
| Code checkpoint under review | `4bee6a820b6cecc6c665e5bf2c812f45a0d780ac`, which is `54be518df114482fda6a95ddb5b4bed571cfcc04` (fixes and tests) plus test-only T39 fixes |
| Runtime image | `dpt-u03-svc:s9b-runtime` = `sha256:b5d8952476234c256d5a10957ca4216c2a68bf7918406a7a40a9cfd1874c89c0`; platform manifest `sha256:bd559184a475d8114b5fb3df04daf03c69b2242a2c5f96b8e5f51e9af5e87483`, config `sha256:389f6eebfea0e119f80be541a00466b45b29d2a0d1fc84f977ccd536eb73685e` |
| Test image | `dpt-u03-svc:s9b-test` = `sha256:0cbc6b577b6221cece5ee6197abfbe256b9d10e439ea06872b3150bb04c01cb9`; platform manifest `sha256:377908655894f94c2ee9c7cf6f1a3b4b46ad0b05d76f2a955da7b2b876e0959f` |
| Image source | `git -c core.autocrlf=false archive 4bee6a8 service` (92 files, 0 with CR) |
| Records | the S9 records commit after `4bee6a8` on the same branch |

The image IDs are OCI index digests and include a build attestation, so a rebuild changes the ID. Compare a rebuild by its platform manifest, config and layers instead. The runtime platform manifest of the intermediate `s9a` pair, built from `54be518`, is identical: the commits differ only in tests.

## 2. What to review

1. **Findings 1–5 (source).** For each, is the fix in `54be518` correct and complete against the review's closure criterion? Is the regression test independent, and does it fail on `10e633e`? The author observed 14 failures and 3 errors there. Specifically:
   - **Finding 1:** no operation work before admission; exactly-once slot conversion on every exit.
   - **Finding 2:** one absolute deadline; no operation scheduled at or after D; no connection attempt at or after D.
   - **Finding 3:** both orders and the same step; a record whose session left the store.
   - **Finding 4:** only terminal metadata kept; bounded lineage.
   - **Finding 5:** exact M7 value; the shipped definition unchanged.
2. **Finding 6 (T39).** Does `t39_stack.py` drive real matched-transaction failures and issued-session failures through the **running** runtime container? Are its oracle (`case_findings`) and its controls (`test_s9_t39_stack_detectors`) sensitive? Does pacing ever let the rate limit refuse a case?
3. **A1 residuals.** Does `test_s9_a1_oracle_residuals.py` close the LOW items? Is A1-core conformance unchanged (9 OK; 8/8 mutation controls)?
4. **B-2.** Specifically:
   - Does `fips_probe.py` prove non-FIPS on the exact images?
   - Does `b2_closure_probe.py` satisfy ADR r4 §4.6? Check: the full resolved source set, process references with reachability, native modules, and gates.
   - Are the B3 dispositions (report §6.4) right? In particular, is CPython gh-160923 unreachable while FIPS is off?
   - Do the 16 runtime and 84 test files equal the Git blobs at `4bee6a8`?
5. **T46 (oracle only).** Is the expectation independent of the observation? Is the array element-ACL attribution correct? Are the 10 controls sensitive? This is **not** an acceptance request: acceptance and C-PUBLIC-H remain separate.
6. **Regression.** Re-run the full suite against the test image in a disposable project (report §6.5 gives the counts). Also re-run E-SUB-1, T29, the static start-up check and `t39_stack.py`.

## 3. Out of scope

W-R7 and M6-PX semantics (amendments, not effective); the T46 allowlist decision; C-PUBLIC-H; B-1 live provisioning; C-PROV; U01 / G-IND; U05 to U07; any live system; pin changes (these are Owner decisions).

## 4. Expected output

The report should give:
- the exact commit and image IDs reviewed;
- findings with severity and location;
- a verdict for each item in §2;
- a closure status for each original finding (BE-1..6, BE-A1, B2-1..4, T46-1..2);
- an overall verdict;
- the reviewer's provenance.

A review report is not gate approval. B-2, B-3, T46 and U03 acceptance remain the Owner's decisions.
