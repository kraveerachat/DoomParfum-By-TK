---
id: DPT-CORE-READINESS-2026-12-26
project: DoomParfum By TK
type: handoff
status: current
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, handoff, real-data, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Core catalogue: what is ready, what is missing, and the first step of each unit

Checked on 2027-01-01 (Bangkok) against `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` and GitHub. For the Owner, the reviewers and the next agent. States and Owner decisions: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]]. **This page authorizes nothing.**

**In one sentence: no core unit may be built today, and each open condition needs the Owner or a reviewer, not more work by an agent.**

## 1. U01, review of the claims: one page for the Owner

| Point | State |
|---|---|
| Contract r14 and its Gate Package | Frozen. SHA-256 compared again on 2026-12-26 and unchanged: contract `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3`, package `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92` |
| Planning findings U01-PR14-01 to -05 | Closed, confirmed on 2026-12-25 ([[2026-12-25_U01_r14_Delta_Confirmation]]) |
| Independent security review | **Not started, nobody named.** The planning review does not count for it |
| Papers for it | Ready and held privately by the Owner: checklist, message for the reviewer, one addition, list of hashes, form for the custody record |

**What the Owner does, in this order:**

1. **Name the reviewer (U1).** A person with security experience, or another model family that the Owner explicitly authorizes. Not Claude. On a computer and an account that no agent of this project uses.
2. **Follow the private checklist.** It says which files go, how the Owner computes the hashes on an own device, and how the reviewer gets them outside the chat. **No agent may do any of these steps.**
3. **Bring back the report,** or only its result and hash, if it stays private.
4. **Then decide Q-F** (does this reviewer count?). G-IND is met only by a READY without an open HIGH or MEDIUM finding **and** this decision.
5. **Then BatchA** with DATA-01, DATA-04, SEQ-01 and the name of the person who answers the claims (U3-P).

Until then: 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2. U03, stage D

Draft [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) at `21f73e90774f086e163f7de7d345725445820194`, code `2b78464`. **Frozen while Technical Reviewer 1 works on E2 and E3.** Nothing was received by 2026-12-26: no comment or review on GitHub, no file handed over.

| No. | Missing | Who |
|---|---|---|
| E2, E3 | Own runs: the B-2 correction; T11 with M6-PX | Technical Reviewer 1 |
| E1, E4, E5, E7 | One full run with a result for each of the 3 skips; T39 formally; T46 as a security reading; migration 009 with runbook and templates | **Nobody named (S1-R)** |
| E6 | Compare image s14b with s13a, or name s13a as the image | Nobody named; the Owner may decide the second way |
| E8 | Is the window rule separate from the code (AS-2b)? Then a decision of the Owner | Nobody named |
| E9 | No other HIGH finding is open | The same person, at the end |
| E10 | Record, receipt, merge | Agent, then Owner |

**When E2 and E3 arrive:** the agent records them unchanged on #43, together with the author's result for the file list test. **Not before:** no commit on #43.

## 3. W-R7, Draft #44

[#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) at `97ebb2ab7caac6452b8381e7acbd3040d32bb5c5`. **No conflict with `main`** (merged on a trial basis in memory; GitHub says the same). So nothing was changed: taking in `main` would only move the version that waits for its review. **Known for later:** #43 and #44 both add to `Agent_Run_Log.md` and `Change_Log.md`. Whichever is merged second must take in `main` and keep both sides. The HIGH finding and the operation gates stay open. It blocks stage O, not stage D.

## 4. U04-NB, storing (IMP-DB-02)

Plan: DPT-PLAN-018 r3, in force. MC-1 in force.

| Condition | State |
|---|---|
| Plan, MC-1, policy r4 | **Done** |
| U01 contract accepted, DATA-01 and DATA-04 answered, person for the claims named | Open: section 1 |
| U03 stage D accepted, with AS-2b | Open: section 2 |
| Security review of section 7, the write role | Open, nobody named. Request ready: [[2026-12-25_DPT-PLAN-018_Write_Role_Security_Review_Request]] |
| An exact task of the Owner for IMP-DB-02 | Open, last |

**First steps when all are met:** new branch from the newest `main`, after #43 is merged; the next free migration number after `009`; read `database/local.py` and run the existing database tests as a baseline; then write T18-01 to T18-21 first. The author's sketch is no starting code; it was not reviewed.

## 5. From U04 to U05 to U06

| Handed over | From | To | Fixed in |
|---|---|---|---|
| Stored perfume and brand with evidence, and the rule function "eligible" | IMP-DB-02 | IMP-DB-03, as the second, independent text of the rule | DPT-PLAN-018, section 6; T19-03 |
| `list_page`, `get_profile`, `final_check`; versions, mark, end date, time of the database | IMP-DB-03 | IMP-READ-02 | DPT-PLAN-019, sections 3, 4, 6 |
| Answers of READ-1, publication handle, confirmation request, encrypted hop | IMP-READ-02 | U07-B | DPT-PLAN-020 r4, **accepted as planning** (reviewer; Owner P20-1, P20-2), in force since the merge of #63. Section 11.1 there lists nine things that IMP-DB-03 must deliver. **Section 13 is what IMP-READ-02 must show; section 13.1 is what U07-B must show** (T20-W1 to T20-W11) |
| The shared cases in `web/tests/read-1-cases/` | IMP-READ-01 | All three; the only copy | DPT-PLAN-017 |

| Unit | Waits for |
|---|---|
| **U05-NB** (IMP-DB-03) | U04-NB on `main`; DATA-04; security review of DPT-PLAN-019, sections 2, 4, 5 and 7 (request ready: [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]]); **a decision about the source address in lists** (DPT-PLAN-020, section 7), because one of the two ways changes `list_page`. Way A is accepted as DPT-PLAN-021 r2 (reviewer; Owner P21-1), in force with the merge of [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64); its records name section 4 there beside T20-26; an exact task. **MC-2 is met.** T19-18 is not satisfied until this task shows it |
| **U06-NB** (proposed IMP-READ-02) | U05-NB on `main`; DPT-PLAN-020 merged: done; the merge of #64. **It does not wait for the website;** security review of its sections 4, 5, 8, 9 and 10 (request ready: [[2026-12-26_DPT-PLAN-020_Handover_Security_Review_Request]]); an exact task. By P20-2 this task also builds the service's side of the encrypted hop |
| **U07-B** | U06-NB on `main`; sign-in; H-1, H-2; UP-G1; an own plan, which takes over T20-W1 to T20-W11 and the duty to show a demanded notice (DPT-PLAN-021, section 3) |

## 6. For Workstream A (website, IMP-WEB-05)

**Nothing here changes the preview without data, and nothing needs an answer.** Its branch, files and containers were not touched.

| Point | Effect |
|---|---|
| `main` is `eb792e6`. MC-2 and DPT-PLAN-020 are in force | Documents only |
| New branch `plan/dpt-plan-020-read-service` | Changes these shared pages: `Project_Status`, `Backlog`, `Decision_Log`, `Change_Log`, `Agent_Run_Log`. If #56 is merged first, this branch takes in `main` and keeps both sides, and the other way round |
| For U07-B, later | Every answer that is used must be confirmed within 2 seconds. A list may hold fewer records than asked for, with a next page. The source address in a list is open: without an amendment a perfume may appear in a list only if its permission allows to leave the address out (DPT-PLAN-020, section 7). With DPT-PLAN-021 (accepted, in force with the merge of #64) the answer for a list carries the address; that alone does not put it on the page, **but if a licence demands a notice, each page that shows the value must show it, or not show the value.** The wording of test T20-26 for the time after that merge stands in DPT-PLAN-021, section 4. **What the pages must show for each refusal is now listed for you** in section 13.1 of DPT-PLAN-020 r4; it is required, not tested, and nothing of it is needed for the preview without data. FB-05, FB-06, FB-07 and FB-10 of your list are answered in section 11.2 there. For a brand, "Reviewed on" and "Rights checked on" say more than is known (DPT-PLAN-019, section 2) |

## 7. The way to the first visible perfume

```text
now, side by side   E2 and E3 ► rest of U03 stage D (S1-R)
                    U01 security review (U1) ► Q-F ► BatchA ► planning PR of U01
                    reviews of the write role, the reading login and the service (S1-R)
                    merge of DPT-PLAN-021 r2 (lists), #64
then                U04-NB ► U05-NB ► U06-NB ► U07-B, with invented rows
beside it           seven signed claims, identity by two people, look at the maker's page,
                    permission to store and to show, P18-6a, U03 stage O with W-R7
last                the Owner names the first real perfume
```

No date is given, because the first line waits for people.
