---
id: DPT-PLAN-015-S4-HANDOFF
project: DoomParfum By TK
type: handoff
status: ready
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, handoff]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Next session: handoff (PUBLIC_SAFE)

For the agent that continues after 2026-12-22. Check GitHub and Git first; the states below will age.

## Where things are

| Work | Branch | Read first |
|---|---|---|
| V1.2 mock catalogue, Draft #48 | `feat/imp-web-03-mock-catalogue-v1-2` | `IMP-WEB-03_Mock_Catalogue_V1_2`, session S5 |
| U03 application login, Draft #43 | `feat/p30-u03-disposable-principal` | `IMP-APP-01_P30_U03_Disposable_Principal`, session S15 |
| W-R7 correction, Draft #44 | `plan/p30-u03-wr7-standalone` | DPT-PLAN-011 task note, last entry |
| Merge records for #42 and #45, Draft #46 | `docs/dpt-plan-011-pr42-post-merge-records` | DPT-PLAN-011 task note, last entry |
| Real data and live preparation, no PR | `docs/dpt-plan-015-live-catalogue-preparation` | [[DPT-PLAN-015_Milestone_Roadmap]] |

All five hold local commits that are not on GitHub. Nothing may be pushed without a new, exact Owner authorization.

## What to do, depending on the Owner's answer

| If the Owner | Then |
|---|---|
| authorizes publication | Check every head against the packet, push without force, verify, then update the PR texts. Stop at the listed SHAs |
| merges one of the PRs | Merge `main` into the others. Keep both sides of the logs, change no reviewed text |
| delivers the IMP-WEB-03 review | Fix confirmed findings on the same branch, or prepare the receipt if accepted |
| delivers the U03 successor review | Continue with session S16 on #43 |
| authorizes the LR-08-B spike | Allocate a task, and work on synthetic data only |
| delivers the r14 review | Record it in DPT-GATE-012. The Owner then decides Q-F and BatchA |

## Do not

Start BatchA, accept a claim, write a retrieval date that is not proven, start U05 to U07, promote a U03 gate, edit a receipt or an accepted report, or reopen the deferred security review.
