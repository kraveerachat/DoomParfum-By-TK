---
id: DPT-PLAN-015-S44-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S44: the read service plan after its first review (PUBLIC_SAFE)

2026-12-26 (Bangkok). Claude Code, author. Shared report of DPT-PLAN-015 (S44, record task) and DPT-PLAN-020 (S2). Class A, the branch and Draft PR [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) stay the same. **Result: the seven findings of the review are answered in revision 3. Nobody has confirmed that yet. No core unit may be built.** The topic is **PARTIAL.** All commits of this session are LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, Node, Docker (own throw-away containers without a network connection to the outside, from images that were already there), documentation validator. Nothing installed. No other agent, no reviewer contacted, no file sent. Containers, ports, branch and files of the website were not touched; one handoff of the website work was read. Production: no change.

## 1. Verified state

| Point | Read from GitHub and Git |
|---|---|
| [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) | Created as Draft by the Owner's "Publish draft PR", 2026-12-25 at 17:35 UTC, `9137118276ff22d6493414cb8923c68104ee85d1`. That permission has ended |
| `main` | `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`, unchanged |
| Other open PRs | #43 `21f73e9`, #44 `97ebb2a`, #56 `c0cb04c`, #8 `84dccb1`. All Draft, no comment, no review, unchanged |

## 2. DPT-PLAN-020: the review and the answer

The review is stored unchanged with a record: [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]]. **Each finding was checked against the merged texts and U03's published code before anything was changed. All seven hold.**

[[DPT-PLAN-020_Read_Service_Name_and_Brand]] **r3,** `35204631156e1db6e3c10ce6625f0d2ee5c28c2e`, SHA-256 `d24324fe968cd2a15aba1b6feebedce5efcebc64dec2b520580f75644d68802b`.

| Finding | What was wrong | What r3 says |
|---|---|---|
| F20-01 HIGH | A right withdrawn after the handing over did not stop the confirmation | A number for rights and selection in every answer; a shared database lock before the last look; a new look at the confirmation |
| F20-02 | Two possible request numbers in a confirmation | One: the number of the read |
| F20-03 | The source address was always left out of lists | Only if recorded as allowed; else the perfume is not in the list. **Needs a change of a merged contract; named, not made** |
| F20-04 | An ended session could give 503 | One table for all late failures |
| F20-05 | The encrypted hop was only named | Every route; credential from making to replacing; who tests what |
| F20-06 | Needed values called a "wish"; tests named after the trials | Nine required lines for U05; the merged sources are the oracle; seven new rows |
| F20-07 LOW | The language "is not sent" | It is sent as a header and changes no answer |

**Trial by the author, no acceptance evidence:** 30 of 30 expected results with U03's published code and a throw-away PostgreSQL 16.15, 5 of 5 for the end of an answer on the real server. Without the lock, and with the rules of revision 2, the wrong result appeared as expected. The first two starts of the trial failed because of faults in the trial's own script; a third stop showed that the end of a session also ends the request, which is now a rule in section 4. Stand-ins and hashes: section 15 of the plan.

## 3. The points of the website work

The review asked to read the handoff of session S8 of IMP-WEB-05 before the revision was finished. Read at its local commit `e95dead51c09314f2ad831897d4b3ba6864b06bd`. FB-05, FB-06, FB-07 and FB-10 are compared one by one in section 11.2 of the plan; no contradiction. **One correction here:** [[DPT-PLAN-015_U04_U07_Task_Proposals]], section 5, said that the website's reader and adapter need no change. They do.

## 4. The other parts

| Unit | State |
|---|---|
| **U01** | Unchanged. The security review of contract r14 waits for a reviewer (U1) |
| **U03**, #43 | Unchanged and frozen. No answer to E2 or E3 was received by the time of this report |
| **W-R7**, #44 | Unchanged |
| **U04-NB** | Unchanged. Next core unit to build when its conditions are met |
| **U05-NB, U06-NB** | **One new condition for both:** the amendment for the source address in lists |

## 5. Decisions

| Kind | Decision |
|---|---|
| Owner, before this session | The publication of #63 |
| Independent reviewer | ChatGPT, planning only: `CHANGES REQUIRED` for r2 |
| Agent, routine; proposals until the plan is accepted | Number, lock and second look; 401 only if the session has ended; the list rule |
| Named, not decided | Way A or way B of the amendment. P20-1, P20-2 |

**No separate PR for the amendment now:** the reviewer should first say whether r3 reads the two contracts correctly.

## 6. Checks

- **Quotes and links of the plan:** every quote compared with its source, every link and test number inside the plan found.
- **Tests of the documentation validator:** 27 of 27.
- **Documentation validator** (`--task IMP-P1-02`): 51 messages, not a clean result. 50 are old links that stand in `main` in the same files and are reported because these files changed, 1 is about a tool file that this branch does not change; 0 caused by this branch.
- **`git diff --check`** clean; **scan for private data and secrets** 0 hits in the added lines.
- **A mistake in between:** a wrong command ran all 81 database tests instead of the 27. Seven groups could not start, because the local test database is not running and a local data folder is not there. Nothing was repaired or changed for that, and it says nothing about this branch.

**Not run:** T20-01 to T20-28 as acceptance tests; tests of U03, database and website (no code changed); the confirmation of r3; every security review.

## 7. Limits

- The real server and the real database were not tried in one run. U05's functions were sketches. **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED.**
- The lock is listed in U03's contract as a risk (R-6). Whether its use is acceptable is a question for the security reviewer.
- The trial files lie only on the author's computer.

## 8. Next action

The Owner decides about the publication of the new commits, then sends [[DPT-PLAN-020_r3_Delta_Review_Request]]. Beside it, unchanged: the answer of Technical Reviewer 1 (E2, E3), a technical reviewer for the rest (S1-R), a security reviewer for U01 (U1).

`SECURITY_APPROVAL=NO` · `IMPLEMENTATION_AUTHORIZED=NO` · `PRODUCTION_MUTATION_PERFORMED=NO` · `OWNER_MERGE_ONLY=YES`
