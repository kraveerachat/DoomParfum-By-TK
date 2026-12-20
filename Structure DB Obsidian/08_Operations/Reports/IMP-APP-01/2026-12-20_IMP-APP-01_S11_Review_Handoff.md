---
id: IMP-APP-01-S11-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, review-handoff, implementation, p30-u03, w-r7, m6-px, t46, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Review handoff: S11 exact-SHA independent re-review (IMP-APP-01, W-R7 r12, M6-PX r7) and T46 Owner handoff

PUBLIC_SAFE. The author wrote this for a reviewer who is **not** the author. It commissions nothing; the Owner chooses and commissions the reviewer.

The S11 instruction does not allow the author-controlled Codex loop to be repeated, so **no author-directed review round was run in S11**. Each correction below is an author claim until an independent reviewer verifies it at the exact SHAs.

## 1. Exact bindings

| Scope | Delta base (reviewed in S10) | Under review | Records | PR (published head) |
|---|---|---|---|---|
| IMP-APP-01 | code `2aba0256e94812acbf2b06638dcbe0bbbda3272c` (records `d9dabeb7`) | code `ac0a4e3ebeecbb258dd0581f38ee7312b0deba94` (S11 commits `8707609`..`5fe7069` plus the merge of `origin/main` `fdd6c41`) | the S11 records commit after `ac0a4e3` | Draft #43 (`0239cfb8`) |
| W-R7 standalone | r11 `bb899733a7d592436a5aee62a01d88e198f4e226` | r12 `30271bc` (Git LF SHA-256 of the amendment `d95643e8207e5ed59c7ac4b76b640b32b4c10e1edf5ebfe2ce6a3d3adc62b994`); merge `cce037f` | `be05a98` | Draft #44 (`bca729af`) |
| M6-PX | r6 `25fe84444a3a894014a0b3f7c58fcae07970ecc3` | r7 (the SHA is in the M6-PX r7 report on its branch) | M6-PX records commit | Draft #45 (`bca980ad`) |

The images for IMP-APP-01 are in [[2026-12-20_IMP-APP-01_S11_Report]] §5: runtime `sha256:092d9298…2bb40`, test `sha256:40f9e2d5…59f4`, both built from `ac0a4e3`. The image IDs include an attestation. Compare a rebuild by its platform manifest and layers.

If the branches are not published, review from a bundle with the exact SHAs above, verified by `git bundle verify` and `git rev-parse`.

## 2. What to review

1. **S10-BE-01 (`8707609`).**
   - Does one owner per connection govern every phase?
   - Can a close ever overlap live work?
   - Are quarantine and fail-closed admission bounded and recoverable?
   - Does `test_s11_broker_lifecycle` detect overlap at the forbidden boundary under concurrent, repeated and persistent resistance, and does it fail on `d9dabeb`?
2. **S10-BE-02 (`5ea01fa`, `5fe7069`).** Does a COMPLETED tombstone keep only the issued-session identifier, through logout, expiry, restart and serial renewals?
3. **S10-BE-03 (`12d7600`).**
   - Do `t39_stack.py` and `t39_crosswalk.py` drive every T39 negative in the running container, including T10 DB cancellation and timeouts, T17 admission and the BC-42 set?
   - Is the class map complete (33 case classes)?
4. **S10-B2-01 (`9e6bcdb`).**
   - Is only the proven `ast.Eq` true body marked as a main guard?
   - Are the named process APIs caught in code contexts?
   - Is the final-image closure (0 stale, 0 failures) correct for the new pins?
   - Does the AnyIO exclusion now hold?
5. **Dependencies (`8c0afc4`).** Do the CPython 3.14.11 digest, Authlib 1.9.12 hashes and re-derived pins match the Owner directions, with no other change?
6. **S10-T46-01 (`cc1ef73`).** Is the built-in oracle independent of the observed catalog, and does the frozen full-row comparison cover every field and prefix?
7. **W-R7 r12 §6.16.** Does each of (a) to (e) close S10-W7-01 to S10-W7-05? The REL_16_16 source lines cited for S10-W7-02 still need the author's re-reading, which is open.
8. **M6-PX r7.** S10-M6-01 to S10-M6-03: the grammar, the system-access column privileges, and the control diagnostics, including NC7 and the literal fallback.
9. **Runtime.** Ideally, reproduce the full regression, T39 phases 1 and 2, closure and H1 on a fresh Linux runtime. The S10 reviewer could not run Docker.

## 3. Out of scope

- PB-1, PB-2 and PB-3, and C-PROV.
- Keycloak commissioning.
- U05, U06 and U07.
- Formal U01 / DPT-GATE-012 G-IND.

## 4. T46 Owner handoff (no acceptance)

- **Candidate:** `service/tests/allowlists/t46_candidate_s11.json` at `cc1ef73` (rows_sha256 `4d33c5ee…`). Full-row frozen enforcement is in `test_db_t46_s11.py`, which passed on the final image as part of the full regression.
- **Owner direction (2026-12-20):** retain and correct; **defer acceptance**. Do not promote T46 or C-PUBLIC-H.
- **Open before any acceptance:**
  - independent review of the S11 oracle and the frozen comparison;
  - an independently chosen image run;
  - the formal T46 gate;
  - the separate external C-PUBLIC-H gate.

| ID | Decision | Options |
|---|---|---|
| OD-T46-S11 | Disposition of the S11 candidate | (a) accept it as review input for the independent re-review (recommended); (b) defer |

## 5. Next steps: AT-04-M1, T45 and T47

See [[2026-12-20_IMP-APP-01_S11_Report]] §7. AT-04-M1 is executable now and was executed. The W-R7-bound T45 and T47 rows are amendment-dependent.
