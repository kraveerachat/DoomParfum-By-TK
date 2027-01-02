---
id: IMP-APP-01-S1-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
updated: 2026-12-04
tags: [doomparfum, implementation, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S1 summary

PUBLIC_SAFE. Full report: [[2026-12-04_IMP-APP-01_S1_Report]]. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].

- **Baseline verified:**
  - PR #39 and PR #40 are MERGED with their heads preserved.
  - `main` = `31fe9ab`.
  - U03 r7, SUS-1 r8 and Stack ADR r4 hashes match.
- **Branch:** `feat/p30-u03-disposable-principal` in an isolated worktree. Commits `0dde7f0`, `4707e2d`, `3943488`, `debefcb`, plus the records commit. **LOCAL_ONLY**: no push and no PR.
- **B-2: VERIFIED WITH CONDITIONS.**
  - Hash-pinned 20-distribution lock; both image digests match; non-FIPS verified; libpq 17.12 pure-Python; AnyIO exclusion holds.
  - **Condition:** Authlib 1.9.10 has four advisories, all fixed in 1.9.11. Authlib is never imported and all OIDC work is held; the pin decision is the Owner's.
  - **Observation:** psycopg's libpq lookup runs `/sbin/ldconfig -p` through `ctypes`, which conflicts with the literal wording of ADR §4.6.
- **B-3: H1 DEMONSTRATED.** 19/19 tests; every deadline case returned within 5.3 ms of D = 4000 ms; two workers with fail-fast; late results discarded; no fd leak.
- **B-1: implemented** (OIDC routes held):
  - the U03 HTTP surface (status and end only);
  - the session, lease and publication authority;
  - admission, activation, the start-up guards and the audit ring;
  - migration 009 and the §7.4 connection broker;
  - the disposable PostgreSQL 16.16 environment and provisioning templates.
- **Tests:** 121 run, 120 passed, 1 skipped (lock equality, which the build enforces), 0 failed. Coverage:

  | Status | Tests |
  |---|---|
  | PASS | T01–T05, T09–T14, T16–T19, T27, T34, T35, T43; most in-process rows |
  | PARTIAL | T08, T15, T28, T37, T42, T45, T47 |
  | NOT RUN | T24, T36, T39, T40, T41 |
  | Candidate only | T46 |

- **IV-1: executed.** `NOLOGIN` refuses an in-flight authentication; in-flight authentications are invisible to the usename fence; the timeout is enforced. **Finding:** a reloaded `authentication_timeout` does not apply to an authentication already in flight, which affects W-R7 (ii) and is referred to C-PROV / the Owner.
- **IV-2: not executed** (held with OIDC).
- **Gates unchanged:** C-PUBLIC-H, C-REVAL, D-KC-C, D-TLS, C-PROV, UP-G1, every U01 gate, Scope C and PR #8. U01 and U04 to U07 are not complete. The synthetic enqueue is not U06 evidence.
- **Next:**
  1. Owner decisions on the B-2 conditions, the IV-1 finding, the timeout values and the T46 candidate.
  2. Independent review (handoff prepared).
  3. A publication authorization for a Draft PR.
