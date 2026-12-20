---
id: IMP-APP-01-S11-CONSOLIDATED-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: sanitized-tracker
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, imp-app-01, p30-u03, w-r7, m6-px, t46, independent-review, sanitized, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S11 consolidated independent delta review: sanitized record and finding ledger

SANITIZED, PUBLIC_SAFE. This record is a tracker and a ledger. It is **not** a review and does **not** replace one. The original is held privately and unedited.

Sanitized for publication:
- reviewer agent identifiers are removed;
- private evidence locations are omitted.

Every S12 disposition below is the **author's claim**. The "independent status" column shows only what the S11 review itself determined. Nothing in S12 has been independently re-verified, and the next exact-SHA independent review must verify each correction.

## 1. Identity

| Item | Value |
|---|---|
| Review | IMP-APP-01 S11 consolidated independent delta review, 2026-12-20. Owner-commissioned. Codex AI reviewers: a continuing non-author parent (B-2/B-3, PR #46, repository and manifest checks, synthesis; parent freshness limitation disclosed) and three fresh isolated non-author child reviews (backend; W-R7; M6-PX and T46). No human-review status is claimed, and it is **not** the formal U01 / DPT-GATE-012 G-IND review |
| Original | held privately; 51,949 bytes, 233 lines, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2` (re-verified in S12) |
| Reviewed published SHAs | `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`; #43 `7a5cf77c7f88c445437dd273d04b730ec32439f3` (technical commit `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94`); #44 `be05a9834817cfed710c58a597d5bec562571722` (normative `30271bcb9d31d9882a394177d3ebbcd7a77f269d`); #45 `007478ec3017bfc4fb96b1e419ab865afa0fdfa1` (normative `029fad108d9fd1b4a7383afa690cea16deec5779`); #46 `cf186b4c2ab364900f311b4a32ddfebff3efbfa1` |
| Local successors seen | records-only children `b3ba687c`, `9d0749f1`, `ccd3d560`, `c20b5e72` (the PUB-S11 publication records); no implementation or normative change |
| Preserved documents confirmed | 46 paths byte-identical across `main` and every reviewed commit, including 33 immutable receipts, migrations 001–008, U03 r7, SUS-1 r8, Stack ADR r4, A1-core and IDX-1 |
| Evidence custody | the S10 original re-verified; the S11 private manifest matched all 1,370 listed files. Two pre-existing compiled-cache files in the S11 launch folder are unlisted. They are not evidence and were neither used nor changed. This is a manifest inventory note, not an integrity failure (see §5) |
| Reviewer runtime limits | no Docker server access, no PostgreSQL, and host Python without psycopg or the pinned Authlib, joserfc and FastAPI. Image, PostgreSQL and T39 results are author-retained observations whose file integrity was verified independently. S12 response: the readiness package `2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness.md` |

## 2. Verdicts

| Scope | Technical verdict | Formal status |
|---|---|---|
| IMP-APP-01 backend | REJECT at `ac0a4e3` | #43 stays Draft; U03 BLOCKED |
| B-2 | REJECT | the conditional AnyIO exclusion is not yet established by the full closure oracle; independent exact-image execution outstanding |
| B-3 | INSUFFICIENT EVIDENCE for formal eligibility | the retained H1 demonstration passes, and no H1 code defect is established. An independent exact-image run and an Owner decision are pending |
| W-R7 r12 | REJECT | #44 stays Draft; PB-1/2/3 UNSATISFIED; T45 and the amended T47 AMENDMENT-DEPENDENT |
| M6-PX r7 | ACCEPT-WITH-CHANGES | #45 stays Draft for bounded corrections; raw M6 CONTRACT-OPEN; the amendment is not effective |
| T46 | ACCEPT as review input under OD-T46-S11(a) | formal T46 INSUFFICIENT EVIDENCE / BLOCKED; C-PUBLIC-H BLOCKED |
| PR #46 records | ACCEPT | eligible for a Human Owner records-only merge decision at `cf186b4`. **Not merged** as of S12 start; S12 does not modify it |

## 3. Finding ledger

Ledger classes, as S12 assigns them:
- **IR**: independently resolved at the reviewed SHA.
- **CA**: corrected by the author; successor review pending.
- **OPEN**: open.
- **EU**: evidence unavailable.
- **NA**: not applicable, with the justification given.

Correcting SHAs are local and unpushed (`LOCAL_ONLY`) until a separately authorized publication (PUB-S12).

| ID | Sev. | Reviewed SHA | Reference (short) | Defect (short form) | Correcting SHA (S12) | Regression evidence (author) | Class |
|---|---|---|---|---|---|---|---|
| S10-BE-02 | MEDIUM | `ac0a4e3` | `session.py`, `oidc.py` tombstone; SUS-1 r8 AT-16, AT-20 | (S10) the tombstone kept the full Session | none; not reopened | — | **IR** (review §3) |
| S10-T46-01 | MEDIUM | `ac0a4e3` | `test_db_t46_s11.py`, frozen candidate | (S10) no frozen full-row comparison | none; not reopened | S12 full regression includes the T46 tests (S12 report §E) | **IR** for the technical correction. Formal T46 stays BLOCKED |
| S11-BE-01 | MEDIUM | `ac0a4e3` | `service/principal/broker.py` close and quarantine accounting; U03 r7 §5 | (1) A failed close was marked DISCARDED and the quarantine emptied without proof of physical close, so the next acquisition was admitted. (2) The quarantine limit was checked before acquisition without a reservation, so concurrent lifecycles exceeded it (limit 1, three admitted) | `9ea3d82` (disposal proven only by a completed close; check and reserve in one synchronous step; a slot is released only on proof; quarantined connections re-observed at admission). `825a7b4`: two DB test doubles of `_acquire` updated to the new signature (test-only) | RED: the new `test_s12_broker_disposal` fails on the pre-fix tree. GREEN: 54 tests OK (1 skip). The first full regression on s12b found the two stale test doubles (2 errors; T15 flagged them); after `825a7b4` the affected modules pass (13 and 20 OK), and the s12c and s12d full regressions pass (546 tests). Final images (s12d) and their results: S12 report | **CA** |
| S11-BE-02 | MEDIUM | `ac0a4e3` | `service/tests/t39_stack.py`, `t39_crosswalk.py`; U03 r7 §9 T39, T42 | (1) The claimed cancellation-acknowledgement case froze the DB during startup, so it never reached the cancel branch; statement timeout was undriven. (2) Precondition, fault, drain and cleanup observations were not part of the pass predicate. (3) Busy-slot responses lacked full envelope checks. (4) T42 refresh-waiter cases were absent from the crosswalk | `6a89927` (three in-flight broker cases: statement timeout, lock timeout, unacknowledged cancel; a refresh-waiter case; explicit per-case predicates; full envelopes for every response; the crosswalk updated). `8e01a0c`: the lock-wait activation is observed by a watcher started before the reload, because the new predicate failed closed on s12c, when a single late sample missed the 1000 ms wait | RED: the new predicate and crosswalk tests fail on the pre-fix tree (16 errors, 2 failures). GREEN: 51 tests OK. T39 phase 2 on s12c: FAIL on that activation predicate for two cases (kept). On the final s12d images T39 phases 1 and 2 PASS (S12 report) | **CA** |
| S11-B2-01 | HIGH | `ac0a4e3` | `service/tests/b2_closure_probe.py`; Stack ADR r4 §4.6, U03 T20 | Aliased `import os as x` with `x.system(...)` and a multi-line parenthesized `from os import (system,)` were not detected | `805bbff` (AST resolution of plain, aliased and multi-line process-API imports, including `posix` and `pty`; per-line deduplication at the gate). `20a0870` pins the 16 stdlib `os.py` definition sites that the stronger resolution makes visible, each reviewed line by line, with no allowlist broadening outside them | RED: 17 tests, 20 failures on the pre-fix scanner; the 4 benign controls pass on both. GREEN: 30 OK. The first rebuild (s12a) failed closure because of the 16 newly visible sites; that failure is kept as evidence. The rebuilds s12b, s12c and the final s12d pass all 12 checks (S12 report §C) | **CA** |
| S11-W7-01 | HIGH | `30271bc` | W-R7 §6.16 (a), W-3b/W-3c | Block-level WAL inspection omits records without block references (such as COMMIT), so a complete interval could fail the coverage predicate indefinitely | W-R7 r13 `e2560089`, §6.17 (a): coverage from the complete record stream, reconciled against the block projection by record identity | design only, plus the disposable `wr7-exp6` measurement (W-R7 r13 §10.6) | **CA** |
| S11-W7-02 | HIGH | `30271bc` | W-R7 §11 IL-42, NC-W7-16/20/24/25 | Negative controls were not isolated: a foreign write could be rejected by an unrelated guard, the G-ADM epoch conflicted, and NC-25 lacked an explicit order | r13 §6.17 (b): detector fixtures preserving E-mem (with an aborted variant), full-flow bypass lists, the NC-W7-25 order, IL-31 (c) c1/c2, new NC-W7-27/28 | design only | **CA** |
| S11-W7-03 | HIGH | `30271bc` | W-R7 §12 R-r, R-s; U03 r7 T47 | Inherited R-r stimuli and results conflicted with the new final anchor; R-s omitted GT-4a, unflushed or recycled WAL refusal and hidden-startup cases | r13 §6.17 (c), §12 (R-r replaced as a whole; R-s items expanded), §12.1 62-row crosswalk | design only. The crosswalk separates rows checkable now from rows blocked on PB-1/2/3 | **CA** |
| S11-W7-04 | LOW | `30271bc` | W-R7 §10.4 | Erratum: three REL_16_16 sources were said to be absent from the hashed set, but they are in it | r13 §10.4 erratum and §6.17 (d) | all 16 hashed copies re-verified; the cited lines re-read (S12 report §F) | **CA** |
| S11-M6-01 | HIGH | `029fad1` | M6-PX AC-M6PX-3, §2.5; r7 grammar | Unicode-escaped `U&` identifiers and SQL-executing builtins inside F1 literals were not detected | M6-PX r8 `3eb3f469441e93c60f9af8a00b61d2007b683187` with the r8 grammar | RED: r7 misses all 16 new negatives. GREEN: 58 of 58 fixtures plus the pin-mutation control; the 39 r7 fixtures are byte-equal | **CA** |
| S11-M6-02 | MEDIUM | `029fad1` | AC-M6PX-8, AC-11; NC11 | The literal fallback skipped the 009 final predicate; the NC11 SQL-standard-body variant was unexecuted, and the control count was ambiguous | r8 `3eb3f469441e93c60f9af8a00b61d2007b683187`: the 009 literal predicate, NC-8b, NC-8c, NC-11b, a class-named 005 diagnostic, and an inventory of 26 measured controls | the disposable-PG control run (M6-PX r8 report) | **CA** |
| OD-T46-S11(a) | n/a | `ac0a4e3` | T46 candidate `4d33c5ee…` | Owner decision: accept as review input only | none | S12 T46 regression (S12 report §E) | **NA**: a decision, not a defect. Recorded; T46 is not accepted and C-PUBLIC-H is not PASS |
| B-3 H1 | n/a | `ac0a4e3` | retained H1 measurements | no defect; formal eligibility needs an independent run | none | S12 H1 measurements recorded (S12 report §D) | **EU** until an independent exact-image run |
| PR #46 | n/a | `cf186b4` | records | — | none; S12 does not touch #46 | — | **IR** (ACCEPT) |

## 4. Prior S10 dispositions (review §9, short form)

- **Resolved by the review:** S10-BE-02 and S10-T46-01 (as review input). S10-M6-02 was corrected in source and retained evidence; independent PG execution is outstanding.
- **Partial, now carried by the S11 findings above:**
  - S10-BE-01 → S11-BE-01;
  - S10-BE-03 → S11-BE-02;
  - S10-B2-01 → S11-B2-01;
  - S10-W7-01..05 → S11-W7-01..03;
  - S10-M6-01 → S11-M6-01;
  - S10-M6-03 → S11-M6-02.
- **Not reopened:** the PR #42 records findings, the H1 design.

## 5. Optional follow-ups noted by the review

- The W-R7 §10.4 wording: corrected in r13 (S11-W7-04).
- The two unlisted compiled-cache files in the private S11 launch folder are pre-existing interpreter byproducts. S12 does not use, change or delete them, and does not rewrite the S11 manifest. The S12 manifest lists its own files.
- Historical publication references stay as written; they describe the events of their time.

## 6. Gates (unchanged by this record)

- U03 acceptance BLOCKED.
- B-2 and B-3 not formally accepted.
- W-R7 BLOCKED, with PB-1..3 unsatisfied.
- T45 and the amended T47 amendment-dependent.
- T46 and C-PUBLIC-H BLOCKED.
- Raw M6 CONTRACT-OPEN; the M6-PX exception is proposed, not effective.
- Keycloak not commissioned.
- U05, U06 and U07 not authorized.

Owner approval, formal acceptance and Human Merge remain separate. Obsidian synchronization of the S11 review: **this record** (S12).
