---
id: IMP-APP-01-S13-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, t39, t46, w-r7, m6-px, report, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S13 report: root-cause remediation and acceptance closure

PUBLIC_SAFE. Every result here is **author-run**, executed fresh in S13 unless it is marked as preserved; nothing is promoted on author results alone. Private evidence is cited by SHA-256 only. **PRODUCTION_MUTATION_PERFORMED = NO.**

## A. Backend (Workstream A, S12-BE-01)

- **Authority:** Owner instruction "DoomParfum By TK — S13 Root-Cause Remediation and Acceptance Closure". Classification A: continuation on `feat/p30-u03-disposable-principal` and Draft PR #43. No new task and no new PR.
- **Review addressed:** the S12 consolidated independent runtime verification and delta review (held privately; 49,895 bytes, SHA-256 `8d58ec55…c55c7`, re-verified; reviewer evidence 185 of 185 files rehashed with 0 mismatches). Sanitized record and ledger: [[2026-12-21_IMP-APP-01_S12_Independent_Review_Record]].
- **Starting state (verified):**
  - `main` `fdd6c415f5a52ba5243674ea0aed6641c6c948a0`;
  - #43 `4adbfa48`, #44 `b7aa2a99`, #45 `69a610ee`;
  - #46 `cf186b4c`: OPEN Draft and **not merged**;
  - local PUB-S12 records `0245209`, `9001c1b` and `23f05dc`, preserved.
- **Root cause.** Cleanup decisions were taken from call-site arguments instead of from the connection lifecycle that owns them.
  - A first owner cancellation during acquisition starts the shielded connect drain. A second cancellation reached `open()`, which quarantined the slot **without** the connect task.
  - The drain's later quarantine, which did carry the task, returned early because the slot was already quarantined. So the reaper never adopted the late connection: closed False, 0 close calls, slot held.
  - The same class: `discard()` could be interrupted by an unshielded caller, leaving a reserved slot with no reaper.
- **Correction (`5224bf0`):**
  - `_quarantine(life)` is idempotent and takes no extra information.
  - `_reap` derives a late connection from the owner, `life.connect_task`.
  - A quarantined slot whose reaper ended without proof is re-armed when it is quarantined again.
  - `discard()` and the connection drain run as broker-owned cleanup tasks that no caller cancellation can interrupt.
  - **Unchanged:** quota, proof-only release, no close under live work, absolute deadlines and the fail-closed limit.
- **Tests (`test_s13_broker_repeated_cancellation`):**
  - the reviewer's sequence;
  - a 24-case matrix of cancellation count, spacing, release and outcome;
  - concurrent limit 2;
  - interrupted disposal, through `bootstrap_verify` and directly;
  - two preserved controls.

  Results:
  - **RED** at `8e01a0c`: 7 tests, 14 failing subtests; the preserved controls pass.
  - **GREEN**: 54 lifecycle tests OK, and the new module was stable over 5 repetitions (7 OK each).
  - **Full regression:** all 7 pass.
- **Preserved:**
  - S10-BE-02 terminal retention: the session and OIDC files are unchanged;
  - the S11-BE-01 corrections;
  - the S11-BE-02 T39 cases and predicates;
  - A1-core, IDX-1 and E-SUB-1.

## B. B-2 (Workstream B, S12-B2-01)

- **Root cause.** `ast_process_refs` kept one module-wide last binding per name. A name bound to a process module in one place and rebound elsewhere (a main-guard re-import, a second function, a sibling from-import) hid the earlier process-API uses from the closure and from the `no_process_api_callers` gate.
- **Correction (`eeaad1e`):** a conservative set-union binding model.
  - Each name maps to the set of every process binding it receives: imports, from-imports, star imports, plain and walrus assignment, `getattr` with a constant, and `__import__` / `import_module`. The sets are propagated to a fixed point.
  - A use is reported if **any** binding makes it a process API.
  - `getattr(<process module>, <non-constant>)` is reported and fails closed.
- **New loaded site.** The stronger model finds exactly one loaded unresolved site: stdlib `shutil.copystat.lookup`, `getattr(os, name, _nop)` at lines 431 and 436. It is pinned exactly and accepted only through the new AST gate `shutil_copystat_lookup_constant` (DR-S13-3). No blanket allowance.
- **Tests:** `test_s13_b2_alias_binding` covers the reviewer counterexample, the collision class, assignment and dynamic rebinding, negative controls, the shutil gate, and whole-probe controls in the image: removing the pin makes the site unclassified, and enlarging the process API set fails the gate.

  Results:
  - **RED** at s12d: 18 tests, 15 failures;
  - **GREEN:** 53 OK (unit), and 79 OK together with the S11/S12 scanner suites and the S9 closure suite and its controls;
  - **Full regression:** all pass.
- **Closure delta, s12d → s13a:**
  - exactly 2 new loaded hits (shutil 431 and 436); the not-loaded hits are unchanged;
  - the 16 `os.py` pins are each still observed exactly once, with no stale pin;
  - pinned sites 129 → 131.
- **Images s13a:**
  - built from `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`, service tree `4c3bc6bdf90c973b6ceed7a51da5ac493a03e6ad`, via `git -c core.autocrlf=false archive`: 110 files, 0 with CR;
  - base `python:3.14.11-slim-trixie@sha256:f184ac05…` (unchanged);
  - no dependency, lock or Dockerfile change.

| Image | OCI index | Platform manifest | Config |
|---|---|---|---|
| runtime `dpt-u03-svc:s13a-runtime` | `sha256:2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883` | `sha256:ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e` | `sha256:085e7101d5137804792727f2f4105d74f2f474cabcb2f80b11591db6ba5e0e6c` |
| test `dpt-u03-svc:s13a-test` | `sha256:ba293d904eb0535dc0bd79402f09532ba774ac1945f4c90ed57a40d8db415050` | `sha256:8fe394aa384b3f58c53fc531daddec04a3be7b397ead98c3b58ed88ae9dc942a` | `sha256:f237d4578ab5efa50c76c1a98270b1b3b1129dc3259b0a298b476e53a7854128` |

The runtime platform manifest differs from s12d (`64c7a2ae…`), because `broker.py` changed.

| Check (fresh, s13a) | Result |
|---|---|
| Parity, Git vs image | runtime 16/16, test 102/102 (S12: 100, plus the 2 new test modules); 0 mismatches, 0 extra |
| E-SUB-1, B-2 closure, non-FIPS, packages (runtime and test) | PASS. Closure: 131 pins, 0 stale, 0 failures, every gate true including the new shutil gate |
| T29 containment; static startup and lock; A1-core conformance; S11 in-image static; **S13 in-image scanner** (new) | PASS |
| Aggregate | **13 of 13 PASS** (the 12 S12 checks plus `s13_inimage_scanner`) |
| Mutation (A1-core) | M0 passes; M1–M8 killed (8/8); output byte-equal to S11 and S12 |
| T39 phase 1 | **PASS**: 34 cases, 25 asserted, 0 failures, 0 uncovered; provenance bound |
| T39 phase 2 | **PASS**: 37 cases, 31 classes, 3 in-flight broker cases; 0 step, predicate, per-case or driver failures; the lock-wait predicates of `db_t10_lock_timeout` and `db_t37_bootstrap_frozen_db` hold; 605 secrets checked, 0 hits; no leftover containers or volumes |
| Full regression | **578 tests in 1,622.4 s: OK, 574 passed, 0 failures, 0 errors, 4 skipped.** S12 had 546; the 32 new tests are the two S13 modules |
| Dangling volumes around T39 and the full regression | 153 before and 153 after (`d3301de` teardown) |

The **skips** are the same four as in S10 to S12, with the same explanations: the S3 T46 candidate; raw M6 at intermediate prefixes (CONTRACT-OPEN, not a pass); T39 provenance listing (asserted on the host); and installed set equals lock (measured by T29).

**Process exclusion (conditional AnyIO 4.16.0).**
- What holds now, author-run: the corrected closure has no unclassified process reference and no banned caller on either image, and E-SUB-1 sees its exact four events.
- What remains: B-2 stays **not formally accepted** until a successor independent review verifies S12-B2-01's correction.

## C. B-3 decision and binding

- The Owner's acceptance of the S12 H1 evidence is bound to s12d / `8e01a0c` (DR-S13-1).
- The H1 code (`backchannel.py`) is unchanged and does not depend on the broker. The runtime image changed, so H1 was **rerun** on s13a inside the full regression:
  - D = 4,000 ms, coroutine slack 100 ms, thread bound 250 ms;
  - 40 cases, 20 kinds, two sequences;
  - deadline returns: coroutine at most D+5 ms, thread at most D+5.13 ms;
  - stalled thread exits: D+4.9 to 6.3 ms;
  - both workers busy fails fast in 0 ms;
  - a slot held after cancel is released at D+22 / D+23 ms;
  - with the slot held until exit, it is freed 201 / 202 ms after the result;
  - D−1 ns accepted, D and D+1 ms rejected;
  - thread-start failure restores both slots;
  - file descriptors do not grow.

  Every bound is met (author).
- **Status:** B-3 is accepted at s12d. For s13a, successor independent verification is pending.

## D. W-R7 readiness (Workstream C)

- r14 `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` (records `248f51749e3b950e440c749e7efca4b63e58e8ed`) corrects S12-W7-01 to 03 in place. Report: `2026-12-21_DPT-PLAN-011_WR7_r14_Report` (on its own branch).
- Disposable `wr7-exp7`: 6 of 6.
- **Design readiness:** ready for an exact-SHA independent re-review.
- **Operational qualification:** PB-1, PB-2 and PB-3 are **unsatisfied** and C-PROV is not authorized. W-R7 stays **BLOCKED**, and T45 and the amended T47 stay AMENDMENT-DEPENDENT.

## E. M6-PX readiness (Workstream D)

- r9 `c8203ede210292036285ac433e29e1ecb2dfc6db` (records `7a39324475c6717a132c7fbd9eed23486ee55b32`) corrects S12-M6-01. Report: `2026-12-21_DPT-PLAN-011_M6PX_r9_Report` (on its own branch).
- **Results:**
  - grammar 73 of 73;
  - RED on r8: 10 of 15 wrong;
  - measurement `PASS (M6-PX)`, equal to r8 apart from `system_identifier`;
  - 26 of 26 controls, byte-equal to S12.
- Migrations 001–008 and the receipts are unchanged; 009 has no new semantics.
- Raw M6 stays **CONTRACT-OPEN** until an independent review of r9 and the Owner's planning merge.

## F. Preserved independent resolutions (not reopened)

- S11-BE-01 (original) and S11-BE-02 (technical);
- S11-B2-01 (original) and the 16 `os.py` pins;
- S11-W7-04 and S11-M6-02;
- S10-BE-02;
- T46 preservation under OD-T46-S11(a). The frozen candidate is unchanged. Every T46 module passes in the s13a full regression, and `t46_s11_frozen_full_row.json` is byte-equal to S12 and to the reviewer's run (`b989bac7…`).
- PR #46: the prior ACCEPT is preserved.

**Why the earlier evidence still applies where S13 did not re-execute:**
- the W-R7 copied blocks and the M6 runners are byte-identical;
- the T46 oracle, the candidate and the migrations are unchanged;
- no dependency changed.

## G. Volume cleanup

- **The reviewer's captured volume:** inspected (anonymous, unattached, a PostgreSQL 16 data directory), matched to the reviewer's mount record, and removed by exact identity (DR-S13-2; receipt `0e5580e4…0504`).
- **The M6 runs:** they left 27 anonymous volumes, which were removed by exact identity (receipt `6f8571c3…459a`), so the count is back to 153.
- **The T39 and full-regression runs:** no residue.
- **Not done:** no global prune. 153 older dangling volumes remain, an Owner housekeeping choice.

## H. Obsidian and Git matrix

| Scope | Branch | Published head | Local commits (S13) | Records | Validator |
|---|---|---|---|---|---|
| IMP-APP-01 | `feat/p30-u03-disposable-principal` | `4adbfa48` (#43) | `0245209` (PUB-S12 records), `5224bf0`, `eeaad1e`, `d3301de` | the S13 records commit after `d3301de` | 44 (baseline) |
| W-R7 | `plan/p30-u03-wr7-standalone` | `b7aa2a99` (#44) | `9001c1b`, `2adcda7` (r14) | `ddbb7b9`, `248f517` | 35 (baseline) |
| M6-PX | `plan/p30-u03-m6-prefix-exception` | `69a610ee` (#45) | `23f05dc`, `c8203ed` (r9) | `7a39324` | 35 (baseline) |
| PR #46 | `docs/dpt-plan-011-pr42-post-merge-records` | `cf186b4c` (#46) | none; `c20b5e7` stays local (DR-S13-4) | — | not modified |

Obsidian updates:
- **New:** this report and summary, the S12 review record, the S13 decision records, the successor-review handoff and the PUB-S13 packet.
- **Appended:** the task note, Project_Status, Backlog, Agent_Run_Log and Change_Log.

## I. Blockers and optional items

**Blockers to U03:**
1. An independent exact-SHA successor review of S13: [[2026-12-21_IMP-APP-01_S13_Successor_Review_Handoff]].
2. B-2 formal acceptance; B-3 carried to s13a.
3. OD-T42-S13.
4. W-R7: review of r14, the Owner's planning merge, then the PB-1/2/3 operational qualification and C-PROV, then T45 and the amended T47.
5. M6-PX: review of r9 and the Owner's planning merge, then the effective T11 rule with condition 5.
6. Formal T46 and C-PUBLIC-H.
7. The Owner's formal approvals and Human Merge.

**Optional:**
- the PR #46 records-only merge;
- the 153 older dangling volumes;
- schema-qualifying the M5 diagnostic names.

## J. PUB-S13

- [[2026-12-21_S13_Publication_Authorization_Packet]]: three fast-forward scopes; no new PR; PR #46 and `c20b5e7` excluded.
- Remote heads were re-verified with an unauthenticated public read: #43 `4adbfa48`, #44 `b7aa2a99`, #45 `69a610ee`, #46 `cf186b4c` (all OPEN Draft, none merged), and `main` `fdd6c415`.
- `LOCAL_ONLY` / `NOT_PUSHED` / `AGENT_CREDENTIAL_REQUIRED`. The cached account was not used.

## K. Handoff

Branch heads:
- **IMP:** the S13 records commit on `d3301de`;
- **W-R7:** `248f517`;
- **M6-PX:** `7a39324`.

Images: s13a, above.

Private evidence:
- S13 manifest: 253 entries, SHA-256 `1eb5ac8d35b4e5c6189105202e7056683a36692d6dc99c50b2e7677aa9c8b8f6`;
- review evidence: 185 entries, `a77011bb…829d`.

Next: the Owner's decisions on PUB-S13, OD-T42-S13 and B-3 for s13a, then the commissioning of a fresh successor reviewer.

## L. Shortest path to U03

1. **PUB-S13 (a).**
2. **Successor review** of S13 (IMP, W-R7 r14, M6-PX r9) by a fresh non-author reviewer.
3. **Owner decisions:** OD-T42-S13; B-3 at s13a; the B-2 acceptance.
4. **M6-PX:** the Owner's planning merge, then the test-only T11 / T46 effective rule on #43, with a rerun.
5. **W-R7:** the Owner's planning merge, the PB-1/2/3 operational qualification and C-PROV (separately authorized), then T45 and the amended T47 on #43.
6. **Final:** formal T46 and C-PUBLIC-H; then an independent acceptance review; then the Owner's Human Merge of #43.

## Evidence (private, by SHA-256; fresh in S13)

| Evidence | SHA-256 |
|---|---|
| s13a full regression log | `5d9cbb43cddf08082b397f09da06f3c3e9c96bf47aeef3ac0bdb746be7e8e9b9` |
| s13a H1 measurements | `c79423b1490ef8138a77619b1308c817bf55a72a8088bcb561b88b147db34f44` |
| s13a checks aggregate (13/13) | `7ad94aa734b015c6056772cdb33c75bedbc69afe5de8b16477070e7d4b6598c4` |
| s13a parity | `a414f2916d9c28cd85b4d850c836ec13896e1ce632a3aa6b9da07dd9354c33d5` |
| s13a identities (runtime / test) | `de2b7cd5ac9c2838bec31e7668c1ca46758082dfd00ed43bf08122da4212ea45` / `a79ca666dc463f141539b8dcf6d8dbb4b6cf6847f0e7f0bfa25c50e59fd84f1b` |
| T39 phase 1 (result / stdout) | `38d1e4c0df1ef42adaedd6b227a3e2ad771f56d9b4fc82d86482de8b6ea444fa` / `600fa84e8412299b4c0eb17a50c4ec4fcd13479f984bc7ee53d87805199aca35` |
| T39 phase 2 (result / stdout) | `23b74a2675ccf3c358f2bb0e3ebc0be57d894b50a80689f6e23776bf006126bf` / `5a58770162baf6400bfdcb7475fb028d757d46768f507b03801ae6747211a03b` |
| Mutation output (byte-equal to S11, S12) | `cdcac47608c9a99895a1d3c6edff14538b4ffb00bb024d1a58f3f49b90f2f341` |
| RED / GREEN S12-BE-01 (run logs) | `c897687d…e0` / `48511b67…a0`; stability repetition 5 `698d2f11…20` |
| RED / GREEN S12-B2-01 (unit) / GREEN full scanner set | `21c7e6ec…7c` / `87d6c2a8…5c` / `cffca2e8…8e` |
| B-2 closure delta (runtime = test) | `c8e6e6920ab64c3e6e63be20fc1a56bd2c442a2b36bf4f725554cbc63b44f9f5` |
| T46 frozen full row (byte-equal to S12) | `b989bac73bb1771dc0e5b434a39c82a45265e3c878a6e165e28ab9820c59ea3a` |
| Cleanup receipts (review volume / M6 runs) | `0e5580e4f878e44631cd54c1d3e419112d0a70ee6cc20e8b2156f2a8d1350504` / `6f8571c3a14d48480f4b2f217df94188338867786e92c5622766df609c2c459a` |
