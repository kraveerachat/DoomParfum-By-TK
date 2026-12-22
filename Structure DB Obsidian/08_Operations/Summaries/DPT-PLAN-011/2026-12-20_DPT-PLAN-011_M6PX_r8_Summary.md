---
id: DPT-PLAN-011-M6PX-R8-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, m6-px, summary]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Summary: DPT-PLAN-011 amendment M6-PX r8 (S12)

- **r8 (`3eb3f46`)** addresses the S11 consolidated independent delta review of r7 (ACCEPT-WITH-CHANGES):
  - S11-M6-01: `U&` decoding, SQL-executing builtins in F1 literals, identifier-constructed calls;
  - S11-M6-02: the literal 009 predicate, NC-M6PX-8b, 8c and 11b, and an exact 26-control inventory.
- **Evidence (author-run, disposable PG, `--network none`):**
  - grammar 58 of 58;
  - measurement `PASS (M6-PX)`;
  - negative controls 26 of 26;
  - RED against r7 for both findings (16 of 16 missed; 0 of 4 controls counted).
- **Unchanged:** the relaxation and migrations 001–008. Raw M6 CONTRACT-OPEN; T46 and C-PUBLIC-H BLOCKED.
- **Next:** an independent successor review of r8; the PUB-S12 decision.
- **Git:** local only; Draft PR #45 not updated; `AGENT_CREDENTIAL_REQUIRED`.
- **Report:** [[2026-12-20_DPT-PLAN-011_M6PX_r8_Report]].
