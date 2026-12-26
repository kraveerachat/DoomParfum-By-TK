---
id: IMP-APP-01-S8-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-16
tags: [doomparfum, review-handoff, implementation, p30-u03, b-2, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: IMP-APP-01 S8 checkpoint and s8b image pair (B-2)

PUBLIC_SAFE. Written by the author for a reviewer who is **not** the author. It commissions nothing by itself. The Owner chooses the reviewer.

## 1. Exact binding

| Item | Value |
|---|---|
| Branch | `feat/p30-u03-disposable-principal` (local; `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`) |
| Code checkpoint | `b84406117c142d08c5e3937d23c47b40d8e8a595` (parent `e8a04529201ea45fa2a4898ce9e61802812234da`, then `cd7e980` = merge of `main` `6c60de3`) |
| Runtime image | `dpt-u03-svc:s8b-runtime` = `sha256:91a42abfb1585f3f956bf424ee9dd246167f22791195648a3e0e3b50ed71f015`; platform manifest `sha256:ec12af884b81a978cc58afabd9947caf72dbc8e9e18e6e122b819f8692c61d3d`, config `sha256:6687c2c7f4dda81bad872310d585538e34e39c5d67a88d7bad53da3513a5dd9d` |
| Test image | `dpt-u03-svc:s8b-test` = `sha256:087ec2be78b43a359a12592e6887097296274907c722cb51b776170bdb2b79d3` |
| Image source | `git -c core.autocrlf=false archive b8440611 service` (81 files) |
| Records | the S8 records commit, after `b844061` on the same branch |

The image IDs are OCI index digests (Docker Desktop containerd store). Each index includes a build attestation, so a rebuild changes the ID. To check a rebuild, compare the platform manifest, the config and the layers.

## 2. What to review

1. **A1-core conformance.** Does `service/tests/test_a1_core_conformance.py` at `b844061` test A1-core §4 (A1-3 success bodies) and §5 (AT-04-M1 r3) with independent oracles? Do the spies prove that nothing is parsed before a 405 or a structural 400? Are findings R-02 to R-05 of the earlier model review closed? Does the R-01 disposition hold (no change to the merged A1-core file)?
2. **No behaviour change.** Since `11d5d96` (S7), `service/app.py` and `test_error_envelope.py` change only in comments and docstrings, and `b844061` changes the test file only.
3. **Images (B-2).** Do the 16 runtime and 73 test files equal the Git blobs at `b844061`? Are the base image, `requirements.lock` and `Dockerfile` unchanged? Does E-SUB-1 hold on both images, and T29 on the runtime image with the lock mounted?
4. **Regression.** Re-run the full suite against the test image in a disposable project: expected 339 tests, OK, skipped = 3. Also re-run the static start-up check (17 OK) and T39 (PASS).
5. **Completion matrix** (report §5). Is anything marked contract-blocked actually implementable now? Is anything marked conforming not actually covered?

## 3. Author evidence (private on request through the Owner; SHA-256)

| Evidence | Hash |
|---|---|
| Full suite `s8bfinal` run log | `2db6920c4ffff71267aff1cc39a25046bc458a6aa1cfcabb24a0c3224467d582` |
| Launcher | `c5ed2a3556777e5a720876cb34ae43785358446ed446d1afdd7f0da8443c122e` |
| T39 result / driver log | `fd6b3a293bdad067b8dd6ad75b877b15d4cfa26571c8dbcec5acbd45f8c8be96` / `7c6aa6bfded63813c470925c7f1af09ffc2645d60ce554acff828067d4f62dc4` |
| E-SUB-1 (both images) / T29 | `9b9fd1435c5dad7bc3e13612f600753baedb5ade34778f5f64bc9ae2d1397cda` / `8de019aee1fe4dce35b968cc9f5aaef843290bc668be76106226669db942ad75` |
| Mutation controls new / old tests | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` / `7b20c1f4dc8cfa281392cf9f72d98dd74b0e7df97d94d0247409baa02bc8ee99` |
| Runtime manifests (S8 and s8b) | `889b67360192b1b34a6786994620fef478e7f51df9eb86c658cc8a935f7ad756` |
| Earlier model review of `e8a0452` (report / bundle) | `83178bc52b3812d25d6637d43021dac34b8ae1559acb50c33f9437001204ddd7` / `48a9655bd05b8b66e064b022ca96857c4243a8682270021f281200a2a048e4c0` |

The author produced all of this evidence. A reviewer should re-derive what it relies on.

## 4. Out of scope

- W-R7 and M6-PX semantics: they are amendments, not yet effective.
- The T46 allowlist decision.
- B-1 live provisioning, C-PROV, U01 / G-IND, U05 to U07.
- Any live system.

## 5. Expected output

The report should give:
- the exact commit and image IDs reviewed;
- findings, each with a severity and a location;
- a verdict for each of the five items in §2, and an overall verdict;
- the reviewer's provenance: who reviewed, with which tools, and any author involvement.

A review report is not gate approval. B-2 acceptance and U03 acceptance remain the Owner's decisions.
