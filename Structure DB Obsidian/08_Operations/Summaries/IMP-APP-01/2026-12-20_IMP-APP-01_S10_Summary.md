---
id: IMP-APP-01-S10-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, implementation, p30-u03, b-2, t46, t39, summary]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Summary: IMP-APP-01 S10 (integrated continuation)

- **Review:** two rounds by fresh OpenAI Codex sessions (read-only, bundle-based). They are author-commissioned and non-author: **NOT independent closure**. No qualified independent reviewer was available, so that blocker is retained.
  - Round 1 on S9: IMP, B-2, T46, W-R7 and M6-PX REJECT; PR #42 ACCEPT.
  - Round 2 on the S10 successors: all REJECT.
- **Original review:** preserved byte-for-byte (51,166 bytes, `7a59248d…d7fb`), verified at the start and at the end.
- **Backend (round 1 → `2411024`, `6bf55a6`; round 2 → `2aba025`):**
  - no operation object exists before the `now < D` check (factory start);
  - abandoned tasks are tracked and drained;
  - T39 provenance is bound to `git ls-tree` of the recorded commit and to containers started by image id.
  - `service/principal/broker.py` is the only runtime file changed.
- **B-2:**
  - exact code-site pins (114);
  - service sources scanned by the caller gates;
  - 47 attribute imports pinned;
  - image identity bound to index, manifest, config and ordered layers;
  - a fail-closed check runner bound to the commit tree (s10b AGGREGATE PASS; the s10vpy negative control fails).
- **T46:** a full-row oracle reproduced from the serialized artifact with omission controls; signature-exact privilege targets; runner DDL bound to `database/local.py`. **NOT PASSED, not accepted**; disposition packet for the Owner.
- **Dependencies:** matrix for CPython 3.14.11, Authlib 1.9.12, the PostgreSQL test image and the Keycloak ≥ 26.8.3 minimum. No pin changed. The variants show B-2 failing closed on stdlib line shifts; the combined variant runs 440 tests with only those B-2 failures.
- **Final regression (`s10b`, from `2aba025`):** 452 tests OK, skipped = 4; T39 phase 1 and phase 2 PASS with commit-bound provenance; fail-closed image checks pass; mutation 8/8; parity 16/16 and 87/87.
- **Gates:**
  - U03 acceptance **BLOCKED**;
  - B-2 and B-3 not promoted;
  - T46 NOT PASSED; C-PUBLIC-H BLOCKED; C-PROV unchanged;
  - raw M6 CONTRACT-OPEN; W-R7 BLOCKED;
  - U05–U07 not authorized;
  - migrations 001–008 unchanged.
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`. Consolidated request: [[2026-12-20_S10_Publication_Authorization_Packet]].
- **Report:** [[2026-12-20_IMP-APP-01_S10_Report]].
