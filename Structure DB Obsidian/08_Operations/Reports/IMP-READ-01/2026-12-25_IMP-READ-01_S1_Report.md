---
id: IMP-READ-01-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, implementation, read-contract, test-cases, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-READ-01 S1: shared READ-1 test cases built (PUBLIC_SAFE)

2026-12-25. Claude Code, author.

```text
PROJECT=DoomParfum By TK
TASK_ID=IMP-READ-01
TASK_TYPE=IMPLEMENTATION, test files only (class B)
SESSION_ID=S1
AGENT=Claude Code (author)
APPROVED_PLAN_PR=https://github.com/kraveerachat/DoomParfum-By-TK/pull/57
APPROVED_PLAN_SHA=d6244a2aa2deb67699f8ee6c3aecf23e40fb2ff9 (merge commit)
BRANCH=test/imp-read-01-shared-read-1-test-cases
START_SHA=d6244a2aa2deb67699f8ee6c3aecf23e40fb2ff9
END_SHA=f987810a3d092468ea642d1b538916c7c8796b4a (code; the records follow it)
PR_URL=NOT CREATED
PR_STATE=NOT CREATED
MAJOR_TOPICS_DONE=70 answers, catalogue with 12 behaviour cases, test, regression, container builds
MAJOR_TOPICS_OPEN=non-author review; publication
WORK_COMPLETED=all building work of DPT-PLAN-017 r3
EXACT_FILES_CHANGED=web/tests/read-1-cases.test.ts; web/tests/read-1-cases/ (README.md, cases.json, catalogue.json, 70 files in answers/); records: task note, this report, summary, review handoff, backlog, project index, both logs
TEST_COMMANDS_AND_RESULTS=see below
NEGATIVE_CONTROLS=see below
DATA_RIGHTS_VERIFICATION=invented data only; no data taken in
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=see below
BLOCKERS=publication authorization; non-author review
NEXT_RECOMMENDED_AGENT=a non-author reviewer
NEXT_EXACT_ACTION=publish the branch as a Draft PR, then review with IMP-READ-01_Review_Handoff
OWNER_ACTION_REQUIRED=publication authorization; later the merge
```

**Tools:** Git, Node 24.22.3, npm 11.19.1, Docker 29.10.2, Playwright with Chrome and Edge, Python. Installed: the packages of the existing lock file in the worktree, without install scripts. No Codex, no Gemini, no other agent.

`web/` tree `399ac3d3b1d76b199c8a022314fae2af6c036224`. `web/src/` tree `ad711843e29fad44e329493f7343bd46c32a202a`, the same as on `main`.

## Acceptance criteria, evidence of the author

| ID | Result | Evidence |
|---|---|---|
| T17-01 | PASS | 70 answers, 12 behaviour cases; sizes, hashes, unique numbers, nothing unlisted |
| T17-02 | PASS | 70 of 70 public results as listed. The listed request reaches the adapter exactly once each time |
| T17-03 | PASS | The three results are apart; exactly D-01 to D-05 are differences |
| T17-04 | PASS | 10 of 10 searches of B-04 to B-09 |
| T17-05 | PASS | Page states `empty`, `no-results`, `expired`, `unavailable`; a missing record gives the public result `unavailable`. The 404 page belongs to the existing browser tests |
| T17-06 | PASS | See the negative controls |
| T17-07 | PASS | No listed real house; every address on `example.test` |
| T17-08 | PASS | See the next table |
| T17-09 | PASS | Both finished images: 0 of 1,408 files contain text of the folder; a control text is found. `scan:output` without a violation |
| T17-10 | PASS | Only allowed files; `web/src/`, existing tests, build and package files unchanged |
| T17-11 | PASS for completeness | **The behaviour of B-01, B-02, B-03, B-10, B-11 and B-12 is NOT TESTED** and belongs to U06 |

## Checks

| Check | Result |
|---|---|
| Unit tests before the work, unchanged code | 215 of 215 |
| New test before the files existed | 0 of 10, as intended |
| All unit tests | 225 of 225, 0 skipped; the 10 new ones included |
| Type check; lint with 0 warnings allowed | Pass; pass |
| Container build `mock`, with the tests inside | Pass, 225 of 225; `sha256:6df73e6dc0b8ad0ae0f6027a8c976532f6165499e22e42471a2dfb8571f25163` |
| Container build `live`, with the tests inside | Pass, 225 of 225; `sha256:84d7673fecc614de43efea6610e6d4c6f004ba2165686ab15848121de3e216dd` |
| `live` build, six pages | Unavailable view, no mock text |
| Browser tests, Chrome | 330 of 330 |
| Browser tests, Edge | 330 of 330 |
| Reason of each refusal (one-off, not in the repository) | Each of the 37 refused answers is refused at the place that its title names; D-01 to D-05 are accepted by the website |
| Built cases beside the plan's tables (one-off) | All 82 compared: basis, place, request and result as planned |
| Second reader, Python (one-off) | Sizes and hashes of all 70 right; only X-20 is no JSON; only X-19 has a double key; 10 of 10 searches |
| `python database/validate_docs.py` | 38 messages, second mode 37. All are old: 36 links in the index, backlog and logs to files that do not exist, and the notes about stale test evidence of the database tool. None comes from a new file or a new entry; **not a clean result** |
| `git diff --check` | Reports trailing spaces in exactly six files: C-08, D-05, E-11, P-08, X-03, Y-11. The spaces fill these answers up to a size limit and are the content of the case |

**Negative controls,** with really changed files in a throw-away copy: one changed byte, one wrong expected result, one unlisted file. The test failed each time and passed again afterwards. A fourth one: a website that refuses `2016.0` makes D-03 fail, so a stricter website will be noticed.

**Test containers:** three own ones, only on `127.0.0.1`, ports 3110 to 3112, removed afterwards. The containers of the demo and of IMP-WEB-05 were not touched.

## Limits

- The author also wrote the website's validator and the plan. The agreement of the tests does not show that the cases fit READ-1. A non-author has to read them against the contract.
- No service exists yet, so nothing here says anything about U06.
- NOT RUN: database tests (nothing changed there), any security review (not needed by the plan), any check with real data.
