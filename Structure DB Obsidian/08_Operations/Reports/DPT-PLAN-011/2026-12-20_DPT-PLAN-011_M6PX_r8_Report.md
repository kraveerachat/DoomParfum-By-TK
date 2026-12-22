---
id: DPT-PLAN-011-M6PX-R8-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, planning-amendment, p30-u03, m6-px, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Report: DPT-PLAN-011 amendment M6-PX r8 (S12)

PUBLIC_SAFE. Private evidence is cited by SHA-256 only. Nothing was pushed, opened or merged. **PRODUCTION_MUTATION_PERFORMED = NO.**

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — S12 Targeted Remediation and Acceptance Readiness", §7 (Workstream D).
- **Classification:** C. A continuation on `plan/p30-u03-m6-prefix-exception` and Draft PR #45, with no new PR.
- **Boundaries:**
  - planning and measurement only;
  - migrations 001–008 are not changed;
  - all measurements run on disposable PostgreSQL 16.16 (pinned digest) with `--network none`;
  - raw M6 stays CONTRACT-OPEN; nothing is promoted.

## 2. Review addressed

The S11 consolidated independent delta review of r7 at `029fad1` (records `007478e`). Owner-commissioned; a continuing non-author parent with three fresh isolated non-author Codex AI child reviews. Held privately; 51,949 bytes, SHA-256 `49c22ebb…e11e2`. Verdict: **ACCEPT-WITH-CHANGES**; #45 stays Draft. Findings:
- S11-M6-01 (HIGH): `U&` Unicode-escaped identifiers and SQL-executing builtins inside F1 literals were not detected;
- S11-M6-02 (MEDIUM): the literal fallback skipped the 009 final predicate; the NC-M6PX-11 SQL-standard-body variant was unexecuted; the control count was ambiguous.

## 3. r8 (`3eb3f46`)

Normative changes, with dispositions in §14 of the amendment:
- **S11-M6-01:**
  - §2.5 decodes `U&"…"` and `U&'…'` (with optional `UESCAPE`) before every comparison; an invalid escape, an invalid `UESCAPE` character, a zero code point, a lone surrogate or an unterminated form fails closed (`cond2:lex`);
  - an F1 literal naming a SQL-executing builtin in any spelling fails `cond2:SQL-executing builtin in dynamic form`;
  - a `%I` placeholder followed by `(` fails `cond2:identifier-constructed call in dynamic form`; no real migration has that shape;
  - new scanner fixtures NC-M6PX-17e (ah) to (az): 16 negatives and 3 clean controls.
- **S11-M6-02:**
  - AC-M6PX-8: under a custody lapse the literal M6 also evaluates the final 009 predicate (G and L exactly `dpt_guard.principal_id()`, the probe nothing);
  - new measured controls NC-M6PX-8b and 8c reach it;
  - NC-M6PX-11b is a separate control for the SQL-standard-body `SECURITY DEFINER` variant, with a class-named secondary diagnostic; NC-M6PX-6 names the dependent's class; NC-M6PX-11 forbids the class-named diagnostic;
  - the measured inventory is exactly **26 distinct controls** (AC-M6PX-11); scanner fixtures are counted separately.
- Owner directions OD-M6PX-1 to 3 unchanged. The relaxation is **not** widened.
- **Amendment:** 535 lines, 97,308 bytes, Git LF SHA-256 `b4c2c1866e662c13a79388a2db80dde378afb5520516a9ee2f073de16a9c2ebd`. The fixture note is unchanged.

## 4. Evidence (author-run, non-effective)

| Run | Result | Output SHA-256 |
|---|---|---|
| `m6px-r8-grammar` | 58 of 58 fixtures with exact diagnostic sets (39 r7 kept, 19 added); the pin-mutation control holds; for 001–009 the classes, dynamic sites, `%s` pins and per-file counts are byte-equal to r7 | `2d5e3895ee14b9939b636207c1e91431c2126f24641608de0ce4af827f4a9591` |
| RED S11-M6-01: the unchanged r7 classifier on the 19 new fixtures | r7 misses all 16 negatives and passes the 3 clean ones | `fb02ed72478181d7ce6f92e924896fddbad9c9b1a3c6b31d9843140b20343cf5` |
| `m6px-r8` measurement | `PASS (M6-PX)`, conditions 1 to 5 in one run; custody of 001–009 verified on the loaded bytes; system access of 189 lines equal to the fixture (`e2db2f1f…`); 0 failures; no container left | `cd88c4274a1be7f3fc92aee80d817bbbfd6adfecdd2bb462e84a523d059414e5` |
| RED S11-M6-02: NC-M6PX-8b, 8c, 11b and 6 injected into the unchanged r7 measurement | 0 of 4 count: r7 never reports `literal-M6:009` and has no class-named dependent diagnostic | `23d0de0774a2df700cdf7a8e0789356a5d828fb1ff18d6303197f800a488ea62` |
| `m6px-r8-nc` (all 26 measured controls, one scratch cluster each) | 26 of 26 count (rc 0); each reports every named diagnostic and none of its forbidden ones; no apply-error stop; no container left; no failed attempt | `29b1bd024199dc0a4862af1538fa09970dd45480ab50b996917a12d8b8824226` |

Launchers (private, by SHA-256):
- classifier `8cdf0e42ed15ce083d8323012b62ae372939bc38e93b9cda4ad4c861b004e71d`;
- measurement `b77446b5b37daa693c845223ed2206602e58fecde4baa6d306bea582ebaed6be`;
- NC runner `a324d08e2507c1fea6bde9ef8bfa7ae7098ea51367e5758a1bbf4079badca1fb`;
- RED grammar `eaf96ed25c210ad00c9f4a81a484da37a2a51cf6335e900e435242207085237f`.

**Labeling note:** the RED grammar output inherits field names from its r7-era launcher. Its field `r6_codes` holds the diagnostics of the unchanged prior classifier, which in this run is r7, and `expected_r7` holds the r8 expected set.

**Limitation (carried):** the M5 diagnostics print relation names as search-path-dependent `regclass` text.

## 5. Checks

- Validator: 35 errors (branch baseline).
- `git diff --check`: clean.
- Privacy scan: clean.

## 6. Gate status

- Raw M6 **CONTRACT-OPEN**; the M6-PX exception is proposed, not effective.
- T46 and C-PUBLIC-H **BLOCKED**; C-PROV open.
- r8 has **not** been independently reviewed. A successor review at the exact SHA is required (OD-M6PX-1).

## 7. Git

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-m6-prefix-exception` |
| r8 | `3eb3f469441e93c60f9af8a00b61d2007b683187` |
| Records | follow this report |
| PR | Draft #45 (published head `007478ec`). r8 is `LOCAL_ONLY` / `NOT_PUSHED`; publication needs PUB-S12 |
