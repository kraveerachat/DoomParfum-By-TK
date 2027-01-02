---
id: IMP-APP-01-S18-TECHNICAL-EVIDENCE-INVENTORY
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-25
tags: [doomparfum, imp-app-01, p30-u03, w-r7, evidence, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# U03 and W-R7: the evidence that is still missing (#43 and #44)

One closed list for the person who is asked to do the technical review, and for the Human Owner, who names that person. Written by the author of the code (Claude Code). **It is not a review and closes nothing.** It uses the conditions D-1 to D-9 of the amendment about two acceptance steps ([#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59), revision 2, accepted as planning on 2026-12-25, **not in force before the Owner merges it**). Until then U03 is accepted only as a whole, and every line below is needed anyway.

**In one sentence:** the code is finished as far as the author can take it, and what is missing is another person who runs it.

## 1. What exactly is reviewed

| Item | Exact version |
|---|---|
| Service code and tests | Commit `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0`; `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`. Later commits on this branch change records only |
| Migrations 001 to 009 | Tree `f47fd77f8ba482b0211b5fad65a04869a407f287`; `009_application_principal.sql` SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d` |
| Runtime image s14b | Index `sha256:80ffcd1d4ed632b5c36bb5ef64b3e3a9ae055d02116a23976d678144092c1ecb`, platform manifest `sha256:ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e` |
| Runtime image s13a, accepted for B-3 | Index `sha256:2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883`, the **same** platform manifest |
| Test image s14b | Index `sha256:b751bb872b2d646afae213c3ddeaa85510474c4624a581cf51ec040ec24cc85b`. It holds the tests of `821ff4181d0bb243342110834106f555e2abaa49`; for M6-PX the tests of `2b78464` are mounted, or a test image is built from it |
| Database | `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` |
| List for T46 | `service/tests/allowlists/t46_candidate_s11.json`, blob `ea5e2b2e6756e221c40ea7f663934990927a2f30`, rows SHA-256 `4d33c5ee7551f76e45013aaf187dac95710563074ac61d4056bd348777b7da6f`. Status in the file: a candidate, not accepted |
| Runbook, `service/provisioning/README.md` | SHA-256 `9e6c9ef9d468d3feb004cb38538bef2fa3b2ec2eca75a55316b177ca0143f71a` |
| `provision_subject.sql`, `deprovision_subject.sql`, `rollback_009.sql` | SHA-256 `f25aaa447b87d9f41045373a5e68992c9526ab40e43e264b12372a337dcd87e2`, `ee5e1f273e5c12677bc3e4c752b960f61c03885a2a565ea6fef7f06dfda06943`, `a418e766f89b6aa71e8f48009a33ee1c7e51737dbe6597bc499ff65516a4e017` |
| Contract U03 r7 | SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| W-R7 r15 | Commit `27e144bd3d4e78581adccabdf6feafe623c38156`, SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db` |

## 2. Missing for stage D (development, #43)

"Author" is a result of the author. **It counts as information, not as evidence.**

| No. | Condition | What exists | What is missing | Kind |
|---|---|---|---|---|
| **E1** | D-1: all tests of section 9 and of T47, without list F | Last independent full run: `d3301de`, 578 tests, 574 passed, 4 skipped. Author: `2b78464`, 614 tests, 611 passed, 3 skipped | One full run on section 1, **and a result for each of the 3 skips,** section 2a. A skip is not a pass | Own run |
| **E2** | D-4: B-2, findings S13-B2-01 and S13-B2-02 | Author: correction `821ff41`, 106 tests, closure on both images | Read the difference from `d3301de`; repeat the closure and the counterexamples | Read, own run |
| **E3** | D-1: T11 with the rule M6-PX r9 | Author: 11 of 11 and 26 of 26 controls on a new database | The same on a new database, each control failing for its named reason | Read, own run |
| **E4** | D-2: formal T39 | Independent: both phases on s13a, before the clause AS-5. Formal T39 is open | Both phases on the accepted image, **after** AS-5 is in force; the nine T42 cases by manual clock, named as not driven in the container | Own run |
| **E5** | D-3: T46 | Candidate; the reviewer of S13 saw it unchanged | A security reading of each row and an exact match. After that the Owner accepts it as the allowlist | Security, own run |
| **E6** | D-4: B-3 | Accepted for s13a only | Compare s14b and s13a, **or** the acceptance names s13a as the image. The Owner decides | Comparison |
| **E7** | D-5: migration 009, runbook, three templates | Author's tests T18 and T19 | Review with an own run on a throw-away database. See section 3 for one correction before it | Security, own run |
| **E8** | D-7, AS-2b: is the window rule separate from the code? | Facts for and against, section 4 of the amendment. **No conclusion** | The four questions of AS-2b, answered with own evidence: `SEPARATE` or `NOT SEPARATE`. After that a decision of the Owner that names the lines of F. Without both, F blocks stage D | Security, own evidence |
| **E9** | D-6 | One known HIGH finding, the window rule, OPEN | An overall verdict that no other HIGH finding is open against code, migration, templates or runbook | Security |
| **E10** | D-8, D-9 | – | Acceptance record with the real result of every line; the one receipt; the Owner's merge | Author, then Owner |

**The list F keeps its outcome:** F-1 and F-2 NOT MET, F-3 to F-5 NOT ESTABLISHED.

### 2a. The three skipped tests

| Test | Why it is skipped in the normal run | How it gets a result |
|---|---|---|
| `test_static_startup`, `test_installed_set_equals_lock` | The lock file is not in the image | Mount `service/requirements.lock` read-only at `/app/service/requirements.lock`. **Author, 2026-12-25, S18: passed** on the test image of section 1, 17 of 17 in this file, no network. To be repeated by the reviewer |
| `test_s10_round2_remediation`, `test_expected_listing_is_git_ls_tree_of_the_commit` | Needs a Git checkout, and the image has none | Start it in a checkout with Git and the locked packages. **NOT RUN:** the author's computer has no `psycopg` outside the images, and nothing was installed for it |
| `test_db_inventory`, the comparison with the list of S3 | That list belongs to an older text of 009. The test first checks that only 009 differs | It cannot pass any more. The comparison is made by `test_comparison_with_successor_candidate` in `test_db_t46_s4`. **The reviewer decides** whether that is the same evidence. If not, it counts as NOT RUN and D-1 is not met |

## 3. One point to settle before E4 and E7

AS-4 of the amendment accepts an operator file only for a disposable database, and only if the file says so itself. **All four files say so.** None of them mentions that the window rule is **known to be insufficient,** and the runbook names the W-R7 procedure only as an open condition. A reader of `deprovision_subject.sql` does not learn that ending the connections once has the same gap.

| Point | State |
|---|---|
| Is it a condition? | Not by the words of AS-4. **The author recommends it,** because the fault is known and the files are what an operator would open |
| What | Comments in the three templates and one paragraph in the runbook. No SQL statement, no code, no test |
| Why decide it first | The T39 run ties the operator files to the commit under test (`service/tests/t39_stack.py`, `blob_listing`). A change after E4 makes a new T39 run necessary |
| Does it change the image? | No. `service/provisioning/` is not copied into it |
| Checks then | T18, T19 and the rollback rehearsal again; new hashes in section 1 |
| Who | The reviewer says in E7 whether it is needed. **Nothing was changed now** |

So the useful order is: merge of #59; the reviewer reads the four files; this correction, if wanted; then the runs on one final commit.

## 4. Missing for stage O (operation; W-R7, #44)

| No. | Requirement | State | Needed |
|---|---|---|---|
| **W1** | S12-W7-02 and S12-W7-03, both HIGH | r15 answers them; the review of 2026-12-25 is INCOMPLETE and closed neither | A design review at the exact commit. Reading is enough for this step |
| **W2** | Author's own remark on IL-1, IL-2 and NC-W7-14 (section 16.10) | Open | An answer in the same review |
| **W3** | PB-1 and PB-3 | UNSATISFIED | After W1 and W4. Runs on throw-away infrastructure with their own authorization, then independent acceptance |
| **W4** | PB-2 | UNSATISFIED | C-PROV-A on the live server, after every live gate. Not authorized |
| **W5** | Amended T45 and T47, and the interrupted cases of T36 | Not run in the amended wording | With W3 |
| **W6** | C-PUBLIC-H, C-REVAL, PostgreSQL 16.16 on the live server, D-TLS, D-KC-C, C-PROV-B, review of the live state | BLOCKED or open | Each its own authorization |

**#44 cannot be merged before W1 to W5,** in the order W1 and W2, W4, then W3 and W5 (section 14.1 of W-R7 r15). Nothing in stage D replaces a line of this table.

## 5. Who may do it

| Condition | For whom |
|---|---|
| Has written no line of the code, contract r7, an amendment or the storage plan | Everybody |
| States earlier involvement, and names the commits that were read and what was not run | Everybody |
| Own computer with Docker, own copy of the commits, images checked by digest; a new, empty database | "Own run" |
| Experience with PostgreSQL roles and sign-in | "Security" |
| Is named by the Owner before the work starts | Everybody |

- **Claude Code is the author and not eligible.** Contract r7, section 10, asks for a reviewer who did not write it and names the model family of the author.
- **ChatGPT** is eligible for reading: W1, W2 and the reading part of E2 and E3. It states that it runs nothing, so it cannot give E1, E4, E5, E7 or E8.
- **Any other AI agent** needs an explicit authorization by the Owner. None exists.
- **So the own runs need a person,** or a new decision of the Owner (S1-R).
- No credentials, live database or real data are needed for E1 to E9. The formal G-IND review of U01 is something else.

**Environment and first check:** [[2026-12-20_IMP-APP-01_S12_Review_Environment_Readiness]], sections 2 and 3, with the versions of section 1 above in place of the older ones. **Questions in detail:** [[2026-12-25_IMP-APP-01_S16_Consolidated_Review_Handoff]], parts A and B, and AS-2b of the amendment.

## 6. The smallest useful start

1. **W1 and W2, reading only.** They need no computer set-up and nobody has to wait for them.
2. **E2 and E3.** Two small test changes; with them no correction of the author is left without a second pair of eyes.
3. After the merge of #59 and the answer to section 3: **E1, E4, E5, E7, E8, E9** in one visit on one commit.

**What becomes free:** after stage D, U04 for name and brand may be built against U03, if its own conditions are met too. Real use stays blocked by section 4.

## 7. Answer form

```text
REVIEWER: name or model; "I wrote none of the reviewed texts or code": yes / no;
          earlier involvement
READ AT:  full commits and image digests
RUN BY ME: commands, environment, results; what was NOT RUN

E1 to E9, W1, W2: PASS / FAIL / INCOMPLETE, one reason each, with the evidence
E1: the three skips, one line each
E8: SEPARATE / NOT SEPARATE / NOT ANSWERED, with the four answers
NEW FINDINGS: number, BLOCKER / HIGH / MEDIUM / LOW, file or section, what goes wrong
```

A result of this form is no gate decision and no merge. It accepts no real login and no live access.
