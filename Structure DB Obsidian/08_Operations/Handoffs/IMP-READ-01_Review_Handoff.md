---
id: IMP-READ-01-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-to-send
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, implementation, read-contract, test-cases, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-READ-01: review of the shared READ-1 test cases

Written by the author (Claude Code). It is not a review. The plan asks for one: **a non-author reads the cases against the contract** ([[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]], section 9). No security review is needed, because no control is changed. The reviewer may continue an earlier conversation and says so.

## 1. What to read

| | Exact version |
|---|---|
| Code candidate | `f987810a3d092468ea642d1b538916c7c8796b4a` on `test/imp-read-01-shared-read-1-test-cases`; later commits change records only |
| Contract | [[Post_PR30_First_Readonly_Web_Slice_ADR]] on `main` `d6244a2aa2deb67699f8ee6c3aecf23e40fb2ff9`, "Strict proposed read transport" and the budget table |
| Plan | DPT-PLAN-017 r3, sections 4 to 9 |

**Read in this order:** `web/tests/read-1-cases/README.md`, `cases.json`, `catalogue.json`, `web/tests/read-1-cases.test.ts`, then the answers. Most answers are one short line. Six are long only because spaces fill them up to a size limit: C-08, X-03, P-08, Y-11, E-11, D-05.

## 2. Questions

1. Does each answer show exactly what its title and its place in the contract say, and nothing else that is wrong?
2. Is any `contract` value (`accept`, `refuse`, `not_stated`) wrong when READ-1 is read, not the website?
3. Is every request complete, with its `schema` key?
4. B-01 to B-12: are the requests, the expected records and the markings right? Does anything decide one of the two open points of U06?
5. Does the test prove what its titles say? Is there a way in which a wrong file or result would pass?
6. Does any changed file lie outside the allowed ones?

## 3. What the author decided while building

The plan leaves the exact form of the files open. These points are routine decisions and open to the review:

| Point | Decision |
|---|---|
| Steps in `catalogue.json` | A case has one or more steps. `cursor_from_step` names the step whose token is used, because a real token cannot be known beforehand |
| B-10 | Two refusals: after 61 seconds, and with another search text |
| B-12 | 10 per page, like B-01. The rule about no. 23 stands beside it |
| B-11 | The absent id is no. 999. The malformed one is `not-an-id` |
| Basis of B-04 to B-08 | `P17-1`, the Owner's decision, because READ-1 does not say how letters are compared |
| Additional check | The stored names of no. 10, 12 and 22 must keep their other Unicode form. Otherwise B-08 would test nothing |

## 4. Known limits

- The author wrote the website's validator, the plan, the answers and the test. Agreement between them does not show that they fit READ-1. That is why the reading is needed.
- The behaviour of B-01, B-02, B-03, B-10, B-11 and B-12 is **not tested**. It belongs to U06.
- `git diff --check` reports trailing spaces in the six filled files. They are the content of the case and must stay.

## 5. Message for the reviewer

It can be sent after the Draft PR exists.

```text
Please review IMP-READ-01: shared READ-1 test cases (Draft PR, test files only).
Code candidate f987810a3d092468ea642d1b538916c7c8796b4a,
plan DPT-PLAN-017 r3, contract on main
d6244a2aa2deb67699f8ee6c3aecf23e40fb2ff9.

Start with 08_Operations/Handoffs/IMP-READ-01_Review_Handoff.md. Please read the
cases against READ-1, not against the website, and answer its six questions.

Findings: number, BLOCKER / HIGH / MEDIUM / LOW, file and case, what is wrong, why.
RESULT: ACCEPT | ACCEPT WITH FINDINGS | CHANGES NEEDED, for exactly that commit.
Please state your model, that this continues an earlier conversation, your earlier
advice, what you read and at which commit, what you ran, and what you could not check.
It approves no publication, merge or production use, and it is not a security review.
```
