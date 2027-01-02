---
id: IMP-APP-01-S14-SUCCESSOR-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: awaiting-owner-commission
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, w-r7, m6-px, b-2, successor-review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Successor-review package: S14 focused review (IMP-APP-01 B-2, W-R7 r15)

PUBLIC_SAFE. Written for a reviewer who is **not** the author. It commissions nothing: the Owner decides whether and whom to commission. No author-controlled review loop was run in S14. Each S14 correction is an author claim until a non-author reviewer verifies it at the exact SHAs.

The scope is **limited to the material S14 changes**. Findings that the S13 review resolved stay resolved unless an S14 change materially affects them (§4).

## 1. Exact bindings

| Scope | Delta base (reviewed in S13) | Under review | Records | PR (published head) |
|---|---|---|---|---|
| IMP-APP-01 B-2 | code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` (published `fad58568`) | `821ff4181d0bb243342110834106f555e2abaa49` (test tree only), on the PUB-S13 records commit `1c11609` | the S14 records commit after `821ff41` (its SHA is in the S14 final report) | Draft #43 (`fad58568`) |
| W-R7 standalone | r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` (published `248f5174`) | r15 `27e144bd3d4e78581adccabdf6feafe623c38156` | `87be1cc50563e1687d37551d15bd3bddd65f659a` | Draft #44 (`248f5174`) |
| M6-PX | r9 `c8203ede210292036285ac433e29e1ecb2dfc6db`, **accepted** in S13 | nothing technical. The closeout records and receipt `8a4aa0f74b13deb651512c4170a3d3cdfa34c860` change no normative or fixture byte | `8a4aa0f` | Draft #45 (`7a39324`) |

**Images.** S14 changes no runtime file. The runtime file set is byte-equal to s13a's (16 of 16). A rebuild from `821ff41` (tag s14b) reproduces the s13a runtime **platform image** byte for byte: the same platform manifest `ed5779fc…0027e`, config `085e7101…6e0c` and layers. Its OCI index, and so its local image ID (`sha256:80ffcd1d…1ecb`), differ only because BuildKit's build-provenance attestation records different build metadata (S14 report §6). The s14b test image differs from s13a's only in the `tests/` layer. B-3 is accepted by the Owner at s13a / `d3301de` only (DR-S14-1). It is not carried to any image that differs.

If the branches are not published, review from a bundle with the exact SHAs above, verified by `git bundle verify` and `git rev-parse`.

## 2. Reviewer environment

The S13 review is the precedent (A1–A4).
- **Docker:** use the supported scoped approval.
- **Images:** the exact local s13a images (the B-3 binding), and the s14b images built from `821ff41`.
- **Evidence:** the author's S14 evidence has its own private `SHA256SUMS`: 143 entries, SHA-256 `69f66ad3973b8cfe737191b4f7977a9575cdc2038c11af510bca0efa2b78cbcd`.
- **Provenance (DR-S14-3):** the Owner accepted the disclosed continuing non-author lead provenance for S13. For S14 the Owner decides again; fresh isolated scopes are expected, and the author takes no part.

## 3. What to review

1. **S13-B2-01 (`821ff41`, `service/tests/b2_closure_probe.py` `ast_process_refs`).**
   - **The reviewer's four shapes:** chained multi-target assignment, a walrus receiver, a constant import-call receiver, and `getattr` on it. Each should now be a reference and a code hit, and each should make `no_process_api_callers` refuse.
   - **The model is conservative:**
     - every assignment target binds, and a target is tracked only if every target is;
     - tuple pairing, unpaired destructuring, annotated, walrus, loop, comprehension and default-argument bindings all bind;
     - module-valued expressions resolve recursively: walrus, conditional and boolean expressions, `__import__` / `import_module` / `sys.modules`, and `getattr` with constants or defaults;
     - any module value in a position that is not provably safe is reported as unresolved (fail closed);
     - store-context attributes are not reads.
   - **Benign cases:** check the benign chains and modules (no hit, gate true).
   - **Pin delta:** exactly two appended `os.py` entries (line 73, `_get_exports_list(posix)`; lines 627 and 637, the `exec_func` calls in `_execvpe`). The 62 old keys and the 16 older `os.py` sites are unchanged. Removing the S14 pins must make lines 73, 627 and 637 unclassified.
2. **S13-B2-02 (`shutil_copystat_lookup_constant`).**
   - The gate should require the exact CPython `lookup` bodies, no rebinding of `name` in the body, decorators or defaults, and the expected free-name bindings (`os` by import, no `getattr`, `_nop` only as `copystat._nop`).
   - The seven rebinding variants should fail it: decorator in either branch, a body rebind in the other branch, a default argument, a `nonlocal os` rebind, a `getattr` shadow and a `_nop` rebind.
   - The real `shutil` decorator mutation, in both branches, should fail both this gate and `no_process_api_callers`.
   - The unmodified closure should pass.
3. **Closure on both images:**
   - 671 modules;
   - loaded hits 246 (S13: 243), a strict superset of S13's, with 0 removed;
   - not-loaded 178;
   - 134 pins / 63 keys;
   - 0 stale and 0 failures, with every gate true.

   Is each of the 3 new loaded hits correctly classified?
4. **AnyIO:** does the corrected proof now establish the conditional AnyIO 4.16.0 exclusion (Stack ADR r4 §4.6, U03 T20)?
5. **W-R7 r15** (the S13 residuals only):
   - §6.6 order;
   - §6.17 (b) (ii) first actual refusal, and (iii) target weakening, collateral bypass and the void rule;
   - (F1), (F2) with PR-1a, IL-8's survivor, and NC-W7-25 under B-H;
   - the §11 IL, NC and per-check rows (C-8, C-9, C-11);
   - §6.1, §6.4 (vi), the §6.18 (c) E guard and §12.2 (5): refusal and recovery, then a fresh trusted epoch;
   - R-s item (8);
   - the affected T45 and T47 rows.

   Also consider the author's open observation on IL-1, IL-2 and NC-W7-14 (§16.10).
6. **Records:** the S14 decision records (DR-S14-1 to DR-S14-5), including the T39 planning-amendment identification in DR-S14-2, and the M6-PX closeout receipt's consistency with the S13 ACCEPT.

## 4. Not to reopen without new evidence

These were resolved in S13:
- the backend (S12-BE-01);
- B-3 H1 on s13a;
- S12-W7-01;
- M6-PX r9 (S12-M6-01);
- T46 preservation;
- PR #46.

The ledger is [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]].

## 5. Out of scope

- PB-1, PB-2, PB-3 and C-PROV.
- Keycloak commissioning, live databases and real accounts.
- U05, U06 and U07.
- The formal U01 / DPT-GATE-012 G-IND.
- PR #46 and PR #8.

## 6. Owner decisions that the review does not make

PUB-S14; the planning merges of #45 (now) and #44 (after review and PB); formal T39, T46 and U03 acceptance; and any T39 planning amendment (DR-S14-2). See [[2026-12-21_IMP-APP-01_S14_Decision_Records]].
