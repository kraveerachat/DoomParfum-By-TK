---
id: IMP-APP-01-S5-DELTA-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-14
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Delta-review handoff: IMP-APP-01 S5 and U03 Amendment A1 r3

PUBLIC_SAFE. For an **independent, non-author reviewer**. Its purpose is to close, or keep open, the findings of the S4 focused delta review. Only the S5 delta needs review; the earlier reviews stand for everything else.

Author verification is not independent closure, and this session stops at the review boundary.
- Report: [[2026-12-14_IMP-APP-01_S5_Report]].
- Finding tracker: [[2026-12-14_IMP-APP-01_S4_Focused_Delta_Review_Record]].

## 1. Bound identities (verify first)

| Ref | Value |
|---|---|
| Approved `main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| Reviewed S4 code / S4 records | `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` / `43357d48b01723fdcb69173aaf546668fa65bc6b` |
| S5 code | `92f0d5636fe3083606208b472b4e15a7a78f131a` (parent `43357d4`) |
| S5 records | the S5 records commit (child of `92f0d56`; see `git log`) |
| A1 r2 / A1 r3 | `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` / `d73746f3a7281aed100036a6bffda2c576da0b30` |
| A1 r3 Git LF blob SHA-256 | `4d0b93366154d1c55224e8636ac45aefbd8ac7a770481a51981c0fc4bfaa92a2` (38,085 bytes) |
| Final image pair | runtime `sha256:86394fa7b2889ab8c1fe05ed9b22902811868c86a4386adb7826574bcf7d5c9a`; test `sha256:e4f02b677c3795083ec5a714d30562ebb7adfe4d55bfbfbe232e7e64b83f5ec4` (LF-exact export of `92f0d56`) |
| S4 focused delta review | SHA-256 `f271df2dc85faaf61c34497682cefcca01396483ad9e24ddbfdc58da988c130a`, 24,397 bytes (held privately; unmodified) |

Both branches are local only. The reviewer needs read access to the two worktrees, or a bundle the Owner provides. Raw logs are held privately; the report gives their SHA-256.

## 2. Delta to review

- **Code:** `git diff d2a5adb 92f0d56 -- service database`. Five production files, one existing test changed only for the hook signature, and new tests. Migrations are unchanged.
- **Amendment:** `git diff 4d1da2e d73746f`. A1 r3 is new. A1 and A1 r2 are unchanged. The annex index gains an additive entry.
- **Records:** `git diff 43357d4 <S5 records commit> -- "Structure DB Obsidian"`.

## 3. Questions for the reviewer

1. **R1-a: generation-bound refusal.** Is `Broker._checks`, together with `Authority.stop_binding(snapshot)` and `ActivationManager.stop_connections_for`, free of any await between the currency test and the stop? Can a refusal of a retired generation ever stop, disable or revoke a successor? Is `_Superseded` (not a refusal) right for a snapshot replaced during the awaited checks? Is the `stale_refusals` record sufficient for the operator?
2. **R2: callback teardown.**
   - Does every exit of the handler without a published result clear `live` and revoke an issued, unpublished session in one step?
   - Is the shielded drain bounded by the 1000 ms acknowledgement bound, and does the child keep AD-4 ownership?
   - Is it correct to re-raise when `current_task().cancelling()`, and to give the fixed 401 only for a cancellation of the child alone?
3. **R1-c / T11.** Are the M2 negatives for L and G, and the G1 upper bound at every migration prefix, adequate? Is observation P-1 (PUBLIC-default EXECUTE on `dpt_guard` at 005–006, unreachable without USAGE) acceptable? Is it right that the prefix method covers DB-local migrations only, not cluster-level role provisioning?
4. **T36.** Does the real-process SIGKILL-and-restart test at the 15 boundaries (including busy and the R6 out-of-step record) cover the r7 restart obligations? The fence-dependent cases are excluded as amendment-dependent.
5. **T15.** Is "after every negative test" met by the sweep (78 inspected, capture of every channel, per-channel controls)? Is the ledger-widened oracle in the sweep legitimate (the per-class set from the provisioning ledger, never from observed membership)?
6. **T39.** Is the per-case log diff with all cases inspected adequate?
7. **T46.** Is the expected surface truly independent of the observation (U03 r7 §7.6 rows plus the REL_16_16 SQL sources)? Are the comparison and negative controls sound, and is launcher-recorded image binding enough to answer image-label trust? T46 and C-PUBLIC-H stay BLOCKED in any case; no allowlist acceptance is requested.
8. **A1 r3 / W-R7 r3.**
   - Do premises P0–P8 hold on REL_16_16 at the cited lines?
   - Does the retirement anchor (t_V after the R5 acknowledgement, startup set S from the first observation after t_V, probes after R5 and before R8 giving 28P01 and 28000) close the A1 r2 counterexample, which is reproduced in `test_db_wr7_a1r3`?
   - Is identity-free classification complete?
   - Do the continuity checks at every observation fail closed?
   - Are the residuals (A1 r3 §4.7) acceptable?
9. **AT-04-M1 r3.** Is the express exception narrow (405, exact `Allow`, closed `Post30SafeError.v1` with `invalid_request` and a fresh `request_ref`; every other `invalid_request` stays 400)?
10. **Separability.** A1-1, A1-3 and AT-04-M1 r3 do not depend on A1-2 (A1 r3 §8). Should the Owner be advised to deliver them separately? No split is made without the Owner.

## 4. How to reproduce (disposable only)

```text
# whole suite on the final test image (≈ 15–20 min; two S3 modules wait past L + V_max on purpose)
DPT_TEST_IMAGE=dpt-u03-svc:s5-test  DPT_TEST_PATTERN=test_*.py  (Compose project dpt-u03-<runid>)
# focused S5 modules
DPT_TEST_PATTERN=test_db_s5_*.py | test_s5_callback_teardown.py | test_db_t15_sweep.py | test_db_t46_s5.py
# A1 r3 experiment only (non-effective)
DPT_TEST_PATTERN=test_db_wr7_a1r3.py
# RED: mount the S5 test files over an image of d2a5adb (expect R2 failures 3, R1-a failures 4)
# E-SUB-1, containment, lock and T39: as in the S4 handoff, with the s5-runtime / s5-test tags
python service/tests/t39_driver.py <runid> dpt-u03-svc:s5-runtime dpt-u03-svc:s5-test <evidence dir>
```

Use a unique run id and only `dpt-u03-*` resources. Never run a global Docker cleanup. No live database, identity provider or rotation.

## 5. Not to be reviewed as accepted

- Implementation is BLOCKED. B-1 is BLOCKED; B-2 is CONDITIONAL and **not satisfied**; B-3 is CONDITIONAL.
- A1 r3 is PROPOSED. Nothing normative from it is implemented; AT-04 conformance is conditional on it.
- T46 and C-PUBLIC-H are BLOCKED. T45 and the 62-row T47 are amendment-dependent.
- U01/G-IND, Q-F, BatchA, C-REVAL, D-KC-C, D-TLS, C-PROV, U05, U06, UP-G1 and LR-08-B keep their status. No receipt exists.
