---
id: DPT-PLAN-011-AMENDMENT-U03-ACCEPTANCE-STAGES
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning-amendment, application, p30-u03, acceptance, public-safe]
source_of_truth: "../../README.md"
---

# U03 amendment: two acceptance stages, the order of C-PROV, and one test wording (PROPOSED)

> **PROPOSED, revision 2. Documentation only.** It takes effect only when it has been reviewed by someone who did not write it and the Owner has merged it. Until then [[Post_PR30_U03_Application_Principal_Contract_r7]] applies exactly as written.
>
> The Owner approved the **direction** on 2026-12-25: separate development acceptance from operational acceptance where the present order prevents legitimate development, and keep every operational, security, data-rights and independent-review requirement. That is not an acceptance of this text.
>
> Class **C** amendment (`DEVELOPMENT_WORKFLOW.md` sections 3.4 and 3.6), workstream [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]. It accepts no code, no test result and no review, and it authorizes no provisioning, no live access and no credential.

**The short version**

- U03 is accepted in two steps. **Stage D** (development): the code, on a throw-away database with invented data. **Stage O** (operation): real use.
- **Stage D needs every one of its requirements passed.** A failed, skipped, missing or experimental result blocks it. A recorded result is not a passed one.
- **The window rule W-R7 has a known fault, severity HIGH. The requirements that rest on it are not met today, and this text does not call them met.** They stay stage D requirements, and block stage D, until an independent technical assessment shows that the code can be judged without them **and** the Owner decides so by name (AS-2b).
- C-PROV gets a preparing step in front, so that W-R7 and C-PROV no longer wait for each other. Every live gate applies to that step too. The Owner's decision OD-W7-5 (a) is unchanged.
- One sentence of test U03-T39 is made exact. The test itself is still to be done.

## 1. The problem

As recorded today, three things wait for each other:

```text
U03 accepted   needs  W-R7 merged              (task record: T45 and the amended T47 wait for W-R7)
W-R7 merged    needs  PB-2 set up by C-PROV    (W-R7 section 14; OD-W7-5 (a), Owner, 2026-12-20)
C-PROV         needs  the W-R7 procedure       (service/provisioning/README.md on the U03 branch)
```

U04 and U05 wait for U03. So the development of the catalogue waits for the set-up of a live database that nobody is allowed to start yet.

**The contract does not ask for this.** Its section 4 says that PR-6, PR-7 and PR-8 are no prerequisite for the disposable implementation, because they "concern the live database only". Its section 7.6 says that disposable implementation may proceed while live provisioning is blocked. What the contract lacks is a name for the two steps and a list of what belongs to which. This amendment adds that.

## 2. Normative text

The following rules are added to the contract as section 10A. AS-5 also applies to the row U03-T39 in section 9.

### AS-1. Two stages

U03 is accepted in two separate stages. Each needs its own evidence, its own review and its own Owner decision.

- **Stage D, development acceptance.** The U03 code, migration 009 and the provisioning templates are accepted for use in a disposable environment with synthetic data.
- **Stage O, operational acceptance.** U03 may be used with a real person, a real login or the live database.

"U03 accepted" without a stage means **both**. A document that relies on stage D alone says so.

### AS-2. Stage D: what is required

**What counts as passed.** A requirement is `PASS` only if every observation it asks for was made, in the place it names, on the exact candidate commit and image, and an independent reviewer has confirmed it. Nothing else satisfies a requirement: not `FAIL`, `NOT RUN`, `PARTIAL`, `BLOCKED`, a result of the author alone, or a result of a test marked as an experiment. A skipped case needs a written reason and another passed case that makes the same observation; otherwise it counts as `NOT RUN`.

| No. | Mandatory for stage D | Satisfied by |
|---|---|---|
| D-1 | Every test of section 9 and every row of the effective U03-T47, in the wording that is on `main` at the candidate commit, **except the closed list F of AS-2b** | `PASS` for each one |
| D-2 | U03-T39 in the wording of AS-5 | `PASS` in a formal, independent verification |
| D-3 | U03-T46: the list of routines, types and languages | Reviewed and accepted as the allowlist, and an exact match |
| D-4 | The remaining B-2 conditions, and B-3 for the image that is accepted | Closed by the independent reviewer |
| D-5 | The independent review of section 10: the exact code, migration 009, the provisioning runbook and templates, and the evidence | Done **with own runs on a disposable database.** Reading alone does not satisfy it |
| D-6 | No open finding of severity HIGH or above against the code, migration 009, the templates, the runbook or any requirement of this table | None open. **The fault of AS-4 counts here** unless F is released by AS-2b |
| D-7 | The list F | `PASS` for each line, **or** released by AS-2b |
| D-8 | An acceptance record that gives the real outcome of every line, names every item left to stage O, and repeats AS-4 word for word | Present |
| D-9 | The Owner's merge | Done |

One line that is not satisfied blocks stage D. The Owner may change this table only by another amendment, not in an acceptance record.

An amendment that is only proposed is no condition of stage D and no evidence for it. Code that needs a proposed amendment must not be part of the candidate, except as a test marked as an experiment.

### AS-2b. The requirements that rest on the window rule

The following closed list is called **F**. Each line asks for the same property: when the last check of the operator is over, no connection made with an earlier password is left, and none can still appear.

| No. | Requirement of contract r7 | Outcome today |
|---|---|---|
| F-1 | Section 5A, W-R7 (i) to (iv), as used by R7 and R8 (a), and the same rule in E18 | **NOT MET.** Known fault, HIGH (AS-4) |
| F-2 | U03-T47, row R-l: an authentication that is in progress "is either refused or becomes a backend that R7 terminates" | **NOT MET.** A counter-example is recorded on PostgreSQL 16.16: the rule reported completion, and the old password then opened a session |
| F-3 | U03-T47, rows R-e, R-k, R-o and R-r, as far as they rely on the same two checks | **NOT ESTABLISHED.** The listed cases ran as described. They do not show the property |
| F-4 | U03-T45: the clauses about the surviving backend, about a slow authentication, and about the time of the checks | **NOT ESTABLISHED,** for the same reason |
| F-5 | U03-T36: the cases that are interrupted inside R8 and end in a repeated R7 | **NOT ESTABLISHED,** for the same reason |

All other clauses of U03-T36, U03-T45 and U03-T47, and U03-T08 as a whole, are **not** in F. They belong to D-1.

**F is part of stage D.** A line may be left to stage O only if all three of these exist, in this order:

1. **An independent technical assessment of the separation** on the exact candidate. The assessor wrote neither the code nor the contract nor an amendment of it, and works with own technical evidence on a disposable database. Reading, or the author's section 4, is not enough. It answers:
   - Where do the service, migration 009, the templates, the runbook and the tests use the rule, or a result of it?
   - Assume that the rule has failed and that a connection with an earlier password exists. Does every requirement of D-1 to D-5 keep its result?
   - Which property of the whole system is lost in that case, and is it stated in the acceptance record?
   - The result is `SEPARATE` or `NOT SEPARATE`. A missing or incomplete answer counts as `NOT SEPARATE`.
2. **A decision of the Owner that names the lines of F** and leaves them to stage O. The merge of this amendment is not that decision.
3. **The acceptance record** (D-8) shows the released lines with their outcome of the table above, and never as passed.

With `NOT SEPARATE`, or without the decision, F stays in stage D, and stage D waits for the merged replacement of the rule.

### AS-3. Stage O: what is required

Stage D, and all of the following. Stage D reduces, replaces or fulfils none of them:

| Requirement | Source |
|---|---|
| A corrected window rule: the W-R7 amendment merged under its own gate, with PB-1, PB-2 and PB-3 resolved; then **every line of F passed in the amended wording**, that is the amended U03-T45 and U03-T47 and the interrupted R8 cases of U03-T36, run and independently accepted. This holds whether or not F was released from stage D | W-R7 amendment, section 14; AS-2b |
| C-PUBLIC-H resolved | Contract section 7.6 |
| C-REVAL, the read-only check of the live database (PR-7) | Contract sections 7.5 and 7.6 |
| PostgreSQL 16.16 or later on the live server (PR-8) | Contract section 4 |
| D-KC-C, D-TLS, and the live prerequisites of E14, among them the `pg_hba` restriction | Register; contract section 14 |
| C-PROV in the order of AS-4a, each step with its own authorization (PR-6) | Register; this amendment |
| Independent security review of the live procedure and of the live state | Contract section 10 |
| The Owner's explicit operational authorization | Contract section 4 |

### AS-4. The open fault in the window rule

> The window rule W-R7 of contract r7, section 5A, is **known to be insufficient.** On PostgreSQL 16.16 a connection that authenticated with the old password can stay invisible for longer than `authentication_timeout`, so two empty checks do not prove that none is left. The requirements that rest on this rule (list F) are not met. Cases of U03-T45 and U03-T47 that ran as described in r7 do **not** show that the procedure is safe. The procedure must not be used for a real login, by anyone and with any authorization, until an amendment that replaces the rule is merged.

This is a prohibition and stricter than r7, which only withholds authorization. The fault stays recorded as open, severity HIGH. Neither stage D nor a release of F closes it or lowers its severity.

**What the prohibition covers.** Stage D accepts each of these only for the use in the second column. An artefact that does not state this limit itself is not accepted.

| Artefact | Accepted use | Not covered by any acceptance of stage D |
|---|---|---|
| Contract r7, section 5A: rotation R1 to R8, initial activation, recovery after an interrupted R8; E18 | Disposable database, invented login | Every real login |
| `service/provisioning/README.md`, the runbook | The same | The same. It has to be written again for the merged replacement of the rule, and reviewed, before C-PROV-B |
| `provision_subject.sql` | The same. It creates a login that cannot log in | Its activation for a real person |
| `deprovision_subject.sql` | The same. It ends connections once after `NOLOGIN` and drops the role, so the same gap applies | Removing a real login |
| `rollback_009.sql` | Rehearsal on a disposable database | A live database |
| The operator steps in the tests | Tests | A template for an operator |
| An activation record with the reference `r7_zero_backends` | Shows that an operator names a check | Shows neither that the check was made nor that it was sufficient |

### AS-4a. The order of W-R7 and C-PROV

**Three levels.** A step belongs to exactly one, and an authorization for one level never covers the next.

| Level | What may happen | What it needs |
|---|---|---|
| **1. Planning** | Documents and reviews. No contact with a live server, no credential | A task of its own |
| **2. Controlled preparation or commissioning** | One named, reviewed set of steps, on disposable infrastructure or on the named live server. **Preparation** (S7, S9): no real application login, no user, no data of a person. **Commissioning** (S11): exactly the one named login and its first activation. In neither case use by the website | A separate Owner authorization that names the server and the steps, and every live gate below |
| **3. Normal use** | A real login, a real session | Stage O |

**A live step is not free of the live gates because no login exists yet.** The register blocks *live provisioning* without an exception (C-PUBLIC-H). The new step C-PROV-A therefore counts as live provisioning.

The register defines C-PROV as the login, its credential, the `dpt.users` row, the scope, the binding and the first activation, with the operator ledger and restore quarantine as preconditions. That is **C-PROV-B** here, unchanged. **C-PROV-A** is new. It only prepares the authenticated connection that the W-R7 amendment requires (its PR-3).

| Step | Level | Content | Needs before it |
|---|---|---|---|
| S1 | 1 | Independent review of the W-R7 amendment as a design; Owner decisions on open routes | – |
| S2 | 1 | Plan for C-PROV-A, reviewed | S1 |
| S3 | Its own | C-PUBLIC-H resolved, by the way the contract gives in section 7.6 | Its own review and authorization |
| S4 | Its own | C-REVAL, the read-only check of the live database (PR-7) | Its own authorization |
| S5 | Its own | PostgreSQL 16.16 or later on the live server (PR-8), checked again afterwards | Its own operational authorization |
| S6 | 1 | D-TLS decided | – |
| **S7** | 2 | **C-PROV-A:** TLS with `verify-full`, a certificate authority under C-PROV, the server key outside the data directory, channel binding; control of restore and failover; the operator ledger; restore quarantine from here on | S1 to S6, and the Owner's authorization for exactly this step |
| S8 | 1 | Independent acceptance of S7. **PB-2 is established only here** | S7 |
| S9 | 2 | Qualification of the routes for PB-1 and PB-3, with the amended U03-T45, U03-T47 and the U03-T36 cases, **on disposable infrastructure only** | S1, S8; its own authorization |
| S10 | 1 | Independent acceptance of that evidence, PB-1 to PB-3 resolved; then the Owner's merge of the W-R7 amendment | S8, S9 |
| **S11** | 2 | **C-PROV-B:** the login and its first activation, with the merged replacement of the window rule | S10; U03 stage D; PR-6, D-KC-C and the rest of E14; the runbook written again; independent security review of the live procedure; the Owner's authorization for exactly this step |
| S12 | 3 | Normal use | S11, the review of the live state, and stage O complete |

**No step waits for a later one.** S7 needs neither an application login nor the window rule, and it must not contain either: no login is created, enabled or enabled again, no password for one is set, no row in `dpt.users` is written. If its plan (S2) finds that it cannot be done under these limits, this order is wrong and comes back as an amendment.

**OD-W7-5 (a) stays as decided:** PB-2 is established before the W-R7 amendment is merged. The acceptance order of that amendment (its section 14.1) is kept: S1, then S7 and S8, then S9, then S10.

**Stage D is not in the chain S1 to S10.** Even with `NOT SEPARATE` there is no circle: stage D then waits for S10, and S10 does not wait for stage D.

**This text authorizes no step of the table.** All are open. Of S1, a review by reading was begun on 2026-12-25 and is not complete.

### AS-5. U03-T39: how one stimulus is produced

In U03-T39, "drive every negative test" means: every negative case of section 9 is driven in the running container, with the exception of this closed list.

| Case | Why not in the running container |
|---|---|
| U03-T42, *(r5)*: a refresh result posted at D_r − 1 ms, at exactly D_r, and after D_r, for each named state of the waiter (present, cancelled, past its own deadline). **Three times three, nine cases** | An exact millisecond relative to an internal deadline cannot be produced from outside the process. Network and scheduling vary by more than that |

**Two kinds of evidence replace them. Both are required, and neither stands for the other:**

| | Manual clock, in the process | Running container |
|---|---|---|
| Test | `test_s12_t42_refresh_waiters.py` | `bc_refresh_waiters` in phase 2 of the U03-T39 run |
| What is driven | The same service code (`ProviderCache`), with an injected clock and no network | The container image that is accepted, with a test issuer |
| Cases | All nine | **One:** two waiters share one refresh, and its valid result arrives after D_r |
| What it shows | The result is applied at D_r − 1 ms only, the same for every state of the waiter | One fetch, both waiters end at their own deadline, the late result is discarded, the next request works |
| What it does **not** show | Anything about the container, its streams, its log driver or its persisted logs | The exact limit at D_r − 1 ms and at D_r, and the cancelled waiter |
| Inspection of the outputs of U03-T39 | Not part of it | Full, as for every other case |

**None of the nine cases has been run in the running container, and no evidence may say so.** The list of the evidence names them as `NOT DRIVEN IN THE CONTAINER, MANUAL CLOCK`.

The expected result of U03-T39 is unchanged. So is the inspection of standard output, standard error, the log-driver configuration and the persisted container logs, for every case that runs in the container. Another exception needs another amendment.

This clause says how a stimulus is produced. It is not a statement that U03-T39 has passed. **Formal U03-T39 is open** until the independent verification (D-2).

## 3. What stage D allows, and what it does not

**Allows, once stage D is accepted:** a later development unit (U04, U05, U06) may name "U03 stage D" as its prerequisite, for work on a disposable database with invented data.

**Does not allow**, by itself or together with anything else in this document:

- the start of any unit. Each still needs its own accepted contract, its own Owner task and its own review;
- a real login, password, account, realm, certificate or `dpt.users` row;
- any contact with the live database;
- an accepted claim or a stored product fact. That is decided in U01, U02 and U04;
- the use of the words "accepted" or "operational" for U03 without the stage.

The edges of [[Post_PR30_Dependency_and_Gate_Map]] stay as they are. In particular, provisioning of the real principal and scope still comes before the first real intake (its section "Independent lanes and the smallest useful slice").

## 4. What is known about the separation, and what is not

**No conclusion is drawn here.** Revision 1 said that the fault lies only in an instruction for a person and that no code relies on the rule. The review of 2026-12-25 found that this is not verified. These are the facts from reading the candidate (`service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`), as a start for the assessor of AS-2b.

| Fact | Speaks for a separation | Speaks against it |
|---|---|---|
| The files under `service/principal/`, `service/app.py`, `service/config.py` and migration 009 contain no window, no `authentication_timeout` and no termination of another connection | The code does not carry out the rule | – |
| `service/principal/activation.py` accepts an `ACTIVE` record only with the references `r7_zero_backends`, `r8_probe` and `ledger`. It checks their form | The service treats them as no proof (contract section 5A) | The service becomes active **after** a step that rests on the rule, and cannot notice that the step was insufficient |
| The service refuses a `DISABLED` record, a generation that does not match, and a password that the server refuses | These have their own tests in D-1 | A connection that somebody opened with an old password **outside** the service is not seen by the service. Only the rule was meant to end it |
| The tests carry out the operator steps with the rule of r7 | They run on a disposable database | Results of U03-T08, U03-T36, U03-T45 and U03-T47 were obtained with it. Which of them would change is not examined |
| `deprovision_subject.sql` ends connections once | For the disposable database only | It has the same gap |

**What is lost for certain while the fault is open:** nobody can state that an old password is out of use after a change of the password. That is why AS-4 forbids every real use, whatever the assessment says.

## 5. Options that were not chosen

| Option | Why not |
|---|---|
| OD-W7-5 (b): merge W-R7 as a design that must not be used | It changes a decision of the Owner of 2026-12-20, and does not help alone: PB-1 and PB-3 stay open, and T45 stays tied to them |
| Keep the order as it is and build C-PROV first | It makes development wait for a live server with its own five open gates |
| Release F to stage O by this text alone, as revision 1 did | It took the author's reading as proof, and it let a recorded result stand for a passed one |
| Leave F in stage D without any way out | It is the present rule, and it stays the result if the assessment says `NOT SEPARATE`. The assessment decides, not the wish for a merge |
| Take W-R7 out of U03 completely | A fault in the contract would lose its place. In stage O it keeps one |
| Put this text into the W-R7 amendment (Draft PR #44) | It would then be merged only after PB-1 to PB-3, which is the loop again. It would also change a text that is waiting for review at a fixed commit |
| Put it into the U03 implementation PR (Draft PR #43) | A change of acceptance needs a documentation PR that is merged first (workflow, section 3.4) |

## 6. Effect on the open PRs after a merge

| PR | What changes | What stays |
|---|---|---|
| Draft PR #43, U03 | It is judged against the table D-1 to D-9. The merge of W-R7 is a condition only if F is not released | **Blocked** until all nine lines are satisfied. None is satisfied by this text |
| Draft PR #44, W-R7 | Nothing in its text. PB-2 has a named step (S7, accepted in S8) that does not need the merged W-R7 | BLOCKED until PB-1, PB-2 and PB-3 are resolved, reviewed and merged by the Owner |

If the Owner does not merge this amendment, r7 and the present order stay in force, and both PRs stay blocked as they are.

## 7. What is not changed

The contract r7 outside section 10A and the one clause of U03-T39, so also every test and its expected result; the severity and the state of the known HIGH finding; the W-R7 amendment r15; A1-core; M6-PX r9; the stack ADR r4; SUS-1 r8; migrations 001 to 009; every recorded Owner decision; every receipt. U01, G-IND, Q-F and BatchA are not touched. No test was run for this document.

## 8. Inputs

| Input | Identity |
|---|---|
| Contract r7, on `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` | SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| W-R7 amendment r15, branch `plan/p30-u03-wr7-standalone`, `Post_PR30_U03_Amendment_WR7_Standalone.md` | Commit `27e144bd3d4e78581adccabdf6feafe623c38156`, SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db` |
| U03 candidate, branch `feat/p30-u03-disposable-principal` | Commit `a917c26f093c088ec3a65484a0e3f7e0d0dff1e2`; `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`; migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287` |
| Counter-example of F-2: `service/tests/test_db_wr7_amendment.py`, `test_5_in_progress_auth_across_reduction`, on the same branch | Run by the author on a disposable PostgreSQL 16.16, session S3 of IMP-APP-01. Not run again for this text |
| Review of revision 1, ChatGPT, 2026-12-25: `CHANGES REQUIRED`, findings B-01 to B-03 | Recorded on the branch of Draft PR #50, `2026-12-25_Consolidated_Planning_Review.md` in the reports of DPT-PLAN-015 |
| Owner decision on U03-T42 (OD-T42-S13, option (a), record DR-S14-2), same branch, `2026-12-21_IMP-APP-01_S14_Decision_Records.md` | It identified the clarification of AS-5 and did not make it |

## 9. Questions for the reviewer of revision 2

Only what changed since revision 1:

| No. | Finding | Changed | Question |
|---|---|---|---|
| 1 | **B-01** | AS-2, AS-2b, AS-3, D-6, section 4 | Can any failed, skipped, experimental or author-only result still lead to stage D? Is F complete, and is its outcome stated truthfully? |
| 2 | **B-01** | AS-2b, points 1 to 3 | Is the assessment by somebody else, followed by a decision that names the lines, enough for a "separately approved operational requirement"? |
| 3 | **B-01** | AS-4, table | Does the accepted use of each template and procedure agree with the prohibition? |
| 4 | **B-02** | AS-4a | Is the order free of a circle? Is a live gate missing or weaker, above all for S7? |
| 5 | **B-03** | AS-5 | Is it clear everywhere which evidence comes from the manual clock and which from the container? |
| 6 | All | – | Can any sentence be read as an authorization, a passed test or an accepted separation? |

Answer: `ACCEPT AS PLANNING` / `ACCEPT WITH CHANGES` (list them) / `CHANGES REQUIRED` (list them), with the commit that was read and what was not checked. The Owner decides after that.

## 10. Revisions

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-12-25 | First text, commit `eb0ec509912bb031a1afdcb61fcf7d01aa1fe471`, SHA-256 `d48b7446c2d5e659ddb51b1a3efbc8d5919b7b3c2a506f25c2c551160cdb3313`. Reviewed: `CHANGES REQUIRED` |
| 2 | 2026-12-25 | **B-01:** table D-1 to D-9, only `PASS` counts; list F with its real outcome, part of stage D until an independent assessment and a decision of the Owner release it; accepted use of each template; section 4 gives facts and no conclusion. **B-02:** three levels, twelve steps, all live gates before C-PROV-A. **B-03:** the two kinds of evidence of the T39 exception side by side. AS-1, the prohibition and OD-W7-5 (a) are unchanged in substance |
