---
id: DPT-PLAN-011-WR7-R10-R11-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, w-r7, summary]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Summary: DPT-PLAN-011 amendment W-R7 r10 and r11 (S10)

- **What happened:**
  - Two author-commissioned non-author model review rounds, each REJECT. They are not independent closure.
  - r10 corrected R9-N1..N6:
    - walsender exclusion (C-6b);
    - worker profile (C-13, with `max_worker_processes` = 0, because the parallel settings are user-settable);
    - IL-27..41;
    - precedence scope;
    - WAL fields;
    - the Owner matrix.
  - r11 corrected round 2:
    - P16 rewritten as three change kinds with their detectors;
    - NC-W7-22 given an isolating fixture, IL-35 (c);
    - the compare-and-set checks named in full in every acceptance mapping (T45/T47 included);
    - `wr7-exp5` added to the inventory with its hash.
- **Commits:** r10 `553ae97`, r11 `bb89973`. The r11 document's Git LF SHA-256 is `a093e8f8…d1b3`.
- **Unchanged:** §4.1, §6.3 and §8.1 (byte-identical), A1-core, IDX-1, OD-W7-1 (a) and OD-W7-2 (i), and C-PROV. No implementation.
- **Gates:** W-R7 BLOCKED; PB-1, PB-2 and PB-3 unsatisfied; independent review pending; OD-W7-3 to OD-W7-7 open (§15.1).
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.
- **Report:** [[2026-12-20_DPT-PLAN-011_WR7_r10_r11_Report]].
