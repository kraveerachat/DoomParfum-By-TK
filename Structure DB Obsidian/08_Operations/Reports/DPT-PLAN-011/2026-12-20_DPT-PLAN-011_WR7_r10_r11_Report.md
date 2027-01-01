---
id: DPT-PLAN-011-WR7-R10-R11-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, w-r7, rotation, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment W-R7 r10 and r11 (S10)

PUBLIC_SAFE. Review outputs and run outputs are held in the Owner's private evidence store and are cited here by SHA-256 only. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S10 Integrated Continuation", §5 (W-R7). Classification C: a continuation on branch `plan/p30-u03-wr7-standalone`, with no new task or PR.
- **Boundaries kept:**
  - documentation and isolated disposable validation only;
  - `IMPLEMENTATION_OF_WR7_NOT_AUTHORIZED` holds: no backend code implements W-R7 semantics;
  - A1-core and IDX-1 are untouched;
  - the incorporated copies §4.1, §6.3 and §8.1 are byte-identical (verified at r11);
  - accepted Owner decisions OD-W7-1 (a) and OD-W7-2 (i) are unchanged;
  - earlier revisions are not rewritten, and C-PROV is unchanged;
  - no selection among OD-W7-3 to OD-W7-7 was made.

## 2. Reviews (author-commissioned non-author model; NOT independent closure)

**Reviewer.** Fresh OpenAI Codex sessions (Codex CLI 0.144.6), read-only and ephemeral, working from mechanically generated bundles. No qualified independent reviewer was available.

| Round | Reviewed | Verdict | Closure of earlier findings | New findings | Output SHA-256 |
|---|---|---|---|---|---|
| 1 | r9 at records head `5bc80eb` | REJECT | — | R9-N1, R9-N2 (BLOCKER); R9-N3, R9-N4 (HIGH); R9-N5, R9-N6 (MEDIUM) | `fc72808ed496e340674487598a5de263c013696084e8ce10c4ada2ad7a6e50df` |
| 2 | r10 at `553ae97` | REJECT | R9-N3, R9-N5 and R9-N6 closed; R9-N1, R9-N2 and R9-N4 partially closed | R2-01, R2-02, R2-03 (HIGH); R2-04 (LOW) | `c1a09e1ac51803ff743bc813c54fe29fb80c4dbd301b0283573880a82b9d2414` |

r11 was not reviewed in S10 (one round per successor; no review loop).

## 3. r10 (`553ae97f5d7bc2d80b6c46a188a4a653d66bcf5b`)

- **R9-N1:** walsender exclusion through E-attr and C-6b.
- **R9-N2:** worker profile E-wprof and C-13. The author also found that `max_parallel_workers` is user-settable in PostgreSQL 16.16 (run `wr7-exp5`), so the profile is `max_worker_processes` = 0 and `max_logical_replication_workers` = 0.
- **R9-N3:** IL-27 to IL-41 defined, with NC-W7-17b, NC-W7-22 and NC-W7-23.
- **R9-N4:** the precedence scope extended over the stale proofs.
- **R9-N5:** E-walcfg and C-11 over [E-lsn, T).
- **R9-N6:** the §15.1 Owner decision matrix.
- **Document:** Git LF SHA-256 `4a4d36c3fb2b4dcdaf8d1dc39fa4024a4b0a1d2a0bdb06fba61e9c07ebb8fc63`, 140,561 bytes.

## 4. r11 (`bb899733a7d592436a5aee62a01d88e198f4e226`)

| Round-2 finding | Correction |
|---|---|
| R2-01: NC-W7-22 vacuous (GT-4 still refuses IL-35 kept) | New isolating fixture IL-35 (c): the LOGIN already has `REPLICATION` when E is recorded, so only C-6b's predicate can refuse. NC-W7-22 is re-targeted to it. IL-35 (a) and (b) are recorded as overlap. NC-W7-23 is restated on the server-profile variant of IL-36 |
| R2-02: P16 premises contradict each other | P16 rewritten as three change kinds, each with its own detector: logical tuple writes (W-3), relation-file replacements (W-2 closure, W-3b) and relation-map changes (W-3b). Each counts only within W-3c's covered range. E-f is evidence for kind (1) only |
| R2-03: C-13 and the new tests not propagated | "The compare-and-set checks" are defined once in §6.6 and named in full in §6.14, §7, §8.3, §10.4 and §12. The U03-T45 operative text lists IL-1 to IL-41 and NC-W7-1 to NC-W7-23 with NC-W7-17b. U03-T47 binds the R-s row to IL-1 to IL-41 by item |
| R2-04: `wr7-exp5` missing from the inventory | Added to §1 and to a new §10.5 with its scope, limits and run-record SHA-256 `b3f141de2d052b35e5efb36d7e01cf46b5759d71cb683ce0e818977a59fce407` |

**Document:** Git LF SHA-256 `a093e8f8ae508c3fe57f9df88166426d4ad0d43dd192ac67ba466823c244d1b3`, 148,224 bytes.

## 5. Evidence

`wr7-exp5` (author-run; pinned PostgreSQL 16.16 image, `--network none`, synthetic superuser, 0 containers left):
- Parallel-worker settings have context `user`.
- On a server started with `max_worker_processes` = 0, a forced-parallel query launched 0 workers.
- The control server launched 1.
- It is not a source-level proof (REL_16_16 `bgworker.c` / `parallel.c` stay open).

## 6. Checks

| Check | Result |
|---|---|
| `database/validate_docs.py` | 35 errors, all pre-existing on this branch; 0 secret candidates |
| `git diff --check` | clean |
| Incorporated copies §4.1, §6.3, §8.1 | byte-identical to r10 |
| Privacy scan of the diff | no private path, account name or email |

## 7. Gate status and Owner decisions

- W-R7 / A1-2: **BLOCKED**. PB-1, PB-2 and PB-3 remain **unsatisfied**, supported by evidence only as unsatisfied. W-R7 is PROPOSED r11.
- U03-T45 and the amended U03-T47: AMENDMENT-DEPENDENT.
- The §15.1 Owner matrix covers OD-W7-3 to OD-W7-7, with the worker-profile and walsender row. No selection is made here.
- Independent review of r11: pending.

## 8. Git

Branch `plan/p30-u03-wr7-standalone`: r10 `553ae97f5d7bc2d80b6c46a188a4a653d66bcf5b`, r11 `bb899733a7d592436a5aee62a01d88e198f4e226`, then the records commit. `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`. The publication request is the S10 publication authorization packet on the IMP-APP-01 branch (`2026-12-20_S10_Publication_Authorization_Packet`).

Summary: [[2026-12-20_DPT-PLAN-011_WR7_r10_r11_Summary]].
