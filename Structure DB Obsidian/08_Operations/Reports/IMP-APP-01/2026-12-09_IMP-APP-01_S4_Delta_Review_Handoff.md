---
id: IMP-APP-01-S4-DELTA-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-09
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Delta-review handoff: IMP-APP-01 S4 remediation and U03 Amendment A1 r2

PUBLIC_SAFE. For an **independent, non-author reviewer**. Its purpose is to close, or keep open, each finding of the S3 consolidated review. Only the S4 delta needs review; the S3 review stands for everything else. Author verification is not independent closure. Report: [[2026-12-09_IMP-APP-01_S4_Report]]. Finding tracker: [[2026-12-09_IMP-APP-01_S3_Independent_Review_Record]].

## 1. Bound identities (verify first)

| Ref | Value |
|---|---|
| `origin/main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` (the local `main` ref is stale; do not use it) |
| Reviewed S3 code / records | `13716b948ed267b36648f5acc31b799ca396ec29` / `bd2ee78bee5565cad9179e2eccc246d1dbbbac65` |
| S4 opening record | `685bc5b` |
| S4 code checkpoints | `ed35f192837124d04b20e00084a689b98268b1b5` → `1eae6b9c03167b2786d73879c40275df8d806683` → `d2a5adb45eb7d82709cc56cc41b9ae677707ade5` (final code) |
| S4 records | the S4 records commit (child of `d2a5adb`; see `git log`) |
| Amendment A1 (unchanged) / A1 r2 | `080706fae43e6d8e87eda3d575423e951b2eaf17` / `4d1da2edfc1c8a2f0cd3bd6434ba81a2b823f12d` |
| A1 r2 Git LF blob SHA-256 | `ea71be3925ee9513c15239901aa39501e0d583528a29796360a75900aa535e00` |
| Final image pair | runtime `sha256:7ca8a74935455614756d6729baa4ebb6a9c66c362ed314947d0db00f25ab74c5`; test `sha256:1fe1a34a8466fd3e95785fa566a74af9524354f9b4a2598ed67600697ba35c17` (built from an LF-exact export of `d2a5adb`) |
| Review of S3 | SHA-256 `02c0ea2f1ef98631af6a0079c40d553487990585fcd9e9389d998bba0503c503` (held privately) |

Both branches are local only. The reviewer needs read access to the two worktrees, or a bundle the Owner provides. Raw logs are held privately; the report gives their SHA-256.

## 2. Delta to review

- **Code:** `git diff 13716b9 d2a5adb -- service database`. 009 changed; 001–008 are unchanged.
- **Amendment:** `git diff 080706f <A1 r2 commit>`. Five Markdown paths; A1 itself unchanged.
- **Records:** `git diff bd2ee78 <S4 records commit> -- "Structure DB Obsidian"`.

## 3. Questions for the reviewer

1. **R1.** Does `Runtime` (used by `main()`) route every reload through the per-binding authority transition? Is an unchanged binding left available? Can a snapshot superseded during asynchronous admission ever be used? Is refusal wired to the binding stop in production? Are CANCEL_ACKED and CLOSED recorded only when observed?
2. **R1 G1.** Are the start-up rows M1, M3–M7 and M11 complete enough for §7.4/§7.6? Is it acceptable that M2 is enforced by the per-connection closure check rather than separately at start-up?
3. **R2.** Are the path operations exact-method APIRoutes with the guard before work? Is the callback accounting budget-first? Is T8 → T9 reached before purge? Is disconnect propagated through the real service boundary? Does PV-14 require an actual access token?
4. **R3/A1-1.** Is the structured E-SUB-1 assertion set sufficient? Is the image binding (LF-exact export, blob comparison) sound?
5. **R4/A1-2.** Does the ordered-observation argument (A1 r2 §4.2–§4.4) establish completeness, stable identity and fail-closed behaviour on REL_16_16? Is there a path by which a backend authenticated before t_N is in neither L nor A? Are the residuals acceptable, including the C-PROV fence-role inheritance item?
6. **AT-04-M1.** Is the annex narrow enough? Should the Owner prefer the empty-body variant?
7. **R5/T46.** Do the binding, qualification, prefix inventories, classification and negative controls answer R5? Remember that C-PUBLIC-H stays BLOCKED.
8. **R6.** Is the ledger independent of observed membership in every path? Are the corrected T47 mappings (R-e, R-l, R-m, R-q) and the new T05, T09 and T17 cases genuine?
9. **R7.** Is the slot now tied to the actual thread exit and restored on start failure? Are the stalled-send and two-worker measurements adequate for B-3?
10. **T10 test correction.** Is the author's diagnosis right? The statement timeout is capped at the remaining deadline, so a 1 ms acknowledgement bound can legitimately be met by the server's own cancellation.

## 4. How to reproduce (disposable only)

```text
# whole suite on the final test image (≈ 15–20 min; two S3 modules wait past L + V_max on purpose)
DPT_TEST_IMAGE=dpt-u03-svc:s4-test  DPT_TEST_PATTERN=test_*.py  (Compose project dpt-u03-<runid>)
# A1 r2 experiment only (non-effective)
DPT_TEST_PATTERN=test_db_wr7_a1r2.py
# E-SUB-1 probe in the runtime image (no network, probe read-only)
docker run --rm --network none -v <abs>/service/tests/esub1_probe.py:/probe/esub1.py:ro \
  --entrypoint python dpt-u03-svc:s4-runtime -B -I /probe/esub1.py
# containment with the lock mounted
docker run --rm --network none -v <abs>/service/tests/runtime_containment.py:/probe/rc.py:ro \
  -v <abs>/service/requirements.lock:/probe/requirements.lock:ro --entrypoint python dpt-u03-svc:s4-runtime -B -I /probe/rc.py
# T39
python service/tests/t39_driver.py <runid> dpt-u03-svc:s4-runtime dpt-u03-svc:s4-test <evidence dir>
```

Use a unique run id and only `dpt-u03-*` resources. Never run a global Docker cleanup. No live database, identity provider or rotation.

## 5. Not to be reviewed as accepted

- Implementation is BLOCKED. B-1 is BLOCKED; B-2 is CONDITIONAL and **not satisfied**; B-3 is CONDITIONAL.
- A1 r2 is PROPOSED. Nothing normative from it is implemented, and AT-04 conformance is conditional.
- T46 is a candidate only. C-PUBLIC-H is BLOCKED.
- T36 genuine process restart is **not demonstrated**. T45 and the 62-row T47 are amendment-dependent.
- U01/G-IND, C-REVAL, D-KC-C, D-TLS, C-PROV, U05, U06, UP-G1 and LR-08-B keep their status. No receipt exists.
