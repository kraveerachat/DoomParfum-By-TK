---
id: DPT-PLAN-011-WR7-R14-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, planning-amendment, p30-u03, w-r7, rotation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment W-R7 r14 (S13)

PUBLIC_SAFE. The review original and the experiment output are held in the Owner's private evidence store and are cited by SHA-256 only. Nothing was pushed, opened or merged in this session. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S13 Root-Cause Remediation and Acceptance Closure", §6 (Workstream C). Classification A: a continuation on branch `plan/p30-u03-wr7-standalone` and Draft PR #44. No new task and no new PR.
- **Boundaries kept:**
  - design revision only: no runtime implementation, no C-PROV and no operator procedure;
  - the copied blocks §4.1, §6.3 and §8.1 stay byte-identical;
  - A1-core, IDX-1, the revision history, C-PROV's status, the accepted OD-W7-1 and OD-W7-2 selections, and the Owner directions OD-W7-3 to OD-W7-7 are untouched;
  - PB-1, PB-2 and PB-3 keep their actual state: unsatisfied;
  - no isolated precedence clause: the corrections are made in place.

## 2. Review addressed

The S12 consolidated independent runtime verification and delta review covered r13 at `e2560089fe7f44a99d101a14e7c9aaf029f5eedf` (records `b7aa2a9`). The original is held privately: 49,895 bytes, SHA-256 `8d58ec55280d8cf564c18944ba7f1a07a509ee8240deccc0108b6c11209d55c7`. Its evidence manifest has 185 entries and was re-verified in S13. Verdict on W-R7 r13: **REJECT**. Findings:
- **S12-W7-01 (HIGH):** per-reference completeness. §6.17 (a) (4) compares distinct record identities and checks only that returned rows are members, so one omitted K reference of a multi-block record passes.
- **S12-W7-02 (HIGH):** authority-guard overlap. The IL-42 / NC-W7-24 bypass list names only G-ADM and C-8, although the C-12 attestation, PR-1a and AE-3 can also refuse; the C-11 / IL-6 isolation entry says "none".
- **S12-W7-03 (HIGH):** conflicting timing semantics. R-r says that no `authentication_timeout` offset is used, which contradicts §6.4 (v) and the copied §6.3 (vi), and it rejects an observation for the anchor it is "timed from".

S11-W7-04 was found **CLOSED**.

## 3. r14 (`2adcda7c76e0ae56c7232d163fd69dce2bb0b20c`)

- **S12-W7-01: §6.17 (a) (4) edited in place.** For every record:
  - the multiset of named references (`block_id`, tablespace, database, relfilenode, fork, block) parsed from `block_ref` equals the multiset of W-3 rows, in both directions;
  - an unparsable `block_ref` fails closed;
  - no W-3 row may belong to a record outside the stream;
  - a qualified decoder counts as equivalent only if it shows every named reference.

  New tests: IL-48 (b), a within-record omission, and IL-48 (c), a foreign K reference. IL-47's clean `COMMIT` tail stays the positive control, and NC-W7-27 runs against r13's rule.
- **S12-W7-02: §6.17 (b) edited in place.**
  - **Guard inventory:** G-ADM, the C-12 attestation, AE-2, AE-3 under B-H or B-S, B-0a, PR-1a, GT-4 and C-7 on E-adm, GT-4 and C-6 on E-mem, C-8 and C-9.
  - **Two kinds of control:** a predicate fixture, and a full-flow control that names its writer and every guard and asserts the exact set of refusing checks. Isolation is claimed only by the choice of writer.
  - **IL-42 / NC-W7-24:** they now use an ordinary role holding `ADMIN OPTION` only on unrelated roles, with a session from before AE-1. Every other guard passes, C-11 alone refuses, and no bypass is used.
  - **IL-6 to IL-8:** each runs as (P) a predicate fixture, (F1) a refusal control (E-adm refuses) and (F2) the PB-1 residual (a second approved-operator session under the bypass {G-ADM (1), C-12 attestation}).
  - **Follow-on edits:** the C-11 row of the isolation table and NC-W7-16 and NC-W7-20 are corrected.
- **S12-W7-03: §12 edited in place.** R-r is replaced phase by phase in the new §12.2:
  - the counted offset t_N + V_N, where V_N is `authentication_timeout` read at t_N;
  - the phase anchor (t_N for the sweep, t_V for the fence) and the deadline;
  - before / equal / after stimuli, the E guard, and option-conditional termination.

  R-e becomes option-conditional (H; N's bounded close with fail-closed refusal), and R-l and R-o keep the offset. The §12 "unchanged in wording" row stops naming R-e and R-o. §12.1 re-reviews the 62 rows: 43 unaffected, 10 unchanged I-ROT, 4 rebound (R-a, R-d, R-h, R-k), 3 amended (R-e, R-l, R-o), R-r replaced and R-s new.
- **Cross-section reconciliation (§6.18).** A topic map gives one governing clause each for WAL coverage and projection, admission authority, recovery ownership, fencing, negative-control isolation, T47 traceability and acceptance ordering, and lists the sentences corrected in place. It is a record, not a precedence rule.
- **Design readiness and operational qualification (§14.1).** They are separated per item, and the acceptance order is fixed: review → Owner routes → C-PROV with PB-2 → operational qualification → independent acceptance → Owner merge.
- **Records of revision:** the header, §1 inputs, §13.2 row r13 → r14, the §16 row, and the §16.9 dispositions.
- **Document:** 1,293 lines, 233,077 bytes, Git LF SHA-256 `43218dee0fd87d6a38e6d97430a44f46a46166ff9eedd43243dc2cd0259f793b`, blob `f8af715b02c11f94897c57401219379243bafa19`.

## 4. Disposable experiment `wr7-exp7` (§10.7)

A measurement of PostgreSQL 16.16 `pg_walinspect` behaviour, not a test of W-R7. Pinned image `postgres:16.16-trixie@sha256:ce811508…`, `--network none`, synthetic roles only, and the container removed together with its anonymous volume. Author-run.

The single interval holds 600 synthetic roles plus a membership grant: 1,820 records and 1,831 block rows, ending in a block-free `COMMIT`.

| Case | Stimulus | Result |
|---|---|---|
| A | clean interval (12 multi-block `Btree` records on K) | every `block_ref` parses; the per-record multisets are equal; r13's and r14's rules both hold |
| B | one K reference of a two-reference `SPLIT_R` record removed from W-3 | r13's rule **holds**, so the defect is reproduced; r14 **refuses** |
| C | a foreign reference added to a multi-block record | r14 refuses |
| D | the last block record truncated | r14 refuses |

All 6 checks hold, with 0 containers left. Run record SHA-256 `f5c56a65427e4e5e741e886367ba43a2669f0504cc01edf4e775678a796085b4`; launcher `f255ad62…753a`.

**Limits:** one multi-block shape (btree splits), no heap multi-block record, no full-page-image annotation, no checkpoint, segment switch or concurrent writer. The rendering the parser relies on was observed, not checked against the REL_16_16 source.

## 5. Verifiable now and blocked

| Item | Status |
|---|---|
| §6.17 (a) (4) per-reference rule on one multi-block shape | measured (`wr7-exp7`) |
| `block_ref` rendering against REL_16_16 `XLogRecGetBlockRefInfo` | open (§10.4) |
| Guard inventory and control kinds | specified; not run (amended T45 harness, after the planning merge) |
| R-r §12.2 oracle; the 62-row crosswalk | specified; semantic verification is with the independent review |
| PB-1, PB-2, PB-3 (C-PROV operational qualification) | **unsatisfied**; separately authorized work |
| T45 and the W-R7-bound T47 rows | AMENDMENT-DEPENDENT |

## 6. Checks

- §4.1, §6.3 and §8.1 are present byte-identically: the r13 line ranges are substrings of r14.
- `database/validate_docs.py`: 35 errors, against a branch baseline of 35 (the inherited diagnostics).
- Table pipe parity: 0 mismatches.
- `git diff --check`: clean.
- Privacy and secret scan of the added lines: no private paths, no account details, no credential patterns.

## 7. Gate status

W-R7 / A1-2 stays **BLOCKED**. PB-1, PB-2 and PB-3 are **unsatisfied**. U03-T45 and the amended U03-T47 are AMENDMENT-DEPENDENT. r14 has **not** been reviewed, and an exact-SHA independent re-review is required. No independent closure is claimed.

## 8. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-wr7-standalone` |
| r14 commit | `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` (on the PUB-S12 records commit `9001c1b`) |
| Records commit | follows this report |
| PR | Draft #44 (published head `b7aa2a9`). `9001c1b`, r14 and these records are `LOCAL_ONLY` / `NOT_PUSHED`; pushing needs a fresh bounded authorization (PUB-S13 packet) |
