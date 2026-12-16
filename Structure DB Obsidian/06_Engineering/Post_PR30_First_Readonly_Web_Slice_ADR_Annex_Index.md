---
id: POST30-FIRST-SLICE-ADR-ANNEX-INDEX
project: DoomParfum By TK
type: decision_index
status: proposed
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, decision-index, error-envelope, application, public-safe]
source_of_truth: "../../README.md"
---

# First read-only web slice ADR: annex index (PROPOSED)

> **PROPOSED. Additive index only. Effective only together with the amendment that proposes each entry, after independent review and the Owner's merge.**
>
> This note links a clause of the frozen [[Post_PR30_First_Readonly_Web_Slice_ADR]] (Git LF blob SHA-256 `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5`) to a versioned annex that adjusts it. The frozen ADR is not edited; its bytes stay as merged. A reader of the frozen status table consults this index for any annex in force.

| Entry | Frozen clause | Annex | Scope of the exception | Proposed by | Status |
|---|---|---|---|---|---|
| IDX-1 | `Post30SafeError.v1` code-to-status table: `invalid_request` → 400 | **AT-04-M1 r3**, [[Post_PR30_U03_Amendment_A1_Core]] §5.1 | Method rejection only, for `POST /v1/auth/start/en`, `POST /v1/auth/start/th` and `GET /v1/auth/callback`: 405, exact `Allow`, the closed `invalid_request` envelope with a fresh `request_ref`, no `Set-Cookie`, before any operation work. Every other `invalid_request` stays 400 | Amendment A1-core (DPT-PLAN-011; split from proposed A1 r3) | PROPOSED; effective with A1-core |

No other annex exists. A new entry is added only by an amendment that is itself reviewed and merged.
