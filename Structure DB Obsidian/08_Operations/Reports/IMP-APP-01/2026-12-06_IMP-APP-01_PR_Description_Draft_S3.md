---
id: IMP-APP-01-PR-DRAFT-S3
project: DoomParfum By TK
type: pr_description_draft
status: draft
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, pr-draft, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Draft PR description: IMP-APP-01 after S3 (not published)

PUBLIC_SAFE. This draft supersedes [[2026-12-05_IMP-APP-01_PR_Description_Draft_S2]] as the body to publish; the S1 and S2 files stay unchanged.

**Not published.** No push and no PR were authorized in S1 to S3. Publication needs a separate Owner authorization and the agent publishing identity (DEVELOPMENT_WORKFLOW §5.6).

Suggested title: `feat(service): P30-U03 disposable application principal (IMP-APP-01) — Draft`

---

## Summary

The U03 application principal of DPT-PLAN-011 (merged planning PR #39). It is implemented and tested against the **disposable** PostgreSQL 16.16 and a **synthetic** OIDC issuer only. No live database, live Keycloak, real data or live rotation was used.

This is a Draft. Acceptance requires:

- a non-author review ([[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]]);
- the Owner's dispositions on the separate docs-only Amendment A1 (branch `plan/p30-u03-amendment-a1`);
- the T46 review.

## Scope

As in the S2 draft:

- **Service.** The U03 surface of `service/`: session status, session end, sign-in start and callback. No data route.
- **`principal/`.** Authority, primitive, admission, activation, broker, H1 back channel, OIDC, proof, start-up guards, audit.
- **Database.** Migration 009 and disposable provisioning templates.
- **Tests.** The test suites, the T29 probe and the T39 driver.

S3 added:

- **Frozen error envelope.** Every failure body is now exactly `Post30SafeError.v1` of POST30-READ-1: `{schema: "post30.error.v1", code, message, request_ref}`, the frozen status mapping and a fresh 22-character `request_ref`. The S2 body did not conform; the implementation was corrected and the envelope was not changed.
- **AT-08.** Every callback failure is the same 401 `authentication_required` with no `Set-Cookie`, whatever the internal cause.
- **Success bodies.** Exact closed bodies under PROVISIONAL names (A1-3).
- **Closed tests.** T08 (g) and T36 (integrated, at every R1 to R8 boundary), T45 cases f to i, and T47 one-to-one (61 rows, checked by test).
- **Experimental module.** `test_db_wr7_amendment.py` validates Amendment A1 and is kept apart from the accepted-contract tests.

## Owner decisions needed (Amendment A1, proposed, separate branch)

1. **A1-1 E-SUB-1.** psycopg's import-time `ldconfig -p`. No supported configuration avoids it. Accepting it lets B-2 be marked satisfied.
2. **A1-2 W-R7 (A1).** The accepted R7 rule is incomplete on PostgreSQL 16.16: an authenticated backend can stay hidden past t_N + `authentication_timeout`. A1 adds a fail-closed startup-set drain and a new row R-s. W is fixed at C-PROV. No live rotation may rely on the r7 rule.
3. **A1-3.** The success-schema names.
4. **T46** candidate review. C-PUBLIC-H stays BLOCKED until then.

## Tests (code checkpoint `13716b948ed267b36648f5acc31b799ca396ec29`)

| Check | Result |
|---|---|
| Disposable PostgreSQL 16.16 full suite | **236 run, 235 passed, 1 skipped, 0 failed (exit 0)**, 824.6 s |
| Experimental A1 validation | 8/8 OK |
| Mutation controls (S3) | 6/6 killed |
| T29 runtime-image probe | PASS, 12 checks, 0 failures (output byte-identical to the S2 record) |
| T39 running-container custody | PASS; statuses 200, 401, 401, 400, 303, 405, 405, 400, 404; stdout, stderr and the persisted json log hold only DG-1 lines; log policy json-file / 1m / 2; 0 resources left |

Earlier failing runs are preserved in the S3 report §4 and §7, with their causes:

- the falsified first amendment design;
- a harness defect;
- two test-isolation defects.

## Gates (unchanged)

C-PUBLIC-H BLOCKED; C-REVAL, D-KC-C, D-TLS, C-PROV; U05 gates; U06 NOT DEMONSTRATED; UP-G1 BLOCKED; LR-08-B pending; all U01 gates; G-IND NOT SATISFIED; Q-F PENDING; U01 BatchA unauthorized; U01 acceptance 0/169.

## Records

[[IMP-APP-01_P30_U03_Disposable_Principal]], [[2026-12-04_IMP-APP-01_S1_Report]], [[2026-12-05_IMP-APP-01_S2_Report]], [[2026-12-06_IMP-APP-01_S3_Report]], [[2026-12-06_IMP-APP-01_S3_Summary]], [[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]], [[2026-12-06_IMP-APP-01_D1_Authlib_Dependency_Patch_Record]], [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]].

🤖 Generated with [Claude Code](https://claude.com/claude-code)
