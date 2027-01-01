---
id: DPT-PLAN-011-WR7-STANDALONE-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-16
tags: [doomparfum, planning-amendment, p30-u03, w-r7, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011: standalone W-R7 successor, r5 to r8 (2026-12-16)

PUBLIC_SAFE. Complete report.

## 1. Authority and scope

- **Authority:** Owner instruction "DoomParfum By TK — Integrated Development Continuation: Post-PR42", topic C: the standalone W-R7 successor (option (a)) on a fresh branch from `main`, class C; incorporate P0–P8 and the A1 r3 §4.4 (iii), (iv) mechanics; keep OD-W7-1 (a) and OD-W7-2 (i); drop the A1-1, A1-3, AT-04-M1 and IDX-1 duplicates; correct the "not merged" wording; verify P9; treat PB-1 to PB-3 without end-state substitution, without claiming C-PROV and without accepting risk for the Owner.
- **Classification (`DEVELOPMENT_WORKFLOW.md` §3.6):** **C**, a docs-only planning amendment on its own branch `plan/p30-u03-wr7-standalone` from `main` `6c60de3`. It stays PROPOSED; nothing is implemented.
- **Excluded:** implementation, C-PROV, live databases, publication (no verified §5.6 identity; `AGENT_CREDENTIAL_REQUIRED`), the merged A1-core and IDX-1 files, migrations 001–008.

TOOL DECISION: git (branch, commits), Python (assembly, exact-copy hashing, validator), Docker (disposable PostgreSQL 16.16 experiments E-f and E-g), OpenAI Codex CLI (read-only model review on author-assembled bundles). PRODUCTION_MUTATION no.

## 2. Commits

| Rev | Commit | File SHA-256 (LF blob) | What |
|---|---|---|---|
| r5 | `d745dce7da49743876be6fab206ed97ac06e98e8` | `b3ed97defb25310e449b2aad75bf48db646d5fb75073281374c6c5f0f1fc60bb` | standalone successor; P0–P8 and §4.4/§4.5 copied exactly; PB-1 to PB-3 analyses; options W and H; E-f, E-g; interleavings; decisions |
| r6 | `74bbe74ba8bd481e868473354fdd709f497c7ca4` | `a7fbf13ef32fbce985dae9c4481e725cd326e2c8f77df7cc117038d4622cd956` | r5 review: P9 restated; epoch boundary B and C-12; WAL closure and allowlist; GT ordering; isolation table; forced pid reuse; one gate; option N |
| r7 | `92334c677a5e2055d912863c1648ac40d74d1faf` | `d4e2837eed97dcc2b13fb65af7b17c2c75c14a8b0733ae8c15254c1406f1c2e3` | r6 review: every backend type in Q and C-8; B-0a; records-level WAL scan; gate as "resolved"; whole-GT deadline |
| r8 | `bf7e9bc4d36d75fadf626f31b49dd3bfc147f2d4` | `15db2f70f80c03d3cf6ca4064ddd5a969ad72dead881ea82aeeaf01134ad11ea` | r7 review: PR-1a as a C-PROV dependency; P9 conditional; unknown cancel fail-closed; loop stop |

The four copied A1 r3 blocks were re-verified verbatim after every revision (block SHA-256 in the amendment §13.1).

## 3. Experiments (disposable, author-run, not independent validation)

| Run | What | Result | Evidence (private; SHA-256) |
|---|---|---|---|
| `wr7-exp3` (E-f) | WAL witness on PostgreSQL 16.16 | clean run: own writes only; transient membership, transient superuser and aborted foreign `GRANT` each detected while the end state stayed equal. Did **not** watch the TOAST index, so it is not evidence for r6's closure | script `f9e64485…4652`, summary `54cbbbb0…f2c2` |
| `wr7-exp4` (E-g) | process-handle signal | LOGIN backend signalled and gone; other subject refused at the identity check and alive; exited handle `ESRCH`. Pid reuse **not** forced | driver `a35adb51…6309`, probe `34c7236a…4451`, result `fc5d1371…bec7e` |

Clean-up: E-f left one anonymous volume (container removed without `-v`); it was removed by its exact id and the scripts were fixed. Older dangling volumes not created by this work were left alone.

## 4. Reviews (author-commissioned non-author model; not independent)

| Round | Commit | Verdict | Report SHA-256 | Bundle SHA-256 |
|---|---|---|---|---|
| r5 | `d745dce` | REJECT (2 BLOCKER, 5 MAJOR, 1 MINOR) | `ec60f98087bd322eb611fb815e5c9f628e01a18e5bf1076f9a3949af1dcc5027` | `0507ce5423c4c301e0a940b18ed21284140251985f0a71682d59426feb5e47ec` |
| r6 | `74bbe74` | REJECT (1 BLOCKER, 4 MAJOR new) | `957740afab73e83d26d95cedbce51f47306e287659da8b715940dfb13250c5bb` | `5077fec4ab2ad79abbbbe97013ec7ed74b708c3ca08932b4944fbbec07a5ce99` |
| r7 | `92334c6` | REJECT (1 BLOCKER, 2 MAJOR, 1 MINOR, 1 NIT new) | `765c2655cc751397e62e6dd2470c98bdf7451c1f05efe78a78465337b309337e` | `d6ab8f89a68df3d00b7908afc99bc9c54a73b1ebc54e133f58c397c90f126a18` |

Reviewer: OpenAI Codex CLI 0.144.6, model `gpt-5.6-sol`, `--sandbox read-only --ephemeral`, in detached clean worktrees (clean after every run). The Windows sandbox helper is missing, so the model ran no command and reviewed author-assembled bundles of `git` output, files and source excerpts; it verified no hash. Dispositions: amendment §16.1 to §16.3. The loop stopped after r7: r8 goes to an independent human review (handoff [[2026-12-16_DPT-PLAN-011_WR7_Standalone_Review_Handoff]]).

## 5. Impact (PROPOSED; amendment §12)

- **W-R7 (U03 r7 §5A):** replaced by the r8 rule; R1, R4, R5, R7, R8, initial activation and the restart table amended.
- **E18:** replaced by the sweep and final-fence deadlines and the compare-and-set.
- **U03-T45:** IL-1 to IL-26 and NC-W7-1 to 21 added; the per-check isolation table replaces "each check failing alone".
- **U03-T47:** I-ROT becomes R-a to R-s; 62 rows; the 61 existing mappings unchanged.

## 6. Owner decisions (amendment §15)

OD-W7-3 (PB-1 route: W + P + B recommended; A changes the gate), OD-W7-4 (PB-3: H recommended, N if PR-6 is refused, S only by explicit acceptance), OD-W7-5 ((a) keep A1 r4's gate with C-PROV planning, recommended; (b) a gate change), OD-W7-6 (publication and independent review), OD-W7-7 (epoch-boundary route: B-H with a complete audit, else B-S by restart).

## 7. Gates

W-R7 / A1-2 **BLOCKED**; PB-1, PB-2 and PB-3 unresolved; C-PROV not authorized (PR-1a, PR-3, PR-5, PR-6 open); T45 and amended T47 AMENDMENT-DEPENDENT; T46 and C-PUBLIC-H BLOCKED; raw M6 CONTRACT-OPEN; U01 / G-IND, C-REVAL, Q-F, BatchA and U03 implementation acceptance unchanged.

## 8. Checks

| Check | Result |
|---|---|
| Validator (diff against `origin/main`) | 35 errors = 2 inherited (stale test source) + 33 pre-existing (unresolved wiki links already in `origin/main`); 0 new; 0 secret hits |
| Privacy scan | 0 hits (vault path, local paths, accounts, e-mail, tokens, scratch paths) |
| `git diff --check` | clean |

## 9. Git and next action

Local branch only: `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`. Next: (1) Owner decisions OD-W7-3 to OD-W7-7; (2) authorization to publish this branch as one Draft Planning Amendment PR; (3) an independent human review at `bf7e9bc`; (4) the open source checks (P9 premises, W-3a, W-3b) and the E-f re-run with the full closure.
