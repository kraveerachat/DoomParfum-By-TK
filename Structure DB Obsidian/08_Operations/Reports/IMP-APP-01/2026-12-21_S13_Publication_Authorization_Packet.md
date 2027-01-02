---
id: IMP-APP-01-S13-PUBLICATION-PACKET
project: DoomParfum By TK
type: publication_authorization_packet
status: awaiting-owner-decision
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, w-r7, m6-px, publication, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# S13 consolidated publication authorization packet (PUB-S13, three scopes)

PUBLIC_SAFE. One request covering every S13 publication.
- PUB-S12 expired when its operation ended. The cached Owner account on this machine was **not used**, and no authorized agent identity exists.
- Every scope is therefore `LOCAL_ONLY` / `NOT_PUSHED` / `AGENT_CREDENTIAL_REQUIRED`.
- Nothing has been pushed, opened or merged, and no new pull request is requested.

## 1. What would be published (exact SHAs)

Each local tip descends directly from its published Draft head, so every push is a **fast-forward** (ancestry verified locally in S13). S13 merged nothing from `main`.

| # | Scope | Branch | Remote head (last verified) | Local tip to publish | New commits | Proposed operation |
|---|---|---|---|---|---|---|
| 1 | IMP-APP-01 | `feat/p30-u03-disposable-principal` | `4adbfa48abb3fe469a323eda1bb3884852824e08` (Draft #43) | the S13 records commit on code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` | `0245209` (PUB-S12 records), `5224bf0`, `eeaad1e`, `d3301de`, S13 records | fast-forward push; update the Draft #43 body |
| 2 | W-R7 standalone | `plan/p30-u03-wr7-standalone` | `b7aa2a992fc39ad1f2c5811626eca0abc0774776` (Draft #44) | `248f51749e3b950e440c749e7efca4b63e58e8ed` | `9001c1b` (PUB-S12 records), `2adcda7` (r14), `ddbb7b9`, `248f517` (records) | fast-forward push; update the Draft #44 body |
| 3 | M6-PX | `plan/p30-u03-m6-prefix-exception` | `69a610ee7cc81244a8582e7bc5a5326254dd1b98` (Draft #45) | `7a39324475c6717a132c7fbd9eed23486ee55b32` | `23f05dc` (PUB-S12 records), `c8203ed` (r9), `7a39324` (records) | fast-forward push; update the Draft #45 body |

The IMP-APP-01 records commit contains this packet, so its SHA cannot be written inside it. The S13 final report gives it.

**Not touched:**
- `main`;
- PR #8;
- PR #46, still Draft at `cf186b4c2ab364900f311b4a32ddfebff3efbfa1`. Its local records child `c20b5e7` is **not** part of this request (DR-S13-4);
- every other branch.

## 2. Pre-push checks to repeat at execution

- The remote head of each branch equals the "remote head" column, and `origin/main` is still `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`.
- Each push is a fast-forward.
- **Scope:** the newly exposed commits change only the paths listed in the S13 report, and no migration 001–008 or receipt.
- **Scan:** the secret and privacy scan of the newly exposed diff is clean.

## 3. Conditions on any authorization

- **Identity:** an authorized agent identity, or a fresh bounded exception naming this packet, the three branches and the exact SHAs.
- **Operations:** fast-forward pushes only, with no force-push. The three PRs stay Draft: no Ready for Review, merge, auto-merge or self-approval.
- **Verification after each operation:**
  - the remote head equals the listed SHA;
  - the PR is Draft;
  - the changed-file list equals the local diff to `main`.
- **Records:** one records follow-up per scope, kept local unless separately authorized.

## 4. Decision requested

| ID | Question | Options |
|---|---|---|
| PUB-S13 | Authorize publication of scopes 1–3 as listed | (a) all three; (b) a named subset; (c) none, kept local for bundle-based review |

**Recommendation:** (a). It lets the exact-SHA successor review ([[2026-12-21_IMP-APP-01_S13_Successor_Review_Handoff]]) bind to the PR diffs.
