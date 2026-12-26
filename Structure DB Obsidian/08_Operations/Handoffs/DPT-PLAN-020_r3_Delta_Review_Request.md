---
id: DPT-PLAN-020-R3-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Seven corrections to confirm: F20-01 to F20-07 in the plan of the read service

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

**Answered** on 2026-12-26: all seven findings closed as planning, one new finding (F20-R3-01), [[2026-12-26_DPT-PLAN-020_r3_Delta_Review]]. It is not sent again; the next request is [[DPT-PLAN-020_r4_Confirmation_Request]].

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-020_Read_Service_Name_and_Brand]], **r3** at [`35204631156e1db6e3c10ce6625f0d2ee5c28c2e`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/35204631156e1db6e3c10ce6625f0d2ee5c28c2e/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-020_Read_Service_Name_and_Brand.md) |
| SHA-256, Git blob | `d24324fe968cd2a15aba1b6feebedce5efcebc64dec2b520580f75644d68802b`, `aad0610682b9ac108ab717c7e7a95b26d20201da` |
| Base | `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| Reviewed before | r2 at `8c52488e99a928cbedb653d0c7226d08911a55ee`: `CHANGES REQUIRED`, [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]] |
| Only the difference | [r2 to r3](https://github.com/kraveerachat/DoomParfum-By-TK/compare/8c52488e99a928cbedb653d0c7226d08911a55ee...35204631156e1db6e3c10ce6625f0d2ee5c28c2e). It also shows the pages of session S43, which are not part of the question |
| PR | [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) |
| **Unchanged, not to be read again** | Sections 2, 5 and 6.1 |

## The findings and the answers

| Finding | Asked by the reviewer | Answer in r3 | Where |
|---|---|---|---|
| **F20-01** HIGH | Keep the epoch conditions and their role; if they cannot be met, name the requirement and keep the blocker | **Kept.** Each answer carries a number for rights and selection. A shared lock makes "unchanged" true at the moment of the handing over. **The confirmation asks the database again.** SUS-1's gate stays BLOCKED / NOT DEMONSTRATED, and the independent security review stays a condition before building | 8.1 to 8.5; 14; T20-23, T20-24 |
| **F20-02** | One clear association; success, wrong association, replay, wrong owner in T20-14; PH-6 | The confirmation carries the number of the **read,** in its body. It has none of its own. A wrong try changes nothing | 3; 8.4 (C1); 9.3; T20-14 |
| **F20-03** | One rule that fits both contracts; name a material change; both cases in the tests | Leaving out only if recorded as allowed, else the perfume is excluded before paging. **Today nothing can record it, so the list would be empty.** Two ways of an amendment are named; none is made | 7; I-8; 14; T20-26 |
| **F20-04** | One oracle from T-1 to T-6 and SUS-1, section 11; no claim about undelivered bytes | One table for all late failures, with 401, 503 and "connection closed". "Nothing was written" is said only where the server would have waited | 8.6; 9.1 to 9.3; T20-08, T20-25 |
| **F20-05** | Scope, life of the credential, tests, handing on, regression | Every route, no plain port; six moments of the credential; who does what in U03, U06-NB and U07-B; the changed U03 files get their own review. Stage O unchanged | 10; T20-15, T20-19 |
| **F20-06** | Required interface; sources as the oracle; the missing rows | Nine required lines for U05; seven new rows; the last column separates the author's sketch from the integrated service; the greatest size is calculated from the limits | 6.2; 11.1; 13 |
| **F20-07** LOW | SP-02, and answers without language | The language comes as a header, is checked, and changes no answer. No new key of READ-1 | 3; T20-01 |

**The frontend's points FB-05, FB-06, FB-07 and FB-10** are compared in section 11.2, as the review asked. The frontend's file itself is on another branch and was not published when this was written.

**Where the author is least sure:**

1. **Is the database lock a good way (8.2)?** It uses what the database already does. But U03's contract lists the same lock as a risk (R-6). The security reviewer has to judge it; your view on the contract side is asked in Q20-4.
2. **401 or 503 (9.2).** SUS-1, rule 3 names both and does not say which event gives which. The plan gives 401 only if the session itself has ended.
3. **Way A or way B for the list (section 7).** Way A is smaller, but it changes READ-1. That is Q20-7.

**Trial by the author, no acceptance evidence:** 30 of 30 with U03's published code and a throw-away PostgreSQL, 5 of 5 for the end of an answer on the real server. Without the lock, and with revision 2, the wrong result appeared. Section 15 says what was replaced by stand-ins.

**Not part of this review:** the security of sections 4, 5, 8, 9 and 10. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F20-01 to F20-07: CLOSED / NOT CLOSED, each with the reason
Q20-1, Q20-3, Q20-4, Q20-6: SATISFIED / NOT SATISFIED
Q20-7:    way A / way B / neither, with the reason. Advice only
Did r3 weaken Q20-2 or Q20-5? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm seven corrections in the plan of the read service of DoomParfum By TK
(DPT-PLAN-020), in our existing conversation: findings F20-01 to F20-07 on revision 2.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-020_r3_Delta_Review_Request.md" (branch of PR #63)

Read sections 3, 4, 6.2 to 11, 13, 14 and 17 of revision 3. Say CLOSED or NOT CLOSED with
the reason, what you read at which commit, and what you did not run. Accept no claim,
identity, right, building start or merge. This is no security approval.
```

**After a good answer:** the amendment for the list as an own planning text; the Owner answers P20-1 and P20-2; then the one receipt and the merge. **Building still waits** for section 14 of the plan.
