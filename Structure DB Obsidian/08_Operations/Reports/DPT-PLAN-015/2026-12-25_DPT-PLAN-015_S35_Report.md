---
id: DPT-PLAN-015-S35-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, imp-app-01, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S35: core sprint, continued after a cleared context (PUBLIC_SAFE)

2026-12-25. Claude Code, author. Shared report of the sprint (workflow §4.8); record task DPT-PLAN-015. **No core building task is eligible, and nothing was built.** One U03 test that had never run has a result now. LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, Docker (throw-away containers without network). Nothing installed or downloaded. No other agent. Production: no change.

## Common part: checkpoints

| Item | Value | Check |
|---|---|---|
| `main` | `508fb9faa42fa40b7f7c298f759bf12926da48a1` | As expected |
| #43, #44, #56 | `21f73e90774f086e163f7de7d345725445820194`, `97ebb2ab7caac6452b8381e7acbd3040d32bb5c5`, `c0cb04c491205a5772e3baf62c00e84a3832d961` | As expected; all Draft, no conflict, no comment or review on GitHub |
| #50, #59, #60 | MERGED | As expected |
| This branch at the start | `99fd08d2c9c29086cf57bb49d1ef7eb614e14683` | As expected |

## IMP-APP-01 (U03, #43): a result for a skipped test

**No commit was made on #43,** so the version under review stays as it is. The task note on that branch gets this entry together with the reviewer's answer.

- **Reviewer:** the Owner says that the message for E2 and E3 was sent to Technical Reviewer 1. No answer is recorded in the repository, on GitHub or in the local handoff folder. **E2 and E3 stay OPEN; U03 and W-R7 stay BLOCKED.**
- **Work:** the evidence inventory of 2026-12-25 (S18), section 2a, lists three tests that are skipped in the normal run. The second one was NOT RUN by anybody, because it needs Git and `psycopg` together.

| Item | Value |
|---|---|
| Test | `test_s10_round2_remediation`, `test_expected_listing_is_git_ls_tree_of_the_commit` |
| Code under test | New checkout of `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`, `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`; the modules were imported from this checkout |
| Environment | Test image s14b, `sha256:b751bb872b2d646afae213c3ddeaa85510474c4624a581cf51ec040ec24cc85b`; `--network none`; checkout and lock file mounted read-only |
| Git | 2.47.3 for Debian 13, SHA-256 `356db14e102d68a1a37d8a1ac577dfd678d45d46e92f468bef8b7154e7bfdc60`, taken from another image on this computer and mounted read-only |
| **Result** | **Passed.** The whole file and `test_static_startup` with it: 24 run, 24 passed, 0 skipped |
| Control | The same test on a copy without `001_identity.sql`: fails, and names that file |
| Logs, held locally | SHA-256 `6d2231ab6894f691d05360b091753e3d991953e54cc33516bda3126ff0d37a69` (run), `4c1ec7100419363481da3372049378605d0ea9b4700b9f20c6369885e769d6a1` (control) |

**It is a result of the author. It counts as information, not as evidence for E1.** The reviewer repeats it: mount a Git binary for Debian 13 at `/usr/local/bin/git`, mount the checkout at `/src`, start in `/src`, and set `safe.directory` to `/src` through `GIT_CONFIG_COUNT`, `GIT_CONFIG_KEY_0` and `GIT_CONFIG_VALUE_0`. Two of the three skips have an author's result now. The third, the comparison with the list of S3, cannot pass; the reviewer decides about its successor.

## DPT-GATE-012 (U01): package checked, nothing sent

- The private folder for the planning review was checked: 10 of 10 hashes match. Contract r14 `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3` and Gate Package r14 `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92` equal the frozen originals. The six public notes in it equal the versions on `main`.
- **No text was changed and no new package was made.** The hand-over is the Owner's decision (U2-H).
- **DATA-01, DATA-04 and SEQ-01 stay UNANSWERED.** They are answered in BatchA only. Before that: an independent security review of r14 that is READY with no open HIGH or MEDIUM finding, and Q-F. BatchA also needs three acknowledgements, the state of Q-A8 and the exact list of planning files (Q-H).

## Readiness of the core units

| Unit | Eligible | Waits for |
|---|---|---|
| U01 | No | Planning review (U2-H), security review (U1), Q-F, BatchA |
| U03, stage D | No | E1 to E9 by named reviewers; E2 and E3 are requested |
| IMP-DB-02, U04-NB | No | U01 contract with DATA-01 and DATA-04; stage D; security review of section 7 of the plan; an exact task |
| U05, U06, U07-B | No | U04; then each the unit before it. U07-B also H-1, H-2, UP-G1 and the right to show |

## Workstream A

No dependency changed since `508fb9f`, which #56 has already taken in. No new note was written, and its worktree, branch and containers were not touched.

## Routine agent decisions

| No. | Decision | Reason |
|---|---|---|
| R-1 | The result of the skipped test is recorded here, not on #43 | A new commit would change the version that the reviewer reads |
| R-2 | No full regression | `service/` is unchanged since the full run of 2026-12-22 |
| R-3 | No planning PR for these records | §3.6. They go out with the next real change |

**Not run:** full U03 regression, T39, T46, database and website suites, any independent review.

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015 (record task); IMP-APP-01; DPT-GATE-012
TASK_TYPE=PLANNING / DOCS (class A); one existing test run for IMP-APP-01
SESSION_ID=S35
AGENT=Claude Code (author)
BRANCH=docs/dpt-plan-015-post-merge-records
START_SHA=99fd08d2c9c29086cf57bb49d1ef7eb614e14683
END_SHA=the commit that contains this report
PR_URL=NOT CREATED
MAJOR_TOPICS_DONE=checkpoints; U01 package checked; one skipped U03 test run
MAJOR_TOPICS_OPEN=U01 reviews and BatchA; U03 stage D; review of section 7; exact task for IMP-DB-02
EXACT_FILES_CHANGED=this report, summary, task note, Change_Log, Agent_Run_Log
TEST_COMMANDS_AND_RESULTS=see IMP-APP-01; documentation checks in the task note
NEGATIVE_CONTROLS=1 of 1 failed for the expected reason
DATA_RIGHTS_VERIFICATION=no data taken in; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
SECURITY_APPROVAL=NO
OWNER_MERGE_ONLY=YES
OBSIDIAN_UPDATED=YES
FINAL_RECEIPT=no receipt is added
KNOWN_LIMITATIONS=results of the author only
BLOCKERS=U2-H; U1; the answer for E2 and E3; the rest of S1-R
NEXT_RECOMMENDED_AGENT=ChatGPT for the planning review of U01 r14, after the Owner's hand-over
NEXT_EXACT_ACTION=the Owner decides U2-H
OWNER_ACTION_REQUIRED=U2-H, U1, the rest of S1-R
```
