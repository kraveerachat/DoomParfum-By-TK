---
id: IMP-APP-01-S14-PUBLICATION-PACKET
project: DoomParfum By TK
type: publication_authorization_packet
status: awaiting-owner-decision
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, w-r7, m6-px, publication, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# S14 consolidated publication authorization packet (PUB-S14, three scopes)

PUBLIC_SAFE. One request covering every S14 publication.
- PUB-S13 expired when its operation ended. The cached Owner account on this machine was **not used**, and no authorized agent identity exists.
- Every scope is therefore `LOCAL_ONLY` / `NOT_PUSHED` / `AGENT_CREDENTIAL_REQUIRED`.
- Nothing has been pushed, opened, edited or merged, and no new pull request is requested.

## 1. What would be published (exact SHAs)

Each local tip descends directly from its published Draft head, so every push is a **fast-forward** (ancestry verified locally in S14). S14 merged nothing from `main`.

| # | Scope | Branch | Remote head (verified at the start of S14) | Local tip to publish | New commits | Proposed operation |
|---|---|---|---|---|---|---|
| 1 | IMP-APP-01 (#43) | `feat/p30-u03-disposable-principal` | `fad585680d246bfc56516bf2d0f40347397c900d` | the S14 records commit on `821ff4181d0bb243342110834106f555e2abaa49` | `1c11609` (PUB-S13 records), `821ff41` (B-2, test tree only), S14 records | fast-forward push; update the Draft #43 body |
| 2 | W-R7 standalone (#44) | `plan/p30-u03-wr7-standalone` | `248f51749e3b950e440c749e7efca4b63e58e8ed` | `87be1cc50563e1687d37551d15bd3bddd65f659a` | `32bb2c7` (PUB-S13 records), `27e144b` (r15), `87be1cc` (records) | fast-forward push; update the Draft #44 body |
| 3 | M6-PX (#45) | `plan/p30-u03-m6-prefix-exception` | `7a39324475c6717a132c7fbd9eed23486ee55b32` | `8a4aa0f74b13deb651512c4170a3d3cdfa34c860` | `6e38fb3` (PUB-S13 records), `8a4aa0f` (closeout and receipt) | fast-forward push; update the Draft #45 body to the final description |

The IMP-APP-01 records commit contains this packet, so its SHA cannot be written inside it. The S14 final report gives it.

**Not touched:**
- `main`;
- PR #8;
- PR #46, still Draft at `cf186b4c2ab364900f311b4a32ddfebff3efbfa1`. Its local records child `c20b5e7` is **not** part of this request;
- every other branch.

## 2. Scope of each newly exposed diff

- **Scope 1:**
  - `service/tests/` only (`b2_closure_probe.py`, `test_s13_b2_alias_binding.py` and the new `test_s14_b2_expression_binding.py`);
  - Obsidian records: the IMP-APP-01 S13 review record, the S14 decision records, the handoff, the report, the summary and this packet, plus the task note and register appends.
  - No runtime file, migration, receipt or dependency is in it.
- **Scope 2:**
  - the W-R7 amendment (r15);
  - the r15 report and summary;
  - the task note and register appends.
- **Scope 3:**
  - the M6-PX sanitized review record, the final PR description, and the closeout report and summary;
  - the planning receipt (new; no existing receipt changed);
  - the task note and register appends.
  - No normative or fixture byte changes.

## 3. Pre-push checks to repeat at execution

- The remote head of each branch equals the column above, and `origin/main` is still `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`.
- Each push is a fast-forward.
- The newly exposed commits change only the paths in §2.
- The secret and privacy scan of the newly exposed diff is clean, and the validators are at baseline (44 / 35 / 57 explained).

## 4. Conditions on any authorization

- **Identity:** an authorized agent identity, or a fresh bounded exception naming this packet, the three branches and the exact SHAs.
- **Operations:** fast-forward pushes only, with no force-push. The PRs stay Draft unless the Owner personally marks #45 Ready for Review; there is no merge, auto-merge or self-approval by the agent.
- **Verification after each push:**
  - the remote head equals the listed SHA;
  - the PR is Draft;
  - the changed-file list equals the local diff to `main`.
- **Records:** one records follow-up per scope, kept local unless separately authorized.

## 5. PR #45 readiness (independent of scopes 1 and 2)

- **Scope 3 needs nothing from #43 or #44.**
- **The S13 review accepted r9's planning readiness** at the published head `7a39324`.
- **No technical blocker to the #45 merge.** The Owner may:
  - (i) authorize scope 3 and merge at `8a4aa0f`, with the receipt;
  - or (ii) merge at `7a39324`, and record the receipt afterwards.

## 6. Decision requested

| ID | Question | Options |
|---|---|---|
| PUB-S14 | Authorize publication of scopes 1–3 as listed | (a) all three; (b) a named subset (e.g. scope 3 only); (c) none, kept local for bundle-based review |

**Recommendation:** (a). It lets the focused successor review ([[2026-12-21_IMP-APP-01_S14_Successor_Review_Handoff]]) bind to the PR diffs, and it puts the #45 receipt on the PR before the Owner's merge.
