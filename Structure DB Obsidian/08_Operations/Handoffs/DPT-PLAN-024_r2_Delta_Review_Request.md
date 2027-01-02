---
id: DPT-PLAN-024-R2-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Five corrections to confirm: F24-01 to F24-05 in the plan for private operation, backup and restore

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-024_Private_Operation_Backup_Restore]], **r3** (r2 with one addition) at [`5d0c111b6481dffa65e0881f12ad507751126a10`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/5d0c111b6481dffa65e0881f12ad507751126a10/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-024_Private_Operation_Backup_Restore.md) |
| SHA-256, Git blob | `8d5ac75c95881bb754ddc8da74eeb5ed7e0e761ad2fa15cc71c973af6b942354`, `e68c08696b37ff2b0ea44edd4bf9d9dd30fec1dd` |
| Reviewed before | r1 at `0eff22437689262e3d8df2b9ae59f6a79542a833`: `CHANGES REQUIRED`, [[2027-01-01_DPT-PLAN-024_r1_Planning_Review]] |
| Only the difference | [r1 to r3](https://github.com/kraveerachat/DoomParfum-By-TK/compare/0eff22437689262e3d8df2b9ae59f6a79542a833...5d0c111b6481dffa65e0881f12ad507751126a10) |
| PR | [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) |
| **Unchanged, not to be read again** | **Section 2** apart from row B7 |

**Before the publication** two rules for the notice file were added (5.4, R8, T24-08), which makes it **r3,** and the revision label in the header was corrected. Report S48 was written earlier and names the version before, `465dad5`. This page counts.

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r2 | Where |
|---|---|---|---|
| **F24-01** HIGH | Not all conditions of U03's quarantine are named; an interruption could open | D1 to D7 repeat each condition; none is replaced. Shut is the normal state, opening is the last act. A table says what is open after a stop at each step | 5.1; 6; T24-05 |
| **F24-02** HIGH | An old or incomplete list of ends could count as current | Numbers without a gap, a chain, and witnesses outside the list: database, notes of the sets, U03's ledger. Changed and renewed permissions, partly applied lists and each bad state have a rule. What cannot be noticed is said openly | 5.2; T24-16, T24-17 |
| **F24-03** HIGH | No common moment for all parts; the sign-in server's old state | One set at one moment, made while the application is stopped. The sign-in server is cleaned before it opens: sign-ins, keys, application secret, passwords, persons who were shut out. The restored database alone opens nothing | 3; 5.3; 5.4; T24-01, T24-14 |
| **F24-04** MEDIUM | "5 weeks" is not true in every case | The sentence is taken back. Each exception is named, each copy has a delete-by date, and no greatest number is promised. P24-4 is reworded and has to be answered before the first real private entry | 4; 8; T24-11 |
| **F24-05** LOW | An aim was written like a guarantee | Aims are called aims. Three states: protected, late, not protected. No recovery time before a whole restore was measured | 4; T24-12, T24-18 |

**Added in r3, beyond the findings,** from two questions of the website's author: the website reads the notice file only when it starts; an unreadable file stops it; taking the file away counts after the next start (5.4, R8, T24-08).

**Where the author is least sure:**

1. **All witnesses old in the same way (5.2).** Nobody can notice that. U03 has the same limit for its ledger.
2. **The sign-in server (5.3).** Nothing of it was tried, and the product is not chosen. The rules are written so that they do not depend on what it stores.
3. **The way for the time of the copy (5.4):** a small file that the website reads. It comes from the website's author and changes no contract.

**Trial by the author, no acceptance evidence:** 17 of 17 cases with invented data and a throw-away database: list cut off, changed, exchanged, missing; interrupted applying; a login refused by the server, also after a restart. The sign-in server, encryption and a set of several parts were not part of it.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F24-01 to F24-05: CLOSED / NOT CLOSED, each with the reason
Q24-1, Q24-2, Q24-3: SATISFIED / NOT SATISFIED
Did r3 weaken Q24-4? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm five corrections in the plan for private operation, backup and restore of DoomParfum By TK
(DPT-PLAN-024), in our existing conversation: findings F24-01 to F24-05 on revision 1.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-024_r2_Delta_Review_Request.md" (branch of PR #67)

Read sections 3 to 10 of revision 3. Say CLOSED or NOT CLOSED with the reason, what you
read at which commit, and what you did not run. Accept no claim, identity, right, building
start or merge. This is no security approval.
```

**After a good answer:** the Owner answers the questions P24, then the one receipt and the merge. **Building still waits** for everything that the plan names.
