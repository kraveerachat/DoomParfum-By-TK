---
id: DPT-PLAN-015-S4-PUBLICATION-PACKET
project: DoomParfum By TK
type: publication_authorization_packet
status: pending
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, publication]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Consolidated publication packet, 2026-12-22

**Nothing here is authorized or published yet.** The Owner can authorize the whole packet or single rows. An authorization is valid once, for exactly these commits.

## 1. What would be pushed

Repository `kraveerachat/DoomParfum-By-TK`, base `main` `de3e1906668012c405116e5b28c156cfe760b57b`. Every push is a fast-forward; the remote head must still be the expected one.

| Row | PR | Branch | Expected head on GitHub | Commit to push | PR state afterwards |
|---|---|---|---|---|---|
| 1 | #46 | `docs/dpt-plan-011-pr42-post-merge-records` | `cf186b4c2ab364900f311b4a32ddfebff3efbfa1` | `3d0dceec5e48720cd965759e0106b208396d25bd` | Ready for Review |
| 2 | new | `docs/dpt-plan-015-live-catalogue-preparation` | does not exist | the commit that contains this packet; its parent is `0351498ca580bf2fa14c6ecafb5552ea73366b92` | Draft |
| 3 | #48 | `feat/imp-web-03-mock-catalogue-v1-2` | `e0e5c515b4151b270285c1a09eabbe3917798e57` | `5354713e78e14161b6f54d2aeb954d20f39e0c5c` | Draft |
| 4 | #44 | `plan/p30-u03-wr7-standalone` | `87be1cc50563e1687d37551d15bd3bddd65f659a` | `cb34a1f219a16c34af3d20bad0fd36704e24ab73` | Draft |
| 5 | #43 | `feat/p30-u03-disposable-principal` | `84513e7ef962001418c2ba54960de347e9da0197` | `1f2642e09300c6bbb2034e8d63e2afb9a90c5c65` | Draft |

## 2. What each row contains

New commits are those not yet on GitHub. Files are counted against `main`.

| Row | New commits | Files against `main` | Kind |
|---|---|---|---|
| 1 | 3 | 4 | 4 records and documents |
| 2 | 3 | 14 | 14 records and documents |
| 3 | 8 | 94 | 17 records and documents; 77 in `web/` |
| 4 | 3 | 20 | 20 records and documents |
| 5 | 5 | 192 | 75 records and documents; 1 in `database/`; 116 in `service/` |

| Row | New since the last publication | Not included |
|---|---|---|
| 1 | Records of the #45 merge; `main` integrated | Any gate change |
| 2 | Live-catalogue preparation, claim mapping, milestones, decision packet, this packet | Any accepted claim or answered row |
| 3 | The Owner's final Thai wording; `main` integrated; review handoff. `web/` tree `2eb8ece744bb2575c8c3457dee821047e7844338` | Independent review, acceptance, receipt |
| 4 | `main` integrated. The r15 text is unchanged | Acceptance of W-R7 |
| 5 | M6-PX in the T11 tests; `main` integrated; S15 records | U03 acceptance; any service or migration change |

**Row 3, please note:** the branch history contains `d95ee15`, the superseded wording checkpoint that you did not want published. It would not be the head, but it would become visible as an earlier commit. Avoiding that would mean rewriting history, which is not allowed here. If you object, leave row 3 out.

## 3. Pull request texts

- Row 2 needs a new Draft PR: "docs(DPT-PLAN-015): live catalogue preparation, milestones and Owner decisions". It continues the merged #49, which cannot take new commits. No equivalent PR exists.
- Rows 1, 3, 4 and 5: update only the head, the integration note, the new evidence and the open reviews.
- No row is merged, and auto-merge stays off.

## 4. Order of merging, for later

1. **#46**, records only.
2. **The new PR of row 2**, after the Owner has read it.
3. **#48**, after the independent functional review and its receipt.
4. **#44** and **#43**, when their own gates allow.

Against today's `main` none of the five conflicts. They do conflict with each other, only in documents to which every branch adds entries: Backlog, Agent_Run_Log, Change_Log, Project_Status and the DPT-PLAN-011 task note. After each merge the remaining branches need `main` merged in once more, keeping both sides, and a new authorization.

## 5. Checks before the push

1. Every remote head equals the expected one, and `main` is unchanged. If not, stop.
2. Every commit equals the table. Later local commits are not included.
3. Secret and privacy scan of all newly exposed commits: done on 2026-12-22, 0 hits. Repeat it.
4. No agent publishing identity exists. The push needs a named one-time exception for the account `kraveerachat`.

## 6. Wording for an authorization

> I authorize one publication of rows ___ of the consolidated publication packet of 2026-12-22, exactly at the listed commits, with the account `kraveerachat`, by fast-forward only, and the matching PR texts and states. Not authorized: merge, force-push, auto-merge, other commits, Production.
