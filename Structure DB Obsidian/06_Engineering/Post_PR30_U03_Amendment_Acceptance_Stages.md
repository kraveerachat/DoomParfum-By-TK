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

> **PROPOSED, revision 1. Documentation only.** It takes effect only when it has been reviewed by someone who did not write it and the Owner has merged it. Until then [[Post_PR30_U03_Application_Principal_Contract_r7]] applies exactly as written.
>
> The Owner approved the **direction** on 2026-12-25: separate development acceptance from operational acceptance where the present order prevents legitimate development, and keep every operational, security, data-rights and independent-review requirement. That is not an acceptance of this text.
>
> Class **C** amendment (`DEVELOPMENT_WORKFLOW.md` sections 3.4 and 3.6), workstream [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]. It accepts no code, no test result and no review, and it authorizes no provisioning, no live access and no credential.

**The short version**

- U03 is accepted in two steps. **Stage D** (development): the code, on a throw-away database with invented data. **Stage O** (operation): real use.
- W-R7 describes what an *operator* does when a real database password is changed. It belongs to stage O. It no longer has to be merged before the *code* can be accepted.
- The known fault in the present window rule stays open and is named in every stage D acceptance. Until it is replaced, that rule must not be used for any real login.
- C-PROV gets an order of two steps, so that W-R7 and C-PROV no longer wait for each other. The Owner's decision OD-W7-5 (a) is unchanged.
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

All of the following, on the exact candidate commit and images:

1. Every test of section 9, in the wording that is effective on `main` at that commit, with its result. This includes U03-T45 and every row that the effective U03-T47 names.
2. U03-T39 by a formal verification, in the wording of AS-5.
3. U03-T46: the list of routines, types and languages reviewed and accepted as the allowlist.
4. The remaining B-2 conditions, and B-3 for the image that is accepted.
5. The independent review of section 10: the exact code, migration 009, the provisioning runbook and the test evidence, **on a disposable database.** A review by reading alone does not satisfy this.
6. No open finding of severity HIGH or above against the code, migration 009 or the templates.
7. An acceptance record that names every item left to stage O, and repeats AS-4 word for word.
8. The Owner's merge.

An amendment that is only proposed is not a condition of stage D. Code that needs a proposed amendment must not be part of the candidate, except as a test marked as an experiment and not counted as evidence.

### AS-3. Stage O: what is required

Stage D, and all of the following. None is reduced, replaced or postponed by stage D:

| Requirement | Source |
|---|---|
| A corrected window rule: the W-R7 amendment merged under its own gate, with PB-1, PB-2 and PB-3 resolved, the amended U03-T45 and U03-T47, and the interrupted R8 cases of U03-T36, run and independently accepted | W-R7 amendment, section 14 |
| C-PUBLIC-H resolved | Contract section 7.6 |
| C-REVAL, the read-only check of the live database (PR-7) | Contract sections 7.5 and 7.6 |
| PostgreSQL 16.16 or later on the live server (PR-8) | Contract section 4 |
| D-KC-C, D-TLS, and the live prerequisites of E14, among them the `pg_hba` restriction | Register; contract section 14 |
| C-PROV in the order of AS-4a, each step with its own authorization (PR-6) | Register; this amendment |
| Independent security review of the live procedure and of the live state | Contract section 10 |
| The Owner's explicit operational authorization | Contract section 4 |

### AS-4. The open fault in the window rule

> The window rule W-R7 of contract r7, section 5A, is **known to be insufficient.** On PostgreSQL 16.16 a connection that authenticated with the old password can stay invisible for longer than `authentication_timeout`, so two empty checks do not prove that none is left. A passed U03-T45 or U03-T47 in the wording of r7 shows that the listed cases behave as described. It does **not** show that the procedure is safe. The procedure must not be used for a real login, by anyone and with any authorization, until an amendment that replaces the rule is merged.

This is a prohibition and stricter than r7, which only withholds authorization. The fault stays recorded as open. Stage D neither closes it nor lowers its severity.

### AS-4a. The order of C-PROV

C-PROV is carried out in two steps. Each needs its own Owner authorization. This amendment gives neither.

| Step | Content | Needs before it | Must not contain |
|---|---|---|---|
| **C-PROV-A**, the server | The authenticated connection to the right server (PR-3 of the W-R7 amendment): TLS with `verify-full`, a certificate authority under C-PROV, the server key outside the data directory, channel binding; control of restore and failover; the operator ledger | Its own reviewed plan; PR-7 and PR-8 where the live server is touched | Creating, enabling or re-enabling any application login; a password for one; a row in `dpt.users`; any use of the window rule |
| **C-PROV-B**, the login | Creating the login and its first activation, with the merged replacement of the window rule | C-PROV-A accepted; W-R7 merged; C-PUBLIC-H, PR-6, PR-7, PR-8, D-KC-C, D-TLS and E14 | – |

So the order is C-PROV-A, then PB-2, then (with PB-1 and PB-3) the merge of W-R7, then C-PROV-B. **OD-W7-5 (a) stays as decided:** PB-2 is established by C-PROV before W-R7 is merged. Restore quarantine (contract section 5A, currency fence item 4) applies from C-PROV-A on.

### AS-5. U03-T39: how one stimulus is produced

In U03-T39, "drive every negative test" means: every negative case of section 9 is driven in the running container, with the exception of this closed list.

| Case | Why not in the running container | How it is driven instead |
|---|---|---|
| U03-T42, *(r5)*: a refresh result posted at D_r − 1 ms, at exactly D_r, and after D_r, for each named state of the waiter | An exact millisecond relative to an internal deadline cannot be produced from outside the process. Network and scheduling vary by more than that | (a) In-process against the same service code, with an injected clock, for every combination of time and waiter state. **And** (b) one representative case of the same mechanism in the running container (`bc_refresh_waiters`: one fetch, waiters refused, late result discarded), which passes through the same inspection of all outputs as every other case |

The expected result of U03-T39 is unchanged. So is the inspection of standard output, standard error, the log-driver configuration and the persisted container logs, for every case. The evidence lists the exception by name. Another exception needs another amendment.

This clause says how a stimulus is produced. It is not a statement that U03-T39 has passed. The formal verification is still to be done (AS-2, item 2).

## 3. What stage D allows, and what it does not

**Allows:** a later development unit (U04, U05, U06) may name "U03 stage D" as its prerequisite, for work on a disposable database with invented data.

**Does not allow**, by itself or together with anything else in this document:

- the start of any unit. Each still needs its own accepted contract, its own Owner task and its own review;
- a real login, password, account, realm, certificate or `dpt.users` row;
- any contact with the live database;
- an accepted claim or a stored product fact. That is decided in U01, U02 and U04;
- the use of the words "accepted" or "operational" for U03 without the stage.

The edges of [[Post_PR30_Dependency_and_Gate_Map]] stay as they are. In particular, provisioning of the real principal and scope still comes before the first real intake (its section "Independent lanes and the smallest useful slice").

## 4. Why this is not a way around a failed test

This is the question a reviewer should press hardest. The author's answer, to be confirmed or refuted:

1. **The fault is in an instruction for a person, not in the code.** In the U03 candidate (`service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`) the files under `service/principal/`, `service/app.py`, `service/config.py` and migration 009 contain no window, no `authentication_timeout` and no termination of another connection. `provision_subject.sql` creates a login that cannot log in, and names the rule in a comment only. The operator steps exist in tests.
2. **What the code itself must do does not depend on the rule.** The service refuses a binding whose record is `DISABLED`, whose generation does not match, or whose password the server refuses. These parts have their own tests, and stage D requires them.
3. **One place in the code names the check.** `service/principal/activation.py` accepts an `ACTIVE` record only if it carries a reference called `r7_zero_backends`. It checks the form of that reference and treats it as no proof (contract section 5A, "Marker authenticity and custody"). So the code records *that* an operator refers to a check, not that the check was good. The W-R7 amendment r15 does not change this field. If a later revision does, the code changes with it and needs a new review in stage O.
4. **One template deserves attention.** `deprovision_subject.sql` ends connections once, right after `NOLOGIN`, and then drops the role. It is for the disposable database only. AS-4 forbids its use for a real login as well.
5. **The requirement gets no weaker result.** It stays open, stays HIGH, must be written into every stage D acceptance, and blocks every real use without exception.

If the reviewer finds product code that relies on the rule, item 1 is wrong, and W-R7 belongs to stage D after all.

## 5. Options that were not chosen

| Option | Why not |
|---|---|
| OD-W7-5 (b): merge W-R7 as a design that must not be used | It changes a decision of the Owner of 2026-12-20, and does not help alone: PB-1 and PB-3 stay open, and T45 stays tied to them |
| Keep the order as it is and build C-PROV first | It makes development wait for a live server with its own five open gates |
| Take W-R7 out of U03 completely | A fault in the contract would lose its place. In stage O it keeps one |
| Put this text into the W-R7 amendment (Draft PR #44) | It would then be merged only after PB-1 to PB-3, which is the loop again. It would also change a text that is waiting for review at a fixed commit |
| Put it into the U03 implementation PR (Draft PR #43) | A change of acceptance needs a documentation PR that is merged first (workflow, section 3.4) |

## 6. Effect on the open PRs after a merge

| PR | What changes | What stays |
|---|---|---|
| Draft PR #43, U03 | It is judged against stage D. The merge of W-R7 is no longer a condition | All eight items of AS-2 |
| Draft PR #44, W-R7 | Nothing in its text. PB-2 has a named step (C-PROV-A) that does not need W-R7 | BLOCKED until PB-1, PB-2 and PB-3 are resolved, reviewed and merged by the Owner |

If the Owner does not merge this amendment, r7 and the present order stay in force, and both PRs stay blocked as they are.

## 7. What is not changed

The contract r7 outside section 10A and the one clause of U03-T39; the W-R7 amendment r15; A1-core; M6-PX r9; the stack ADR r4; SUS-1 r8; migrations 001 to 009; every recorded Owner decision; every receipt. U01, G-IND, Q-F and BatchA are not touched. No test was run for this document.

## 8. Inputs

| Input | Identity |
|---|---|
| Contract r7, on `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` | SHA-256 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| W-R7 amendment r15, branch `plan/p30-u03-wr7-standalone`, `Post_PR30_U03_Amendment_WR7_Standalone.md` | Commit `27e144bd3d4e78581adccabdf6feafe623c38156`, SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db` |
| U03 candidate, branch `feat/p30-u03-disposable-principal` | Commit `a917c26f093c088ec3a65484a0e3f7e0d0dff1e2`; `service/` tree `8ec25691b60aa4c4c930f079065f9859e1edd872`; migrations tree `f47fd77f8ba482b0211b5fad65a04869a407f287` |
| Owner decision on U03-T42 (OD-T42-S13, option (a), record DR-S14-2), same branch, `2026-12-21_IMP-APP-01_S14_Decision_Records.md` | It identified the clarification of AS-5 and did not make it |

## 9. Questions for the reviewer

1. **AS-1 to AS-3:** is every requirement of r7, the register and the W-R7 amendment in exactly one stage? Is one missing, or made weaker?
2. **Section 4:** is it right that no product code relies on the window rule? Check the candidate, not only this text.
3. **AS-4:** is the prohibition complete? Is there another place where the rule could be used for a real login?
4. **AS-4a:** can C-PROV-A really be done without the window rule and without an application login? Does it keep OD-W7-5 (a) as the Owner decided it?
5. **AS-5:** does the closed list cover exactly the approved exception, and nothing more?
6. Can any sentence be read as an authorization, or as a passed test?

Answer: `ACCEPT AS PLANNING` / `ACCEPT WITH CHANGES` (list them) / `CHANGES REQUIRED` (list them), with the commit that was read and what was not checked. The Owner decides after that.

## 10. Revisions

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-12-25 | First text |
