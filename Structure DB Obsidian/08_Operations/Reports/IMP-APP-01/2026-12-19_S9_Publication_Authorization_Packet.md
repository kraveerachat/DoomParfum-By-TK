---
id: S9-PUBLICATION-AUTHORIZATION-PACKET
project: DoomParfum By TK
type: authorization_request
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-19
tags: [doomparfum, publication, authorization, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# S9 consolidated publication authorization packet (four scopes)

PUBLIC_SAFE. One request for the Owner covering every S9 publication. Nothing here has been pushed, opened or merged.

**Why this packet exists:**
- The only GitHub identity on this machine is the Owner's cached account. The S9 instruction forbids using it without a fresh explicit authorization, and every earlier one-time exception has expired.
- No authorized agent identity exists.

Each scope is therefore `LOCAL_ONLY` / `NOT_PUSHED` / `AGENT_CREDENTIAL_REQUIRED`.

## 1. What would be published (exact SHAs)

| # | Scope | Branch | Remote now | Local tip to publish | Commits ahead | Proposed operation |
|---|---|---|---|---|---|---|
| 1 | PR #42 records (A1-core post-merge) | `docs/dpt-plan-011-a1-core-post-merge` | `ebab200a2ed59581c634d8ea97b545318392b678` (Draft PR #42 head) | `e4d2d90f6bac25a22188691a3b31bde21fb478bc` | 3 (`266b7a8`, `8fbaee1`, `e4d2d90`) | fast-forward push to the existing branch, which updates Draft PR #42; no new PR, no receipt |
| 2 | IMP-APP-01 implementation | `feat/p30-u03-disposable-principal` | none | the S9 records commit on code `4bee6a820b6cecc6c665e5bf2c812f45a0d780ac` | 34 since `main` `6c60de3` | first push; open **one Draft implementation PR** against `main` |
| 3 | W-R7 standalone amendment | `plan/p30-u03-wr7-standalone` | none | `5bc80ebdd1524d01cdf33ba339b3093997fdd929` (r9 `be09ecb` + records) | 8 since `6c60de3` | first push; open **one Draft Planning Amendment PR** (OD-W7-6) |
| 4 | M6-PX amendment | `plan/p30-u03-m6-prefix-exception` | none | `224cd18c4c5f9c7948c3f1a9e68feb675d4b5c36` (r4 `b8e8f2b` + records) | 8 since `6c60de3` | first push; open **one Draft Planning Amendment PR** (OD-M6PX-3) |

**Not touched:** PR #8 (unrelated); `main`; every other branch and worktree; the six uncommitted A1-core records in the A1-core worktree.

## 2. Conditions on any authorization

- **Identity:** an authorized agent identity, or a fresh bounded exception that names this packet, the four branches and the exact SHAs above.
- **Operations:** fast-forward pushes only, with no force-push. Pull requests are Draft only, with no merge, auto-merge or self-approval, and the PR bodies come from the records.
- **Verification after each operation:** the remote head equals the listed SHA; PR state Draft; the changed-file list equals the local diff to `main`.
- **Records:** one records follow-up per scope records the publication. No new receipt and no repeated publication-record loop.

## 3. Decision requested

| ID | Question | Options |
|---|---|---|
| PUB-S9 | Authorize publication of scopes 1–4 as listed | (a) all four; (b) a named subset; (c) none, kept local for bundle-based review |

Recommendation: (a). It lets the independent reviews of IMP-APP-01 S9, W-R7 r9 and M6-PX r4 bind to PR diffs instead of author-assembled bundles. Deferring blocks nothing technically, but every review must then use a bundle.
