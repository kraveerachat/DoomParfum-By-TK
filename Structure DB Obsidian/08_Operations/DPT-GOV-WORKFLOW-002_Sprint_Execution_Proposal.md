---
id: DPT-GOV-WORKFLOW-002-PROPOSAL
project: DoomParfum By TK
type: governance_proposal
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r5
tags: [doomparfum, governance, workflow, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Proposal: one sprint, several tasks, one report (PROPOSED, r5)

**The Owner answered W-1, W-2 and W-3 with yes on 2026-12-23. The rules are still not in force.** `AGENTS.md` and `DEVELOPMENT_WORKFLOW.md` are unchanged. The agreed text goes into both files in one commit of its own, and it applies only after the review and the Owner's merge. Until then every sprint follows the present rules.

| Revision | Change |
|---|---|
| r2 | Check against the existing rules, one sentence for `AGENTS.md`, limit of the publication form |
| r3 | Exact text for W-3; what each answer changes in practice |
| r4 | The three answers. A test of the text in both files found two places that did not fit; both are corrected in section 5. Reviewed on 2026-12-23: READY WITH CHANGES |
| **r5** | Answers the three findings of that review: where the one report lies and how other branches point to it; first publication of a new branch; earlier Owner decisions and the roles. W-1 to W-3 are carried out as before. Changed parts only: [[DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package]] |

## 1. Why

Since 2026-12-22 the Owner gives one instruction for several tasks and gets one report. This works, but the workflow describes only single tasks and sessions. Three things are unclear today:

| Gap | What happened |
|---|---|
| **Who may decide what** | Small wording choices, Owner answers and reviewer results appear in the same lists. The reader has to sort them |
| **What a publication covers** | Each one was limited to exact commits, but the form was agreed again every time |
| **Session records** | §4.7 asks for a separate report and summary for each session. In 18 short sessions (DPT-PLAN-015 S8 to S15, IMP-WEB-03 S9 to S13, LR-08 S3 to S7) only the entry in the task note was written. **That departs from the rule** and is stated here openly. Nothing is added afterwards under an old date, and a new rule would not make it right for the past |

## 2. Five kinds of decision and evidence

Every line in a sprint report belongs to exactly one kind.

| Kind | Who | Examples | Never |
|---|---|---|---|
| **1. Routine** | The agent that does the work, without asking | File names, order of work, wording of notes, tests in the approved scope, a local commit, a corrected number with a note | Scope, meaning of accepted text, rights, gates |
| **2. Owner decision** | Only the Human Owner, in writing | Merge, acceptance, a choice between options, naming a person, using private files, a changed plan | Assumed from silence or from a recommendation. **An earlier written decision stays valid, but only for what it was given for** |
| **3. Reviewer decision** | A person or model appointed for it that did not write the text | A result with findings on one exact version | Made by the author, read as an Owner approval, or used for another version |
| **4. Publication** | The Owner allows it, the agent carries it out | One push of named commits | Extended to later commits, or read as permission to merge |
| **5. Fixed evidence** | Nobody changes it | Receipts, committed reports, external reports, accepted text bound to a hash | Edited. A correction is a new record that names the old one |

If a point fits two kinds, the stricter one applies: 5, then 4, 3, 2, 1.

## 3. How a sprint runs

1. **Start.** The Owner names the workstreams, the limits and what is excluded. The agent reads the real state of Git and GitHub first.
2. **Sort.** Each workstream goes to its own task, branch and PR by the rules of §3.6. **A sprint never puts unrelated tasks into one PR.**
3. **Work.** Routine decisions are made and noted. A blocked workstream records its blocker; the others go on.
4. **Check.** Each branch gets its own checks. What was not run is named.
5. **Record.** One commit or a few for each branch; one sprint report on the branch of the record task, named at the start. The other branches point to it.
6. **End.** One message to the Owner: results, open decisions of kinds 2 to 4, and one publication list. Nothing is published with it.

**A sprint ends no gate.** Finishing all its work accepts nothing.

## 4. Form of a publication authorization

```text
PUBLICATION: <number of the list>
EXISTING PR:       <number> from <40 characters, on GitHub now> to <40 characters, local>
FIRST PUBLICATION: new branch <exact name>, not on GitHub now, no PR for this task yet
                   to <40 characters, local>
                   base main at <40 characters>
                   opens ONE Draft PR into main, title <text>
ALLOWED:     one push without force; the prepared description, SHA-256 <value>;
             <state change, or none>
NOT ALLOWED: merge, auto-merge, force, any other commit, branch or PR
ENDS:        after the check of the result; at <time, if the Owner names one>;
             or at once if a value above differs
```

One line for each target; only the lines that are needed. **A first publication is allowed only when the Owner names the new branch and the one Draft PR.** A permission for an existing PR never covers it. If the branch or a PR for the task already exists, the agent stops and asks.

Before the push, the agent checks every value, that nothing is lost, and that no private data or changed receipt is included. Afterwards it reads the result back and records the time and, for a new PR, its number.

**What the form does not do.** It does not replace §5.6. In the normal way, the agent publishes with its own limited GitHub identity. That identity does not exist yet (`AGENT_CREDENTIAL_REQUIRED`), so each publication with the Owner's login is a one-time exception that the Owner allows in writing. The form gives this exception exact limits.

## 5. Exact text

**In `DEVELOPMENT_WORKFLOW.md`.** A new §4.8 after §4.7:

> ### 4.8 Consolidated sprints
>
> The Owner may give one instruction for several tasks (a sprint). Each task keeps its own ID, branch, PR, checks and receipt (§3.6, §4.6). A sprint never combines unrelated tasks in one PR and closes no gate.
>
> Every decision or record in a sprint is marked as one of: *routine agent decision*, *Human Owner decision*, *independent reviewer decision*, *publication authorization*, *immutable evidence*. If two fit, the later one in this list applies.
>
> *Who decides:* the agent that does the work makes only routine decisions. A reviewer who was appointed for it, meets the conditions of §6.2 and of the Owner, and did not write the text gives the review result for one exact version, and nothing else. Neither of them makes an Owner decision. Silence or a recommendation is not an Owner decision. An earlier written Owner decision stays valid for exactly the task, version and purpose it was given for, until it ends or the Owner withdraws it; nobody extends it. If it is unclear whether it covers a case, the agent asks.
>
> *Publication:* an authorization names every target exactly. For an existing PR: its number, the commit on GitHub now and the commit to publish. For a first publication: the exact name of a branch that is not on GitHub yet, the commit to publish, the base commit on `main`, and permission to open one Draft PR for that task. It ends after the result has been read back, at the time the Owner named, or at once if a named value differs. It never covers later commits, another branch or PR, a merge or auto-merge. It limits a permission and does not replace the credential rules of §5.6.
>
> A blocked task records its blocker and does not stop the other tasks.
>
> *Records:* one execution report and one summary, both public-safe, are enough for all tasks of a sprint. This is an exception to §4.5 and to §4.7, its table and rules 8 and 9, only as follows:
>
> 1. **One place.** At the start the agent names one task of the sprint as the *record task*. Report and summary lie only in its topic folder and are committed only on its branch. They are not copied to other branches.
> 2. **One part for each task.** The report has a common part (tools, publication, shared checks) and one part for each task, beginning with the task ID. Each part gives every field of §11.3 for that task, with its own start and end commit of the work, PR state, checks and results, what was NOT RUN, limits, blockers, review decisions and state of the receipt. A total for the whole sprint does not replace them.
> 3. **Each task note** keeps its own session entry (§4.4) on its own branch, with its own checks and limits. Its Reports index names the shared report and summary: path from the repository root, SHA-256, branch of the record task, the commit that contains them, and where they can be read: `LOCAL_ONLY`, `ON BRANCH` with the PR number, or `ON MAIN`. The report is committed first, so that the other notes can name its commit. The record task names it in its next session or in its PR.
> 4. **No false availability.** A shared report that lies on another branch is never described as part of this PR, and never as available on GitHub before the check of §4.7 rule 10. If this PR is merged first, its description says where the report is. If the PR of the record task is closed without a merge, the same files, with the same SHA-256, go to another task of the sprint, and the notes are corrected.
> 5. **Not covered:** the one receipt for each task (§4.6), the report of a read-only reviewer (§4.7 rule 11), and anything sensitive. A sensitive task keeps its own private report, sanitized report and summary (§4.7 rules 4 to 6, §5.7).

**In `AGENTS.md`,** §8.1, at the end of "Session records", in the same commit (W-2):

> For a consolidated sprint, one execution report and one session summary on the branch of one named record task cover all tasks of the sprint, with a separate part for each task and under the conditions of `DEVELOPMENT_WORKFLOW.md` §4.8; every task note still gets its own session entry and names the shared report by path, SHA-256, branch and commit. Sensitive tasks, reviewer reports and receipts keep their own records.

Without this sentence the two files would contradict each other, and `AGENTS.md` ranks higher (§1.3).

**Roles (W-3).** §2 names Codex as the main coding agent and Claude Code as the alternative. The Owner named Claude Code as the main agent on 2026-12-22. The table follows that answer. This text replaces the two rows:

> | **Claude Code** | Primary Development Agent (Owner, 2026-12-22): แผน, code, tests, debugging, เอกสาร, commit/push/PR ตามสิทธิ์ | ไม่ Merge, ไม่ Force Push, ไม่แก้ Production โดยปริยาย, ไม่ออกนอก approved plan, ไม่ตรวจรับงานของตัวเอง |
> | **Codex** | Alternative Implementation/Review Agent เมื่อ Owner มอบหมาย | ข้อห้ามเดียวกัน และห้ามแก้ worktree/ไฟล์เดียวกันพร้อมกับ Claude Code โดยไม่แบ่ง scope |

The sentence "Routing by complexity" below the table becomes "**Routing (DPT-GOV-WORKFLOW-002, W-3):** Claude Code is the default. Codex or another agent is used when the Owner names it. The choice never waives an approval gate, the Owner-only merge, or reviewer independence."

**In `AGENTS.md`,** §9, two rows of the recommendation map (W-3, new in r4):

> | Code implementation/tests | Claude Code using existing repo | Codex when the Owner names it (`DEVELOPMENT_WORKFLOW.md` §2). Above tools are optional helpers, not replacements for tests |
> | High-complexity architecture / security / history reconciliation | Claude Code | Codex when the Owner names it; neither waives approval gates, the Owner-only merge or reviewer independence |

Today these rows name Codex beside Claude Code and for "follow-up implementation". Left as they are, `AGENTS.md` would overrule the new role table.

## 6. What stays

Two gates with the Owner's merge; one receipt for each task; independent review; the rules for private data (§5.7) and credentials (§5.6); all open security and data gates.

## 7. The Owner's answers

Human Owner, 2026-12-23. They agree to the content. They are not the review and not the merge.

| No. | Question | Answer |
|---|---|---|
| **W-1** | Add §4.8 from section 5? | **Yes** |
| **W-2** | One report and one summary for each sprint? | **Yes**, with the sentence in `AGENTS.md` |
| **W-3** | Update the roles? | **Yes** |

**The two corrections of r4** ("§4.5 and" in §4.8, and the two rows in `AGENTS.md` §9): the reviewer found that they follow from W-2 and W-3, and **the Owner agrees with them in principle** (2026-12-23). The exact text of r5 still needs the check of its changed parts and the Owner's merge.

Going back: remove §4.8 and the sentence in `AGENTS.md` §8.1, and restore the role rows. No code, data or gate depends on them.

## 8. Check against the existing rules

Done by the author on 2026-12-23, repeated for r5 against `main` `902cf087515a456667e3bec762ba866221c581f5`. It is not an independent review.

| Rule today | Effect of the proposal | Result |
|---|---|---|
| `AGENTS.md` §2, §2.1; workflow §3.6: one task, one branch, one PR; each request is classified | Applies to each workstream of a sprint | Agrees |
| `AGENTS.md` §3; workflow §11.3: tool decision and final report | Once for the sprint; the fields of §11.3 for each task separately | Agrees, exact since r5 |
| Workflow §1.3: order of the sources | `AGENTS.md` first | Agrees, if both files change together |
| **`AGENTS.md` §8.1; workflow §4.7: report and summary for each session** | One set for each sprint | Conflict, solved by W-2 with both texts |
| **Workflow §4.7, rules 8 and 9: report on the task's own branch, listed in its index** | Report only on the branch of the record task; the others point to it | Conflict found by the review, solved in r5 by five conditions |
| Workflow §4.7, rules 10 and 11 | Stay | Agrees |
| **Workflow §4.5: report and summary "Always"** | One set for each sprint | Conflict found in r4, solved by "§4.5 and §4.7" |
| Workflow §4.4, §4.5: entry in each task note | Stays | Agrees |
| Workflow §4.6: one receipt for each task | Stays | Agrees |
| Workflow §4.7, rule 4; §5.7: sensitive material | Own records, private files stay private | Agrees |
| Workflow §5.6: publishing and credentials | The form limits the one-time exception, also for a new branch with its first Draft PR | Agrees since r2; first publication since r5 |
| Workflow §6.2: independent review | Stays; the author never decides a review | Agrees |
| Workflow §2: role table | Names Claude Code first | Solved by W-3 |
| **`AGENTS.md` §9: two rows about Codex and Claude Code** | Follow the role table | Conflict found in r4, solved by the new rows |
| Workflow §7 and later: examples and prompts that name both agents | None; they only show who may be meant | Agrees, unchanged |

## 9. What each answer changes in practice

| Question | If yes | If no | Not affected by either answer |
|---|---|---|---|
| **W-1**, rules for sprints | Each line of a report says who decided it. A publication always names start and end commit, and ends after the check | Sprints go on as now, by the words of each instruction. The form has to be agreed each time | The Owner merges; one PR for each task |
| **W-2**, one report for each sprint | One report and one summary for all tasks. Each task note keeps its own entry with commit, checks and limits | Every task of a sprint gets its own report and summary | Receipts, private records, the final message to the Owner |
| **W-3**, roles | The table names the agent that really does the work. Codex works only when the Owner names it | The table keeps saying the opposite of the Owner's instruction of 2026-12-22 | An author never reviews its own work |

**Example.** The sprint of 2026-12-23 with the publication of this proposal worked on three tasks: the plan for the live catalogue, the plan for the pages without mock data, and this proposal. Under today's rule that means three reports and three summaries, six files. With W-2 it would be two files, on the branch of one of the three; the three entries in the task notes stay and point to them.

**What W-2 costs:** the hash of one report then stands in several task notes, a reader of one task has to skip the parts about the others, and for some time a note may point to a report on another branch. The five conditions in §4.8 are the answer to that.

**Until the merge, the present rules apply to every sprint, also to those already done.** The missing separate reports of the 18 sessions in section 1 stay missing and stay named.

## 10. Package for review and closeout

### What is reviewed

Only the text of section 5 in its two files. The author built it on a copy, without touching the files, and the change applied cleanly to `main` `902cf08`. SHA-256 with LF line ends:

| File | Today | With the text of section 5 |
|---|---|---|
| `AGENTS.md` | `44c9c28c2504a314f3f593904c412f3c2e5a7fd63580cb10ddf0a6f8e85fef84` | `008007e9044ecdd6ae1d4e798031f23640c591199eda8a35c5f02b3be587a509` |
| `DEVELOPMENT_WORKFLOW.md` | `34e8ff872c00b2b92f9829ce1cf4221ace4fb951a873ecd8d8a460c5070b1547` | `55124c962234172857766a6721bbca8a53e72d8ad74cac5ed24ec31c2789b507` |

Three lines change in `AGENTS.md`. In `DEVELOPMENT_WORKFLOW.md` three lines change and §4.8 is added. **Neither file is changed yet.** If `main` changes one of the files first, the hashes are made again.

### Result of the review of r4

ChatGPT, 2026-12-23, continued project conversation, documents only: **READY WITH CHANGES.** The report is stored unchanged; the limits the reviewer states and the answer to each finding are in [[2026-12-23_PR54_PR55_Bounded_External_Review]].

### Questions about r5

Only the changed parts: [[DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package]]. The reviewer has not written this text. Allowed results: `READY`, `READY WITH CHANGES`, `NOT READY`.

### Steps to the end

| Step | Who | State |
|---|---|---|
| 1. Answers W-1 to W-3 | Owner | Done |
| 2. Review of r4 | ChatGPT, not the author | Done: READY WITH CHANGES |
| 3. Publish r5 in Draft PR #54 | Owner allows, agent carries out | Open |
| 4. Check of the changed parts | A reviewer who has not written them | Open |
| 5. Add the text to both files in one commit; compare the hashes | Agent, when the Owner says so | Not done |
| 6. The one receipt; Ready for Review | Agent, after 4 and 5 | Not done |
| 7. Merge | Owner | Open |

The text is in force only after step 7.
