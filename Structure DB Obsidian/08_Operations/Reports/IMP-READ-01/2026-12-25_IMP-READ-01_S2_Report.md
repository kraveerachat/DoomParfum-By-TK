---
id: IMP-READ-01-S2-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, implementation, read-contract, test-cases, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-READ-01 S2: publication, review, two clarifications, closeout (PUBLIC_SAFE)

2026-12-25. Claude Code, author.

```text
PROJECT=DoomParfum By TK
TASK_ID=IMP-READ-01
TASK_TYPE=IMPLEMENTATION, test files only (class A, same task)
SESSION_ID=S2
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/57
APPROVED_PLAN_SHA=d6244a2aa2deb67699f8ee6c3aecf23e40fb2ff9 (merge commit)
BRANCH=test/imp-read-01-shared-read-1-test-cases
START_SHA=52695b5749c41527e6d523999e22e1c4b4d0485b
END_SHA=3f8e60291c4d0afeadb83d7eb736963ecb8d2e39 (code; the closeout records follow it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/58
PR_STATE=OPEN, Draft, at 52695b5749c41527e6d523999e22e1c4b4d0485b
MAJOR_TOPICS_DONE=publication as a Draft; review; both findings; regression; receipt
MAJOR_TOPICS_OPEN=publication of the closeout; Owner merge
WORK_COMPLETED=clarification of B-09 and B-10
EXACT_FILES_CHANGED=web/tests/read-1-cases.test.ts; web/tests/read-1-cases/README.md and catalogue.json; records: review record, this report, summary, receipt, task note, backlog, project index, both logs
TEST_COMMANDS_AND_RESULTS=see below
NEGATIVE_CONTROLS=the new checks failed on the old catalogue; T17-06 is part of the suite
DATA_RIGHTS_VERIFICATION=invented data only; no data taken in
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=2026-12-25_020922_IMP-READ-01_Shared_READ-1_Test_Cases
KNOWN_LIMITATIONS=see below
BLOCKERS=publication authorization; Owner merge
NEXT_RECOMMENDED_AGENT=NOT APPLICABLE until the merge
NEXT_EXACT_ACTION=publish the closeout in #58 and set it Ready for Review
OWNER_ACTION_REQUIRED=publication authorization; merge
```

**Tools:** Git, GitHub CLI, Node, Docker, Playwright with Chrome and Edge, Python. Nothing installed. No Codex, no Gemini, no other agent.

## Publication

2026-12-24T18:52:01Z, Human Owner: "Publish IMP-READ-01". New branch at `52695b5749c41527e6d523999e22e1c4b4d0485b`, new Draft [#58](https://github.com/kraveerachat/DoomParfum-By-TK/pull/58). Read back as prepared. The authorization has ended.

## Review

[[2026-12-25_IMP-READ-01_Non_Author_Review]]: ChatGPT (GPT-6.2 by its own statement), existing conversation, for exactly `f987810a3d092468ea642d1b538916c7c8796b4a` and `52695b5749c41527e6d523999e22e1c4b4d0485b`. **ACCEPT WITH FINDINGS:** no BLOCKER, HIGH or MEDIUM, two LOW. The reviewer computed 70 of 70 hashes and 10 of 10 searches again and read the cases against READ-1. It ran no test suite and no build.

| Finding | Checked by the author | Done |
|---|---|---|
| R1-01, B-10 | Confirmed. Both refusals used the token of step 1. Run in order, the second would come from the old token, not from the other search text | Each scenario has its own token: steps 1 and 2, steps 3 and 4. The README says from when `wait_seconds` counts. The test checks the four steps |
| R1-02, B-09 | Confirmed. The records have no notes, so an empty result cannot show that notes are not searched | Said in the case, the README and the title of the test. The real check belongs to U06 |

**Difference to the reviewed commit:** three files. All 70 answers, `cases.json` and every expected result are the same. **The reviewer has not seen this difference.** It asked for narrow clarifications and did not ask for a second reading.

## Checks

| Check, all by the author on `3f8e602` | Result |
|---|---|
| Unit tests, 10 of them new with this task | 225 of 225, 0 skipped |
| Type check; lint with 0 warnings allowed | Pass; pass |
| Container builds, tests inside | `mock` pass, `sha256:d729ceca57706a5f134e5ce7aee1ccb5a475854998f34c50791711be1960ee57`; `live` pass, `sha256:6174dd6b95baddc9334e741fedfa0346f0e63f68a908a5c730194b5bda384a34` |
| Browser tests against the `mock` container | Chrome 329 of 330, then 330 of 330 in a second run (one timing failure of an existing test, explained in the S2 report); Edge 330 of 330 |
| `live` container, six pages | Unavailable view, no mock text |
| Text of the folder in the finished website | None in both images; `scan:output` without a violation |
| `python database/validate_docs.py` | 38 messages, second mode 37. All are old: 36 links in the index, backlog and logs to files that do not exist, and the notes about stale test evidence of the database tool. None comes from this task; **not a clean result** |
| `git diff --check` | Trailing spaces in exactly six answers: C-08, D-05, E-11, P-08, X-03, Y-11. They are the content of the case |

Before the change of the catalogue the two new checks failed, as intended (8 of 10).

## The one failed browser test

First Chrome run on the final code, beside an Edge run: `access.spec.ts`, "A08 reflow, 375x812 and 44px targets" failed on `/about`. Five links of the contents list measured 0 by 0.

- **Cause:** a race in the existing test. The list is visible until the page marks itself ready, a few frames after it starts to work, and then folds. The test chooses the visible links first and measures them a moment later. If the list folds in between, the links have no size.
- **Not caused by this task:** `web/src/` is the same as on `main`, and the two `mock` builds differ only in build numbers and generated keys. Under high load (12 workers) the test also failed on the first build, 1 of 40, and on the final build, 2 of 40. With 4 workers both passed 40 of 40.
- **Second full Chrome run on the final code, alone:** 330 of 330.
- **OPEN, LOW:** the test should choose and measure in one step, or wait for the ready mark. Existing tests are not allowed to change in this task, so it is only recorded here.

## Limits

- The behaviour of B-01, B-02, B-03, B-10, B-11 and B-12 is **NOT TESTED.** It belongs to U06, and so does the search in notes (B-09).
- All test runs are the author's. The repository has no CI.
- NOT RUN: database tests (nothing changed there), any security review (not needed by the plan), any check with real data.
