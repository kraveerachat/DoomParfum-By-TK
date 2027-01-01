---
id: DPT-CORE-CONTINUITY-2027-01-01
project: DoomParfum By TK
type: continuity_pack
status: current
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, handoff, continuity, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DOOMPARFUM CHAT CONTINUITY PACK: BIG-01, core (PUBLIC_SAFE)

For the next agent or chat that has read nothing else. State of 2027-01-01, 21:30 (Bangkok). **Read GitHub again before you act:** heads and states below are a snapshot. This page authorizes nothing. It replaces [[2026-12-26_1330_DPT-PLAN-015_Core_Continuity_Pack]].

**BIG-01 is PARTIAL.** It is complete only when every criterion of U01 to U13, every required review and every merge by the Owner is verified.

## A. Identity

DoomParfum By TK: private perfume knowledge base. Programme: BIG-01, U01 to U13. Workstream B, core (Claude Code Desktop). Beside it Workstream A, website (Claude Code in VS Code). Owner: `human-owner`. Planner and planning reviewer: ChatGPT.

## B. Product and requirements

[[Requirements_Register]] (R01 to R31). Never a shop, never a checkout. Accepted designs: READ-1 and READ-BUDGET-1 ([[Post_PR30_First_Readonly_Web_Slice_ADR]]), SUS-1 r8, U03 contract r7. Owner decisions: [[Post_PR30_Owner_Decision_Register]], revision 15.

## C. Git truth

Repository https://github.com/kraveerachat/DoomParfum-By-TK, public. `main` = `eb792e6f834034ffb802c25ed70c209c8b0bb875`.

| PR | Branch | Head on GitHub, 14:03 UTC | State |
|---|---|---|---|
| [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) | `plan/dpt-plan-021-read-1-source-address` | `65e89de36f4a46365e4e1c9da5243e602efb6efd` | Draft. **Text accepted;** the closeout commits on top of this head are local |
| none yet | `plan/dpt-plan-022-notes-and-materials` | – | Local. Text r1 `f5ed370642a5c2f30ab8616e2662c423c1b529c9` |
| none yet | `plan/dpt-plan-023-my-cart` | – | Local. Text r1 `281a150f2ecfc9e62c2e13534d64129ab66d5c86` |
| none yet | `plan/dpt-plan-030-live-pages-connection` | – | Local, Workstream A. Head `5668a89627814df8899d357a1edc02202e4ca46b` |
| [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) | `feat/imp-web-05-pages-without-mock-data` | `1b3b5687f7560cf101e2f45520bdaf39a6247949` | Draft, Workstream A |
| [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) | `feat/p30-u03-disposable-principal` | `21f73e90774f086e163f7de7d345725445820194` | Draft, U03. **Frozen** |
| [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) | `plan/p30-u03-wr7-standalone` | `97ebb2ab7caac6452b8381e7acbd3040d32bb5c5` | Draft, W-R7, blocked |
| [#8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) | `codex/imp-p1-04-local-benchmark-restore` | `84dccb117971ab65e0bf39fa3d1d84a12d344f8d` | Draft, deferred, in conflict |

Worktrees: `.local/worktrees/dpt-plan-021-read-1-amendment`, `…/dpt-plan-022-notes-and-materials`, `…/dpt-plan-023-my-cart`. `…/dpt-plan-030-live-pages-connection` belongs to Workstream A.

## D. Planning gate

| Plan | Merged | Decisions |
|---|---|---|
| U02-NB policy r4 | #50, `a2487cd` | U02-A |
| Two steps of U03 | #59, `8dfd187` | S1-P |
| DPT-PLAN-018 r3, storing | #60, `508fb9f` | P18-1, P18-2 (MC-1) |
| DPT-PLAN-019 r4, reading | #61, `d2adca8` | P19-1, P19-2 (MC-2), P19-3 |
| DPT-PLAN-020 r4, service | #63, `eb792e6` | P20-1, P20-2 |
| **DPT-PLAN-021 r2, amendment to READ-1** | **No, #64.** Reviewer: ACCEPT AS PLANNING | **P21-1 yes** (2027-01-01). In force with the merge |
| **DPT-PLAN-022 r1, materials and notes** | No. Not reviewed | P22-1 to P22-3, **not asked yet** |
| **DPT-PLAN-023 r1, My Cart** | No. Not reviewed | P23-1, P23-2, **not asked yet** |
| **DPT-PLAN-030 r1, live pages** (Workstream A) | No. Not reviewed | In its own text |

## E. Implementation gate

**No core unit may be built.** U03 is built (#43), its acceptance is BLOCKED. Nothing else has code. Proposed IDs: IMP-DB-02, IMP-DB-03, IMP-READ-02, IMP-VOC-01, IMP-CART-01.

## F. Task map

All units with what is missing and who can move it: [[BIG-01_Completion_Map]]. The first step of each unit of the catalogue: [[2026-12-26_Core_Catalogue_Readiness_Handoff]]. **A finished preview (U07-A) is not a real catalogue.** No real perfume is stored or shown anywhere.

## G. Work completed since the last pack

Merge of #63 recorded; review of DPT-PLAN-021 r2 with its original; register revision 15; receipt; completion map; two new contracts with task notes and requests. Documents only.

## H. Tests and evidence

| Evidence | Result | Worth |
|---|---|---|
| Checks of the documents | [[2027-01-01_DPT-PLAN-015_S47_Report]], section 8 | Real, about documents only |
| Author's trials for DPT-PLAN-018 to -020, -022, -023 | All as expected | **No acceptance evidence.** Local files, hashes in the plans |
| Acceptance tests T18 to T23, T20-W | **NOT RUN** | T19-18 is NOT SATISFIED |
| Security reviews | **None done** | – |

## I. Known issues

SUS-1's gate for the controlled sending: BLOCKED / NOT DEMONSTRATED. UP-G1: BLOCKED. The HIGH finding of W-R7 is open. One write takes about 10 seconds once note lists are stored, without one more index ([[BIG-01_Completion_Map]], section 3). READ-1 has no field for a "note of changes"; if a licence demands one, it has to stand in the credit text that is stored with the permission (found by Workstream A, for the building of U04-NB).

## J. Obsidian truth

Task notes: [[DPT-PLAN-015_Real_Data_Readiness]], [[DPT-PLAN-021_READ-1_Amendment]]; `DPT-PLAN-022_U02_Notes_and_Materials` and `DPT-PLAN-023_U12_My_Cart` on their branches. Last session: S47, [[2027-01-01_DPT-PLAN-015_S47_Report]]. Reviews waiting: [[DPT-PLAN-015_Review_Handoff_Set]]. Decisions: [[Decision_Log]].

## K. Rights, privacy, security, production

Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. DATA-01, DATA-04 and SEQ-01 PENDING. G-IND NOT SATISFIED, Q-F PENDING, BatchA NOT AUTHORIZED. No security approval. No production system exists. **The review files of U01 are private and held by the Owner;** they never enter this repository or a chat.


## L. Important decisions and assumptions

- Name and brand come first (MC-1, MC-2).
- The database decides what is visible, not the service.
- An accepted text is not edited. A change gets its own text. **So whoever builds or accepts U05 or U06 reads DPT-PLAN-021, section 4, beside T20-26.**
- A note is a word, not a material; in doubt two notes (proposed, DPT-PLAN-022).
- A private write never uses `dpt_writer` or the login for reading (proposed, DPT-PLAN-023).

## M. Exact next action

| No. | Action | Who |
|---|---|---|
| 1 | Publish the closeout of #64 and set it to Ready for Review; create Draft PRs for DPT-PLAN-022 and DPT-PLAN-023 | Agent, **after an exact permission** |
| 2 | Merge #64 | Owner |
| 3 | Send `DPT-PLAN-022_r1_Review_Request.md` and `DPT-PLAN-023_r1_Review_Request.md` to ChatGPT | Owner |
| 4 | Take `main` into both branches, answer the reviews, ask P22-1 to P22-3 and P23-1, P23-2, one receipt for each. The merge of #64 is recorded on one of these branches, not in a PR of its own | Agent |
| 5 | Meanwhile: the contract for U13 (place, backup, a tried restore). Number DPT-PLAN-024, not used yet | Agent |

**Stop** if a merged text does not have the SHA-256 in its receipt, if a head moved without a reason, or if a step needs a permission that is not there.

**Beside it, only the Owner can move these:** the answer for E2 and E3; a technical reviewer for the rest (S1-R); a security reviewer for U01 (U1); then U3-P, A1-P, P2, I1-P, P18-6a; the listening test of #56.

## N. Do not

- Merge, auto-merge, force-push, push to `main`, or publish without an exact permission.
- Commit to #43 before the reviewer has answered. Change contract r14, r15 of W-R7, a receipt or a merged plan.
- Touch `web/`, #56, its worktree or the ports 3000, 3100 and 3101.
- Start U04 to U07-B, take in real data, or answer a claim, a right or an identity.
- Call a planning review a security review, or an author's trial acceptance.


## O. Keywords

BIG-01; DPT-PLAN-015, -018 to -023, -030; #43, #44, #56, #63, #64; MC-1, MC-2; P21-1, P22-1 to P22-3, P23-1, P23-2; IMP-DB-02, IMP-DB-03, IMP-READ-02, IMP-VOC-01, IMP-CART-01; S1-R, U1, U3-P, A1-P, P2, P18-6a; E1 to E10; T19-18; UP-G1, H-1, H-2.

## P. Prompt for the next agent or chat

```text
Project DoomParfum By TK, programme BIG-01, core (Workstream B). Read AGENTS.md,
DEVELOPMENT_WORKFLOW.md and then
"08_Operations/Handoffs/2027-01-01_2130_BIG-01_Core_Continuity_Pack.md".
Read main and the open PRs on GitHub first; the pack is a snapshot.
Go on with the first open row of its section M. Publish nothing without an exact
permission, never merge, and do not touch PR 43 or the website (PR 56, DPT-PLAN-030).
```
