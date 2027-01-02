---
id: IMP-APP-01-S10-CONSOLIDATED-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: sanitized-tracker
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, imp-app-01, p30-u03, w-r7, m6-px, t46, independent-review, sanitized, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S10 consolidated independent technical review: sanitized record and finding ledger

SANITIZED, PUBLIC_SAFE. This record is a tracker and a ledger. It is **not** a review and does **not** replace one. The original is held privately and unedited.

Sanitized for publication:
- a reviewer session-context identifier is removed;
- private evidence locations are omitted.

Every S11 disposition below is the **author's claim**. The "independent status" column shows only what the S10 review itself determined. Nothing in S11 has been independently re-verified, and the next exact-SHA independent review must verify each correction.

## 1. Identity

| Item | Value |
|---|---|
| Review | IMP-APP-01 S10 consolidated independent technical review, 2026-12-20. Owner-commissioned. Codex AI reviewers: a continuing non-author parent, which assessed B-2/B-3 and PR #42 (freshness limitation disclosed), plus three fresh isolated non-author child reviews (backend; W-R7; M6-PX and T46). No human-review status is claimed. The review states that it is **not** the formal U01 / DPT-GATE-012 G-IND review |
| Original | held privately; 55,524 bytes, 263 lines, SHA-256 `28dc24b66b97bf48a5ce2020c55226540322ada453d373e7f32e2b61360a7c2e` (re-verified in S11) |
| Reviewed SHAs | `main` `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`; IMP code `2aba0256e94812acbf2b06638dcbe0bbbda3272c` (records `0239cfb8`, local successor `d9dabeb7`); W-R7 r11 `bb899733a7d592436a5aee62a01d88e198f4e226` (records `bca729af`, local `d84d9a34`); M6-PX r6 `25fe84444a3a894014a0b3f7c58fcae07970ecc3` (records `bca980ad`, local `82f939f6`); PR #42 records `e4d2d90f6bac25a22188691a3b31bde21fb478bc` (local `56ed8220`) |
| Frozen documents confirmed | U03 r7, SUS-1 r8, Stack ADR r4, A1-core, IDX-1, the PR #41 receipt; migrations 001–008 have identical blobs |
| Reviewer runtime limits | no Docker, no PostgreSQL and no image execution by the reviewer. Image, PostgreSQL and T39 results are author-retained observations with independently verified file integrity |

## 2. Verdicts

| Scope | Technical verdict | Formal status |
|---|---|---|
| IMP-APP-01 backend | REJECT at `2aba025` | U03 acceptance BLOCKED |
| B-2 / B-3 | B-2 REJECT. B-3 ACCEPT-WITH-CHANGES, for the retained H1 demonstration only | B-2 BLOCKED. B-3 pending re-verification on the exact final image and an Owner decision |
| W-R7 standalone r11 | REJECT | W-R7 BLOCKED; PB-1/2/3 unsatisfied; T45 and T47 amendment-dependent |
| M6-PX r6 | ACCEPT-WITH-CHANGES before the planning merge | raw M6 CONTRACT-OPEN; the exception is not effective |
| T46 | ACCEPT-WITH-CHANGES, as candidate evidence | T46 and C-PUBLIC-H BLOCKED |
| PR #42 records | ACCEPT | eligible for a normal Human Owner merge decision. **Merged** by the Owner, 2026-12-19T20:56:58Z (`fdd6c415`) |

## 3. Finding ledger

Correcting SHAs are local and unpushed (`LOCAL_ONLY`).

| ID | Sev. | Reviewed SHA | Reference (short) | Defect (short form) | Correcting SHA (S11) | Regression evidence (author) | Author status | Independent status |
|---|---|---|---|---|---|---|---|---|
| S10-BE-01 | MEDIUM | `2aba025` | `service/principal/broker.py` `_within`, `_close_late`, `_drain_connect`, run and cancel; U03 r7 §5, T10, T47 | Cancellation lifecycle. Close or discard could start while cancellation-resistant work still ran. Late-connection close was untracked. The test accepted overlap | `8707609` (one owner per connection; quarantine with fail-closed admission) | RED: new `test_s11_broker_lifecycle` failed on the pre-fix tree (overlap at the forbidden boundary). GREEN: 100 tests OK (1 skip) | ADDRESSED (claim) | OPEN pending re-review |
| S10-BE-02 | MEDIUM | `2aba025` | `service/principal/oidc.py` tombstone; `session.py`; SUS-1 r8 AT-16 and AT-20 | A COMPLETED tombstone kept a reference to the full Session instead of only the issued-session identifier | `5ea01fa`, plus the T47 test update `5fe7069` | RED: `test_s11_tombstone_identifier` failed before the fix. GREEN: 107 tests OK; after `5fe7069`, the I-AUTH group of 56 tests is OK | ADDRESSED (claim) | OPEN pending re-review |
| S10-BE-03 | MEDIUM | `2aba025` | `service/tests/t39_driver.py`, `t39_stack.py`; U03 r7 §9 T39 | Not every T39 negative was driven: T10 DB cancellation and timeouts, T17 admission failure and the BC-42 back-channel set were not run in the real container | `12d7600` (new t39_stack modes and DB cases; `t39_crosswalk.py` maps 33 case classes) | RED: the crosswalk on `2aba025` fails (1 failure, 1 error of 8). The final-image T39 phase 1 and phase 2 runs are recorded in the S11 report | ADDRESSED (claim) | OPEN pending re-review |
| S10-B2-01 | HIGH | `2aba025` | `service/tests/b2_closure_probe.py` `_contexts`, caller regex; Stack ADR r4 §4.6 | The scanner treated any `__name__` vs `"__main__"` comparison as a guard, marking both the inequality body and the equality `else` as inert. The caller check missed `os.system` | `9e6bcdb` (checks for `ast.Eq` and marks only the proven true body; covers the named process APIs) | RED: the scanner fixtures on `2aba025` fail (8 failures, 25 errors of 13 tests). GREEN: 37 tests OK. Closure on the final image is recorded in the S11 report | ADDRESSED (claim) | OPEN pending re-review |
| B2-3 / deps | n/a | `2aba025` | review §4 dependency matrix | Owner pin decisions | `8c0afc4`: CPython 3.14.11 slim-trixie digest `f184ac05…`, Authlib 1.9.12; AnyIO 4.16.0 kept; PG test image kept; Keycloak ≥26.8.3 recorded as the commissioning minimum only | evidence on the s11b image, recorded in the S11 report | APPLIED per Owner direction | Owner decision recorded; AnyIO conditional on the corrected exclusion evidence |
| S10-T46-01 | MEDIUM | `2aba025` | `service/tests/test_db_t46_s10.py`, compare_full; U03 r7 §7.6 and §9 T46 | No full-equality test against a frozen committed allowlist. Built-in routine kind and language, and type attribution, had no independent expected values | `cc1ef73`: frozen `t46_candidate_s11.json` (rows_sha256 `4d33c5ee…`), an independent built-in oracle, `test_db_t46_s11.py` | GREEN static: 10 OK (3 DB skips). Disposable-PG run: 10 OK, with negative controls | CORRECTED (claim); acceptance deferred | T46 and C-PUBLIC-H BLOCKED |
| S10-W7-01 | BLOCKER | `bb89973` | W-R7 W-3c (T = flush LSN) | The locked WAL frontier could miss unflushed inserted writes | W-R7 r12 `30271bc`, §6.16 (a) | design only (IL-42, NC-W7-24 specified, not run) | ADDRESSED in design (claim) | OPEN pending re-review |
| S10-W7-02 | BLOCKER | `bb89973` | B-0 extended, B-S, IL-27 | Admission authority: the startup visibility gap; the retirement probe conflicted with B-S | r12 `30271bc`, §6.16 (b): AE-1..3, G-ADM, C-12 recheck | design only (IL-43..46, NC-W7-25) | ADDRESSED in design (claim) | OPEN pending re-review |
| S10-W7-03 | HIGH | `bb89973` | F-2, GT-4, F-4, IL-31 | Stale emergency authority could disable a newer generation | r12 `30271bc`, §6.16 (c), GT-4a | design only (IL-31 (b), NC-W7-26) | ADDRESSED in design (claim) | OPEN pending re-review |
| S10-W7-04 | HIGH | `bb89973` | NC-22/23, NC-17, NC table C-4/6/7 | Isolation claims overlapped | r12 `30271bc`, §6.16 (d) | design only | ADDRESSED in design (claim) | OPEN pending re-review |
| S10-W7-05 | HIGH | `bb89973` | §12 U03-T47 | Eight §11 rows were unbound | r12 `30271bc`, §6.16 (e) | design only; semantic verification of the 62 rows still open | ADDRESSED in design (claim) | OPEN pending re-review |
| S10-M6-01 | HIGH | `25fe844` | M6-PX condition 2, AC-3, §2.5; r6 grammar | Nested body statements were not classified: direct GRANT, quoted SQL-executing builtins | M6-PX r7 (see the M6-PX r7 report) | RED: r6 misses all 11 new negatives. GREEN: the r7 grammar passes 39 of 39 fixtures plus the pin-mutation control | ADDRESSED (claim) | OPEN pending re-review |
| S10-M6-02 | HIGH | `25fe844` | condition 3 (b), AC-4, AC-12; r6 measure Q_SYS | Column-only INSERT/UPDATE/REFERENCES on system relations escaped | M6-PX r7 | RED: the r6 measure accepts NC22/NC22b. GREEN: r7 rejects them (see the M6-PX r7 report) | ADDRESSED (claim) | OPEN pending re-review |
| S10-M6-03 | MEDIUM | `25fe844` | AC-8..11; NC-7/8/9/12/13/18–20b | Control diagnostics incomplete: NC7 not run, no literal fallback, M5 types collapsed, secondaries missing | M6-PX r7 | full NC matrix including NC7 on disposable PG (see the M6-PX r7 report) | ADDRESSED (claim) | OPEN pending re-review |
| PR42-1, PR42-2 | n/a | `e4d2d90` | records | — | none needed; merged as `fdd6c41` and merged into each S11 branch | — | n/a | RESOLVED (review) |

## 4. Prior-finding reconciliation (review §9, short form)

- **Resolved by the review:** BE-1, BE-3, BE-5, BE-A1, M6-3, PR42-1 and PR42-2.
- **Partial, mapped to the S10 findings above:**
  - BE-2, BE-4 and BE-6;
  - B2-2 and B2-4;
  - M6-1, M6-2 and M6-4;
  - W7-1 to W7-4.
- **Still blocked or open:** T46-1 and T46-2 (candidate verified, formal gate pending); C-PUBLIC-H; raw M6 (CONTRACT-OPEN); W7-5 (operational PB proof).

## 5. Gates (unchanged by this record)

- U03 acceptance BLOCKED.
- W-R7 BLOCKED, with PB-1..3 unsatisfied.
- T45 and the amended T47 amendment-dependent.
- T46 and C-PUBLIC-H BLOCKED.
- Raw M6 CONTRACT-OPEN; the M6-PX exception is proposed, not effective.
- Keycloak not commissioned.
- U05, U06 and U07 not authorized.

The two author-directed S10 rounds are corroborating evidence only. Owner approval, formal acceptance and Human Merge remain separate.

Obsidian synchronization of the S10 review: **this record** (S11).
