---
id: DPT-BIG-01-MAP
project: DoomParfum By TK
type: planning_support
status: current
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, roadmap, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# BIG-01: what is left until U01 to U13 are complete

For the Owner, both workstreams and the next agent. State of 2027-01-02. The units, their order and their tests come from [[Post_PR30_Dependency_and_Gate_Map]] and are unchanged; this page only says what is missing. **It authorizes nothing.** The Owner's direction: [[Post_PR30_Owner_Decision_Register]], section 25.3.

**Complete means:** contract merged, built, all its tests run with evidence, the required independent reviews done, accepted and merged by the Owner. **Today no unit of U01 to U13 is complete.**

## 1. State by unit

| Unit | Contract | Built | First thing that is missing | Who can move it |
|---|---|---|---|---|
| **U01** claims | r14, frozen; planning review done | – | Security review (U1), then Q-F, G-IND, BatchA | Owner, reviewer |
| **U02** identity | Names and brands: in force. **Materials and notes: DPT-PLAN-022 r2** ([#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)), **in force** since the merge on 2027-01-02 | Checker `IMP-VOC-01` (tool), built, Draft [#70](https://github.com/kraveerachat/DoomParfum-By-TK/pull/70), not reviewed | Review and merge of the checker; who fills the vocabulary. For real records: A1 (a person), P2 | Reviewer, Owner |
| **U03** sign-in | r7, two stages in force | Yes, [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), not accepted | The answer of Technical Reviewer 1 for E2 and E3; then a reviewer for the rest (S1-R). W-R7 [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) | Owner, reviewer |
| **U04** storing | Name and brand: in force. **Notes (U04-MN): DPT-PLAN-026 r1** ([#71](https://github.com/kraveerachat/DoomParfum-By-TK/pull/71)), not tried, not reviewed, not in force | No | For building: U01, U03 stage D, security review of the write role. For the text on notes: trial in a throw-away database, planning review, P26-1 to P26-3, merge. For its building also U04-NB | Reviewers, Owner |
| **U05** reading | Name and brand: in force. Notes: none | No | U04; security review of the reading login | Owner, reviewer |
| **U06** service | Name and brand: in force since the merge of #63 | No | U05; security review of the handing over | Owner, reviewer |
| **U07-A** pages without data | In force | Yes, [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56), 12 of 14 criteria | The answers of the listening test, then a second look | Owner, a person |
| **U07-B** live pages | **DPT-PLAN-030 r2 by Workstream A** ([#69](https://github.com/kraveerachat/DoomParfum-By-TK/pull/69)), r1 reviewed, r2 not confirmed | No | U06, H-1, H-2, UP-G1, sign-in, right to show | Workstream A, reviewers, Owner |
| **U08** image intake | **DPT-PLAN-027 r1,** file part tried, database part not, not reviewed, not in force | No | For the text: trial in a throw-away database, planning review, P27-1 to P27-4, merge. For building U02 to U04, or MC-5 if the Owner accepts it; security review. For use: permission for one exact file. **No usable file exists today** | Reviewers, Owner |
| **U09** image delivery | **DPT-PLAN-025 r3** ([#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68)), r2 reviewed, r3 not confirmed | No | Confirmation of r3, P25-1 to P25-3; then an amendment of U03 and of the map's wording, after the review of #43; U06 to U08 | Reviewer, Owner |
| **U10** data for matching | None. DPT-PLAN-022 is its base for words | No | U02, U04 with notes; DATA-04 | Agent for the text, later |
| **U11** matching method | None for real data | Only with invented data | U05, U10; two perfumes with accepted notes; the method | Owner, reviewer |
| **U12** cart, purchases, bottles, dashboard | **Part 1, My Cart: DPT-PLAN-023 r3** ([#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66)), r2 reviewed, r3 not confirmed. Parts 2 to 6: none | No | Confirmation of r3, P23-1, P23-2; U06, U07; a second login in U03 | Reviewer, Owner |
| **U13** private operation | **DPT-PLAN-024 r4** ([#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67)), r3 reviewed, r4 not confirmed | No | Confirmation of r4, P24-1 to P24-4; U06, U07; SEQ-01; permission to operate | Reviewer, Owner |

**Waits for nobody:** the database trials of the texts for U04-MN (DPT-PLAN-026) and U08 (DPT-PLAN-027), as soon as a throw-away database may run. The checker `IMP-VOC-01` (a tool for U02, invented words only) is built and waits for its review ([#70](https://github.com/kraveerachat/DoomParfum-By-TK/pull/70)). U12 part 2 rests on the text for the cart and is written after that is confirmed. **No other building task of the core is free, and no unit is completed by these two.**

## 2. What each unit has to show

"Map" = the column with tests in the merged map. All of it is NOT RUN, except where a result is named.

| Unit | Shown by |
|---|---|
| U01 | Map; the reviewed contract r14; every one of the 46 entries with an answer of a named person |
| U02 | Policy r4, section 7 (two named persons); T22-01 to T22-15 |
| U03 | E1 to E10 for stage D; list F for stage O ([[Post_PR30_U03_Amendment_Acceptance_Stages]]) |
| U04 | DPT-PLAN-018, its tests T18; for notes its own text, **with a limit for the time of one write** (section 3) |
| U05 | T19, with T19-18; T21. **The record names DPT-PLAN-021, section 4, beside T20-26** |
| U06 | T20-01 to T20-28; the 82 shared cases. **The record names DPT-PLAN-021, section 4, beside T20-26** |
| U07 | T20-W1 to T20-W11; the live 404; WCAG 2.1 AA with a person |
| U08, U10, U11 | Map; exact tests come with their contracts |
| U09 | Map; T25-01 to T25-17 |
| U12 | Part 1: T23-01 to T23-19. Parts 2 to 6 with their contracts |
| U13 | Map; T24-01 to T24-19, with one real restore of all parts |

## 3. Found on 2027-01-01: one thing that concerns four units

**The database checks its whole stock at every write, and keeps others waiting meanwhile.** Author's trial with invented data, one computer, no acceptance evidence:

| Stock | One small write |
|---|---|
| 1,480 perfumes with name and brand | about 0.45 seconds |
| The same with 13,320 note links | **about 10 seconds** |
| The same with one more index on the note names | about 1 second |

The service waits 1 second at most for this lock (DPT-PLAN-020, 8.2). So notes at full size would stop the website at every write. **The index and a measured limit are a duty of U04-MN** (DPT-PLAN-022, section 7; proposed in DPT-PLAN-026, section 9). Nothing is wrong today: no note is stored, and the first perfumes are few. The checks are not weakened. U05, U06 and U12 name the same point in their tests.

## 4. Who does what

| Workstream | Units | Plan numbers |
|---|---|---|
| **B, core** (Claude Code Desktop) | U01 to U06, U08 to U13, the core part of U07 | DPT-PLAN-022 to 029 |
| **A, website** (Claude Code in VS Code) | U07-A, U07-B, later pages | DPT-PLAN-030 to 039 |

The overview pages (status, backlog, logs, this page) are changed on one branch at a time. Since the merge of #65 that is the branch of DPT-PLAN-023 (#66).
