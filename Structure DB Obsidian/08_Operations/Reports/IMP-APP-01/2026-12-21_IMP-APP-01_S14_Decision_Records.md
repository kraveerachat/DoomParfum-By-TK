---
id: IMP-APP-01-S14-DECISION-RECORDS
project: DoomParfum By TK
type: decision_record
status: recorded
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-21
tags: [doomparfum, imp-app-01, p30-u03, b-2, b-3, t42, t39, decisions, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S14 decision records

PUBLIC_SAFE.
- **Owner decisions** are recorded as the Owner gave them in the S14 instruction.
- **Engineering decisions** are the author's, inside the approved scope, and stay subject to independent review.

Nothing here promotes a formal gate beyond what the Owner stated.

## DR-S14-1 — B-3: Owner acceptance at the s13a binding (Owner decision, recorded)

- **Decision (Owner, S14 instruction):** "I accept the independently verified B-3 result for the exact s13a runtime and test images and implementation commit `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`. This acceptance is image-bound and must not automatically transfer to changed runtime images."
- **Binding:**
  - code `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d`;
  - runtime `dpt-u03-svc:s13a-runtime`: index `sha256:2c76c855575b3a37df20fe8f12612ecbe475fd9094c00a8eb2f7955cf4105883`, platform manifest `sha256:ed5779fc5801f1703caf75675aff30ed6e3732878df4177808463446bcf0027e`;
  - test `dpt-u03-svc:s13a-test`: index `sha256:ba293d904eb0535dc0bd79402f09532ba774ac1945f4c90ed57a40d8db415050`, platform manifest `sha256:8fe394aa384b3f58c53fc531daddec04a3be7b397ead98c3b58ed88ae9dc942a`;
  - the independent H1 evidence: 40 records, every bound met; `h1_measurements.json` SHA-256 `093f90d70fb5a8bfb18efa6d8b8ebd01bc5de41d216368d977fcea5f309fa04a`.
- **Earlier decision preserved:** DR-S13-1 (B-3 at s12d / `8e01a0c`) stays as recorded.
- **Effect of S14:** S14 changes only `service/tests/` (`821ff41`). No runtime file changes, and the runtime file set is byte-equal to s13a's (16 of 16). A rebuild from `821ff41` (tag s14b) reproduces the s13a runtime **platform image** byte for byte: the same platform manifest `ed5779fc…0027e`, config `085e7101…6e0c` and layers. Its OCI index, and so its local image ID (`sha256:80ffcd1d…1ecb`), differ only because BuildKit's build-provenance attestation records different build metadata (S14 report §6). The acceptance does **not** transfer to any other image. Any changed runtime image needs its own verification and decision.

## DR-S14-2 — OD-T42-S13: Owner approval of option (a), with the clarified envelope (Owner decision, recorded)

- **Decision (Owner, S14 instruction):** "I approve OD-T42-S13 option (a)": the 9 manual-clock cases plus the running-stack refresh-waiter case.
- **The evidence accepted:**
  - **Manual clock.** `test_s12_t42_refresh_waiters.py` covers 3 waiter states (present, cancelled, already past its own deadline) × 3 offsets (D_r − 1 ms, exactly D_r, D_r + 1 ms). It uses an injected clock and fetch on the production `ProviderCache` path (`key_for`, `_await`, `_start_refresh`, the apply step).
    - At D_r − 1 ms, the snapshot is applied and usable.
    - At D_r and D_r + 1 ms, no snapshot is applied, and the transient and discarded-late counters increment.
    - Each state makes exactly one cache-owned fetch.
  - **Running stack.** T39 phase 2 case `bc_refresh_waiters` makes one fetch. Its two waiters get the fixed 401 envelope, and sign-in and session end then recover (200, 200). The running-stack timing rows stay marked NOT_DRIVEN in `t39_crosswalk.py`, because exact millisecond offsets cannot be forced on a running stack.
- **Clarified envelope wording** (it replaces the phrase "no cookie or reference" of the S13 decision record OD-T42-S13, which stays unedited as history). Each refused waiter receives:
  - status 401 with the fixed `post30.error.v1` `authentication_required` envelope;
  - a **valid `request_ref` present**, because the envelope requires it;
  - **no `Set-Cookie`**, and no session or transaction secret.
- **Planning-amendment check (identified, not made).**
  - U03-T42 (U03 r7 §9) names the stimulus, a cache-owned refresh posted at D_r − 1 ms, at D_r and after D_r, for each waiter state, and the expected disposition. It does not prescribe a running-stack harness. The manual-clock fixture with a fault-injecting fetch meets that text, so **no T42 amendment is needed**.
  - U03-T39's stimulus reads "drive every negative test" in the running container. Under (a), the exact D_r ± 1 ms rows are driven by the manual-clock fixture, and in the running container only by the representative `bc_refresh_waiters` case. If the Owner or the reviewer reads T39 as requiring each exact timing row in the running container, accepting (a) departs from the accepted text. In that reading, a narrow **U03 planning amendment (a T39 stimulus clarification)** would be needed. The author identifies it here and changes no contract.
- **Effect:** the T39/T42 evidence for those rows is settled by the Owner's decision. Formal T39 acceptance still needs the rest of its conditions and an Owner acceptance; it is not promoted here.

## DR-S14-3 — Reviewer provenance (Owner decision, recorded)

- **Decision (Owner, S14 instruction):** "I accept the disclosed continuing non-author lead reviewer provenance, subject to the governing independent-review requirements and the verified fresh isolated reviewer scopes. Do not claim strict fresh-lead eligibility or formal G-IND."
- **Recorded as:** the S13 review counts as a non-author review with a continuing lead and fresh isolated scopes. No strict fresh-lead eligibility and no formal U01 / DPT-GATE-012 G-IND is claimed in any S14 record.

## DR-S14-4 — B-2: the S14 binding model and pins (engineering)

- **Model (`821ff41`, `service/tests/b2_closure_probe.py`):**
  - A recursive resolver gives the module value of an expression. It handles names (with star imports), walrus, conditional and boolean expressions, import calls with a constant name (`__import__` resolved to the top package, `importlib.import_module`, `sys.modules[...]` and `.get(...)`), attributes that name an API or a process module, and `getattr` with a constant name or a module default.
  - Bindings come from:
    - every target of an assignment, chained targets included. Each target is tracked only if every target is tracked;
    - tuple targets, paired by position;
    - unpaired destructuring, where every name receives every element;
    - annotated and walrus assignments;
    - `for` targets and comprehensions over a literal container;
    - argument defaults.

    They are resolved to a fixed point.
  - Any module value in a position that is not provably safe is reported as **unresolved** and fails closed. Safe positions: an attribute receiver, a call target, the first argument of a fixed set of inspection builtins, a comparison, a test, an expression statement, a subscript, a `del`.
  - Store-context attributes (`self.posix = …`) are not reads, and are skipped.
- **Shutil gate:** in addition to the S13 checks, the gate now requires three things:
  - the two `lookup` bodies are exactly the CPython bodies (AST comparison);
  - the `lookup` parameter is never rebound in the body, the decorators or the defaults;
  - the free names have only the expected bindings: `os` by import, no `getattr` binding, and `_nop` only by the `copystat._nop` definition.
- **Pins:** two entries are **appended** for `os.py`, which the stricter model now reports:
  - line 73, `_get_exports_list(posix)`: inert, a module passed to a module-local helper;
  - lines 627 and 637, the `exec_func` calls inside `_execvpe`: a definition site with no process-API caller (`no_process_api_callers`).

  The existing 62 keys and 131 sites are unchanged, and the 16 older `os.py` sites are untouched. The result is 63 keys and 134 sites. There is no blanket allowance.
- **Not changed:** no runtime file, dependency, pin of the lock, migration, H1 parameter or T46 input.

## DR-S14-5 — No transfer of B-3 to changed images (engineering, records)

S14 rebuilds images only to show identity (S14 report). If a rebuilt runtime image differs from s13a's in any byte, B-3 is not carried to it. If it is identical, the acceptance applies because it is the same image (DR-S14-1), not by transfer. Test-image changes do not affect the runtime binding, and they are recorded separately.

**Outcome (S14 report §6).**
- **Same content:** the s14b runtime has the same platform manifest, config and layers as s13a.
- **Different index:** its OCI index and image ID differ, because only the attestation manifest differs.
- **Binding kept conservative:** B-3 stays bound to the s13a runtime, index `sha256:2c76c855…5883` and platform manifest `sha256:ed5779fc…0027e`. It is **not** carried to the s14b index.
- **No new runtime image needed:** no S14 test or check needed one, so the s13a runtime is the runtime under review.
- **For the Owner:** whether an identical platform manifest under a different attestation counts as the same image.
