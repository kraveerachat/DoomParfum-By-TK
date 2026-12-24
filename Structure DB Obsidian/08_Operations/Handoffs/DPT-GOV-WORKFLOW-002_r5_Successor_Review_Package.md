---
id: DPT-GOV-WORKFLOW-002-R5-PACKAGE
project: DoomParfum By TK
type: review_handoff
status: pending-second-check
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, governance, workflow, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Rules for sprints, revision 5: changed parts and answers

For the reader of the second check. Written by the author (Claude Code); it is not a review. **State: PENDING.** `AGENTS.md` and `DEVELOPMENT_WORKFLOW.md` are not changed; nothing here is in force.

| | Commit | SHA-256 of the proposal |
|---|---|---|
| Revision 4, reviewed | `b99a976650297226165ad409162465ceb49ea17e` | `7e50c5f700767673c20e68f8180fc8bfb4f1d9bbeea717e4296e6baa4784c2f1` |
| **Revision 5, to check** | `a9cbf5f32058b80ac1f288c6049c6ad53d614f28` | `585b6660efff40abb79d249234c1b980459f166efbde72d0bb8b95e73831edb4` |

First review and its limits: [[2026-12-23_PR54_PR55_Bounded_External_Review]].

## 1. Answers to the findings

| Finding | Answer |
|---|---|
| **W4-B01** One report, several branches | The exception now names §4.7, its table and rules 8 and 9. One *record task* holds the only copy. The report has one full part for each task with the fields of §11.3. Every other task note points to it by path, SHA-256, branch and commit, and says honestly whether it is local, on a branch or on `main`. Two cases are settled: this PR is merged first, or the PR of the record task is never merged |
| **W4-B02** First publication | A second line in the form and in §4.8: exact new branch that is not on GitHub yet, exact commit, base commit, one Draft PR. The Owner has to name it; a permission for an existing PR never covers it. Merge stays with the Owner, and §5.6 stays |
| **W4-B03** Decisions and roles | "An earlier answer is not an Owner decision" is gone. An earlier written decision stays valid for exactly its task, version and purpose. The working agent, the appointed reviewer and the Owner each have their own sentence |

**The two corrections of revision 4** are unchanged. The first reader found that they follow from W-2 and W-3. The Owner agrees with them in principle (2026-12-23).

## 2. New text in §4.8 of `DEVELOPMENT_WORKFLOW.md`

The other paragraphs of §4.8 are the same as in revision 4, except that "An agent makes only routine decisions …" moved into "Who decides".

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

## 3. New sentence at the end of "Session records", `AGENTS.md` §8.1

> For a consolidated sprint, one execution report and one session summary on the branch of one named record task cover all tasks of the sprint, with a separate part for each task and under the conditions of `DEVELOPMENT_WORKFLOW.md` §4.8; every task note still gets its own session entry and names the shared report by path, SHA-256, branch and commit. Sensitive tasks, reviewer reports and receipts keep their own records.

## 4. The form, section 4 of the proposal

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

## 5. The two files after the change

Tested on copies of `main` `902cf08`; the change applies cleanly. LF line ends:

| File | Today | With the text of revision 5 |
|---|---|---|
| `AGENTS.md` | `44c9c28c2504a314f3f593904c412f3c2e5a7fd63580cb10ddf0a6f8e85fef84` | `008007e9044ecdd6ae1d4e798031f23640c591199eda8a35c5f02b3be587a509` |
| `DEVELOPMENT_WORKFLOW.md` | `34e8ff872c00b2b92f9829ce1cf4221ace4fb951a873ecd8d8a460c5070b1547` | `55124c962234172857766a6721bbca8a53e72d8ad74cac5ed24ec31c2789b507` |

Not changed since revision 4: the two role rows, the routing sentence, the two rows in `AGENTS.md` §9.

## 6. Message for the reader

The Owner sends it after the publication. `<HEAD54>` stands for the commit that contains this page, which the page itself cannot know; the message with the finished address is handed over with the publication packet.

```text
You are asked for a short second check of one proposal for working rules. Please check
only what changed since the review of 2026-12-23. You must not have written any part
of it. The reader of revision 4 may do it. No account, code or private file is needed.

CHANGED PARTS AND ANSWERS (this page is enough to start):
https://github.com/kraveerachat/DoomParfum-By-TK/blob/<HEAD54>/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-GOV-WORKFLOW-002_r5_Successor_Review_Package.md
PROPOSAL, revision 5, commit a9cbf5f32058b80ac1f288c6049c6ad53d614f28:
https://github.com/kraveerachat/DoomParfum-By-TK/blob/a9cbf5f32058b80ac1f288c6049c6ad53d614f28/Structure%20DB%20Obsidian/08_Operations/DPT-GOV-WORKFLOW-002_Sprint_Execution_Proposal.md
Rules in force today:
https://github.com/kraveerachat/DoomParfum-By-TK/blob/902cf087515a456667e3bec762ba866221c581f5/AGENTS.md
https://github.com/kraveerachat/DoomParfum-By-TK/blob/902cf087515a456667e3bec762ba866221c581f5/DEVELOPMENT_WORKFLOW.md

  C1 W4-B01: is it clear where the one report lies, what each task keeps, and that a
     report on another branch is never called available too early?
  C2 W4-B02: can a new branch with its first Draft PR be allowed exactly, without
     giving any other permission?
  C3 W4-B03: do earlier Owner decisions keep their exact scope, and are author,
     reviewer and Owner separated?
  C4 Do both files say the same, and does no rule about private files, credentials,
     receipts or one PR for each task become weaker?

RESULT: READY | READY WITH CHANGES | NOT READY
For each finding above: closed / not closed, and why. New findings: number, blocks /
should change / note, section, wording. Also say: who you are or which model and
version, whether the session is new, what you knew before, and what you could not
check. A result puts nothing in force.
```
