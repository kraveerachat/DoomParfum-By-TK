---
id: IMP-APP-01-S13-SUCCESSOR-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-for-owner-commission
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, w-r7, m6-px, b-2, b-3, review-handoff, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Successor-review package: S13 exact-SHA review (IMP-APP-01, W-R7 r14, M6-PX r9)

PUBLIC_SAFE. Written for a reviewer who is **not** the author. It commissions nothing: the Owner chooses and commissions a fresh reviewer. No author-directed review round was run in S13. Each S13 correction is an author claim until an independent reviewer verifies it at the exact SHAs.

## 1. Exact bindings

| Scope | Delta base (reviewed in S12) | Under review | Records | PR (published head) |
|---|---|---|---|---|
| IMP-APP-01 | code `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96` (published `4adbfa48`) | code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` (S13 commits `5224bf0`, `eeaad1e`, `d3301de` on the PUB-S12 records commit `0245209`) | the S13 records commit after `d3301de` (its SHA is in the S13 final report and the PUB-S13 decision) | Draft #43 (`4adbfa48`) |
| W-R7 standalone | r13 `e2560089fe7f44a99d101a14e7c9aaf029f5eedf` (published `b7aa2a99`) | r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` | `248f51749e3b950e440c749e7efca4b63e58e8ed` | Draft #44 (`b7aa2a99`) |
| M6-PX | r8 `3eb3f469441e93c60f9af8a00b61d2007b683187` (published `69a610ee`) | r9 `c8203ede210292036285ac433e29e1ecb2dfc6db` | `7a39324475c6717a132c7fbd9eed23486ee55b32` | Draft #45 (`69a610ee`) |

**Final images (tag `s13a`), built from `d3301de`:**
- runtime: index `sha256:2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883`, platform manifest `sha256:ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e`;
- test: index `sha256:ba293d904eb0535dc0bd79402f09532ba774ac1945f4c90ed57a40d8db415050`, platform manifest `sha256:8fe394aa384b3f58c53fc531daddec04a3be7b397ead98c3b58ed88ae9dc942a`.

The runtime platform manifest differs from s12d's, because `broker.py` changed. Compare a rebuild by parity (every image file equals its Git blob: runtime 16 of 16, test 102 of 102) and by platform manifest and layers, not by the tag-annotated index. The results are in [[2026-12-21_IMP-APP-01_S13_Report]].

If the branches are not published, review from a bundle with the exact SHAs above, verified by `git bundle verify` and `git rev-parse`.

## 2. Reviewer environment (the A1–A4 approach)

The S12 review is the precedent: the readiness package [[2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness]] and its preflight. The S13 deltas are below.
- **A1, Docker.** The S12 reviewer reached the Docker server through the client's supported, scoped approvals, after the default pipe access was denied. Use the same supported mechanism; no host privilege change is needed. Run the preflight first. If Docker Desktop is stopped, the Owner starts it normally.
- **A2, pinned images.** The same two digests as S12: the Python build base `f184ac05…9f76` and PostgreSQL `ce811508…c37a`. Building s13a needs registry access for the 20 hash-locked wheels, unless the exact local s13a image IDs are reused, as the S12 reviewer did with s12d.
- **A3, private evidence.** The author's S13 evidence carries its own private `SHA256SUMS`; its SHA-256 is in the S13 report. The S12 reviewer evidence (185 files, manifest `a77011bb…829d`) was rehashed in S13 with 0 mismatches. The reviewer writes only to a new private review folder.
- **A4, independence.** The S12 review disclosed one limitation: its parent was a continuing reviewer, not a fresh session. For S13 the Owner should commission a **fresh** non-author parent, or state why continuity is acceptable, plus fresh isolated child scopes (backend and B-2; W-R7; M6-PX). The author takes no part in the review.

## 3. What to review

1. **S12-BE-01 (`5224bf0`), the root cause, not only the reported sequence.**
   - **Single owner:** is cleanup ownership taken from the connection lifecycle and not from call-site arguments? `_quarantine(life)` should be idempotent and take no extra information; `_reap` should derive the late connection from `life.connect_task`; a quarantined slot whose reaper ended without proof should be re-armed.
   - **Cancellation:** do `discard()` and the connection drain run as broker-owned tasks that no caller cancellation interrupts?
   - **Tests:** does `test_s13_broker_repeated_cancellation` (the reviewer's sequence, a 24-case cancel-count, spacing, release and outcome matrix, concurrent limit 2, interrupted disposal) fail on `8e01a0c` and pass on `d3301de`?
   - **Preserved behaviour:** quota, proof-only release, no close under live work, deadlines and the fail-closed limit.
2. **S12-B2-01 (`eeaad1e`).**
   - **Binding model:** is the set-union model conservative? A name should map to every process binding it receives (imports, from-imports, star, assignment, walrus, constant `getattr`, `__import__` / `import_module`), propagated to a fixed point. A use should be reported if any binding makes it a process API, and `getattr(<process module>, <non-constant>)` should fail closed.
   - **Counterexample:** check the reviewer's counterexample and the collision class (main guard, two functions, sibling from-import, rebinding).
   - **New pin and gate:** is the `shutil.copystat.lookup` pin (lines 431 and 436) with the AST gate `shutil_copystat_lookup_constant` exact and not broadened? Its two controls should fail when the pin is removed and when the process API set grows.
   - **Closure delta:** is it exactly those 2 sites, with the 16 `os.py` pins each still observed once?
   - **AnyIO:** does the corrected closure now establish the conditional AnyIO 4.16.0 exclusion (Stack ADR r4 §4.6, U03 T20)?
3. **`d3301de`:** only the T39 teardown changes (`docker rm -fv`).
4. **B-3 on s13a:** the H1 rerun in the S13 full regression. The H1 code is unchanged, and the runtime image binding is new (DR-S13-1).
5. **W-R7 r14:**
   - §6.17 (a) (4): the per-record, two-way block-reference multisets (S12-W7-01; `wr7-exp7`, §10.7);
   - §6.17 (b): the guard inventory, the control kinds, IL-42 / NC-W7-24 without a bypass, and IL-6 to IL-8 as (P), (F1) and (F2) (S12-W7-02);
   - §12, §12.1 and §12.2: R-r phase by phase, with the offset t_N + V_N and R-e, R-l and R-o option-conditional; re-verify the 62 rows (S12-W7-03);
   - §6.18 and §14.1, which add no precedence rule.
6. **M6-PX r9:**
   - the depth-aware comment scanner shared with the `UESCAPE` look-ahead;
   - the unpadded `%I` marker in call position;
   - NC-M6PX-17f (15 fixtures);
   - the measurement and 26 controls, which use the unchanged r8 runners.
7. **Runtime on s13a:** closure (13 checks), parity, mutation, T39 phases 1 and 2, the full regression including H1 and the T46 modules, and the M6-PX grammar, measurement and controls.

## 4. Not to reopen without new evidence

These were independently resolved in S12: S11-BE-01 (original), S11-BE-02 (technical), S11-B2-01 (original) with the 16 pins, S11-W7-04, S11-M6-02, S10-BE-02, T46 preservation and PR #46. The ledger is [[2026-12-21_IMP-APP-01_S12_Independent_Review_Record]].

## 5. Out of scope

- PB-1, PB-2, PB-3 and C-PROV.
- Keycloak commissioning, live databases and real accounts.
- U05, U06 and U07.
- The formal U01 / DPT-GATE-012 G-IND.
- PR #46.

## 6. Owner decisions that the review does not make

OD-T42-S13 (the T42 boundary), B-3 on s13a (DR-S13-1), PUB-S13, the planning merges of #44 and #45, and formal T46. See [[2026-12-21_IMP-APP-01_S13_Decision_Records]].
