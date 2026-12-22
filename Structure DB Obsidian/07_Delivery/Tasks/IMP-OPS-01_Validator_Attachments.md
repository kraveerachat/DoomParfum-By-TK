---
id: IMP-OPS-01
project: DoomParfum By TK
type: implementation_task
status: acceptance-pending
owner: human-owner
updated: 2026-12-23
planning_pr: 52
implementation_pr: null
tags: [doomparfum, operations, tooling, implementation]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-OPS-01: validator repair for images, fonts and wrong encodings

## Current Task

- **State:** implemented and tested by the author. **ACCEPTANCE PENDING:** an independent code review is missing.
- **Approved plan:** [[DPT-OPS-005_Validator_Binary_Files]], PR [#52](https://github.com/kraveerachat/DoomParfum-By-TK/pull/52), MERGED by the Human Owner on 2026-12-22T19:49:44Z, merge commit `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. The files on `main` equal the reviewed head `37065b0b4d9246a3ca33a524e9408b955e6a5afd`.
- **Branch:** `fix/imp-ops-01-validator-attachments`, starting SHA `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. PR NOT CREATED. LOCAL_ONLY.
- **Code to review:** `90556445657c183ac008e8d338f719fcb674c310`. Later commits add records only.
- Type: IMPLEMENTATION, class B. Agent: Claude Code. ID checked again at the start: not used before.
- Production mutation: NO.

## Goal, scope and limits of the task

`database/validate_docs.py` stopped at the first image, font or wrongly encoded file and printed no result. It now gives a full report.

- **In:** `database/validate_docs.py`, `database/tests/test_validate_docs.py` (new), records.
- **Out:** follow-up items F1 to F3 of the plan, inherited messages, evidence files, migrations, receipts, `web/`, `service/`, and all other PRs.

## What changed

The diff of the plan was applied without a change; its added and removed lines are identical (diff SHA-256 `2c68701645771341cfd9d10c5455adc4dea72acdb5cbfcb4e6a667243ec69cb3`).

| File | Blob |
|---|---|
| `database/validate_docs.py` | `23ed91774ea9a72bfbe1be8568305ef2153e1d48` |
| `database/tests/test_validate_docs.py` | `f83507fdb5c5117ca873bc49b5915b1973b9a968` |

The tests work in a temporary clone of `origin/main` and change no file of the working copy.

## Test evidence

Author evidence, 2026-12-23, Windows 11, Python 3.11. No CI exists.

| Check | Command or method | Result |
|---|---|---|
| **Before the change** | `python -m unittest discover -s database/tests -p test_validate_docs.py -v` | 7 pass, **20 fail** as planned: all cases for attachments, wrong types and wrong encodings. Exit 1 |
| **After the change** | The same command | **27 of 27.** Exit 0 |
| The commit in a clean clone | The same command at `9055644` | 27 of 27 |
| Offline tests without a database | `test_research_audit`, `ImageOfflineTests`, `AdapterOfflineTests` | 51 of 51 |
| Offline Scento tests | `ScentoOfflineTests`, `test_scento_preview` | 3 pass; **two classes cannot start** because the licensed source folder is not at the fixed path in the tests. The same on unchanged `main`; they do not use the validator |

**Old tool against new tool,** in throwaway clones:

| Branch | Mode | Old | New | Difference |
|---|---|---|---|---|
| #51 `fe4c757`, no attachments | `IMP-P1-01` | 38 | 38 | None |
| | `IMP-P1-02` | 36 | 37 | The one expected message |
| #50 `b7456f8`, no attachments | `IMP-P1-01` | 52 | 52 | None |
| | `IMP-P1-02` | 50 | 51 | The one expected message |
| **#48 `b43d8be`** against the `main` it contains | `IMP-P1-01` | Stops. 33 with images left out | **33** | None. **44 of 44 screenshots searched** |
| | `IMP-P1-02` | Stops. 31 with images left out | 32 | The one expected message |
| **#48 with the new `main` merged in** | Both | As above | 33 and 32 | As above; `web/` tree still `2eb8ece744bb2575c8c3457dee821047e7844338` |

- The expected message is `Stale test source evidence: database/validate_docs.py`. It is correct: the recorded database tests ran with the older tool. It was not silenced.
- **#48 is still not clean:** its 33 messages are all inherited from text on `main`. None is new, and there is no secret candidate.
- #48 itself was not changed.

| Acceptance condition of the plan | State |
|---|---|
| 1. 27 of 27 cases | Met |
| 2. Default mode unchanged without attachments | Met |
| 3. Second mode: only the one named message | Met |
| 4. #48 complete, 44 screenshots, no new message | Met |
| 5. Limits stated in the PR | Prepared here; the PR does not exist yet |
| 6. Independent code review | **OPEN** |

## Known limits

- **F1:** a changed file with non-English letters in its name is still skipped without a message.
- **F2:** a deleted documentation file still stops the tool. **This also affects every branch that does not contain the newest `main`:** a note that is new on `main` looks deleted from there. Today this is true for #48, #50 and #51. They need `main` merged in before the tool can check them.
- **F3:** a failed whitespace check still stops the tool.
- Only the beginning of an attachment is compared. Text visible in a picture or inside compressed data is not searched.
- No run of this tool is complete coverage while F1 to F3 are open.

**Not run:** database tests (outside the plan), independent review, other operating systems.

## Handoff for the independent code review

**For a reviewer who is not an author.** Not commissioned yet.

1. Check out `90556445657c183ac008e8d338f719fcb674c310` and compare it with `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. Only two files under `database/` may differ.
2. Read the plan, sections "Proposed change", "Limits" and "Implementation task IMP-OPS-01".
3. Run the test command above. It needs Git and PyYAML, and takes about one minute.
4. For #48: clone, merge `main`, copy the tool in, and run it in both modes.
5. Look closely at these points:

| Question | Where |
|---|---|
| Can any file now pass without a message that was reported before? | `scannable`, `read_text` |
| Are secrets still found in images, in wrongly encoded text and in files with a wrong ending? | `scannable`; tests 11, 14, 21, 22 |
| Can the replacement of wrong bytes hide a broken link, a missing field or a changed table? | `read_text`; tests 21 to 26 |
| Does unreadable JSON always lead to an error, never to a silent pass? | `read_json`; test 27 |
| Do the tests prove what they say, and leave the working copy untouched? | `setUpClass`, `compare` |

**Answer:** exact SHA, date, statement of independence, findings with severity and steps, and one verdict: ACCEPT, ACCEPT WITH FINDINGS or CHANGES REQUIRED. This is a code review, not the deferred security review.

**Rollback:** revert `90556445657c183ac008e8d338f719fcb674c310`. No data, database or website effect.

## Session Register

| Session | Purpose | State | Result | Evidence |
|---|---|---|---|---|
| S1 | Implementation, tests, check of #48, review handoff | CLOSED | Author checks met; ACCEPTANCE PENDING; LOCAL_ONLY | This note |

This note is the full record of S1; there is no separate report. **Authority:** the Owner's instruction of 2026-12-23, phase 3. **Tools:** Git, Python `unittest`, GitHub CLI (reading only); nothing installed. **Checks on the records:** the new tool on this branch gives 52 diagnostics (`IMP-P1-01`), all on text that `main` already has, and 51 (`IMP-P1-02`): 50 inherited and the one expected message. None else is new; not a clean result. 0 secret candidates; `git diff --check` clean; privacy scan 0 hits.

No receipt yet: it follows after the independent review.

## Next action

1. The Owner authorizes the push of this branch and one Draft PR.
2. A non-author reviews `9055644`.
3. Findings are corrected on this branch, then the receipt, then the Owner's merge.
4. After that merge, #48 takes in `main` and is checked in full.
