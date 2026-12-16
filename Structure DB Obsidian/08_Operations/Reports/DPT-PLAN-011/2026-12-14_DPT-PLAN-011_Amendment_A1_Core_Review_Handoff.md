---
id: DPT-PLAN-011-A1-CORE-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: draft
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, planning-amendment, review-handoff, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: U03 Amendment A1-core (exact scope)

PUBLIC_SAFE. Commissioning is the Owner's decision. The reviewer must be a non-author. This review covers **only** the A1-core branch. It must not reopen the W-R7 proposal or the implementation.

## 1. Target

- **Branch:** `plan/p30-u03-a1-core`, local, not pushed.
- **Base:** `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`.
- **Head:** the single commit on top of the base. Its SHA is in the task note's S6 section and in the IMP-APP-01 S6 report.
- **Source of the copied texts:** `plan/p30-u03-amendment-a1` at `d73746f3a7281aed100036a6bffda2c576da0b30`. The file is `Post_PR30_U03_Amendment_A1_r3.md`, blob `4d0b93366154d1c55224e8636ac45aefbd8ac7a770481a51981c0fc4bfaa92a2`. A1 r2 is at `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d`.
- **Prior technical review:** the S5 focused delta review, 29 762 bytes, SHA-256 `440242c8…589c`. It found A1-1, A1-3 and AT-04-M1 READY.

## 2. Questions for the reviewer

1. **Copies.** Is each normative text byte-identical to its reviewed source excerpt? The texts are E-SUB-1 (§3.1), the A1-3 bodies (§4) and AT-04-M1 r3 (§5.1).
2. **Scope.** Does the branch contain only these items plus necessary support? Is anything of A1-2/W-R7 present as effective normative content? That includes R-s, t_V or fence rules, T45, an amended T47, an allowlist and operational authority. Check both the tree and the commit history introduced by the branch.
3. **Index.** Does IDX-1 change only the annex location, the proposing amendment and the status cell's "effective with", compared with A1 r3? Is its scope cell identical?
4. **Gates.** Does any statement advance B-2, T46, C-PUBLIC-H, C-PROV, U01 / G-IND or implementation acceptance?
5. **Preservation.** Are all accepted and frozen documents byte-unchanged? Are the logs append-only?

## 3. Recomputation (read-only)

Run from the repository root. `H` is the A1-core head commit. The texts and hashes cover each excerpt without its final line break.

```text
git log --oneline 31fe9ab..H                     # exactly one commit
git diff --name-status 31fe9ab H                 # 4 A, 4 M (exact list in the PR draft)
git diff --check 31fe9ab H
git log 31fe9ab..H --format=%H | xargs -n1 git show --stat   # no A1/A1 r2/A1 r3 file
```

Excerpt boundaries, taken in the Git LF blob of `06_Engineering/Post_PR30_U03_Amendment_A1_Core.md` at `H` and in the source blob:

| Excerpt | Starts at | Ends before | Bytes | SHA-256 |
|---|---|---|---|---|
| E-SUB-1 | `> **Exception E-SUB-1` | the blank line before "The quoted block above" | 1 996 | `5ab2f3324c6b7978d32696b07f62387090c2c3933228df6e86e406be57382030` |
| A1-3 | `The three U03 endpoints` | the blank line before "The text above is byte-identical" | 1 305 | `f519108352c1ec541a03717abb6323ce8620931e96d9b6b207890ed4650bda21` |
| AT-04-M1 r3 | `> **Annex AT-04-M1` | the blank line before the next paragraph or heading | 1 164 | `8989c27ad6e288ddafd31f162c395fbd0ee2dc035ae0e69854ae646d2e65d013` |

Accepted and frozen inputs, as Git LF blobs at `H`. Each must equal its value at `main`:

| Document | SHA-256 |
|---|---|
| U03 r7 | `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| SUS-1 r8 | `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| Stack ADR r4 | `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` |
| First-slice ADR (frozen) | `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5` |
| Owner Decision Register | `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def` |

## 4. Expected outcome format

Give one verdict for the package: READY FOR OWNER MERGE, REQUEST-REVISION or BLOCKED. Give findings by severity (BLOCKER / HIGH / MEDIUM / LOW). Record the reviewed SHA and the report hash. A review is not a gate approval. Only the Owner's merge makes the amendment effective.
