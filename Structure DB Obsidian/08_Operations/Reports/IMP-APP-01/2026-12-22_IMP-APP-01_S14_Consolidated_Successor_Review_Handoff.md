---
id: IMP-APP-01-S14-CONSOLIDATED-SUCCESSOR-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: awaiting-owner-commission
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-22
tags: [doomparfum, imp-app-01, w-r7, b-2, b-3, t39, successor-review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Consolidated successor-review handoff: the S14 changes (after PUB-S14)

PUBLIC_SAFE. Written for a reviewer who is **not** the author. It commissions nothing. The Owner decides whether to commission a review and who does it. The author started no review and takes no part in one.

This note consolidates [[2026-12-21_IMP-APP-01_S14_Successor_Review_Handoff]], which stays unchanged, with the facts established when PUB-S14 was published:
- the published heads;
- the full image digests;
- the private evidence manifest;
- an explicit B-3 verification request;
- the T39 question.

**Scope:** only the material S14 changes. Every item listed under "Unchanged and accepted" below stays resolved unless an S14 change materially affects it.

## 1. Exact bindings (published 2026-12-22 under PUB-S14)

| PR | Published head | Under review | Delta base (S13-reviewed) |
|---|---|---|---|
| #43, Draft | `84513e7ef962001418c2ba54960de347e9da0197` (records) | B-2 correction `821ff4181d0bb243342110834106f555e2abaa49`, which changes the test tree only | code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` |
| #44, Draft | `87be1cc50563e1687d37551d15bd3bddd65f659a` (records) | W-R7 r15 `27e144bd3d4e78581adccabdf6feafe623c38156` (document SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db`) | r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` |
| #45, Ready for Review | `8a4aa0f74b13deb651512c4170a3d3cdfa34c860` | nothing technical: r9 `c8203ede210292036285ac433e29e1ecb2dfc6db` was accepted in S13 | none |

The newly published commits are `1c11609`, `821ff41` and `84513e7` on #43; `32bb2c7`, `27e144b` and `87be1cc` on #44; and `6e38fb3` and `8a4aa0f` on #45.

## 2. What to review

### 2.1 B-2: scanner and AST gate corrections (`821ff41`)

The question in each case: is it closed, fail-closed and minimal?

1. **S13-B2-01** (`service/tests/b2_closure_probe.py`, `ast_process_refs`). Review:
   - the recursive module-value resolver;
   - the fixed-point binding model: chained, tuple, unpaired, annotated, walrus, `for` and comprehension targets over literal containers, and argument defaults;
   - fail-closed reporting of module values in positions not proved safe;
   - store-context attributes, which are treated as not being reads.

   **Counterexamples:** `test_s14_b2_expression_binding.py`, 6 classes and 27 tests. They include the reviewer's four shapes and 12 untracked-flow cases.
2. **S13-B2-02** (`shutil_copystat_lookup_constant`). The gate must require all three:
   - the exact CPython `lookup` bodies;
   - no rebinding of the parameter in the body, the decorators or the defaults;
   - only the expected free-name bindings.

   **Counterexamples:** 7 rebinding variants, 5 of which passed the S13 gate, plus the real `shutil` rebind in both branches.
3. **Pins.** Exactly two `os.py` sites are appended: line 73, and lines 627/637. That gives 134 pins over 63 keys. The 131 earlier sites are unchanged. Removing the S14 pins must leave those lines unclassified.
4. **Closure.** Check these results:
   - 671 modules;
   - 246 loaded hits, a strict superset of S13's 243;
   - 178 not-loaded hits;
   - 0 failures and 0 stale;
   - identical results on the runtime and test images.

   **Question:** is each of the 3 new loaded hits classified correctly?
5. **AnyIO.** Does the corrected proof now establish the conditional AnyIO 4.16.0 exclusion (Stack ADR r4 §4.6, U03 T20)?

### 2.2 W-R7 r15: clause and control reconciliation (`27e144b`)

Review only the S13 residuals, which r15 corrects in place with no new precedence layer:
- **S12-W7-02 residual:**
  - §6.6, the check order;
  - §6.17 (b) (ii), the first actual refusal;
  - §6.17 (b) (iii): target weakening versus collateral bypass, and the void rule;
  - (F1); (F2) with PR-1a; IL-8's survivor under B-H and B-S;
  - NC-W7-25;
  - the §11 IL, NC and per-check rows (C-8, C-9, C-11).
- **S12-W7-03 residual:**
  - §6.1, §6.4 (vi), the §6.18 (c) E guard and §12.2 (5): the GT that sees a foreign change aborts, F-0, F-1 and F-2 close the epoch, and counting restarts only in a fresh trusted epoch;
  - the narrowing of R-s item (8).
- **Also consider** the author's open observation on IL-1, IL-2 and NC-W7-14 (§16.10).

**Author-verified in S14:**
- §4.1, §6.3 and §8.1 are byte-identical to r14;
- the traceability counts: 49 IL rows, NC-W7-1 to NC-W7-28 with NC-W7-17b, and 62 T47 rows.

**Not affected:** PB-1, PB-2, PB-3 and C-PROV are unchanged and outside this review.

### 2.3 B-3: the s14b runtime image. Verify independently before recommending any extension

**What the Owner accepted:** B-3 is accepted **only** for the s13a images and code `d3301de` (DR-S14-1). It is **not** carried to s14b (DR-S14-5).

**What the author observed:** the s14b runtime platform image is byte-identical to s13a's. Only BuildKit's provenance attestation, and so the OCI index and local image ID, differ.

**Request:** verify that equivalence independently from the images themselves, not from the author's files. Then state whether you recommend that the Owner extend B-3 to the s14b image ID. **The Owner decides.**

**Runtime image.**

| Item | s13a (B-3 binding) | s14b (built from `821ff41`, cached build, nothing fetched) |
|---|---|---|
| OCI index / image ID | `sha256:2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883` | `sha256:80ffcd1d4ed632b5c36bb5ef64b3e3a9ae055d02116a23976d678144092c1ecb` |
| platform manifest | `sha256:ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e` | same |
| config | `sha256:085e7101d5137804792727f2f4105d74f2f474cabcb2f80b11591db6ba5e0e6c` | same |
| layers / diff IDs | 11 / 11 | the same 11 / the same 11 |
| attestation manifest | `sha256:1f4298b1dff93da293a106e00900e7c8cb7c8e004ac6efbb9f5300d180edd749` | `sha256:6606bbfb770be038baf331d522c38f5219c6fd6cdca43214eff988b87d618df6` |

**Test image.**

| Item | s13a | s14b |
|---|---|---|
| OCI index / image ID | `sha256:ba293d904eb0535dc0bd79402f09532ba774ac1945f4c90ed57a40d8db415050` | `sha256:b751bb872b2d646afae213c3ddeaa85510474c4624a581cf51ec040ec24cc85b` |
| platform manifest | `sha256:8fe394aa384b3f58c53fc531daddec04a3be7b397ead98c3b58ed88ae9dc942a` | `sha256:2a261c20c47c8a00899e1136690902650263e3359a4d4ad9c45b4fc34033172c` |
| config | `sha256:f237d4578ab5efa50c76c1a98270b1b3b1129dc3259b0a298b476e53a7854128` | `sha256:9aa0a613f7d2a40a66c9f46fe7f30973e844eac7186912da2d70cde0cabcf4cd` |
| layers | 12 | 11 identical; layer 12 (`tests/`) is `sha256:1b6246c4fb3b670c324295cb1c752f4aefdbf3d53a6afa9dae2cf3983c0b5966` |

Parity between Git and the s14b images: runtime 16/16 files, test 103/103.

### 2.4 T39 and the D_r timing boundary: independent assessment requested

**The accepted clause.** U03 r7 is the contract merged by PR #39, blob `a421f7e2caf882b504c52804ea6493b6611c4d6b`. In its §9, the row U03-T39 has been unchanged since r3:

Stimulus cell:

> Audit custody in the running container: drive every negative test, then inspect stdout, stderr, the container's log-driver configuration and the host's persisted container logs

Expected-result cell:

> No audit record, actor reference, `request_ref`, token, code or handle anywhere outside the in-memory ring; diagnostics contain only DG-1 content; the log-driver policy matches the fixed configuration

**The related clause.** The U03-T42 r5 stimulus in the same section:

> a cache-owned refresh whose valid result is posted at D_r − 1 ms, at exactly D_r and after D_r, with its waiter present, cancelled or already past its own deadline

**What the Owner approved.** OD-T42-S13 option (a) (DR-S14-2):
- the exact D_r ± 1 ms rows are driven in-process with a manual clock: `test_s12_t42_refresh_waiters`, 3 waiter states × 3 offsets, plus `PV24_Cache.test_T77_cache_owned_refresh_deadline`;
- the running container drives the representative `bc_refresh_waiters` case;
- `service/tests/t39_crosswalk.py` keeps the exact millisecond rows as `NOT_DRIVEN`, with the reason: exact millisecond posting cannot be produced deterministically from outside the container.

**The unresolved interpretation.** Does T39's "drive every negative test" require each exact D_r ± 1 ms row of T42 to be driven in the running container? If it does, option (a) departs from the accepted T39 text, and a narrow U03 planning clarification of T39's stimulus would be **mandatory**. If it does not, the approved option (a) already satisfies T39 for that boundary.

**Request:** assess which reading the accepted text supports, and say whether the clarification is genuinely mandatory. The author has not amended or reinterpreted any normative text. A planning amendment, if one is needed, is the Owner's decision.

## 3. Evidence and checks

**Private evidence.**
- S14 manifest: `SHA256SUMS`, 143 entries, SHA-256 `69f66ad3973b8cfe737191b4f7977a9575cdc2038c11af510bca0efa2b78cbcd`. All 143 entries were re-verified at PUB-S14.
- The S13 review: 41,431 bytes, SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11`, with its manifest of 196 entries, `449d5536081869518730401ff794289c72e497170628d4d9f959fe89ff8a8611`.
- Both are held privately; the Owner supplies them on commission.

**Author-run in S14** (disposable local Docker; no CI exists):

| Check | Result |
|---|---|
| RED: the S14 module against `d3301de`, on s13a-test | 27 tests; 18 fail (17 FAIL + 1 ERROR; 42 failures and 1 error counting subtests); the 9 passing tests are controls |
| GREEN on s13a-test | 106 OK |
| GREEN, baked into s14b-test | 82 + 24 OK |
| Closure, both images | as in §2.1 item 4 |
| Full regression | 605 tests: OK, 0 failures, 4 explained skips |
| T46 frozen row | byte-equal to S12 and S13 |
| Docker volumes | 153 before and after; nothing left over |

**Not re-run in S14:** mutation, the T39 phases and H1. S14 changed no service, harness, runtime or H1 parameter.

**Static checks at PUB-S14 (not clean results):**
- `validate_docs.py` reports 44 / 35 / 57 diagnostics on #43 / #44 / #45.
- Every diagnostic is inherited from `main`: an unresolved wiki link whose text is on `main` and in no added line, or one of the 2 stale-evidence diagnostics that `main` itself produces.
- `git diff --check` is clean.
- The secret and privacy scan of the newly exposed lines found 0 hits.

## 4. Unchanged and accepted: do not reopen without new evidence

- **Code:** `d3301de` is unchanged at the #43 head. Between `d3301de` and `84513e7` there are 0 changes under `service/` outside `service/tests/`, and 0 under `database/`.
- **Migrations and receipts:** migrations 001–008 and every existing receipt are unchanged.
- **Resolved in S13:** the backend (S12-BE-01); the B-3 H1 evidence on s13a; S12-W7-01 (the copied blocks are byte-identical); T46 preservation; M6-PX r9 (normative blob `9cad72ed986a327661032d6d662c40143a86fda8` and fixture blob `0de4fb2301426cbfd4d9ad0ecc4c996bb8fc2d95`, unchanged at `8a4aa0f`); PR #46.
- **The S13 ledger:** [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]].

## 5. Out of scope, and decisions the review does not make

**Out of scope:**
- PB-1, PB-2, PB-3 and C-PROV;
- Keycloak commissioning, live databases and real accounts;
- U05, U06 and U07;
- the formal U01 / DPT-GATE-012 G-IND;
- PR #46 and PR #8.

**Owner decisions, not the reviewer's:**
- the merge of #45 at `8a4aa0f`;
- the planning merge of #44, after review and PB;
- extending B-3 to s14b;
- any T39 planning clarification;
- formal B-2, T39, T46, C-PUBLIC-H and U03 acceptance.

**Provenance:** the Owner decides it for the S14 review; fresh isolated scopes are expected. No record claims strict fresh-lead eligibility or formal G-IND.
