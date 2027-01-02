---
id: IMP-APP-01-S16-CONSOLIDATED-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-25
tags: [doomparfum, imp-app-01, p30-u03, b-2, m6-px, w-r7, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# U03 and W-R7: one review request for ChatGPT (#43 and #44)

For the Human Owner, who sends it, and for the reviewer. Written by the author (Claude Code). **It is not a review and accepts nothing.** It joins the open questions of [[2026-12-22_IMP-APP-01_S14_Consolidated_Successor_Review_Handoff]] and [[2026-12-22_IMP-APP-01_S15_Successor_Review_Handoff]], sorted by what a reader can answer without running anything. Both stay unchanged and valid.

| Part | Kind | Asked now |
|---|---|---|
| **A** | Documentation review: W-R7 r15 and the reading of T39 | Yes |
| **B** | Functional review by reading: the B-2 correction and M6-PX in the tests | Yes |
| **P** | Planning question: the order of the remaining U03 gates | Yes, no verdict |
| **C** | Security assessment with own runs | **No.** Listed so that nobody takes A and B for it |

## 1. Exact versions

Every commit under review is public on its Draft PR. Nothing has to be published first.

| Item | Version under review | Compared with |
|---|---|---|
| A1: W-R7 **r15** ([#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44)) | `27e144bd3d4e78581adccabdf6feafe623c38156`, document SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db` | r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` |
| B1: B-2 correction ([#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43)) | `821ff4181d0bb243342110834106f555e2abaa49` | `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` |
| B2: M6-PX in U03-T11 (#43) | `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`, `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872` | `821ff4181d0bb243342110834106f555e2abaa49` |
| Contract U03 r7 | SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` | on `main`, unchanged |

On 2026-12-25 `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` was merged into both branches. **None of these versions changed:** the `service/` tree, migrations 001 to 009, W-R7 r15, M6-PX r9 and the contract have the same hashes as before.

## 2. Where U03 stands

Three kinds of evidence, kept apart. **U03 acceptance is BLOCKED.**

| Topic | Accepted by a non-author, exact scope | Author's check only | Still open |
|---|---|---|---|
| Service code (`d3301de`; no file outside `service/tests/` changed since) | Technical ACCEPT, S13; own full run, 578 tests | Full run at `2b78464`: 614 tests, 611 pass, 3 skipped | Formal acceptance |
| T01 to T07, T09, T10, T12 to T19, T21 to T35, T37, T38, T40, T41, T43, T44 | Covered by that S13 run; no separate verdict for each row | Pass in the run at `2b78464` | Formal acceptance |
| T08, T36 | The same | Pass, without the cases that need W-R7 | Those cases, after W-R7 |
| T11, raw M6 at 005 and 006 | The rule M6-PX r9 (merged with #45) | The tests that apply it; 26 of 26 controls | **Part B2** |
| T20, **B-2** | REJECT in S13 (S13-B2-01, S13-B2-02) | Correction `821ff41` | **Part B1,** then an own run |
| T39 | Both phases passed in the S13 reviewer's own run on s13a | Not repeated since; no service change | **Question A2;** formal acceptance |
| T42, **B-3** | ACCEPT; Owner acceptance bound to image s13a and `d3301de` | s14b has the same runtime content | Extension to s14b |
| T45, amended T47 | – | The 61 rows of r7 are mapped to tests | Wait for W-R7 |
| T46, C-PUBLIC-H | Candidate accepted as review input only | – | BLOCKED |
| **W-R7** | S12-W7-01 closed (S13) | r15 answers S12-W7-02 and S12-W7-03 | **Part A1;** PB-1, PB-2, PB-3 unsatisfied |

## 3. Part A: documentation review

**A1. W-R7 r15, only the two residuals of the S13 review.** Read the [comparison r14 to r15](https://github.com/kraveerachat/DoomParfum-By-TK/compare/2adcda7c76e0ae56c7232d163fd69dce2bb0b20c...27e144bd3d4e78581adccabdf6feafe623c38156) and the [document](https://github.com/kraveerachat/DoomParfum-By-TK/blob/27e144bd3d4e78581adccabdf6feafe623c38156/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_U03_Amendment_WR7_Standalone.md), sections 6.1, 6.4 (vi), 6.6, 6.17 (b), 6.18 (c), 11, 12.2 (5) and 16.10.

1. **S12-W7-02:** does each full-flow control now name its first actual refusal, and is no guard asserted after it? Are target weakening and collateral bypass kept apart, with (F2), PR-1a, IL-8 and NC-W7-25 consistent?
2. **S12-W7-03:** after a foreign change of E, does every clause close the epoch and restart the count only in a fresh one? Is R-s item (8) now narrow enough?
3. Does a changed clause contradict an unchanged one?
4. The author's open remark on IL-1, IL-2 and NC-W7-14 (16.10): does it need a correction before W-R7 can be accepted as a design?

**A2. T39.** Contract r7, section 9: T39 says "drive every negative test" in the running container. T42 names refreshes posted at D_r − 1 ms, at D_r and after it. The Owner approved a manual-clock test for the exact milliseconds plus one representative case in the container (DR-S14-2). **Does the accepted text of T39 allow that, or is a clarification of T39 mandatory?** Background: S14 handoff, section 2.4.

## 4. Part B: functional review by reading

Judge the logic and the tests. The author's results are claims until somebody else repeats them.

**B1. B-2 correction,** [comparison](https://github.com/kraveerachat/DoomParfum-By-TK/compare/d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d...821ff4181d0bb243342110834106f555e2abaa49), three test files:

1. **S13-B2-01:** does the scanner now follow a process module through chained, tuple, walrus, loop and default bindings, and report what it cannot follow?
2. **S13-B2-02:** does the `shutil` gate refuse a rebound `lookup` parameter in body, decorators and defaults?
3. Are the two added `os.py` pins justified, and are the 131 earlier ones unchanged?
4. **If** the closure result is repeated (671 modules, 0 failures, 0 stale), does the exclusion of AnyIO 4.16.0 follow (Stack ADR r4, section 4.6)?

**B2. M6-PX in T11,** [comparison](https://github.com/kraveerachat/DoomParfum-By-TK/compare/821ff4181d0bb243342110834106f555e2abaa49...2b784642aa14b0a39a9c63bf3a6a837db06ab3a0), six test files, [report](https://github.com/kraveerachat/DoomParfum-By-TK/blob/1f2642e09300c6bbb2034e8d63e2afb9a90c5c65/Structure%20DB%20Obsidian/08_Operations/Reports/IMP-APP-01/2026-12-22_IMP-APP-01_S15_Report.md):

1. Are exactly the five conditions applied, only at 005 and 006, and in one run?
2. Is the raw result still reported when the rule passes?
3. Does each of the 26 controls require its named diagnostic?
4. Is the method for the four controls that touch 009 acceptable (report, point 1)?
5. Is setting other group members aside acceptable in a full run (report, point 2), or must the formal run use a fresh cluster?
6. Is `m6px_grammar.py` the classifier accepted with r9?

## 5. Part P: the order of the remaining gates

**The author's reading, to be confirmed or corrected.** It changes no gate.

```text
U03 acceptance ► T45 and amended T47 ► W-R7 merged
W-R7 merged    ► PB-2 established by C-PROV        (W-R7 section 14; OD-W7-5 (a), Owner, 2026-12-20)
C-PROV         ► C-PUBLIC-H, PR-7, PR-8 and the W-R7 operator procedure
                                                   (contract 7.6; service/provisioning/README.md)
```

W-R7 and C-PROV wait for each other, and U04 and U05 wait for U03. C-PROV is the provisioning of the **live** database. The contract itself separates the two: PR-6 to PR-8 are no prerequisites for the disposable implementation, and C-PUBLIC-H blocks live provisioning (section 7.6).

1. Is this reading right?
2. If it is, which planning step resolves it **while every gate for live use stays?** For example:
   - (i) OD-W7-5 (b), already listed in W-R7 section 15: W-R7 may be merged as a design that must not be operated before PB-2. This alone leaves PB-1 and PB-3 open;
   - (ii) accepting U03 in two steps: first the disposable implementation, later live use;
   - (iii) keeping the order, and naming what establishes PB-2 first.
3. Which merged document would need an amendment?

The Owner decides. An answer here is advice and no acceptance.

## 6. Part C: not asked, still required

Reading cannot replace these. Contract r7, section 10, asks for a review of code, migration 009, provisioning runbook and evidence **on a disposable database.**

| No. | Assessment | Needs |
|---|---|---|
| C1 | Own run of the B-2 closure and its counterexamples, and of T11 with the 26 controls | The exact images, Docker, a fresh PostgreSQL 16.16 |
| C2 | Does B-3 extend to the image s14b? | Comparison of the images themselves; then the Owner |
| C3 | Formal T39; T46 allowlist; C-PUBLIC-H | Security reviewer; then the Owner |
| C4 | PB-1, PB-2, PB-3 | Separately authorized work. Not authorized today |
| C5 | Review of the provisioning runbook | Security reviewer |

**Who does C1 is open.** A chat cannot run it, and another AI agent needs the Owner's explicit authorization. A person with Docker could do it. The formal G-IND review of U01 is separate and not touched by any part.

## 7. Do not reopen without new evidence

Service code at `d3301de`; B-3 on s13a; S12-W7-01; M6-PX r9; migrations 001 to 008; OD-T42-S13 (a); the directions OD-W7-3 to OD-W7-7, except for part P. Ledger: [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]].

## 8. Answer form

```text
REVIEWER: model and version; earlier conversations and planning advice on this project;
          "I wrote none of the reviewed texts or code": yes / no
READ AT:  commits; what could not be opened
NOT RUN:  what you did not execute

A1  S12-W7-02: CLOSED / NOT CLOSED, reason    S12-W7-03: CLOSED / NOT CLOSED, reason
    Questions 3 and 4                          Result: ACCEPT AS DESIGN / ACCEPT WITH FINDINGS / CHANGES REQUIRED
A2  Text allows the approved evidence: YES / NO, reason
B1  S13-B2-01, S13-B2-02: CORRECTED BY READING / NOT CORRECTED, reason
    Questions 3 and 4                          Result: ACCEPT / ACCEPT WITH FINDINGS / CHANGES REQUIRED (by reading only)
B2  Questions 1 to 6                           Result: ACCEPT / ACCEPT WITH FINDINGS / CHANGES REQUIRED (by reading only)
P   Questions 1 to 3, advice only
NEW FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, file and section, what goes wrong
```

## 9. After the answer

| Result | Then | Not closed by it |
|---|---|---|
| A1 good | Step 1 of W-R7 section 14.1, if the Owner accepts the reviewer for it | PB-1 to PB-3, T45, T47, the merge of #44 |
| A2: clarification mandatory | A narrow planning change of T39, by the Owner's decision | Formal T39 |
| B1 and B2 good | C1 is the next step for B-2 and T11 | B-2, U03 acceptance, the merge of #43 |
| Any finding | A targeted correction on the same branch and PR | – |

## 10. Message

```text
Please review two connected parts of DoomParfum By TK: U03 (Draft PR #43) and its
amendment W-R7 (Draft PR #44). Use the attached handoff
"2026-12-25_IMP-APP-01_S16_Consolidated_Review_Handoff.md". It names every version by its
full commit, links the comparisons and contains the answer form.

A  Documentation review: W-R7 r15 at 27e144bd3d4e78581adccabdf6feafe623c38156, only the
   residuals S12-W7-02 and S12-W7-03; and one question about the wording of T39.
B  Functional review by reading: the B-2 correction at
   821ff4181d0bb243342110834106f555e2abaa49 and M6-PX in U03-T11 at
   2b784642aa14b0a39a9c63bf3a6a837db06ab3a0.
P  One planning question about the order of the remaining gates. Advice only.

Give separate results for A1, A2, B1 and B2. Please say what you read, at which commit, and
that you ran nothing, if so. Part C of the handoff is a security assessment with own runs.
It is not part of this request, and a good result for A or B does not replace it.
Do not accept U03, B-2, T39, T46, W-R7 for operation, or a merge.
```
