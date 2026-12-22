---
id: DPT-PLAN-011-M6PX-R9-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, planning-amendment, p30-u03, m6-px, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment M6-PX r9 (S13)

PUBLIC_SAFE. Private evidence is cited by SHA-256 only. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S13 Root-Cause Remediation and Acceptance Closure", §7 (Workstream D).
- **Classification:** C. A continuation on `plan/p30-u03-m6-prefix-exception` and Draft PR #45, with no new PR.
- **Boundaries:**
  - planning and measurement only;
  - migrations 001–008 and the receipts are not changed, and 009 gets no new semantics;
  - every database run uses disposable PostgreSQL 16.16 (pinned digest) with `--network none`;
  - raw M6 stays CONTRACT-OPEN; nothing is promoted.

## 2. Review addressed

The S12 consolidated independent runtime verification and delta review of r8 at `3eb3f46` (records `69a610e`). It was Owner-commissioned and independent of the author, and is held privately: 49,895 bytes, SHA-256 `8d58ec55…c55c7`. Verdict on M6-PX r8: **ACCEPT-WITH-CHANGES**; #45 stays Draft.
- **S11-M6-02:** RESOLVED. The reviewer's own run gave 26 of 26 measured controls, result `29b1bd…4226`. Not reopened.
- **S11-M6-01:** PARTIAL. The 16 r8 negatives are corrected; two bypasses remain, recorded as S12-M6-01.
- **S12-M6-01 (HIGH):**
  - (1) the `UESCAPE` look-ahead ended a comment at the first `*/`, unlike the nesting main lexer, so a nested comment before `UESCAPE` hid a custom escape character;
  - (2) the padded `%I` marker lost identifier adjacency, so `format('SELECT %I_xml(…)', 'query_to', …)` gave no finding.

## 3. r9 (`c8203ede210292036285ac433e29e1ecb2dfc6db`)

The dispositions are in §15 of the amendment.
- **§2.5 Comments:** block comments nest. One depth-aware scanner is shared by the main lexer and the `UESCAPE` look-ahead. An unterminated nested comment fails `cond2:lex`.
- **§2.5 F1:** the `%I` marker is unpadded. Any identifier or quoted identifier that contains it (prefix, suffix, infix or qualified) and is followed by `(` after comments fails `cond2:identifier-constructed call in dynamic form`. The grammar refuses the constructed name instead of reconstructing it. A marked identifier that is not called (`dpt.%I_v`) is not reported.
- **AC-M6PX-3:** two r9 bullets. **NC-M6PX-17f:** fixtures (ba) to (bo), 12 negative and 3 clean, which makes 73 scanner fixtures.
- **§15.1:** a readiness assessment (below). §6 and §15 record PUB-S12 and OD-M6PX-3 (r9 continues on #45).
- **Not changed:** the relaxation, AC-M6PX-1, 2 and 4 to 12, the measured controls, the measurement runners and the fixture note.
- **Revision table:** the r7 and r8 rows now carry their commits, `029fad1` and `3eb3f46`; both said "this revision".
- **Amendment:** 591 lines, 108,755 bytes, Git LF SHA-256 `2923c54cedf61b099407cba13c34c9751fac689cf87eb7cbd38dad65a3eac655`, blob `9cad72ed986a327661032d6d662c40143a86fda8`.

## 4. Evidence (author-run, non-effective, fresh in S13)

| Run | Result | Output SHA-256 |
|---|---|---|
| `m6px-r9-grammar` (migrations at `ed35f19`) | 73 of 73 fixtures with exact diagnostic sets (58 r8 kept, 15 added); the pin-mutation control holds; for 001–009 the per-file findings, classes, counts, dynamic sites and `%s` pins equal r8 | `b7cd2c02742712902788f9a09b535db5ca8fe54fc4cc7b9f5e6b6e65b32b8541` |
| RED for S12-M6-01: the unchanged r8 classifier on the 15 new fixtures | 10 wrong: (ba) to (bd), (bf), (bg), (bi), (bj) and (bl) give no diagnostic, and (be) gives `GRANT naming dpt_guard` instead of `lex`. Already caught: (bh) and (bk). The clean (bm) to (bo) pass | `6524bfc8be807219d7b3ca932494b1e2f9aff3edf785cec69ee80c04457ebb91` |
| `m6px-r9-measure` (the unchanged r8 runner) | `PASS (M6-PX)`; 0 failures; 0 custody failures; no container left. Equal to `m6px-r8` in every field except the disposable server's `system_identifier` | `d21babdc184151b0ff7b109de02aea6a6b1edfaea9b21898dcc052244c82782f` |
| `m6px-r9-nc` (the unchanged r8 runner; 26 measured controls) | 26 of 26 count (rc 0) | `29b1bd024199dc0a4862af1538fa09970dd45480ab50b996917a12d8b8824226`, byte-equal to S12 |

Launchers (private, by SHA-256):
- classifier r9 `1fd0c273d8e5afe245e1152e995b035f06786f63aa9c77e938127d81596acb9e`;
- RED `f645974f3db54d49068cfbac8a2516f38b906a18f579785625d1a02b4f97be7c`;
- measurement `b77446b5…aebed6be` and NC runner `a324d08e…badca1fb`, both byte-identical to S12.

**Procedural note:**
- The first measurement attempt refused to write into an existing output directory. That directory was renamed and kept, and the run was repeated into a new directory.
- The runs left 27 anonymous volumes from their disposable containers: one measurement plus 26 controls, all created inside the run window. They were removed by exact identity after verification, leaving the pre-run count of dangling volumes. No global prune; nothing else was removed.

**Limitation (carried):** the M5 diagnostics print relation names as search-path-dependent `regclass` text.

## 5. Readiness assessment

| Item | State |
|---|---|
| Condition-2 grammar | both S12-M6-01 bypasses corrected (author claim); needs an independent review of r9 at its exact SHA (OD-M6PX-1) |
| Measurement and measured controls | unchanged since r8; S11-M6-02 independently RESOLVED; the S13 re-runs reproduce r8 |
| Migrations and receipts | unchanged |
| Effectivity | not effective. Order: independent review of r9 → Owner's ordinary planning merge (OD-M6PX-2 (a)) → the test-only classifier and the T11/T46 effective rule on the IMP-APP-01 branch, with condition 5 in the same run |
| Raw M6 | **CONTRACT-OPEN** |

## 6. Checks

- Validator: 35 errors (branch baseline).
- `git diff --check`: clean.
- Privacy and secret scan: clean.
- Table parity: unchanged from r8. The revision table's multi-line cells were already present.

## 7. Gate status

- Raw M6 **CONTRACT-OPEN**; the M6-PX exception is proposed, not effective.
- T46 and C-PUBLIC-H **BLOCKED**; C-PROV open.
- r9 has **not** been independently reviewed.

## 8. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-m6-prefix-exception` |
| r9 | `c8203ede210292036285ac433e29e1ecb2dfc6db` (on the PUB-S12 records commit `23f05dc`) |
| Records | follow this report |
| PR | Draft #45 (published head `69a610e`). `23f05dc`, r9 and these records are `LOCAL_ONLY` / `NOT_PUSHED`; publication needs PUB-S13 |
