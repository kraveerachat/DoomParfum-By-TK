---
id: DPT-PLAN-015-S16-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S16: V1.2 ready to merge, one package for policy r3 and A1 (PUBLIC_SAFE)

2026-12-23. Claude Code, author. Branch `docs/dpt-plan-015-live-catalogue-preparation`, start `d0012e2abd3577015d04f94af246832edff96f17`. Content commit `fae599cf4e6ae18694f823d63554934722d1ecd5`. Documentation only. LOCAL_ONLY.

This report also covers the closeout of V1.2 (#48). Its branch gets no new commit, so that the Owner can merge exactly the version named in its receipt.

## 1. Tool decision

Existing tools only: Git, GitHub CLI, curl, Python. No installation, no connected service, no subagent. Git and Obsidian: written locally. Production: no change.

## 2. Publication event

One Owner authorization for three exact heads, used and ended. One atomic push, not forced. Read back from GitHub at 2026-12-23T07:45:35Z.

| PR | From | To | State |
|---|---|---|---|
| [#48](https://github.com/kraveerachat/DoomParfum-By-TK/pull/48) | `3f1c704ed179a6ad5ecb385d618cf8afdd6991da` | `8b001e6a82c605bc3b3ea055330c6469482bb099` | OPEN, **Ready for Review**, no conflict |
| [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) | `b5dc206527fe46502e0586083a1a3f1d584b927c` | `d0012e2abd3577015d04f94af246832edff96f17` | Draft, no conflict |
| [#51](https://github.com/kraveerachat/DoomParfum-By-TK/pull/51) | `b72c2d03ba66088ec73710ee67d8c4b95c58223b` | `f5d89665c6303a120d55c37d219eecd30cb947d4` | Draft, no conflict |

Descriptions equal the prepared texts; 54 of 54 links open. No auto-merge, none merged, `main` still `12f829a4e07907031d65060aceaef2b9aa1fa5a4`. #8, #43 and #44 are unchanged. This supersedes "LOCAL_ONLY" for S15, for S13 of IMP-WEB-03 and for S7 of LR-08.

## 3. V1.2 (#48): checklist for the Owner's merge

Checked by the agent: the receipt `2026-12-23_142924_IMP-WEB-03_Mock_Catalogue_V1_2.md` has SHA-256 `ff3c8a21b8b52e0f63a4c149151c49e44528a9fcb7049be9c87345e3707f0d80`, as recorded. It is the only one of this task and was added in one commit. The website folder is identical at the tested code `1f54af83276ca871594c402473c6a69fa2ff3080` and at the published head. GitHub reports no conflict, no open conversation and no required approval.

| Step | The Owner |
|---|---|
| 1 | Open #48. The last commit is `8b001e6`, the state is "Ready for review" |
| 2 | Know the limits: **a mock with invented data, for this computer only.** Not approved for live or shared use. One finding (WEB-01, spoken name of a list card) moves to U07. No outside person ran the tests |
| 3 | If wanted, look at the running demo once more, in Thai and in English |
| 4 | Choose **"Create a merge commit"**. Not "squash" and not "rebase", because the receipt names single commits |
| 5 | Say that it is merged |

### After the merge, prepared and not done

1. Read merge commit, time and parents from GitHub. Expected parents: `12f829a` and `8b001e6`. Compare the website folder on `main` with `1f54af8`.
2. Take `main` into #50 and #51. In a trial merge, only `Backlog.md`, `Agent_Run_Log.md` and `Change_Log.md` conflicted on each branch. Both sides are kept.
3. On #50: add the merge event to the task note of IMP-WEB-03, to the project status and to the backlog. The receipt is not edited.
4. The plan for the live pages (U07) can start only after #51 has been merged too.

## 4. Results

| Workstream | Result | Document |
|---|---|---|
| 404 amendment r5 | Compared with every 404 clause of contract r8: no contradiction. One question for the reviewer. Local commit `4753e82` on #51 | `2026-12-23_DPT-PLAN-011_LR08_S8_Report.md` |
| Policy r3 and A1 | **One package, two separate verdicts.** Both PENDING, no reviewer appointed | [[DPT-PLAN-015_U02_A1_Combined_Review_Package]] |
| U01 r14 | Both private files have the recorded hashes. Private manifest written, SHA-256 `4a031f13db4ab7d00295ae6c1e35f8ab53a0a55b6dfb7e82e279a50c41ae4a6e`; public summary added. Nothing was sent | [[DPT-PLAN-015_U01_Planning_Review_Handoff]], section 4 |
| U04 to U07 | Where each topic is planned; permission to store and to show for each field; one text for each state; order of work | [[DPT-PLAN-015_U04_U07_Task_Proposals]], sections 8 to 11 |
| U08 to U13 | U13 added; four separate branches after the first live catalogue | [[DPT-PLAN-015_U08_U12_Dependencies]] |
| All units | State, blockers, shortest way, open decisions | [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]] |
| Workflow | Proposal for sprints on its own local branch, commit `b1ed25e`. No rule changed | `DPT-GOV-WORKFLOW-002_Sprint_Execution_Proposal.md` |

## 5. Findings and corrections

1. **Old and new product.** Earlier pages said that a product no longer sold can keep a similar one OPEN "for ever". That is too strong: an old catalogue or a letter of the house may show it. But policy r3 does not say whether two documents of different dates count together. This is now a question for the reviewer. r3 is not edited.
2. **Mixed-up texts.** Several planning pages wrote "Unavailable" for a single value. The website says "Not available" for a value and "The catalogue is temporarily unavailable" for the list. The pages are corrected; the code was right.
3. **Outdated retrieval state** in two documents. Both now have a note with the newer state.
4. **Storage includes the source's own value.** The permission to store must cover both our value and the copy of the source's value beside it.
5. **Missing separate reports.** Sessions S8 to S15 have only their entry in the task note, although workflow §4.7 also asks for a report and a summary. Nothing is added under an old date. This session has both.

## 6. Checks

| Check | Result |
|---|---|
| Hashes of policy r3, A1, contract r8, amendment r5, receipt, both U01 files | All as recorded |
| Links in the package and in the handoff set | All open |
| Documentation validator | See the task note. Not a clean result |
| `git diff --check`, privacy scan | Clean, 0 hits |

**Not run:** unit, browser and database tests (no code changed); any independent, functional or security review; any request to the maker's site.

## 7. Unchanged

43 DEFER, 3 UNKNOWN, 0 ACCEPT. No identity accepted. DATA-02 in force word for word. Store and show: NOT GRANTED. L1, DATA-01, DATA-04 and SEQ-01 open. BatchA not executed. G-IND NOT SATISFIED. U03, W-R7, H-1, H-2, UP-G1 and all specialized reviews deferred as before.

## 8. Tool execution report

Used: Git (local commits, one authorized push before this session's work), GitHub CLI (one authorized publication, otherwise read-only), curl (public links), Python (documents, validator). Installed or changed: nothing. The private review folder got a manifest, renewed copies of public notes and a new hash list. Production: not touched.

## 9. Next

The Owner merges #48, sends the 404 request, and names a fresh reviewer for the package. Publishing S16 needs a new authorization.
