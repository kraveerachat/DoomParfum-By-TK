---
id: IMP-APP-01-PR-DRAFT-S2
project: DoomParfum By TK
type: pr_description_draft
status: draft
owner: human-owner
updated: 2026-12-05
tags: [doomparfum, implementation, application, p30-u03, pr-draft, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Draft PR description: IMP-APP-01 (not published)

PUBLIC_SAFE. Supersedes the S1 draft [[2026-12-04_IMP-APP-01_PR_Description_Draft]] for the body to publish (the S1 file is kept unchanged as written). **Not published:** no push and no PR were authorized in S1 or S2. Publication needs a separate Owner authorization and the agent publishing identity (DEVELOPMENT_WORKFLOW §5.6).

Suggested title: `feat(service): P30-U03 disposable application principal (IMP-APP-01) — Draft`

---

## Summary

The U03 application principal of DPT-PLAN-011 (merged planning PR #39), implemented against the **disposable** PostgreSQL 16.16 and a **synthetic** OIDC issuer only. Draft: acceptance requires the independent review ([[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]]) and the Owner decisions listed below. No live database, no live Keycloak, no real data, no live rotation.

## Scope

- `service/` read service, U03 surface only: session status, session end, sign-in start (`POST /v1/auth/start/{en,th}`) and callback (`GET /v1/auth/callback`). No data route (U05, U06).
- `principal/`: authority and §5B primitive, admission (AD-1 to AD-11), activation (§5A), §7.4 broker with the U03 r7 §5 timeouts, H1 back channel, OIDC transactions (SUS-1 r8 AT-01 to AT-20), proof validation and provider cache (PV-01 to PV-27), start-up guards (Authlib allowlist, telemetry, libpq, single instance), audit ring and DG-1 diagnostics.
- `database/migrations/009_application_principal.sql` and `service/provisioning/*` (disposable templates).
- Tests: in-process, disposable-database, real-TLS synthetic issuer (IV-2), runtime-image containment (T29), running-container audit custody (T39), mutation controls.
- Dependency change: Authlib 1.9.10 → 1.9.11 (D1; four 2026-12-02 advisories), PKCE primitive only.

## Not in scope / held

U04 to U07, the UI server, live Keycloak, TLS termination, provisioning of any real LOGIN, the C-PROV operator procedure, any live rotation, real catalogue data.

## Owner decisions and amendments needed before acceptance

1. **D2** — psycopg's import-time `/sbin/ldconfig -p` subprocess vs ADR r4 §4.6: bounded exception text proposed (docs-only amendment).
2. **D3** — W-R7 (ii): the configuration-stability bound B = max(t_N + V_N, L + V_max); implementation-time enforcement in the disposable operator; docs-only amendment proposed for the contract before C-PROV.
3. **D5** — review of the T46 candidate (C-PUBLIC-H stays BLOCKED until then).
4. Provisional names to confirm in SUS-1/U07: the success schema names and the callback failure status (401).

## Tests

Results at code checkpoint `c9b7045`:

| Check | Result |
|---|---|
| Disposable PostgreSQL 16.16 full suite | 187 run, 186 passed, 1 skipped, 0 failed |
| Mutation controls | 6/6 killed |
| T29 runtime-image probe | PASS |
| T39 running-container custody | PASS |
| IV-2 | executed |

An earlier full run's three test-defect failures are preserved in the report. See the S2 report for exact commands, counts and evidence hashes. Status by U03 test ID is in the report's traceability matrix; PARTIAL and NOT RUN items are listed there, not hidden.

## Gates (unchanged)

C-PUBLIC-H BLOCKED; C-REVAL, D-KC-C, D-TLS, C-PROV; U05 gates; U06 NOT DEMONSTRATED; UP-G1 BLOCKED; LR-08-B pending; all U01 gates; G-IND NOT SATISFIED; Q-F PENDING; U01 BatchA unauthorized; U01 acceptance 0/169; Scope C and PR #8 unchanged.

## Records

[[IMP-APP-01_P30_U03_Disposable_Principal]], [[2026-12-04_IMP-APP-01_S1_Report]], [[2026-12-05_IMP-APP-01_S2_Report]], [[2026-12-05_IMP-APP-01_S2_Summary]], [[2026-12-05_IMP-APP-01_S2_Independent_Review_Handoff]].

🤖 Generated with [Claude Code](https://claude.com/claude-code)
