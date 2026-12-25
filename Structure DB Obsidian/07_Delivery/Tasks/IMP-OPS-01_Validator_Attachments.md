---
id: IMP-OPS-01
project: DoomParfum By TK
type: implementation_task
status: merged
owner: human-owner
updated: 2026-12-23
planning_pr: 52
implementation_pr: 53
tags: [doomparfum, operations, tooling, implementation]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-OPS-01: validator repair for images, fonts and wrong encodings

## Current Task

- **State:** implemented and tested by the author. A non-author source review gives ACCEPT WITH FINDINGS, and the Owner accepts the evidence as sufficient (**OPS1 = A**). Receipt: [[2026-12-23_031830_IMP-OPS-01_Validator_Attachments]]. **MERGED** by the Human Owner with PR [#53](https://github.com/kraveerachat/DoomParfum-By-TK/pull/53) on 2026-12-22T20:25:25Z, merge commit `12f829a4e07907031d65060aceaef2b9aa1fa5a4`.
- **Approved plan:** [[DPT-OPS-005_Validator_Binary_Files]], PR [#52](https://github.com/kraveerachat/DoomParfum-By-TK/pull/52), MERGED by the Human Owner on 2026-12-22T19:49:44Z, merge commit `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. The files on `main` equal the reviewed head `37065b0b4d9246a3ca33a524e9408b955e6a5afd`.
- **Branch:** `fix/imp-ops-01-validator-attachments`, starting SHA `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. Draft [#53](https://github.com/kraveerachat/DoomParfum-By-TK/pull/53), published at `71d73db973719ccc11dae1e851faaa621e5cef0c`. Final head `90a394b594bd90b5eaad45686657fcd77b491bc9`, published before the merge (S4).
- **Reviewed code:** `90556445657c183ac008e8d338f719fcb674c310`. Later commits add records only.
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
| 5. Limits stated in the PR | Met in the description of #53 |
| 6. A non-author reviewed the code at its exact SHA | Met by the source review below; accepted as sufficient by the Owner, OPS1 = A |

## Known limits

- **F1:** a changed file with non-English letters in its name is still skipped without a message.
- **F2:** a deleted documentation file still stops the tool. **This also affects every branch that does not contain the newest `main`:** a note that is new on `main` looks deleted from there. Today this is true for #48, #50 and #51. They need `main` merged in before the tool can check them.
- **F3:** a failed whitespace check still stops the tool.
- Only the beginning of an attachment is compared. Text visible in a picture or inside compressed data is not searched.
- No run of this tool is complete coverage while F1 to F3 are open.

**Not run:** database tests (outside the plan), independent review, other operating systems.

## Handoff for the independent code review

**For a reviewer who is not an author.** Used for the source review below. Steps 3 and 4 were not carried out by the reviewer.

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

## Non-author review and what it covers

[[2026-12-23_IMP-OPS-01_Non_Author_Source_Review]], 2026-12-23, by ChatGPT, a model of another family than the author. **Verdict: ACCEPT WITH FINDINGS, ordinary source review only.** No code correction is asked for. The reviewer states that it had given planning advice before and is not a fresh, isolated reviewer.

| Subject | Author evidence | Non-author evidence |
|---|---|---|
| Source code at `9055644` | – | **Read in full;** the seven parts of the approved diff give exactly the reviewed file |
| Behaviour of the new functions | Covered by the 27 cases | **10 of 10** separate checks of single functions |
| The 27 approved cases | 27 of 27 | Test source read; **not run** |
| Older offline tests | 51 of 51 | **Not run** |
| Both modes on whole branches | As in the table above | **Not run** |
| #48 with 44 screenshots | 44 of 44 | **Not run** |
| Database tests, security review, G-IND | Not run | Not run. **No security approval, no G-IND closure** |

**OBS-01, a disclosed limit that stays open:** no non-author has run the full test suite, because the reviewer had no local copy of the repository. It is a limit of the evidence, not a fault found in the code.

The author checked the facts of the report that can be compared: file hash, number of diff parts, number of tests and equality of the code at both SHAs are correct.

**Is a mandatory check still missing?** The merged plan asks for a non-author review of the code at its exact SHA. It does not ask that the reviewer runs the tests again. The review meets this wording, but it names its own limits and leaves the judgement to the Owner. So no further test is mandatory by itself, and the Owner decided OPS1.

### Owner decision OPS1: A

**Decided by the Human Owner on 2026-12-23.** The source review and the author's tests are sufficient under the acceptance conditions of the plan. The decision does not turn author tests into independent ones, and it is no security approval, no G-IND closure and no merge.

| Option | Meaning | Then |
|---|---|---|
| **A, chosen** | The source review together with the author's test evidence is enough for this tool. OBS-01 stays recorded | Receipt, publication, Owner's merge |
| **B** | First, somebody other than the author runs the 27 cases at `9055644`. The Owner can do this: one command, about one minute | The result is recorded; then as in A |

Reason for A: the change concerns only a checking tool, equals the approved diff, and one revert removes it. B gives stronger evidence at small cost.

```text
python -m unittest discover -s database/tests -p test_validate_docs.py
```

The one final receipt is [[2026-12-23_031830_IMP-OPS-01_Validator_Attachments]].

## Prepared: after the merge of #53

**Starts only when the Owner's merge is verified on GitHub.** Rehearsed on 2026-12-23 in throwaway clones, first with `71d73db` and again with the closeout content of session S3 in place of the new `main`. No branch was changed.

| PR | Head used | Files with additions on both sides | Result with the new tool, nothing left out |
|---|---|---|---|
| #48 | `b43d8be` | Backlog, two logs | 33 inherited messages, **44 of 44 screenshots**; `web/` tree still `2eb8ece7…` |
| #50 | `b7456f8` | Project Status, Backlog, Decision Log, two logs | 52 inherited messages |
| #51 | `fe4c757` | Backlog, two logs | 38 inherited messages |

In all three: no line lost, no new message, receipts, migrations and evidence unchanged. In the second mode each has the expected stale-evidence message.

| Step | PR | Work |
|---|---|---|
| 1 | All | Verify the merge and that `database/` on `main` equals `9055644`; merge `main` into each branch without a rebase; keep both sides of the logs |
| 2 | #48 | Regular check in both modes with all screenshots; confirm the `web/` tree; name the new head in the functional review handoff. The website and its texts stay as approved |
| 3 | #50 | Record the merge and the open decisions in the real-data readiness note. 43 DEFER, 3 UNKNOWN, 0 ACCEPT stay |
| 4 | #51 | Record the merge in the localized-404 session. The amendment r3 stays unchanged and unapproved |
| 5 | All | Checks, local commits, one publication packet with three exact SHAs. Pushing needs a new Owner authorization |

Not part of it: U01 to U13, #8, #43, #44, and every review that is still pending.

## Session Register

| Session | Purpose | State | Result | Evidence |
|---|---|---|---|---|
| S1 | Implementation, tests, check of #48, review handoff | CLOSED | Author checks met; published as Draft #53 | This note |
| S2 | Source review recorded and compared with the plan; continuation prepared | CLOSED | ACCEPTANCE PENDING on OPS1; LOCAL_ONLY | This note and [[2026-12-23_IMP-OPS-01_Non_Author_Source_Review]], SHA-256 `bf05c8a1a2a843bed063e9f514023c7110cf4b1e796bb652e3b20caf5dfc2017`, PUBLIC_SAFE |
| S3 | OPS1 recorded, receipt, closeout, publication packet | CLOSED | `agent_verified_human_review_pending`; LOCAL_ONLY | This note and [[2026-12-23_031830_IMP-OPS-01_Validator_Attachments]], SHA-256 `451143359770a2342289c135be1ab16dc1162ff6e34eba97d511c575f55fef5b`, PUBLIC_SAFE |
| S4 | Publication, merge and closeout, recorded on the branch of #50 | CLOSED | MERGED | This note |

This note is the full record of S1; there is no separate report. **Authority:** the Owner's instruction of 2026-12-23, phase 3. **Tools:** Git, Python `unittest`, GitHub CLI (reading only); nothing installed. **Checks on the records:** the new tool on this branch gives 52 diagnostics (`IMP-P1-01`), all on text that `main` already has, and 51 (`IMP-P1-02`): 50 inherited and the one expected message. None else is new; not a clean result. 0 secret candidates; `git diff --check` clean; privacy scan 0 hits.

No receipt yet: it follows after the independent review.

**S2.** Agent: Claude Code (author), 2026-12-23. Starting SHA `71d73db973719ccc11dae1e851faaa621e5cef0c`.

- **Publication event:** #53 created as a Draft at `71d73db973719ccc11dae1e851faaa621e5cef0c` by one Owner authorization, now ended. This supersedes "PR NOT CREATED" and "LOCAL_ONLY" for S1.
- **State read on GitHub, 2026-12-23:** #53 OPEN, Draft, no conflict, not merged, 0 reviews, 0 comments. The review came through the Owner. `main` `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`.
- **Code:** unchanged. The author's tests were not repeated.
- **Checks on the records:** regular validator 52 messages in the default mode and 51 in the second mode, the same numbers as in S1 and no new one; `git diff --check` without a finding; no secret found; receipts and migrations unchanged. This is not a clean result.
- **Not run:** independent execution of the tests, database tests, security review. **Tools:** Git, Python, GitHub CLI (reading only); nothing installed.

**S3.** Agent: Claude Code (author), 2026-12-23. Starting SHA `a6ed7c4bc4807772d6a9eb56fe2f84da357f5ee3`.

- **Authority:** the Owner's instruction "Approve OPS1 Option A". It allows local records and commits, no push and no merge.
- **State read on GitHub:** #53 OPEN, Draft, no conflict, not merged, head `71d73db973719ccc11dae1e851faaa621e5cef0c`. `main` `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`.
- **This supersedes** "ACCEPTANCE PENDING" and "No receipt yet" in S1 and S2.
- **Code:** unchanged since `90556445657c183ac008e8d338f719fcb674c310`. The 27 and 51 tests were not repeated.
- **Checks on the records:** regular validator 52 messages in the default mode and 51 in the second mode, none new; `git diff --check` without a finding; no secret found; earlier receipts and migrations unchanged. This is not a clean result. The rehearsal for #48, #50 and #51 was repeated with this content and gave the results in the table above.
- **Not run:** independent execution of the tests, database tests, security review. **Tools:** Git, Python, GitHub CLI (reading only); nothing installed.

**S4, after the merge.** Agent: Claude Code (author), 2026-12-23. Written in session S11 of [[DPT-PLAN-015_Real_Data_Readiness]], because the branch of #53 is closed.

- **Publication event:** #53 moved from `71d73db973719ccc11dae1e851faaa621e5cef0c` to `90a394b594bd90b5eaad45686657fcd77b491bc9` by one Owner authorization, now ended, and became Ready for Review at 2026-12-22T20:23:38Z. This supersedes "LOCAL_ONLY" for S2 and S3.
- **Merge event, read on GitHub:** MERGED by the Human Owner on 2026-12-22T20:25:25Z. Merge commit `12f829a4e07907031d65060aceaef2b9aa1fa5a4`, parents `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e` and `90a394b594bd90b5eaad45686657fcd77b491bc9`. The files on `main` equal those of the authorized head. 0 reviews and 0 comments on GitHub; the source review had come through the Owner.
- **Receipt:** unchanged, SHA-256 `451143359770a2342289c135be1ab16dc1162ff6e34eba97d511c575f55fef5b`.
- **Still open:** OBS-01 (nobody except the author ran the full tests) and the follow-ups F1 to F3. The merge does not close them.
- **Not done, on purpose:** no code change, no repeated test, no new review.
- **Follow-up:** `main` is merged into the local branches of #48, #50 and #51, as prepared above. On #48 the tool now checks all 44 screenshots.

## Next action

None for this task. F1 to F3 need their own small task, if the Owner wants them.
