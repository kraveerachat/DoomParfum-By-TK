---
id: DPT-PLAN-011-WR7-R13-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, w-r7, rotation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment W-R7 r13 (S12)

PUBLIC_SAFE. The review original and the experiment output are held in the Owner's private evidence store and are cited by SHA-256 only. Nothing was pushed, opened or merged in this session. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S12 Targeted Remediation and Acceptance Readiness", §6 (Workstream C). Classification A: a continuation on branch `plan/p30-u03-wr7-standalone` and Draft PR #44. No new task and no new PR.
- **Boundaries kept:**
  - design revision only, with no runtime implementation, no C-PROV and no operator procedure;
  - the copied blocks §4.1, §6.3 and §8.1 stay byte-identical;
  - A1-core, IDX-1, the revision history and the Owner directions OD-W7-1 to OD-W7-7 are untouched;
  - PB-1, PB-2 and PB-3 keep their actual state: unsatisfied.

## 2. Review addressed

The Owner commissioned the S11 consolidated independent delta review of r12 at `30271bcb9d31d9882a394177d3ebbcd7a77f269d` (records `be05a9834817cfed710c58a597d5bec562571722`). Its original is held privately: 51,949 bytes, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2`. Verdict on W-R7 r12: **REJECT**. Its findings:
- S11-W7-01 (HIGH): WAL coverage. Block-level inspection omits records without block references, so "both scans reach T" can fail a complete, clean range indefinitely;
- S11-W7-02 (HIGH): the negative controls were not isolated under G-ADM;
- S11-W7-03 (HIGH): the T47 semantic crosswalk. R-r kept conflicting inherited stimuli, and R-s omitted cases;
- S11-W7-04 (LOW, erratum): §10.4 mis-stated the REL_16_16 hashed-copy status.

## 3. r13 (`e2560089fe7f44a99d101a14e7c9aaf029f5eedf`)

The corrections are in the new normative §6.17, which takes precedence over §6.13 to §6.16:
- **(a) S11-W7-01.** Coverage of [E-lsn, T) comes from W-3b's complete record stream: the files condition of W-3c, a contiguous `prev_lsn` chain, the stream reaching T, and W-3's block projection reconciled by record identity with the stream's records that carry block references. A qualified structured decoder is the equivalent route. A page-boundary end quarantines until such a decoder is qualified. New: IL-47 to IL-49, NC-W7-27 and NC-W7-28.
- **(b) S11-W7-02.** Every WAL-witness control is specified twice:
  - a controlled detector fixture whose foreign write preserves E-mem and every GT-4 field, with an aborted variant;
  - a full-flow control that names every refusing check, or injects a documented bypass.

  IL-42, NC-W7-16, NC-W7-20 and NC-W7-24 are restated. NC-W7-25 gets an explicit five-step order. IL-31 (c) specifies the GT-4a ownership transfer in both orders (c1, c2), and NC-W7-26 is extended.
- **(c) S11-W7-03.** §12 replaces R-r's stimulus and result as a whole. R-s items (5), (6), (8) and (9) are expanded with the r12 and r13 cases. New §12.1 crosswalks all 62 T47 rows:
  - 15 I-PUB, 20 I-AUTH and 8 I-ADM rows are unchanged;
  - of the 18 I-ROT rows, 10 are unchanged, 5 have a referenced step redefined (R-a, R-d, R-e, R-h, R-k), 2 are amended (R-l, R-o) and R-r is replaced;
  - R-s is the added 62nd row.

  The crosswalk is mechanical. The semantic verification of the 62 rows stays with the independent review, and rows that depend on PB-1, PB-2 or PB-3 stay blocked.
- **(d) S11-W7-04.** §10.4 is corrected in place: all 16 REL_16_16 copies are in §1 and match their hashes (re-verified). The author re-read the cited lines, and each is as §6.16 (b) cites it: `postinit.c` 862, 915, 916, 1237; `backend_status.c` 345, 421–423; `pgstatfuncs.c` 343–344. The resource-manager WAL, worker-registration and broader P9 qualification stay open.
- **(e) Records of revision.** §13.2 now carries both missing rows (r11 → r12 and r12 → r13); §16 adds the r13 row; §16.8 gives the dispositions.
- Document: 1,098 lines, 202,623 bytes, Git LF SHA-256 `733019400defb934eca66e1cd2abc0b53bb6870f02623d2f099e945b77536d05`.

## 4. Disposable experiment `wr7-exp6` (§10.6)

A measurement of PostgreSQL 16.16 `pg_walinspect` behaviour, not a test of W-R7. Pinned image `postgres:16.16-trixie@sha256:ce811508…`, `--network none`, synthetic roles only, container removed. Author-run.

| Case | Stimulus | Result |
|---|---|---|
| A | membership `GRANT`, synchronous commit | the block-free `Transaction COMMIT` ends the range at T, and the block scan stops before T, so r12's predicate fails a clean range; the r13 predicate holds (contiguous stream to T; projection equals the 5 block records) |
| B | block scan truncated before the last block record | r13 refuses: projection 4 of 5, missing record named |
| C | record scan ending before the COMMIT | r13 refuses: the stream does not reach T |
| D | membership `REVOKE` with `synchronous_commit = off` | after the flush wait, found on `pg_auth_members`; r13 holds |
| E | aborted membership `GRANT` | the inserted entries are in WAL on `pg_auth_members` and its indexes, followed by a block-free `ABORT`; r13 holds |

All 7 checks hold; 0 containers left. Run record SHA-256 `1389cff29a0d2a8d056e4020176d2d62ab4f4bdac19d50fc94571bb50fbabdd5`, launcher `24e96ed5…d18e`. **Limits:** one transaction shape per case, with no checkpoint, full-page image, page-boundary end, segment switch, concurrent writer or timeline change.

## 5. Verifiable now and blocked

| Item | Status |
|---|---|
| §6.17 (a) predicate on one transaction shape per case | measured (`wr7-exp6`) |
| REL_16_16 hashes and the cited lines | re-verified (author) |
| 62-row T47 crosswalk | mechanical, complete; semantic verification with the independent review |
| IL-31 (c), IL-47 to IL-49, NC-W7-27, NC-W7-28 and the restated controls | specified, not run. They need the amended T45 harness, after the planning merge |
| PB-1, PB-2, PB-3 (C-PROV operational qualification) | **unsatisfied**; separately authorized work |
| T45 and the W-R7-bound T47 rows | AMENDMENT-DEPENDENT |

## 6. Checks

- §4.1, §6.3 and §8.1 are byte-identical to r12 (section hashes before and after).
- `database/validate_docs.py`: 35 errors, against a branch baseline of 35 (the inherited diagnostics).
- `git diff --check`: clean.
- Privacy and secret scan of the added lines: no private paths, no account details, no credential patterns.

## 7. Gate status

W-R7 / A1-2 stays **BLOCKED**. PB-1, PB-2 and PB-3 are **unsatisfied**. U03-T45 and the amended U03-T47 are AMENDMENT-DEPENDENT. r13 has **not** been reviewed, and an exact-SHA independent re-review is required. No independent closure is claimed.

## 8. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-wr7-standalone` |
| r13 commit | `e2560089fe7f44a99d101a14e7c9aaf029f5eedf` (on the PUB-S11 records head `9d0749f`) |
| Records commit | follows this report |
| PR | Draft #44 (published head `be05a98`). r13 is `LOCAL_ONLY` / `NOT_PUSHED`, and pushing it needs a fresh bounded authorization (PUB-S12 packet) |
