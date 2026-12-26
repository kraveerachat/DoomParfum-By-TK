---
id: IMP-WEB-05-CHAT-CONTINUITY-PACK-2026-12-26
project: DoomParfum By TK
type: handoff
status: active
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DOOMPARFUM CHAT CONTINUITY PACK: frontend, 2026-12-26 (PUBLIC_SAFE)

For the next agent or chat that goes on with the frontend. **Read the live state on GitHub first;** this page is a picture of one day. It covers the frontend only. The core workstream (#63, #64, #43, #44) has its own handoff on the branch of #63: `2026-12-26_Core_Catalogue_Readiness_Handoff.md`.

**In one sentence:** the local preview without data is built and reviewed in its code, and it waits for a person who listens, a short second look, one receipt and the Owner's merge.

## A. Identity

DoomParfum By TK, a private perfume notebook, no shop. Task: **IMP-WEB-05,** pages without mock data (U07-A). Agent: Claude Code in VS Code, author, frontend workstream. The Human Owner decides and merges.

## B. Product and requirements

- The preview shows Home, Catalogue, Notes, About and the 404 page in English and Thai, without invented and without real perfumes. Every page says so.
- Criteria U7A-01 to U7A-14 of [[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]] r3.
- Direction of the design: DPT-PLAN-012 with DPT-PLAN-013. **No change of design, layout or wording before Version 2** (Owner, 2026-12-24).

## C. Git truth on 2026-12-26

| Item | Value |
|---|---|
| Repository | `https://github.com/kraveerachat/DoomParfum-By-TK` |
| `main` | `6816fd1cb2c3bb72d82627e37aa468a6c77ec598` (merge of #62) |
| Branch, worktree | `feat/imp-web-05-pages-without-mock-data`, `.local/worktrees/imp-web-05-pages-without-mock-data` |
| [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) on GitHub | Draft, `e95dead51c09314f2ad831897d4b3ba6864b06bd`, no conflict |
| Local | One commit more, with the records of S9 and this page. Read it with `git log -1` |
| Reviewed code | `b51a976b85f8cbb553318f5362ee8ef5b4064046`. `web/` tree today `13399ad81ae9ee1e080f52e5d25e9b3a7adb1020`; the only difference is 74 test files from `main` |

| Other PR | Head | State | Whose |
|---|---|---|---|
| #63, plan of the read service, DPT-PLAN-020 r4 | `08258e4` | Draft | Core |
| #64, source address in lists, DPT-PLAN-021 r1 | `d9f9e1e` | Draft | Core |
| #43, #44, U03 | `21f73e9`, `97ebb2a` | Drafts, blocked | Core |
| #8 | `84dccb1` | Draft, in conflict, deferred | Core |

## D. Planning gate

- Plan of this task: #55, **merged** as `c90600ff07617132afad9e1c05c135057b57896c`.
- Decided by the Owner: 375 px in a browser is enough; the text of a refused search stays (P16-DN01); a second container is equal evidence for U7A-13.
- No planning decision is open for IMP-WEB-05. **For U07-B no plan exists.**

## E. Implementation gate

**ACCEPTANCE PENDING: 12 of 14 criteria.** Source review by ChatGPT: ACCEPT WITH FINDINGS (F-01, F-02 to be closed in the second look).

| Open | Needs |
|---|---|
| U7A-11 | A person listens, S-1 to S-7, English and Thai. **NOT RUN** |
| U7A-09, condition 5 | A person listens, S-8, English and Thai. **NOT RUN** |
| Second look | A reviewer who did not write the change. **NOT RUN** |
| Receipt | After both. None exists |

## F. Task map

[[Frontend_Draft_V1_Task_Map]]. Completed: IMP-WEB-01, -02, -03, IMP-READ-01. Current: IMP-WEB-05. Blocked: U07-B, IMP-WEB-04. Waiting for a permitted change: A08. Deferred: Version 2.

## G. Work completed

Code: `3c5325a`, `dda918b`, `7835aff`, `b51a976`. After that only records and merges of `main`. Each session has a report and a summary; the list is in [[IMP-WEB-05_Pages_Without_Mock_Data]].

## H. Verified tests

Run by the author. They are no acceptance.

| Check | Result | When |
|---|---|---|
| Unit tests, type check, lint, build, in each of three builds | 233 of 233 | S7, 2026-12-25 |
| V1.2 in Chrome and in Edge | 336 of 336 each | S1, on `b51a976` |
| Preview in Chrome and in Edge | 92 of 92 each | S1 |
| `live` in Chrome | 14 of 14 | S1 |
| Search in the images, both directions | Passed | S1, S7 |
| Documentation validator | **Not clean,** 57 and 56 old messages, none from this task | S9 |

**Do not run them again while `web/` is unchanged.**

## I. Known issues

| Issue | State |
|---|---|
| A08, unstable browser test under load | LOW. Correction tested, not applied; not allowed in this task. [[2026-12-26_IMP-WEB-05_S8_Report]], section 5 |
| FB-01 to FB-17 | For U07-B. **Read FB-13 (status codes) and FB-14 (wrong count) first.** [[2026-12-26_U07-B_Frontend_Open_Points]] |
| Never tested | A real phone, Firefox, Safari, a second screen reader. No condition of this task |

## J. Obsidian truth

Task note [[IMP-WEB-05_Pages_Without_Mock_Data]], last session S9. Checklist [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]]. Listening packet [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]]. Request for the reviewer [[2026-12-26_IMP-WEB-05_Second_Look_Request]]. **No receipt.**

## K. Data rights, privacy, security, production

No real perfume, service, account or credential in this task. The preview answers only on the Owner's computer and must not be published. **No security review was done and none is claimed.** No production exists.

## L. Decisions that are easy to forget

- Three builds: `mock`, `nodata`, `live`. `live` shows only one closed message.
- **Containers that must keep running:** `doomparfum-web` (port 3000, the accepted demo), `doomparfum-web-nodata` (3100, the preview), `doomparfum-web-05-mock` (3101, test copy for S-8). They do not start again by themselves. If one of the first two is down, use `docker start` with its name. The third one is deleted when it stops; its start command is in the listening packet, section 6. **Never `docker compose up` with `compose.yaml`:** it replaces the accepted demo.
- After the listening test only `doomparfum-web-05-mock` may be stopped.
- The Owner has ended all repair work on Narrator, voices and Windows settings.

## M. Next action

| Step | Who | What |
|---|---|---|
| 1 | **The Owner,** or another person who understands Thai | Listen, S-1 to S-8. One step at a time: `.local/handoffs/2026-12-26-imp-web-05-listening/WALKTHROUGH.html` in Edge; or the packet |
| 2 | Agent | Copy the answers word for word. A problem: correct it only inside the approved task, test it, let the person hear these lines again |
| 3 | The Owner | One permission for the publication, with the exact commit and the login |
| 4 | The Owner sends it, a reviewer answers | The message in [[2026-12-26_IMP-WEB-05_Second_Look_Request]] |
| 5 | Agent | Store the answer unchanged, close what it closes, write the one receipt, ask for the last publication |
| 6 | The Owner | Ready for review, merge |
| 7 | Agent | Read the merge on GitHub, update status and task map. The receipt is not changed |

**Stop** if `web/` differs from the reviewed code without a reason, if a value of a permission differs, or if somebody asks to fill in an answer that nobody heard.

**After #63 is merged:** write the plan for U07-B in a branch of its own. Its first question is FB-13. Building it needs U03, U04-NB, U05-NB, U06-NB, H-1, H-2, UP-G1, the Owner's texts and the permission to show.

## N. Do not do

No merge, no auto-merge, no force push, no push without a new permission. No invented listening result, and no machine check in its place. No review of one's own work. No live adapter and no real data. No change in the worktrees of the core workstream. No second receipt.

## O. Keywords

IMP-WEB-05, U07-A, U07-B, DPT-PLAN-016, #55, #56, `b51a976`, `e95dead`, `13399ad`, U7A-09, U7A-11, S-1 to S-8, F-01, F-02, FB-13, FB-14, T20-W1 to T20-W11, P21-1, A08, P16-DN01.

## P. Start text for the next agent

```text
Continue IMP-WEB-05 of DoomParfum By TK (frontend). Work only in the worktree
.local/worktrees/imp-web-05-pages-without-mock-data.
Read AGENTS.md, DEVELOPMENT_WORKFLOW.md and
"Structure DB Obsidian/08_Operations/Handoffs/2026-12-26_IMP-WEB-05_Chat_Continuity_Pack.md".
Read the live state of PR #56 and of main on GitHub first.
Then do the first step of section M that is not done yet. If listening answers
are given to you, copy them word for word. If none exist, do not repeat old
checks: say what is missing and stop. Do not push, merge or review your own work.
```
