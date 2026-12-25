---
id: DPT-PLAN-019-R3-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Four corrections to confirm: F19-01 to F19-04 in the read contract

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

**Answered** on 2026-12-25: F19-01 to F19-04 closed, two new points, [[2026-12-25_DPT-PLAN-019_r3_Delta_Review]]. It is not sent again; the next request is [[DPT-PLAN-019_r4_Confirmation_Request]].

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]], **r3** at [`d7072748a7b83f41c73df2cbc29ffb6de474e587`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/d7072748a7b83f41c73df2cbc29ffb6de474e587/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-019_Read_Contract_Name_and_Brand.md) |
| SHA-256, Git blob | `7f4f4d89214ddcd4664a949e1dcbf9a2defb2c1c34edc37c375671859bc00376`, `f3c891101de546b259dcd1c95ff0657490303050` |
| Reviewed before | r2 at `bed1e3d9f1858a001ac48613c78546f202de0230`: `CHANGES REQUIRED`, [[2026-12-25_DPT-PLAN-019_r2_Planning_Review]] |
| Only the difference | [r2 to r3](https://github.com/kraveerachat/DoomParfum-By-TK/compare/bed1e3d9f1858a001ac48613c78546f202de0230...d7072748a7b83f41c73df2cbc29ffb6de474e587). It also shows the first request and the task note, which are not part of the question |
| PR | [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) |
| **Unchanged, not to be read again** | Sections 7, 9 (MC-2), 10 and 15; points 1 to 5, A1, A3 and A4 in section 2 |

## The findings and the answers

| Finding | Asked by the reviewer | Answer in r3 | Where |
|---|---|---|---|
| **F19-01** | When one origin record can stand for both notices | Four conditions, E1 to E4: same source; same publisher, licence, credit **and source address;** no further condition in either permission; complete. If one fails, the brand is `unavailable` | 2; T19-06 |
| | Equal entries are no permission to leave one out | Said in these terms. A different notice is never left out | 2 |
| | Meaning of the two dates | "On this date or later", for both facts. Not the date of one source record. The words on the website are named as an open point for U07-B | 2 |
| **F19-02** | Is an equal state enough? | **No, in both places.** The version now also holds the time of the last change and the number of logged events, so a change that was undone is noticed too | 4 |
| | Versions and bindings | The three parts of a version; the bindings of READ-BUDGET-1 one by one | 4 |
| | Deadlines | Permission: the earliest of all behind the answer. Selection: none exists. Whose clock counts | 4 |
| | U05 or U06 | One table. Controlled sending, the renewed session check and cancellation are named as open and not shown | 4, 13 |
| **F19-03** | A set that can be built again, or keep the requirement and mark it | **The requirement stays and is marked NOT SATISFIED.** A set that can be built again is measured beside it, on whole texts. Whether it is enough is a question to the Owner, P19-3 | 3, 11a, 14; T19-18 |
| **F19-04** | Database part apart from U06 | T19-01 covers only the database part. A second table lists what belongs to U06: B-10, the malformed ID and equal bytes of B-11, notes in B-09 | 11 |
| | Keep the order | The rows get the IDs of the file, so that order and pages can be compared exactly | 11 |

**Three more changes by the author:**

1. r2 said that nobody can change the values behind a version. That was wrong for the publisher. r3 notices such a change (section 16).
2. The new version part reads the log, only to count its rows. So the login gets one more table with two columns, and three more columns elsewhere (section 5). **That belongs to the later security review.**
3. A2 in section 2 is stricter, for the perfume name too: if its permission holds a further condition, the perfume is hidden, because READ-1 has no place to show one. It only makes the rule narrower, but it touches Q19-1, which you had marked as satisfied.

**Trial by the author, no acceptance evidence:** 139 of 139 invented cases gave the expected result. The changes that were undone were noticed by r3 and not by r2. Section 12.

**Where the author is least sure:** section 2, the source address as part of E2. It is strict: a brand can be `unavailable` for a while after a new source file. The stored permission does not say whether the address is a duty, so the plan takes the careful side.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F19-01 to F19-04: CLOSED / NOT CLOSED, each with the reason
Q19-2, Q19-3, Q19-5: SATISFIED / NOT SATISFIED
Did r3 materially change Q19-1, Q19-4 or MC-2? yes / no
P19-3:    is it put to the Owner correctly and completely? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm four corrections in the read contract of DoomParfum By TK (DPT-PLAN-019),
in our existing conversation: findings F19-01 to F19-04 on revision 2.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-019_r3_Delta_Review_Request.md" (branch of PR #61)

Read sections 2, 4, 11, 11a and 13 of revision 3, and what changed in 3, 5, 8 and 14. Say
CLOSED or NOT CLOSED with the reason, what you read at which commit, and what you did not
run. Accept no claim, identity, right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers P19-1, P19-2 and P19-3; then the one receipt and the merge. **Building still waits** for the conditions of section 9.
