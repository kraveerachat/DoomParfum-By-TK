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

For the agent that will build it. **Not permitted yet.** The plan counts; this page only says how to start: [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]].

## 1. Check before the first change

| Check | Must be |
|---|---|
| PR #55 on GitHub | MERGED by the Owner, with one receipt |
| Review of the plan | Answered; every finding settled |
| Revision of the plan on `main` | The one named in the receipt |
| `git rev-parse origin/main:web` | `2eb8ece744bb2575c8c3457dee821047e7844338`. If not, read what changed first |
| Task | IMP-WEB-05 still free; own note, branch, worktree and Draft PR |

If one line is not met: **stop.** Merging the plan permits this local preview only: no real data, no live build, no publication on the internet.

**Branch:** `feat/imp-web-05-pages-without-mock-data`. The plan proposes `impl/…`, but workflow §3.3 and §5.1 use `feat/`. This changes nothing else.

## 2. What must stay as it is

| Item | Value |
|---|---|
| V1.2 tests | 215 unit tests; 330 browser tests each in Chrome and Edge; all passed |
| V1.2 receipt | `2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2.md`, SHA-256 of the file in Git `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80` |
| Running demo | Container `doomparfum-web`, image `doomparfum-web:preview`, port 3000. **`docker compose up` in a new worktree would replace it.** Use other names and port 3100 |

## 3. First commands

In the new worktree, in `web/`, in a POSIX shell. They have not been run for this page.

```text
npm ci --ignore-scripts
npm run typecheck:gen && npm run lint && npm test
docker build --target runner -t doomparfum-web:imp-web-05-baseline .
docker run -d --rm --name doomparfum-web-05-baseline -p 127.0.0.1:3100:3000 \
  --read-only --tmpfs /tmp:size=16m,mode=1777 --cap-drop ALL \
  --security-opt no-new-privileges:true --pids-limit 128 --memory 512m \
  doomparfum-web:imp-web-05-baseline
E2E_ORIGIN=http://localhost:3100 E2E_CHANNEL=chrome npx playwright test
E2E_ORIGIN=http://localhost:3100 E2E_CHANNEL=msedge npx playwright test
```

The numbers must equal section 2 **before** anything is changed.

## 4. Order of work

Steps 1 and 2 come first because they can stop the task.

| Step | Work | Criteria | Finished when |
|---|---|---|---|
| **1** | Third value of `DPT_UI_MODE`; empty source; `live` untouched | U7A-06, U7A-07 | Three builds work, a wrong value stops, `live` shows its one message |
| **2** | Two risks on a page without design: the 404 under the five conditions; mock content really absent from the build | U7A-04, U7A-05 | The search finds nothing in `nodata` and everything in `mock`. If the 404 fails: stop rule, plan section 3.1 |
| **3** | Separate text lists | U7A-02 | Texts equal section 12 of the plan, compared by a test |
| **4** | Home, Catalogue, Notes, About, search states | U7A-01, U7A-03, U7A-12 | Both languages, also without JavaScript |
| **5** | Leave out 14 drawings; start command for the preview | U7A-05, U7A-13 | The four used drawings are left; image name of its own |
| **6** | WEB-01 and the two missing tests, in the mock | U7A-09, U7A-10 | Four conditions tested; a person has listened to one page |
| **7** | Complete V1.2 tests, accessibility, screenshots | U7A-08, U7A-11 | Chrome and Edge; every changed test has its reason |
| **8** | The Owner looks; functional review; records; receipt | U7A-14 | Answers in writing |

## 5. Facts for the texts

- 38 of the 44 texts are used here. Not used: LT-23, -36, -37, -40, -43, -44.
- Six used texts have no place in the code yet: LT-08, -09, -11, -12, -13, -14.
- **Four texts are partly equal to a V1.2 text** and would give false alarms in the search for mock texts: LT-21, LT-30 and LT-44 in Thai, LT-34 in both languages. The search leaves out equal texts (plan, section 8, check 2).

## 6. When to stop

The table "When to stop or go back" in section 11 of the plan. In short: a 404 condition fails; headers, methods, form checks or sessions would have to change; mock content cannot be removed; a V1.2 test fails for another reason than C16-02 or C16-04; `live` shows anything new.
