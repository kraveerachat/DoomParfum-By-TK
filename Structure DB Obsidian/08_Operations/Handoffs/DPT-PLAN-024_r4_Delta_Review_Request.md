---
id: DPT-PLAN-024-R4-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Three corrections to confirm in the plan for private operation, backup and restore

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-024_Private_Operation_Backup_Restore]], **r4** at [`444af07d20f2d46747aac012011ef0e145b770a4`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/444af07d20f2d46747aac012011ef0e145b770a4/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-024_Private_Operation_Backup_Restore.md) |
| SHA-256, Git blob | `d67686042641a75c22c1ee5848c99b3a73e57212a933d067f59ec71b5a67b304`, `84420b75d139f04de0aea5bb5c2e04265e6e5566` |
| Reviewed before | r3 at `5d0c111b6481dffa65e0881f12ad507751126a10`: `CHANGES REQUIRED`, [[2027-01-02_DPT-PLAN-024_r3_Delta_Review]] |
| Only the difference | [r3 to r4](https://github.com/kraveerachat/DoomParfum-By-TK/compare/5d0c111b6481dffa65e0881f12ad507751126a10...444af07d20f2d46747aac012011ef0e145b770a4) |
| PR | [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) |
| **Unchanged, not to be read again** | Sections 1, 2, 4, 5.3 and 8, D1 to D7, R1 to R6 and R9 |

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r4 | Where |
|---|---|---|---|
| **F24-R3-01** MEDIUM | A lost notice file looks like the normal state, and the notice disappears quietly | The file always exists and says `normal` or `restored`. The state itself is kept in the list of ends, which has numbers, a chain and witnesses. Missing, damaged or not fitting: the website does not start. Ending the notice is an act with a line in the list | 5.2; 5.4; 6 (R8); T24-08 |
| **F24-R3-02** LOW | "No secret in a copy" contradicts the copy of the sign-in server | Table: which secret is allowed in which file, and which in none. The test looks for planted values in both groups, also after decryption | 3; T24-09 |
| **F24-R3-03** LOW | The test forbids every login, the steps R7 and R8 need one | Two kinds of access in one table. The check lets in one login, from this computer, for one check; its connections are ended and counted; it does not survive a stop. D1 to D7 unchanged | 5.1; 6 (R7, R8); T24-05 |

**Where the author is least sure:**

1. **A damaged file stops the website (5.4).** That is the price for never losing the notice quietly.
2. **Who exchanges the file by hand and starts past the command gets the website without the notice.** Written down openly; the next start by the command finds it.
3. **"Each start of the server begins with the refusing rule" (5.1).** The rule itself was tried for r2 with a restart; taking an exception away in this way was not.

**Trial by the author, no acceptance evidence:** a calculation: a stop after each act, six kinds of damage, 30 cases. **No program, server or website was run for r4**.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F24-R3-01, F24-R3-02, F24-R3-03: CLOSED / NOT CLOSED, each with the reason
Q24-2: SATISFIED / NOT SATISFIED
Did r4 weaken F24-01 to F24-05, Q24-1, Q24-3 or Q24-4? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

**After a good answer:** the Owner answers the questions P24, then the one receipt and the merge. **Building still waits** for everything that the plan names.
