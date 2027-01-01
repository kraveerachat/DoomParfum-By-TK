---
id: DPT-PLAN-021-R2-CONFIRMATION-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# One correction to confirm: F21-01 in the amendment to READ-1

For the Human Owner, who sends it to ChatGPT. Written by the author of the text (Claude Code); **it is not a review.**

**Answered:** `ACCEPT AS PLANNING`, F21-01 closed, no new finding, [[2027-01-01_DPT-PLAN-021_r2_Confirmation]]. It is not sent again.

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-021_READ-1_Source_Address_in_Lists]], **r2** at [`462ede33e11f53009efe2ca6ef9142965b6d4b1e`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/462ede33e11f53009efe2ca6ef9142965b6d4b1e/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-021_READ-1_Source_Address_in_Lists.md) |
| SHA-256, Git blob | `3d42c2ffd30478856ed84e5491f766d0addb7fff8e509c7e9c57a4264fc5c917`, `abc14711ece8097854a87258eeb5af33d74e72ad` |
| Only the difference | [r1 to r2](https://github.com/kraveerachat/DoomParfum-By-TK/compare/c725fdd5b889b9efd226b4ec599171490f38c669...462ede33e11f53009efe2ca6ef9142965b6d4b1e). It also shows the request for r1 and the task note, which are not part of the question |
| PR | [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) |
| **Unchanged, not to be read again** | Sections 1, 5, 6 and 8; the changed sentence of READ-1; R1, R2, R4 |

## What was asked, and the answer

| Asked by the reviewer | Answer in r2 | Where |
|---|---|---|
| Tell apart: good name and brand; brand origins that do not match; a mistake only at the brand's own fact; a mistake at the shared record | Cases C1, C2, C3 and C4, each with its conditions of DPT-PLAN-019 and one result | 2, under R3 |
| The amendment must not replace the conditions of DPT-PLAN-019 | "This amendment replaces none of these conditions and makes no field usable that they do not make usable" | R3 |
| The same behaviour in list, search and single perfume | One result for all three in the table; T21-01 and T21-02 ask for each | 2, 7 |
| "In all cases" in T20-26 means usable fields with an authorized origin only | Said in this amendment, as the wording that counts after the merge. DPT-PLAN-020 r4 was accepted for its exact bytes and is not changed | 4 |
| Hand the duty to show a demanded notice to U07-B | Four points: every page that shows the value; words and place are the Owner's choice, leaving out is not; else the value is not shown | 3 |

**Please look at one thing:** is it right that the wording for T20-26 stands here and not in DPT-PLAN-020?

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F21-01: CLOSED / NOT CLOSED, with the reason
Q21-3:  SATISFIED / NOT SATISFIED
Did r2 weaken Q21-1 or Q21-2? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT: ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm one correction in the amendment to READ-1 of DoomParfum By TK
(DPT-PLAN-021), in our existing conversation: finding F21-01 on revision 1.

Start here, it has the exact commit, the answer to each point and the answer form:
"DPT-PLAN-021_r2_Confirmation_Request.md" (branch of PR #64)

Read only sections 2 (R3 and the table of cases), 3 (last part), 4 and 7 of revision 2.
Say CLOSED or NOT CLOSED with the reason, what you read at which commit, and what you did
not run. Accept no claim, identity, right, building start or merge. This is no security
approval.
```

**After a good answer:** the Owner answers P21-1; then the one receipt and the merge.
