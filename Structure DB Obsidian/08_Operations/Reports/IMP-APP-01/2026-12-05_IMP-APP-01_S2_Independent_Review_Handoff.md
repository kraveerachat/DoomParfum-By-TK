---
id: IMP-APP-01-S2-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-05
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Independent-review handoff: IMP-APP-01 (S1 + S2, U03 complete candidate)

PUBLIC_SAFE. Replaces nothing: the S1 handoff [[2026-12-04_IMP-APP-01_Independent_Review_Handoff]] stays as written; this handoff covers the whole branch after S2. Full session report: [[2026-12-05_IMP-APP-01_S2_Report]]. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].

**Reviewer independence.** The author of S1 and S2 (Claude Code, `claude-opus-5-5`) must not review this work. The Owner commissions a reviewer who did not take part in IMP-APP-01 S1 or S2, with read-only access to the branch and no inherited conversation. A review report is evidence for the Owner; it is never a gate approval.

## Target

- Repository `kraveerachat/DoomParfum-By-TK`, branch `feat/p30-u03-disposable-principal` (LOCAL_ONLY until the Owner authorizes publication; the reviewer needs the branch bundle or the pushed branch).
- Base `main` = `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`; review range `31fe9ab..<S2 checkpoint SHA in the task note>`.
- Normative inputs (verify these hashes first):
  - U03 r7, SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076`;
  - SUS-1 r8, SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62`;
  - Stack ADR r4, SHA-256 `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380`;
  - Owner Decision Register r9 §19.

## Review scope (one focused review)

| # | Area | Files | What to decide |
|---|---|---|---|
| 1 | Source and migration 009 | `service/app.py`, `config.py`, `principal/*.py`, `database/migrations/009_application_principal.sql`, `service/provisioning/*` | Conformance to U03 r7 §5 to §7; G1/G2; broker checks; no data route |
| 2 | Authlib and OIDC | `principal/oidc.py`, `principal/proof.py`, `principal/startup.py`, `requirements.lock`, `pyproject.toml` | D1: Authlib 1.9.11 used only for the RFC 7636 PKCE primitive; the 42-module allowlist guard; joserfc signature-only; every PV rule in service code; AT-20 rows and rule (f)/(g) |
| 3 | Dependency exception (D2) | `tests/test_static_startup.py` (D2 tests), the S2 report §D2 | Whether the psycopg `ldconfig -p` import-time subprocess fits a bounded ADR §4.6 exception; the proposed amendment text |
| 4 | W-R7 rotation evidence (D3) | `tests/support/operator.py`, `tests/test_db_rotation.py`, `tests/test_db_iv1.py` | The bound B = max(t_N + V_N, L + V_max); whether it covers authentications already in flight; fail-closed behaviour; the classification (implementation-time enforcement in the disposable operator + a docs-only amendment to W-R7 (ii) before C-PROV) |
| 5 | H1 (B-3) | `principal/backchannel.py`, `tests/test_h1_backchannel.py` | H1-1 to H1-7 against the 20 H1 tests; strict result acceptance at D vs measured worker-completion granularity |
| 6 | T46 candidate | `tests/test_db_inventory.py`, `tests/allowlists/t46_candidate.json` | Accept, amend or reject the inventory (3237 routines, 725 types, 4 languages, provenance per row) and its binding; only an accepted list makes T46 a pass |
| 7 | Traceability | S2 report §Traceability | Whether each T01–T47 status is justified, especially every PARTIAL and NOT RUN |
| 8 | Runtime containment | `tests/runtime_containment.py`, `tests/t39_driver.py`, `Dockerfile` | T29 and T39 method and the DG-4 log-driver policy chosen here (json-file, max-size 1m, max-file 2) |
| 9 | Isolation and public-safe history | the whole range | Disposable-only resources; no secret, raw evidence or private path in any commit |

## Questions for the reviewer

1. Does any code path accept a proof that is unsigned, test-issued, or signed by a key other than the exact thumbprint current at issuance (PV-27)?
2. Is every AT-20 row reached by exactly the rule (f)/(g) order, with T11 before any lookup and no failure path carrying a `Set-Cookie`?
3. Is the Authlib allowlist (exact closure of `authlib.oauth2.rfc7636`, version check, import refusal of any extra module) a sufficient reconciliation of the S1 import restriction?
4. Does the D2 audit-hook evidence (two `/sbin/ldconfig -p` spawns, fixed argv and environment, import-time only, zero after import) justify a bounded exception, and is the proposed text the smallest one?
5. Does the D3 bound hold for an authentication begun under an earlier, larger `authentication_timeout`; is `pg_settings.max_val` an acceptable "verified" maximum; and is restarting on any `pg_conf_load_time()` change sufficient for stability?
6. Is H1 demonstrated (H1-1 to H1-6), or should an H1a handoff be prepared?
7. Are the D4 timeouts exactly the U03 r7 §5 values, with the statement timeout capped by the remaining deadline?
8. Mandatory amendments: list separately any change that needs a docs-only planning amendment (expected: ADR §4.6 for D2; U03 r7 §5A W-R7 (ii) for D3; the AT-08 response status code and the provisional success schema names) instead of mixing them with code findings.

## How to reproduce (disposable only)

```text
cd service
docker build --target runtime -t dpt-u03-svc:<tag>-runtime .
docker build --target test    -t dpt-u03-svc:<tag>-test .
DPT_TEST_IMAGE=dpt-u03-svc:<tag>-test DPT_EVIDENCE_HOST=<empty dir> \
  docker compose -p dpt-u03-<runid> -f compose.yaml up -d --wait db
DPT_TEST_IMAGE=... DPT_EVIDENCE_HOST=... docker compose -p dpt-u03-<runid> -f compose.yaml run --rm --no-deps tests
docker compose -p dpt-u03-<runid> -f compose.yaml down -v --remove-orphans
docker run --rm --network none -v <abs>/service/tests/runtime_containment.py:/probe/rc.py:ro \
  --entrypoint python dpt-u03-svc:<tag>-runtime -B -I /probe/rc.py          # T29
python service/tests/t39_driver.py <runid> dpt-u03-svc:<tag>-runtime dpt-u03-svc:<tag>-test <evidence dir>   # T39
```

The full run takes about 15 minutes: the rotation suite waits until the server is past L + V_max (600 s) on purpose. Use a unique `<runid>`; never run a global Docker cleanup.

## Not to be reviewed as accepted

C-PUBLIC-H stays BLOCKED (T46 is a candidate). C-REVAL, D-KC-C, D-TLS, C-PROV, the U05 gates, U06 (NOT DEMONSTRATED), UP-G1 (BLOCKED), LR-08-B, every U01 gate, G-IND (NOT SATISFIED) and Q-F (PENDING) are unchanged. No live Keycloak, no live database and no live rotation were used or authorized.
