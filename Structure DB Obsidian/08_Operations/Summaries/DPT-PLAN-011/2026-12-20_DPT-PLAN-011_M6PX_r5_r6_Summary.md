---
id: DPT-PLAN-011-M6PX-R5-R6-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, m6, summary]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Summary: DPT-PLAN-011 amendment M6-PX r5 and r6 (S10)

- **What happened:**
  - Two author-commissioned non-author model review rounds, each REJECT. They are not independent closure.
  - r5 corrected the round-1 findings: exact M2 edges, a fail-closed runner, a bounded condition-2 grammar and a system-access fixture.
  - r6 corrected the round-2 findings:
    - F1 must consume the whole `EXECUTE` expression;
    - the four `%s` sites are pinned by hashes and closed value domains, and r5's false "measurement covers `%s`" claim is withdrawn;
    - fixtures compare exact diagnostic sets;
    - system access is compared with the fixture, not with the run's own probe.
- **Commits:** r5 `8f41dd2`, r6 `25fe844`. The r6 document's Git LF SHA-256 is `2b16993d…d857`.
- **Evidence (author-run, non-effective):**
  - `m6px-r6` passed every assertion;
  - `m6px-r6-grammar`: 27/27 exact fixtures and pins verified;
  - 20 negative controls fail as specified, after NC-M6PX-2 was re-targeted.
- **Unchanged:** the relaxation, S005 = 24, S006 = 30, the 196 trigger dependents and migrations 001–008.
- **Gates:** raw M6 CONTRACT-OPEN; T46 and C-PUBLIC-H BLOCKED; independent review pending.
- **Owner packet:** OD-M6PX-1 (independent review at `25fe844`), OD-M6PX-2 (merge), OD-M6PX-3 (publication).
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.
- **Report:** [[2026-12-20_DPT-PLAN-011_M6PX_r5_r6_Report]].
