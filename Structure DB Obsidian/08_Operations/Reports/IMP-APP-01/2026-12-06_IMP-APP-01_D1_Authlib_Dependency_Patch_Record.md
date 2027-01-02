---
id: IMP-APP-01-S3-D1-RECORD
project: DoomParfum By TK
type: dependency_patch_record
status: final
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, dependency, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# D1: Authlib 1.9.10 → 1.9.11, compatible dependency patch (additive record)

PUBLIC_SAFE. Additive record for Owner direction D1 (S3). It does not rewrite the S2 record in [[2026-12-05_IMP-APP-01_S2_Report]] §D1, which stays as written. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].

## Classification

**Compatible dependency patch inside ADR r4.** It changes the patch version only. The API surface the service uses (`authlib.oauth2.rfc7636`) is unchanged, and so is the dependency closure (`requires_dist` unchanged: `cryptography>=45.0.1`, `joserfc>=1.6.8`). It is **not** an amendment of an accepted document. ADR r4 still names 1.9.10 in its pinned-version text; the proposed Amendment A1 (`Post_PR30_U03_Amendment_A1` (amendment branch), branch `plan/p30-u03-amendment-a1`, unpublished) records 1.9.11 as a compatible patch note, without editing ADR r4.

## Facts (unchanged since S2; re-verified in S3 where stated)

| Item | Value |
|---|---|
| Version | `authlib==1.9.11` |
| Wheel hash in the lock | `sha256:d1948a155562ffe4090ff68f3475d1708f141fc3774ae7d45ccfb3fdaa8fa5b0` |
| sdist hash in the lock | `sha256:be5949a75d1b6c561098f2d4c79bba58ccfd162efdf94848331378c75de99636` |
| Lock file SHA-256 (Git LF bytes) | `0a4fe0d6973eefb3a746054be572709461d0a152e0877210614885922f3a62f7` (S3: unchanged) |
| Advisories closed by 1.9.11 | GHSA-vg67-6p2g-mfhc, GHSA-2c3j-qwxw-7hg9, GHSA-j9px-qhmf-w8c3, GHSA-7j7q-pr24-2r3f. None applies to the accepted usage (S2 table) |
| Runtime boundary | `startup.check_authlib()` requires 1.9.11, imports `authlib.oauth2.rfc7636` only, and refuses start-up if any Authlib module outside that primitive's 42-module closure is loaded |
| Installed set equals lock | S3: `test_installed_set_equals_lock` run with the lock mounted read-only, in the S2 test and runtime images: **OK** in both (the test skips in a normal run because the image does not contain the lock; the build installs with `--require-hashes --no-deps --only-binary=:all:` and then runs `pip check`) |

## Provenance: what was and was not verified

- A PEP 740 attestation is published for the wheel. It names publisher GitHub `authlib/authlib`, workflow `pypi.yml` and environment `pypi-release`, and its subject digest equals the wheel hash above. Only that **digest equality** was checked.
- **The Sigstore signature and its certificate chain were NOT cryptographically verified.** No transparency-log inclusion proof was checked, and no claim of verified provenance is made.
- The integrity guarantee actually in force is the hash pin: `pip install --require-hashes` fails on any other bytes.

## Reviewer checks

1. The lock hash and the two Authlib hashes above against `service/requirements.lock` at the review checkpoint.
2. `service/principal/startup.py` `check_authlib` and its tests in `test_static_startup.py` (version, allowlist and fresh-process closure).
3. Whether the Owner wants a cryptographic Sigstore verification before C-PUBLIC-H. That would be a separate, tool-dependent step. It is not done here.
