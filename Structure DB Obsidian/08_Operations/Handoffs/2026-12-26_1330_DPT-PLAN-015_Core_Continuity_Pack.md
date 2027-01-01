---
id: DPT-CORE-CONTINUITY-2026-12-26
project: DoomParfum By TK
type: continuity_pack
status: superseded
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, handoff, continuity, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DOOMPARFUM CHAT CONTINUITY PACK: core catalogue, planning closeout (PUBLIC_SAFE)

For the next agent or chat that has read nothing else. State of 2026-12-26, 13:30 (Bangkok). **Read GitHub again before you act:** heads and states below are a snapshot. This page authorizes nothing.

**Superseded on 2027-01-01 by [[2027-01-01_2130_BIG-01_Core_Continuity_Pack]].** The text below is unchanged.

**It is a partial handoff.** Open for the planning closeout: the merge of #63; the confirmation, decision, receipt and merge of #64. The preview of the website (#56) is still open too.

## A. Identity

DoomParfum By TK: private perfume knowledge base. Topic: DPT-PLAN-015, core catalogue foundation (Workstream B, Claude Code Desktop). Beside it: Workstream A, website (Claude Code in VS Code). Owner: `human-owner`. Planner and planning reviewer: ChatGPT.

## B. Product and requirements

[[Requirements_Register]] (R01 to R31). Never a shop, never a checkout. Accepted designs: READ-1 and READ-BUDGET-1 ([[Post_PR30_First_Readonly_Web_Slice_ADR]]), SUS-1 r8, U03 contract r7. Owner decisions: [[Post_PR30_Owner_Decision_Register]], revision 14.

## C. Git truth

Repository https://github.com/kraveerachat/DoomParfum-By-TK, public. `main` = `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`.

| PR | Branch | Head on GitHub at 13:00 | State |
|---|---|---|---|
| [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) | `plan/dpt-plan-020-read-service` | `08258e43cb62688c01ed8bb025a967af5555a4bc` | Draft. **Plan accepted;** the closeout commits on top of this head are local |
| [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) | `plan/dpt-plan-021-read-1-source-address` | `d9f9e1e5b38be2f301f4e16c7dd2232c067e6064` | Draft. r2 `462ede33e11f53009efe2ca6ef9142965b6d4b1e` is local and waits for the confirmation |
| [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) | `feat/imp-web-05-pages-without-mock-data` | `e95dead51c09314f2ad831897d4b3ba6864b06bd` | Draft, Workstream A |
| [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) | `feat/p30-u03-disposable-principal` | `21f73e90774f086e163f7de7d345725445820194` | Draft, U03. **Frozen** |
| [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) | `plan/p30-u03-wr7-standalone` | `97ebb2ab7caac6452b8381e7acbd3040d32bb5c5` | Draft, W-R7, blocked |
| [#8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) | `codex/imp-p1-04-local-benchmark-restore` | `84dccb117971ab65e0bf39fa3d1d84a12d344f8d` | Draft, deferred, in conflict |

Worktrees: `.local/worktrees/dpt-plan-020-read-service`, `.local/worktrees/dpt-plan-021-read-1-amendment`.

## D. Planning gate

| Plan | Merged | Decisions |
|---|---|---|
| U02-NB policy r4 | #50, `a2487cd` | U02-A |
| Two steps of U03 | #59, `8dfd187` | S1-P |
| DPT-PLAN-018 r3, storing | #60, `508fb9f` | P18-1, P18-2 (MC-1) |
| DPT-PLAN-019 r4, reading | #61, `d2adca8` | P19-1, P19-2 (MC-2), P19-3 |
| Records, register revision 13 | #62, `6816fd1` | – |
| **DPT-PLAN-020 r4, service** | **No, #63.** Reviewer: ACCEPT AS PLANNING | **P20-1 yes, P20-2 yes** (2026-12-26). In force with the merge |
| **DPT-PLAN-021, amendment to READ-1** | **No, #64.** r1: CHANGES REQUIRED, one point; r2 answers it | P21-1, **not asked yet** |

## E. Implementation gate

**No core unit may be built.** U03 is built (#43), its acceptance is BLOCKED. U04-NB, U05-NB and U06-NB have no code. Proposed IDs: IMP-DB-02, IMP-DB-03, IMP-READ-02.

## F. Task map

**Phases** ([[Roadmap]]): P0 documentation, in use. **P1 core foundation and catalogue, here.** P2 matching, P3 cart and ownership, P4 collection, P5 research and intake, P6 expansion: not started.

| Unit | State | Waits for |
|---|---|---|
| **U01** claims | Contract r14 frozen; planning findings closed | Security review (U1), then Q-F, then BatchA |
| **U02** identity | Names and brands in force; materials and notes have no contract | A1: a person (A1-P). Identities: a second person (P2) |
| **U03** sign-in | Built, blocked | Stage D: E1 to E10. Stage O with W-R7 |
| **U04-NB** storing | Plan in force | U01, DATA-01, DATA-04, U3-P, stage D, review of the write role, exact task |
| **U05-NB** reading | Plan in force | U04-NB, DATA-04, review of the reading login, #64, exact task |
| **U06-NB** service | Plan accepted, merge open | U05-NB, #63, #64, review of the handing over, exact task |
| **U07-A** pages without data | Built, 12 of 14 criteria (#56) | Listening test, second look, receipt, merge |
| **U07-B** live pages | Blocked | U06-NB, H-1, H-2, UP-G1, sign-in, own plan, texts, permission to show |
| **U08 to U13** images, matching, cart, deployment | Not started | The units above. [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 4 |

The first step of each unit: [[2026-12-26_Core_Catalogue_Readiness_Handoff]].

**A finished preview (U07-A) is not a real catalogue.** No real perfume is stored or shown anywhere.

## G. Work completed on these two branches

Plans, reviews with their originals, requests, register revision 14, the status pages, the receipt of DPT-PLAN-020. Documents only. Exact files: the receipt, and `git diff --stat origin/main...<branch>`.

## H. Tests and evidence

| Evidence | Result | Worth |
|---|---|---|
| Tests of the documentation validator | 27 of 27 | Real, about documents only |
| Documentation validator | 51 messages on #63, 1 on #64; 0 caused by the branches | **Not a clean result.** 50 are old links in `main` |
| Author's trials for DPT-PLAN-018, -019, -020 | All as expected | **No acceptance evidence.** Local files, hashes in the plans |
| Acceptance tests T18, T19, T20, T20-W, T21 | **NOT RUN** | T19-18 is NOT SATISFIED |
| Security reviews | **None done** | – |

## I. Known issues

SUS-1's gate for the controlled sending: BLOCKED / NOT DEMONSTRATED. UP-G1: BLOCKED. The HIGH finding of W-R7 is open. Two small details that the website found after r4 was accepted, both for the plan of U07-B and without a change here: a page of Next.js cannot answer with every status (FB-13), and row T20-W4 describes one page of today not quite exactly (FB-15).

## J. Obsidian truth

Task notes: [[DPT-PLAN-020_U06_Read_Service]], [[DPT-PLAN-015_Real_Data_Readiness]], and `DPT-PLAN-021_READ-1_Amendment` on the branch of #64. Last session: S46, [[2026-12-26_DPT-PLAN-015_S46_Report]]. Reviews waiting: [[DPT-PLAN-015_Review_Handoff_Set]]. Decisions: [[Decision_Log]].

## K. Rights, privacy, security, production

Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. DATA-01, DATA-04 and SEQ-01 PENDING. G-IND NOT SATISFIED, Q-F PENDING, BatchA NOT AUTHORIZED. No security approval. No production system exists. **The review files of U01 are private and held by the Owner;** they never enter this repository or a chat.

## L. Important decisions and assumptions

- Name and brand come first, everything else later (MC-1, MC-2).
- The database decides what is visible, not the service.
- A brand that cannot show its complete origin is not shown; the perfume stays (DPT-PLAN-019, E1 to E4).
- The service is accepted without the website; the website's part is T20-W1 to T20-W11.
- An accepted text is not edited. A change gets its own text (that is why DPT-PLAN-021 exists, and why the wording for T20-26 stands there).

## M. Exact next action

| No. | Action | Who |
|---|---|---|
| 1 | Publish the closeout of #63 and r2 of #64; set #63 to Ready for Review | Agent, **after an exact permission** |
| 2 | Merge #63 | Owner |
| 3 | Send [`DPT-PLAN-021_r2_Confirmation_Request`](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) to ChatGPT | Owner |
| 4 | Take `main` into the branch of #64. **Record there** the merge of #63, the answer for r2 and P21-1; write the one receipt; bring this page up to date | Agent |
| 5 | Merge #64 | Owner |

**Why this order:** #64 carries the last records, so no PR for records alone is needed. **Stop** if the plan on `main` does not have the SHA-256 in the receipt, if a head moved without a reason, or if a step needs a permission that is not there.

**Beside it, only the Owner can move these:** the answer for E2 and E3; a technical reviewer for the rest (S1-R), who can also read the write role, the reading login and the service; a security reviewer for U01 (U1).

## N. Do not

- Merge, auto-merge, force-push, push to `main`, or publish without an exact permission.
- Commit to #43 before the reviewer has answered. Change contract r14, r15 of W-R7, a receipt or a merged plan.
- Touch `web/`, #56, its worktree or the ports 3000, 3100 and 3101.
- Start U04 to U07-B, take in real data, or answer a claim, a right or an identity.
- Call a planning review a security review, or an author's trial acceptance.

## O. Keywords

DPT-PLAN-015, -018, -019, -020, -021; #43, #44, #56, #63, #64; MC-1, MC-2; P20-1, P20-2, P21-1; F20-R3-01, F21-01; IMP-DB-02, IMP-DB-03, IMP-READ-02; S1-R, U1, U3-P, A1-P, P2, P18-6a; E1 to E10; T19-18; UP-G1, H-1, H-2.

## P. Prompt for the next agent or chat

```text
Project DoomParfum By TK, core catalogue (Workstream B). Read AGENTS.md,
DEVELOPMENT_WORKFLOW.md and then
"08_Operations/Handoffs/2026-12-26_1330_DPT-PLAN-015_Core_Continuity_Pack.md".
Read main and the open PRs on GitHub first; the pack is a snapshot.
Go on with the first open row of its section M. Publish nothing without an exact
permission, never merge, and do not touch PR 43 or the website (PR 56).
```
