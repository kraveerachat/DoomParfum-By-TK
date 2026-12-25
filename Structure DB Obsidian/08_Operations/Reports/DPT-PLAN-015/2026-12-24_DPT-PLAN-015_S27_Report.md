---
id: DPT-PLAN-015-S27-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, planning, real-data, database, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S27: storing and reading compared with the database (PUBLIC_SAFE)

2026-12-24. Claude Code, author. **Record task: DPT-PLAN-015.** New session that continues the earlier work; nothing was repeated. All new commits are LOCAL_ONLY.

## Tools

**TOOL DECISION:** Git, GitHub CLI (read only), Python, Docker. No external tool of the registry, no Codex, no other agent. Production mutation: NO.
**TOOL EXECUTION REPORT:** all four used. Nothing installed, no image downloaded, no setting changed.

## Recovered state

| Item | Verified value |
|---|---|
| `main` | `b4244759a119996c317bcbb5122ff4a6118e6ff4`; #54 and #55 merged |
| [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) | Draft, `c3ffab4ba01a32eea6745f6032e23e4398773f1f`, no conflict; local start `53b46ef909486097eaedb0dbd997334dade22483` |
| [#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57) | Draft, `5adddcca432c024a7071e047e697c31efaef0a80`, no conflict; local `6670081a7f812fc7166760d3fc0adace6ca01721`; plan r1 SHA-256 `243a3aaaabac01202814ef24b0df8f7d0f236201b4ecaaf17c6ca41a13930297` |

Both worktrees were clean. **No reviewer answer was found** for DPT-PLAN-017, policy r3, A1 or U01: no review and no comment on #50 or #57, and no delivered report. No new Owner decision. All four stay PENDING, P17-1 stays open.

**DPT-PLAN-017 was read and not changed.** It has no session entry for today, because no work was done on its branch.

## DPT-PLAN-015

```text
PROJECT=DoomParfum By TK
TASK_ID=DPT-PLAN-015
TASK_TYPE=PLANNING / DOCS (class A)
SESSION_ID=S27
AGENT=Claude Code (author)
APPROVED_PLAN_PR=#49
APPROVED_PLAN_SHA=de3e190
BRANCH=docs/dpt-plan-015-live-catalogue-preparation
START_SHA=53b46ef909486097eaedb0dbd997334dade22483
END_SHA=ef6c9adb97468ccf09c13d8208ff1079726942d9 (work; this report follows it)
PR_URL=https://github.com/kraveerachat/DoomParfum-By-TK/pull/50
PR_STATE=OPEN, Draft, c3ffab4ba01a32eea6745f6032e23e4398773f1f on GitHub
MAJOR_TOPICS_DONE=U04 to U06 proposals compared with migrations 001-008, U03 contract r7 and READ-1
MAJOR_TOPICS_OPEN=reviews of policy r3 and A1; U04-1 contract after policy r3
WORK_COMPLETED=DB-1 to DB-10 in section 15 of the U04-U07 proposals; stale lines corrected
EXACT_FILES_CHANGED=U04_U07_Task_Proposals, Real_Catalogue_Foundation_Status, Project_Status; then this report, summary, task note, both logs
TEST_COMMANDS_AND_RESULTS=28 trial cases below; documentation checks in the task note
NEGATIVE_CONTROLS=13 of the 28 cases were refused by the database; case 15a is the positive comparison for 15 and 16
DATA_RIGHTS_VERIFICATION=invented data only; no right granted; 43 DEFER, 3 UNKNOWN, 0 ACCEPT
PRODUCTION_MUTATION_PERFORMED=NO
OBSIDIAN_UPDATED=YES
OBSIDIAN_FILES=as in EXACT_FILES_CHANGED
GIT_CHECKPOINT_SHA=the commit that contains this report
FINAL_RECEIPT=NOT_YET_APPLICABLE
KNOWN_LIMITATIONS=trial by the author; script not kept in the repository; DB-9 and DB-10 were read, not tried
BLOCKERS=no reviewer appointed (R-34)
NEXT_RECOMMENDED_AGENT=a fresh non-author reviewer
NEXT_EXACT_ACTION=send the prepared message for policy r3 and A1
OWNER_ACTION_REQUIRED=name the reviewers; publication decision
```

All decisions in this session are routine agent decisions. The proposals in section 15 decide nothing.

## The trial

A new container with the local PostgreSQL 16 image, without network, without a port and with its data in memory only. Migrations 001 to 008 were applied unchanged. Every case was undone after it ran, and the container was removed. The existing project databases were not started. The containers of IMP-WEB-05 were not touched. Script SHA-256 `e48a7c9cabd15b340df0e6231184abb60a03afff83f9e8e158a77a3afc756f5d`, result SHA-256 `caf4a0c066b73868e38d039789b98cfa5a89766d95210939201f1965d504d05c`; both are temporary files.

| Case | What was tried | Database | Remark |
|---|---|---|---|
| 01 | Permission to store only: write an observation | Accepted |  |
| 02 | Permission to store only: select it | Refused |  |
| 03 | Everything selected, brand and perfume approved | Accepted |  |
| 04 | Approved; one further value stored but not selected | Accepted |  |
| 05 | Approve a perfume whose brand link is not selected | Refused |  |
| 06 | Ordinary writer enters a person as reviewer | Refused |  |
| 07 | Ordinary writer enters its own login as reviewer | Accepted |  |
| 08 | Curator who does not own the area selects a value | Refused |  |
| 09 | Curator who owns the area enters a person as reviewer | Accepted |  |
| 10 | Brand link holds the source key | Refused |  |
| 11 | Give an existing source record another permission | Refused |  |
| 12 | Same file row and key with a new permission | Refused |  |
| 13 | Same file row, key with a version, new permission | Accepted |  |
| 14 | Move the end date of a permission | Refused |  |
| 15 | One further value loses its permission | Accepted | Before: perfume and brand visible. After: perfume hidden, brand visible |
| 15a | Visible to the reader while still a draft | Accepted | Both visible |
| 16 | Visible to the reader after archiving | Accepted | Both still visible |
| 17 | Withdraw a name by selecting a withheld value | Refused |  |
| 18 | Retrieval time in the year 2999 | Accepted |  |
| 19 | Permission to show without licence and credit | Accepted |  |
| 20 | Second selection as a new row | Refused |  |
| 21 | Second selection as a change | Accepted | Name changed; audit entry keeps the earlier selection |
| 22 | The same observation twice | Refused |  |
| 23 | Separate writer enters a source in the area of the application | Refused |  |
| 24 | Shared area: writer owns it, application is reader | Accepted | Application reads, cannot write |
| 25 | Approve, then hide: audit entries about it | Accepted | None |
| 26 | Permission checked in the year 2999: write an observation | Refused |  |
| 27 | Private area with a write rule of its own: complete record | Accepted | One approved perfume |

**Corrected during the trial:** in the first runs cases 15 and 16 used the administrator, who does not own the area, and case 24 used a role name that does not exist. Those results were discarded.

**Not run:** the database and website test suites (no code changed); any check on an existing database; independent review; T17-01 to T17-10.

**Not touched:** IMP-WEB-05 and #56, #8, #43, #44, the private U01 files, policy r3, A1, the claim register.
