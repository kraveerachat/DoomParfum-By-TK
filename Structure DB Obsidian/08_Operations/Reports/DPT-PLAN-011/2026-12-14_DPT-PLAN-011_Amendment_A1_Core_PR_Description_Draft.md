---
id: DPT-PLAN-011-A1-CORE-PR-DRAFT
project: DoomParfum By TK
type: pr_description_draft
status: draft
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, planning-amendment, application, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Draft PR description: U03 Amendment A1-core (standalone docs-only planning amendment)

PUBLIC_SAFE. **Unpublished draft.** No push and no PR were made. Publication needs a separate Owner authorization under `DEVELOPMENT_WORKFLOW.md` §5.6. Status: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`.

---

**Title:** docs(DPT-PLAN-011): U03 Amendment A1-core: E-SUB-1, exact success bodies, AT-04-M1 r3 405 exception (proposed)

**Branch:** `plan/p30-u03-a1-core`, created from `main` `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0`. It has one commit. It does **not** contain the A1, A1 r2 or A1 r3 commits.

**Draft. Documentation only. No code.**

## Summary

[[Post_PR30_U03_Amendment_A1_Core]] is a standalone amendment. It is split, with the Owner's authorization, from proposed Amendment A1 r3. It carries exactly three items, each copied byte for byte from A1 r3:

- **A1-1, exception E-SUB-1** (Stack ADR r4 §4.6). Under `PSYCOPG_IMPL=python`, importing psycopg runs `/sbin/ldconfig -p` exactly twice, in the import phase only. No other process creation is permitted. Owner: ACCEPT. Excerpt: 1 996 bytes, `5ab2f332…2030`.
- **A1-3, the three success bodies** of the U03 endpoints. Owner: ACCEPT. Excerpt: 1 305 bytes, `f5191083…da21`.
- **AT-04-M1 r3.** A wrong method on the three sign-in path operations gets 405, the exact `Allow`, and the closed `invalid_request` envelope. This is one express exception to the frozen 400 mapping. Owner choice recorded. Excerpt: 1 164 bytes, `8989c27a…d013`.

The frozen ADR's status table is linked to the annex by entry IDX-1 of the new additive [[Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index]].

The independent S5 focused delta review found A1-1, A1-3 and AT-04-M1 READY on technical review. It recommended this split, conditional on the Owner's authorization and a fresh exact-diff review.

## Not in this PR

- **A1-2 / W-R7.** It stays a separate proposal on `plan/p30-u03-amendment-a1`. Its review verdict is REQUEST-REVISION.
- **U03-T45, amended U03-T47 and R-s.**
- **T46 allowlist acceptance.** T46 and C-PUBLIC-H stay BLOCKED.
- **C-PROV, U01 / G-IND**, implementation acceptance, and any operational or live-database authority.

No accepted or frozen document is edited.

## Files (exact)

| Status | Path |
|---|---|
| A | `Structure DB Obsidian/06_Engineering/Post_PR30_U03_Amendment_A1_Core.md` |
| A | `Structure DB Obsidian/06_Engineering/Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index.md` |
| A | `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-14_DPT-PLAN-011_Amendment_A1_Core_PR_Description_Draft.md` |
| A | `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-011/2026-12-14_DPT-PLAN-011_Amendment_A1_Core_Review_Handoff.md` |
| M | `Structure DB Obsidian/07_Delivery/Tasks/DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness.md` (append-only session section) |
| M | `Structure DB Obsidian/07_Delivery/Backlog.md` (append-only PR Workstream Index section) |
| M | `Structure DB Obsidian/08_Operations/Change_Log.md` (append-only) |
| M | `Structure DB Obsidian/08_Operations/Agent_Run_Log.md` (append-only) |

The commit-bound SHA-256 of each file is in the review handoff.

## Verification (author; not independent)

- The three excerpts were recomputed from the Git LF blob of the committed successor. Each one matches the A1 r3 source blob.
- The five accepted and frozen inputs keep their bound hashes on `main`.
- A forbidden-content scan of the successor tree found no W-R7 normative text.
- `git diff --check` is clean.
- `database/validate_docs.py` reports no new error beyond the main baseline, apart from the pre-existing JSON wiki-link diagnostics that any edit to the touched logs exposes. The review handoff lists them exactly.

## Owner checklist

- [ ] Fresh, exact-scope, non-author review of this branch at its exact SHA.
- [ ] Owner publication authorization, with an authorized identity under §5.6.
- [ ] Owner merge. Merging makes the three texts effective. It accepts no implementation evidence and does not satisfy B-2 by itself.
- [ ] Afterwards: rebase the remaining W-R7 amendment onto the new `main`, without A1-1, A1-3, AT-04-M1 or IDX-1.
