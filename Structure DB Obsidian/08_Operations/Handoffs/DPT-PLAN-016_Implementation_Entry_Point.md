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

For the agent that will build it. **Not permitted yet.** The plan counts; this page only says how to start: [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]], revision 3 or the later one that is merged. This version replaces the one of session S3.

## 1. Check before the first change

| Check | Must be |
|---|---|
| PR #55 on GitHub | MERGED by the Owner, with one receipt |
| Reviews of the plan | Second check of the changed parts answered; every finding settled |
| Revision of the plan on `main` | The one named in the receipt |
| `git rev-parse origin/main:web` | `2eb8ece744bb2575c8c3457dee821047e7844338`. If not, read what changed first |
| Task | IMP-WEB-05 still free; own note, worktree and Draft PR |
| Branch | `feat/imp-web-05-pages-without-mock-data`, from the `main` that contains the plan |

If one line is not met: **stop.** Merging the plan permits this local preview only: no real data, no live build, no publication on the internet. **Not needed:** U01, U02, U03, H-1, H-2, UP-G1, policy r3, A1, and the merge of #54 or #50.

## 2. What must stay as it is

| Item | Value |
|---|---|
| V1.2 tests | 215 unit tests; 330 browser tests each in Chrome and Edge; all passed |
| V1.2 receipt | `2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2.md`, SHA-256 of the file in Git `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80` |
| **Running demo** | Container `doomparfum-web`, image `doomparfum-web:preview`, port 3000. **`docker compose up` in a new worktree would replace it.** Neither `compose.yaml` nor `compose.dev.yaml` is started while the demo is up |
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

## 3. First commands

In the new worktree, in `web/`, in a POSIX shell. They have not been run for this page.

```text
npm ci --ignore-scripts
npm run typecheck:gen && npm run lint && npm test
docker build --target runner -t doomparfum-web:imp-web-05-baseline .
docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 \
  --read-only --tmpfs /tmp:size=16m,mode=1777 --cap-drop ALL \
  --security-opt no-new-privileges:true --pids-limit 128 --memory 512m \
  doomparfum-web:imp-web-05-baseline
E2E_ORIGIN=http://localhost:3101 E2E_CHANNEL=chrome npx playwright test
E2E_ORIGIN=http://localhost:3101 E2E_CHANNEL=msedge npx playwright test
```

The numbers must equal section 2 **before** anything is changed.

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

## 6. Functional review

By somebody who did not write the code. They get: the exact commit; the evidence for U7A-01 to U7A-13; both directions of the build search with the counter-checks; the record of the person with the screen reader; the list of changed V1.2 tests with reasons. The answer says what was run, what was only read, and what was not looked at. **It is not a security review** and opens nothing for live use.

## 7. When to stop, and the way back

The table "When to stop or go back" in section 11 of the plan. In short:

- **Stop** if a 404 condition fails; if headers, methods, form checks or sessions would have to change; if mock content cannot be removed; if PN-1 is missing or appears elsewhere; if a V1.2 test fails for another reason than C16-02 or C16-04; if `live` shows anything new; if the demo on port 3000 was replaced.
- **Back** before the merge: remove the container and image of the preview; the branch is left unmerged. After the merge: build with `mock` again, or the Owner merges a revert of the one PR; then the V1.2 tests run again. No data, account or setting outside `web/` is touched.

## 8. From the second check to the first change

| No. | Step | Who |
|---|---|---|
| 1 | The answer to the second check is stored unchanged. Open findings are settled in the plan; a changed part goes back to the reader | Agent |
| 2 | The one receipt for DPT-PLAN-016, with the exact plan commit | Agent, only after a READY without open findings |
| 3 | Publication of exact commits, and #55 set to Ready for Review | Owner allows, agent carries out |
| 4 | Merge of #55 | Owner |
| 5 | Section 1 of this page, line by line; the merge commit and the plan commit are noted | Agent |
| 6 | New worktree and branch from that `main`; task note IMP-WEB-05 with state IN PROGRESS | Agent |
| 7 | V1.2 tests on the unchanged code, port 3101 (section 3). **Different numbers: stop** | Agent |
| 8 | Steps 1 and 2 of section 4, then the first checkpoint: is the 404 possible, and is mock content really absent? | Agent |
| 9 | Steps 3 to 7, one checkpoint each for texts, pages, WEB-01 and complete tests | Agent, and a person for S-1 to S-8 |
| 10 | Look and written answer of the Owner; functional review; receipt; Ready for Review; merge | Owner, reviewer, agent |

The Draft PR of IMP-WEB-05 needs the Owner's permission for a first publication, because the agent has no GitHub identity of its own yet. Until then the work stays local.
