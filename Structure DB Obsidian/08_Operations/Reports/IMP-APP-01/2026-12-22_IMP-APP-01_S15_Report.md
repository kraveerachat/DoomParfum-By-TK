---
id: IMP-APP-01-S15-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, application, p30-u03, security, m6-px]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S15: M6-PX integrated into U03-T11 (PUBLIC_SAFE)

## Result

COMPLETE for the session. U03 stays **BLOCKED**. Everything below is author evidence and needs independent review.

- `main` `de3e1906668012c405116e5b28c156cfe760b57b` merged at `2364ee5e770033ece648d7dd25abd36417d6098f`. The `service/` tree did not change (`5e934af83734d80733fb25658e492de82f5e86fe`).
- M6-PX integration: `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`, `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`. **Tests only:** 6 files, +1731 / −18.
- PR #43: Draft, published head `84513e7ef962001418c2ba54960de347e9da0197`. LOCAL_ONLY / NOT_PUSHED since then.
- `PRODUCTION_MUTATION_PERFORMED=NO`

## Why this was allowed now

PR #45 was merged by the Human Owner on 2026-12-22 (`c8a51815142aecb9f893a6092bc63a3251355487`). That makes the amendment M6-PX r9 effective and opens its test-only integration, and nothing else. [[Post_PR30_U03_Amendment_M6_Prefix_Exception]]

## What changed

| File in `service/tests/` | Purpose |
|---|---|
| `support/m6px_grammar.py` | The accepted r9 classifier, byte for byte (SHA-256 `1fd0c273d8e5afe245e1152e995b035f06786f63aa9c77e938127d81596acb9e`) |
| `support/m6px.py` | File custody, the measurement and the five conditions |
| `allowlists/m6px_system_access_r7.txt` | The 189 accepted system-access lines |
| `test_m6px_grammar.py` | 73 grammar fixtures |
| `test_db_s6_t11_m6px_controls.py` | The clean run and the 26 measured negative controls |
| `test_db_s6_t11_prefixes.py` | Raw M6 at 005 and 006 is now asserted under M6-PX. Before, the test was skipped as CONTRACT-OPEN |

Not changed: service code, migrations 001 to 009, images, dependencies, T46 and its candidate allowlist, W-R7 behaviour.

**Raw M6 stays visible.** The raw result is still measured and reported. Only at 005 and 006, and only when all five conditions hold in the same run, does the outcome read `PASS (M6-PX)`.

## Evidence

Disposable PostgreSQL 16.16 clusters, image `dpt-u03-svc:s14b-test` with the tests mounted read-only from `2b78464`.

| Run | Result |
|---|---|
| M6-PX tests, fresh cluster | 8 of 8 pass. Clean run `PASS (M6-PX)`. **26 of 26** negative controls fail as required, each with its named diagnostics and none of the forbidden ones. 73 of 73 fixtures |
| T11 prefixes, fresh cluster | 11 of 11 pass, 0 skipped |
| **Full service regression** | **614 tests run: 611 pass, 3 skipped, 0 failures, 0 errors**, 2115 s |

| Measured value | Result |
|---|---|
| Routines in S005 / S006 | 24 / 30, as accepted |
| Raw M6 at 001 to 004, 007 and 008 | Empty |
| Raw M6 at 009, for the group and the login | Exactly `dpt_guard.principal_id()` |
| System-access lines | 189, equal to the accepted fixture |

S14 ran 605 tests with 4 skips. The 9 additional tests are the M6-PX tests, and the earlier M6 skip is now an assertion. The 3 remaining skips are the ones already explained in S14: a superseded T46 candidate, a check that needs the Git checkout, and the lock file that is not in the image.

After every run: 0 containers, volumes and networks of the run left; other Docker volumes unchanged. The raw logs are held privately with a SHA-256 list (100 files).

## Points for the reviewer

1. For the four controls that touch migration 009, the scratch database receives 009's grant statements verbatim. The role statement of 009 cannot run twice in one cluster. The run database and the migration files are never changed.
2. In a full run, other tests leave logins that are members of the application group. The M6-PX measurement sets those memberships aside and restores them. In the fresh-cluster runs their number was 0, in the full run 83. All three runs gave the same outcome.
3. The amendment also names T46. T46 is **not** changed here, because it is BLOCKED for its own reasons.

## Not done

Independent review; formal T39; T46; C-PUBLIC-H; C-PROV; W-R7; an extension of B-3; a new image; mutation runs of the S14 scanner (unchanged since S14).

## TOOL EXECUTION REPORT

- USED: Git, Docker Compose (disposable), Python, `gh` (read only).
- INSTALLED_OR_CHANGED: none. No image built, nothing downloaded.
- OBSIDIAN_UPDATED: YES. GIT_WRITE: local commits only.
