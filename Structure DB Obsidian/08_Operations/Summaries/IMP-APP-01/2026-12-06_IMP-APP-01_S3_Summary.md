---
id: IMP-APP-01-S3-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
updated: 2026-12-06
tags: [doomparfum, implementation, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S3 summary

PUBLIC_SAFE. Full report: [[2026-12-06_IMP-APP-01_S3_Report]]. Task: [[IMP-APP-01_P30_U03_Disposable_Principal]]. Review handoff: [[2026-12-06_IMP-APP-01_S3_Consolidated_Review_Handoff]].

- **Baseline.** S2 checkpoint `934b821` verified; S3 opened with `23251d3`, which lists the exact intended files. **LOCAL_ONLY**: no push, no PR.
- **Error envelope.** The S2 failure body did not conform to the frozen `Post30SafeError.v1`. The implementation now emits it exactly, and the envelope itself is unchanged:
  - the fields `schema`, `code`, `message`, `request_ref`;
  - eight codes with their fixed messages and the frozen status mapping;
  - a fresh 22-character `request_ref`;
  - at most 512 B.

  Closed-schema tests and negative controls cover it.
- **AT-08.** A compatible clarification: the same 401 `authentication_required` body and no `Set-Cookie` for five distinct internal causes. Not amended. The localized views belong to U07.
- **Success bodies.** Exact closed bodies under PROVISIONAL names, proposed in Amendment A1 (A1-3).
- **D1.** Additive compatible-patch record; the Sigstore signature was not cryptographically verified. The lock check passes in both images.
- **D2.** No supported psycopg configuration avoids the import-time `ldconfig -p`, so the exception E-SUB-1 is needed (A1-1). B-2 stays conditional until the Owner decides.
- **D3.** On the PostgreSQL 16.16 source, the normal path is bounded by the authentication alarm. Two gaps remain:
  - (a) a reduction of `authentication_timeout` while an authentication is in flight;
  - (b) a database-lock wait followed by a full `post_auth_delay`.

  Both let an old-generation backend survive the accepted R7. The S2 bound is withdrawn. A1-2 adds the startup-set drain with fail-closed quarantine. Experimental validation passed 8/8. No live procedure was run.
- **D4.** Retained. **D5.** T46 candidate bound; review packet written. **T46 NOT passed; C-PUBLIC-H BLOCKED.**
- **Closed tests.**
  - T08 (g) and T36: integrated, at every boundary.
  - T45: cases f to i.
  - T47: one-to-one, 61 rows, checked by test.
- **H1.** Rechecked H1-1 to H1-7. Acceptance is strict at D. The 250 ms figure bounds containment only, and the S1 5.269 ms is a measured thread return.
- **Tests.**

  | Run | Result |
  |---|---|
  | Final full suite | **236 run, 235 passed, 1 skipped, 0 failed (exit 0)**, 824.6 s |
  | T29 | PASS, 12 checks, 0 failures (output byte-identical to the S2 record) |
  | T39 | PASS; statuses 200, 401, 401, 400, 303, 405, 405, 400, 404; stdout, stderr and the persisted json log hold only DG-1 lines; log policy json-file / 1m / 2; 0 resources left |
  | Mutations | 6/6 killed |

  Failing runs were preserved:
  - the falsified first amendment design;
  - a harness defect;
  - two test-isolation defects in the integrated module.
- **Amendment A1.** Local commit `080706f` on `plan/p30-u03-amendment-a1`, docs only, PROPOSED. Not pushed.
- **Checkpoint.** Code `13716b948ed267b36648f5acc31b799ca396ec29`, then the S3 records commit. Not pushed.
- **Next.**
  1. A non-author review (the author cannot accept its own work).
  2. The Owner's A1 dispositions and the T46 review.
  3. A publication authorization.

U03 is **not** accepted. No receipt. All protected gates unchanged.
