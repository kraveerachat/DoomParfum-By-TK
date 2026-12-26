---
id: IMP-APP-01-S12-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, imp-app-01, p30-u03, w-r7, m6-px, independent-review, handoff, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: S12 exact-SHA successor review (IMP-APP-01, W-R7 r13, M6-PX r8)

PUBLIC_SAFE. Written for a reviewer who is **not** the author. It commissions nothing: the Owner chooses and commissions the reviewer. No author-directed review round was run in S12. Each correction below is an author claim until an independent reviewer verifies it at the exact SHAs.

## 1. Exact bindings

| Scope | Delta base (reviewed in S11) | Under review | Records | PR (published head) |
|---|---|---|---|---|
| IMP-APP-01 | code `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94` (published `7a5cf77c`) | code `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96` (S12 commits `9ea3d82`, `6a89927`, `805bbff`, `20a0870`, `825a7b4`, `8e01a0c`) | the S12 records commit after `8e01a0c` (its SHA is in the PUB-S12 packet decision record and the S12 final report) | Draft #43 (`7a5cf77c`) |
| W-R7 standalone | r12 `30271bcb9d31d9882a394177d3ebbcd7a77f269d` (published `be05a983`) | r13 `e2560089fe7f44a99d101a14e7c9aaf029f5eedf` | `b7aa2a992fc39ad1f2c5811626eca0abc0774776` | Draft #44 (`be05a983`) |
| M6-PX | r7 `029fad108d9fd1b4a7383afa690cea16deec5779` (published `007478ec`) | r8 `3eb3f469441e93c60f9af8a00b61d2007b683187` | `69a610ee7cc81244a8582e7bc5a5326254dd1b98` | Draft #45 (`007478ec`) |

The final images are listed in [[2026-12-20_IMP-APP-01_S12_Report]] §C: runtime `sha256:1a5bb5842d4af9a360758abd26bff33acc4d76598631f16ed026eac7c75b9daf` and test `sha256:6086841dbdd725f03b0a4e40392f77c6f72ede852e554afa3218968904a21701` (tag `s12d`), built from `8e01a0c`. The runtime platform manifest `sha256:64c7a2ae…c5f13d` is unchanged since s12b. Compare a rebuild by parity (every image file equals its Git blob) and by platform manifest and layers, not by the tag-annotated index. Environment and preflight: [[2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness]].

If the branches are not published, review from a bundle with the exact SHAs above, verified by `git bundle verify` and `git rev-parse`.

## 2. What to review

1. **S11-BE-01 (`9ea3d82`; test doubles `825a7b4`).**
   - Does a slot stay held after a raising, returned-but-unclosed, timed-out or cancellation-resistant close, and is it released only on proof?
   - Is the check-and-reserve step free of awaits, so concurrent requests at limit 1 or 2 cannot exceed it?
   - Do repeated persistent failures fail closed, and does a later proven close restore admission?
   - Does `test_s12_broker_disposal` fail on `ac0a4e3`?
   - Is `825a7b4` only a signature update of two counting test doubles?
2. **S11-BE-02 (`6a89927`; lock-wait watcher `8e01a0c`).**
   - Do the three in-flight broker cases (statement timeout, lock timeout, unacknowledged cancel) reach their branches during a running request?
   - Are precondition, activation, fault or drain, and response predicates part of the per-case and aggregate verdicts?
   - Is the full envelope asserted for every response?
   - Does `bc_refresh_waiters` cover the T42 refresh and waiter requirement?
   - Does the `8e01a0c` watcher, started before the remount and reload, observe the bootstrap lock wait without weakening `activation:verification_waited_on_lock`? Compare with the kept s12c phase 2 failure.
3. **S11-B2-01 (`805bbff`, `20a0870`).**
   - Are aliased, multi-line and `posix` or `pty` forms resolved, with the benign controls clean?
   - Is each of the 16 new `os.py` definition pins a genuine stdlib definition site, pinned by line and text hash, with nothing else broadened?
   - Does the final-image closure (129 pins, 0 stale) establish the conditional AnyIO exclusion?
4. **W-R7 r13 §6.17.**
   - Does (a) close S11-W7-01? See `wr7-exp6`, §10.6.
   - Does (b) isolate every WAL-witness control (S11-W7-02)?
   - Does (c) with §12 and §12.1 resolve S11-W7-03? Verify the 62 rows semantically.
   - Is (d) correct (S11-W7-04)?
5. **M6-PX r8.**
   - S11-M6-01: `U&` decoding, builtins in F1 literals, the `%I(` rule and NC-M6PX-17e.
   - S11-M6-02: the literal 009 predicate, NC-M6PX-8b, 8c and 11b, and the 26-control inventory.
6. **Runtime.** Reproduce on a fresh Linux runtime: closure, full regression, mutation, T39 phases 1 and 2, H1, and the M6-PX grammar, measurement and controls. The S10 and S11 reviewers could not run Docker. The readiness package lists the access gaps.

## 3. Out of scope

- PB-1, PB-2 and PB-3, and C-PROV.
- Keycloak commissioning, live databases and real accounts.
- U05, U06 and U07.
- The formal U01 / DPT-GATE-012 G-IND.
- PR #46 (already reviewed: ACCEPT at `cf186b4`).

## 4. T46 (no acceptance)

OD-T46-S11(a) is recorded. The candidate (`t46_candidate_s11.json`, rows SHA-256 `4d33c5ee…a6f`) is review input only. T46 and C-PUBLIC-H stay BLOCKED until an independently chosen image run, the effective M6 exception and the formal decisions.
