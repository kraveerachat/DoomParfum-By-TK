---
id: IMP-APP-01-S13-DECISION-RECORDS
project: DoomParfum By TK
type: decision_record
status: recorded
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-3, t42, decisions, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S13 decision records

PUBLIC_SAFE.
- **Owner decisions** are recorded as the Owner gave them.
- **Engineering decisions** are the author's, inside the approved scope, and stay subject to independent review.
- **Pending decisions** list their options and a recommendation.

Nothing here promotes a formal gate beyond what the Owner stated.

## DR-S13-1 — B-3: Owner acceptance of the S12 H1 evidence, and how S13 affects its binding (Owner decision, recorded)

- **Decision (Owner, S13 instruction §3):** the Owner accepts the S12 B-3 H1 evidence **at its exact reviewed implementation and image bindings**:
  - code `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96`;
  - images s12d: runtime index `sha256:1a5bb5842d4af9a360758abd26bff33acc4d76598631f16ed026eac7c75b9daf`, platform manifest `sha256:64c7a2aee1d72a15655f800571bbdfd7399a9f0d4c3fad790b7075faa3f5c13d`; test index `sha256:6086841dbdd725f03b0a4e40392f77c6f72ede852e554afa3218968904a21701`;
  - the independent exact-image H1 run: 40 cases, every bound met.
- **Effect of S13 on the binding:**
  - The H1 implementation (`service/principal/backchannel.py`) and its tests are unchanged, and `backchannel.py` does not import the broker.
  - S13 does change runtime code (`service/principal/broker.py`, `5224bf0`). So the successor runtime image s13a (index `sha256:2c76c855…4105883`, platform manifest `sha256:ed5779fc…0027e`) is **not** the accepted image binding.
- **Consequence:**
  - **B-3 stays accepted for s12d / `8e01a0c` only.**
  - For s13a the author reran H1 inside the S13 full regression (S13 report). That rerun is author evidence. Carrying B-3 to s13a needs **successor independent verification** of the s13a H1 run, or an Owner decision that names the s13a binding.
  - No dependency, pin or H1 parameter changed: CPython 3.14.11, Authlib 1.9.12, conditional AnyIO 4.16.0, the PostgreSQL digest and Keycloak ≥ 26.8.3 are preserved.

## DR-S13-2 — Removal of the captured review volume (engineering, inside the cleanup scope of S13 instruction §8)

- **Object:** one anonymous Docker volume. The S12 reviewer captured it as the T39 phase 2 database volume of the review run, and could not remove it while Docker Desktop was stopped.
- **Steps:**
  1. With Docker Desktop running, the volume was inspected: anonymous (its only label marks it as anonymous), attached to no container, and holding a PostgreSQL 16 data directory (a read-only inspection with `--network none`).
  2. Its identity was matched to the reviewer's captured mount record, which is in the verified 185-file review manifest.
  3. It was removed by exact identity, and a follow-up inspect confirmed that it no longer exists.
- **Not removed:** no global prune, and no other volume. 153 other dangling volumes from earlier sessions remain. Removing them is an Owner housekeeping choice and was not done.
- **Receipt:** private, SHA-256 `0e5580e4f878e44631cd54c1d3e419112d0a70ee6cc20e8b2156f2a8d1350504`.
- **Prevention:**
  - `d3301de` makes both T39 drivers remove their containers with `docker rm -fv`, so their anonymous volumes go with them.
  - The S13 M6-PX runs left 27 anonymous volumes. After verification they were removed by exact identity, and the pre-run count was restored (receipt in the private S13 cleanup folder).

## DR-S13-3 — B-2: exact pin and AST gate for `shutil.copystat.lookup` (engineering)

- **Context:** the corrected scanner (`eeaad1e`) reports `getattr(<process module>, <non-constant>)` and fails closed. It found exactly one loaded site of that kind: stdlib `shutil.py`, in `copystat`'s nested `lookup` function, `getattr(os, name, _nop)` at lines 431 and 436.
- **Decision:** pin exactly those two lines by line and text hash, and accept them only if a new AST gate (`shutil_copystat_lookup_constant`) proves all of the following against the loaded `shutil.py`:
  - every call of `lookup` passes one constant string that is not a process API;
  - `lookup` does not escape;
  - the unresolved lines are exactly 431 and 436.

  Otherwise the gate fails and the closure fails.
- **Not done:** no blanket allowance for `getattr`, and no change to the 16 `os.py` pins or to any other site.
- **Controls (test image):** removing the pin makes the site unclassified; adding `chmod` to the process API set makes the gate fail.

## DR-S13-4 — PR #46 local records `c20b5e7` (reconciliation inside an existing scope)

- **State:** #46 is OPEN Draft at `cf186b4c2ab364900f311b4a32ddfebff3efbfa1` and **not merged**. Its branch has one local, unpublished records child, `c20b5e72d3ab5e57f1e1e2da1648dc6a22434562`. It records the PUB-S11 publication event of #46 (task note, Agent_Run_Log, Change_Log; +25 lines).
- **Finding:** that event is already durably recorded on the IMP-APP-01 branch (`b3ba687`), which is published in #43 at `4adbfa4`. `c20b5e7` adds no fact that the IMP-APP-01 records lack.
- **Decision (engineering, no repository write to #46):**
  - `c20b5e7` stays local and unchanged;
  - no new records-only PR or workstream is opened;
  - it is not part of PUB-S13.

  The S12 review's recommendation stands: the Owner may merge #46 at `cf186b4` as it is. If the Owner wants `c20b5e7` on `main` instead, a fast-forward of the #46 branch would need its own bounded authorization.

## DR-S13-5 — T39 harness teardown (engineering, S12 review housekeeping)

`d3301de` changes only the teardown of `t39_driver.py` and `t39_stack.py`, to `docker rm -fv`. No service code and no test assertion changes.

## OD-T42-S13 — T42 refresh-timing boundary (Owner decision PENDING)

- **Question:** for T39 and T42, is the combination below sufficient?
  - the deterministic 9-case manual-clock fixture: 3 waiter states × 3 offsets, before, at and after the exact refresh result;
  - the running-stack demonstration `bc_refresh_waiters`: one fetch, two waiters refused with the fixed 401 envelope, no cookie or reference, and sign-in recovered.
- **Options:**
  - **(a)** accept that combination as the T39/T42 evidence for the exact timing rows marked NOT_DRIVEN in `t39_crosswalk.py`;
  - **(b)** commission exact running-stack timing tests for those rows, as new test work inside IMP-APP-01.
- **Recommendation:** (a), with the bounded clarification the S12 reviewer proposed. The exact offsets are deterministic only under the manual clock, and the stack case shows the single-flight and envelope behaviour.
- **Until the Owner decides,** formal T39 acceptance stays pending.
