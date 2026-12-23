---
id: DPT-GOV-WORKFLOW-002-PROPOSAL
project: DoomParfum By TK
type: governance_proposal
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r4
tags: [doomparfum, governance, workflow, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# Proposal: one sprint, several tasks, one report (PROPOSED, r4)

**The Owner answered W-1, W-2 and W-3 with yes on 2026-12-23. The rules are still not in force.** `AGENTS.md` and `DEVELOPMENT_WORKFLOW.md` are unchanged. The agreed text goes into both files in one commit of its own, and it applies only after the review and the Owner's merge. Until then every sprint follows the present rules.

| Revision | Change |
|---|---|
| r2 | Check against the existing rules, one sentence for `AGENTS.md`, limit of the publication form |
| r3 | Exact text for W-3; what each answer changes in practice |
| **r4** | The three answers. A test of the text in both files found two places that did not fit; both are corrected in section 5. Section 10 is the package for review and closeout |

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
| **1. Routine** | The agent, without asking | File names, order of work, wording of notes, tests in the approved scope, a local commit, a corrected number with a note | Scope, meaning of accepted text, rights, gates |
| **2. Owner decision** | Only the Human Owner, in writing | Merge, acceptance, a choice between options, naming a person, using private files, a changed plan | Assumed from silence, from a recommendation or from an earlier answer |
| **3. Reviewer decision** | A reviewer who may do it and did not write the text | A result with findings on one exact version | Made by the author, or read as an Owner approval |
| **4. Publication** | The Owner allows it, the agent carries it out | One push of named commits | Extended to later commits, or read as permission to merge |
| **5. Fixed evidence** | Nobody changes it | Receipts, committed reports, external reports, accepted text bound to a hash | Edited. A correction is a new record that names the old one |

If a point fits two kinds, the stricter one applies: 5, then 4, 3, 2, 1.

## 3. How a sprint runs

1. **Start.** The Owner names the workstreams, the limits and what is excluded. The agent reads the real state of Git and GitHub first.
2. **Sort.** Each workstream goes to its own task, branch and PR by the rules of §3.6. **A sprint never puts unrelated tasks into one PR.**
3. **Work.** Routine decisions are made and noted. A blocked workstream records its blocker; the others go on.
4. **Check.** Each branch gets its own checks. What was not run is named.
5. **Record.** One commit or a few for each branch; one sprint report.
6. **End.** One message to the Owner: results, open decisions of kinds 2 to 4, and one publication list. Nothing is published with it.

**A sprint ends no gate.** Finishing all its work accepts nothing.

## 4. Form of a publication authorization

```text
PUBLICATION: <number of the list>
FOR EACH PR: <number> from <40 characters, on GitHub now> to <40 characters, local>
ALLOWED:     one push without force; the prepared description; <state change, or none>
NOT ALLOWED: merge, auto-merge, force, any other commit, branch or PR
ENDS:        after the check of the result, or if a start value differs
```

Before the push, the agent checks both values, that nothing is lost, and that no private data or changed receipt is included. Afterwards it reads the result back and records the time.

**What the form does not do.** It does not replace §5.6. In the normal way, the agent publishes with its own limited GitHub identity. That identity does not exist yet (`AGENT_CREDENTIAL_REQUIRED`), so each publication with the Owner's login is a one-time exception that the Owner allows in writing. The form gives this exception exact limits.

## 5. Exact text

**In `DEVELOPMENT_WORKFLOW.md`.** A new §4.8 after §4.7:

> ### 4.8 Consolidated sprints
>
> The Owner may give one instruction for several tasks (a sprint). Each task keeps its own ID, branch, PR, checks and receipt (§3.6, §4.6). A sprint never combines unrelated tasks in one PR and closes no gate.
>
> Every decision or record in a sprint is marked as one of: *routine agent decision*, *Human Owner decision*, *independent reviewer decision*, *publication authorization*, *immutable evidence*. If two fit, the later one in this list applies. An agent makes only routine decisions. Silence, a recommendation or an earlier answer is not an Owner decision.
>
> A publication authorization names each PR with its exact start and end commit. It ends after the result has been read back, or if a start commit differs. It never covers later commits, a merge or auto-merge. It limits a permission and does not replace the credential rules of §5.6.
>
> A blocked task records its blocker and does not stop the other tasks.
>
> *Records:* for a sprint, one execution report and one summary in the topic folder of its main task satisfy §4.5 and §4.7 for all tasks of the sprint. Each task note keeps its own session entry with starting commit, checks and limits, and names the sprint report. A sensitive task still needs its own records.

**In `AGENTS.md`,** §8.1, at the end of "Session records", in the same commit (W-2):

> For a consolidated sprint, one execution report and one session summary cover all tasks of the sprint (`DEVELOPMENT_WORKFLOW.md` §4.8); every task note still gets its own session entry.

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

**For the Owner to see before the merge:** the two corrections of r4 follow from these answers, but the Owner has not seen their words yet: "§4.5 and" in the last paragraph of §4.8, and the two rows in `AGENTS.md` §9.

Going back: remove §4.8 and the sentence in `AGENTS.md` §8.1, and restore the role rows. No code, data or gate depends on them.

## 8. Check against the existing rules

Done by the author on 2026-12-23, repeated for r4 against `main` `902cf087515a456667e3bec762ba866221c581f5`. It is not an independent review.

| Rule today | Effect of the proposal | Result |
|---|---|---|
| `AGENTS.md` §2, §2.1; workflow §3.6: one task, one branch, one PR; each request is classified | Applies to each workstream of a sprint | Agrees |
| `AGENTS.md` §3; workflow §11.3: tool decision and final report | Once for the sprint, naming all tasks | Agrees |
| Workflow §1.3: order of the sources | `AGENTS.md` first | Agrees, if both files change together |
| **`AGENTS.md` §8.1; workflow §4.7: report and summary for each session** | One set for each sprint | Conflict, solved by W-2 with both texts |
| **Workflow §4.5: report and summary "Always"** | One set for each sprint | Conflict found in r4, solved by "§4.5 and §4.7" |
| Workflow §4.4, §4.5: entry in each task note | Stays | Agrees |
| Workflow §4.6: one receipt for each task | Stays | Agrees |
| Workflow §4.7, rule 4; §5.7: sensitive material | Own records, private files stay private | Agrees |
| Workflow §5.6: publishing and credentials | The form limits the one-time exception | Agrees since r2 |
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

**Example.** The sprint of 2026-12-23 with the publication of this proposal worked on three tasks: the plan for the live catalogue, the plan for the pages without mock data, and this proposal. Under today's rule that means three reports and three summaries, six files. With W-2 it would be two files; the three entries in the task notes stay.

**What W-2 costs:** the hash of one report then stands in several task notes, and a reader of one task has to skip the parts about the others. Each part therefore begins with the ID of its task.

**Until the merge, the present rules apply to every sprint, also to those already done.** The missing separate reports of the 18 sessions in section 1 stay missing and stay named.

## 10. Package for review and closeout

### What is reviewed

Only the text of section 5 in its two files. The author built it on a copy, without touching the files, and the change applied cleanly to `main` `902cf08`. SHA-256 with LF line ends:

| File | Today | With the text of section 5 |
|---|---|---|
| `AGENTS.md` | `44c9c28c2504a314f3f593904c412f3c2e5a7fd63580cb10ddf0a6f8e85fef84` | `dfe59239f607b3b75485b25e690a30e0fd79b4ed7be2148e5f381801ab1a6b80` |
| `DEVELOPMENT_WORKFLOW.md` | `34e8ff872c00b2b92f9829ce1cf4221ace4fb951a873ecd8d8a460c5070b1547` | `5262455f61d4e0e91ba04d1509d87cd586d4b1b40ede92cd1988bc69ce28991b` |

Three lines change in `AGENTS.md`. In `DEVELOPMENT_WORKFLOW.md` three lines change and §4.8 is added. If `main` changes one of the files first, the hashes are made again.

### Questions for the reviewer

The reviewer has not written this text. Allowed results: `READY`, `READY WITH CHANGES`, `NOT READY`.

1. Do both files say the same about reports, sprints and roles?
2. Does any sentence let an agent decide what belongs to the Owner or to a reviewer?
3. Can the publication form be read as a permission to merge or to publish later commits?
4. Does §4.8 weaken a rule about private files, credentials, receipts, or one PR for each task?
5. Is it clear that a sensitive task still needs its own records?
6. Are the 18 sessions without separate reports named honestly?

### Steps to the end

| Step | Who | State |
|---|---|---|
| 1. Answers W-1 to W-3 | Owner | Done |
| 2. Publish r4 in Draft PR #54 | Owner allows, agent carries out | Open |
| 3. Review of r4 | A reviewer who has not written it | Open |
| 4. Add the text to both files in one commit; compare the hashes | Agent, when the Owner says so | Not done |
| 5. The one receipt; Ready for Review | Agent, after 3 and 4 | Not done |
| 6. Merge | Owner | Open |

The text is in force only after step 6.
