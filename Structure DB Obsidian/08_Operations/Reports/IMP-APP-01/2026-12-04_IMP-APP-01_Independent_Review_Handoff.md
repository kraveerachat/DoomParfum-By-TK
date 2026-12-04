---
id: IMP-APP-01-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: draft
owner: human-owner
updated: 2026-12-04
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Independent-review handoff: IMP-APP-01 S1

PUBLIC_SAFE. Prepared by the implementing agent. The review has **not** been commissioned. The reviewer must be independent of this implementation (AGENTS.md §8.1): no inherited conversation, and not the author of any part of this branch. A review report is never gate approval.

## Target

- Branch `feat/p30-u03-disposable-principal`, local commits `0dde7f0` … the S1 records commit.
- The branch is not pushed. The Owner must either publish it (with authorization) or give the reviewer read access to the worktree.
- Base: `main` at `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`.

## Normative inputs

| Input | SHA-256 |
|---|---|
| U03 contract r7 | `af867de6…b076` |
| SUS-1 r8 | `e6f613a1…8b62` |
| Stack ADR r4 | `4ba92094…e380` |
| Register r9 | §19 |

## Questions for the reviewer

1. **Broker (§7.4):** do the admission checks run before any operation statement on every path? Are bootstrap and ordinary checks distinct? Does any refusal stop the LOGIN until a new snapshot is loaded? Is the recursive closure query correct when there are several grantor rows (PostgreSQL 16 grant options)?
2. **Cancellation:** is "acknowledged = the operation ended within 1000 ms" a faithful reading of §5B, given that psycopg's `cancel_safe()` swallows its own timeout? Can a late result ever escape `Broker.run`?
3. **Migration 009:** additive only, no `SECURITY DEFINER`, and refusal of a pre-existing role with other attributes. Is the guard sufficient? Is `rollback_009.sql` complete?
4. **Authority (§5B, §5C):** do the predicate V, the first-terminal rule and the O-PUB matrix match the contract? See the mutation results in the report.
5. **Activation (§5A):** custody, rollback, mismatch and R-p promotion. Is anything accepted that should be disabled?
6. **H1 (§6B):** the deadline-bound socket wrapper, the reader refcount and deferred close in `backchannel.py`. Are there fd or thread leaks, or a DNS path?
7. **Test oracles:** T34 records the DML refusal as 42501 (G1) rather than 25006 (G2). T12 probes a fixed list, so its exhaustiveness rests on T46. T27 and T22 are simulated. Are these acceptable as evidence?
8. **B-2 conditions:** the Authlib advisories, and the psycopg `ldconfig` subprocess against ADR §4.6.
9. **IV-1 finding:** a reloaded `authentication_timeout` does not apply to an in-flight authentication. Is the consequence for W-R7 (ii) correctly stated?
10. **Public-safety:** no secret, key or credential committed; the test PKI and passwords are generated per run inside a disposable volume.

## How to reproduce

Use the commands in the PR description draft ([[2026-12-04_IMP-APP-01_PR_Description_Draft]]). Docker is needed. Everything runs on an internal network with no published ports. Remove everything with `down -v`.

## Records

[[2026-12-04_IMP-APP-01_S1_Report]] (coverage table, evidence hashes), [[IMP-APP-01_P30_U03_Disposable_Principal]].
