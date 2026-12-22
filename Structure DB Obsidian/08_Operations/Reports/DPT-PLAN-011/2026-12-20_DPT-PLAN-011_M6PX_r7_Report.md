---
id: DPT-PLAN-011-M6PX-R7-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, m6-px, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment M6-PX r7 (S11)

PUBLIC_SAFE. Private evidence is cited by SHA-256 only. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S11 Integrated Technical Remediation and Integration", §2 (OD-M6PX-1 to 3) and §6.
- **Classification:** C. A continuation on `plan/p30-u03-m6-prefix-exception` and Draft PR #45, with no new PR.
- **Boundaries:**
  - planning and measurement only;
  - migrations 001–008 are not changed;
  - all measurements run on disposable PostgreSQL with `--network none`;
  - raw M6 stays CONTRACT-OPEN.

## 2. Review addressed

The S10 consolidated independent technical review of r6 at `25fe844` (records `bca980a`). Owner-commissioned; a fresh, non-author Codex AI review. Held privately; SHA-256 `28dc24b6…7c2e`. Verdict: **ACCEPT-WITH-CHANGES before planning merge**. Findings:
- S10-M6-01 (HIGH): nested statement grammar;
- S10-M6-02 (HIGH): column-only system privileges;
- S10-M6-03 (MEDIUM): control diagnostics.

## 3. r7 (`029fad1`)

Normative changes, with dispositions in §13 of the amendment:
- **S10-M6-01:**
  - §2.5 classifies every body statement after its control prefixes are removed;
  - nested `GRANT` uses the same shape check as top-level statements, and nested `CREATE ROLE` has a bounded option set;
  - quoted SQL-executing builtins are recognized;
  - new controls NC-M6PX-17d (u) to (ag).
- **S10-M6-02:**
  - the system-access line set covers all effective column privilege types (`+colINSERT`, `+colUPDATE`, `+colREFERENCES`); the fixture note is at r7, its text block unchanged;
  - new controls NC-M6PX-22 and 22b.
- **S10-M6-03:**
  - NC-M6PX-7 is executed;
  - literal-M6 fallback on custody failure (AC-M6PX-8);
  - table and column-only M5 are separated, and the privilege source is reported;
  - the provisional secondary is required (AC-M6PX-10);
  - raw is asserted at 001–004 in the same run (AC-M6PX-7);
  - each control has a forbidden list (AC-M6PX-11).
- **Owner directions OD-M6PX-1 to 3** are recorded in §11 and §13.
- The relaxation is **not** widened.
- **Amendment:** 478 lines, 84,058 bytes, Git LF SHA-256 `366c09385ec53434e75acf1d2f69bf92f99754e9814666a10e87eb1cc580d87d`.

## 4. Evidence (author-run, non-effective)

| Run | Result | Output SHA-256 |
|---|---|---|
| `m6px-r7-grammar` | 39 of 39 fixtures with exact diagnostic sets; the pin-mutation control holds; every body statement of 001–009 classified | `39a4855d…1aa` |
| RED S10-M6-01: r6 classifier on the r7 fixtures | r6 misses all 11 new negatives | `b379d10a…cb8b` |
| `m6px-r7` measurement | `PASS (M6-PX)`, with conditions 1 to 5 in one run; system access of 189 lines equal to the fixture (`e2db2f1f…`) | `f3c4107b…be3` |
| RED S10-M6-02: r6 measurement with NC-22 and 22b | passes (rc 0), which shows the gap | `1a8e607e…5339` |
| `m6px-r7-nc` (runner v1) | 22 of 23 controls passed. NC-M6PX-14 did not count: the measurement failed correctly, but the runner's expected literal was wrong (`public.nc14` against the `regclass` text `nc14`) | `376bb57d…ea14` |
| `m6px-r7-nc-v2` (NC-M6PX-14 only; only the literal corrected) | passed | `7f39ed2f…1bb3` |

**Total: 23 of 23 controls**, with the v1 failure kept. Launchers:
- classifier `d2167e1e…7dee`;
- measurement `5a82453f…5171`;
- NC runner v1 `5ee8aae9…9b2f`, v2 `1618e2df…fe03`;
- RED grammar `a8660876…da02`.

**Limitation:** the M5 diagnostics print relation names as search-path-dependent `regclass` text.

## 5. Integration and checks

- `origin/main` `fdd6c41` is merged as `cc95076`, before r7. The conflicts were append-only and both sides were kept; 0 lines were lost.
- Validator: 35 errors (branch baseline).
- `git diff --check`: clean.
- Privacy scan: clean.

## 6. Gate status

- Raw M6 **CONTRACT-OPEN**; the M6-PX exception is proposed, not effective.
- T46 and C-PUBLIC-H **BLOCKED**.
- r7 has **not** been independently reviewed. A successor review is required under OD-M6PX-1.

## 7. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-m6-prefix-exception` |
| Merge | `cc95076` |
| r7 | `029fad108d9fd1b4a7383afa690cea16deec5779` |
| Records | follow this report |
| PR | Draft #45 (published head `bca980ad`). r7 is `LOCAL_ONLY` / `NOT_PUSHED`; publication needs PUB-S11 |
