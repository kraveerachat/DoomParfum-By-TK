---
id: DPT-PLAN-016-ENTRY
project: DoomParfum By TK
type: implementation_handoff
status: waiting-for-merge
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, frontend, live-pages, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Start of the building task for U07-A (proposed IMP-WEB-05)

For the agent that will build it. **Not permitted yet.** The plan counts; this page only says how to start: [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]], revision 3. **The instruction to start with is section 10.** This version replaces those of sessions S3 to S5.

## 1. Check before the first change

| Check | Must be |
|---|---|
| PR #55 on GitHub | MERGED by the Owner, with one receipt |
| Reviews of the plan | **Done 2026-12-23:** r3 READY; P16-A01 to P16-A04 closed. [[2026-12-23_PR54_PR55_Successor_Planning_Review]] |
| Revision of the plan on `main` | r3, SHA-256 `5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75`, as in the receipt |
| `git rev-parse origin/main:web` | `2eb8ece744bb2575c8c3457dee821047e7844338`. If not, read what changed first |
| Task | IMP-WEB-05 still free; own note, worktree and Draft PR |
| Branch | `feat/imp-web-05-pages-without-mock-data`, from the `main` that contains the plan |

If one line is not met: **stop.** Merging the plan permits this local preview only: no real data, no live build, no publication on the internet. **Not needed:** U01, U02, U03, H-1, H-2, UP-G1, policy r3, A1, and the merge of #54 or #50.

## 2. What must stay as it is

| Item | Value |
|---|---|
| V1.2 tests | 215 unit tests; 330 browser tests each in Chrome and Edge; all passed |
| V1.2 receipt | `2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2.md`, SHA-256 of the file in Git `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80` |
| **Running demo** | Container `doomparfum-web`, image `doomparfum-web:preview`, port 3000. ID `sha256:ba6c6701a90d52b75db49beb4b95f0278b1a34b37cae6eef2e99332f0849c1b3`. **`docker compose up` in a new worktree would replace it.** Neither `compose.yaml` nor `compose.dev.yaml` is started while the demo is up |
| 44 approved texts | Word for word; section 12 of the plan |

**Names and ports, so that nothing collides**

| Use | Port | Container, image |
|---|---|---|
| Accepted V1.2 demo | 3000 | As above, not touched |
| **No-data preview, for the Owner** | **3100** | `doomparfum-web-nodata`, `doomparfum-web:nodata`, own Compose file with its own project name |
| Test of a changed mock | 3101 | `doomparfum-web-05-mock` |
| Test of the closed live build | 3102 | `doomparfum-web-05-live` |

The search form accepts any port of this computer, and all browser tests follow `E2E_ORIGIN`, so these ports need no change in the code. Inside the container the website keeps port 3000; the health check needs it. Checked on 2026-12-23: 3100, 3101 and 3102 are free.

**Two limits found in the code**

- **Hot reload works on port 3000 only,** because the protection header names that address. The preview is therefore always a finished build. The header is not changed for this.
- **The `Dockerfile` cannot be told yet which build to make.** Step 1 adds that. All unit tests also run inside each build, so the tests must know which build they are in.

## 3. First commands: the starting point

In the new worktree, in `web/`, in Git Bash. The first line is needed there, because Node.js is installed but not on the search path. Type check, lint and unit tests run inside the Docker build.

```text
export PATH="/c/Program Files/nodejs:$PATH"
npm ci --ignore-scripts
docker tag doomparfum-web:preview doomparfum-web:rollback-1f54af8
docker build --no-cache-filter builder --target runner -t doomparfum-web:imp-web-05-baseline .
docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 \
  --read-only --tmpfs /tmp:size=16m,mode=1777 --cap-drop ALL \
  --security-opt no-new-privileges:true --pids-limit 128 --memory 512m \
  doomparfum-web:imp-web-05-baseline
E2E_ORIGIN=http://localhost:3101 E2E_CHANNEL=chrome npx playwright test
E2E_ORIGIN=http://localhost:3101 E2E_CHANNEL=msedge npx playwright test
docker stop doomparfum-web-05-mock
```

**Tried on 2026-12-23** with a clean export of `main` `902cf08`, without the `docker tag` line: **215 of 215** unit tests, **330 of 330** browser tests in Chrome and **330 of 330** in Edge, type check, lint and production build passed; the same numbers as in the V1.2 receipt. An author's test, not an independent one. **It is repeated at the start,** and other numbers stop the task.

## 4. Order of work

Steps 1 and 2 come first because they can stop the task.

| Step | Work | Criteria | Finished when |
|---|---|---|---|
| **1** | Third value of `DPT_UI_MODE`; empty source; `live` untouched; the preview starts on port 3100 | U7A-06, -07, -13 | Three builds work, a wrong value stops, `live` shows its one message, the demo still runs |
| **2** | Two risks on a page without design: the 404 under the five conditions; the search of the finished builds in both directions | U7A-04, U7A-05 | Mock content only in `mock`, preview content only in `nodata`, and both counter-checks find something. If the 404 fails: stop rule, plan section 3.1 |
| **3** | Separate text lists and **PN-1**, also on the 404 and the failed pages | U7A-02 | Texts equal sections 5.6 and 12, compared by a test |
| **4** | Home, Catalogue, Notes, About, search states | U7A-01, -03, -12 | Both languages; cases N-1 to N-7 without JavaScript |
| **5** | Leave out 14 drawings | U7A-05 | The four used drawings are left |
| **6** | WEB-01 and the two missing tests, in the mock | U7A-09, U7A-10 | Four conditions tested |
| **7** | Complete V1.2 tests, accessibility, screenshots; **a person carries out S-1 to S-8** | U7A-08, -09, -11 | Chrome and Edge; every changed test has its reason; the words heard are recorded |
| **8** | The Owner looks and says whether phone size is enough; functional review; records; receipt | U7A-14 | Answers in writing |

## 5. Facts for the texts

- 37 of the 44 texts are used here, and PN-1. Not used: LT-17, -23, -36, -37, -40, -43, -44.
- Six used texts have no place in the code yet: LT-08, -09, -11, -12, -13, -14. PN-1 has none either.
- **Four texts are partly equal to a V1.2 text** and would give false alarms in the search for mock texts: LT-21, LT-30 and LT-44 in Thai, LT-34 in both languages. The search leaves out equal texts (plan, section 8, point 2).
- **Two mock sentences are not in the text files** but in `src/app/global-error.tsx`.
- **P16-DN01:** the text for a refused search mentions "the options you chose", but the preview has no options. The words stay. The Owner judges them in step 8; other words need the Owner's approval.

### Facts in the code for steps 1 and 2

- `next.config.ts` refuses every value but `mock` and `live`. `src/server/mode.ts` treats everything that is not `mock` as `live`, so it is closed by default. `nodata` is added without losing that.
- **The setting alone does not keep mock content out.** These files load it directly: `src/server/catalogue.ts` (used by Home, Notes and About), `src/server/reader.ts`, `src/proxy.ts` and `src/mock/extras-block.tsx`. The text files go to the browser as a whole.
- `scripts/scan-output.ts` looks for a fixed list of mock names, and only in the browser files. Section 8 of the plan needs a list made from the mock files, the server files too, and both directions.
- The `Dockerfile` needs a build argument for the setting, with `mock` as default. The port inside the container stays 3000.

## 6. Functional review and people needed

By somebody who did not write the code. They get: the exact commit; the evidence for U7A-01 to U7A-13; both directions of the build search with the counter-checks; the record of the person with the screen reader; the list of changed V1.2 tests with reasons. The answer says what was run, what was only read, and what was not looked at. **It is not a security review** and opens nothing for live use.

| Who | For | Prepare |
|---|---|---|
| A person with a screen reader | S-1 to S-8 (U7A-09, U7A-11) | Narrator is on this computer, NVDA is not. **Only English voices are installed.** Without a Thai voice, added in the Windows language settings, the Thai lines are NOT RUN and U7A-11 stays open |
| The Owner | U7A-14 | Four pages, two languages, desktop and 375 px; the written answer whether phone size is enough; P16-DN01 |
| Functional reviewer | The whole task | Not the author of the code |

## 7. When to stop, and the way back

The table "When to stop or go back" in section 11 of the plan. In short:

- **Stop** if a 404 condition fails; if headers, methods, form checks or sessions would have to change; if mock content cannot be removed; if PN-1 is missing or appears elsewhere; if a V1.2 test fails for another reason than C16-02 or C16-04; if `live` shows anything new; if the demo on port 3000 was replaced.
- **Demo replaced by mistake:** stop the preview; `docker tag doomparfum-web:rollback-1f54af8 doomparfum-web:preview`; then in `web/` of `main`: `docker compose up --detach --no-build --force-recreate`; compare the image ID with section 2; report it.
- **Back** before the merge: remove the container and image of the preview; the branch is left unmerged. After the merge: build with `mock` again, or the Owner merges a revert of the one PR; then the V1.2 tests run again. No data, account or setting outside `web/` is touched.

## 8. What is left before the first change

| No. | Step | Who | State |
|---|---|---|---|
| 1 | Second check of the plan | ChatGPT, not the author | **Done:** READY |
| 2 | The one receipt | Agent | **Done:** see the task note of DPT-PLAN-016 |
| 3 | Publication of the exact commit; #55 Ready for Review | Owner allows, agent carries out | Open |
| 4 | Merge of #55 | Owner | Open |
| 5 | The instruction in section 10 | Owner sends it, agent starts with its checks | Open |

The first Draft PR of IMP-WEB-05 needs the Owner's permission. Until then the work stays local.

## 9. Task entry, to be created in step 5

**The task does not exist yet.** This becomes `07_Delivery/Tasks/IMP-WEB-05_Pages_Without_Mock_Data.md`.

| Item | Value |
|---|---|
| Task, type | IMP-WEB-05, IMPLEMENTATION, class B, §3.6 |
| Approved plan | DPT-PLAN-016 r3, PR #55; merge commit: *fill in* |
| Agent | Claude Code (author) |
| Branch, base | `feat/imp-web-05-pages-without-mock-data`, from `main` *fill in* |
| Goal | A local preview without invented and without real perfumes, English and Thai |
| In scope | Files in section 11 of the plan; U7A-01 to U7A-14; WEB-01; two missing tests |
| Out of scope | Real data, live build, sign-in, new design or texts, dependencies, `database/` |
| Must stay | V1.2 demo, tests, evidence and receipt; closed `live` build; protection headers |
| Accepted when | Every criterion has its evidence; a person has carried out S-1 to S-8; the Owner has approved the pages in writing; the functional review is answered; one receipt; the Owner merges |
| Production mutation allowed | NO |

## 10. The instruction to start with

```text
IMP-WEB-05: build the pages without mock data (U07-A)

Use this only after the Human Owner has merged PR #55.

TASK
Build the local no-data preview exactly as DPT-PLAN-016 revision 3 says, and
nothing more. Claude Code is the primary agent. Do not invoke Codex.

READ FIRST, from current main
  AGENTS.md, DEVELOPMENT_WORKFLOW.md
  Structure DB Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-016_Pages_Without_Mock_Data_Plan.md
    SHA-256 5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75
  The receipt of DPT-PLAN-016 in 08_Operations/Receipts/
  08_Operations/Handoffs/DPT-PLAN-016_Implementation_Entry_Point.md
  The frontend rules in .claude/rules/, with one primary design tool

0. CHECK, before the first change. If one line is not met: stop and report.
  - #55 is MERGED by the Owner; plan hash as above.
  - git rev-parse origin/main:web = 2eb8ece744bb2575c8c3457dee821047e7844338
  - No branch, PR or task note for IMP-WEB-05 exists.
  - The demo is healthy on port 3000, image ID sha256:ba6c6701a90d...
  - Ports 3100, 3101 and 3102 are free.
  Then: worktree and branch feat/imp-web-05-pages-without-mock-data from that
  main; task note from section 9 of the entry point, state IN PROGRESS; tag the
  demo image as doomparfum-web:rollback-1f54af8.

1. BASELINE on port 3101, unchanged code: 215 unit tests, 330 browser tests in
   Chrome, 330 in Edge. Other numbers: stop.

2. BUILD in this order. Commit locally after each step.
  1  Third value nodata for DPT_UI_MODE; empty source; Docker build argument;
     own Compose file on port 3100. live stays unchanged.
  2  The two risks: localized 404 under section 3.1; search of the finished
     builds in both directions.
     CHECKPOINT: if a 404 condition fails or mock content cannot be removed,
     stop that part and report.
  3  Separate text lists; notice PN-1 on every page named in section 5.6.
  4  Home, Catalogue, Notes, About and all search states, English and Thai.
  5  Leave out the 14 unused drawings.
  6  WEB-01 in the shared card, and the two missing tests.
  7  All tests of section 10; the complete V1.2 suite again; screenshots at
     375, 768, 1280 and 1440 px.
  8  Demo for the Owner; functional review; records; one receipt.

KEEP
  - The 44 approved texts and PN-1, word for word. LT-17 is not shown.
  - The demo on port 3000. Never run "docker compose up" with compose.yaml or
    compose.dev.yaml while it is up.
  - Next.js 16.4.6 and all dependencies; headers, methods, form checks and
    sessions; the read contract; V1.2 evidence and its receipt.
  - A V1.2 test may change only for C16-02 or C16-04, with its reason.

STOP AND REPORT if
  a 404 condition fails; headers, methods, form checks or sessions would have
  to change; mock content cannot be removed; PN-1 is missing or appears in
  another build; a V1.2 test fails for another reason; live shows anything new;
  the demo was stopped or replaced.

NEEDS A PERSON
  - S-1 to S-8 with a screen reader (section 10.2). Without a Thai voice the
    Thai lines are NOT RUN and U7A-11 stays open.
  - The Owner looks at the four pages in both languages, on the desktop and at
    375 px, says in writing whether phone size is enough, and judges P16-DN01.
  - A functional review by somebody who did not write the code.

NOT ALLOWED
  Real perfume data, claims or private U01 files; a live or public build; new
  texts, colours or fonts; dependency changes; self-review as acceptance; push,
  Draft PR or merge without separate permission of the Owner.

REPORT ONCE, when everything that can be done is done: each criterion U7A-01 to
U7A-14 with PASSED, FAILED or NOT RUN and its evidence; changed V1.2 tests with
reasons; exact commits; what is needed from the Owner; TOOL EXECUTION REPORT;
PRODUCTION_MUTATION_PERFORMED=NO.
```
