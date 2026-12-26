---
id: DPT-PLAN-011-WR7-STANDALONE-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-16
tags: [doomparfum, review-handoff, planning-amendment, p30-u03, w-r7, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: standalone W-R7 successor (W-R7 r8)

PUBLIC_SAFE. Prepared by the author for a reviewer who is **not** the author. This handoff commissions nothing by itself. The Owner chooses the reviewer and the publication route.

## 1. Exact binding

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-wr7-standalone` (local; `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`) |
| Base | `main` `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` (the PR #41 merge) |
| Commit under review | `bf7e9bc4d36d75fadf626f31b49dd3bfc147f2d4` (W-R7 r8) |
| File under review | `Structure DB Obsidian/06_Engineering/Post_PR30_U03_Amendment_WR7_Standalone.md`, SHA-256 of the LF Git blob `15db2f70f80c03d3cf6ca4064ddd5a969ad72dead881ea82aeeaf01134ad11ea`, 100 154 bytes |
| History on the branch | r5 `d745dce`, r6 `74bbe74`, r7 `92334c6`, r8 `bf7e9bc` |
| Predecessors (read-only context) | A1 r3 `d73746f3a7281aed100036a6bffda2c576da0b30` and A1 r4 `26de43031445a7324e855320add3819daa852577` on `plan/p30-u03-amendment-a1` |

A review bound to any other commit or file hash is not a review of this text. The records commit that adds this handoff changes no normative text.

## 2. Earlier reviews (not independent)

Three rounds by an author-commissioned, non-author model (OpenAI Codex, read-only), each on an author-assembled evidence bundle that the model could not verify: r5 **REJECT**, r6 **REJECT**, r7 **REJECT**, with decreasing findings. Their dispositions are in the amendment §16.1 to §16.3. r8 was **not** re-reviewed. These rounds do not satisfy the independent-review requirement.

## 3. Questions for the reviewer

1. **Exact copies (§13.1).** Are the four A1 r3 blocks byte-identical to A1 r3 at `d73746f`, lines 107–117, 128–147, 153–169 and 173–219? Is the omitted (v) correctly replaced?
2. **Meaning and gate (§13.2, §14).** Does any A1 r4 rule change meaning, apart from the parts marked *(option W)*, *(option H)*, *(option N)* and the epoch boundary B? Is §14 equal to A1 r4's gate ("resolved" = established and accepted)?
3. **P9 (§4.2) and G-S (§8.2).** Correct on REL_16_16? Verify the two premises r8 marks as conditional: no pre-transaction catalog cache entry in a new backend, and no historic snapshot on the startup path.
4. **PB-1 (§6.9, §6.11, PR-1a).** Is the WAL closure K complete? Is the allowlist (W-3) safe, and does W-3a's argument hold? Are the W-3b description formats right for REL_16_16? Does B (B-0, B-0a, B-H, B-S) with PR-1a close delegated authority, including background workers and `SET SESSION AUTHORIZATION`?
5. **PB-2 (§9.2).** Is it correct that nothing here establishes PB-2, and is the C-PROV route adequate?
6. **PB-3 (§6.10, §6.12, P17).** Does H-1 → H-4 exclude signalling another subject? Is option N sound? Is NC-W7-15 a valid forced-reuse control?
7. **GT (§6.2).** Do GT-2, GT-3 and GT-3a bound the lock wait, every statement and the whole GT, and is the unknown-cancel handling fail-closed?
8. **Tests (§11).** Is the per-check isolation table right? Are IL-1 to IL-26 achievable as written? Are NC-W7-1 to 21 sensitive?
9. **Stale text and gates.** Does any text describe A1-core as unmerged, restate A1-1, A1-3, AT-04-M1 or IDX-1, or describe an open gate as closed?

## 4. Evidence available to the reviewer

- **In the repository:** the amendment; U03 r7; A1-core; the A1 history branch.
- **Private, on request through the Owner** (hashes in the amendment §1 and §10): the REL_16_16 source copies; run outputs `s5a1r3b`, `wr7-exp2`, `wr7-exp3` (E-f) and `wr7-exp4` (E-g); the S6 split review; the three model review reports and their bundles.

## 5. Out of scope

A1-core (effective); M6-PX (own handoff); implementation acceptance; C-PROV design; any live system.

## 6. Expected output

A report with the exact commit and file hash reviewed; findings with severity and location; a verdict per question group; an overall verdict (ACCEPT, ACCEPT-WITH-CHANGES or REJECT); and its own provenance (who reviewed, with what tools, whether the author was involved). The report is not gate approval. Only the Owner decides OD-W7-3 to OD-W7-7.
