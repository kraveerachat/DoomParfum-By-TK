---
id: IMP-APP-01-S2-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
updated: 2026-12-05
tags: [doomparfum, implementation, application, p30-u03, oidc, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S2 summary

PUBLIC_SAFE. Full report: [[2026-12-05_IMP-APP-01_S2_Report]]. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Review handoff: [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]].

- **Baseline:** S1 checkpoint `7c64ac6` verified on `feat/p30-u03-disposable-principal` (base `main` `31fe9ab`); S2 opened with `0459555` (exact intended file manifest). **LOCAL_ONLY**: no push, no PR.
- **D1 (Authlib 1.9.11): applied.** Four advisories (2026-12-02), none reachable from the accepted usage; release, hashes and closure verified; the PEP 740 attestation was matched to the wheel digest but its Sigstore signature was not cryptographically verified. The import rule is now an exact allowlist: `authlib.oauth2.rfc7636` and its 42-module closure, version 1.9.11, start-up refused otherwise.
- **D2 (psycopg `ldconfig`): bounded exception candidate, not accepted.** Exactly two `/sbin/ldconfig -p` spawns at import (fixed argv, `LC_ALL=C`, no shell, zero after import); ADR §4.6 amendment text proposed. B-2 is **not** fully satisfied.
- **D3 (IV-1 / W-R7): correction prepared, fail-closed kept.** Bound B = max(t_N + V_N, L + V_max) using the server's configuration load time and the reported maximum; a reload restarts the count; anything unverifiable keeps the LOGIN NOLOGIN and the binding quarantined. Implementation-time enforcement in the disposable operator; docs-only W-R7 (ii) amendment needed before C-PROV. No live rotation.
- **D4 (timeouts): applied** — 500 / ≤ 3000 (capped by the deadline) / 1000 / 2000 / 5000 / 1000 ms, verified on the disposable DB.
- **D5 (T46): candidate prepared** — 3237 routines, 725 types, 4 languages with provenance, bound to server 16.16, the DB image digest and migrations 001–009; deterministic comparison and a negative control. **T46 NOT passed; C-PUBLIC-H BLOCKED.**
- **Implementation:** OIDC sign-in (start + callback, AT-01–AT-20, PV-01–PV-27, AD-4 budget, AT-17 compare-and-issue, cookie neutrality), H1 strict acceptance at D, the timeouts, the T29 runtime probe and the T39 running-container driver.
- **B-3:** H1 demonstrated; 20 H1 tests; strict acceptance at D (no grace) is distinct from measured worker completion (≤ 250 ms); no H1a handoff needed.
- **Tests:**

  | Run | Result |
  |---|---|
  | Final disposable full suite | 187 run, 186 passed, 1 skipped, 0 failed |
  | First full run (preserved) | 2 failures and 1 error, all test defects; fixed and recorded |
  | Mutation controls | 6/6 killed |
  | T29 | PASS |
  | T39 | PASS |
  | IV-2 | executed (synthetic issuer over real TLS) |
- **Still PARTIAL:** T08 (g), T36 (integrated restarts), T45 (three cases), T47 (row-by-row mapping). T46 CANDIDATE.
- **Private retention:** S1 originals (11, all hashes matched) and the S2 evidence copied with SHA-256 manifests to the Owner's private vault (path not recorded publicly).
- **Checkpoint:** code `c9b7045` (26 files), then the S2 records commit. Not pushed.
- **Next:** independent review; Owner decisions on D2, D3 and the T46 candidate; provisional names; a separate publication authorization.

U03 is **not** complete and **not** accepted. No receipt. All protected gates unchanged.
