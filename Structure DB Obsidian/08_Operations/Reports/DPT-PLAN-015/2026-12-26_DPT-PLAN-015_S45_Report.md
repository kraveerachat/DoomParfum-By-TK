---
id: DPT-PLAN-015-S45-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S45: the read service plan after its second review, and an amendment for lists (PUBLIC_SAFE)

2026-12-26 (Bangkok). Claude Code, author. Shared report of DPT-PLAN-015 (S45, record task), DPT-PLAN-020 (S3, class A, Draft PR [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63)) and DPT-PLAN-021 (S1, class C, own branch, no PR yet). **Result: the seven findings are closed by the reviewer. One new, narrow finding is answered in revision 4, not confirmed. The amendment for lists is written, not reviewed. No core unit may be built.** The topic is **PARTIAL.** All commits of this session are LOCAL_ONLY.

**Tools:** Git, GitHub CLI (reading), Python, documentation validator. Nothing installed. No other agent, no reviewer contacted, no file sent. Containers, ports, branch and files of the website were not touched; the handoff of its session S8 was read once more. Production: no change.

## 1. Verified state

| Point | Read from GitHub and Git |
|---|---|
| [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) | Published with r3 by the Owner's "Publish PR 63", read back on 2026-12-25 at 18:58 UTC: `80d6540bb2fabdd77e7ac4aced97dabec1db0902`, Draft. That permission has ended |
| `main` | `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` |
| Other open PRs | Not read again in this session. Last reading at that same time: #43 `21f73e9`, #44 `97ebb2a`, #56 `c0cb04c`, #8 `84dccb1`, all Draft |

## 2. DPT-PLAN-020 (S3): the review of r3 and the answer

Starting SHA `80d6540bb2fabdd77e7ac4aced97dabec1db0902`. The review is stored unchanged with a record: [[2026-12-26_DPT-PLAN-020_r3_Delta_Review]].

| Point | Result |
|---|---|
| F20-01 to F20-07 | **Closed at the planning level.** The sufficiency of the number and of the database lock stays with the security review |
| Q20-1, Q20-3, Q20-4 | Satisfied as planning |
| Q20-6 | Not satisfied in one point: **F20-R3-01, MEDIUM** |
| Q20-7 | Way A, advice only |

**The finding holds.** T20-12 asked that the website "shows the listed result for every refusal". It meant the results that the shared cases list for today's website, but did not say so, and these are the results that U07-B has to change. The acceptance of the service could have waited for pages that may only be built after it.

[[DPT-PLAN-020_Read_Service_Name_and_Brand]] **r4,** `64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`, SHA-256 `44ea7bfa8d40ca4e013d2afdf5aaa7835b8ed49e797b8defda217fe3dcaa36eb`:

- **T20-12** checks bytes, code and status of the finished service with the website's unchanged check of answers. No page is opened.
- **New section 13.1:** eleven lines, T20-W1 to T20-W11, that U07-B must show with the real website: a page for each of the eight codes and for a closed connection, the confirmation, the encrypted hop, UP-G1. **Required, not tested, not dropped.** U06-NB does not wait for them.
- **Found by the author with it:** three merged tests that section 13 takes over, APP03-T48, T52 and T56, mix the two sides in the same way. Split too.
- **Remark of the reviewer taken over:** values made anew for each answer may differ in a comparison (section 3, T20-01).
- Sections 1, 2, 4 to 9, 11.1 and 15 are the same as in r3, compared section by section.

## 3. DPT-PLAN-021 (S1): the source address in a list

Branch `plan/dpt-plan-021-read-1-source-address` from `main` `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. Text r1 at `c725fdd5b889b9efd226b4ec599171490f38c669`, SHA-256 `39f6256385f536e877912b06f0671a64f35102f0d9ce76f4cda30c99343cf936`. No PR.

- **What it proposes:** one sentence of READ-1 changes. The origin of a shown field in a list may carry its authorized source address, the same as in the answer for this one perfume. No other URL.
- **What stays:** complete origin, limits, permission, unavailable fields, the ban on private or unrestricted locators.
- **Checked:** no other accepted text keeps the address out of a list; the shared cases C-02 to C-08 and the website's check accept it already; the reading login needs no new right.
- **Calculated:** a list record has at most 30,240 bytes with name and brand, 58,136 with all four fields. One record always fits into 65,536 bytes.
- **It is an own task,** because it changes an accepted contract and needs an own verdict and an own Owner decision (P21-1).

## 4. The other parts

| Unit | State |
|---|---|
| **U01** | Unchanged. The security review of contract r14 waits for a reviewer (U1) |
| **U03**, #43 | Unchanged and frozen. No answer to E2 or E3 was handed over by the time of this report |
| **W-R7**, #44 | Unchanged |
| **U04-NB, U05-NB, U06-NB** | Not eligible. Conditions: [[2026-12-26_Core_Catalogue_Readiness_Handoff]] |
| **U07-B** | Not eligible. Its plan now has a list of what it takes over |

## 5. Decisions

| Kind | Decision |
|---|---|
| Owner, before this session | The publication of r3 on #63 |
| Independent reviewer | ChatGPT, planning only: seven findings closed, `CHANGES REQUIRED` for one point |
| Agent, routine; proposals until the plans are accepted | The split of the tests; the amendment as an own task |
| Not decided | P20-1, P20-2, P21-1 |

## 6. Checks

| Check | Branch of DPT-PLAN-020 | Branch of DPT-PLAN-021 |
|---|---|---|
| Quotes in the new texts, each compared with its source | All found | All found |
| Tests of the documentation validator | 27 of 27 | The same tests, not run a second time |
| Documentation validator (`--task IMP-P1-02`) | 51 messages, not a clean result: 50 are old links that stand in `main` in the same files, 1 is about a tool file that the branch does not change. **0 caused by this branch** | 1 message, the same tool file. **0 caused by this branch** |
| `git diff --check` | Clean | Clean |
| Scan of the added lines for private data and secrets | 0 hits | 0 hits |

**Not run:** T20-01 to T20-28, T20-W1 to T20-W11 and T21-01 to T21-06 as acceptance tests; tests of U03, database and website (no code changed); the trials of r2 and r3, as the reviewer asked; the confirmation of r4; the review of the amendment; every security review.

## 7. Limits

- **SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED,** and UP-G1 stays BLOCKED. A closed planning finding shows nothing about a running service.
- The calculation of sizes and the trial files lie only on the author's computer.
- The amendment does not say that a real source allows or demands its address, and not that the list page shows it.

## 8. Next action

The Owner decides about the publication: the new commits of #63, and one new Draft PR for DPT-PLAN-021. Then the Owner sends the two requests: [[DPT-PLAN-020_r4_Confirmation_Request]] and `DPT-PLAN-021_r1_Review_Request.md`. Beside it, unchanged: the answer of Technical Reviewer 1 (E2, E3), a technical reviewer for the rest (S1-R), a security reviewer for U01 (U1).

`SECURITY_APPROVAL=NO` · `IMPLEMENTATION_AUTHORIZED=NO` · `PRODUCTION_MUTATION_PERFORMED=NO` · `OWNER_MERGE_ONLY=YES`
