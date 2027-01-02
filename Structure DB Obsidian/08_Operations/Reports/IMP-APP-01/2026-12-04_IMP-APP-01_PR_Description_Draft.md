---
id: IMP-APP-01-PR-DRAFT
project: DoomParfum By TK
type: pr_description_draft
status: draft
owner: human-owner
updated: 2026-12-04
tags: [doomparfum, implementation, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Draft PR description: IMP-APP-01 (not published)

PUBLIC_SAFE. **This is a draft for the Owner.** No PR exists. Publication needs a separate authorization (§5.6 agent publishing identity).

---

**Title:** `feat(IMP-APP-01): P30-U03 disposable application principal (Draft)`

**Base:** `main` (`31fe9ab`). **Head:** `feat/p30-u03-disposable-principal`.

## Scope

This implements the U03-owned boundaries of [[Post_PR30_U03_Application_Principal_Contract_r7]] (ACCEPT-DESIGN, Register r9 §19) for the **disposable** test environment only. It runs under Owner authorizations B-1, B-2 and B-3 of 2026-12-04. Planning PR #39 is merged and the approved plan is `c56033e`.

- `service/`: the U03 HTTP surface (session status and end only), the in-memory authority (sessions, leases, publication records, validity predicate V), admission, activation records, the §7.4 connection broker, start-up guards, the audit ring and the H1 back-channel client.
- `database/migrations/009_application_principal.sql`: an additive NOLOGIN group with USAGE on `dpt_guard` and EXECUTE on `principal_id()` only.
- `service/compose.yaml`: a disposable PostgreSQL 16.16 (pinned digest) on an internal network, with a per-run CA.
- `service/provisioning/`: disposable-only templates. Live execution is **not authorized**.

## Not in scope / held

- The OIDC sign-in start and callback, held under the Authlib 1.9.10 advisory condition (B-2).
- U04, U05 (grants and policies), U06 transport and U07.
- Live provisioning (C-PUBLIC-H **BLOCKED**), C-REVAL, D-KC-C, D-TLS, C-PROV, UP-G1 and the U01 gates.

Scope C and PR #8 are unchanged.

## Tests

121 tests ran in the disposable environment: **120 passed, 1 skipped, 0 failed**. Coverage by U03 §9 ID is in the S1 report, including the PARTIAL and NOT RUN rows. IV-1 was executed at T45 (with a finding). IV-2 was not executed.

Reproduce:

```text
docker build --target test -t dpt-u03-svc:test service
DPT_TEST_IMAGE=dpt-u03-svc:test DPT_EVIDENCE_HOST=<dir> docker compose -p dpt-u03-<id> -f service/compose.yaml up -d --wait db
DPT_TEST_IMAGE=dpt-u03-svc:test DPT_EVIDENCE_HOST=<dir> docker compose -p dpt-u03-<id> -f service/compose.yaml run --rm --no-deps tests
docker compose -p dpt-u03-<id> -f service/compose.yaml down -v --remove-orphans
```

## Risks and open decisions

1. **Authlib pin.** 1.9.10 has four advisories, all fixed in 1.9.11. Owner decision needed.
2. **psycopg `ldconfig` subprocess at import.** It conflicts with the literal wording of ADR §4.6. Owner decision needed.
3. **IV-1 finding.** An in-flight authentication keeps the `authentication_timeout` it started with, which affects W-R7 (ii) and is referred to C-PROV.
4. **Timeouts.** Statement 3 s and lock 1 s reuse the existing read profile; the contract gives no numbers.
5. **T46.** The allowlist is a candidate until reviewed.

## Records

[[IMP-APP-01_P30_U03_Disposable_Principal]], [[2026-12-04_IMP-APP-01_S1_Report]], [[2026-12-04_IMP-APP-01_S1_Summary]], [[2026-12-04_IMP-APP-01_Independent_Review_Handoff]].

🤖 Generated with [Claude Code](https://claude.com/claude-code)
