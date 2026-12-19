---
id: DPT-PLAN-011-M6PX-R5-R6-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, m6, t11, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment M6-PX r5 and r6 (S10)

PUBLIC_SAFE. Review outputs, launchers and run outputs are held in the Owner's private evidence store and are cited here by SHA-256 only. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S10 Integrated Continuation", §6 (M6-PX). Classification C: a continuation on the same branch `plan/p30-u03-m6-prefix-exception`, with no new task or PR.
- **Boundaries kept:**
  - the relaxation is not widened (only S005/S006, only default `PUBLIC` EXECUTE, only prefixes 005 and 006);
  - migrations 001–008 are unchanged;
  - raw M6 stays CONTRACT-OPEN;
  - no Owner decision was taken.

## 2. Reviews (author-commissioned non-author model; NOT independent closure)

**Reviewer.** Fresh OpenAI Codex sessions (Codex CLI 0.144.6), read-only and ephemeral. Each worked from a mechanically generated evidence bundle in which the author's records were labelled as claims to test. No qualified independent reviewer was available, so the independent-review blocker is retained.

| Round | Reviewed | Verdict | Closure of earlier findings | New findings | Output SHA-256 |
|---|---|---|---|---|---|
| 1 | r4 at `b8e8f2b` (records `224cd18`) | REJECT | — | R4-01 (HIGH), R4-02 (HIGH), R4-03 (HIGH), R4-04 (MEDIUM), R4-05 (MEDIUM) | `0e62ff641c1c2e78946ad99e507c473f9432ed1e552b27e05be798edd2714fa7` |
| 2 | r5 at `8f41dd2` | REJECT | R4-01 and R4-05 closed; R4-02 and R4-04 partially closed; R4-03 not closed | R2-01 (HIGH), R2-02 (HIGH), R2-03 (MEDIUM), R2-04 (LOW) | `9c2e3b0ae2f7d1af45cab82e5a3f670e2abc03f930e4ec2cf715528f647bfebc` |

r6 was not reviewed in S10 (one round per successor; no review loop).

## 3. r5 (`8f41dd252d79311270759d9884cd894733029d34`)

- **R4-01:** condition 3 (d) binds the exact `pg_auth_members` edges of contract r7 §7.6 M2. r4's "no role granted to others" was unsatisfiable for L → G.
- **R4-02:** a fail-closed runner (AC-M6PX-12): blob-id custody, loaded-byte hashes, ledger comparison, hard assertions and container removal.
- **R4-03:** the bounded condition-2 grammar (§2.5) and a full-classification criterion (AC-M6PX-3). NC-M6PX-17b adds nine fixtures.
- **R4-04:** an exact system-access line-set fixture in a companion note (189 lines, SHA-256 `e2db2f1f5f1788de05272afaf35bdf3c6ccea683cde29258a7315209b62c3424`).
- **R4-05:** explicit ordering columns and stated hash conventions.
- **Document:** Git LF SHA-256 `e1e78904d14b429d36e24bee3c9e5b93e98030b69f8d2ad03dbe5dbc0e995500`, 58,301 bytes.
- **Evidence:** `m6px-r5` (output `46c0f1bc…7f2bf`) and `m6px-r5-grammar` (output `aba571ff…f712f`).

## 4. r6 (`25fe84444a3a894014a0b3f7c58fcae07970ecc3`)

| Round-2 finding | Correction |
|---|---|
| R2-01: `%s` unbounded, and the measurement claim false | r5's claim that conditions 1 and 3 cover `%s` is withdrawn: a generated `GRANT` to an unrelated role changes neither. Four `%s` sites (five placeholders) are pinned as P-1 to P-4. Each is pinned by the SHA-256 of its whole statement's tokens (which freezes the argument assignments), of its literal and of its argument tokens, with a stated closed value domain. Any other site fails, and so does a stale pin |
| R2-02: F1 did not consume the whole `EXECUTE` expression | The balanced `format(…)` call must end at `;`, `INTO`, `USING` or the end of the body. Format specifiers are parsed exactly |
| R2-03: system access compared with the run's own probe | The runner compares each role at 005 and 006 with the fixture's line set and asserts its 189 lines and fixed SHA-256 first. NC-M6PX-21 is a change equal for every role, which r5's oracle would have passed |
| R2-04: fixtures passed on a contained primary code | Exact diagnostic sets (AC-M6PX-3, AC-M6PX-11). NC-M6PX-17b (a) and (f) are corrected to their full sets, and NC-M6PX-17c adds ten fixtures |

**Document:** Git LF SHA-256 `2b16993d4a34a57941cea3dc95f335ef69c007487d017b012ce212397f91d857`, 68,086 bytes. The companion fixture note is unchanged at r6 (Git LF SHA-256 `c21b6b68fac50522c7193024dbc97d32eaeef8d6afdda805ce8d60b2281bf440`).

## 5. Author-run evidence (non-effective; not U03-T11)

All runs used PostgreSQL 16.16 from the pinned image `ce811508…`, with `--network none`, synthetic NOLOGIN roles and containers removed afterwards (0 left).

| Run | Result | Output SHA-256 | Launcher SHA-256 |
|---|---|---|---|
| `m6px-r6-grammar` | 001–009 fully classified; every F1 complete; `%s` sites exactly P-1 to P-4 (5 placeholders); 27/27 fixtures with exact diagnostic sets; a P-1 mutation fails with `cond2:unpinned %s site` and a stale pin | `b8dd9c2c360ffefceff1ab72200878ba47a0767431182cb02433baabe90f971f` (mutation `35c7e446…7122`) | `ceb04287fac8cf8dad2293495fa3fcb5857687da78e4381b0959f02070db2230` |
| `m6px-r6` | every assertion held; S005/S006, the 196 trigger dependents and both trigger hashes reproduced; system access of the probe, G and L at 005 and 006 equal to the 189 fixture lines | `47259d2dfb078fc814facbb797e985945de72f2f7a67c74919d58b436a664f39` | `2b4ad13f5470ce9cbad2f7ceacc197be01eb3a97d19590b5647b7076519b83de` |
| `m6px-r6-nc` | 20 controls (NC-M6PX-1 to 6, 8, 9, 9b, 10 to 14 with 13 (a) and (b), 18 to 20b, 21). 19 failed with every expected diagnostic. NC-M6PX-2 stopped at an apply error: its mutation dropped a routine that 007 grants on. That is fail-closed but has the wrong diagnostic | `88ad4aa21774c17fb8706c6c5fac9e5a2981042651da3819e3f7f23839816ccf` | `bfb59dc2…103b` |
| `m6px-r6-nc-b` | NC-M6PX-2 rerun with `invalidate_assets()`, which no later migration references: `cond1:006` and `cond3:006 dependent count` | `f484b5d28f27c010889c2d6f8ad01ca4dddb242b1ab6927ce0ab09980b083e61` | `9b6af334…cb23` |

NC-M6PX-7 (report-level suppression) needs the U03-T11 report and was not run.

## 6. Checks

| Check | Result |
|---|---|
| `database/validate_docs.py` | 35 errors, all pre-existing on this branch (the same set as before), 0 secret candidates |
| `git diff --check` | clean |
| Privacy scan of the diff | no private path, account name or email |

## 7. Gate status

- M6-PX: PROPOSED r6.
- Raw M6: CONTRACT-OPEN.
- T46: BLOCKED.
- C-PUBLIC-H: BLOCKED.
- C-PROV: open.
- Migrations 001–008: unchanged.
- Independent review: pending.

## 8. Owner decision packet (no decision is taken here)

| Decision | Recommendation |
|---|---|
| OD-M6PX-1 independent review | A fresh independent reviewer at `25fe844`, with the private `m6px-r5` and `m6px-r6` evidence. Scope: the r4→r6 delta |
| OD-M6PX-2 planning merge | Ordinary Human merge after the review, if it finds every condition enforceable as written; otherwise reject the exception and plan a migration-history change |
| OD-M6PX-3 publication | An authorized agent identity or a fresh bounded exception; see the S10 publication authorization packet on the IMP-APP-01 branch (`2026-12-20_S10_Publication_Authorization_Packet`) |

## 9. Git

Branch `plan/p30-u03-m6-prefix-exception`: r5 `8f41dd252d79311270759d9884cd894733029d34`, r6 `25fe84444a3a894014a0b3f7c58fcae07970ecc3`, then the records commit. `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.

Summary: [[2026-12-20_DPT-PLAN-011_M6PX_r5_r6_Summary]].
