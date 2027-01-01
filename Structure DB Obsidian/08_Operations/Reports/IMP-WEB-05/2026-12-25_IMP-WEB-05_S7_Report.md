---
id: IMP-WEB-05-S7-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, frontend, live-pages, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05 S7: new `main` taken in, three builds tested again, what the frontend waits for (PUBLIC_SAFE)

2026-12-25. Claude Code in VS Code, author. Start `24c88c73325c435abdfc43d0d75651e0b7ff645a`. LOCAL_ONLY. **Result: PARTIAL,** state ACCEPTANCE PENDING, no receipt.

## 1. State when the session began

| Item | Found on GitHub |
|---|---|
| `main` | `508fb9faa42fa40b7f7c298f759bf12926da48a1`. Merged by the Owner since the last merge into this branch: #57, #58, #50, #59, #60 |
| #56 | Open, Draft, head `fd7423578aa7b5c5f0f52ac1befb25940e84f667`, **in conflict with `main`**; no review, no comment |
| Other open PRs | #43, #44 (other workstream), #8. Not touched |

Two short notes of the Claude Desktop session about the state of `main` were read. They agree with GitHub, with one addition: they say that `main` changed no website file. That is right for #50, #59 and #60. #58 added 74 test files below `web/tests/`.

## 2. `main` taken in: `d389b19b34dbb3ea428d47b5addb50b9af590643`

- **Six documents had one conflict place each:** Project_Index, Project_Status, Backlog, Agent_Run_Log, Change_Log, Decision_Log. Both sides are kept. A count of all lines shows that none was lost or changed.
- **The reviewed website code is unchanged.** `web/src`, `web/public`, `web/scripts` and `web/e2e` have the same trees as at `fd74235`. The tree of `web/` as a whole is new, `13399ad81ae9ee1e080f52e5d25e9b3a7adb1020` instead of `dc41e49dced67d5789fb29ef44789946cad311ad`, only because of the 74 files of IMP-READ-01. They are byte for byte those of `main` and had their own review in #58.
- **The reviewer can repeat this.** Both commands must print nothing:

```text
git diff --stat fd74235 d389b19 -- web ":!web/tests/read-1-cases" ":!web/tests/read-1-cases.test.ts"
git diff --stat 508fb9f d389b19 -- web/tests/read-1-cases web/tests/read-1-cases.test.ts
```

- **No further conflict expected:** a trial merge with the local record branch of the other workstream and with #43 and #44 is clean.

## 3. Checks on the merged code

The tests of IMP-READ-01 and the changed settings of this task had never run together. So this was tested and not taken over.

| Check | Result |
|---|---|
| Type check, lint, unit tests, build, inside each of the three image builds, from an export of `d389b19` | exit 0; **233 of 233** unit tests in `mock`, `nodata` and `live`, 0 skipped (215 of V1.2, 8 of this task, 10 of IMP-READ-01) |
| Finished images against the images tested in S1 | The same files (1408, 1386, 1408). Four files differ, and in them only the keys that Next.js makes new in each build |
| Test data of IMP-READ-01 in an image | None found |
| `scripts/scan-output.ts`, both directions | `nodata`: 0 of 510 mock texts, 72 of 72 of its own. `mock` and `live`: 510 of 510, 0 of 72. No violation |
| Running sites on 3000, 3100, 3101 | Healthy before and after, not restarted; eight pages 200, a wrong address 404 |
| Documentation validator | **Not clean,** see the task note, session S7 |

**Browser tests: NOT RUN again.** The finished website is the one tested in S1, except for the keys named above. The results of S1 stay the evidence.

Test images, local: `doomparfum-web:imp-web-05-s7-mock`, `-nodata`, `-live`, `-builder`. The running sites do not use them.

## 4. The 14 criteria: 12 met, unchanged

| Result | Criteria |
|---|---|
| Passed in the author's tests, supported by the source review: 10 | U7A-01 to U7A-08, U7A-10, U7A-12 |
| Met with equal evidence, accepted by the Owner; the reviewer still confirms it: 1 | U7A-13 |
| Complete by the Owner's written confirmation: 1 | U7A-14 |
| **NOT RUN in full: 2** | U7A-09 (S-8), U7A-11 (S-1 to S-7) |

F-02 stays OPEN. Nobody has written down an observation for S-1 to S-8. The sheet is unchanged. In the checklist only the line about the tree of `web/` was corrected.

## 5. May another frontend task start with the new contracts? No

| New on `main` | What it changes for the website |
|---|---|
| Policy r4 for names and brands (U02-NB) | Nothing yet. It accepts no perfume and gives no right to show one |
| U03 in two steps | Stage D opens later work on U04, U05 and U06 with invented data. **It does not open U07-B.** No line of stage D is met |
| Storage plan (DPT-PLAN-018) with MC-1 | An exception for storing names and brands only (U04-NB). It names no page |
| Shared test cases (IMP-READ-01) | The website's reader passes them in all three builds, see section 6 |

The dependency matrix on `main` ([[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 4) says the same: apart from the acceptance of this task, no approved building task is free. **Next frontend task: U07-B, BLOCKED** by U03, U06, H-1, H-2, UP-G1 and the permission to show. It also needs its own merged implementation plan and approved texts for sign-in. The live 404 (IMP-WEB-04) waits for H-1 and H-2. No task, branch or PR was created.

## 6. For the core workstream: what the website expects from the read service

Read in the code of `d389b19` and in `web/tests/read-1-cases`. This is information. It asks for no change in U03 to U06 now.

| Point | State in the website |
|---|---|
| **Where the service connects** | One file, `web/src/server/reader.ts`. It needs a server-only adapter for the interface `ReadAdapter` (`catalogue`, `profile`) in `web/src/read/contract.ts`. No such adapter exists; `live` is closed |
| **What the website checks itself** | Form, limits and safe errors of READ-1. All 70 recorded answers give the listed result |
| **What the website lets through, so the service must prevent it** | D-01 wrong order, D-02 impossible date, D-03 a year written as `2016.0`, D-04 a source address without the two slashes, D-05 an error answer of 513 instead of at most 512 bytes. They are known since DPT-PLAN-017 |
| **What the website cannot see** | S-01: a required credit is missing. The service must send the field as `unavailable` |
| **Sign-in** | "Authentication required" (E-01) is shown as "temporarily unavailable" today, because there is no sign-in page. This is part of U07-B |
| **Only the service can show** | B-01 to B-03 and B-10 to B-12: paging, tokens, hidden records; and that notes are not searched (B-09) |

**Order until the first real page:** U03 stage D, U04, U05, U06; beside them H-1, H-2 and UP-G1; then U07-B. Real data also needs U01, U02, stage O and the permissions.

## 7. Not run

S-1 to S-8 in both languages, browser tests (see section 3), a real phone, Firefox, Safari, a second screen reader, any security review.

## 8. Tools

Git, GitHub CLI (reading only), Docker (test images under their own names), curl, Python. No design tool: no user interface was changed. Installed: nothing.

```text
PROJECT=DoomParfum By TK   TASK_ID=IMP-WEB-05   TASK_TYPE=IMPLEMENTATION   SESSION_ID=S7   AGENT=Claude Code
APPROVED_PLAN_PR=#55   APPROVED_PLAN_SHA=c90600ff07617132afad9e1c05c135057b57896c
BRANCH=feat/imp-web-05-pages-without-mock-data
START_SHA=24c88c73325c435abdfc43d0d75651e0b7ff645a   MERGE_SHA=d389b19b34dbb3ea428d47b5addb50b9af590643   END_SHA=the commit with this report
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/56   PR_STATE=OPEN, DRAFT, head fd74235, in conflict until this branch is published
MAJOR_TOPICS_DONE=main 508fb9f taken in; three builds tested; other frontend work checked; points for the core workstream
MAJOR_TOPICS_OPEN=U7A-09, U7A-11, second look of the reviewer, receipt
EXACT_FILES_CHANGED=merge of main; records of this task, checklist, status, index, two logs; web/src unchanged
NEGATIVE_CONTROLS=NOT APPLICABLE   DATA_RIGHTS_VERIFICATION=NOT APPLICABLE (no real data)
PRODUCTION_MUTATION_PERFORMED=NO   OBSIDIAN_UPDATED=YES   FINAL_RECEIPT=NOT_YET_APPLICABLE
BLOCKERS=nobody has written down what was heard for S-1 to S-8
NEXT_RECOMMENDED_AGENT=none before the answers exist
NEXT_EXACT_ACTION=copy the listener's answers into the sheet word for word, then the reviewer's second look
OWNER_ACTION_REQUIRED=the listening answers; a publication permission, which also removes the conflict of #56
```
