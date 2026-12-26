---
id: S10-PUBLICATION-AUTHORIZATION-PACKET
project: DoomParfum By TK
type: authorization_request
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, publication, authorization, p30-u03, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# S10 consolidated publication authorization packet (PUB-S10, four scopes)

PUBLIC_SAFE. One request for the Owner covering every S10 publication. It **supersedes PUB-S9**, which was never acted on: every scope has moved since. Nothing here has been pushed, opened or merged.

**Why this packet exists:**
- The only GitHub identity on this machine is the Owner's cached account. The S10 instruction states that earlier one-time publishing exceptions have expired and grants no permission to use a cached Owner account.
- No authorized agent identity exists.

Each scope is therefore `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED` / `AGENT_CREDENTIAL_REQUIRED`.

## 1. What would be published (exact SHAs)

All three new branches start from `main` `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`.

| # | Scope | Branch | Remote now | Local tip to publish | Commits ahead of `6c60de3` | Proposed operation |
|---|---|---|---|---|---|---|
| 1 | PR #42 records (A1-core post-merge) | `docs/dpt-plan-011-a1-core-post-merge` | `ebab200a2ed59581c634d8ea97b545318392b678` (Draft PR #42 head) | `e4d2d90f6bac25a22188691a3b31bde21fb478bc` (unchanged in S10) | 3 ahead of the remote head (`266b7a8`, `8fbaee1`, `e4d2d90`) | fast-forward push to the existing branch, which updates Draft PR #42; no new PR, no receipt |
| 2 | IMP-APP-01 implementation | `feat/p30-u03-disposable-principal` | none | the S10 records commit on code `2aba0256e94812acbf2b06638dcbe0bbbda3272c` | 40 with the records commit | first push; open **one Draft implementation PR** against `main` |
| 3 | W-R7 standalone amendment | `plan/p30-u03-wr7-standalone` | none | `bca729af16f692dcc07c1df4aee972ffdadc93f3` (r11 `bb89973` + records) | 11 | first push; open **one Draft Planning Amendment PR** (OD-W7-6) |
| 4 | M6-PX amendment | `plan/p30-u03-m6-prefix-exception` | none | `bca980ad59a644ecfe9e2a58c495910d87289df8` (r6 `25fe844` + records) | 11 | first push; open **one Draft Planning Amendment PR** (OD-M6PX-3) |

The full SHA of scope 2's records commit is given in the S10 final report and in the task-note session entry. It is the commit that contains this packet, so it cannot be written inside it.

**Not touched:** PR #8 (unrelated); `main`; every other branch and worktree.

## 2. Conditions on any authorization

- **Identity:** an authorized agent identity, or a fresh bounded exception that names this packet, the four branches and the exact SHAs above.
- **Operations:** fast-forward pushes only, with no force-push. Pull requests are Draft only, with no merge, auto-merge or self-approval, and the PR bodies come from the records.
- **Verification after each operation:**
  - the remote head equals the listed SHA;
  - PR state is Draft;
  - the changed-file list equals the local diff to `main`.
- **Records:** one records follow-up per scope records the publication. No new receipt and no repeated publication-record loop.

## 3. Decision requested

| ID | Question | Options |
|---|---|---|
| PUB-S10 | Authorize publication of scopes 1–4 as listed | (a) all four; (b) a named subset; (c) none, kept local for bundle-based review |

Recommendation: (a). It lets the independent reviews of IMP-APP-01 S10, W-R7 r11 and M6-PX r6 bind to PR diffs instead of author-assembled bundles. Deferring blocks nothing technically, but every review must then use a bundle.
