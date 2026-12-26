---
id: IMP-APP-01-S6-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: final
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, application, p30-u03, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Delta-review handoff: IMP-APP-01 S6

PUBLIC_SAFE. For an **independent, non-author reviewer**. Its purpose is to close, or keep open, the findings of the S5 focused delta review that S6 addressed in the implementation. Only the S6 delta needs review; the earlier reviews stand for everything else.

Two other S6 deliverables have their own handoffs and decisions:
- A1-core: reviewed through its own handoff on `plan/p30-u03-a1-core`.
- W-R7: an Owner decision, recorded on `plan/p30-u03-amendment-a1`.

Author verification is not independent closure, and this session stops at the review boundary.
- Report: [[2026-12-14_IMP-APP-01_S6_Report]].
- Finding tracker: [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]].

## 1. Bound identities (verify first)

| Ref | Value |
|---|---|
| Approved `main` | `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` |
| Reviewed S5 code / S5 records | `92f0d5636fe3083606208b472b4e15a7a78f131a` / `780f58aae471afa8333da9571b83563504ef139a` |
| S6 code | `82683c05bb0c87edd9c89bb8db73ba483b588d88` (parent `780f58a`), then the test-only fix `7b8eb851c5ed0c20722aa6e57aff88304a122d81` (T26 isolation; report §9.1) |
| S6 records | the S6 records commit (child of `7b8eb85`; see `git log`) |
| A1-core (separate review) | `d21dcb8809c99448b6864014f5799801d72f27e5` on `plan/p30-u03-a1-core` |
| W-R7 status and Owner decision (no review requested before the Owner decides) | `8e7cf885a869f152857949a2058790e6a304487c` on `plan/p30-u03-amendment-a1` |
| Final S6b image pair (LF-exact `7b8eb85`) | runtime `sha256:02a2e85602ab98cae5fd733e5ba6344fbfabb933bae833e330a726ac00cf2fd7`; test `sha256:68ad7f778016046455b163ac83251b780673aaeb99eb501262c336951c0ff0a1` |
| S5 focused delta review | 29,762 bytes, SHA-256 `440242c86aced9bcc80d86188c78d6aa8418545efef0be492adbcfb9050f589c` (held privately; unmodified) |
| S6 private evidence manifest | `447ab29773b6f1df567fa4dfc2266846136535055353f619a8829b9862876fef` (250 entries; held privately; S1–S5 evidence not overwritten) |

All three branches are local only. The reviewer needs read access to the worktrees, or a bundle the Owner provides.

## 2. Delta to review

- **Code:** `git diff 780f58a 7b8eb85`, six paths:
  - `service/app.py`;
  - `service/tests/test_s6_callback_publication.py` (new);
  - `service/tests/test_db_s6_t11_prefixes.py` (new);
  - `service/tests/test_db_t15_sweep.py`;
  - `service/tests/t39_driver.py`;
  - `service/tests/test_static_startup.py` (test-only lock cleanup, `7b8eb85`).

  No production principal, OIDC, migration or dependency file changed.
- **Records:** `git diff 7b8eb85 <S6 records commit> -- "Structure DB Obsidian"`.

## 3. Questions for the reviewer

1. **R2.** Does binding publication to the completed ASGI send close the window between issuance and cookie delivery?
   - "Completed send" means `http.response.start` with 200 and the session cookie, followed by the final body, in the outermost layer, with revocation of the exact issued session in `finally`.
   - Does the combined child-and-watcher wait, with its bound, close the drain overrun for slow-cancelling and non-cooperative children?
   - Is preferring a known disconnect over a finished child correct, given that the server's send succeeds silently after a disconnect?
2. **T11.** Are the contract-written expectations correct for every M1–M13 row at prefixes 001–009?
   - What is the correct contract reading of raw M6 at 005 and 006, where raw is 24 and 30 and reachable is 0? The test marks it CONTRACT-OPEN and does not decide it.
3. **T15.** Are the derived population and its 15 reasoned exclusions the accepted negative-test population? Is the response oracle complete for the closed error contract?
4. **T39.** Do the added cases and the persisted-log predicate (rotations included) meet the agreed coverage?
5. **T46.** Is the offline OCI descriptor chain (index → amd64 manifest → config, with layers and `diff_ids`) an adequate launch binding? The independent exact built-in membership is still **not** supplied, so T46 stays BLOCKED.
6. **T36.** It is still open: separate R2/R3/R4 boundaries and interrupted-R8 outcomes, which depend on OD-W7-2. Please confirm that no other independently required case is missing.

## 4. Unchanged and out of scope

- AT-04-M1 is not implemented as a normative change; the existing 405 behaviour is unchanged.
- T45 and T47 stay AMENDMENT-DEPENDENT; T08 is CONDITIONAL.
- The H1 strict rejection at D is preserved. The worker cleanup ceiling is cleanup only, not acceptance.
- The Authlib discrepancy and the attestation limitation are retained.
- Still open: C-PUBLIC-H, C-PROV, C-REVAL, D-KC-C, D-TLS, U05, U06, UP-G1, LR-08-B, U01/G-IND, Q-F and BatchA.
- No live procedure is authorized.
