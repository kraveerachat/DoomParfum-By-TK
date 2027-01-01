---
id: IMP-WEB-05-S8-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05 S8: frontend sprint, `main` taken in, one listening packet, handoff for the live pages (PUBLIC_SAFE)

2026-12-26. Claude Code in VS Code, author. Start `c0cb04c491205a5772e3baf62c00e84a3832d961`. LOCAL_ONLY. **Result: PARTIAL,** state ACCEPTANCE PENDING, no receipt.

The Owner gave one instruction for the whole topic "Frontend Draft V1" (workflow §4.8). Record task: IMP-WEB-05. **It is the only frontend task that may be worked on now,** so this report has one task part.

## 1. In short

| Question | Answer |
|---|---|
| Is Frontend Draft V1 finished? | **No.** The version without data waits for a person who listens, the reviewer's second look and the merge |
| Is #56 in conflict? | **No.** GitHub says it can be merged. It is a Draft on purpose |
| Has the website code changed? | **No** |
| What is new? | `main` with #61 and #62 taken in; one listening packet in both languages; all 14 criteria in one table; a list of 12 points for the read service and the live pages; [[Frontend_Draft_V1_Task_Map]] |
| Next frontend task | U07-B, BLOCKED |

## 2. `main` taken in: `5780f9a55d9bdb0065f09314117d647c8075f030`

| Item | Found on 2026-12-26 |
|---|---|
| `main` | `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. New since S7: #61 and #62, both merged by the Owner. MC-2 is in force |
| #56 | Open, Draft, head `c0cb04c`, **can be merged, no conflict.** No review, comment, check or auto-merge |
| "Not mergeable" | **Not reproducible.** GitHub, two interfaces, and a trial merge with the new `main` agree. The Draft state still blocks the merge button. A short moment of new calculation after #62 is possible, but not proven |
| S7 | Its records say LOCAL_ONLY. **It was published on 2026-12-25** as `c0cb04c`; that is the head of #56 |

The merge had no conflict. A count of all lines in the five shared documents shows none lost and none added. **The website is the same:** the tree of `web/` is `13399ad81ae9ee1e080f52e5d25e9b3a7adb1020` before and after. Both commands must print nothing:

```text
git diff --stat fd74235 5780f9a -- web ":!web/tests/read-1-cases" ":!web/tests/read-1-cases.test.ts"
git diff --stat 6816fd1 5780f9a -- web/tests/read-1-cases web/tests/read-1-cases.test.ts
```

## 3. IMP-WEB-05: the 14 criteria

**12 of 14 are met, as before.** One row for each criterion: [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]].

| Open | Missing |
|---|---|
| U7A-09, condition 5 | S-8, English and Thai |
| U7A-11 | S-1 to S-7, English and Thai |

**No listening result exists.** Looked for in the sheet, in the local checklist of the Desktop session and in #56: all empty. Nothing was filled in.

**One packet for the listener:** [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]] was written again. It has the keys, run 1 in English, run 2 with instructions in Thai, what should be heard, and one place for all answers. It replaces the older version and the local checklist. New in it: S-6 now names the sentence that the plan asks for and that the older version left out. A script found all quoted words on the running pages, except the names of the three windows, which appear only when they are open. **That is not a listening result.**

## 4. For the read service and the live pages

The part of the website that will meet the read service was read, and the unchanged pages were given invented answers in a throw-away copy. The result is one page for the core workstream: [[2026-12-26_U07-B_Frontend_Open_Points]].

- **Ready:** the form of the data. A record with only a name and a brand is shown honestly in both languages.
- **For the plan of U06, now (4 points):** a malformed reference goes to the service; error codes stay apart; a place for session, publication handle and cancelling; no second removal of spaces in a search.
- **For U07-B (8 points),** among them: only one credit is shown on a page, the links to source and licence are not shown, and every list card says "Mock".
- **One statement on `main` is not right:** the table "What can be reused" ([[DPT-PLAN-015_U04_U07_Task_Proposals]], section 5) says that `read/contract.ts` and `read/reader.ts` need no change. The core workstream decides about the correction; the page was not changed here.

**Nothing was built.** No adapter, no sign-in, no live data.

## 5. The unstable browser test (A08), LOW

IMP-READ-01 found the cause ([[2026-12-25_IMP-READ-01_S2_Report]]). Here a correction was tried in a copy with an own container: the helper `settled()` waits for the ready mark of the page before it measures.

| Test "A08, 375x812", 40 runs each, Chrome | Before | With the correction |
|---|---|---|
| Normal | 40 passed | 40 passed |
| With artificial delays of up to 120 ms | **4 failed,** with the known message | 40 passed |

```diff
--- a/web/e2e/helpers.ts
+++ b/web/e2e/helpers.ts
@@ settled()
+  // The page folds its narrow-screen parts only with this mark, a few frames after hydration.
+  await page.waitForFunction(() => document.documentElement.hasAttribute("data-ready"));
   await page.evaluate(() => document.fonts.ready);
```

**Not applied.** The plan forbids adapting a V1.2 test for such a reason, and the reviewed code would change. It stays OPEN for the next task that may change the browser tests.

## 6. Other frontend tasks

[[Frontend_Draft_V1_Task_Map]] has all tasks with class, state, plan, dependencies and next step. **No other frontend task may be built now.** U07-B waits for U03, U06, H-1, H-2, UP-G1, the permission to show and an own merged plan. MC-2 changes only the edge from U06. The live 404 waits for H-1 and H-2. Version 2 is deferred by the Owner. No task ID, branch or PR was created.

## 7. Checks

| Check | Result |
|---|---|
| Website code against the reviewed code | Equal, section 2 |
| Running sites on 3000, 3100, 3101 | Healthy before and after, not restarted |
| Words of the listening packet on the pages | All found, see section 3 |
| Invented answers through the unchanged pages | Section 4. Throw-away copy, not in the repository |
| A08, 160 runs | Section 5 |
| Documentation validator | **Not clean,** 57 messages (`IMP-P1-01`) and 56 (`IMP-P1-02`), the same list before and after these records; none names a file of this task |
| `git diff --check`, search for private data in the new text | Clean |

**NOT RUN, on purpose:** unit tests, builds, browser suites and the search in the images. `web/` is byte for byte the same as in S7 (233 of 233 unit tests in each of three builds).

**NOT RUN:** S-1 to S-8 in both languages, a real phone, Firefox, Safari, a second screen reader, any security review.

## 8. Changes, branch and pull requests

| Item | Value |
|---|---|
| Source and tests | **None** |
| New documents | This report, its summary, [[Frontend_Draft_V1_Task_Map]], [[2026-12-26_U07-B_Frontend_Open_Points]] |
| Changed documents | Listening packet, checklist, task note, Project_Index, Project_Status, Backlog, Agent_Run_Log, Change_Log |
| Branch | `feat/imp-web-05-pages-without-mock-data`, no other branch or worktree created |
| Commits | `5780f9a55d9bdb0065f09314117d647c8075f030` (merge of `main`) and the commit with this report |
| PR | Existing: [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56). New: none. #43, #44 and #8 not touched |

## 9. Tools

Git, GitHub CLI (reading only), Docker (one own test container `doomparfum-s8-a08` on port 3190, stopped and removed; an image of S7 was used, none was built), Node.js, Playwright with Chrome, curl, Python. No design tool: no user interface was changed. Installed: nothing.

```text
PROJECT=DoomParfum By TK   TASK_ID=IMP-WEB-05   TASK_TYPE=IMPLEMENTATION   SESSION_ID=S8   AGENT=Claude Code
APPROVED_PLAN_PR=#55   APPROVED_PLAN_SHA=c90600ff07617132afad9e1c05c135057b57896c
BRANCH=feat/imp-web-05-pages-without-mock-data
START_SHA=c0cb04c491205a5772e3baf62c00e84a3832d961   MERGE_SHA=5780f9a55d9bdb0065f09314117d647c8075f030   END_SHA=the commit with this report
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/56   PR_STATE=OPEN, DRAFT, head c0cb04c, no conflict
MAJOR_TOPICS_DONE=main 6816fd1 taken in; one listening packet; 14 criteria in one table; points for the read service; task map; correction for A08 tested
MAJOR_TOPICS_OPEN=U7A-09, U7A-11, second look of the reviewer, receipt
EXACT_FILES_CHANGED=merge of main; the documents of section 8; web/ unchanged
NEGATIVE_CONTROLS=A08 without the correction fails 4 of 40 with delays   DATA_RIGHTS_VERIFICATION=NOT APPLICABLE (no real data)
PRODUCTION_MUTATION_PERFORMED=NO   OBSIDIAN_UPDATED=YES   FINAL_RECEIPT=NOT_YET_APPLICABLE
BLOCKERS=nobody has written down what was heard for S-1 to S-8
NEXT_RECOMMENDED_AGENT=none before the answers exist
NEXT_EXACT_ACTION=copy the listener's answers into the packet word for word, then the reviewer's second look
OWNER_ACTION_REQUIRED=the listening answers; a publication permission for this commit
```
