---
id: DPT-PLAN-017
project: DoomParfum By TK
type: task
status: planning-review-ready
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, read-contract, test-cases, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-017: shared READ-1 test cases

## Current Task

| Item | Value |
|---|---|
| Type | PLANNING, documentation only. Class B, §3.6 |
| Agent | Claude Code (author) |
| Branch, base | `plan/dpt-plan-017-shared-read-1-test-cases`, from `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4` |
| PR | Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) at `e22a90f0644f3bbd9bcf8b49c075cf4f43a759cf` (S1 to S3); S4 LOCAL_ONLY |
| State | **PLANNING REVIEW READY:** plan r3 checked by ChatGPT, READY, 7 of 7 findings closed ([[DPT-PLAN-017_r2_Findings_Response]], section 8); P17-1 answered YES by the Owner; receipt written. Not merged |
| Production mutation allowed | NO |

ID check on 2026-12-24: no branch, commit, note or PR used `DPT-PLAN-017` or `IMP-READ-01`.

## Goal

One plan for recorded, invented answers that the website and the future read service (U06) are both tested against. **In scope:** cases, expected results, empty states, limits, acceptance, dependencies. **Out of scope:** code, a service, a database, real data, a change of READ-1 or of the website's checks.

**Dependencies:** READ-1 accepted as a design (APP-05, APP-06). Nothing else.

**Accepted when:** a non-author has checked the final revision of the plan (no fresh session is required, see the response to r2, section 5), the Owner has answered P17-1, the one receipt is written, and the Owner merges. Building is a task of its own (proposed ID IMP-READ-01).

## Session register

### Session S1: plan r1

State: CLOSED. 2026-12-24. Class B. Starting SHA `b4244759a119996c317bcbb5122ff4a6118e6ff4`.

- **Work:** [[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]] r1 at `4f681a1d5743794909e856c3dbf90d824ed9dc81`, SHA-256 `243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297`.
- **Decisions:** routine agent decisions only (place and form of the files, both open to the review). No Owner or reviewer decision.
- **Checks:** 66 of 66 invented answers gave the listed result with an unchanged copy of the website's reader, in a temporary folder; the search results were equal in Node and Python; documentation validator 10/9 messages, all old links in two overview pages, none from the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** T17-01 to T17-10; B-01, B-02 and B-10 to B-12; the website's own tests (no code changed); independent review.
- **Limits:** the trial was made by the author, and its files were not kept.
- **Correction to the shared report:** 10/9 is the state of the work commit: 8 old links in two overview pages and 2 older messages about test evidence of the database scripts (1 in the second mode). With the two logs of this session the branch has 38/37 messages. All 28 additional ones are old links that already stand on `main`; none comes from the new text. The report is not edited.
- **Next action:** first publication as one Draft PR if the Owner allows it; planning review by a non-author; answer to P17-1; receipt.

### Session S2: publication, request for a review

State: CLOSED. 2026-12-24. Class A. Starting SHA `5adddcca432c024a7071e047e697c31efaef0a80`. Record task of this sprint. Full record: [[2026-12-24_DPT-PLAN-017_S2_Report]]; summary: [[2026-12-24_DPT-PLAN-017_S2_Summary]].

- **Publication event:** Draft [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) at the starting SHA, together with [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) at `c3ffab4`; read back at 15:02:34Z. The authorization has ended.
- **Work:** [[DPT-PLAN-017_r1_Review_Handoff]] at `b6e9feee1eafad6bb197bdaf78f86e89de39a127`. The plan is not edited.
- **Decisions:** the publication (Human Owner). None by a reviewer.
- **Checks:** preflight and read-back passed; all links open; documentation validator 38/37 messages, none from the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** T17-01 to T17-10; independent review.
- **Next action:** the Owner names a reviewer.

### Session S3: plan r2, answers to the planner findings

State: CLOSED. 2026-12-25. Class A. Starting SHA `6670081a7f812fc7166760d3fc0adace6ca01721`. Record task of this sprint. Full record: [[2026-12-25_DPT-PLAN-017_S3_Report]]; summary: [[2026-12-25_DPT-PLAN-017_S3_Summary]].

- **Received:** ChatGPT's assessment of r1, READY WITH CHANGES, preliminary, documents only, existing conversation; findings F17-01 to F17-05.
- **Work:** plan r2 at `104e85a5962712401b33416458605bd8d4993040`, SHA-256 `530292a173b7d3ec38b75f297b86ecb2c9be398bad13151110b7f39cbc6f9058`; [[DPT-PLAN-017_r2_Findings_Response]]; the r1 request is marked as superseded.
- **Decisions:** routine agent decisions only: four more cases, D-06 becomes S-01, the marks R, F and Z. P17-1: no recorded answer found. No finding is closed by the author.
- **Checks:** author's trial, 70 of 70 answers as listed with an unchanged copy of the website's code; B-04 to B-09 equal in Node and Python; numbers in plan and trial identical. Documentation validator 38/37 messages, none from the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Correction to S1:** it named B-01, B-02 and B-10 to B-12 as not run. B-03 was not run either; it is no search.
- **Not run:** B-01, B-02, B-03, B-10, B-11, B-12; T17-01 to T17-11; the website's own tests (no code changed); the check of r2.
- **IMP-READ-01:** not started, because #57 is not merged.
- **Next action:** publication of r2 if the Owner allows it; check by ChatGPT; answer to P17-1.

### Session S4: publication of r2, Owner answer to P17-1, plan r3, closeout

State: CLOSED. 2026-12-25. Class A. Starting SHA `e22a90f0644f3bbd9bcf8b49c075cf4f43a759cf`. Full record: [[2026-12-25_DPT-PLAN-017_S4_Report]]; summary: [[2026-12-25_DPT-PLAN-017_S4_Summary]].

- **Publication event** (publication authorization, Human Owner, "Publish both"): [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) from `5adddcc` to the starting SHA and [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) from `c3ffab4` to `37f980d4eee9727ba575d7b115b9c33fe643b869`, with both prepared descriptions, 2026-12-24T18:08:40Z. Read-back passed: both Draft, no auto-merge, `main` unchanged. The authorization has ended.
- **P17-1** (Human Owner decision, 2026-12-25): **YES.** The Owner's words: "P17-1: yes". Search compares text as the mock does today: part of a name or house, without regard to large and small letters, Unicode forms made equal (NFKC); `cafe` does not find `café`. The expected results B-04 to B-08 stay as they are in r2.
- **Plan not edited:** r2 is under review and keeps its SHA-256. Its section 6 still says that P17-1 is open; this entry is the later record. The sentence is corrected if the check leads to a new revision, otherwise the receipt names this entry.
- **Not covered by this decision:** the open choices of U06, a publication, a merge, the start of IMP-READ-01.
- **Check of r2** (independent reviewer decision, ChatGPT, existing conversation, documents only, 2026-12-25): READY WITH CHANGES; F17-01 to F17-05 CLOSED; two corrections of wording, F17-R2-01 and F17-R2-02.
- **Work after the check:** plan r3 at `62a1a63cb2973bd38a24887e141352ed091aeaaf`, SHA-256 `a7132c42b8e4fda1564b8c18a1e99d85c86b7ed13b1b891643820c2dc0bff86f`. This replaces the item "Plan not edited": section 6 now names the Owner's answer. Answers, cases, criteria count and scope unchanged.
- **Checks:** published r2 plus the prepared difference gives exactly the hash of r3; the 82 case lines are identical in r2 and r3; `git diff --check` clean.
- **Check of r3** (independent reviewer decision, same reviewer, documents only, 2026-12-25): **READY** for exactly the hash above; F17-R2-01 and F17-R2-02 CLOSED; none open.
- **Not run:** T17-01 to T17-11; the author's trial (no answer changed).
- **Next action:** publication of the closeout commit and Ready for Review, if the Owner allows it; Owner merge; then IMP-READ-01.

## Reports index

| Report | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-24_DPT-PLAN-017_S2_Report]], shared with DPT-PLAN-015 S26 | S2 | `95ca5e128d36f9556635d1e6479b283277359eb014bec4cc424d9ec256e37036` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-017_S2_Summary]], shared with DPT-PLAN-015 S26 | S2 | `58a2748bbace42bbad6d4e03ad9ae7c6c31e64a62bb659c33dbcbb1e9dc73b15` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-017_S3_Report]], shared with DPT-PLAN-015 S30 | S3 | `7d2be8e5f7ff2c7e208d40da338f88e6e5cce29e6908f96b8c46029c5761135e` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-017_S3_Summary]], shared with DPT-PLAN-015 S30 | S3 | `2d24ba3530843be60cc9fb1e71187a3acd82486dd3252f7188176fb56066bb14` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-017_S4_Report]] | S4 | `bcf00cececb14cf8c8c96aca6660fdc6db32471f16c65ae27f0b6cc1ebb5ca13` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-017_S4_Summary]] | S4 | `96ed4259eb51b044880ebda9d3534f7aee7cc2de2c6d3dd35cb8d67e38c0ddfb` | PUBLIC_SAFE |

The records of S1 are shared with DPT-PLAN-015 (§4.8). **They are not part of this branch or its PR.** Record task: DPT-PLAN-015, branch `docs/dpt-plan-015-live-catalogue-preparation` (Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50)), commit `c3ffab4ba01a32eea6745f6032e23e4398773f1f`. Availability: **ON BRANCH**, #50, since 2026-12-24.

| Path from the repository root | Session | SHA-256 |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-015/2026-12-24_DPT-PLAN-015_S25_Report.md` | S1 | `aa8e1b2bf4948cf00291ea8a14603958d68a81e7cd173644c19b33cba9e18e0a` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-015/2026-12-24_DPT-PLAN-015_S25_Summary.md` | S1 | `a12caef9805b1842d8ba9d53ae6d4d12e9958366cd4613ad231296742df0ae8c` |

## Receipt

[[2026-12-25_013015_DPT-PLAN-017_Shared_READ-1_Test_Cases_Planning]], `planning_review_ready`. The only one; never edited.
