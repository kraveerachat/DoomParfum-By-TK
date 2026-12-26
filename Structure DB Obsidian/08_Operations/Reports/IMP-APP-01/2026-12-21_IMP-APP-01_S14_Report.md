---
id: IMP-APP-01-S14-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, t42, w-r7, m6-px, s14, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S14 report: targeted remediation (B-2) and the S14 consolidated closeout

PUBLIC_SAFE. S14 has three workstreams:
- **A:** the M6-PX r9 planning closeout (#45);
- **B:** the B-2 remediation (#43);
- **C:** W-R7 r15 (#44).

Every S14 commit is `LOCAL_ONLY`. PUB-S13 expired, and nothing was pushed, opened, edited or merged.

**Status:**
- the S14 corrections are author claims, awaiting a successor review;
- U03 acceptance is **BLOCKED**;
- PRODUCTION_MUTATION_PERFORMED=NO.

## 1. Verification at the start of S14

- **Private review:** the S13 consolidated independent runtime verification and delta review is 41,431 bytes with SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11`, which matches. Its manifest has 196 entries with SHA-256 `449d5536081869518730401ff794289c72e497170628d4d9f959fe89ff8a8611`, also a match: 196 of 196 entries verify. The private original stays unedited.
- **Remote heads** (unauthenticated public read), all as expected:
  - `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`;
  - #43 `fad585680d246bfc56516bf2d0f40347397c900d`;
  - #44 `248f51749e3b950e440c749e7efca4b63e58e8ed`;
  - #45 `7a39324475c6717a132c7fbd9eed23486ee55b32`.
- **The local PUB-S13 records commits are preserved,** each as the direct child of its published head: IMP `1c11609`, W-R7 `32bb2c7` and M6 `6e38fb3`.
- **Branches:** work continued only on the three existing branches. No PR was created or edited.

## 2. Status by class (kept distinct)

| Class | Items |
|---|---|
| **Accepted by the S13 independent review** (non-author, continuing lead, fresh isolated scopes; DR-S14-3) | backend at `d3301de` (S12-BE-01 resolved); B-3 technical evidence on s13a; M6-PX r9 planning readiness; T46 preservation as review input; PR #46 prior ACCEPT. Ledger: [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]] |
| **Owner decisions (S14 instruction)** | DR-S14-1: B-3 accepted, image-bound to s13a / `d3301de`. DR-S14-2: OD-T42-S13 option (a), with the clarified envelope. DR-S14-3: provenance accepted, with no strict fresh-lead or formal G-IND claim. Records: [[2026-12-21_IMP-APP-01_S14_Decision_Records]] |
| **S14 corrections awaiting successor review** | S13-B2-01 and S13-B2-02 (`821ff41`); S12-W7-02 and S12-W7-03 residuals (W-R7 r15 `27e144b`) |
| **Remaining gates** | U03 BLOCKED; B-2 not formally accepted; W-R7 BLOCKED (PB-1..3); raw M6 CONTRACT-OPEN until the #45 merge, then the T11/T46 integration and condition 5; formal T46 and C-PUBLIC-H BLOCKED; U01/G-IND, C-REVAL, D-KC-C, D-TLS, C-PROV unchanged; U05–U07 not authorized |

**DR-S14-2, planning check:**
- **T42:** no amendment is needed.
- **T39:** if T39's "drive every negative test" is read as requiring each exact D_r ± 1 ms row in the running container, a narrow U03 planning amendment (a T39 stimulus clarification) would be needed. It is identified, not made.

## 3. Workstream A — M6-PX r9 planning closeout (#45)

- **Checkpoint:** `8a4aa0f74b13deb651512c4170a3d3cdfa34c860` on `6e38fb3` (branch `plan/p30-u03-m6-prefix-exception`).
- **Content:**
  - the sanitized S13 review record for M6-PX;
  - the final PR #45 description, with the Owner's merge checklist;
  - the closeout report and summary;
  - appends to the task note, Decision_Log, Change_Log, Agent_Run_Log, Project_Status and Backlog;
  - planning receipt `08_Operations/Receipts/2026-12-21_221500_DPT-PLAN-011_M6PX_Planning.md` (`planning_review_ready`; FINAL_REVIEW_SHA `c8203ede210292036285ac433e29e1ecb2dfc6db`, the r9 text).
- **No normative or fixture byte changed.** No path under `database/` or `service/`, and no existing receipt, differs from `main`.
- **Checks:**
  - validator 57 = the branch baseline 35 + 22 unresolved `.json` wiki links that already exist on `main` in the appended registers, with 0 diagnostics from added lines;
  - privacy and secret scan clean;
  - `git diff --check` clean.
- **Branch vs `main`:** 23 commits, 25 files, +2,574 / −0. The local tip is 2 commits ahead of the published head.

## 4. Workstream C — W-R7 r15 (#44)

- **Checkpoints:**
  - r15 `27e144bd3d4e78581adccabdf6feafe623c38156`: amendment blob `9e562e13…`, SHA-256 `3bfac055e1132abb362bb9179a9c81e2eac10783599b5f949840c2c8b4e1f0db`, 258,615 bytes;
  - records `87be1cc50563e1687d37551d15bd3bddd65f659a`;
  - both on `32bb2c7`.
- **What changed:** 49 single-occurrence edits, reconciled in place across clauses, with no new precedence layer. They resolve the S12-W7-02 and S12-W7-03 residuals:
  - each full-flow control's first actual refusal;
  - target weakening vs collateral bypass;
  - the void rule;
  - (F1)/(F2), with PR-1a and IL-8's survivor;
  - a fresh trusted epoch after F-0/F-1/F-2;
  - the scope of R-s (8).

  The copied blocks §4.1, §6.3 and §8.1 are byte-identical.
- **Traceability:** 49 IL rows, all bound; NC-W7-1..28 + 17b; per-check C-1..C-12; §12.1 = 62.
- **Checks:** validator 35 (baseline); privacy scan clean; diff-check clean. Planning only, with no implementation or experiment.
- **Branch vs `main`:** 25 commits, 20 files, +2,705 / −0. Report: `Reports/DPT-PLAN-011/2026-12-21_DPT-PLAN-011_WR7_r15_Report.md` (on #44).
- **W-R7 stays BLOCKED.** It needs a focused successor review, then PB-1..3 as separately authorized work.

## 5. Workstream B — B-2 (#43): S13-B2-01 and S13-B2-02

**Findings (S13 review):**
- **S13-B2-01 (HIGH):** the binding accumulation and receiver resolution produced no reference, and passed the caller gate, for four shapes: a chained multi-target assignment, a walrus receiver, a constant import-call receiver, and `getattr` on such a receiver.
- **S13-B2-02 (MEDIUM):** the `shutil_copystat_lookup_constant` gate passed when the `lookup` parameter was rebound before the pinned `getattr` lines.

**Root cause.** The S13 model collected bindings only from statement forms it enumerated, and resolved a receiver only when it was a plain name. Every other expression was silently treated as "not a process module" (fail-open). The shutil gate pinned line hashes without proving that `lookup` kept its parameter value.

**Correction (`821ff4181d0bb243342110834106f555e2abaa49`; test tree only):**
- **Recursive resolver.** One resolver gives the module value of any expression. Bindings come from every assignment form, resolved to a fixed point.
- **Fail closed.** A module value in any position that is not provably safe is reported as unresolved.
- **Stricter shutil gate.** It now requires the exact CPython `lookup` bodies, no rebinding of the parameter, and only the expected free-name bindings.
- **Pins.** Two `os.py` sites are appended (line 73; lines 627/637), giving 134 pins over 63 keys. The 131 earlier sites are unchanged.
- **Details:** DR-S14-4.
- **Changed files:**
  - `service/tests/b2_closure_probe.py` (SHA-256 `73f124708432073cb66127d75ee8aa115cd4f9744fb436cf975e92a30b874899`);
  - `service/tests/test_s13_b2_alias_binding.py` (`f1ca4807…42aa`);
  - new `service/tests/test_s14_b2_expression_binding.py` (`80015089…5876`; 27 tests in 6 classes).

**Results (author-run, disposable local Docker, `--network none`; no CI claimed):**

| Check | Result |
|---|---|
| RED: the final S14 module against the unmodified `d3301de` test tree (probe blob `69637664`), on s13a-test | 27 tests: **18 fail** (17 FAIL, 1 ERROR); with subtests, 42 failures and 1 error. Every reviewer shape fails in all 3 shape tests. 5 of 7 rebinding variants pass the S13 gate. The real `shutil` parameter rebind passes the S13 gate in both branches. The 9 passing tests are the benign and exact-body controls. An earlier draft RED (23 tests, 39 failures) is superseded and kept as evidence |
| GREEN: the `821ff41` test tree mounted on s13a-test (S14 module + S11–S13 scanner suites + S9 closure suite) | **106 OK** |
| GREEN baked into s14b-test (no mounts) | scanner suites `test_s1[1-4]_b2_*` **82 OK**; `test_b2_closure_s9` **24 OK** |
| Closure probe on both images (s13a with the probe mounted; s14b from the archived context) | `ok` on runtime and test. 671 closure modules; 246 loaded hits, 178 not loaded; 134 pins / 63 keys; 0 failures, 0 stale, 0 import or read failures. Runtime output = test output (`c47ec0b1…66a0`) |
| Benign and negative controls | benign chain and benign modules stay clean; safe uses are not escapes; a store-context attribute is not a read; the exact CPython bodies pass; a forbidden constant name still fails; the pinned lines are unchanged by the variants; removing the S14 `os.py` pins fails the closure; the real `shutil` rebind fails both the gate and the closure |
| Full regression (s13a-test with the `821ff41` `service/tests` mounted, byte-equal to `821ff41`) | **605 tests: OK, 0 failures, 4 skipped** (the same four explained skips as S10–S13), 2,127 s |
| T46 | every T46 module passes. The frozen full row is byte-equal to S12 and S13 (`b989bac7…a3a`) |
| Mutation (A1-core) | **not re-run.** Its targets are service code, and no service file changed. The S13 result (M0 passes, M1–M8 killed) still applies |
| T39 phases 1/2 and H1 | **not re-run.** No runtime, harness or H1 parameter changed. B-3 stays bound to s13a (§6) |
| Leftovers | dangling Docker volumes 153 before and after; the launcher reports 0 leftover containers, volumes and networks |

## 6. Images and the B-3 binding

- **s14a (attempt).** `docker build --network=none` from `821ff41` failed at the first RUN step. BuildKit includes the network mode in the RUN cache key, so the s13a cache did not apply, and `apt-get update` could not resolve the snapshot mirror. Nothing was fetched and no image was tagged.
- **s14b.** The same launcher without `--network=none` (the S13 flags). Every RUN step was **CACHED**, so no package was fetched and there was no dependency change.

| | s13a | s14b | Equal |
|---|---|---|---|
| runtime OCI index / image ID | `2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883` | `80ffcd1d4ed632b5c36bb5ef64b3e3a9ae055d02116a23976d678144092c1ecb` | no: attestation only |
| runtime platform manifest | `ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e` | same | **yes** |
| runtime config | `085e7101d5137804792727f2f4105d74f2f474cabcb2f80b11591db6ba5e0e6c` | same | **yes** |
| runtime layers (RootFS) | 11 diff ids | same | **yes** |
| test OCI index | `ba293d904eb0535dc0bd79402f09532ba774ac1945f4c90ed57a40d8db415050` | `b751bb872b2d646afae213c3ddeaa85510474c4624a581cf51ec040ec24cc85b` | no |
| test platform manifest | `8fe394aa384b3f58c53fc531daddec04a3be7b397ead98c3b58ed88ae9dc942a` | `2a261c20c47c8a00899e1136690902650263e3359a4d4ad9c45b4fc34033172c` | no: only layer 11 (`tests/`) differs |

**Parity (Git vs image, s14b):**
- runtime 16/16;
- test 103/103 (S13: 102; the new S14 module);
- no mismatch, and no extra file.

**Answer to "does the production runtime image stay byte-identical":**
- **Yes, for the platform image:** the manifest, config and every layer are identical.
- **No, for the local OCI index:** it differs only in BuildKit's provenance attestation.

**B-3 binding:**
- B-3 stays bound to the s13a runtime and test images and to `d3301de` (DR-S14-1). It is **not** carried to s14b (DR-S14-5).
- No S14 check needed a new runtime image.
- If the Owner wants B-3 to cover s14b, that is an Owner decision, not a transfer.

## 7. Preserved (not reopened)

- The backend at `d3301de`: S12-BE-01, independently resolved. S14 changed no backend file.
- T46: review input only (OD-T46-S11(a)); the frozen row is byte-equal. C-PUBLIC-H stays BLOCKED.
- H1 parameters, the A1-core mutation set and the 16 older `os.py` pins.
- Migrations 001–008 and every existing receipt are unchanged, with no dependency, lock or Dockerfile change.
- PR #46 (`cf186b4`, with local child `c20b5e7`) and PR #8 are not modified.

## 8. Git and Obsidian matrix

| Scope | Branch | Published head | S14 local commits | Branch vs `main` | Validator |
|---|---|---|---|---|---|
| IMP-APP-01 (#43) | `feat/p30-u03-disposable-principal` | `fad58568` | `1c11609` (PUB-S13 records), `821ff41` (B-2), the S14 records commit | 66 commits (2 merges), 183 files, +289,820 / −0 | 44 (baseline) |
| W-R7 (#44) | `plan/p30-u03-wr7-standalone` | `248f5174` | `32bb2c7` (PUB-S13 records), `27e144b` (r15), `87be1cc` (records) | 25 commits, 20 files, +2,705 | 35 (baseline) |
| M6-PX (#45) | `plan/p30-u03-m6-prefix-exception` | `7a393244` | `6e38fb3` (PUB-S13 records), `8a4aa0f` (closeout and receipt) | 23 commits, 25 files, +2,574 | 57 (= 35 + 22 pre-existing links) |

**IMP Obsidian:**
- **New:** this report and its summary; [[2026-12-21_IMP-APP-01_S13_Independent_Review_Record]] (sanitized, with the ledger); [[2026-12-21_IMP-APP-01_S14_Decision_Records]]; [[2026-12-21_IMP-APP-01_S14_Successor_Review_Handoff]]; [[2026-12-21_S14_Publication_Authorization_Packet]].
- **Appended:** the task note, Project_Status, Backlog, Change_Log and Agent_Run_Log.

## 9. PUB-S14 and PR #45 readiness

- **Packet:** [[2026-12-21_S14_Publication_Authorization_Packet]]. It covers three fast-forward scopes, with no new PR and nothing for #46 or #8.
- **#45 readiness is independent of #43 and #44.** #45 changes no `database/` or `service/` path, and no other branch's file; its merge needs no #43 or #44 commit.
- **The S13 review found r9 ready** for the Owner's ordinary planning review and merge at its published head `7a39324`.
- **Technical blockers to the #45 merge:** none.
- **Owner choices:**
  - (i) authorize PUB-S14 scope 3, then merge at `8a4aa0f`, which carries the receipt and closeout records (a records-only delta over the reviewed head);
  - or (ii) merge at `7a39324`, and land the receipt in a later records change.
- **Either way:** marking Ready for Review and merging are Human-Owner actions.
- **After the merge:** the exception becomes effective, but raw M6 stays CONTRACT-OPEN until the test-only T11/T46 integration and condition 5 pass in the same run on #43.

## 10. Blockers and next Owner actions

**Blockers to U03 acceptance:**
1. A successor review of the S14 changes ([[2026-12-21_IMP-APP-01_S14_Successor_Review_Handoff]]): B-2 at `821ff41`; W-R7 r15. Then B-2's formal acceptance (the conditional AnyIO exclusion).
2. **M6-PX:** the Owner's merge of #45, then the T11/T46 integration and condition 5 on #43.
3. **W-R7:** review of r15 and the Owner's planning merge, then the PB-1/2/3 operational qualification and C-PROV (separately authorized), then T45 and the amended T47.
4. **T39 formal acceptance,** including the T39 reading under DR-S14-2 (a possible stimulus clarification).
5. Formal T46 and C-PUBLIC-H.
6. U01/G-IND, C-REVAL, D-KC-C and D-TLS as applicable; then an independent acceptance review and the Owner's Human Merge of #43.

**Next Owner actions:**
1. Decide PUB-S14: (a) all three scopes; (b) a subset, e.g. scope 3 only for #45; (c) none.
2. Merge #45 (choice (i) or (ii) in §9).
3. Commission, or not, a fresh non-author successor review limited to the S14 changes. The author takes no part.
4. Optionally, decide whether B-3 should cover the s14b index, and how to read T39 for the D_r rows.

## Evidence (private, by SHA-256; fresh in S14)

Private S14 manifest `SHA256SUMS`: 143 entries, SHA-256 `69f66ad3973b8cfe737191b4f7977a9575cdc2038c11af510bca0efa2b78cbcd`.

| Evidence | SHA-256 |
|---|---|
| Full regression log (605 OK) | `f3b4664f8dbd49144c4b6fd44705bc1bc142384c009281dfbbd765fa42330834` |
| RED final (27 tests on the `d3301de` tree) | `5f9df1cf2acb36a3a4e5eb8809822b2098fb10084b257e6dc48ad9dcace955d9` |
| RED draft (superseded) | `ac89f7a5dc0cc7c8ca333924d31cdefff5ede78e0abee3f7683388dc4f27e804` |
| GREEN mounted (106 OK) | `ece3ba5a7fd16e5079027fdd40ff9595e245e02ab1142f596aa88b25aeaa7f75` |
| Closure (runtime = test, both image pairs) | `c47ec0b106544baa3f2c3f4f5de19f3fb9351340185208cdc974f948b1cf66a0` |
| s14b baked scanner suites (82) / S9 closure (24) | `d542e4935186e378ce630852bf9302a3e4eee05afe6348a2246ee6d75bdd1440` / `c3056357bd904ed5ad774126c19d2c018fcd9c56ab61ff852d2f485fc1d3a645` |
| s14b parity | `b17d83d265fbe8363363cc03a9c94ec034e1bcaf050220b19b0616e062d6685f` |
| s14b identities (runtime / test) | `f1d1cec92ee602c4c32f8eb10853a046c92b66e8306613daf0bb288bffd09ce6` / `4b729f964de17b84b2ceb17694bbcb7397c7cdea75728a538b10b9c43da5ecf0` |
| T46 frozen full row (byte-equal to S12, S13) | `b989bac73bb1771dc0e5b434a39c82a45265e3c878a6e165e28ab9820c59ea3a` |
