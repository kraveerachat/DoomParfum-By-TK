---
id: DPT-PLAN-011-AMENDMENT-WR7-STANDALONE
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-21
revision: W-R7 r15
tags: [doomparfum, planning-amendment, application, p30-u03, rotation, w-r7, compare-and-set, recovery, public-safe]
source_of_truth: "../../README.md"
---

# Post-PR30 U03 Amendment W-R7: standalone successor (W-R7 r15) (PROPOSED, W-R7 BLOCKED)

> **PROPOSED. Documentation only. Not effective. W-R7 stays BLOCKED.** This is the standalone W-R7 amendment (option (a) of the post-merge plan): one self-contained, separately reviewable class **C** planning amendment (`DEVELOPMENT_WORKFLOW.md` §3.4, §3.6) in workstream [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]], raised by `IMP-APP-01_P30_U03_Disposable_Principal`. It replaces Amendment A1 r4 as the W-R7 proposal and carries **only** A1-2 / W-R7 with its tests. It is written against the Owner's 2026-12-15 selections **OD-W7-1 (a)** "Operator superuser compare-and-set" and **OD-W7-2 (i)** "Preserve recovery order with separate sweep and final fence". Those selections authorize this successor design and isolated disposable validation only. `IMPLEMENTATION_OF_WR7_R8_NOT_AUTHORIZED=YES`; *(r9)* likewise `IMPLEMENTATION_OF_WR7_R9_NOT_AUTHORIZED=YES`: no backend code implements W-R7 semantics. No operator procedure, no C-PROV, no live database operation.
>
> *(r9)* Revision r9 is the bounded correction requested by the Post-PR42 consolidated independent technical review of r8 at `bf7e9bc` (verdict **BLOCKED**; §16.4). Its corrections are collected, normatively, in §6.13 (WAL coverage, authority and the epoch boundary, recovery and lost connections, the P9 profile restriction and derivative workers) and §6.14 (the one scenario/anchor/deadline table), with the conflicting r8 sentences replaced in place. Where a §6.13 or §6.14 rule and an r8 sentence differ, §6.13/§6.14 govern. r9 resolves none of PB-1 to PB-3: it makes their acceptance criteria exact.
>
> *(r10)* Revision r10 is the bounded correction requested by the S10 delta review of r9 (author-commissioned non-author model review, bundle-based; **not** independent closure; verdict **REJECT**; §16.5). Its corrections are collected, normatively, in §6.15 (walsender exclusion and worker profile bound to the epoch, WAL retention and configuration fields, the exact deadline boundary, the option H binding, the restated safety proofs) and in the new §11 rows IL-27 to IL-41 and controls NC-W7-17b, NC-W7-22 and NC-W7-23; §15.1 adds the Owner decision matrix. r10 also corrects one defect the author found: `max_parallel_workers` is a user-settable parameter in PostgreSQL 16.16 (disposable run `wr7-exp5`), so r9's server-wide value could not prohibit parallel workers.

> *(r11)* Revision r11 is the bounded correction requested by the S10 round-2 delta review of r10 (author-commissioned non-author model review, bundle-based; **not** independent closure; verdict **REJECT**; §16.6). It rewrites P16 (§4.3) as three separately evidenced change kinds; reclassifies NC-W7-22 and gives C-6b an isolating fixture (IL-35 (c)); names the compare-and-set checks in full wherever a range was stale (§6.6, §6.14, §7, §8.3, §10.4, §12 U03-T45 and U03-T47); and adds the run `wr7-exp5` to the inventory with its scope, limits and evidence hash (§1, §10.5). r11 resolves none of PB-1 to PB-3.
>
> *(r12)* Revision r12 is the bounded correction requested by the S10 consolidated independent technical review of r11 at `bb89973` (records `bca729a`), findings S10-W7-01 to S10-W7-05 (§16.7), and it records the Owner directions of 2026-12-20 on OD-W7-3 to OD-W7-7 (§15; design revision only, nothing commissioned). Its corrections are collected, normatively, in §6.16: the locked WAL insertion frontier, the authoritative C-PROV admission epoch with the admission gate G-ADM, recovery ownership in every GT, standalone predicate tests distinguished from full-flow controls, and explicit U03-T47 bindings for every §11 row. Conflicting earlier sentences are replaced or annotated in place, and §6.16 governs over §6.13 to §6.15 where they differ. r12 resolves none of PB-1 to PB-3 and implements nothing: `IMPLEMENTATION_OF_WR7_R12_NOT_AUTHORIZED=YES`.
>
> *(r13)* Revision r13 is the bounded correction requested by the S11 consolidated independent delta review of r12 at `30271bc` (records `be05a98`; verdict on r12 **REJECT**; §16.8), findings S11-W7-01 to S11-W7-04. Its corrections are collected, normatively, in §6.17. WAL coverage is established from the complete record stream, and the block projection is reconciled with it by record identity. The foreign-write, hidden-startup and ownership controls are isolated under the admission gate G-ADM, each with a stated bypass list. In U03-T47, R-r is replaced as a whole and R-s is expanded, with an author crosswalk of all 62 rows (§12.1) that leaves their semantic verification to the independent review. The §10.4 source-status erratum is corrected. §6.17 governs over §6.13 to §6.16 where they differ. r13 resolves none of PB-1 to PB-3 and implements nothing: `IMPLEMENTATION_OF_WR7_R13_NOT_AUTHORIZED=YES`.
>
> *(r14)* Revision r14 is the bounded correction requested by the S12 consolidated independent runtime verification and delta review of r13 at `e2560089` (records `b7aa2a9`; verdict on r13 **REJECT**; §16.9), findings S12-W7-01 to S12-W7-03. r14 corrects the governing clauses **in place**, rather than adding another correction layer with its own precedence:
> - the WAL block projection is reconciled reference by reference (§6.17 (a) (4));
> - every WAL-witness and authority control names its writer and accounts for every guard of one guard inventory, and claims isolation only where the writer itself keeps the other guards from firing (§6.17 (b), §11);
> - U03-T47 R-r is replaced phase by phase with the counted offset t_N + V_N that §6.3 (vi) and §6.4 (v) require, and R-e, R-l and R-o become conditional on the selected option (§12, §12.1).
>
> §6.18 records these edits with a topic map that names the one governing clause for each topic; it is a record, not a precedence rule. §14.1 separates design readiness from operational qualification and fixes the acceptance order. r14 resolves none of PB-1 to PB-3 and implements nothing: `IMPLEMENTATION_OF_WR7_R14_NOT_AUTHORIZED=YES`.
>
> *(r15)* Revision r15 is the bounded correction requested by the S13 consolidated independent runtime verification and delta review of r14 at `2adcda7` (verdict on r14 **REJECT**; §16.10). That review closed S12-W7-01 and found S12-W7-02 and S12-W7-03 partly resolved, with named residual contradictions. r15 corrects them **in place**, at the clause that governs each topic, and adds no precedence layer:
> - a negative control's **target weakening** is distinguished from a **collateral bypass**, and every full-flow control states its **first actual refusal** in the run's order. Checks after that refusal do not run, and their verdicts come only from predicate fixtures or from a weakened run in which they actually run (§6.6, §6.17 (b), §11);
> - the PB-1 residual (F2) names its writer, its order, its survivor and its full harness-only bypass, PR-1a included; a non-approved writer (F1) is refused at or before the run's first GT; NC-W7-25 names a held startup of known, unrelated authority under B-H (§6.17 (b), §11);
> - after a foreign change of E, the run refuses and recovers through F-0, F-1 and F-2, and counting restarts only in a fresh trusted epoch with fresh anchors, never in the closed one. R-s item (8) scopes "not detected" to the predicate fixture and to the bypassed PB-1 residual (§6.1, §6.4 (vi), §6.18 (c), §12, §12.2).
>
> r15 resolves none of PB-1 to PB-3 and implements nothing: `IMPLEMENTATION_OF_WR7_R15_NOT_AUTHORIZED=YES`.
>
> Three properties stay unsatisfied (§9, PB-1 to PB-3). The gate is A1 r4's, unchanged: until PB-1, PB-2 and PB-3 are **resolved** in A1 r4's sense (§14: the selected route established, validated and independently accepted, not merely chosen), an independent review accepts the result and the Owner merges it, the accepted [[Post_PR30_U03_Application_Principal_Contract_r7]] text stays in force exactly as written. A looser rule, merge with W-R7 non-operational until PB-2 is established, would change that gate and is offered only as an Owner option (OD-W7-5 (b)).
>
> **Relation to merged and earlier texts.** Amendment A1-core is **effective**: the Owner merged PR #41 on 2026-12-15 (merge `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`). It carries A1-1 (E-SUB-1), A1-3 (the three success bodies), AT-04-M1 r3 and the annex index entry IDX-1. This amendment does **not** restate, change or reopen any of them, and does not touch [[Post_PR30_First_Readonly_Web_Slice_ADR_Annex_Index]]. The history A1, A1 r2, A1 r3 and A1 r4 stays unchanged on branch `plan/p30-u03-amendment-a1` (head `26de430`), which is not proposed for merge; this document incorporates what it needs from A1 r3 and A1 r4 so that it can be read and reviewed alone.

## 1. Inputs and identities

| Input | Identity |
|---|---|
| U03 application-principal contract r7 (accepted, unchanged) | [[Post_PR30_U03_Application_Principal_Contract_r7]], SHA-256 of the Git LF blob `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076`, identical at `main` `31fe9ab` and `6c60de3` |
| Amendment A1-core (effective) | [[Post_PR30_U03_Amendment_A1_Core]], merged via PR #41, merge `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` |
| A1 r3 (source of P0 to P8, the observation mechanics and the base safety argument) | branch `plan/p30-u03-amendment-a1`, commit `d73746f3a7281aed100036a6bffda2c576da0b30`, blob SHA-256 `4d0b93366154d1c55224e8636ac45aefbd8ac7a770481a51981c0fc4bfaa92a2` |
| A1 r4 (direct predecessor of this text) | same branch, commit `26de43031445a7324e855320add3819daa852577`, blob SHA-256 `d35617684b1a98792478a8a9d4174c4106ffe0cc70e0ca285faa7d73039e08a7` |
| S6 W-R7 status and Owner-decision record | same branch, commit `8e7cf885a869f152857949a2058790e6a304487c`, blob SHA-256 `a6af09d7f3d2791527ac464b0e3d83b1261d2a34615d17ca19d41f174359efcc` |
| S6 split independent review (Scope B verdict **BLOCKED**; recommends OD-W7-1 (a) and OD-W7-2 (i) as conditional directions) | held privately, 29 541 bytes, SHA-256 `28ea9993046d38cbcc44a12274ce0b39a092ab6b3a3b3c90d64b1a97742e7d5c`; sanitized record [[2026-12-15_DPT-PLAN-011_A1_Core_S6_Split_Review_SANITIZED]] |
| Owner selections | OD-W7-1 (a) and OD-W7-2 (i), IMP-APP-01 S7 instruction of 2026-12-15 |
| PostgreSQL REL_16_16 source files (byte copies held privately with the IMP-APP-01 evidence; SHA-256) | `auth-scram.c` `f37bfc32c2d943b6831b93ca8959aa2546362daf5ea7b88c9f6bde16bedb13db`; `auth.c` `6803da2f479c149bec539985f611a83df73716f2b79838f0c972959a2bf2ec65`; `backend_status.c` `349e47e29e314b6949e6c86ee4f7c190f839b99a4da48eed559ea507e240e3c4`; `catcache.c` `779951bed309063fe2303c18e02c234bc16812b164f6f85ea8bc9d1a77a4e467`; `crypt.c` `0c508eb46d2d7a424c953422ddbdbbdf74b3c86d0a7c246b2679abe4f80b44b3`; `inval.c` `2934dcf53b94d7b38320db717a592c64cd90214ac5fecd8fca958a1b6a2fd81c`; `lock.c` `6443023cbdd3e698ef3741481dcfa8172ffad3e76858a74013ddc3b13332af5a`; `miscinit.c` `556e72104ec6b03446e4c333c0c89f005b7138c59430763ea3a2e993339b0588`; `pgstatfuncs.c` `f96e2c795441fb60e2174f00e438225e70bb49fff8d7266bbf575682bc588b35`; `postgres.c` `23efe26ad87264cb1d9356b19dff084161f9990d5555c9943bfc042689e0857a`; `postinit.c` `7678b03e29c142a67b89e64b83a84237831886926ac0769a922494ea5651f228`; `relcache.c` `031ceee9b7e35ad80169c77ec1c93aa8a517316300de00d037852c43248cb44c`; `signalfuncs.c` `b49eba840c0880cdeb1a4071c9c1253956ea4363fe9107a01f88741c6b3155e8`; `sinvaladt.c` `78359b5dab5100fa4e841536a8b6a2ef4292db2dc2c15d5831b8f0410478af43`; `snapmgr.c` `1e950f9fa06c1b2d6531a46b117930d4982bf406002b13c85a5c31deb51d4a54`; `xact.c` `fa0c40873d390ef255dff7f470e522f0723761f25a3f9f5939942dc7a7a944e4`. These are the REL_16_16 copies bound by A1 r2 §1 and A1 r3 §1 (same values) |
| S11 consolidated independent delta review of r12 *(r13)* | held privately, 51 949 bytes, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2`; the task records carry a sanitized import identified by this hash and size. Verdict on W-R7 r12: **REJECT** |
| S12 consolidated independent runtime verification and delta review of r13 *(r14)* | held privately, 49 895 bytes, SHA-256 `8d58ec55280d8cf564c18944ba7f1a07a509ee8240deccc0108b6c11209d55c7`; the task records carry a sanitized reconciliation identified by this hash and size. Verdict on W-R7 r13: **REJECT** |
| S13 consolidated independent runtime verification and delta review of r14 *(r15)* | held privately, 41 431 bytes, SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11`; the task records carry a sanitized reconciliation identified by this hash and size. Verdict on W-R7 r14: **REJECT** (S12-W7-01 resolved; S12-W7-02 and S12-W7-03 partly resolved) |
| Disposable experiments | A1 r3: run `s5a1r3b` (§10.1). A1 r4: run `wr7-exp2` (§10.2). r6: runs `wr7-exp3` (E-f) and `wr7-exp4` (E-g) (§10.3). *(r11)* r10: run `wr7-exp5` (worker profile, §10.5). *(r13)* r13: run `wr7-exp6` (`pg_walinspect` coverage, §10.6). All on `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`, synthetic roles, resources removed; outputs held privately. *(r14)* r14: run `wr7-exp7` (per-reference block projection, §10.7) |

## 2. What this amendment changes, and what it does not

- **Carries W-R7 only.** It replaces U03 r7 §5A "R7 window rule W-R7" (i) to (iv) and the clauses listed in §12. It replaces Amendment A1 r4 as the W-R7 proposal, and through it A1 r3 §4, A1 r2 §4 and A1 §4.
- **Incorporated exactly** (byte-identical copies, verified in §13.1): A1 r3 §4.3 premises P0 to P8 (§4.1); A1 r3 §4.4 (ii), (iii), (iv), (vi) and (vii) (§6.3); A1 r3 §4.5 safety argument (§8.1). P6 and A1 r3 §4.4 (v), the scoped non-superuser fence role, are listed for traceability and **not used**: P14 and the epoch record replace them, as in A1 r4.
- **Carried from A1 r4 without change of meaning:** P9 to P15, PR-1 to PR-4, the epoch record, the guarded transaction, W-R7-S, W-R7-F, the compare-and-set C-1 to C-10, F-1 to F-5, the deadlines, the recovery table, G-S, G-F, G-C and the affected-clause deltas.
- **New in this revision:** the PB-1 to PB-3 analyses with alternatives (§9); two optional, Owner-selectable elements, C-11 (WAL witness, PB-1 option W) and the process-handle signal (PB-3 option H) (§6.9, §6.10); disposable experiments E-f and E-g (§10.3); deterministic interleaving specifications and negative controls for the amended U03-T45 (§11); a traceability matrix (§13); and the Owner decision packet (§15).
- **Not changed:** the accepted recovery order (U03 r7 §5A R8), the R4 early sweep, R2, R3, R6, R8 (b) and (c), the currency fence, the frozen envelope and every error class, AT-08, D1, D4, and everything A1-core made effective.
- **Withdrawn (stay withdrawn):** the S2 bound, the A1 sampled-set rule, the A1 r2 ordered-observation rule, and the A1 r3 fence role with its C-PROV inheritance item.

## 3. Owner selections and the review's conditions

| Review condition (S6 split review, OD-W7 assessment) | Where answered | Status |
|---|---|---|
| (a) needs C-PROV authorization for isolated, short-lived administration; no service access to the authority or to verifier material | §5 PR-1, PR-2 | Specified; C-PROV not authorized |
| One authenticated server and operation epoch must bind retirement, observation, signal and the final transaction | §6.1, §6.2 | Database part specified and partly validated (E-a, E-b); the **authenticated endpoint** is PB-2 |
| The transaction must not grant continuity before its locks take effect | §6.2 GT-2 | Specified |
| Reverted changes to membership, privileged roles or ownership can leave compared values equal | §6.1; §6.9 option W; §9.1 | **Not established** in the baseline (PB-1). Option W detects such writes inside the epoch in disposable validation (E-f); it needs an Owner decision and review |
| Verify state at the actual signal and compare-and-set boundaries | §6.5 (iii), §6.6 | Specified; E-d validates the signal binding |
| Promotion, restart, restore, loss of primary identity, unknown commit and overlapping operations must invalidate prior evidence | §6.1, §6.7, §7 | Specified; restart and overlap partly validated (E-a) |
| Bound lock acquisition, work and acknowledgement; the short lock is not a universal latency bound | §6.2 GT-3, §6.8 | Specified, with the latency limit stated |
| A compare-and-set failure does not prove the server is `NOLOGIN` | §6.7 F-2 | Specified |
| Keep the §5A zero-backend condition beside the earlier-generation invariant; show what the final observation guarantees through the transition | §6.6 C-9; §8.4 G-C | Specified |
| Other-subject availability across the authorization-to-signal interval is unproved | §6.10 option H; §9.3 | **Not established** in the baseline (PB-3). Option H closes the pid-reuse window in disposable validation (E-g); it needs C-PROV host custody and an Owner decision |
| (i): distinguish the pre-R5 recovery objective from the post-R5 proof, with positive startup evidence for the pre-R5 obligation | §6.4 W-R7-S with P9; §8.2 G-S | Specified; P9 source references re-verified by the author (§4.2); P9 still needs independent review; the sweep is not validated end to end |
| Phase-specific deadlines and custody, including initial activation, repeated recovery and restored primaries | §6.8, §7 | Specified |

## 4. Premises

### 4.1 P0 to P8 (copied exactly from A1 r3 §4.3)

| # | Premise | Source |
|---|---|---|
| P0 | The argument binds the REL_16_16 sources listed in §1. Any server version change voids it until §4.3 is re-verified. | §1 hashes |
| P1 | **Startup bracket.** `InitPostgres` starts the startup transaction (`postinit.c` 862). `StartTransaction` inserts the backend's VXID lock (`xact.c` 2106) **before** it accepts invalidation messages (`AtStart_Cache`, `xact.c` 2143), before authentication (`postinit.c` 915) and before the session-user step (916). The VXID lock is held until the startup commit (1241), which follows `pgstat_bestart` (1237). The same order holds for walsenders (994 then 997) and database-less workers (1037 then 1038). So from VXID insertion until exit, a startup process holds its VXID or is reported, and at times both. | `postinit.c`, `xact.c` |
| P2 | **The verifier is read inside that transaction.** Password authentication reads the stored verifier once, through `get_role_password` (`auth.c` 826, the challenge path), from the `AUTHNAME` syscache (`crypt.c` 46). The read happens before the SASL exchange begins, inside `PerformAuthentication`, so after P1's VXID insertion. A new backend's catalog caches start empty and are filled by catalog reads under a catalog snapshot. A read whose snapshot is taken after the verifier-changing commit was acknowledged sees the new verifier. A read after `AcceptInvalidationMessages` has processed that commit's invalidation does not reuse an older cache entry. | `auth.c`, `crypt.c`, `catcache.c`, `inval.c`, `snapmgr.c`, `xact.c` |
| P3 | **Lock visibility.** `pg_locks` (`GetLockStatusData`, `lock.c`) reports every granted VXID lock with its holder's pid, to any role. It reads each process's fast-path slots (3650, 3688) and then the main lock table. A fast-path VXID that moves to the main table has its main-table entry set up before the fast-path entry is cleared (4587–4638). So a VXID held throughout one read is reported by that read. | `lock.c` |
| P4 | **Session-user identity.** `pgstat_bestart` sets `st_userid` to the session user for client backends, **walsenders** and background workers. Every other process type gets `InvalidOid` (`backend_status.c` 342–347). The entry stays until the backend's shutdown hook clears it (470). `pg_stat_activity` exposes `pid` and `usesysid` to every role (`pgstatfuncs.c` 335–344). No `pg_read_all_stats` is needed. *(Corrects A1 r2 §4.2 fact 3, which named client backends only.)* | `backend_status.c`, `pgstatfuncs.c` |
| P5 | **A session of another role cannot serve as the LOGIN.** Its session user is fixed at start-up (`miscinit.c` 615). It can act as the LOGIN only through `SET ROLE` with the SET option on a membership in the LOGIN, or through superuser `SET SESSION AUTHORIZATION`. Superusers are outside the threat model (U03 r7 §7). Membership in the LOGIN with SET is excluded by the continuity condition (§4.5 (v)). | `miscinit.c` |
| P6 | **Signal authority.** `pg_terminate_backend` requires the caller to have the privileges of the target's role. `pg_signal_backend` widens this to every non-superuser target (`signalfuncs.c` 49–104). A fence role whose only relevant membership is the LOGIN (inherited), and which is not a member of `pg_signal_backend`, can signal only the LOGIN's backends. Upstream acknowledges a window between the check and `kill()` (54–55); see residual (§4.7). | `signalfuncs.c` |
| P7 | **Probe semantics.** A wrong password fails the SCRAM exchange with `28P01` (`auth.c` 295). A correct password while `NOLOGIN` passes the exchange and is then refused with `28000` by the `rolcanlogin` check (`miscinit.c` 851–853). An `hba` rejection also uses `28000`, but **before** any exchange, and the probe tells the two apart by protocol phase. | `auth.c`, `auth-scram.c`, `miscinit.c` |
| P8 | *(liveness only, not used for safety)* The `rolcanlogin` check runs after `AcceptInvalidationMessages` (`miscinit.c` 790, 851). A startup reaching it after the `NOLOGIN` commit is normally refused. | `miscinit.c` |

P6 (the scoped fence role) is **not used** by this amendment: P14 replaces it (§4.2). P8 stays liveness only.

**Section numbers inside every copied block are A1 r3's own** and are left unchanged so that the copies stay exact. Read them as follows:

| In a copied block | Means here |
|---|---|
| "§1" (source hashes) | §1 |
| "§4.2 fact 3" (in P4) | A1 r2 §4.2, corrected by P4; no counterpart here |
| "§4.3" | §4.1 |
| "§4.4" and its items (ii) to (vii) | §6.3 |
| "§4.5 (v)" (in P5, the continuity condition) | A1 r3 §4.4 (v), replaced here by GT-4 and the epoch record (§6.1, §6.2) |
| "§4.5" and its points | §8.1 |
| "§4.7" (residual) | §9.3 for the signal window; §5 PR-1 for the threat model |
| "§7" (in P5, the threat model) | U03 r7 §7 |

### 4.2 P9 to P15 (from A1 r4 §4, unchanged in meaning)

| # | Premise | Source / evidence |
|---|---|---|
| P9 | **A stale `rolcanlogin` view implies an early VXID.** `InitializeSessionUserId` processes invalidations (`miscinit.c` 790), looks the LOGIN's row up in the `AUTHNAME`/`AUTHOID` syscache (797, 805) and tests `rolcanlogin` (851). It runs at `postinit.c` 916 (907 for the non-authenticating path), inside the startup transaction started at 862, whose `StartTransaction` inserts the VXID lock (`xact.c` 2106), and before the startup commit (1241). Whatever view of the LOGIN's row that test uses was produced by a catalog read under some snapshot (a new backend's caches start empty, P2), and that snapshot was taken inside the startup transaction, so **after** the VXID insertion. A committing transaction becomes visible to every later snapshot at `ProcArrayEndTransaction` (`xact.c` 2301, after `RecordTransactionCommit` 2277), and a `COMMIT` finishes (`postgres.c` 1311; 2284 on the extended protocol) before its acknowledgement is sent (1342; 2315). So a snapshot that does **not** see the `NOLOGIN` commit was taken before that commit was acknowledged. Together: a startup whose test uses a view without the `NOLOGIN` commit inserted its VXID before the acknowledgement, and so before t_N. **Conditional (r8, finding WR7-R7-02):** P9 also rests on two premises that the cited lines do not show: (a) a new backend's catalog caches hold no entry populated before its startup transaction (asserted in P2); (b) `HistoricSnapshotActive()` is false on the startup path (`snapmgr.c` 396–399 only says what happens when it is true). Until an independent review verifies both against the REL_16_16 sources (`catcache.c`, `relcache.c` and the logical-decoding entry points), P9 and G-S are **conditional**. P9 makes **no** claim about when the syscache lookup itself happened, or about when a stale cache entry or catalog snapshot is invalidated: a lookup after the acknowledgement may still use an older snapshot or entry, and P9 needs only that the snapshot behind it was taken after the VXID insertion and before the acknowledgement. | `miscinit.c`, `postinit.c`, `xact.c`, `postgres.c` (§1). **Author re-verification, 2026-12-16:** every cited line read again in the byte copies whose hashes §1 lists. Restated in r6 after review finding WR7-R5-01, which showed that the r5 wording inferred the timing of the *read* itself, which the sources do not give. Not an independent review |
| P10 | **Catalog lock.** One transaction that holds `SHARE ROW EXCLUSIVE` on `pg_authid` and `pg_auth_members` excludes every other writer of those catalogs, superusers included: `ALTER ROLE`, `CREATE`/`DROP ROLE`, `GRANT`/`REVOKE` of roles, and direct DML, which needs `ROW EXCLUSIVE`. The holder can still change those catalogs itself. The lock does **not** block authentication or ordinary queries, which take only `ACCESS SHARE` on those catalogs. Advisory locks are **not** used and are not assumed to exclude anyone. | S6 F7; **E-b**; lock-mode conflict table. E-b exercised `ALTER ROLE` only; direct DML rests on the conflict table |
| P11 | **Row version chain.** Every change to the LOGIN's `pg_authid` row gives it a new `xmin`, including a `LOGIN` → `NOLOGIN` toggle that leaves the attributes looking unchanged. The row written by a transaction carries that transaction's id. | S6 F4; **E-a** |
| P12 | **Membership row identity.** In PostgreSQL 16, each `pg_auth_members` row has its own `oid`. A revoke and regrant gives the membership a new (`oid`, `xmin`) even when the endpoint names are equal. A membership granted and revoked again leaves **no** row, so the catalog alone cannot show it happened. | **E-c** |
| P13 | **Incarnation.** `system_identifier`, `pg_postmaster_start_time()`, the checkpoint `timeline_id` and `pg_is_in_recovery()` are readable over SQL. A restart changes the start time. A promoted replica has a different start time and, after its first checkpoint, a new timeline. A restore keeps `system_identifier` and changes the start time. These values identify a server; they do **not** authenticate the endpoint. | S6 F6, E4, E7 |
| P14 | **Signal binding by role.** A superuser session that runs `SET ROLE` to the LOGIN signals with the LOGIN's privileges. `pg_terminate_backend` then succeeds only against backends whose role the LOGIN has privileges of, and refuses every other subject and every superuser backend. No fence role and no membership in the LOGIN is needed. The upstream window between the check and `kill()` remains (`signalfuncs.c` 54–55). | **E-d** |
| P15 | **Session user is the only attribution.** `pg_stat_activity` reports the session user, not the current user. A session of another role that did `SET ROLE` to the LOGIN under a membership keeps acting as the LOGIN after that membership is revoked, and is not reported as a backend of the LOGIN. | **E-e** |

### 4.3 Candidate premises (used only by the Owner-selectable options)

| # | Premise | Used by | Source / evidence |
|---|---|---|---|
| P16 | *(r11: rewritten as one coherent premise; r10 had prefixed a qualifier that contradicted the original sentence, S10 round-2 finding R2-02)* **WAL witness.** Three kinds of change to the role-catalog closure K (§6.9 W-2: `pg_authid`, `pg_auth_members`, every index on them, the TOAST heap of each and its TOAST index) are distinguished, each with its own WAL evidence and its own detector. **(1) Logical tuple writes:** an insert, update, delete or row lock of a row of `pg_authid` or `pg_auth_members`, with its index-entry and TOAST writes. The writing transaction is assigned an id, and each write is WAL-logged at every `wal_level` (shared catalogs are always logged) as a record that carries that transaction id and a block reference to the member's filenode, whether the transaction later commits or aborts. Detector: **W-3** (block references, allowlist, X). **(2) Relation-file replacements:** `VACUUM FULL`, `CLUSTER`, `REINDEX` or another rewrite that gives a member of K a new filenode. Such a change need not leave a block reference to the triple recorded in E-wal. Detectors: the **W-2** closure comparison (K resolved again at C) and the **W-3b** records-level scan (`Storage` records in `global/`, `Heap2` `NEW_CID` or `REWRITE` naming a member of K). **(3) Relation-map changes:** an update of the shared relation map, through which a mapped shared catalog changes filenode. It is logged as a `RelMap` record, not as a block reference to K. Detector: **W-3b** (any `RelMap` record fails C-11). In every case the evidence counts only inside the covered range [E-lsn, T) of W-3c, where *(r12, S10-W7-01)* T is the insertion frontier captured once after the lock and the range is read only after the WAL is flushed through T (§6.16 (a)); outside it nothing is claimed (W-3c, W-5). `pg_walinspect.pg_get_wal_block_info(start, end)` and `pg_get_wal_records_info(start, end)` (PostgreSQL 16) list the references and records between two LSNs, provided the WAL in that range is still available. A session cannot suppress catalog WAL. The functions need superuser or `pg_read_server_files`, and the extension must exist in the connected database. | Option W (§6.9: W-2, W-3, W-3b, W-3c) | PostgreSQL 16 documentation of `pg_walinspect`; **E-f** (§10.3) is evidence for kind (1) only; kinds (2) and (3) are not validated (§10.4) |
| P17 | **Process handle.** On Linux ≥ 5.3, `pidfd_open(pid)` returns a handle to the process that holds `pid` at that moment. `pidfd_send_signal` on that handle reaches that process only; after it exits, the call fails with `ESRCH` and never reaches a later process with the same number. A process number is not reused while its process is alive (it is reaped by the postmaster). | Option H (§6.10) | Linux `pidfd_open(2)`, `pidfd_send_signal(2)`; **E-g** (§10.3) |

## 5. Prerequisites (C-PROV; not authorized here)

- **PR-1 Administrative boundary.** The only roles with `SUPERUSER`, or with `CREATEROLE` together with `ADMIN` on the LOGIN, its groups or any operator role, are the approved operator identities, fixed by C-PROV. No role is a member of the LOGIN. The application, the principal roles G and L, FastAPI and the UI hold no superuser authority. Every guarded transaction checks this (§6.6 C-6, C-7). Under OD-W7-1 (a), approved operator identities are **inside** the trust boundary. A superuser outside the procedure is **outside** what the database can guard (S6 review), so C-PROV must enforce who can use that authority.
- **PR-1a Single superuser session per epoch (r8).** From a run's first GT to its compare-and-set C, C-PROV enforces, and audits completely, that no superuser session other than the run's own operator session is started on the server, by any identity. B-0a and C-8 only sample this at two instants. Without PR-1a the post-B-0 `SET SESSION AUTHORIZATION` path stays open, and PB-1 is not resolved (§14). This is a C-PROV dependency; it is not established here.
- **PR-1b Admission epoch (r12, S10-W7-02).** C-PROV operates the admission controller and the drain of §6.16 (b) (AE-1, AE-2, G-ADM), with a complete audit bound to the server identity recorded in E-inc. Not established here.
- **PR-2 Custody.** Operator credentials live only in the C-PROV control plane. They are never in an image, a mount, the service environment, the ledger or the repository. Each operator run is short-lived and uses one run id.
- **PR-2a Ledger ownership (r12, S10-W7-03).** The authoritative ledger gives each binding one current owner run, transferred only by a compare-and-set on the ledger entry's version, and records each new generation before that generation's R5 GT (§6.16 (c)). Not established here.
- **PR-3 Endpoint.** The operator reaches the bound primary through an authenticated channel fixed by C-PROV. This is **PB-2** (§9.2); this amendment does not establish it.
- **PR-4 Version.** Server version 16.16 (P0). Any other version voids P9 to P17 until they are re-verified.
- **PR-5 (option W only) WAL witness availability.** The `pg_walinspect` extension exists in the LOGIN's database, created by a reviewed migration or C-PROV step (never by the service), and WAL is retained from the first GT of a run to its compare-and-set (for example by `wal_keep_size` sized against D_S + D_F, or a run-scoped replication slot dropped at the end of the run). Missing WAL is a failed check, never a pass.
- **PR-6 (option H only) Host process custody.** The operator runs a control-plane agent in the server's PID namespace as the server's operating-system user, or with `CAP_KILL` restricted to that namespace, under C-PROV custody. The service has no such access.

## 6. Proposed normative text: W-R7 r8 (replaces U03 r7 §5A "R7 window rule W-R7" (i) to (iv))

> **R7 window rule W-R7 (W-R7 r8).** W-R7 governs two separate jobs with separate guarantees: the **recovery sweep** (§6.4), run right after a return to `NOLOGIN` and before R5, and the **final fence** (§6.5), run after the acknowledged R5 and ending in the **compare-and-set R8 (a)** (§6.6). Every R7 that U03 r7 names is one of these two. Every role change, signal and the R8 (a) transition is made in a **guarded transaction** (§6.2) under one **epoch record** (§6.1). Elements marked *(option W)* or *(option H)* apply only if the Owner selects that option (§15); without them the rule is complete but PB-1 or PB-3 stays an open, documented limitation.

### 6.1 Epoch record

Each operator run keeps an epoch record E with the following fields. A guarded transaction re-reads them, and an observation or a counted check is valid only while E is unchanged.

- **E-inc:** `system_identifier`, `pg_postmaster_start_time()`, checkpoint `timeline_id`, `pg_is_in_recovery() = false`, `server_version_num = 160016`.
- **E-oid:** the LOGIN's OID.
- **E-row:** the `xmin` of the LOGIN's `pg_authid` row, as last written by this run's own guarded transaction. That is the `NOLOGIN` transaction (x_N), R5 (x_5) or the creation (x_5 for an initial activation).
- **E-ver:** the SHA-256 of the LOGIN's stored verifier after R5. Only the operator session sees it; the service never does.
- **E-mem:** the sorted set of (`oid`, `xmin`, `roleid`, `member`, `admin_option`, `inherit_option`, `set_option`) of every `pg_auth_members` row whose `member` or `roleid` is the LOGIN.
- **E-adm:** the sorted set of (`oid`, `xmin`) of every role with `rolsuper` or `rolcreaterole`, and every `pg_auth_members` row with `admin_option` on the LOGIN or on any group in E-mem.
- **E-run:** the run id, the credential generation n + 1, and the ledger entry this run holds.
- **E-lsn** *(option W)*: the WAL insert position read in the run's first GT after its lock and before its change, and the set X of transaction ids of this run's own committed GTs.
- **E-wal** *(option W)*: the role-catalog closure K of §6.9 W-2, as the set of (`reltablespace`, `reldatabase`, `relfilenode`) resolved in the run's first GT.
- **E-q:** the pre-epoch session set Q of §6.11, recorded in the run's first GT.
- **E-attr** *(r10, R9-N1)*: the sorted set of (`oid`, `rolsuper`, `rolcreaterole`, `rolcreatedb`, `rolreplication`, `rolbypassrls`, `rolinherit`, `rolcanlogin`) of the LOGIN and of every role in E-mem. The LOGIN's `rolreplication` must be false.
- **E-wprof** *(r10, R9-N2)*: the worker profile: `setting`, `source` and `pending_restart` from `pg_settings` for `max_worker_processes`, `max_logical_replication_workers`, `max_wal_senders`, `shared_preload_libraries` and `session_preload_libraries`; the sorted (`extname`, `extversion`) of `pg_extension` in the LOGIN's database; and the sorted `backend_type` multiset of `pg_stat_activity` rows whose `backend_type` is not `client backend`. The required values are fixed by C-PROV: `max_worker_processes` = 0 and `max_logical_replication_workers` = 0 (both settable only at server start), the preload lists and the extension set equal to the approved profile, and no `background worker` or `parallel worker` row (§6.15 (b)).
- **E-walcfg** *(option W; r10, R9-N5)*: `wal_level`, `full_page_writes`, `wal_log_hints`, `wal_compression`, `wal_segment_size`, `wal_keep_size`, `max_slot_wal_keep_size`; the timeline of E-lsn; and the retention identity: either the run-scoped replication slot (`slot_name`, `slot_type`, `restart_lsn` with `restart_lsn` ≤ E-lsn, `wal_status`) or the `wal_keep_size` route with the segment of E-lsn named.

A change in E-inc, E-oid, E-row, E-mem, E-adm, E-attr or E-wprof (and E-walcfg with option W) that this run did not make **voids every earlier observation and counted check** of the run (§6.7). *(r15, S12-W7-03)* The GT that sees the change, inside it or as the GT that brackets an observation, aborts at GT-4. The run then refuses and recovers as §6.7 prescribes (F-0, then F-1 and F-2, or F-3), and that closes its epoch: no observation, counted check or anchor of the closed epoch is used again. Counting restarts only in a fresh trusted epoch with fresh anchors (§6.4 (vi), §6.7 F-2, §6.14).

### 6.2 Guarded transaction (GT)

- **GT-1.** It runs in the operator's superuser session, connected to the LOGIN's database, at `READ COMMITTED`.
- **GT-2.** After `BEGIN`, its first statements are the `SET LOCAL` statements of GT-3, which read and change no database state. The next statement, and the first that reads or changes database state, is `LOCK TABLE pg_catalog.pg_authid, pg_catalog.pg_auth_members IN SHARE ROW EXCLUSIVE MODE`. Every check is a later statement, so at `READ COMMITTED` its snapshot is taken after the lock is granted (P10). No check made before the lock counts.
- **GT-3.** Before the lock, `SET LOCAL lock_timeout`, `SET LOCAL statement_timeout` and `SET LOCAL idle_in_transaction_session_timeout` set each to no more than the time left to the phase deadline (§6.8) and to the per-GT bound fixed by C-PROV, so that they already bound the lock wait. After the lock the operator reads the three values back (`current_setting`) and fails the GT if any is larger. A lock wait that times out aborts the GT and changes nothing.
- **GT-3a Whole-GT deadline.** `statement_timeout` bounds one statement, not the GT. So the operator client keeps a monotonic deadline for the whole GT, equal to the smaller of the per-GT bound and the time left to the phase deadline, and before **every** later statement re-issues `SET LOCAL statement_timeout` to the time then left (it fails the GT if none is left). If the deadline passes before `COMMIT` is sent, the client sends a cancel request and closes the connection. The server then aborts the transaction and releases its locks only when the backend notices the cancel or the disconnect, which the client deadline does not bound; that server-side bound comes from C-PROV settings (`client_connection_check_interval`, TCP keepalives) and is recorded with the run. A cancel or rollback whose effect the client cannot confirm is an **unknown state**: if the GT could have enabled the LOGIN, F-3 applies; otherwise F-2 runs on a new connection, its own lock wait bounded by GT-3, and if F-2 cannot complete the binding is quarantined (finding WR7-R7-03). If it passes after `COMMIT` is sent and before the acknowledgement, the outcome is unknown and F-3 applies. *(r7, finding WR7-R6-04.)* *(r6: in r5, GT-2 put the lock first, so GT-3 could not bound it; finding WR7-R5-04.)*
- **GT-3b Verified release (r9, finding 3).** A lost or closed connection is detected by the client, but the server-side release of the transaction and its lock is not bounded by the client. Before the run resumes after any lost connection, the operator verifies on a new connection to the authenticated primary that the old backend (`pid`, `backend_start`) is absent from `pg_stat_activity` and holds no row in `pg_locks`; until then the run waits within its phase deadline and otherwise fails closed (quarantine). The C-PROV bound (`client_connection_check_interval`, TCP keepalives) is recorded but not relied on as proof.
- **GT-4.** It re-reads E (§6.1) and compares it. Any difference aborts the GT (§6.7).
- **GT-4a Ledger ownership (r12, S10-W7-03).** In **every** GT, the emergency `NOLOGIN` GTs of F-2 and F-3 included, after GT-2 and before any change, the operator reads the authoritative ledger entry and requires that this run still owns it and that no newer generation or run is recorded (§6.16 (c)). A run that fails GT-4a issues no mutation. GT-4a is never skipped, even where F-2 skips the epoch comparison.
- **GT-5.** It makes at most one change: the `NOLOGIN` transition (R1 (a) or the R8 return), R5, the creation for an initial activation, one guarded signal (§6.5 (iii)) or R8 (a) (§6.6). It records the new E-row from its own write and its transaction id (P11).
- **GT-6.** A commit counts only after its acknowledgement is received. An unknown outcome is handled by §6.7 F-3.

### 6.3 Observation, startup set, counted check and fail-closed (A1 r3 §4.4 (ii), (iii), (iv), (vi), (vii), copied exactly)

> (ii) **Retirement evidence.** After t_V and while `NOLOGIN`, the operator makes two bounded probe start-ups against the LOGIN's own database:
> - with the earlier secret: it must fail the password exchange (`28P01`);
> - with the current secret: it must pass the exchange and be refused by `NOLOGIN` (`28000`).
>
> A refusal before the exchange, any other outcome, or a timeout is **not evidence**. The same probe pair is repeated after the second counted check (vi), immediately before R8 (a). For an initial activation, the earlier-secret probe is omitted.
>
> (iii) **Observation.** An observation O, on one connection under the fence role, is:
> - (a) the continuity reads of (v);
> - (b) L: every granted `virtualxid` lock in `pg_locks`, with its holder pid;
> - (c) A, issued only after L's result has been received, with a fresh statistics snapshot: `pid` and `usesysid` of every row of `pg_stat_activity`.
>
> Every connection attempt, statement and signal is bounded by the time left to **one** monotonic operator deadline D, fixed when R1 (a) starts. An observation that fails, or ends after D, is **failed**. No wall-clock value is used for process identity.
>
> (iv) **Startup set and classification.** The first observation after t_V defines S: every pair (pid, vxid) in L whose pid has no row in A. Pids are operator-private; the size is recorded. Against each later observation, each member is classified:
> - **by its pid's row in A, if there is one:** `login` if `usesysid` is the LOGIN's OID; `other role` if it is another role; `not a session` if `usesysid` is empty;
> - otherwise **pending**, if the pair is still in L;
> - otherwise **exited**.
>
> `pending` and `login` are unresolved. A member classified `login` is re-classified at every observation until it is resolved.
>
> (v) *Not incorporated. Replaced by GT-4 and the epoch record E (§6.1, §6.2); see the reading rules below.*
>
> (vi) **Termination, counted check and completion.**
> - Every row of A whose `usesysid` is the LOGIN's OID is terminated in one statement that re-checks pid and `usesysid` together (T2), under the fence role, within D. A row of another role is never signalled.
> - A check counts only if its observation is not failed and:
>   - t of A > t_N + V_N (the accepted r7 condition, kept as a conjunction only);
>   - A has no row of the LOGIN;
>   - no member of S is unresolved.
> - R7 is complete only after **two consecutive counted checks** followed by successful retirement evidence (ii). Only then may R8 (a) follow, within D.
>
> (vii) **Fail-closed.** R7 is **not established** if any of these happens:
> - an observation fails;
> - continuity (v) is lost;
> - the retirement evidence (ii) is missing or not as required;
> - V_N cannot be verified;
> - S is not resolved before D;
> - D passes at any step.
>
> The LOGIN then stays `NOLOGIN`, no `ACTIVE` record is written, the binding stays disabled, and the ledger records `R7_unestablished` with its reason. A retry needs a new R5 (a new t_V) and a new S. D's length, the fence role and its grants are fixed at implementation authorization (C-PROV).

**How this rule reads the copied text.**
- "the fence role" means the operator's guarded session (§6.2); continuity (v) of A1 r3 is **replaced** by GT-4 and the epoch record E (§6.1). An observation is failed if it is not valid under E.
- The termination in (vi) is made by guarded signals (§6.5 (iii)), or by option H (§6.10) where selected.
- D means D_S in the sweep (§6.4) and D_F in the final fence (§6.5).
- In the sweep, the anchor is t_N instead of t_V and the retirement evidence (ii) is not required (§6.4).

### 6.4 Recovery sweep W-R7-S (job: the pre-R5 recovery objective)

- **(i) Anchor.** t_N is the server time read after the acknowledgement of the GT that returned the LOGIN to `NOLOGIN` (R8 return), together with x_N. `authentication_timeout` is read and recorded at t_N, as accepted.
- **(ii) Population Π_S.** Every session of the LOGIN established before t_N, and every startup whose `rolcanlogin` test uses a view of the LOGIN's row from before the acknowledgement at t_N (P9).
- **(iii) Startup set.** The first observation after t_N defines S_N, by the §6.3 (iii) and (iv) mechanics: L, then A with a fresh statistics snapshot, then classification. Each observation runs inside a GT (no change made) or is bracketed by two GTs whose E is equal; otherwise it is failed.
- **(iv) Termination.** Every row of A whose `usesysid` is the LOGIN's OID is terminated by a guarded signal (§6.5 (iii)).
- **(v) Counted check.** A check counts only if: its observation is valid under E; `t > t_N + authentication_timeout` (the accepted conjunction, kept); A has no row of the LOGIN; and no member of S_N is unresolved.
- **(vi) Completion.** Two consecutive counted checks within the sweep deadline D_S. Only then may R5 follow. A failed sweep leaves the LOGIN `NOLOGIN`. *(r15, S12-W7-03: r14 and earlier said only that a retry needs a new first observation, which read as a retry inside the same epoch.)* The failure is handled by §6.7 (F-0, then F-1 and F-2, or F-3), which closes the epoch. A retry starts a **fresh trusted epoch**. On the authenticated primary, with the exact LOGIN identity and GT-4a verified, it records E anew in its own first GT, with B-0 recorded again after an attested drain (AE-2). It then makes a new first observation, and so a new S_N, within a new recorded D_S. Its anchor is the latest effective return to `NOLOGIN` (§6.18 (c)). Moving the anchor later needs no further state change, because any Π_S process still alive at a later anchor is in that anchor's S_N or A (§8.1 point 2).
- **Guarantee G-S (§8.2).** When the sweep completes, no session of the LOGIN established on a view from before t_N survives, and no startup of Π_S can still become one.

### 6.5 Final fence W-R7-F (job: the post-R5 generation proof) and guarded signal

- **(i) Anchor.** t_V and x_5 are read after the acknowledgement of the R5 GT. For an initial activation, they are read after the creation GT, which creates the LOGIN `NOLOGIN` with generation 1 and its memberships in one transaction. The R5 GT requires E-row = x_N: no role change happened between the `NOLOGIN` transition and R5 (E-a).
- **(ii) Mechanics.** §6.3 applies: retirement probes (ii), observation (iii), startup set S anchored at the first observation after t_V (iv), counted check and completion (vi), and fail-closed (vii), with every observation valid only under E.
- **(iii) Guarded signal.** One GT: lock (GT-2), compare E (GT-4), `SET LOCAL ROLE` to the LOGIN, then `pg_terminate_backend(pid, t)` for a pid selected in the same statement by `pid` and `usesysid` = the LOGIN's OID. Here t is the per-signal bound fixed by C-PROV. Then commit. By P14, the signal cannot reach another subject or a superuser, apart from the upstream window (PB-3, §9.3). Holding the lock means the role binding cannot change during the signal. *(option H)* §6.10 replaces this signal.
- **Guarantee G-F (§8.3).** When the final fence completes, no authentication or session that can use a credential generation earlier than n + 1 can establish or serve a connection as the LOGIN.

### 6.6 R8 (a) as the compare-and-set (C)

R8 (a) is one GT, started only after W-R7-F completed within D_F and with E unchanged since its last counted check. After the lock (GT-2), each of the following is a separate statement, executed in the order listed (C-6b between C-6 and C-7). Any failure aborts the GT, and no later check of the list runs in it. *(r15, S12-W7-02: the order is stated because a control's first actual refusal depends on it, §6.17 (b).)*

- **C-1** E-inc equals the record (P13).
- **C-2** E-oid equals the record.
- **C-3** `rolcanlogin = false`.
- **C-4** E-row equals x_5 (P11).
- **C-5** E-ver equals the generation n + 1 verifier hash.
- **C-6** E-mem equals the record, and no row has the LOGIN as `roleid` (P12).
- **C-6b** *(r10, R9-N1)* E-attr equals the record, and the LOGIN's `rolreplication` is false (walsender exclusion, §6.15 (a)).
- **C-7** E-adm equals the record and equals the approved operator set of PR-1.
- **C-8** After `pg_stat_clear_snapshot()`, over **every** row of `pg_stat_activity` with a session identity (`usesysid` not null: client backends, walsenders and background workers, including parallel workers) other than this session: none has a session user that is a superuser or an approved operator identity; no such backend has a `usesysid` with no `pg_authid` row (a session of a dropped role); and exactly one operator session (this one) exists for E-run.
- **C-9** After `pg_stat_clear_snapshot()`: zero backends with `usesysid` = the LOGIN's OID. This is the accepted §5A zero-backend condition.
- **C-10** The run's last two counted checks carry E equal to C-1 to C-7.
- **C-11** *(option W)* The WAL witness of §6.9 finds no foreign write in [E-lsn, T), with T the single target of W-3c *(r10: r9 still said "now"; r12: T is the locked insertion frontier, flushed before the scans, §6.16 (a))*; the closure resolved now equals E-wal; and E-walcfg read now equals the record, with the slot's `restart_lsn` still ≤ E-lsn and its `wal_status` `reserved` (slot route), or the segment of E-lsn still present (`wal_keep_size` route).
- **C-12** The epoch boundary of §6.11 holds: route B-H is recorded for this LOGIN, or every member of E-q that is not a session of the LOGIN has ended. *(r12, S10-W7-02)* In addition, the C-PROV admission controller attests that the admission epoch has been continuous from AE-1 to C with only G-ADM's admissions, on the server identity of E-inc, and no session of unknown authority is alive (§6.16 (b)).
- **C-13** *(r10, R9-N2)* E-wprof read now equals the record and the required profile values of §6.1, with no `pending_restart`.

*(r11, S10 round-2 R2-03)* **The compare-and-set checks** are exactly C-1 to C-10 with C-6b, C-12 and C-13, and C-11 with option W. Every place in this text that lists them names them in full.

Then `ALTER ROLE … LOGIN`; record the new E-row (x_8) and the transaction id; commit (GT-6). R8 (b) and R8 (c) follow as accepted.

### 6.7 Failure handling and activation-abort conditions

- *(r9, finding 3; r10: placed first)* **F-0 Classify the outcome first.** A failure is **pre-commit** only when the server reported the error before `COMMIT` was sent, or when `COMMIT` was never sent and the operator has verified, on a new connection to the authenticated primary, that the old backend (`pid`, `backend_start`) is gone and holds no lock (GT-3b). Every other case, including a sent `COMMIT` without an acknowledgement, a lost connection or a cancel whose effect is unconfirmed, is an **unknown commit outcome** and goes to F-3. The r8 promise "the GT aborts; nothing changed" applies only to the verified pre-commit case.
- **F-1 Abort before any change** *(r10: applies only to a failure that F-0 classified as verified pre-commit; every other failure goes to F-3)*. A GT lock timeout, a mismatch in GT-4 or C-1 to C-13, a failed observation, an unresolved startup set at its deadline, missing or wrong retirement evidence, or an expired phase deadline: the GT rolled back, R8 (a) was not executed, no `ACTIVE` record is written, the binding stays disabled, and the ledger records `R7_unestablished` or `R8_refused` with the failed check.
- **F-2 Explicit disable after any failure.** A failure does not prove that the LOGIN is `NOLOGIN`: unexpected state may be the reason it failed. After F-1, the operator makes a `NOLOGIN` GT. That GT is not conditional on E, but it still holds the lock and has a bounded wait. The run's epoch is closed. If E-inc changed, or the `NOLOGIN` GT cannot complete, the binding is **quarantined** (currency fence item 4) and no further mutation is issued against that server until C-PROV re-establishes its identity (PB-2). *(r9)* Before any emergency mutation the operator verifies the authenticated primary (PB-2) and the **exact LOGIN identity** (OID, name and the creation incarnation recorded at activation); a role with the same name and a different OID is a replacement role and is never mutated. F-2's `NOLOGIN` GT may skip the epoch comparison (GT-4) only after that identity is authenticated; a retry then establishes a fresh trusted epoch and fresh anchors. *(r12, S10-W7-03)* Identity is not ownership: the emergency GT also requires GT-4a. A run that has been superseded (another run owns the ledger entry, or a newer generation is recorded) issues **no** mutation, the emergency `NOLOGIN` included; recovery stays with the current owner, or, if no current owner can be established, the binding stays quarantined (§6.16 (c)).
- **F-3 Unknown commit of a GT that may have enabled the LOGIN** (R8 (a), or an unknown state found by F-2): this is the accepted interrupted or ambiguous R8. Quarantine of the run, verification of the primary and the exact LOGIN identity (F-2), `NOLOGIN` at once through the immediate-disable path (a new t_N), then the recovery order (§7) with the **sweep W-R7-S before any fresh R5** whenever prior enablement cannot be excluded. *(r9)* Side effects that a database rollback cannot undo (a guarded signal already delivered, a terminated session) are recorded in the ledger as having happened.
- **F-4 Overlap.** GTs serialize on the lock (P10). A second operator's R5 changes E-row, so the first run's C-4 refuses (E-a). Overlapping runs are also refused by C-8. The ledger entry E-run is held by one run at a time, and every GT, emergency GTs included, checks that holding under the lock (GT-4a, r12). *(option W)* A second run's writes are also foreign writes for C-11.
- **F-5 Activation-abort conditions** (R8 (a) is never executed): any F-1 cause; *(r10)* E-attr, E-wprof or E-walcfg not equal at C-6b, C-13 or C-11; the epoch boundary not shown (C-12); E-inc not equal at C-1 (restart, promotion, restore or a different server); any check of PR-1 failing; an operator credential found outside its custody (PR-2); the run unable to show PR-3 for this server; *(option W)* the WAL range not available (PR-5).

### 6.8 Deadlines and latency

- **D_S** runs from the start of the `NOLOGIN` GT to the sweep's second counted check.
- **D_F** runs from the start of the R5 GT (the creation GT for an initial activation) to the acknowledged commit of R8 (a).
- R1 to R4 keep their accepted bounds. Each GT and each guarded signal has a bound no larger than the time left to its phase deadline (GT-3).
- **Latency.** While a GT holds the lock, the role DDL of every other subject waits. A GT that is itself waiting for the lock also makes later role DDL queue behind it. Both waits are bounded by `lock_timeout` and the per-GT bound. Authentication and queries are not blocked (P10, E-b). The lock is **not** a universal latency bound: a long-running catalog writer delays the GT up to its bound, and the GT then fails closed (F-1). These lengths are fixed at C-PROV.

### 6.9 *(option W)* WAL witness for PB-1

- **W-1 Window.** E-lsn is read in the run's first GT (the `NOLOGIN` GT of a sweep, R1 (a), or the creation GT) after GT-2 and before its change. X collects the transaction id of every committed GT of the run, recorded in that GT (GT-5).
- **W-2 Watched closure K.** For `pg_authid` and `pg_auth_members`: the heap, every index on it (`pg_index.indrelid`), its TOAST heap (`reltoastrelid`, if any) **and every index of that TOAST heap**. Each member is identified by the triple that a WAL block reference carries, (`reltablespace`, `reldatabase`, `relfilenode`), resolved with `pg_relation_filenode` (these are mapped shared catalogs: `reldatabase = 0`, tablespace `pg_global`). K is recorded as E-wal in the run's first GT and resolved again inside the compare-and-set GT; any difference (a relation-file replacement, for example `VACUUM FULL`, `CLUSTER` or `REINDEX` of a role catalog) fails C-11. So does any record found by the records-level scan W-3b. *(r6: the r5 list said "TOAST relations" and omitted the TOAST index, as E-f did; finding WR7-R5-02.)*
- **W-3 Check (C-11).** Inside the compare-and-set GT, after GT-2: every block reference of `pg_get_wal_block_info(E-lsn, T, false)` *(r9: T is the single locked target of W-3c; r12: that target is the insertion frontier captured once after the lock, §6.16 (a), never an insert position read before the lock or later)* whose triple is in K must either carry a transaction id in X, or carry transaction id 0 **and** be of an exact allowlisted (`resource_manager`, `record_type`) pair, as `pg_walinspect` names them:
  - `Heap2`: `PRUNE`, `VACUUM`, `FREEZE_PAGE`, `VISIBLE`;
  - `Btree`: `VACUUM`, `MARK_PAGE_HALFDEAD`, `UNLINK_PAGE`, `UNLINK_PAGE_META`;
  - `XLOG`: `FPI_FOR_HINT`.

  Every other reference to K is a **foreign write** and fails C-11, whether its transaction committed or aborted. In particular a full-page image is allowed only as the record `XLOG`/`FPI_FOR_HINT`; an image attached to any other record counts as that record, and `XLOG`/`FPI` (whole-page logging by index builds and similar) is not allowlisted.
- **W-3b Records-level scan.** A relation-file replacement need not leave a block reference to K, and a replacement followed by another one could end with an equal-looking closure only if filenode numbers were reused. So C-11 also runs `pg_get_wal_records_info(E-lsn, T)` *(r9: the same target T as W-3)* over **all** records in the range, not only block references, and fails on: any record of resource manager `RelMap` (any database: fail closed, availability cost L-W1); any `Storage` record whose description names a path in the global tablespace (`global/…`, where only shared catalogs live); and any `Heap2` `NEW_CID` or `REWRITE` record naming a member of K. The description formats must be checked against REL_16_16 `relmapdesc.c`, `smgrdesc.c` and `heapdesc.c` with W-3a. *(r7, finding WR7-R6-02.)*
- **W-3a Allowlist proof obligation.** The allowlist is sound only if no logical change to a row of a role catalog can be logged by allowlisted records **alone**. The argument, to be accepted by review: (1) inserting, updating or deleting a heap tuple first assigns the writing transaction an id, and logs a `Heap` record (`INSERT`, `UPDATE`, `HOT_UPDATE`, `DELETE`, `LOCK`) or a `Heap2` `MULTI_INSERT` carrying that id on a block of the base heap or its TOAST heap, which are in K; (2) the allowlisted records only remove dead tuples or index entries, set visibility or freeze information, or log a hint-bit image of a page whose content changes were already logged by their own records (WAL before data); (3) relation-file replacement is caught by the closure comparison of W-2. The exact `record_type` strings, point (2) and the W-3b description formats must be checked against the REL_16_16 resource-manager sources (`heapdesc.c`, `nbtdesc.c`, `xlogdesc.c`, `relmapdesc.c`, `smgrdesc.c`, `heapam.c`, `nbtpage.c`) before the test plan is accepted. Those files are **not** among the copies of §1; this is open (§10.4).
- **W-3c Target and coverage (r9, finding 1).** Inside the compare-and-set GT, after GT-2, the operator captures **one** target T = `pg_current_wal_insert_lsn()` *(r12, S10-W7-01: r11 used `pg_current_wal_flush_lsn()`, which can lie before records already inserted by a foreign transaction that committed asynchronously or aborted before the lock; §6.16 (a))*, waits within a bound until `pg_current_wal_flush_lsn()` ≥ T, and uses T for W-3 and W-3b. Before either scan, C-11 requires evidence that the **entire** range [E-lsn, T) is readable and covered: the WAL files from E-lsn's segment through T's segment are all present and readable, under the same timeline (`pg_control_checkpoint()` timeline and the timeline in each file name) and the same system identifier and retention identity recorded at E-lsn; and the records scan reaches T (its last record's end LSN is at least T) *(r13, S11-W7-01: the record stream is also contiguous and the block projection of W-3 is reconciled with it; r14, S12-W7-01: reference by reference, each record's named block references against its W-3 rows as multisets in both directions, §6.17 (a) (4))*. Timeout, a missing or unreadable file, a timeline or identity change, or short coverage **quarantines** the run (F-2, F-5); a partial readable range is never treated as clean. The interval (T, commit of C) is not covered by WAL; it is covered only by the role-DDL lock serialization (P10) and PR-1a, and is stated as such.
- **W-3d Rewrites and decoding (r9, finding 1).** Every allowed catalog rewrite route is treated over the full closure K: heap, every index, the TOAST heap and its index, and the relation map. The retained text renderer does not describe every `Heap2`/`REWRITE` identity, so the design adopts **one** of: (i) a qualified structured decoder of the pinned REL_16_16 record formats, accepted by review, or (ii) conservative rejection: any `Heap2` `REWRITE` or `NEW_CID`, any `RelMap` record and any `Storage` record in the range whose relation cannot be positively classified as outside K fails C-11. Until (i) is qualified, (ii) applies. The WAL configuration is bounded and recorded at E-lsn and C (`wal_level` replica or logical, `full_page_writes` on, `wal_log_hints`, `wal_compression`), and X records every transaction id of the run's own GTs, subtransactions included.
- **W-3e Detector isolation (r9, finding 1).** Acceptance requires a separate test per detector: a complete clean range; a fail-closed partial range (W-3c alone); a relation-map change (W-3b alone); a filenode replacement (W-2 closure alone, *(r12, S10-W7-04)* as a standalone predicate on an independent WAL fixture, NC-W7-17: in a full run a rewrite of a member of K also writes a `RelMap` record, so W-2 is not isolated there); a nontransactional unallowlisted class (W-3 alone); and a privilege change that is reverted inside the epoch (W-3 alone, the closure equal). In each, the other detectors are configured so that they cannot fire, so no overlapping detector masks a failure.
- **W-4 Fail-closed.** If the start of the range is no longer available, if the extension or privilege is missing, or if the function errors, C-11 fails (F-1, F-5).
- **W-5 Scope.** C-11 covers the epoch from E-lsn to C. A membership or privileged identity that existed and was removed **before** E-lsn is not seen in WAL; authority that a session may still hold from it is handled by the epoch boundary (§6.11, C-12), not by C-11.

### 6.10 *(option H)* Process-handle signal for PB-3

Replaces the SQL signal of §6.5 (iii) for every operator termination (R4, W-R7-S, W-R7-F). For a candidate pid, the control-plane agent of PR-6:
- **H-0** *(r10, finding 5)* before any handle is opened, verifies its own binding: the host identity and PID-namespace identity recorded for the run under PR-6 (C-PROV), and the postmaster's process (`pg_postmaster_start_time()` and `system_identifier` equal to E-inc, read on the operator session); any mismatch, or an unavailable host mechanism or permission, sends no signal and fails the observation;
- **H-1** opens h = `pidfd_open(pid)`;
- **H-2** then, in a GT of the operator session (lock, GT-4), reads the pid's row: it must exist with `usesysid` = the LOGIN's OID **and** the same `backend_start` as in the observation that selected it *(r10: a different `backend_start` is a stale observation)*, and the GT's E comparison must hold; otherwise no signal is sent;
- **H-3** then confirms h has not exited (a non-blocking poll), so the process checked in H-2 is the process h holds (P17: the number is not reused while that process is alive);
- **H-4** then sends `SIGTERM` through `pidfd_send_signal(h)`. If the process exited after H-3, the call fails with `ESRCH` and nothing else is signalled. The GT then commits, and h is closed.

The SQL privilege check of P14 is not used by option H. The identity check H-2 and the handle make it unnecessary. A signal outcome other than "signalled" or `ESRCH` fails the observation.

### 6.11 Epoch boundary B (pre-epoch delegated authority; r6, finding WR7-R5-03)

A session of another role that ran `SET ROLE` to the LOGIN under a membership keeps acting as the LOGIN after the membership is revoked, and is attributed to its own session user (P15). If that membership existed and was removed **before** the epoch, neither the catalog (P12) nor the WAL witness from E-lsn (§6.9) shows it, and C-9 does not count that session. The epoch therefore has a boundary condition that does not rely on the catalog:

- **B-0 Record.** In the run's first GT, after the lock, the operator records E-q = Q: the (`pid`, `backend_start`, `backend_type`, `usesysid`) of **every** row of `pg_stat_activity` with a session identity (`usesysid` not null: client backends, walsenders and background workers, including parallel workers) other than its own session, read after `pg_stat_clear_snapshot()`. *(r7: r6 named client backends and walsenders only; finding WR7-R6-01.)*
- **B-0a Superuser sessions.** In the same GT, no member of Q may have a session user that is a superuser or an approved operator identity; otherwise the GT fails. Reason: `SET SESSION AUTHORIZATION` is possible only in a session whose authenticated user is a superuser, and `pg_stat_activity` keeps reporting that authenticated user (P4), so such a session is visible here whatever identity it has switched to. Approved operator sessions are run-scoped (PR-2), so another one alive at B-0 is an overlapping run (F-4). A superuser role demoted after such a session started is still caught: under B-S the session is in Q and must end, and under B-H the audit must show that no non-approved identity was ever a superuser. At that point E-mem has no row with the LOGIN as `roleid` (C-6). A session started after this GT can then act as the LOGIN through a membership that exists after E-lsn (in E-mem at a later GT, or with option W a foreign write for C-11), **or** through `SET SESSION AUTHORIZATION` in a superuser session. That second path leaves no catalog write, and a superuser session that starts after B-0 and ends before C is seen neither by B-0a nor by C-8. The database cannot exclude it; PR-1a (C-PROV) must (finding WR7-R7-01).
- **B-H History route.** C-PROV's control-plane audit positively establishes, for the whole life of the LOGIN from its creation GT to E-lsn, that no membership in the LOGIN and no non-approved privileged identity ever existed. The audit must be complete and held by C-PROV; server statement logs alone do not qualify (§9.1, option P). If the audit shows **any** historical prohibited grant, or cannot show completeness, B-H is not available.
- **B-S Session route.** Before C, every member of Q whose session user is not the LOGIN has ended (background workers included): no row of `pg_stat_activity` has the same (`pid`, `backend_start`). This is reached by a controlled restart before the run's first GT (then Q holds no pre-restart session, and E-inc is read after the restart), or by ending those sessions under C-PROV. Ending another subject's session is an availability cost for that subject, which is why the route is an Owner decision (OD-W7-7). Sessions of the LOGIN in Q are handled by W-R7-S and W-R7-F as before.
- **B-F Fail-closed.** Without B-H or B-S the run cannot pass C-12, and R8 (a) is not executed (F-5).

B applies with or without option W. Without option W it closes only the pre-epoch part; in-epoch transient grants stay PB-1 (§9.1).

### 6.12 *(option N)* No operator termination (PB-3 fallback; r6, finding WR7-R5-08)

If the Owner selects option N (§9.3), these replacements apply, and no operator signal of any kind is sent:
- **N-1.** Every operator termination (R4, §6.4 (iv), the termination in §6.3 (vi) and §6.5 (iii)) is replaced by: the operator asks the service, through its control channel, to close every pooled and in-use connection of the LOGIN, then waits. The service closes its own connections; nobody signals a backend.
- **N-2.** A row of the LOGIN in A is then **unresolved** until it is absent from a later A. A check counts only with no such row (§6.3 (vi) and §6.4 (v), unchanged).
- **N-3.** A row of the LOGIN still present at the phase deadline (D_S or D_F) makes the phase fail closed (F-1, `R7_unestablished`); the LOGIN stays `NOLOGIN`.
- **N-4.** R4 becomes a request to close connections, not a sweep. Its accepted bound becomes a waiting bound.
- **Reading rule.** With option N, every "is terminated" or "terminates" in a copied block (§6.3, §8.1) reads "is closed by the service and waited for (§6.12)", and G-S and G-F hold with "terminated" read as "ended". The deltas are in §12.

### 6.13 r9 corrections (normative; Post-PR42 consolidated review findings 1 to 5)

**Precedence.** The rule label "W-R7 r8" used in §6 and §12 denotes the §6 rule **as corrected by §6.13 and §6.14**. Where any earlier text of §6, §7 or §12 conflicts with §6.13 or §6.14, §6.13 and §6.14 govern; a conflict found by review is a defect of the earlier text, not a choice.

**(a) WAL coverage (finding 1).** W-3c, W-3d and W-3e above. The witness proves nothing for a range it cannot read completely; it is a fail-closed check bound to one target.

**(b) Authority and the epoch boundary (finding 2).**
- **B-0 extended.** Q also records every backend still in **admission** (a `pg_stat_activity` row of a client backend whose `usesysid` is still null, or whose state shows authentication in progress); any such row at B-0 must resolve, by positive evidence, before C, or C-12 fails. Q is read with effective roles in mind: a member's session user and every role that session user can reach by inheritance or `SET ROLE` are recorded, so that a session acting through an inherited or `SET ROLE` identity is not mistaken for an unrelated one. *(r12, S10-W7-02: superseded by §6.16 (b). A startup has no `pg_stat_activity` row until `pgstat_bestart`, so a held authentication need not appear at all, and the view reports the session identity only, never another session's current role; Q cannot certify admission or effective authority by itself.)*
- **Derivative workers and walsenders (P9 restriction).** The P9 conclusion is restricted to a **verified server profile**: ordinary built-in SCRAM startup, fresh catalog snapshots, no pre-transaction role cache, no extension that authenticates or switches roles. Walsenders are excluded by requiring the LOGIN to be `NOREPLICATION` (checked in C-6). Parallel workers skip the normal LOGIN-attribute check; until a source-level proof of parent/worker registration and exit coverage is accepted, the C-PROV profile **prohibits** them for the epoch (`max_parallel_workers` = 0 server-wide for the run, recorded at E and C; a per-role setting is not sufficient because it is user-settable). Other derivative or background workers that can act as the LOGIN are prohibited by the same profile. Generalizing from ordinary SCRAM startup to every backend is not claimed.
- **C-PROV authority epoch (W + P + B).** For OD-W7-3's W + P + B, the C-PROV authority epoch begins **before** the admission boundary and covers privileged access, extensions, background activity and delegated authority. The approved custody is versioned and audited, and these events invalidate it: a new privileged identity, a change of an operator credential's custody, an extension install or upgrade, a server restart, promotion or restore, and any audit gap.
- **B-H** requires complete, trustworthy history from the LOGIN's creation GT; any gap makes B-H unavailable. **B-S by restart** requires an authenticated restart epoch (C-PROV-attested postmaster start and system identity) **and admission isolation** during the restart window (connections of every identity other than the approved operator and the run's recorded retirement probes refused until C-12 is established; the exact admission set is G-ADM of §6.16 (b). *r12, S10-W7-02: r11 admitted the operator only, which excluded the retirement probes that §6.3 (ii) requires before C*); a snapshot taken after a restart does not by itself certify the population. **B-S by ending sessions** imposes an availability cost on other subjects and needs explicit, reviewed Owner approval; otherwise their liveness is preserved.
- **Tests (amended T45).** IL-27 an unreported startup still in admission at the boundary; IL-28 overlapping operators; IL-29 an ownership or incarnation change with equal visible endpoint values (same name and attributes, different OID or postmaster start).

**(c) Recovery and lost connections (finding 3).** F-0, F-2, F-3 and GT-3b above. **Tests:** IL-30 lost commit acknowledgement; IL-31 stale authority (an epoch that a later run superseded); IL-32 wrong authenticated identity and replacement role (same name, different OID); IL-33 deadline boundaries (a GT whose last statement ends exactly at the phase deadline); IL-34 lock release not yet visible after a lost connection.

**(d) Clause and oracle synchronization (finding 4).** §6.14 is the single scenario/anchor/deadline table for §6.3, §7 and §12; the separate E18 R8 (a)–(c) bound is kept and is not merged into D_F. NC-W7-17 is re-validated against W-3b: **NC-W7-17b** applies a closure exception and a relation-map record together and requires W-3b to fail, so a closure exception never masks the target. The C-4, C-6 and C-7 predicates are tested as **unit predicates** on fixtures, separately from the **whole-flow** GT-4 comparison. **What the zero-backend check (C-9) proves:** on the supported role/worker profile of (b), at the snapshot of C no backend of the LOGIN exists; together with G-F it shows that whatever completes as the LOGIN after R8 (a) holds generation n + 1. It does not prove anything about derivative workers outside that profile.

**(e) PB-2 and PB-3 stay operational (finding 5).** PB-2 stays at C-PROV: authenticated primary and failover/restore control, endpoint TLS `verify-full`, the role verifier, routing and the external generation evidence remain bound across every change. For option **H**, a stable process handle prevents PID substitution after binding, but does not authenticate the host, does not prove that the captured process is the authorized role and does not remove effectful timing; H therefore also requires the same verified postmaster (start time and system identity), the same host and PID namespace, the current role and authority of the target, and a narrowly scoped host mechanism, and its tests verify rejection on a wrong identity, a stale observation, an exited process and an unavailable host or permission, with unrelated subjects' liveness preserved. Option **N** is viable only as a bounded cooperative drain with an explicit fail-closed outcome when a target does not exit (§6.12 N-3). Option **S** keeps native signalling uncertainty and needs its own Owner risk decision.

### 6.14 Scenario, anchor and deadline table (r9; authoritative for §6.3, §7 and §12)

| Scenario | Starts with (anchor) | Sweep W-R7-S | Final fence W-R7-F + compare-and-set C | Deadlines | Separate bound kept |
|---|---|---|---|---|---|
| Initial activation | creation GT acknowledged: t_V, x_5 (and E-lsn, option W) | none | W-R7-F anchored at the first observation after t_V (earlier-secret probe omitted); C *(r11: C-1 to C-10 with C-6b, C-12 and C-13; C-11 with option W)* | D_F from the creation GT | E18 R8 (a)–(c) |
| Normal rotation | R1 (a) `NOLOGIN` GT acknowledged: t_N, x_N (E-lsn) | none as W-R7-S (R2–R4 as accepted, R4 terminations as guarded signals) | R5 GT (E-row = x_N): t_V, x_5; R6; W-R7-F anchored after t_V; C | D_F from the R5 GT | E18 R8 (a)–(c) |
| Emergency sweep (unknown outcome, F-3) | quarantine; primary and exact LOGIN identity verified; immediate-disable `NOLOGIN` GT: new t_N, x_N, new E-lsn | W-R7-S anchored at the first observation after t_N; two counted checks | after the sweep: R5 GT with a new generation, R6, W-R7-F, C | D_S from the `NOLOGIN` GT, then D_F from the R5 GT | E18 R8 (a)–(c) |
| Final fence only (pre-commit failure, F-1/F-2) | the failed run's state; F-2 `NOLOGIN` GT if enablement was possible | none if the LOGIN was never enabled by this run; otherwise as the emergency sweep | new R5 GT, R6, W-R7-F, C | new D_F | E18 R8 (a)–(c) |
| Interrupted recovery (a failure inside the sweep or the fence) | the last verified t_N; each return to `NOLOGIN` replaces it | repeated W-R7-S with a new first observation and a new D_S | each new R5 replaces t_V, x_5, E-ver and S and voids earlier observations | one D_S and one D_F per attempt, each recorded | E18 R8 (a)–(c) |

Every conflicting single-anchor sentence in §6.3 (copied exactly from A1 r3) is read through this table: the anchor is t_N for a sweep and t_V for a final fence (as §6.3's last bullet already states). In §12, R-r is updated in both **stimulus** and **result**, and R-l, R-o, T45 and the amended T47 map follow this table (§12, r9 rows).

### 6.15 r10 corrections (normative; S10 delta review of r9, findings R9-N1 to R9-N6)

**Precedence (r10, R9-N4).** The rule label "W-R7 r8" used in §6 and §12 denotes the §6 rule **as corrected by §6.13, §6.14 and §6.15**. Where any earlier text of §4.3, §6, §7, §8, §11, §12 or §15 conflicts with §6.15, §6.15 governs; where it conflicts with §6.13 or §6.14, those govern as before. The copied blocks (§4.1, §6.3, §8.1) stay byte-identical (§13.1) and are read through §6.14 and §6.15; they are not edited.

**(a) Walsender exclusion (R9-N1).** r9 said C-6 checks `NOREPLICATION`; C-6 compares memberships only. r10 records the attribute in E-attr (§6.1) and checks it in **C-6b** (§6.6). A walsender authenticates through the same startup path but is admitted only for a role with `REPLICATION` (or a superuser); with the LOGIN `NOREPLICATION` at every GT, no walsender can be a session of the LOGIN. Tests: IL-35 (the attribute set by an out-of-procedure `ALTER ROLE … REPLICATION` between GTs: GT-4 and C-6b refuse), NC-W7-22 (a C without C-6b must then pass IL-35 wrongly).

**(b) Worker profile (R9-N2; replaces the worker sentence of §6.13 (b)).** `max_parallel_workers`, `max_parallel_workers_per_gather` and `max_parallel_maintenance_workers` have context `user` in PostgreSQL 16.16 (disposable run `wr7-exp5`), so a server-wide value of `max_parallel_workers` cannot prohibit parallel workers: any session may raise it. The enforceable profile is **`max_worker_processes` = 0** with **`max_logical_replication_workers` = 0**, both `postmaster` parameters that change only at server start: no background-worker slot exists, so no parallel worker, logical-replication worker or extension background worker can start. In `wr7-exp5` a session that set `max_parallel_workers` = 8, `max_parallel_workers_per_gather` = 4 and `debug_parallel_query` = on got `Workers Launched: 0` on such a server, against `Workers Launched: 1` on the default server. That is one query shape, not a source proof; the REL_16_16 `bgworker.c` / `parallel.c` check that dynamic registration fails without a free slot remains **open** (§10.4). The profile is recorded at E (E-wprof) and compared at every GT (GT-4) and at C (**C-13**); a change voids the epoch (§6.1). Invalidation events: a server restart (also E-inc), any change of a recorded setting or of `pending_restart`, an extension install or upgrade, and any `background worker` or `parallel worker` row. Tests: IL-36 (a server whose `max_worker_processes` > 0, or a `background worker` row present: C-13 refuses), NC-W7-23 (a C without C-13 must then pass IL-36 wrongly). Availability consequence: §15.1.

**(c) Exact deadline boundary (finding 3).** For every phase deadline D (D_S, D_F) and the monotonic operator clock now: an observation, statement, signal or GT step **counts only if it ends strictly before D** (end < D); one that ends at D or later is failed, whatever its result. **"D passes"** in §6.3 (vii) means now ≥ D. No observation, statement or signal is **started** at or after D. For R8 (a): if `COMMIT` was sent before D_F and its acknowledgement arrives at or after D_F, or never, the outcome is **unknown** (F-0) and F-3 applies; a late acknowledgement is never a success. Tests: IL-33 (defined in §11).

**(d) WAL evidence fields (R9-N5).** E-walcfg (§6.1) is the WAL configuration and retention identity that W-3c and W-3d say are recorded; C-11 compares it and uses the target T *(r12: the locked insertion frontier of §6.16 (a), flushed before the scans; r10's "never the insert position" meant a position read outside the lock)*.

**(e) Option H binding (finding 5).** H-0 and the extended H-2 (§6.10) bind the signal to the verified host, PID namespace and postmaster and to the observation that selected the pid (`backend_start`). Rejection tests: IL-38 (wrong postmaster: `pg_postmaster_start_time()` differs from E-inc), IL-39 (stale observation: same pid, different `backend_start`), IL-40 (the process exits after H-3: `ESRCH`, nothing else signalled), IL-41 (host mechanism or permission unavailable: no signal, observation failed); each with an unrelated subject's session that must survive.

**(f) Restated safety statements (R9-N4).** §8.1 point 8, second bullet, and §8.5 (option W) are restated in §8.6; the restatement governs.

### 6.16 r12 corrections (normative; S10 consolidated independent technical review, findings S10-W7-01 to S10-W7-05)

**Precedence (r12).** The rule label "W-R7 r8" used in §6 and §12 denotes the §6 rule **as corrected by §6.13, §6.14, §6.15 and §6.16**. Where any earlier text of §4.3, §5, §6, §7, §8, §11, §12 or §15 conflicts with §6.16, §6.16 governs, also over §6.13 to §6.15. The copied blocks (§4.1, §6.3, §8.1) stay byte-identical (§13.1) and are read through §6.14 to §6.16.

**(a) Locked insertion frontier (S10-W7-01).**
- **Target.** Inside the compare-and-set GT, after GT-2 (the lock is granted) and before W-3 and W-3b, the operator captures **once** T = `pg_current_wal_insert_lsn()` (W-3c as corrected).
- **Why the insertion frontier.** A logical tuple write to a member of K (P16 kind (1)) needs `ROW EXCLUSIVE` on the catalog, and a rewrite (kinds (2), (3)) needs `ACCESS EXCLUSIVE`; both conflict with GT-2's `SHARE ROW EXCLUSIVE`. When the lock is granted, every such writer that started earlier has therefore ended (committed or aborted), and all its records, its commit or abort record included, were **inserted** before the lock was granted, so before T. They need not have been **flushed**: a transaction that commits with `synchronous_commit = off`, or aborts, does not wait for its WAL flush (PostgreSQL 16 documentation, asynchronous commit). r11's T = `pg_current_wal_flush_lsn()` could lie before such records, and the range [E-lsn, T) would then be complete, readable and clean while omitting them. After the lock, no such writer can write K until C ends (P10). The only records that can still reach K after T are the nontransactional allowlisted classes of W-3, and those never prove a logical change (W-3a).
- **Flush and coverage.** The operator then waits until `pg_current_wal_flush_lsn()` ≥ T. It polls and issues no write of its own to force the flush. The wait is bounded by the whole-GT deadline (GT-3a) and by a bound fixed by C-PROV. Only then does it require W-3c's coverage evidence for the whole range [E-lsn, T), for **both** W-3 and W-3b: every WAL file from E-lsn's segment through T's segment present and readable on the recorded timeline and identity, and each scan reaching T (its last record ends at or after T). *(r13, S11-W7-01: "each scan reaching T" is replaced by §6.17 (a). The block scan W-3 has no row for a record without a block reference, so its last row need not reach T; coverage comes from W-3b's complete record stream, with W-3 reconciled against it.)* Any of these **quarantines** the run (F-2, F-5): a wait that times out, a gap, an unreadable file, a timeline or identity change, or a scan that stops short of T. Nothing is accepted from a partial range.
- **What stays uncovered.** The interval from T to the commit of C is not covered by WAL; it is covered by the lock (P10) and PR-1a, as W-3c states.
- **Not weakened.** The full closure K (W-2), the allowlist (W-3), the records-level scan (W-3b) and the decoder rule W-3d all stay as they are; conservative rejection (W-3d (ii)) applies until a structured decoder is qualified.
- **Tests.** IL-42 and NC-W7-24 (§11).

**(b) Authoritative C-PROV admission epoch (S10-W7-02).**
- **What the database cannot show.** The review reads REL_16_16 as follows: a backend's `pg_stat_activity` entry is published by `pgstat_bestart` (`backend_status.c` line 345), called from `InitPostgres` (`postinit.c` lines 862, 915 and 1237) only after authentication and the startup role checks. Until then the startup has no row. The view's role columns report the session identity (`pgstatfuncs.c` lines 343–344), not another session's current role after `SET ROLE`, nor any other effective authority. These line citations are the review's; the author's re-reading of them in the pinned REL_16_16 source is **open** (§10.4). *(r13, S11-W7-04: the three files are among the hashed copies of §1; the author has re-read the cited lines there, and each is as cited, §6.17 (d). The S11 review verified the same lines independently.)* On that reading, B-0, C-8 and C-12 cannot use the database to enumerate startups in progress or to prove what authority another session holds. The assumption of r9's "B-0 extended" (§6.13 (b)) and of IL-27, a row with a null `usesysid` for a held authentication, is withdrawn.
- **AE-1 Admission close.** Before B-0, C-PROV's admission controller closes admission for every identity except the admissions G-ADM lists. The controller is the authenticated network path to the primary (PR-3) together with the server's host-based admission rules, which it controls. It records the closing time and attests, with a complete audit, that admission stayed closed for the whole epoch apart from G-ADM's admissions (PR-1b).
- **AE-2 Drain.** After AE-1 the controller attests a drain. Every server child process that is a backend must correspond one-to-one to a published `pg_stat_activity` row (`pid`, `backend_start`). The children are enumerated host-side, under C-PROV custody as for PR-6. A backend process with no published row is an **unpublished startup**: it blocks the drain until it has ended. B-0 records Q only after the drain is attested, so Q is then the complete session population.
- **AE-3 Unknown authority refuses.** Another session's current or effective authority is **unknown** unless positive evidence bounds it. There are two kinds of evidence: complete history showing that its session user had no route to the LOGIN (B-H, §6.11), or the end of the session (B-S). Unknown authority never counts as harmless: C-12 refuses while any such session lives.
- **G-ADM Admission gate.** During the admission epoch the controller admits exactly the following, and nothing else:
  - (1) the run's own operator session (one; PR-1a);
  - (2) the run's **recorded retirement probes** of §6.3 (ii). Each is a start-up of the LOGIN identity from the operator's probe client, limited to the probe pairs the run records: after t_V, and again after the second counted check, immediately before R8 (a). Each probe is logged with its time and outcome.

  The service's connections are not admitted: the LOGIN is `NOLOGIN` throughout, and the service waits. A probe that reaches the exchange and is refused (`28P01`, `28000`) creates no session. A probe that unexpectedly opens one is a backend of the LOGIN, handled by W-R7-F and C-9. G-ADM resolves r11's conflict between the operator-only admission of B-S by restart (§6.13 (b)) and the probes that §6.3 (ii) requires before C.
- **C-12 recheck.** Inside the compare-and-set GT, C-12 also requires the controller's attestation that the admission epoch has been continuous from AE-1 to C, with only G-ADM's admissions. The attestation must be bound to the server identity of E-inc (system identifier and postmaster start). A missing attestation, a gap, or one that names another server fails C-12. After C the epoch ends, and R8 (b) and (c) follow as accepted; admission reopens for the service only through the accepted R8 sequence.
- **Old primary and the authenticated admission boundary.** An admission epoch does not carry from one server to another. A promotion, restore or failover changes E-inc and voids the run (GT-4, C-1). The epoch must then be re-established on the authenticated primary (PB-2) by a new run.
- **In place.** §6.11 B-0, §6.13 (b) "B-0 extended" and "B-S by restart", and IL-27 read through AE-1 to AE-3 and G-ADM.
- **Status.** The admission controller and the drain are C-PROV mechanisms. They are specified here, not established (PR-1b, PR-3, PR-6).
- **Tests.** IL-27 (corrected), IL-43 to IL-46 and NC-W7-25.

**(c) Recovery ownership (S10-W7-03).**
- **GT-4a.** It applies in every GT (§6.2), including F-2's emergency `NOLOGIN` GT and F-3's immediate-disable GT. After GT-2 and before any change, the operator reads the authoritative ledger entry for the binding and requires two things:
  - (1) this run still owns the entry: its ownership token is the current one;
  - (2) no generation newer than the run's n + 1, and no newer run, is recorded.
- **Why GT-4a is enough.** A newer run takes ownership by a compare-and-set on the ledger entry's version, and records its generation before its R5 GT (PR-2a). Its R5 and its compare-and-set C are GTs, so they serialize behind any GT that holds the lock (P10). So a GT that holds the lock and passes (1) and (2) is ordered before any enablement of a newer generation. GT-4a is re-read in each GT, never cached.
- **A stale run.** A run that fails GT-4a issues no mutation, the emergency disable included, and records `R8_refused` in its run log; recovery belongs to the current owner. If no current owner can be established (the ledger is unreadable, or its ownership is unknown), the binding stays **quarantined**, and no run mutates it until C-PROV re-establishes ownership.
- **Identity is not ownership.** The exact identity check (OID, name, creation incarnation) of F-2 stays required.
- **In place.** GT-4 (§6.2), F-2 and F-4 (§6.7) and IL-31 read with GT-4a.
- **Tests.** IL-31 (b) and NC-W7-26.

**(d) Standalone predicate tests and full-flow controls (S10-W7-04).**
- **Two kinds of test.**
  - A **standalone predicate test** runs one check's statement alone against a fixture and a recorded E (or a recorded closure), outside the procedure. It proves the predicate.
  - A **full-flow control** runs the whole procedure. It proves that the procedure refuses, and it names every check that can refuse.

  In a full flow, an overlap is recorded as redundancy, never as isolation. No control asserts a wrong R8 (a) where another check, or the recording of E itself, refuses first.
- **C-4, C-6 and C-7** compare the same fields as GT-4 at C, so they are not isolated in a full run: they are unit predicates only (§11 table corrected).
- **C-6b and C-13.** §6.1 requires the LOGIN's `rolreplication` to be false, and the C-PROV worker profile to hold, when E is recorded. So IL-35 (c) and the server-profile variant of IL-36 are refused at E recording, before C. NC-W7-22 and NC-W7-23 are standalone predicate tests, each with a full-flow refusal control.
- **W-2.** The members of K are mapped shared relations (W-2), so a rewrite of any of them in a full run also writes a `RelMap` record, which W-3b fails. NC-W7-17 is therefore a standalone predicate test on an independent WAL fixture, and IL-21 and NC-W7-17b are combined controls.

**(e) U03-T47 bindings (S10-W7-05).** Every §11 row now names its binding in the last column. The eight rows that had none are bound as follows:

| Row | U03-T47 binding | What the binding covers |
|---|---|---|
| IL-12, IL-22, IL-26 | R-h | A failed GT bound: no `ACTIVE` record, binding disabled; plus the E18 GT bound in T45 |
| IL-15 | R-l and R-r stimulus (4) | An unresolved startup at the deadline |
| IL-16 | R-h | A probe refused before the exchange is not evidence |
| IL-17 | R-r (1) | Initial activation |
| IL-18 | R-r (2) | Clean rotation; positive control |
| IL-19 | R-s (8) | WAL range unavailable: fail closed |

The new rows are bound as follows: IL-42 to R-s (8); IL-43, IL-44 and IL-46 to R-s (9); IL-45 to R-s (5).

These bindings add T45 cases to existing T47 rows; they change no accepted row's stimulus or result. All 62 rows keep their accepted semantics, except for the R-l, R-o and R-r deltas and the new R-s row that §12 states. The per-row semantic verification of all 62 stays open for the independent review.

**(f) What r12 does not change.** PB-1, PB-2 and PB-3 stay unsatisfied. A1-core and IDX-1 are untouched, and so are the copied blocks. r12 adds no runtime implementation, no C-PROV and no operator procedure.

### 6.17 r13 corrections (normative; S11 consolidated independent delta review, findings S11-W7-01 to S11-W7-04)

**Precedence (r13).** The rule label "W-R7 r8" used in §6 and §12 denotes the §6 rule **as corrected by §6.13 to §6.17**. Where any earlier text of §4.3, §5, §6, §7, §8, §11, §12 or §15 conflicts with §6.17, §6.17 governs, also over §6.13 to §6.16. The copied blocks (§4.1, §6.3, §8.1) stay byte-identical (§13.1) and are read through §6.14 to §6.17.

**(a) WAL coverage from the complete record stream (S11-W7-01).**
- **The defect.** §6.16 (a) required both W-3 and W-3b to reach T. `pg_get_wal_block_info` returns one row per block reference, so a record without a block reference has no row. The `Transaction` `COMMIT` or `ABORT` record that ends every writing transaction is such a record (PostgreSQL 16 documentation, pg_walinspect; observed in the disposable run `wr7-exp6`, §10.6). A complete, readable and clean range whose last record is one of them therefore failed r12's predicate indefinitely, whatever the flush.
- **Coverage (replaces "each scan reaching T").** After the flush wait of §6.16 (a), coverage of [E-lsn, T) is established from W-3b's complete record stream, `pg_get_wal_records_info(E-lsn, T)`, and from nothing else. It holds only if all four of these hold:
  - (1) the WAL files condition of W-3c holds: every file present and readable, on the same timeline and identity;
  - (2) the stream is contiguous: ordered by `start_lsn`, its first record starts at E-lsn, or at the first record boundary after it when E-lsn falls on a page header, and each later record's `prev_lsn` equals the `start_lsn` of the record before it;
  - (3) the stream reaches T: its last record's `end_lsn` is at least T. If the last record ends exactly at a page boundary and T lies just past that page's header, the stream counts as reaching T only under the boundary rule of a qualified decoder (W-3d (i)). Until such a decoder is qualified, that run quarantines: an availability cost, never an acceptance;
  - (4) *(r14, S12-W7-01: replaces r13's record-identity rule)* the block projection reconciles **reference by reference**. Each record of the stream is identified by (`start_lsn`, `end_lsn`, `resource_manager`, `record_type`), and for each:
    - its **named references** are the multiset of (`block_id`, `reltablespace`, `reldatabase`, `relfilenode`, fork, block) that its `block_ref` names, one per `blkref #` entry. A `block_ref` whose entries cannot all be parsed into that tuple fails closed;
    - its **projected references** are the multiset of the same tuple over the W-3 rows of that record;
    - the two multisets are **equal in both directions**: no named reference is missing from W-3, no W-3 row carries a reference that the record does not name, and no `block_id` appears more often on one side than on the other. A record without block references has an empty multiset on both sides;
    - no W-3 row belongs to a record that is not in the stream;
    - any inequality quarantines the run (F-2, F-5). This covers a whole record missing from W-3; one reference of a multi-block record missing (the within-record omission that r13's rule accepted, because the record's identity was present and every returned row's identity was named); a projected reference that the record does not name; and a W-3 row of a record outside the stream;
    - the `block_ref` rendering that this rule parses must be checked against REL_16_16 `XLogRecGetBlockRefInfo` and `pg_walinspect` before the test plan is accepted. That check is open (§10.4); `wr7-exp7` measured the rendering on the pinned image (§10.7).
- **Equivalent route.** A structured decoder qualified under W-3d (i), which decodes every record of the stream from the same bytes, block references included, satisfies (4) in its place *(r14: only if it shows every named reference of every record, so that the same within-record omission is detected)*. Until one is qualified, (4) applies.
- **What does not change.** These stay as they are: W-3's check of every block reference in K, the allowlist, W-3b's record classes, the closure comparison W-2, W-3d (ii), and the quarantine on any coverage failure. A record without block references stays subject to W-3b's record-class checks (`RelMap`, global `Storage`, `Heap2` `NEW_CID` and `REWRITE`). It is never evidence of a write to K in W-3, and its presence is not a coverage failure.
- **Tests.** IL-47 to IL-49, NC-W7-27 and NC-W7-28 (§11). *(r14)* Also IL-48 (b), a within-record omission, and IL-48 (c), a foreign K reference; IL-47's clean `COMMIT` tail stays the positive control; NC-W7-27 runs against r13's rule. IL-42 and NC-W7-24 are restated in (b).

**(b) Control isolation under G-ADM (S11-W7-02).**
- **Why r12's foreign-write controls did not isolate.** During the admission epoch, G-ADM does not admit a foreign superuser session. One that predates AE-1 is refused by C-8 (another superuser session) and by AE-3 / C-12. A foreign `pg_auth_members` write that changes a membership of the LOGIN is also refused by GT-4 and C-6 (E-mem). So in a full flow, r12's IL-42 could be refused by an earlier, unrelated check even with the WAL target weakened, and NC-W7-24 could pass for the wrong reason.
- **Guard inventory (r14, S12-W7-02).** Apart from C-11, the following guards can refuse a run because of a foreign session or a foreign catalog write. Every control below accounts for each of them:
  - **G-ADM** with AE-1: a start-up that is not a listed admission is refused before the exchange, and the refusal is in the controller's audit;
  - **the C-12 admission attestation** (§6.16 (b)): it fails if the audit shows any admission other than G-ADM's during the epoch;
  - **AE-2** (drain): an unpublished startup blocks B-0;
  - **AE-3**, under the route in force: under B-H, a session whose authority the complete history does not bound makes C-12 refuse while it lives; under B-S, every member of Q that is not the LOGIN must have ended before C;
  - **B-0a**: a superuser or approved-operator session in Q fails the first GT;
  - **PR-1a**: C-PROV's bar on any superuser session other than the run's own, from the first GT to C (§5);
  - **GT-4 and C-7 on E-adm**: a role that is not an approved operator identity and is a superuser, has `CREATEROLE`, or holds `ADMIN OPTION` on the LOGIN or on a group in E-mem fails PR-1's check in the run's first GT if it exists when E is recorded (§5: every GT checks PR-1 with the C-6 and C-7 predicates) *(r15)*, and otherwise fails the comparison at the next GT and at C;
  - **GT-4 and C-6 on E-mem**, and **GT-4 on E-row, E-attr and E-wprof**;
  - **C-8**, for a superuser, operator or dropped-role session alive at C, and **C-9**, for a LOGIN backend at C.
- **Two kinds of control (r14; replaces r13's "rule for every WAL-witness control").**
  - (i) **Predicate fixture.** A standalone predicate test (§6.16 (d)) on an independent disposable cluster. The harness itself writes the foreign records before the lock, records E-lsn, X, K and T as the witness would, and runs C-11 alone. The foreign write **preserves E-mem and every GT-4 field**: it grants a membership between two unrelated synthetic roles and revokes it again (two committed transactions), or it writes and aborts. The aborted variant is required. The fixture asserts only C-11's verdict, for the unweakened and the weakened witness, and claims nothing about a run.
  - (ii) **Full-flow control.** It runs the whole procedure and names its **writer**: role, attributes, memberships, `ADMIN OPTION`s, and when its session starts and ends. *(r15, S12-W7-02: r14 asked for "the set of checks that refused", which a run cannot produce: the first refusal aborts its GT.)* It lists the guards **in the order the run meets them**:
    - AE-1 and G-ADM, for the whole epoch;
    - AE-2, then B-0 and B-0a;
    - in each GT, GT-4a and GT-4, with PR-1's check (§5);
    - the counted checks;
    - in C, C-1 to C-13 in the order of §6.6.

    It states the **first actual refusal**: the first guard in that order that fails. That guard aborts its GT (§6.6, §6.7), so no later guard runs in that run, and the run ends with no R8 (a) and no `ACTIVE` record (F-1, F-2). From the run log, the harness asserts three things: every guard before the first refusal ran and passed; the first refusal is the stated one; nothing after it ran.
    - **Never asserted of a run.** No control asserts that a guard ran, passed or refused after the first refusal of the same run. The verdict of such a guard on the same state is a **counterfactual**. It comes only from the guard's predicate fixture (i), or from a weakened run of the same control, in which the earlier refusal is the target weakening and the guard therefore actually runs.
    - A full-flow control is an **isolation control** for a check when that check is the first actual refusal, the writer itself keeps every earlier guard from firing, and there is no collateral bypass. Where no writer can do that, it is a **refusal control**: it states its first actual refusal and claims no isolation.
  - (iii) **Target weakening and collateral bypass (r15).** They are different things:
    - The **target weakening** of a negative control is the single check that the control removes or weakens in the harness, or the stated pair of a combined control. It is the control's subject (NC-W7-1 to NC-W7-28), never a bypass.
    - A **collateral bypass** disables, in the harness only, a guard other than the target, so that a writer that the guard would refuse can reach the server. It is allowed only for a **second session of an approved operator identity**. That covers two groups:
      - the PB-1 residual of IL-6 to IL-8 (F2), and the controls that reuse its writer (IL-21, IL-25, NC-W7-20);
      - the overlap controls whose second actor is a second operator run inside the first run's admission epoch (IL-9, IL-28, IL-31 (b) and (c), NC-W7-26).

      Its list is always {G-ADM (1) together with PR-1a, which it enforces; the C-12 admission-epoch attestation item}. The control states which guards on that list its run would otherwise meet. The harness asserts that every guard not on the list ran and passed up to the first actual refusal.
    - Neither exists in a deliverable: a normal guard is never weakened, and an operator procedure never runs with either.
    - **Void.** In the weakened run of a negative control, the wrong R8 (a) is asserted only when every guard other than the target actually runs and passes. If any guard that is neither the target nor on the control's bypass list refuses, the control is **void**: it is repaired, not counted.
- **IL-42 and NC-W7-24 (restated, r14).**
  - **Writer.** An ordinary synthetic role W: no `SUPERUSER`, no `CREATEROLE`, no `REPLICATION`, not an approved identity, and no membership route to the LOGIN at any time. W holds `ADMIN OPTION` only on two unrelated synthetic roles, U1 and U2, neither of them in E-mem. W's session starts before AE-1 and is published before the drain.
  - **Write.** Inside the epoch, after E-lsn and before the C GT's lock, W grants U1 to U2 and revokes it again: two committed transactions with `synchronous_commit = off`. In the variant, W grants and rolls back. Under B-S, W's session then ends before C. Under B-H it may stay, because its history shows no route to the LOGIN.
  - **Guards, in the run's order** *(r15, S12-W7-02: r14 said that every guard except C-11 "runs and passes", which C-12 and C-13 cannot do once C-11 has aborted the GT)*:
    - AE-1 and G-ADM, for the whole epoch: the controller admits nothing, because W's session predates AE-1;
    - AE-2: W's session is published, so the drain is attested;
    - B-0 and B-0a: W is in Q and is neither a superuser nor an operator identity;
    - in each GT, GT-4a, GT-4 and PR-1's check: E-mem, E-adm and every other GT-4 field are unchanged, because W's `ADMIN OPTION` is on roles outside E-mem. Under PR-1a, no superuser session other than the run's own is started;
    - the counted checks of W-R7-F;
    - in C, C-1 to C-10 with C-6b pass. C-8 passes because W is neither a superuser nor an operator, and C-9 because there is no backend of the LOGIN.

    The **first actual refusal** is C-11. It aborts C, so C-12 and C-13 do not run, and the run ends with no R8 (a) and no `ACTIVE` record. IL-42 is an isolation control for C-11 with no collateral bypass. AE-3 and the C-12 admission attestation are evaluated only as counterfactuals, in two ways. Their predicates run on the same audit and session state: under B-H, W's authority is bounded; under B-S, W's session has ended; and the audit shows only G-ADM's admissions. And they actually run in NC-W7-24's weakened run, where C-11 passes.
  - **Expected.**
    - Unweakened (the r14 witness). T is the insertion frontier, captured once after the lock, and C-11 waits within its bound until the flush position is at least T. W-3 then finds W's foreign write in both variants (committed with `synchronous_commit = off`, and rolled back), and C-11 refuses. If the flush does not reach T within the bound, the run quarantines (F-2, F-5). That too is a refusal, never an acceptance.
    - Weakened (NC-W7-24: T = the flush position). C-11 passes. C-12 and C-13 must then actually run and pass; the run reaches R8 (a) wrongly, and the suite fails. If C-12 or C-13 refuses, the control is void ((iii) above).
    - Predicate fixture (i): the r14 witness fails C-11 on both variants, and the weakened witness passes them.
- **IL-6, IL-7 and IL-8 (restated, r14).** A write that changes membership **in** the LOGIN (IL-6, IL-8), or that creates a privileged role (IL-7), needs `SUPERUSER`, `CREATEROLE` or `ADMIN OPTION` on the LOGIN. Every such writer is either in E-adm or a superuser, so the authority guards fire on it. Each case therefore runs three ways:
  - (P) **Predicate fixture.** The grant and the revoke net to the recorded E-mem, so the GT-4 and C-6 predicates pass on their own: in the baseline the write is **not detected** (PB-1). C-11 fails. *(r15)* This is the only sense in which the baseline "does not detect" the write: it is a statement about the catalog predicates on a fixture, not about a run.
  - (F1) **Refusal control, non-approved writer.** *(r15: restated in the run's order. r14 named GT-4 at the next GT, then C-7 and C-11, which the run does not reach.)* The writer W1 is not an approved identity. It holds `ADMIN OPTION` on the LOGIN (IL-6, IL-8) or has `CREATEROLE` (IL-7), or it is a superuser.
    - G-ADM refuses before the exchange any W1 session that starts after AE-1, so a W1 session that reaches the server predates AE-1. W1's authority then also predates the run's first GT, and that GT fails PR-1's check (§5): E-mem holds a row with the LOGIN as `roleid`, or E-adm holds a non-approved identity. A superuser W1 in Q also fails B-0a there.
    - **First actual refusal:** G-ADM at W1's admission, or the run's first GT. No epoch is established, W1 makes no write inside one, and the run ends with no R8 (a) and no `ACTIVE` record. C-7 and C-11 do not run; their verdict on W1's writes comes only from (P) and from their unit predicates. No isolation is claimed.
  - (F2) **The PB-1 residual.** *(r15: writer, order, guards and bypass stated in full.)* The writer is a second session S2 of an approved operator identity O. It is the only writer that the database guards cannot refuse by its identity, because O is in the recorded E-adm and is approved.
    - **Collateral bypass (harness only)** ((iii) above): {G-ADM (1) together with PR-1a, which it enforces, so that one more session of O is admitted after AE-1; the C-12 admission-epoch attestation item, whose audit would show that admission}. r14's list omitted PR-1a, which on its own forbids S2 from the run's first GT to C (§5).
    - **Order.**
      - (1) AE-1, AE-2, B-0 and the run's first GT pass as usual.
      - (2) After that GT's acknowledgement and before the next GT, the harness opens S2 under the bypass.
      - (3) S2 makes the case's net-zero write, as two committed transactions (variant: `synchronous_commit = off`). For IL-6 and IL-8, it grants the LOGIN to a synthetic role U and revokes it again. For IL-7, it creates a privileged synthetic role and drops it again.
      - (4) S2 ends, and the harness verifies that its (`pid`, `backend_start`) is gone before the next GT.
      - (5) The run continues to C.
    - **Guards passed before C:** GT-4a, GT-4 and PR-1's check at every later GT (the write nets to the recorded E-mem and E-adm, and O is in E-adm); the counted checks; and in C, C-1 to C-10 with C-6b. C-8 passes because S2 has ended, and C-9 because there is no backend of the LOGIN.
    - **Baseline: no refusal.** C-12's boundary item passes: under B-H, or under B-S with every Q member that is not the LOGIN ended. Its attestation item is bypassed, and C-13 passes. The run reaches R8 (a). This is the documented PB-1 residual, and it exists **only under the bypass**. With PR-1a and G-ADM in force, S2 is refused at admission, and the run cannot reach R8 (a) through it. Only C-PROV excludes S2 (G-ADM, AE-1's audit, PR-1a and PR-2 custody).
    - **Option W: the first actual refusal is C-11.** W-3 finds S2's writes, whose transaction ids are not in X. C-12 and C-13 do not run.
  - **IL-8's survivor (r15).** U is an ordinary synthetic role: no `SUPERUSER`, `CREATEROLE` or `REPLICATION`, not an approved identity, and no route to the LOGIN before E-lsn. Its session starts before AE-1, is published, and is in Q. Between steps (3) and (4) of (F2), while the grant exists, the session runs `SET ROLE` to the LOGIN, and it stays alive through C. r14 said that this session was admitted under the bypass; it predates AE-1 and needs no admission.
    - Under **B-H**, the complete history to E-lsn shows no route for U, so AE-3 and C-12's boundary item pass. B-0a and C-8 pass because U is neither a superuser nor an operator, and C-9 passes because the session reports U (P15). Baseline under the (F2) bypass: R8 (a), with the survivor acting as the LOGIN (the PB-1 residual). Option W: the first actual refusal is C-11.
    - Under **B-S**, U's session is a Q member that has not ended. The baseline's first actual refusal is then C-12's boundary item; with option W it is C-11, which precedes C-12. Under B-S, IL-8 (F2) is a refusal control.
    - IL-8's (P) adds the C-9 predicate on the survivor state. It passes, because the session reports U (P15).
- **NC-W7-16 and NC-W7-20 (restated, r14).** Each is a predicate fixture (i) and a full-flow control.
  - NC-W7-16 uses IL-42's writer with the aborted variant and no bypass. The weakened witness, which ignores aborted transactions, reaches R8 (a) wrongly. *(r15)* In the unweakened run, the first actual refusal is C-11. The weakened run asserts the wrong R8 (a) only if C-12 and C-13 then actually run and pass; otherwise it is void.
  - NC-W7-20 needs a relation-file replacement of a role catalog (two `VACUUM FULL` runs of `pg_authid`), which only a superuser can make. Its full-flow control therefore uses IL-6 (F2)'s bypass, with the writer ending before C. It stays a combined control (W-3b with W-2), and so does IL-21. *(r15)* Its writer is IL-6 (F2)'s S2, with the full (F2) bypass list, PR-1a included. A non-approved superuser writer would be refused first: at admission by G-ADM, or at the run's first GT (PR-1, B-0a).
- **NC-W7-25 (restated, explicit order; r15: target weakening, held startup and boundary named).**
  - **Target weakening:** the drain AE-2 is removed. That is the control's subject, not a collateral bypass ((iii) above). No other guard is disabled. *(r14 called the removal "the only bypass".)*
  - **The held startup.** A startup of a synthetic role R0 of **known, unrelated authority**. R0 is an ordinary role: no `SUPERUSER`, `CREATEROLE` or `REPLICATION`, and not an approved identity. It holds no membership or `ADMIN OPTION` that reaches the LOGIN, and its complete history to E-lsn shows none. The run uses route **B-H**.
  - **Order.**
    - (1) Before AE-1, R0's startup is accepted and held before `pgstat_bestart`.
    - (2) AE-1 closes admission.
    - (3) B-0 records Q from `pg_stat_activity`, which has no row for the held startup.
    - (4) The startup stays held and unpublished through the counted checks and C.
    - (5) In C, C-1 to C-10 with C-6b pass; C-8 and C-9 see no row for the startup. With option W, C-11 passes, because R0 writes nothing. C-12 passes. Its admission-epoch attestation holds, because the startup was admitted before AE-1 and admission stayed closed afterwards. AE-3 has nothing to refuse: R0's authority is bounded by its history, and in any case the startup has no published session. C-13 passes.
  - **Expected.**
    - Unweakened: the **first actual refusal** is AE-2. The drain finds a backend process without a published row and is not attested while the startup is held. So B-0 is not recorded, the run makes no first GT, and there is no R8 (a) and no `ACTIVE` record.
    - Weakened: the run reaches R8 (a) wrongly while the startup is still held, and the suite fails.
    - **Void.** If any guard other than AE-2 refuses in (3) to (5), the control is void: it must be repaired, not counted. A B-S variant gives the same expectation, because the unpublished startup is not in Q and B-S's item does not see it. The control states which route it ran.
- **Ownership transfer (IL-31 (c); NC-W7-26 extended).** Two runs act on the same binding. While the stale run is between GTs, the newer run takes ledger ownership by compare-and-set, records its generation, and creates or rotates to a newer LOGIN generation. There are two forced orders:
  - (c1) The ownership compare-and-set completes before the stale run's next GT reads GT-4a. That GT refuses with no mutation, `NOLOGIN` included.
  - (c2) The stale GT reads GT-4a while it is still the owner and holds the lock first. The newer run's R5 and C serialize behind it (P10). The newer run's next GT detects the stale change through GT-4 (E-row) and refuses or recovers as the current owner.

  In neither order does the stale run change the newer generation's LOGIN state after its ownership has ended. NC-W7-26 runs (c1) with GT-4a removed: the emergency GT must then mutate the newer generation, and the harness detects it.
- **Not revived.** No control reasserts an isolation label withdrawn in §6.16 (d). No control asserts a wrong R8 (a) unless its writer, or its stated bypass, leaves no earlier refusal *(r14)*, and unless every guard other than the target then actually runs and passes in the weakened run *(r15)*.

**(c) U03-T47 semantic crosswalk (S11-W7-03).**
- **R-r replaced.** The accepted R-r (1) to (3) time three checks from the creation, R1 (a) and the R8 return, plus `authentication_timeout`. Under §6.14 the final fence is anchored at t_V and the sweep at t_N, and a check counts only under §6.3 (vi) or §6.4 (v), within its deadline (§6.15 (c)). r12 kept the accepted stimuli and results and only added items (4) to (6), so the row asserted both rules. §12 now **replaces** R-r's stimulus and result as a whole. *(r14, S12-W7-03: r13's replacement wrongly dropped the counted offset t_N + V_N, which §6.3 (vi) and §6.4 (v) require, and rejected an observation for the anchor it was "timed from". §12 replaces R-r again, phase by phase; see §6.18 (c).)*
- **R-s expanded.** §12 states R-s's expected results with the r12 and r13 cases:
  - item (5): the old-primary attestation (IL-45);
  - item (6): GT-4a, IL-31 (b) and IL-31 (c);
  - item (8): unflushed, unreadable or recycled WAL, a short record stream and an unreconciled projection (IL-19, IL-37, IL-42, IL-47 to IL-49);
  - item (9): the hidden startup, the authority-history gap and the positive G-ADM case (IL-27, IL-43, IL-44, IL-46).
- **62 rows.** §12.1 lists every T47 row with its W-R7 status. It is the author's mechanical crosswalk, not a semantic proof. The per-row semantic verification of all 62 rows stays with the independent review, and no W-R7-dependent test is accepted.

**(d) REL_16_16 source status (S11-W7-04, erratum).**
- **The erratum.** §10.4 (r12) said that `postinit.c`, `backend_status.c` and `pgstatfuncs.c` are not among the hashed copies of §1. That was wrong. All three are in §1, and all 16 copies match their §1 hashes (author re-check in S12; the S11 review verified the same independently).
- **The re-reading.** The author re-read the cited lines in those copies, and each is as §6.16 (b) cites it:
  - `postinit.c`: 862 (`StartTransactionCommand`), 915 (`PerformAuthentication`), 916 (`InitializeSessionUserId`) and 1237 (`pgstat_bestart`);
  - `backend_status.c`: 345 (`st_userid = GetSessionUserId()`) and 421–423 (the entry is published by copying it into shared memory);
  - `pgstatfuncs.c`: 343–344 (the view reports `st_userid`).
- **Still open.** The resource-manager WAL sources (W-3a), the worker-registration sources (`bgworker.c`, `parallel.c`) and the broader P9 qualification stay open; they are distinct from this admission-source reading.
- **Records.** §10.4 is corrected in place, and the immutable r12 report is not edited.

**(e) What r13 does not change.**
- PB-1, PB-2 and PB-3 stay unsatisfied; OD-W7-5 (a) keeps PB-2 before merge.
- A1-core, IDX-1, the copied blocks, the history and the Owner's OD-W7-1 to OD-W7-7 directions are untouched.
- r13 adds no runtime implementation, no C-PROV and no operator procedure.
- `wr7-exp6` is a disposable measurement of `pg_walinspect`, not a test of W-R7.

### 6.18 r14 corrections (S12 consolidated independent review, findings S12-W7-01 to S12-W7-03)

r14 edits the governing clauses in place. This section records those edits and gives one map. It adds no precedence rule: where two sentences of this text disagree, that is a defect to correct, not something settled by which section comes later.

**(a) Per-reference projection (S12-W7-01).** §6.17 (a) (4) now reconciles W-3 with the record stream reference by reference. For each record, the named and the projected reference multisets must be equal in both directions, and an unparsable `block_ref` fails closed. W-3c's annotation follows that rule. Tests: IL-48 (b) and (c), and NC-W7-27 (§11). Measured on the pinned image in `wr7-exp7` (§10.7).

**(b) Guard inventory and control kinds (S12-W7-02).** §6.17 (b) lists every guard that can refuse for a foreign session or write, and separates predicate fixtures from full-flow controls. Isolation is claimed only by the choice of writer; a bypass is allowed only for the PB-1 residual. IL-42, NC-W7-24, IL-6 to IL-8, NC-W7-16, NC-W7-20 and IL-21, together with the C-11 row of the per-check table in §11, follow it. *(r15, S12-W7-02 residual)* §6.6 now states the order of C's checks. §6.17 (b) states each control's first actual refusal, and separates target weakening from collateral bypass, limiting the bypass to a second approved-operator session. It also adds PR-1a to the (F2) bypass, restates (F1) as refused at or before the run's first GT, and names IL-8's survivor and NC-W7-25's held startup and boundary.

**(c) Counted offset by phase (S12-W7-03).** Every counted check of W-R7 is a conjunction. "Timed from" an anchor is only a label of the stimulus; it decides nothing.
- **t_N** is the server time of the LOGIN's latest effective transition to `NOLOGIN` before the phase: the creation GT for an initial activation, R1 (a) for a rotation, and F-3's immediate-disable GT after an unknown outcome.
- **V_N** is `authentication_timeout`, read in that transition's GT and verified to be in whole seconds (A1 r3; §6.4 (i)).
- An earlier t_N is void once a later return to `NOLOGIN` exists.

| Phase | Defines S | Counted check (all must hold) | Deadline | Then |
|---|---|---|---|---|
| W-R7-S (sweep) | S_N, at the first observation after t_N | The observation is valid under E (bracketing GTs with equal E, §6.4 (iii)); its A is read at t > t_N + V_N (§6.4 (v)); A has no row of the LOGIN; no member of S_N is unresolved; the observation ends strictly before D_S (§6.15 (c)) | D_S | Two consecutive counted checks, then R5 |
| W-R7-F (final fence) | S, at the first observation after t_V | The observation is valid under E; it comes after the observation that defined S; its A is read at t > t_N + V_N (§6.3 (vi), with this phase's t_N); A has no row of the LOGIN; no member of S is unresolved; it ends strictly before D_F | D_F | Two consecutive counted checks, the retirement probes (§6.3 (ii)), then C |

- **When the offset or the anchor decides.**
  - In a rotation, if t_V is later than t_N + V_N, every observation after t_V meets the offset. Otherwise, observations after t_V whose A is read at or before t_N + V_N do not count.
  - An initial activation has t_N = t_V (the creation GT), so the offset runs from the creation.
  - After an unknown outcome, the offset and the anchors are those of the new return to `NOLOGIN` and the new R5. An observation that meets them counts, whatever earlier anchor it is also later than. An observation that meets only an earlier anchor's offset does not count.
- **E guard** *(r15, S12-W7-03: r14 restarted counting with a fresh first observation, which read as a restart inside the same epoch)*. Suppose E changes between two observations through a change that this run did not make. Then every earlier observation and counted check is void (§6.1), and the GT that sees the change aborts at GT-4. The run refuses and recovers as §6.7 prescribes:
  - F-0 classifies the failure;
  - after a verified pre-commit failure comes F-1: no counted check, no R8 (a) and no `ACTIVE` record;
  - then F-2: on the authenticated primary, with the exact LOGIN identity and GT-4a verified, the emergency `NOLOGIN` GT, after which the epoch is closed. A run that fails GT-4a issues no mutation, the emergency `NOLOGIN` included; recovery stays with the current owner, or the binding stays quarantined.

  No observation, counted check or anchor of the closed epoch counts again. Counting restarts only in a **fresh trusted epoch** (§6.4 (vi)), with fresh anchors as §6.14 gives for the retry. For a final fence, that is a new R5 GT, a new t_V and a new S. For a sweep, it is a new first observation after the latest effective return to `NOLOGIN`, and so a new S_N.
- **Termination by option (R-e, R-l, R-o).** A LOGIN row in A is ended:
  - in the baseline and with option W, by a guarded signal (§6.5 (iii));
  - with option H, by the handle signal H-0 to H-4 (§6.10). No signal is sent on a binding mismatch, a stale `backend_start` or an unavailable host mechanism; the observation then fails;
  - with option N, by no signal at all. The service closes its connections and the operator waits (§6.12 N-1, N-2). The row stays unresolved until a later A no longer shows it, and a row still present at D_S or D_F makes the phase fail closed (N-3).
- **In §12.** R-r is replaced again, phase by phase, with before / equal / after stimuli; R-e, R-l and R-o become conditional on the selected option; and §12.1 re-reviews the 62 composed rows.

**(d) Topic map: one governing clause per topic.**

| Topic | Governing clause(s) after r14 | Corrected in place by r14 (and by r15, marked) |
|---|---|---|
| WAL coverage and projection | W-3c (target and coverage); §6.16 (a) (insertion frontier, flush wait); §6.17 (a) (1) to (4) | §6.17 (a) (4) (per-reference multisets); the W-3c annotation |
| Admission authority | §6.16 (b) (AE-1 to AE-3, G-ADM, C-12); PR-1a and PR-1b (§5) | §6.17 (b) (guard inventory); IL-6 to IL-8 and IL-42; the C-11 row of the per-check table. *r15:* PR-1's check in the first GT; the (F1) and (F2) order and bypass; IL-8's survivor; NC-W7-25's held startup |
| Recovery ownership | GT-4a (§6.2); §6.16 (c); F-2 and F-4 | None; no conflict found |
| Fencing and counted offsets | §6.3 (ii) to (vii), read through §6.4, §6.5 and the table in (c); §6.14 (anchors and deadlines); §6.15 (c) (the deadline boundary) | §12 R-r (offset restored), R-e, R-l and R-o. *r15:* §6.1, §6.4 (vi), the E guard of (c) and §12.2 (5): refusal and recovery, then a fresh trusted epoch |
| Negative-control isolation | §6.16 (d) (kinds of test); §6.17 (b) (guard inventory; isolation only by the choice of writer) | NC-W7-16, NC-W7-20, NC-W7-24 and NC-W7-27; the C-11 row of §11's isolation table. *r15:* §6.6 (the order of C); §6.17 (b) (ii) and (iii) (first actual refusal; target weakening and collateral bypass; the void rule); NC-W7-1 to NC-W7-12, NC-W7-25, and the C-8, C-9 and C-11 rows of §11's table |
| U03-T47 traceability | §12 (deltas); §12.1 (the 62-row crosswalk) | The §12 rows R-e, R-l, R-o and R-r; the "unchanged in wording" row, which named R-e and R-o although r9 and r14 amend them; the §12.1 groups. *r15:* R-s item (8); R-r's result (5); the U03-T45 and U03-T47 rows |
| Acceptance ordering | §14 (gate); §14.1 (design readiness, operational qualification and order) | §14.1 added |

**(e) What r14 does not change.**
- PB-1, PB-2 and PB-3 stay unsatisfied; OD-W7-5 (a) keeps PB-2 before merge.
- A1-core, IDX-1, the copied blocks (§4.1, §6.3, §8.1), the history and the Owner's OD-W7-1 to OD-W7-7 directions are untouched.
- r14 adds no runtime implementation, no C-PROV and no operator procedure.
- `wr7-exp7` is a disposable measurement of `pg_walinspect`, not a test of W-R7.

## 7. Recovery (OD-W7-2 (i)): the accepted order, with separate jobs

The accepted order is kept exactly: `NOLOGIN` at once (t_N) → repeated R7 = **recovery sweep W-R7-S** → R5 with a new generation → R6 → R7 = **final fence W-R7-F** → R8 (a) = **compare-and-set**.

| Case | Sweep (W-R7-S) | Final fence and compare-and-set | Deadlines |
|---|---|---|---|
| Initial activation | None: no generation was ever enabled | Creation GT gives t_V and x_5 (and E-lsn, option W); W-R7-F with the earlier-secret probe omitted; *(r11)* C-1 to C-10 with C-6b, C-12 and C-13 (C-11 with option W) | D_F from the creation GT |
| Normal rotation | None as W-R7-S: R1 (a) is a `NOLOGIN` GT (records x_N, and E-lsn with option W); R2 to R4 as accepted, with R4's operator termination as guarded signals | R5 GT (requires E-row = x_N), R6, W-R7-F, C | D_F from the R5 GT |
| Interrupted or ambiguous R8 (F-3) | `NOLOGIN` GT at once (new t_N, x_N, new E-lsn); W-R7-S | R5 GT with a new generation, R6, W-R7-F, C | D_S, then D_F |
| Failure before R8 (a) (F-1, F-2) | None: the LOGIN was not enabled by this run. After F-2 the next attempt starts at a new R5 (§6.3 (vii) kept) | New R5 GT, R6, W-R7-F, C | New D_F |
| Repeated recovery | Each new return to `NOLOGIN` replaces t_N and needs its own sweep | Each new R5 replaces t_V, x_5, E-ver and S, and voids every earlier observation | One D_S and one D_F per attempt, each recorded |
| Ambiguous probe (retirement probe or R8 (b)) | For R8 (b): F-3 | Retirement probe: F-1 (not evidence) | As above |
| Restart, promotion or restore (E-inc change) | Run voided; quarantine | Return only through R5 to R8 with a generation above the ledger's highest, after C-PROV re-establishes the server identity (accepted restore rule; PB-2) | New run |
| Operator crash inside a GT | *(r9)* F-0: verified pre-commit (no `COMMIT` sent and GT-3b release verified) → F-1, nothing changed; otherwise unknown outcome → F-3 (quarantine, identity verification, immediate disable, sweep before fresh R5) | Same | Same |

*(r9)* The authoritative scenario/anchor/deadline table is §6.14; the table above is its summary, and where they differ §6.14 governs.

**Restart table delta (U03 r7 §5A).** Two rows change. The row "After R8 (a) or (b), before R8 (c)" names the repeated R7 as **the recovery sweep W-R7-S** and the later R7 as **the final fence W-R7-F with the compare-and-set**. The row "Any point with ambiguous evidence" adds: "a guarded transaction that fails or whose outcome is unknown follows W-R7 r8 §6.7". All other rows are unchanged.

## 8. Safety argument

### 8.1 Base argument (A1 r3 §4.5, copied exactly)

**Claim.** When R7 completes under (vi), no authentication and no backend using a credential generation earlier than the current one can establish or serve an authorized connection as the LOGIN after R8.

1. **Pre-fence authentication coverage (P1, P2).**
   - An earlier-generation credential can succeed only against an earlier verifier, read by that startup at `auth.c` 826.
   - By P2, that read used a snapshot or cache state from before t_V. Snapshots after t_V see the new verifier, and cache entries from before the change are invalidated at transaction start.
   - The read is inside the startup transaction, after the VXID insertion (P1). So every such startup inserted its VXID **before t_V**.
   - By P1, from then until exit it holds its VXID or is reported. This includes a startup still in the exchange (the r2 counterexample) and an in-flight reduction of `authentication_timeout` (gap (a)).
   - A startup whose VXID is inserted after t_V can only present the current secret. It is outside the claim.
2. **Coverage by the first observation (P1, P3, P4).** Take such a startup P alive when the anchoring observation runs.
   - If P holds its VXID throughout L, then L reports it (P3). Either A has its pid row, so it is classified by role, or it becomes a member of S.
   - If P releases its VXID before or during L, it was already reported (P1: `pgstat_bestart` before the commit), and it stays reported until exit (P4). A is issued after L returns, so A has its row.
   - If P inserted its VXID only during L, that insertion is after t_V, so P is not in the population.
   - Hence every population process alive at the anchor is a member of S or a row of A.
3. **Authority and identity (P4, P5).**
   - A row's `usesysid` is the session user set at `pgstat_bestart`, including for walsenders. A row of another role cannot serve as the LOGIN (P5).
   - A row with no session user is not a client or walsender session.
   - So "login" in A is exactly "a session of the LOGIN".
4. **Classification without identity (P1, P4).** For a member (pid, vxid), consider whatever process holds the pid when A is read:
   - if it is the original process, its role is authoritative;
   - if it is a later process, the original has exited.

   Both readings are safe for every class:
   - `other role` and `not a session` cannot be the LOGIN.
   - `login` stays unresolved and is terminated.
   - `exited` (no row, pair not in L) is positive evidence: a living original holds its VXID or has a row (P1).

   No wall-clock comparison is used, and the L-then-A order is fixed by execution.
5. **Ordering and positive exit.** A check counts only when:
   - A has no LOGIN row;
   - every member is `other role`, `not a session` or `exited`.

   Two consecutive counted checks, each a complete ordered observation, therefore show that no population process survives as the LOGIN. The `rolcanlogin` check (P8) is never relied on. A late startup that it fails to refuse is either in S (pre-t_V verifier) or holds the current generation.
6. **Continuity through R8 (P6, P7, (v), (ii)).** The following must hold, or R7 fails:
   - the LOGIN stays `NOLOGIN` at every observation;
   - the fence role's authority is re-verified at every observation;
   - the retirement probes after t_V and again immediately before R8 show the earlier verifier refused, so it has not been restored, and the current one in place.

   Between the last observation and R8 (a), no population process can appear (point 1), and no backend of the LOGIN can start (`NOLOGIN`, evidenced by the before-R8 probe).
7. **Interrupted or ambiguous R8 and retry.** A return to `NOLOGIN` is followed by a new R5. Sessions of the generation just re-enabled are then of an earlier generation, and the new t_V, S and observations cover them by the same argument.
8. **Concurrency and recovery.**
   - Each step reads committed server state under one deadline.
   - A crash of the operator leaves the LOGIN `NOLOGIN` and no `ACTIVE` record, so the restart table applies.
   - Concurrent startups of other roles never enter a resolved class wrongly (point 4).
9. **Fail-closed.** Every lost premise maps to (vii): failed observation, lost continuity, missing evidence, or expired D. None of them can lead to R8.
10. **Other subjects' availability (P6).** The fence role can signal only the LOGIN's backends. An unrelated startup at the anchor delays R7 until it resolves, or fails it at D. It is never interrupted. This is availability, not safety.

**What is not used.** No `authentication_timeout` bound, no wall-clock identity, no `pg_read_all_stats`, and no invalidation premise for `rolcanlogin`.

In this amendment, point 6's fence-role re-verification and point 10's fence role are carried by the epoch record and P14 (or option H), as §8.3 states.

### 8.2 G-S (sweep; P1, P3, P4, P9, P10, P14)

1. A startup can pass the `rolcanlogin` test after t_N only with a view from before the t_N acknowledgement. Otherwise the test reads `NOLOGIN` and refuses it.
2. By P9 the snapshot behind that view was taken after the startup's VXID insertion and before the acknowledgement, so the VXID was inserted before t_N. No claim is made about when the lookup itself ran. So the startup held its VXID, or was reported, from before t_N until it exits (P1).
3. The anchoring observation is after t_N. By §8.1 point 2, the startup is then in S_N or a row of A.
4. Classification and termination follow §8.1 points 3 and 4, and signals are bound by P14 (or option H).
5. Two counted checks with no unresolved member and no LOGIN row show that no Π_S process survives as the LOGIN.
6. E-row = x_N at R5 (GT-4) shows no role change between t_N and R5, so `NOLOGIN` held throughout.

G-S makes no claim about authentications with the ambiguously enabled verifier that begin after t_N and complete after a later R8. G-F covers those, because by then they are of an earlier generation.

### 8.3 G-F (final fence)

As §8.1 points 1 to 7, with these substitutions:
- continuity (point 6) is carried by E: GT-4 at every observation and signal, and *(r11)* C-1 to C-10 with C-6b, C-12 and C-13 (C-11 with option W) at the transition, instead of the fence-role conditions;
- signals are bound by P14 instead of P6, or by option H.

### 8.4 G-C (compare-and-set; P10 to P13)

- No catalog writer can interleave between C-1 and the commit (P10).
- C-4 shows that the LOGIN's row is exactly the one R5 wrote: no toggle, no verifier change, no attribute change (P11).
- C-6 and C-7 show that every membership and privileged role present at the transition is the recorded one, and that no membership in the LOGIN exists (P12).
- C-12 shows that no session that predates the epoch can still act as the LOGIN through a pre-epoch membership (§6.11).
- C-9 gives zero LOGIN backends at an instant when `NOLOGIN` still holds and no catalog writer can act. After the commit, a startup can complete as the LOGIN only with a view after the commit (P9). Its verifier is then generation n + 1, the intended credential: by G-F every earlier-generation startup was resolved, and by C-4 the verifier did not change after R5.

So at the transition, the accepted zero-backend condition and the earlier-generation invariant hold together. For concurrent startup through the transition, the guarantee is: whatever completes as the LOGIN after R8 (a) holds generation n + 1.

### 8.5 What the options add

- **Option W (P16).** *(r10: as restated in §8.6)* Inside the covered range [E-lsn, T) of W-3c, a logical change to a role-catalog row by a transaction that is not one of the run's GTs appears as a block reference with a foreign transaction id, or as a block reference of an unallowlisted nontransactional record, and fails C-11 (W-3); a relation-file replacement or a relation-map change, which may leave no block reference to K, fails C-11 through the closure comparison (W-2) or the records-level scan (W-3b). The interval (T, commit of C) is covered only by P10 and PR-1a. This covers the reverted changes of PB-1 (transient membership, transient privileged role, any toggle or verifier change) **inside the epoch**, including aborted attempts (fail-closed). State removed before E-lsn is not seen in WAL; the authority it may leave behind is handled by B (§6.11, C-12). Option W gives no endpoint authentication (PB-2).
- **Option H (P17).** The signal reaches the process whose identity H-2 checked, or nothing. Pid reuse between the check and the signal can no longer redirect it to another subject.

### 8.6 Restated statements (r10, R9-N4; governs §8.1 point 8 and §8.5)

- **§8.1 point 8, second bullet** ("A crash of the operator leaves the LOGIN `NOLOGIN` and no `ACTIVE` record") is read as: a crash of the operator leaves the LOGIN in the state its last **acknowledged** GT wrote. If a GT that may have enabled the LOGIN (R8 (a), or an unknown state found by F-2) was in flight, its outcome is **unknown** and F-3 applies: quarantine, verification of the primary and the exact LOGIN identity, immediate `NOLOGIN`, and the sweep W-R7-S before any fresh R5 (§6.7, §6.14). No `ACTIVE` record is written by a run whose R8 (a) outcome is unknown. The claim of A1 r3 holds only for crashes before R8 (a) is sent.
- **§8.5 option W:** as rewritten there. The witness proves nothing outside the readable covered range (W-3c), does not claim that every write leaves a block reference, and relies on W-2 and W-3b (with W-3d's conservative rejection) for replacements and relation-map changes.
- **§8.4 G-C** adds: C-6b shows that the LOGIN cannot be served by a walsender, and C-13 shows that no background-worker slot exists for a derivative worker during the epoch, so C-9's zero-backend snapshot covers every backend that can act as the LOGIN on that profile.

## 9. Unsatisfied properties: analyses, alternatives and decisions

### 9.1 PB-1: uninterrupted effective authority between checks

**Problem.** "A reverted change to [membership rows, fence-role attributes or privileged operator ownership] can leave the final compared membership equal" (S6 review). A membership in the LOGIN granted and revoked between two GTs leaves no catalog row (P12, E-c). A session that ran `SET ROLE` to the LOGIN under it keeps acting as the LOGIN and is attributed to its own session user (P15, E-e). The same holds for a privileged role created and dropped between GTs: C-7 compares the end state only. The baseline rule compares samples, not an uninterrupted epoch. **The baseline does not establish PB-1, and no end-state comparison can be substituted for it.**

| Option | What it gives | Cost and limits | Assessment |
|---|---|---|---|
| **W. WAL witness** (§6.9, P16) | In-database positive evidence that no role-catalog write other than the run's own GTs occurred in the epoch. Committed or aborted, by any identity, superusers included. E-f: a transient membership, a transient superuser role and an aborted foreign `GRANT` were each detected as foreign writes while the end state stayed equal; the clean run showed only the run's own writes | PR-5: a new extension object (migration governance, like OD-W7-1 (b)) and WAL retention for D_S + D_F. Fail-closed on missing WAL. **L-W1:** foreign writes of unrelated roles also fail the run (availability, not safety). **L-W2:** relies on the server reporting its own WAL honestly; a compromised superuser can do anything (outside the threat model, PR-1). **L-W3:** state removed before E-lsn is not seen in WAL; r6 closes the resulting authority gap by B (§6.11), not by W | Recommended as the in-epoch evidence, together with P and B |
| **P. Control-plane serialization and audit** (C-PROV) | PR-1 enforced continuously: only approved identities can administer roles, one run at a time; an audit of role DDL from the LOGIN's creation | No in-database evidence. Server statement logs are weaker evidence: a superuser can change `log_statement` for its own session | Needed in any case: it is route B-H of §6.11; not sufficient alone |
| E. Event triggers | none | Not available: event triggers do not fire for role DDL or role `GRANT`/`REVOKE` (shared objects) | Rejected |
| L. One lock across the epoch | would exclude every writer | Not feasible: the run's own R5 must commit and be acknowledged inside the epoch, and a lock held by another session conflicts with the run's own writes | Rejected |
| A. Owner risk acceptance | keeps the baseline | The residual stays: a transient non-approved privileged identity between GTs is not excluded by any in-database check. Only the Owner can accept it; the author does not | Owner's choice only |

**Recommendation.** W + P, with the epoch boundary B (§6.11), subject to independent review of P16, W-3a, E-f and §6.9, and to a re-run of E-f that watches the full closure K (§10.4). **Decisions:** OD-W7-3 and OD-W7-7 (§15).

### 9.2 PB-2: authenticated primary and restore or failover control

**Problem.** E-inc is reported by the server itself (P13). A restored copy reachable at the bound address reports the same `system_identifier`. The rule detects a changed start time, but not an endpoint that was never the bound primary. **PB-2 is not established**, and no in-database check in this amendment can establish it.

**What would establish it (C-PROV dependency, not claimed here).** An authenticated channel to the bound primary: TLS with `sslmode=verify-full` against a C-PROV-controlled CA, a server key held outside the data directory (so that a copy or restore of the data directory does not carry it), and SCRAM channel binding (`channel_binding=require`). Plus C-PROV control of restore and failover: a promoted or restored server receives its own identity only through C-PROV, after which the accepted restore rule (a generation above the ledger's highest) applies. **Decision owner:** C-PROV; the Owner authorizes C-PROV planning (§15).

### 9.3 PB-3: other-subject availability at the signal boundary

**Problem.** P14 narrows the SQL signal to the LOGIN's backends at check time. The upstream window between the check and `kill()` (`signalfuncs.c` 54–55) is inside one server function: if the target exits and its pid is reused by another subject's backend in between, that backend is signalled. It cannot be closed through SQL. **The baseline does not establish PB-3.** The author does not accept this risk on the Owner's behalf.

| Option | What it gives | Cost and limits | Assessment |
|---|---|---|---|
| **H. Process-handle signal** (§6.10, P17) | The signal reaches the checked process or nothing. E-g: the LOGIN's backend was signalled and ended, another subject's backend was refused by the identity check and stayed alive, and a handle whose process had exited returned `ESRCH` | PR-6: host or namespace access as the server's OS user under C-PROV custody; Linux ≥ 5.3. Pid reuse itself could not be forced in E-g; that step rests on the kernel's documented handle semantics | Recommended if C-PROV can grant PR-6 |
| N. No operator termination (§6.12) | no signal at all: W-R7-S and W-R7-F wait for the LOGIN's backends to end (the service closes its connections when asked), and fail closed at D | No risk to other subjects. Rotation availability then depends on the service ending its sessions within D; an idle or stuck session fails the run | Acceptable fallback if PR-6 is refused |
| S. SQL signal (baseline, P14) with risk acceptance | the A1 r4 behaviour | The upstream window stays. Needs an explicit, reviewed Owner risk acceptance that keeps the accepted availability requirement | Owner's choice only |

**Recommendation.** H; N if PR-6 is not granted; S only by explicit Owner acceptance. **Decision:** OD-W7-4 (§15).

### 9.4 Open items that do not block the design

- End-to-end validation of the whole procedure (§10.4).
- Independent review of P9 (the author re-verified its line references, §4.2) and of P16 and P17.

## 10. Validation (EXPERIMENTAL, NOT EFFECTIVE; disposable databases only)

### 10.1 A1 r3 run `s5a1r3b` (summary)

Five cases, 5 OK: the A1 r2 counterexample reproduced (a startup that read the earlier verifier before R5 was established as the LOGIN under the A1 r2 rule); the same interleaving blocked by the retirement-anchored rule; the retirement probe phases (P7); continuity fail-closed; and the classification controls without process identity. Run log SHA-256 `b1c2009ebfd9420de2f0cd6e0aa23d508b2a2030eeb4ba8404904ce93fc569d5`. The failed first run `s5a1r3a` (a probe defect) is retained.

### 10.2 A1 r4 run `wr7-exp2`

| Exp | Shows | Observed |
|---|---|---|
| E-a | The row-version chain t_N → R5 → R8 (P11); compare-and-set refusal | R5 guard passed; R5 `xmin` = its own transaction id; an out-of-procedure `LOGIN`/`NOLOGIN` toggle changed `xmin`; the guarded compare-and-set refused |
| E-b | Lock compatibility (P10) | Lock held: another subject authenticated and queried in 0.008 s; another subject's `ALTER ROLE` by a superuser failed `55P03` |
| E-c | Membership row identity (P12) | Revoke and regrant visible through (`oid`, `xmin`), with endpoint names equal; a transient extra membership **not** visible |
| E-d | Signal binding under `SET ROLE` to the LOGIN (P14) | Other subject refused `42501` and still alive; the LOGIN's own backend terminated |
| E-e | Session-user attribution (P15) | A session that ran `SET ROLE` to the LOGIN under a transient membership still acts as the LOGIN after the revoke; it is reported under its own role and not counted as a backend of the LOGIN |

Run log SHA-256 `788e88f06aa5ed9ab876516bcac0e9606feb1892c3d12e46d939964555193dca`. E-c and E-e are evidence **for** PB-1, not passes.

### 10.3 This revision: E-f (option W) and E-g (option H)

Both runs used the pinned image, PostgreSQL 16.16 (`server_version_num` 160016), `--network none`, synthetic roles, and were removed afterwards. E-f watched the filenodes 1260, 1261, 2676, 2677, 2694, 2695, 4175, 6302 and 6303 (heap, indexes and the `pg_authid` TOAST heap). In each case a `NOLOGIN` GT and an R5 GT were run, with the interleaving in between, and the witness ran inside a final locked GT.

| Exp | Case | Observed | End state |
|---|---|---|---|
| E-f | clean (no interleaving) | 2 block references, both from the run's own GTs; **only own writes** | — |
| E-f | transient membership: `GRANT` then `REVOKE` in two transactions by another superuser | 6 foreign references (heap `INSERT`, b-tree `INSERT_LEAF`, heap `DELETE`) from 2 foreign transactions; **detected** | memberships of the LOGIN: 0 (equal to the start) |
| E-f | transient superuser role: `CREATE ROLE … SUPERUSER` then `DROP ROLE` | 4 foreign references from 2 foreign transactions; **detected** | superusers: unchanged |
| E-f | aborted foreign `GRANT` (`BEGIN … ROLLBACK`) | 5 foreign references from the aborted transaction; **detected** (fail-closed) | unchanged |
| E-g | LOGIN backend, handle order H-1 → H-4 | `signalled`; the backend ended; the other subject's backend stayed alive | — |
| E-g | another subject's backend | refused at the identity check (H-2); no signal; still alive | — |
| E-g | handle opened, process then terminated and gone | `pidfd_send_signal` returned `ESRCH`; the other subject's backend stayed alive | — |

Evidence (held privately; SHA-256):

| Item | SHA-256 |
|---|---|
| E-f script | `f9e64485a6ebe71dc0dafaa63ae42f1d9d75b75b56bb8a53e5b931fbe8b24652` |
| E-f summary | `54cbbbb06a52f8b53af935ba1d4fdfa13f628f1d177a5d2f341dc0eba027f2c2` |
| E-g driver | `a35adb5170fe25751554a8c8de1bde6c5a2d25ed8450db7486addd1c3d436309` |
| E-g probe | `34c7236ae00a671e1a108fb9ada208b2b774479410cd2b048f6fd3373fa44451` |
| E-g result | `fc5d13719d10004907fcdb5e960f112419182ce5460c2e949ae928688a3bec7e` |

E-g ran on Linux 6.6 (WSL2), in a sidecar sharing the server's PID and network namespaces as uid 999.

**Limits recorded with the runs:**
- E-f left one anonymous data volume, because the container was removed without `-v`. It was removed afterwards, and the scripts were fixed.
- E-g's `handle_reports_exit` output field is hard-coded and is **not** a measurement; it is not cited.
- Pid reuse was **not** forced.
- The `pg_authid` TOAST **index** was not watched. r6 requires it (W-2), so E-f is not evidence for the r6 closure and must be re-run (§10.4).
- These are author-run experiments, not independent validation.

### 10.4 Not validated

- The complete procedure end to end: GT for R1 (a) and R5, W-R7-S with P9 under a held startup, W-R7-F under E, *(r11)* C-1 to C-10 with C-6b, C-12 and C-13 (C-11 with option W).
- Failover and restore; an unknown commit at C; lock-wait bounds under a long catalog writer.
- Option W under WAL recycling and with a run-scoped slot; option W across a checkpoint with full-page images (allowlist sufficiency).
- E-f with the full closure K of W-2 (TOAST index included), the closure comparison and a relation-file replacement (IL-21).
- The allowlist strings and the proof obligation W-3a against the REL_16_16 resource-manager sources, which are not among the hashed copies.
- The epoch boundary B (IL-20) in either route.
- Option N (§6.12) end to end.
- Option H with a forced pid reuse (NC-W7-15 as specified in §11); option H under a restricted `CAP_KILL` profile.
- *(r10)* The worker profile of §6.15 (b) beyond the one query shape of `wr7-exp5`: the REL_16_16 `bgworker.c` / `parallel.c` source check that no dynamic background worker can register without a free slot, and extension background workers.
- *(r10)* IL-27 to IL-41 and NC-W7-17b, NC-W7-22, NC-W7-23 (specified in §11, not run).
- *(r11)* P16 kinds (2) relation-file replacement and (3) relation-map change: no run has produced either inside a watched range.
- *(r12)* IL-31 (b), IL-42 to IL-46 and NC-W7-24 to NC-W7-26 (specified in §11, not run); the admission controller, drain and G-ADM of §6.16 (b) and the ledger ownership of §6.16 (c), which are C-PROV mechanisms; *(r13 erratum, S11-W7-04: r12 listed here the author's re-reading of the REL_16_16 `postinit.c`, `backend_status.c` and `pgstatfuncs.c` lines, and said those files were not among the hashed copies of §1; they are, and the re-reading is done, §6.17 (d))*; the flush-wait bound of §6.16 (a) under a stalled WAL writer.

- *(r14)* IL-48 (b) and (c), the restated IL-6 to IL-8 and IL-42 full-flow controls, and NC-W7-16, NC-W7-20, NC-W7-24 and NC-W7-27 as restated (specified, not run). The `block_ref` rendering against REL_16_16 `XLogRecGetBlockRefInfo` (that source is not among the hashed copies of §1), including records whose `block_ref` carries full-page-image annotations. The R-r stimuli (1) to (9) of §12.
- *(r13)* IL-31 (c), IL-47 to IL-49, NC-W7-27, NC-W7-28 and the restated controls of §6.17 (b) (specified, not run); the page-boundary rule of §6.17 (a) (3) and the structured decoder of W-3d (i); beyond `wr7-exp6`'s one transaction shape per case, a range with checkpoints, full-page images or a WAL segment switch.

None of this evidence is mapped to an accepted U03-T47 row, and none gives W-R7 normative status.

### 10.5 r10 run `wr7-exp5` (worker profile) *(r11, S10 round-2 R2-04)*

Pinned image, PostgreSQL 16.16, `--network none`, a synthetic superuser only, containers removed (0 left). Author-run; not independent validation.

| Part | Case | Observed |
|---|---|---|
| A | `pg_settings` contexts on a default server | `max_parallel_workers`, `max_parallel_workers_per_gather` and `max_parallel_maintenance_workers` have context `user`; `max_worker_processes`, `max_logical_replication_workers`, `max_wal_senders` and `shared_preload_libraries` are `postmaster`; `session_preload_libraries` is `superuser` |
| B | server started with `max_worker_processes` = 0 and `max_logical_replication_workers` = 0; a session sets `max_parallel_workers` = 8, `max_parallel_workers_per_gather` = 4, `debug_parallel_query` = on and zero parallel costs, then runs `EXPLAIN (ANALYZE)` of a count over 200 000 rows | `Workers Planned: 1`, `Workers Launched: 0`; no parallel-worker row in `pg_stat_activity`; no logical replication launcher |
| C | control: default server (`max_worker_processes` = 8), same session settings | `Workers Launched: 1` |

Evidence (held privately): run record SHA-256 `b3f141de2d052b35e5efb36d7e01cf46b5759d71cb683ce0e818977a59fce407`.

**Scope and limits.** One query shape and one forced-parallel route. It is evidence that a session cannot raise the parallel-worker count above a server started with `max_worker_processes` = 0 on that route; it is **not** a source-level proof that no dynamic background worker can start under that profile (REL_16_16 `bgworker.c` / `parallel.c`, §10.4) and says nothing about extension workers.

### 10.6 r13 run `wr7-exp6` (`pg_walinspect` coverage) *(r13, S11-W7-01)*

Pinned image, PostgreSQL 16.16 (`server_version_num` 160016, `wal_level` `replica`, `synchronous_commit` `on`), `--network none`, synthetic roles only (`wx_group`, `wx_member`), the `pg_walinspect` extension in the disposable server, container removed (0 left). Author-run; a measurement of `pg_walinspect`, not a test of W-R7 and not independent validation. Each case captures E-lsn and T as `pg_current_wal_insert_lsn()` before and after one writing statement, waits until the flush position reaches T, then reads `pg_get_wal_records_info(E-lsn, T)` and the distinct records of `pg_get_wal_block_info(E-lsn, T)`.

| Case | Stimulus | Observed |
|---|---|---|
| A | `GRANT wx_group TO wx_member`, synchronous commit | 6 records: `Heap INSERT`, 4 × `Btree INSERT_LEAF`, `Transaction COMMIT`. The COMMIT has no block reference and no row in the block scan. The record stream ends exactly at T and its `prev_lsn` chain is contiguous. The block scan ends at `0/152EEA0`, before T (`0/152EEF8`), so r12's "both scans reach T" fails this clean range. The r13 predicate holds: the stream reaches T, and the projection equals the 5 records with block references |
| B | case A's range, but the block scan stopped at the start of the last block record | projection 4 of 5; the missing record is named; r13 coverage fails (truncated projection) |
| C | case A's range, but the record scan ended before the COMMIT | stream ends at `0/152EEA0` < T; r13 coverage fails (stale prefix) |
| D | `SET synchronous_commit = off; REVOKE wx_group FROM wx_member` | `Heap DELETE` on `pg_auth_members` (relfilenode 1261) and a block-free `Transaction COMMIT`; after the flush wait the r13 predicate holds and the block row names `pg_auth_members` |
| E | `BEGIN; GRANT wx_group TO wx_member; ROLLBACK` | the inserted tuple and index entries are in WAL (block rows on `pg_auth_members` and its indexes), followed by a block-free `Transaction ABORT`; the r13 predicate holds |

All seven checks hold (Q1 COMMIT absent from the block scan; Q2 r12 predicate fails the clean range; Q3 r13 predicate holds; Q4a truncated projection and Q4b stale prefix refused; Q5 asynchronous commit and aborted write found on `pg_auth_members`). Evidence (held privately): run record SHA-256 `1389cff29a0d2a8d056e4020176d2d62ab4f4bdac19d50fc94571bb50fbabdd5`; launcher SHA-256 `24e96ed5e8ace222119ba2d92983bc934da24811baebdbf68b967671b870d18e`.

**Scope and limits.** One transaction shape per case, no checkpoint, full-page image, page-boundary end, segment switch or concurrent writer inside the range, and no timeline change. The page-boundary rule of §6.17 (a) (3), the structured decoder of W-3d (i) and every IL and NC row stay specified and not run (§10.4).

### 10.7 r14 run `wr7-exp7` (per-reference block projection) *(r14, S12-W7-01)*

Pinned image, PostgreSQL 16.16, `--network none`, synthetic roles only, the `pg_walinspect` extension in the disposable server, and the container and its anonymous volume removed (0 left). Author-run; it measures `pg_walinspect`, and it is neither a test of W-R7 nor independent validation.

The run uses one interval:
- E-lsn is captured;
- 600 synthetic `NOLOGIN` roles are created, enough to split the role-catalog indexes, then two more roles and one membership grant;
- T = `pg_current_wal_insert_lsn()`, flushed.

The interval has 1 820 records and 1 831 block rows, and ends with the grant's `Transaction` `COMMIT`, which has no block references.

| Case | Stimulus | Observed |
|---|---|---|
| A | The clean interval | 12 records with two or more block references on members of K (`Btree` `SPLIT_R`, `INSERT_UPPER` and `NEWROOT`, on `pg_authid`'s name index). Every `block_ref` parses into exactly as many references as it has `blkref #` entries. For each record, the W-3 multiset equals the named multiset, and the stream is contiguous and reaches T. Both r13's rule and r14's hold |
| B | Case A with one W-3 row of a two-reference `SPLIT_R` record removed; the omitted reference is a member of K | r13's rule (record identity and one-way row membership) still **holds**, which reproduces the S12-W7-01 defect. r14's per-record multiset **refuses** and names the record |
| C | Case A with an extra W-3 row on a multi-block record, carrying a `block_id` and a block that the record does not name | r14 refuses: an unexpected reference |
| D | Case A with the rows of the last block-referencing record removed | r14 refuses: whole-record truncation, as in `wr7-exp6` B |

All six checks hold. Evidence (held privately): run record SHA-256 `f5c56a65427e4e5e741e886367ba43a2669f0504cc01edf4e775678a796085b4`; launcher SHA-256 `f255ad62793c444d8c29612e1780b444bf03ee6a44c499f96b24aa891b02753a`.

**Scope and limits.**
- The run covers one shape of multi-block record: `Btree` page splits on a role-catalog index.
- It has no heap record with two block references, no full-page-image annotation in a `block_ref`, and no checkpoint, segment switch or concurrent writer.
- The `block_ref` rendering that the parser relies on was observed, not checked against the REL_16_16 source (§10.4).

## 11. Deterministic interleaving specifications and negative controls (for the amended U03-T45)

Each case runs on a disposable PostgreSQL 16.16 cluster with synthetic roles. Ordering is forced by the test harness, never by timing: a held SCRAM exchange (the harness's own wire client stops between messages), `post_auth_delay` or a held database lock for startups, and explicit harness barriers between operator steps. Advisory locks may sequence the **harness**; they are never part of the rule (P10). "Baseline" is the rule without options; "W" and "H" add the options.

| ID | Interleaving (forced order) | Expected outcome | R-s item |
|---|---|---|---|
| IL-1 | Startup reads the earlier verifier before R5 and holds its exchange; R5; W-R7-F begins | Member of S; no check counts while it is pending; resolved (refused or exited) before C; C proceeds only then | (1) |
| IL-2 | Startup with a pre-t_N view of the LOGIN held by `post_auth_delay`; `NOLOGIN` GT; W-R7-S | Member of S_N; resolved before R5 | (2) |
| IL-3 | Out-of-procedure `LOGIN`/`NOLOGIN` toggle between the `NOLOGIN` GT and R5 | R5 GT refuses at GT-4 (E-row); F-2 | (3) |
| IL-4 | Another identity changes the verifier after R5 | C-4 and C-5 refuse; F-2 | (3) |
| IL-5 | Revoke and regrant of a LOGIN membership between GTs | C-6 refuses (`oid`, `xmin`); F-2 | (3) |
| IL-6 *(r14 restated, S12-W7-02)* | Membership in the LOGIN granted and revoked between GTs, run as (P), (F1) and (F2) of §6.17 (b) | (P), a predicate fixture: the GT-4 and C-6 predicates pass on the net-zero write (the baseline predicates do **not detect** it, PB-1), and the C-11 predicate fails. (F1), a non-approved writer *(r15)*: first actual refusal at G-ADM (a session after AE-1) or at the run's first GT (PR-1; B-0a for a superuser); no epoch, no write inside one, no R8 (a), no `ACTIVE`; C-7 and C-11 are not reached (counterfactual only, from (P) and the unit predicates); a refusal control. (F2), S2 of an approved operator identity under the collateral bypass {G-ADM (1) with PR-1a; the C-12 admission attestation} *(r15: PR-1a added)*, ending before C: baseline, no refusal, R8 (a) (the documented PB-1 residual, only under the bypass; only C-PROV excludes it); with W, the first actual refusal is C-11, and C-12 and C-13 do not run. *(r13 and earlier: baseline not detected; W: C-11 refuses. r14 listed GT-4, C-7 and C-11 together for (F1).)* | (8) |
| IL-7 *(r14 restated)* | Privileged role created and dropped between GTs, run as (P), (F1) and (F2) of §6.17 (b) | As IL-6. (P): the catalog predicates do not detect it (PB-1), and the C-11 predicate fails. (F1) *(r15)*: the creating writer (`CREATEROLE` or superuser) is refused first at G-ADM or at the run's first GT (PR-1 on E-adm; B-0a for a superuser); C-7 and C-11 are not reached. (F2): S2 creates a privileged synthetic role and drops it, under IL-6's bypass; the baseline reaches R8 (a) (the PB-1 residual, only under the bypass), and with W the first actual refusal is C-11 | (8) |
| IL-8 | Session runs `SET ROLE` to the LOGIN under the transient membership of IL-6 and stays | *(r15)* Run as IL-6's (P), (F1) and (F2), with the survivor of §6.17 (b): a session of an ordinary role U, started before AE-1 and in Q, that runs `SET ROLE` to the LOGIN while S2's grant exists and stays through C. (P): the catalog predicates and C-9 pass (P15), and the C-11 predicate fails. (F2) under B-H: baseline, no refusal, R8 (a) with the survivor acting as the LOGIN (the PB-1 residual, only under the bypass); W: the first actual refusal is C-11. (F2) under B-S: the baseline's first actual refusal is C-12's boundary item (the survivor is a live Q member); W: C-11. If the membership predates E-lsn, see IL-20. *(r14 said that the survivor is admitted under the bypass; it predates AE-1 and needs no admission. Earlier: baseline not detected, P15; W: C-11.)* | (8) |
| IL-9 | A second operator run's R5 during the first run's W-R7-F | *(r15)* The first actual refusal of the first run is C-4 (run 2's R5 changed E-row). C-8 and C-11, which follow C-4 in C, are not reached in that run; C-8's verdict on two operator sessions is its unit fixture. Run 2's session is inside run 1's admission epoch, so it reaches the server only under the overlap bypass of §6.17 (b) (iii), which the control lists. Without that bypass, G-ADM refuses it at admission, or, if it predates AE-1, B-0a fails run 1's first GT. *(r14: C-4 refuses; C-8 refuses while both operator sessions exist; W: foreign write.)* | (6) |
| IL-10 | Connection cut after R8 (a)'s `COMMIT` is sent, before the acknowledgement | F-3: `NOLOGIN` at once, quarantine, recovery order | (4) |
| IL-11 | Server restart between two GTs | E-inc changed: run voided, quarantine | (5) |
| IL-12 | A long catalog writer holds a conflicting lock when a GT starts | GT lock wait hits its bound; F-1; nothing changed | *(r12)* T47: R-h (no `ACTIVE` record; disabled); T45: E18 GT bound |
| IL-13 | Guarded signal aimed at another subject's backend | Baseline: refused `42501`, target alive. H: refused at H-2, no signal sent | (7) |
| IL-14 | Target exits between the identity check and the signal | Baseline: not deterministically reproducible (documented window). H: `ESRCH`, nothing signalled | (7) |
| IL-15 | Startup set member held past D_S or D_F | `R7_unestablished`; LOGIN stays `NOLOGIN` | *(r12)* T47: R-l; R-r stimulus (4) |
| IL-16 | Retirement probe refused before the exchange (`hba`) | Not evidence; F-1 | *(r12)* T47: R-h (ambiguous evidence: no `ACTIVE` record) |
| IL-17 | Initial activation via the creation GT | t_V, x_5 from the creation GT; earlier-secret probe omitted; completes | *(r12)* T47: R-r (1) |
| IL-18 | Clean rotation, no interference | Completes; W: C-11 finds only own writes | *(r12)* T47: R-r (2), positive control |
| IL-19 | W: WAL start no longer available | C-11 fails closed (W-4) | *(r12)* (8) |
| IL-20 | Before the run: a membership in the LOGIN is granted, a session of another role runs `SET ROLE` to the LOGIN and stays, the membership is revoked; then the run starts | The session is in E-q. B-S: C-12 refuses while it lives, and the run fails closed at D_F. B-H: the audit shows the grant, so B-H is unavailable and C-12 refuses. Neither the catalog nor C-11 sees it | (9) |
| IL-21 | W: `VACUUM FULL pg_catalog.pg_authid` by another superuser inside the epoch | The closure differs from E-wal, and a `RelMap` record is in range: C-11 fails. *(r14)* The writer is a superuser, so the full-flow control uses IL-6 (F2)'s bypass; it is a combined control (W-2 with W-3b). *(r15)* The writer is IL-6 (F2)'s S2, with that bypass in full, PR-1a included; a non-approved superuser is refused first, at G-ADM or at the run's first GT | (8) |
| IL-22 | GT started while a long catalog writer holds a conflicting lock, with `SET LOCAL lock_timeout` below the writer's hold time | The lock wait ends at `lock_timeout` (GT-3 applied before the lock); F-1; nothing changed | *(r12)* T47: R-h; T45: E18 GT bound |
| IL-23 | A background worker with a session identity (an extension worker, or a parallel worker of a long parallel query whose leader ran `SET ROLE` to the LOGIN under a pre-epoch membership) is alive at B-0 | It is in E-q (r7). B-S: C-12 refuses while it lives. An r6-style Q of client backends and walsenders only would miss it (NC-W7-19) | (9) |
| IL-24 | A superuser session started before the run ran `SET SESSION AUTHORIZATION` to the LOGIN and stays | B-0a fails the first GT; at C, C-8 would refuse as well | (9) |
| IL-25 | W: `VACUUM FULL pg_catalog.pg_authid` twice inside the epoch, by another superuser *(r15: in a full flow, IL-6 (F2)'s S2 under its bypass)* | `RelMap` records in range: W-3b fails C-11 even if a closure comparison alone were evaded | (8) |
| IL-26 | A GT whose statements each stay under `statement_timeout` but whose total exceeds the per-GT bound | GT-3a: the client deadline cancels and rolls back before `COMMIT`; F-1 | *(r12)* T47: R-h; T45: E18 GT bound |
| IL-27 *(r9/r10; r12 corrected, S10-W7-02)* | A client startup of another role is held in authentication (held SCRAM exchange) at B-0; it has no `pg_stat_activity` row until `pgstat_bestart`, so B-0 cannot see it; it completes after B-0 as a role that can `SET ROLE` to the LOGIN | The admission controller's drain (AE-2, §6.16 (b)) counts a backend process without a published row: the drain is not attested, B-0 is not recorded, and C-12 cannot pass until the startup has ended or is classified by positive evidence; R8 (a) is not executed before that. r11's expectation (a Q member with a null `usesysid`) relied on a row that does not exist | (9) |
| IL-28 *(r9/r10)* | Two operator runs overlap: run 2 starts its first GT while run 1 is between counted checks | Run 2's B-0a or C-8 refuses (another operator session); run 2's R5, if reached, changes E-row and run 1's C-4 refuses; at most one run reaches C (F-4). *(r15)* Run 2's session is inside run 1's admission epoch, so it reaches the server only under the overlap bypass of §6.17 (b) (iii), which the control lists. Without that bypass, G-ADM refuses run 2 at admission, and that is the first actual refusal | (6) |
| IL-29 *(r9/r10)* | Between two GTs the LOGIN is dropped and recreated with the same name and attributes (different OID), or the server is restarted (same visible settings, new postmaster start) | GT-4 refuses (E-oid or E-inc differ); C-2 / C-1 unit fixtures reject; F-2 verifies the exact identity before any mutation; the replacement role is never mutated (IL-32) | (5) |
| IL-30 *(r9/r10)* | R8 (a) `COMMIT` is sent and the harness drops the connection before the acknowledgement | F-0: unknown outcome; F-3: quarantine, identity verification, immediate `NOLOGIN` (new t_N), sweep W-R7-S before a fresh R5; no `ACTIVE` record from this run | (4) |
| IL-31 *(r9/r10; r12 adds (b), S10-W7-03; r13 adds (c), S11-W7-02)* | (a) A run resumes after a later run superseded its epoch (new E-row and E-run); (b) *(r12)* a later run has taken ledger ownership and recorded a newer generation, the LOGIN's identity (OID, name, creation incarnation) is unchanged, and the stale run then meets a failure that sends it to F-2 | (a) GT-4 refuses (E-row, E-run); the stale run issues no mutation and records `R8_refused`. (b) The stale run's emergency GT refuses at GT-4a (ownership not current, newer generation recorded): no mutation, no `NOLOGIN` included; `R8_refused`; recovery stays with the current owner or the binding stays quarantined; the harness verifies that the newer generation's role state is untouched. (c) *(r13)* the ownership transfer of §6.17 (b) in its two forced orders (c1), (c2): in (c1) the stale GT refuses at GT-4a with no mutation; in (c2) the newer run's next GT refuses or recovers through GT-4 (E-row); in neither does the stale run change the newer generation's LOGIN after its ownership ended. *(r15)* Where the newer run's session falls inside the stale run's admission epoch, it reaches the server only under the overlap bypass of §6.17 (b) (iii), which the control lists | (6) |
| IL-32 *(r9/r10)* | F-2 runs against a server where the LOGIN's name now belongs to a replacement role (different OID), or the endpoint answers with a wrong authenticated identity | F-2 refuses to mutate: exact LOGIN identity (OID, creation incarnation) or primary identity not verified; quarantine | (5) |
| IL-33 *(r9/r10)* | Deadline boundary: (i) an observation whose last result arrives exactly at D; (ii) a statement that would start at D; (iii) R8 (a) `COMMIT` sent before D_F with the acknowledgement held until after D_F | (i) the observation is failed; (ii) it is not started; (iii) unknown outcome, F-3 (§6.15 (c)); in no case does a counted check or `ACTIVE` result | (4) |
| IL-34 *(r9/r10)* | After a lost connection the old backend still holds its `pg_locks` row when the run tries to resume | GT-3b: the run waits within its phase deadline for the old (`pid`, `backend_start`) to disappear from `pg_stat_activity` and `pg_locks`; if it does not, quarantine; no mutation is issued meanwhile | (4) |
| IL-35 *(r10; r11 adds (c))* | (a) Between GTs an out-of-procedure `ALTER ROLE … REPLICATION` is applied to the LOGIN and kept; (b) the same, reverted to `NOREPLICATION` before C; (c) *(r11)* the LOGIN already has `REPLICATION` when the run records E in its first GT, and nothing changes afterwards | (a) C-6b refuses (unit fixture) and GT-4 refuses (E-attr); (b) GT-4 refuses at the next GT (E-attr `xmin` path via E-row) and, with option W, C-11 refuses; (c) E-attr is equal at every GT, so GT-4 cannot fire; **only** C-6b's predicate (`rolreplication` false) refuses | (3) |
| IL-36 *(r10)* | The server runs with `max_worker_processes` > 0, or a `background worker` row exists at C | C-13 refuses (unit fixture); with the required profile, a forced-parallel query of a LOGIN session launches no worker (`wr7-exp5` shape) | (3) |
| IL-37 *(r10, W)* | Between E-lsn and C the slot's `restart_lsn` advances past E-lsn, or `wal_compression` / `full_page_writes` changes | C-11 refuses on E-walcfg; with the WAL range incomplete, W-3c quarantines | (8) |
| IL-38 *(r10, H)* | Wrong postmaster: the server was restarted after the observation (`pg_postmaster_start_time()` differs from E-inc) | H-0 sends no signal; GT-4 refuses; observation failed | (7) |
| IL-39 *(r10, H)* | Stale observation: the selected pid now belongs to a new backend of the LOGIN with a different `backend_start` | H-2 sends no signal; the next observation re-selects | (7) |
| IL-40 *(r10, H)* | The process exits between H-3 and H-4 | `pidfd_send_signal` returns `ESRCH`; nothing else is signalled; an unrelated subject's session survives | (7) |
| IL-41 *(r10, H)* | The host mechanism or permission of PR-6 is unavailable (no `CAP_KILL` in the namespace, agent not bound) | H-0 fails the observation; no signal; the phase fails closed at its deadline | (7) |
| IL-42 *(r12, W, S10-W7-01; r13 and r14 restated, S11-W7-02 and S12-W7-02)* | Before the C GT's lock, the IL-42 writer of §6.17 (b) (an ordinary role that holds `ADMIN OPTION` only on two unrelated roles, with a session from before AE-1) grants one role to the other and revokes it, with `synchronous_commit = off` (variant: grants and rolls back). Its records are inserted but not yet flushed when the C GT captures its target. The full K, the allowlist and W-3d (ii) are kept; E-mem, E-adm and every GT-4 field are unchanged | Predicate fixture: the r14 witness fails C-11 on both variants. Full flow *(r15: in the run's order)*: AE-1 and G-ADM (nothing admitted), AE-2, B-0 and B-0a, GT-4a, GT-4 and PR-1's check at every GT, the counted checks, and C-1 to C-10 with C-6b run and pass. The first actual refusal is C-11: T is the insertion frontier, C-11 waits for flush ≥ T, and W-3 finds the foreign write. C-12 and C-13 do not run. If the flush does not reach T within the bound, the run quarantines. A witness with T = the flush position passes C-11 wrongly; C-12 and C-13 must then run and pass before the wrong R8 (a) is asserted, and otherwise the control is void (NC-W7-24). *(r14 said that the C-12 attestation and AE-3 run and pass in the same run.)* | (8) |
| IL-43 *(r12, S10-W7-02)* | A startup of another role has been accepted by the postmaster and is held before `pgstat_bestart` (in authentication, or later in `InitPostgres`) when the run would record B-0, so it has no `pg_stat_activity` row | The drain (AE-2) finds a backend process without a published row: not attested; B-0 is not recorded and C-12 cannot pass until it has ended. A boundary certified from the `pg_stat_activity` snapshot alone would have passed (NC-W7-25) | (9) |
| IL-44 *(r12, S10-W7-02)* | The C-PROV authority history for the LOGIN has a gap (an audit interval missing), and another role's session that was alive before the epoch has a current role that cannot be determined | Unknown authority refuses (AE-3): B-H is unavailable; under B-S the session must end before C; while it lives C-12 refuses | (9) |
| IL-45 *(r12, S10-W7-02)* | The admission epoch was attested on an old primary; the endpoint now reaches a promoted standby (or the attestation names another server) | E-inc differs (GT-4, C-1) and the attestation is not bound to the current server identity: C-12 refuses; quarantine; a new run only after C-PROV re-establishes the authenticated primary (PB-2) | (5) |
| IL-46 *(r12, S10-W7-02)* | During the admission epoch the run makes its retirement probes (§6.3 (ii)); meanwhile an unlisted start-up of the LOGIN and one of another identity arrive | G-ADM admits exactly the recorded probes (they reach the exchange: `28P01`, `28000`); the controller refuses the unlisted start-ups before the exchange; at C the controller attests a continuous epoch with only listed admissions, and C-12 passes on that item | (9) |
| IL-47 *(r13, W, S11-W7-01)* | A clean range [E-lsn, T) whose last record is a `Transaction` `COMMIT` (no block reference), with no foreign write | The record stream is contiguous and reaches T; the block projection equals the stream's block-referencing records; coverage holds and C-11 passes on that item (positive control). r12's predicate fails it, because W-3's last row ends before T (NC-W7-28) | (8) |
| IL-48 *(r13, W, S11-W7-01; r14 extended, S12-W7-01)* | On an otherwise clean range: (a) the block scan W-3 lacks a whole block-referencing record (a truncated or missing projection); (b) one W-3 row of a record with two or more block references is missing, and the omitted reference is a member of K (a within-record omission); (c) a W-3 row carries a reference that its record's `block_ref` does not name (a foreign K reference) | In each case reconciliation fails (§6.17 (a) (4)) and the run quarantines (F-2, F-5); nothing is accepted. r13's record-identity rule accepts (b) (NC-W7-27; measured in `wr7-exp7`, §10.7) | (8) |
| IL-49 *(r13, W, S11-W7-01)* | A stale complete prefix: every WAL file is present and readable, but the record stream ends before T (for example, a scan bounded by an earlier flush position) | The stream does not reach T (§6.17 (a) (3)): quarantine; a partial range is never clean | (8) |

**Negative controls (harness sensitivity).** Each is a deliberately weakened operator or check in the harness, never in a deliverable. r6 replaces the r5 rule "skip one check, reach R8 (a) wrongly", which cannot hold where checks overlap (finding WR7-R5-05).

- **NC-W7-1..12, per-check isolation.** For each check C-k, a **check-unit fixture**: a disposable cluster brought into the state the check targets, with the check's own statement run alone against the recorded E. The check must reject that fixture and accept the clean fixture. Then, in the full run with C-k disabled, the suite records which other checks still refuse. Where no other check refuses, the run must reach R8 (a) wrongly and the suite must fail. Where another check refuses, the overlap is recorded as redundancy, not as proof of C-k. *(r15, S12-W7-02)* The removed C-k is the control's target weakening, not a collateral bypass (§6.17 (b) (iii)). "Still refuse" means the first actual refusal of the run with C-k removed; the checks after it do not run, and they are not recorded as refusing.

| Check | Target fixture | Also refused by (expected overlap) | Isolated in the full run? |
|---|---|---|---|
| C-1 E-inc | restart between the last counted check and C (IL-11) | GT-4 at C (same comparison) | no: unit fixture only |
| C-2 E-oid | LOGIN dropped and recreated under the same name | C-4, C-5, C-6 | no: unit fixture only |
| C-3 `rolcanlogin = false` | out-of-procedure `ALTER ROLE … LOGIN` after the last counted check | C-4 (new `xmin`) | no: unit fixture only |
| C-4 E-row | `LOGIN`/`NOLOGIN` toggle after R5, restored to `NOLOGIN` (IL-3 variant) | GT-4 at C (E-row) *(r12; r11 said none)* | no: unit predicate only *(r12, S10-W7-04)* |
| C-5 E-ver | verifier change after R5 (IL-4) | C-4 | no: unit fixture only |
| C-6 E-mem | revoke and regrant of a membership (IL-5) | GT-4 at C (E-mem) *(r12; r11 said none)* | no: unit predicate only *(r12, S10-W7-04)* |
| C-7 E-adm | an extra superuser role created and kept, with no session | GT-4 at C (E-adm) *(r12; r11 said none)* | no: unit predicate only *(r12, S10-W7-04)* |
| C-8 sessions | a second superuser session, a dropped-role session, or a second operator session (IL-9) | *(r15)* The extra-superuser variant: G-ADM at admission, or B-0a at the run's first GT if the session predates AE-1 (and PR-1 there if the role is not approved). The second-operator variant: C-4, which precedes C-8, in IL-9 | *(r15)* Yes, for the dropped-role variant: a session of an ordinary role that predates AE-1 and is in Q, whose role the harness dropped before the run (the dropping session ended before AE-1). Every earlier guard passes, and C-8, which precedes C-11 and C-12, refuses first. The extra-superuser variant is a refusal control, and the second-operator variant is a refusal control under the overlap bypass. *(r14 said yes for the extra-superuser variant too.)* |
| C-9 zero backends | a LOGIN backend present at C | *(r15)* In a full flow, W-R7-F's counted checks (A has no row of the LOGIN) and the retirement evidence (§6.3 (ii)) refuse first. The LOGIN is `NOLOGIN` from R1 (a) to C, and G-ADM admits no startup of the LOGIN other than the recorded probes | *(r15)* No: unit fixture only. No writer or startup reaches C with a LOGIN backend without a collateral bypass. *(r14 said yes.)* |
| C-10 counted checks under E | the run's record of its last counted check altered to an older E (harness record only) | GT-4 | no: unit fixture only |
| C-11 *(W)* | *(r14, S12-W7-02)* IL-42's writer (a foreign write that preserves E-mem and E-adm); transient membership (IL-6, IL-7); `VACUUM FULL` (IL-21) | *(r15)* IL-42: none before it. Every guard that precedes C-11 ran and passed, and C-12 and C-13, which follow it, do not run (they run and pass in NC-W7-24's weakened run). IL-6 to IL-8 (F1): refused first at G-ADM or at the run's first GT (PR-1; B-0a for a superuser), so C-11 is not reached. IL-6 to IL-8 (F2): none before it, under the bypass {G-ADM (1) with PR-1a; the C-12 admission attestation}. IL-21: W-2 and W-3b both, under IL-6 (F2)'s bypass | Yes for IL-42, with no bypass. IL-6 to IL-8 (F2) only under its stated bypass. (F1) is a refusal control, and IL-21 is a combined control *(r12)*. *(r13 said "none for IL-6", which was wrong. r14 named GT-4 and C-7 for (F1), but the run's first GT refuses before them.)* |
| C-12 | IL-20 | none | yes |

  A check whose unit fixture is not rejected is unproven and blocks acceptance of the test plan.
- **NC-W7-13:** an operator that skips the lock (GT-2): an interleaved writer inside a GT window must go undetected by that GT, so that the harness proves it can observe the lock's effect; IL-12 and IL-22 must change behaviour.
- **NC-W7-14:** an operator that counts a check with a pending member: IL-1 must reach R8 (a) with the earlier-generation startup alive, and the suite must fail.
- **NC-W7-15 (H), forced pid reuse.** In a dedicated, disposable PID namespace whose init is the harness, the harness opens a handle to a stand-in process X at pid p, lets X exit and reaps it, and then creates a process Y **at the same pid p** (with `clone3` and `set_tid`, Linux 5.5 or later, or by writing `ns_last_pid`; both need `CAP_SYS_ADMIN` or `CAP_CHECKPOINT_RESTORE` in that namespace only). A weakened operator that signals by pid number must then hit Y; the handle-based operator must get `ESRCH` and leave Y alive. *(r6: r5 used a stand-in at "a known pid", which does not reproduce reuse; finding WR7-R5-06.)* **Status: specified, not implemented.** Until it has run, option H's validation is incomplete, and this blocks option H's acceptance.
- **NC-W7-16 (W):** a witness that ignores aborted transactions: the aborted-foreign case of E-f must then pass wrongly. *(r13, S11-W7-02: a standalone predicate test on the detector fixture of §6.17 (b) (i), with an aborted foreign write; its full-flow control names its bypass list.)* *(r14)* Its full-flow control uses IL-42's writer with the aborted variant and no bypass (§6.17 (b)). *(r15)* The unweakened run's first actual refusal is C-11; the weakened run asserts the wrong R8 (a) only after C-12 and C-13 actually run and pass, and is otherwise void.
- **NC-W7-17 (W)** *(r12 re-scoped, S10-W7-04)*: the closure comparison W-2 is tested as a **standalone predicate** on an independent WAL fixture: a closure recorded as E-wal before a filenode replacement and the closure resolved after it, on a separate disposable cluster; W-2 evaluated alone must report the difference, and a weakened W-2 must not. In a full run, IL-21 is a **combined** control: its `VACUUM FULL` also writes a `RelMap` record that W-3b fails, so removing W-2 alone cannot make IL-21 pass. r11's expectation "IL-21 must then pass wrongly" is withdrawn; the full-run assertion is only that IL-21 is refused (by W-3b) with W-2 disabled, and no wrong R8 (a) is claimed.
- **NC-W7-18:** an operator without C-12: IL-20 must then reach R8 (a) wrongly.
- **NC-W7-19:** a Q (B-0) and C-8 restricted to client backends and walsenders: IL-23 must then reach R8 (a) wrongly.
- **NC-W7-20 (W), combined control:** a witness without both W-3b and the closure comparison: IL-25 must then pass wrongly. It shows that the two together detect relation replacement; it does **not** isolate W-3b. An isolating fixture would need a replacement that ends on the original filenode, which cannot be produced on demand; isolation of W-3b stays open (finding WR7-R7-04). *(r13, S11-W7-02: a standalone predicate test on the detector fixture of §6.17 (b) (i), plus a full-flow control with the bypass of G-ADM and C-8 named; still a combined control.)* *(r14)* The writer is a superuser, so its full-flow control uses IL-6 (F2)'s bypass; it stays a combined control. *(r15)* That writer is IL-6 (F2)'s S2, with the bypass in full, PR-1a included.
- **NC-W7-21:** a GT without the whole-GT deadline GT-3a: IL-26 must then exceed the per-GT bound.
- **NC-W7-17b (W)** *(r9 named it; r10 defines it)*: a witness with a closure exception (the closure comparison W-2 disabled for one member of K) run on a range that also holds a `RelMap` record: W-3b must still fail C-11, so a closure exception never masks the records-level scan; a witness without W-3b must then pass wrongly. *(r12)* This is a **combined** control (W-3b with a W-2 exception), not an isolation of W-3b; isolation of W-3b stays open (NC-W7-20).
- **NC-W7-22** *(r10; r11 corrected, S10 round-2 R2-01)*: a compare-and-set without C-6b, and with no other check of the `rolreplication` requirement, run on **IL-35 (c)**: the run must then reach R8 (a) wrongly. r10 named IL-35 (a); there GT-4 still refuses on E-attr, so the control was vacuous. IL-35 (a) and (b) are kept as **overlap (redundancy) cases**, not as evidence for C-6b. *(r12, S10-W7-04: corrected)* IL-35 (c) cannot reach C in a full run: §6.1 requires the LOGIN's `rolreplication` to be false when E is recorded, so the first GT already refuses. NC-W7-22 is therefore a **standalone predicate test** (C-6b alone against the IL-35 (c) fixture and a recorded E; a weakened C-6b must accept it) with a **full-flow refusal control** (a run started in the IL-35 (c) state is refused at E recording; no R8 (a)). No full-flow wrong R8 (a) is claimed.
- **NC-W7-23** *(r10; r11 made exact)*: a compare-and-set without C-13, run on IL-36 with the server **started** with `max_worker_processes` > 0 before E was recorded (E-wprof equal at every GT, so GT-4 cannot fire): the run must then reach R8 (a) wrongly. *(r12, S10-W7-04: corrected)* That run cannot reach C: §6.1 fixes the required profile values when E is recorded, so the first GT refuses. NC-W7-23 is a **standalone predicate test** (C-13 alone against the server-profile fixture and a recorded E; a weakened C-13 must accept it) with a **full-flow refusal control** (refused at E recording; no R8 (a)).
- **NC-W7-24 (W)** *(r12, S10-W7-01; r13 restated, S11-W7-02)*: a witness whose target is `pg_current_wal_flush_lsn()` (r11's W-3c): IL-42 must then pass wrongly, while the r12 witness fails it. Both runs keep the full K, the allowlist and W-3d (ii). *(r13)* Run as a standalone predicate test on the detector fixture of §6.17 (b) (i) (foreign writes that preserve E-mem; committed asynchronously, and aborted), with a full-flow control that bypasses G-ADM and C-8 and asserts that only C-11 refuses. *(r14, S12-W7-02)* Its full-flow control now uses the IL-42 writer of §6.17 (b) and **no bypass**: every guard before C-11 runs and passes, C-11 is the first actual refusal of the r14 witness, and C-12 and C-13 do not run; with the weakened witness, C-11 passes, C-12 and C-13 actually run and pass, and the run reaches R8 (a) wrongly. If C-12 or C-13 refuses there, the control is void *(r15: r14 said "every other guard runs and passes")*. r13's bypass of G-ADM and C-8 is withdrawn: a writer admitted through it would also be refused by the C-12 attestation, and, as a superuser, by PR-1a.
- **NC-W7-25** *(r12, S10-W7-02; r13 ordered, S11-W7-02)*: a boundary that certifies the session population from the `pg_stat_activity` snapshot alone, without the drain AE-2 (r11's B-0 extended): IL-43 must then let B-0 be recorded and C-12 pass wrongly. *(r13)* The forced order and the void rule are those of §6.17 (b): the startup is accepted before AE-1, held unpublished through C, and AE-2 is the only check removed. *(r15)* AE-2 is the control's target weakening, not a bypass. The held startup is of a role of known, unrelated authority, and the run uses B-H (§6.17 (b)).
- **NC-W7-26** *(r12, S10-W7-03; r13 extended)*: an emergency GT that checks identity but not ownership (r11's F-2): in IL-31 (b) it must then issue `NOLOGIN` against the newer generation, which the harness detects. *(r13)* Also run on IL-31 (c1).
- **NC-W7-27 (W)** *(r13, S11-W7-01)*: a witness that accepts W-3's block rows without reconciling them against the record stream: IL-48 must then pass wrongly. A standalone predicate test. *(r14, S12-W7-01)* r13's own rule (record identity with one-way row membership) is now the weakened witness. IL-48 (b) must then pass wrongly, while the r14 per-record multiset refuses it, and IL-47 (the clean `COMMIT` tail) must still pass under both. Measured in `wr7-exp7` (§10.7) as a predicate over recorded scan results.
- **NC-W7-28 (W)** *(r13, S11-W7-01)*: the r12 coverage predicate (both scans reach T): IL-47 must then refuse. This is an availability control: it shows that the r12 rule fails a clean range indefinitely. It is not a safety control.
- **Unit predicates (r9 §6.13 (d), r10).** C-4, C-6, C-6b, C-7 and C-13 are each run alone against a fixture and the recorded E, separately from the whole-flow GT-4 comparison; the per-check isolation table above extends with C-6b *(r11)* (target: IL-35 (c); overlap: E recording, §6.1; isolated in the full run: **no, unit predicate only** *(r12; r11 said yes)*; IL-35 (a), (b): overlap GT-4, unit fixture only) and C-13 (target: IL-36, server-profile variant; overlap: E recording, §6.1; isolated: **no, unit predicate only** *(r12; r11 said yes)*).

## 12. Impact on W-R7, E18, U03-T45 and U03-T47 (affected clauses, PROPOSED)

| Clause (U03 r7) | Delta |
|---|---|
| §5A W-R7 (i) to (iv) | **Replace** with §6 of this amendment |
| §5A **R1** | **Add** to (a): "made as a guarded transaction (W-R7 r8 §6.2); x_N recorded" |
| §5A **R4** | **Add:** "operator terminations are guarded signals (W-R7 r8 §6.5 (iii), or §6.10 with option H)". R4 stays an early sweep, not a fence. *With option N:* **replace** R4's termination with "a request to the service to close the LOGIN's connections, waited for within R4's bound (W-R7 r8 §6.12)" |
| §5A **R5** | **Add:** "made as a guarded transaction that requires E-row = x_N; t_V, x_5 and E-ver are recorded after the acknowledgement" |
| §5A **R7** | **Replace** the accepted sentence "By its boundary, every authentication that was in progress at t_N has either been refused … or become a backend of the LOGIN that R7 finds and terminates." with: "R7 is the recovery sweep W-R7-S when it follows a return to `NOLOGIN` and precedes R5, and the final fence W-R7-F when it precedes R8 (W-R7 r8 §6.4, §6.5); each has its own guarantee (W-R7 r8 §8)". Completion evidence: **add** "t_N or t_V, the retirement probes (final fence), the size of S_N or S, each member's class, the two counted checks, and the epoch record at each" |
| §5A **R8** | **Replace** (a) with: "(a) the compare-and-set of W-R7 r8 §6.6". **Add** to the interrupted or ambiguous rule: "the repeated R7 is W-R7-S; the R7 before R8 is W-R7-F; a guarded transaction that fails or whose outcome is unknown follows W-R7 r8 §6.7". The recovery order is unchanged |
| §5A **Initial activation** | **Add:** "the creation is a guarded transaction that gives t_V and x_5; no sweep exists" |
| §5A restart table | As in §7 (two rows) |
| §14 **E18** | **Replace** "two consecutive zero checks counted only strictly after t_N + `authentication_timeout`" with: "the sweep and the final fence under W-R7 r8 §6.4 and §6.5, each within its own deadline (D_S, D_F); R8 (a) as the compare-and-set §6.6; the GT, signal and deadline bounds fixed at C-PROV" |
| §5E **R-e** *(r14, S12-W7-03)* | **Replace** the result "The operator terminates it; R7 repeats until zero; only then R8" with: "In the baseline and with option W, the operator ends it by a guarded signal (W-R7 r8 §6.5 (iii)). With option H, it ends it by the handle signal H-0 to H-4 (§6.10), and sends no signal on a binding mismatch, a stale `backend_start` or an unavailable host mechanism; the observation then fails. With option N, no signal is sent: the service closes the connection and the operator waits (§6.12), and a backend still present at the phase deadline makes the phase fail closed (`R7_unestablished`; the LOGIN stays `NOLOGIN`). In every case R7 completes only after two consecutive counted checks (§6.18 (c)); only then R8 (a)" |
| §5E **R-l** | **Replace** "only zero checks strictly after R1 (a) + `authentication_timeout` count" with "only checks counted under W-R7 r8 §6.4 (v) or §6.3 (vi) count, with t_N = R1 (a)". *(r14, S12-W7-03)* The counted offset is kept: a check counts only if its A is read at t > t_N + V_N (t_N = R1 (a), V_N = `authentication_timeout` read at R1 (a)) and after the phase anchor (§6.18 (c)). **Replace** also "or becomes a backend that R7 terminates" with "or becomes a backend that R7 ends, as R-e states for the selected option" |
| §5E **R-r** | *(r14, S12-W7-03: **replace** the row again, phase by phase. r13's replacement said that no `authentication_timeout` offset is used, and that an observation timed from R1 (a) or from an earlier t_V does not count; both statements contradicted §6.3 (vi) and §6.4 (v).)* **Replace** the row's stimulus and result with those of §12.2. *(History: r9 to r12 added items to the accepted row; r13 replaced it as a whole; r14 replaces it again.)* |
| §5E **R-o** *(r9)* | **Add:** "each anchor and deadline is the one W-R7 r9 §6.14 gives for the scenario; the E18 R8 (a)–(c) bound is kept separately". *(r14, S12-W7-03)* **Replace** "both counted zero checks are strictly after that time" with "both counted checks have their A read after this t_N + V_N, with V_N read at this t_N (W-R7 r8 §6.18 (c))", and "becomes a backend that R7 terminates" with "becomes a backend that R7 ends, as R-e states for the selected option" |
| §5E new row **R-s** | **Add:** "R-s *(W-R7 r8)* Earlier-generation authentication and authority changes across the rotation. Expected: (1) a startup that read the earlier verifier before R5 and holds its exchange open is in S of W-R7-F and is resolved before C; (2) a startup with a pre-t_N view of the LOGIN held by lock wait or `post_auth_delay` is in S_N of W-R7-S and resolved before R5; (3) a role change between GTs (toggle, verifier change, membership regrant, privileged-role change) makes the next GT or C refuse, then F-2; (4) an unknown commit at C follows F-3; (5) a restart, promotion or restore voids the run and quarantines, and *(r13)* an admission epoch attested on another server (an old primary) fails C-12 (IL-45); (6) an overlapping run is refused by C-4 or C-8, and *(r13)* a stale run whose ledger ownership has passed to a newer run, or for which a newer generation is recorded, issues no mutation at GT-4a in any GT, the emergency `NOLOGIN` included, records `R8_refused`, and leaves the newer generation's LOGIN untouched in both forced orders (IL-31 (b), (c)); (7) a signal never reaches another subject at check time, and with option H not after it either; (8) *(r15, S12-W7-03)* the baseline catalog predicates (GT-4, C-6, C-7) do **not** detect a reverted transient membership or privileged role on a predicate fixture, and a full run reaches R8 (a) through it only in the documented PB-1 residual, IL-6 to IL-8 (F2), under that control's harness-only bypass (PB-1, documented limitation). In a full run without that bypass, a non-approved writer is refused first, at G-ADM or at the run's first GT (PR-1; B-0a for a superuser), with no R8 (a) and no `ACTIVE` record, and C-7 and C-11 are not reached (IL-6 to IL-8 (F1)). With option W, C-11 is the first actual refusal of the (F2) writes, as it is of a relation-file replacement of a role catalog and *(r13)* of a foreign write inserted but not yet flushed before the lock (IL-42); with option W the run also quarantines when the WAL range is not flushed within the bound, is unreadable or recycled, or is no longer available (IL-19, IL-37), when the record stream does not reach T (IL-49), or when the block projection does not reconcile with it reference by reference (IL-48 (a) to (c), r14), while a clean range that ends in a record without block references is covered (IL-47); (9) a session that acts as the LOGIN through a membership removed before the epoch is refused by C-12 (W-R7 r8 §6.11); *(r13)* a startup held before `pgstat_bestart` blocks the drain, so B-0 is not recorded and C-12 cannot pass (IL-27, IL-43); a session whose authority cannot be bounded, because the authority history has a gap, makes C-12 refuse until it ends (IL-44); and G-ADM admits exactly the recorded retirement probes and refuses unlisted start-ups before the exchange, after which the C-12 admission-epoch item passes (positive control, IL-46)" |
| **U03-T45** | *(r11: the operative text now lists every case; the r9 and r10 parenthetical additions are folded in, S10 round-2 R2-03)* **Add cases** IL-1 to IL-46 (§11) *(r12: IL-42 to IL-46 and IL-31 (b) added)*, including IL-35 (a) to (c); the negative controls NC-W7-1 to NC-W7-26 and NC-W7-17b with the per-check isolation table, each labelled as a standalone predicate test or a full-flow control (§6.16 (d)); the detector-isolation tests of W-3e; the unit-predicate tests of §6.13 (d) and §11 (C-4, C-6, C-6b, C-7, C-13); GT lock timeout; each compare-and-set check (C-1 to C-10 with C-6b, C-12 and C-13; C-11 with option W) rejecting its unit fixture; F-2 after each failure; D_S and D_F expiry; initial activation via the creation GT. *(r13)* Also IL-31 (c), IL-47 to IL-49, NC-W7-27 and NC-W7-28, and the controls restated in §6.17 (b): each WAL-witness control runs as a detector fixture and as a full-flow control with its documented bypass list. *(r14)* Also: IL-48 (b) and (c); NC-W7-27 against r13's rule; IL-6 to IL-8 as (P), (F1) and (F2); IL-42 and NC-W7-24 as full-flow isolation controls without a bypass; and the R-r stimuli (1) to (9), with their before / equal / after observations. Every full-flow control asserts its exact set of refusing checks (§6.17 (b)). *(r15)* That set is the run's first actual refusal: the control asserts that every guard before it ran and passed and that nothing after it ran. A negative control names its target weakening. A collateral bypass is used only for a second approved-operator session (IL-6 to IL-8 (F2), IL-9, IL-21, IL-25, IL-28, IL-31 (b) and (c), NC-W7-20, NC-W7-26; §6.17 (b) (iii)). Cases marked W or H apply only with that option. **Replace** "only zero checks strictly after t_N + `authentication_timeout` count" with "only checks counted under W-R7 r8 §6.4 (v) or §6.3 (vi) count" |
| **U03-T47** | I-ROT is **R-a to R-s**, so T47 has **62** rows. R-s maps to the T45 cases above. The 61 existing mappings are unchanged and stay distinct from the R-s row. *(r9)* The rows for R-l, R-o and R-r are re-bound to §6.14 and the T45 cases IL-27 to IL-34 and NC-W7-17b. *(r11)* The R-s row binds IL-1 to IL-41 through the R-s item each names in the last column of §11 (IL-35 and IL-36: item (3); IL-37: item (8); IL-38 to IL-41: item (7)), with NC-W7-1 to NC-W7-23 and NC-W7-17b as the sensitivity controls of those items; the full semantic binding of all 62 rows remains **open** for the independent review (the count is arithmetic only). *(r12, S10-W7-05)* r11's statement that every IL row named an R-s item was false for eight rows (IL-12, IL-15 to IL-19, IL-22, IL-26). r12 binds every IL row explicitly in §11's last column (§6.16 (e)): IL-12, IL-22 and IL-26 to R-h, with the E18 GT bound in T45; IL-15 to R-l and R-r stimulus (4); IL-16 to R-h; IL-17 to R-r (1); IL-18 to R-r (2) as the positive control; IL-19 and IL-42 to R-s (8); IL-43, IL-44 and IL-46 to R-s (9); IL-45 to R-s (5). These add T45 cases to existing T47 rows and change no accepted row's stimulus or result. The 62 rows keep their accepted semantics except the R-l, R-o and R-r deltas above and the new R-s row: P-1 to P-15, R-a to R-k, R-m, R-n, R-p, R-q, A-1 to A-20 and F-1 to F-8 are not changed by W-R7; the per-row verification stays open for the independent review. *(r13, S11-W7-03)* R-r is replaced as a whole and R-s's items (5), (6), (8) and (9) are expanded (§6.17 (c)); IL-47 to IL-49 bind to R-s (8) and IL-31 (c) to R-s (6). §12.1 lists all 62 rows with their W-R7 status; the per-row semantic verification stays open for the independent review. *(r14, S12-W7-03)* R-e becomes option-conditional; R-l and R-o keep the counted offset and become option-conditional; and R-r is replaced again, phase by phase. §12.1 re-reviews the 62 rows. *(r15, S12-W7-02 and S12-W7-03 residuals)* R-r's result (5) and R-s item (8) are restated. Result (5) now requires refusal and recovery before a fresh trusted epoch with fresh anchors. In item (8), "not detected" is scoped to the predicate fixture and the bypassed PB-1 residual. No other row's stimulus or result changes in r15, and §12.1's counts stand |
| C-PROV (Register) | **Add** items: PR-1 to PR-4, with PR-1b and PR-2a *(r12)*; PR-5 (option W) and PR-6 (option H) if selected; the epoch-boundary route of §6.11 (B-H audit, or B-S by restart or by ending sessions); the D_S, D_F, GT and signal bounds; PB-2; the residuals of the options not selected. No fence-role item |
| R2, R3, R6, R8 (b) and (c), §8, R-k *(r14: R-e and R-o removed from this row; r9 amended R-o, and r14 amends R-e, R-l and R-o in the rows above)* | Unchanged in wording: each refers to W-R7, which then means this rule |

### 12.1 U03-T47 row crosswalk (r13, S11-W7-03; r14 re-reviewed, S12-W7-03; the author's mechanical listing, not a semantic proof)

Each row of the accepted U03 r7 §5E tables, with what W-R7 does to it. "Not affected" means no clause of this amendment names the row or a step it exercises. The semantic verification of every row stays with the independent review. *(r15)* r15 changes only the wording of R-r's result (5) and of R-s item (8). No row changes group, and the counts stand.

| Group | Rows | Count | Status under W-R7 r14 (unchanged in r15) |
|---|---|---|---|
| I-PUB | P-1 to P-15 | 15 | Not affected (publication and revocation, §5B and §5C) |
| I-AUTH | A-1 to A-20 | 20 | Not affected (authentication completion) |
| I-ADM | F-1 to F-8 | 8 | Not affected (failed-attempt admission) |
| I-ROT, unchanged | R-b, R-c, R-f, R-g, R-i, R-j, R-m, R-n, R-p, R-q | 10 | Wording and expected result unchanged; no step they exercise is redefined in a way that changes the result |
| I-ROT, wording unchanged, a referenced step redefined | R-a (R1 (a) is a GT), R-d (R8 (a) is the compare-and-set C), R-h (receives the T45 cases IL-12, IL-16, IL-22, IL-26), R-k (the repeated R7 is W-R7-S; its termination reads as R-e, r14) | 4 | Expected result unchanged; the referenced step means the W-R7 r8 rule (§12 rows R1, R4, R7, R8) |
| I-ROT, amended | R-e (result option-conditional, r14), R-l (clause replaced, r9; offset kept and termination option-conditional, r14), R-o (sentence added, r9; offset and termination, r14) | 3 | As §12 states |
| I-ROT, replaced | R-r | 1 | Replaced as a whole (r13), and again phase by phase (r14) |
| New | R-s | 1 | New row (items (1) to (9)) |
| **Total** | | **62** | 15 + 20 + 8 + 18 + 1 |

### 12.2 U03-T47 R-r replacement (r14, S12-W7-03)

This replaces the stimulus and result of the accepted §5E R-r row as a whole (§12).

**Stimulus.** Phase by phase (W-R7 r8 §6.14, §6.18 (c)). t_N is the latest effective return to `NOLOGIN` before the phase, and V_N is `authentication_timeout` read in that GT. "Before / equal / after" means observations whose A is read at t_N + V_N − 1 ms, exactly at t_N + V_N, at + 1 ms and at + 2 ms.
1. **Initial activation.** The creation GT is acknowledged at t_V = t_N. W-R7-F observations before / equal / after.
2. **Rotation.** R1 (a) at t_N, R2 to R4, the R5 GT at t_V, R6, then W-R7-F:
   - (2a) with t_V < t_N + V_N, observations after t_V, before / equal / after;
   - (2b) with t_V > t_N + V_N, one observation before t_V (which meets the offset but not the anchor), then the first observation after t_V and two more.
3. **Unknown outcome.** An interrupted or ambiguous R8, or an old-secret probe that succeeds or whose result is lost. F-3's immediate-disable GT gives a new t_N'. W-R7-S observations are made before / equal / after against t_N' + V_N', plus one whose A is read after the original R1 (a) + V_N but before t_N' + V_N'. Then a fresh R5 (a new t_V'), R6 and W-R7-F as in (2), with t_N'.
4. Each of (1) to (3) with an unresolved member of S or S_N.
5. Each of (1) to (3) with E changed by another subject between the two after-offset observations. *(r15)* The change is detected by the GT that contains or brackets the next observation (GT-4).
6. A failed guarded transaction, or missing retirement evidence.
7. Each scenario row of W-R7 r9 §6.14, interrupted at its anchor.
8. An observation that ends exactly at its phase deadline; one that would start at it; and an R8 (a) `COMMIT` acknowledged only after D_F.
9. The termination in each of (1) to (3) under the selected option: a guarded signal (baseline, W); the handle signal with each H-0 and H-2 rejection (H); a service close with a connection that does not close by the deadline (N).

**Result.**
1. **(1) to (3).**
   - The observations before and exactly at the offset do not count.
   - The + 1 ms and + 2 ms observations are the two consecutive counted checks if each is valid under E, comes after the phase's S-defining observation, has S or S_N resolved by positive evidence, and ends strictly before its deadline.
   - In (2b), the observation before t_V does not count, because S is not yet defined; the counted checks are two observations after the S-defining one.
   - In (3), the observation after the original offset but before t_N' + V_N' does not count, and the sweep's two counted checks come before the fresh R5. W-R7-F then counts against t_N' and t_V': an observation after t_N' + V_N' and after its S-defining observation counts, whatever earlier anchor it is also later than.
   - In every case, two consecutive counted checks come before C (fence) or R5 (sweep), and the fence's retirement probes follow its second counted check.
2. **(4)** None counts until every member is resolved by positive evidence.
3. **(5)** *(r15, S12-W7-03: r14 restarted counting inside the same epoch)*
   - The GT that sees the change aborts at GT-4, and every earlier observation and counted check is void (§6.1).
   - The run refuses and recovers as §6.7 prescribes. F-0 classifies the failure. Then F-1: no counted check, no R8 (a) and no `ACTIVE` record. Then F-2: on the authenticated primary, with the exact LOGIN identity and GT-4a verified, the emergency `NOLOGIN` GT, after which the epoch is closed. A run that fails GT-4a issues no mutation, the emergency `NOLOGIN` included.
   - Nothing of the closed epoch counts again. A retry counts only in a fresh trusted epoch with fresh anchors (§6.4 (vi), §6.14). For a final fence, that is a new R5 GT, a new t_V and a new S. For a sweep, it is a new first observation after the latest effective return to `NOLOGIN`, and so a new S_N.
4. **(6)** Not established.
5. **(7)** The outcome that W-R7 r9 §6.7 F-0 assigns: pre-commit, F-1; unknown, F-3, with the sweep before a fresh R5.
6. **(8)** The observation is failed, the statement is not started, and the outcome is unknown (F-3). No counted check and no `ACTIVE` result follows.
7. **(9)**
   - Baseline, W and H: the LOGIN row is ended and is absent from a later A. An H rejection sends no signal and fails the observation.
   - N: a row still present at the phase deadline makes the phase fail closed (`R7_unestablished`), and the LOGIN stays `NOLOGIN`.
   - No other subject is signalled.

## 13. Traceability

### 13.1 Exact-copy verification

| Copied block | Source (A1 r3 at `d73746f`) | Lines in source | SHA-256 of the block (LF, source) | SHA-256 here |
|---|---|---|---|---|
| P0–P8 table | `Post_PR30_U03_Amendment_A1_r3.md` | 107–117 | `f2f5a8653e11ef2724aaac6a5e3ac1ce21e3c8dfac47356dee38fb309a3f090e` | `f2f5a8653e11ef2724aaac6a5e3ac1ce21e3c8dfac47356dee38fb309a3f090e` (identical) |
| §4.4 (ii), (iii), (iv) | `Post_PR30_U03_Amendment_A1_r3.md` | 128–147 | `3b9b8c929c4d190151a0d31f19e97dd9c241a12e2eae6ec2322070d1bad95ced` | `3b9b8c929c4d190151a0d31f19e97dd9c241a12e2eae6ec2322070d1bad95ced` (identical) |
| §4.4 (vi), (vii) | `Post_PR30_U03_Amendment_A1_r3.md` | 153–169 | `a187fd90da03a36e7728b6d35a462a40c788a8ce0d698355aca4e98e99910ea8` | `a187fd90da03a36e7728b6d35a462a40c788a8ce0d698355aca4e98e99910ea8` (identical) |
| §4.5 claim, points 1–10, what is not used | `Post_PR30_U03_Amendment_A1_r3.md` | 173–219 | `73147aa55a634d0172a88c5fda3eb9ff383145f047ab341432e50128199b6282` | `73147aa55a634d0172a88c5fda3eb9ff383145f047ab341432e50128199b6282` (identical) |

### 13.2 Source to successor

| Source | Here | Change |
|---|---|---|
| A1 r3 §4.3 P0–P8 | §4.1 | exact copy; P6 not used |
| A1 r3 §4.4 (i) anchors | §6.4 (i), §6.5 (i) | replaced by the A1 r4 anchors (t_N with x_N; t_V with x_5) |
| A1 r3 §4.4 (ii), (iii), (iv), (vi), (vii) | §6.3 | exact copy, with the reading rules under it |
| A1 r3 §4.4 (v) continuity (fence role) | §6.1, §6.2 GT-4 | replaced (as in A1 r4) |
| A1 r3 §4.5 | §8.1 | exact copy |
| A1 r3 §4.7 residuals | §9.3 (signal window), §5 PR-1 (threat model), §6.8 (availability), PR-4 (version) | the fence-role inheritance item is withdrawn |
| A1 r3 §4.8 deltas | §12 | superseded by the A1 r4 / r5 deltas |
| A1 r4 §4 P9–P15 | §4.2 | unchanged in meaning; P9 re-verified (author) |
| A1 r4 §5 PR-1–PR-4 | §5 | unchanged; PR-5, PR-6 added for the options |
| A1 r4 §6.1–§6.7 | §6.1, §6.2, §6.4–§6.8 | unchanged in meaning; E-lsn, C-11, F-4/F-5 additions marked *(option W)*; option H added |
| A1 r4 §7 | §7 | unchanged; option W notes |
| A1 r4 §8 | §8.2–§8.4 | unchanged; §8.5 added |
| A1 r4 §9 PB-1–PB-3 | §9 | expanded into alternatives, recommendations and decisions |
| A1 r4 §10 | §10.2 | unchanged; §10.3 added |
| A1 r4 §11 | §12 | references renamed to this amendment; IL / NC cases added |
| A1 r4 §2, §12 "A1-core … not merged" | header, §2, §14 | **corrected**: A1-core is effective since the PR #41 merge |
| r5 → r6 (review of `d745dce`) | §4.2 P9, §6.1, §6.2, §6.6, §6.7, §6.9, §6.11, §6.12, §8.2, §8.4, §8.5, §9, §10, §11, §12, §14, §15 | dispositions in §16.1 |
| r6 → r7 (delta review of `74bbe74`) | header, §4.2 P9, §6.2 GT-3a, §6.6 C-8, §6.9 W-3b, §6.11 B-0/B-0a/B-S, §7, §8.3, §10.4, §11, §12, §14, §15 | dispositions in §16.2 |
| r7 → r8 (delta review of `92334c6`) | §4.2 P9, §5 PR-1a, §6.2 GT-3a, §6.11 B-0, §11 NC-W7-20, §14, §16 | dispositions in §16.3 |
| r9 → r10 (S10 delta review of r9 at `5bc80eb`) | header, §4.3 P16, §6.1 E-attr/E-wprof/E-walcfg, §6.6 C-6b/C-11/C-13, §6.7 F-0 order and F-1/F-5, §6.10 H-0/H-2, §6.15, §8.5, §8.6, §10.4, §11 IL-27 to IL-41 and NC-W7-17b/22/23, §12 T45, §15.1, §16 | dispositions in §16.5 |
| r10 → r11 (S10 round-2 delta review of r10 at `553ae97`) | header, §1, §4.3 P16, §6.6, §6.14, §7, §8.3, §10.4, §10.5, §11 IL-35 and NC-W7-22/23, §12 T45/T47, §16 | dispositions in §16.6 |
| r11 → r12 (S10 consolidated independent technical review of r11 at `bb89973`) *(r13: row added; r12 omitted it)* | header, §6.9, §6.16, §10.4, §11 IL-31, IL-42 to IL-46 and NC-W7-24 to NC-W7-26, §12, §15, §16 | dispositions in §16.7 |
| r12 → r13 (S11 consolidated independent delta review of r12 at `30271bc`) | header, §1, §6.9 W-3c, §6.16 (a), (b), §6.17, §10.4, §10.6, §11 IL-31, IL-42, IL-47 to IL-49 and NC-W7-16, 20, 24 to 28, §12 R-r, R-s, T45, T47, §12.1, §16 | dispositions in §16.8 |
| r13 → r14 (S12 consolidated independent review of r13 at `e2560089`) | header, §1, §6.9 W-3c, §6.17 (a) (4), (b), (c), §6.18, §10.4, §10.7, §11 IL-6 to IL-8, IL-21, IL-42, IL-48, NC-W7-16, NC-W7-20, NC-W7-24, NC-W7-27 and the C-11 row, §12 R-e, R-l, R-o, R-r, R-s, T45 and T47, §12.1, §14.1, §16 | dispositions in §16.9 |
| r14 → r15 (S13 consolidated independent runtime verification and delta review of r14 at `2adcda7`) | header, §1, §6.1, §6.4 (vi), §6.6, §6.17 (b), §6.18 (b) to (d), §11 IL-6 to IL-9, IL-21, IL-25, IL-28, IL-31, IL-42, NC-W7-1 to NC-W7-12 (C-8, C-9 and C-11 rows), NC-W7-16, NC-W7-20, NC-W7-24, NC-W7-25, §12 R-s (8), U03-T45, U03-T47, §12.1, §12.2 (5), §16 | dispositions in §16.10 |
| A1 r1–r4 copies of A1-1, A1-3, AT-04-M1 and the annex index entry IDX-1 | — | **not carried**: effective through A1-core; the annex index is `main`'s and is not touched |

## 14. Gates

- **W-R7 / A1-2: BLOCKED** until PB-1, PB-2 and PB-3 are **resolved** as A1 r4 §9 defines it, an independent review accepts this amendment, and the Owner merges it. *Resolved* means established, not chosen:
  - **PB-1:** a serialized or reliably versioned epoch over all role-administration authority, enforced by C-PROV (A1 r4's wording). Here: the selected route (W + P + B, with PR-1a enforced by C-PROV) specified, validated in disposable tests (including the open W-3a and W-3b source checks and the re-run of E-f, §10.4) and accepted by independent review. Owner risk acceptance (option A) is **not** a way to resolve PB-1 under A1 r4; selecting it would change the gate.
  - **PB-2:** established by C-PROV (PR-3).
  - **PB-3:** a reviewed host-side mechanism (option H, validated, NC-W7-15 run), or no signal boundary at all (option N, validated), or an explicit, reviewed Owner risk acceptance that keeps the accepted availability requirement (option S); A1 r4 lists the first and last.
  - OD-W7-3, OD-W7-4 and OD-W7-7 select routes; they do not resolve anything by themselves.
  Only if the Owner selects OD-W7-5 (b), or option A for PB-1, does the gate change; each is then an explicit Owner amendment of A1 r4's gate, not an author reading. *(r7: r6 required decisions only for PB-1 and PB-3; finding WR7-R6-03.)*
- **U03-T45** and the amended **U03-T47**: AMENDMENT-DEPENDENT.
- **C-PROV:** not authorized. **No live procedure:** no operator procedure, no live database access, no production mutation.
- **T46** and **C-PUBLIC-H:** BLOCKED. Raw M6: CONTRACT-OPEN (separate amendment M6-PX).
- **U01 / G-IND, C-REVAL, Q-F, BatchA, U03 implementation acceptance:** preserved, unaffected.
- **A1-core:** effective; not reopened.

The author cannot accept this amendment, and no review report is gate approval.

### 14.1 Design readiness, operational qualification and acceptance order (r14)

Design readiness and operational qualification are separate. A design that a review finds coherent is not thereby operable, and nothing operational follows from this text.

| Item | Design readiness (this text) | Operational qualification (not done; outside this amendment) |
|---|---|---|
| WAL witness (option W): target, coverage, per-reference projection, allowlist, closure, decoder rule | Specified: W-3 to W-3e, §6.16 (a), §6.17 (a). `wr7-exp6` and `wr7-exp7` measure `pg_walinspect` premises only | W-3a and the `block_ref` rendering checked against REL_16_16; E-f re-run with the full K; IL-19, IL-21, IL-25, IL-37, IL-42 and IL-47 to IL-49 run with their controls; PR-5 retention operated |
| Admission epoch and authority: AE-1 to AE-3, G-ADM, C-12, PR-1a, PR-1b, B-H or B-S | Specified, with the guard inventory and the control kinds (§6.17 (b)) | The C-PROV admission controller, drain, audit and history operated and audited; IL-20, IL-27, IL-43 to IL-46 and NC-W7-25 run. PB-1 is **unsatisfied** |
| Recovery ownership: GT-4a, PR-2a | Specified | The C-PROV ledger operated; IL-31 (b), (c) and NC-W7-26 run |
| Fencing and counted offsets: §6.3 to §6.5, §6.14, §6.15 (c), §6.18 (c) | Specified, with R-r's oracle (§12) | The T45 cases and the R-r stimuli run on a disposable cluster |
| Authenticated primary, failover and restore (PR-3) | Stated as a precondition | C-PROV establishes it. PB-2 is **unsatisfied** |
| Signal boundary: option H or N | Specified (§6.10, §6.12) | H: host custody established, and H-0 to H-4, IL-38 to IL-41 and NC-W7-15 run and accepted; otherwise N qualified. PB-3 is **unsatisfied** |

**Acceptance order.** Each step needs the one before it, and none is taken here:
1. an independent review of this revision at its exact SHA, with its findings closed;
2. Owner decisions on any route still open (OD-W7-3 to OD-W7-7 are directed, §15);
3. C-PROV authorization, with PB-2 established before any merge (OD-W7-5 (a));
4. operational qualification of the selected routes for PB-1 and PB-3 on disposable infrastructure, with the T45 and amended T47 cases run;
5. an independent acceptance of that evidence, with PB-1 to PB-3 **resolved** in A1 r4's sense (§14);
6. the Owner's merge.

Until then W-R7 stays **BLOCKED**, and the accepted U03 r7 text stays in force.

## 15. Owner decision packet

| ID | Decision | Options | Author recommendation | Blocks |
|---|---|---|---|---|
| OD-W7-3 | How PB-1 is satisfied | W + P + B (WAL witness, control-plane audit, epoch boundary); P + B only; A (risk acceptance, which changes A1 r4's gate, §14) | *(r9)* **W + P + B as a conditional design**, with strict readable WAL to one target (W-3c), full-K decoding or conservative rejection (W-3d), the bounded witness, a complete authority audit and the B boundary (§6.13 (b)). It carries the highest database evidence burden. P + B could substitute only with proven prevention or equivalent trustworthy versioning across all ingress paths. A accepts unobserved transient authority. Deferral keeps PB-1 open | W-R7 |
| OD-W7-4 | How PB-3 is satisfied | H (process handle; needs PR-6); N (no operator termination); S (SQL signal with risk acceptance) | *(r9)* **H only if** the host identity and the least-authority mechanism of §6.13 (e) can be operated and independently qualified (highest custody and privilege footprint); otherwise **N** after a deterministic bounded-drain qualification. S keeps native race exposure and needs its own risk decision. Deferral keeps PB-3 open | W-R7 |
| OD-W7-5 | PB-2 route and gate *(r9: recommendation unchanged — keep (a); negative evidence must include a wrong server or certificate, an old primary, a restored state, a stale ledger and an unknown outcome)* | (a) keep A1 r4's gate: PB-2 must be established by C-PROV before W-R7 r8 is merged, and authorize C-PROV planning to establish PR-3 (TLS `verify-full` against a C-PROV CA, server key outside the data directory, SCRAM channel binding, certificate issuance and routing, restore, promotion and key custody); or (b) change the gate: allow the planning merge with W-R7 explicitly non-operational until PB-2 is established (an operation gate) | (a), with C-PROV planning authorized; (b) only by the Owner, because it changes A1 r4's gate | W-R7 merge (a) or operation (b) |
| OD-W7-6 | Publication and review | authorize publication of this branch as one Draft Planning Amendment PR; commission an independent review bound to the exact SHA | *(r9)* yes: authorize the one Draft PR now that the bounded r9 revision is reviewable, or explicitly solicit a design review of its exact diff; formal PR state and authorization are pending | review |

| OD-W7-7 | Epoch-boundary route (§6.11) | B-H (complete C-PROV audit from the LOGIN's creation); B-S by a controlled restart before each run; B-S by ending other subjects' pre-epoch sessions under C-PROV | *(r9)* **B-H only with independently complete authority history**; otherwise **B-S restart with admission isolation and a verified clean server epoch** (§6.13 (b)); ending other subjects' sessions only with explicit, reviewed Owner approval of that availability cost. Deferral leaves C-12 unsatisfied | W-R7 |

**Owner directions of 2026-12-20 (r12; recorded, design revision only).** The Owner directed, for this revision:
- **OD-W7-3:** W + P + B as the design route.
- **OD-W7-4:** H after qualification (H-0 to H-4, IL-38 to IL-41 and NC-W7-15 run and independently accepted); otherwise N.
- **OD-W7-5:** preserve (a): A1 r4's gate stands, and PB-2 must be established by C-PROV before W-R7 can be merged.
- **OD-W7-6:** continue the existing Draft PR #44; no duplicate PR. Publishing r12 to it needs its own bounded publication authorization.
- **OD-W7-7:** B-H with proven complete history; otherwise a qualified B-S (by restart, with the admission epoch and G-ADM of §6.16 (b)). Ending other subjects' sessions is not directed.

These directions select routes for the design. They do not resolve PB-1, PB-2 or PB-3 (§14), authorize no C-PROV, operator procedure, host agent or implementation, and W-R7 stays **BLOCKED**. The author recommendations in the table above are kept as history.

Merge order relative to M6-PX is the Owner's choice; neither depends on the other.

### 15.1 Decision matrix (r10, R9-N6; no selection is made here)

*(r12)* The Owner's 2026-12-20 directions are recorded in §15; this matrix stays as the analysis behind them.

| ID | Option (recommended first) | Alternatives | Risks of the recommendation | Acceptance criteria | Downstream consequences, incl. availability |
|---|---|---|---|---|---|
| OD-W7-3 (PB-1) | **W + P + B** as a conditional design | P + B only; A (risk acceptance, changes A1 r4's gate) | Highest evidence burden: `pg_walinspect` in the LOGIN's database, readable WAL to T, conservative rejection may refuse runs after any role-catalog maintenance (availability cost L-W1) | W-3a/W-3b source checks accepted; E-f re-run with full K; W-3e detector tests and IL-21, IL-25, IL-37 pass; PR-1a enforced and audited by C-PROV; independent review accepts | WAL retention sized to D_S + D_F (slot or `wal_keep_size`); a role-catalog `VACUUM FULL`/`REINDEX` during an epoch fails the run; P + B needs proven prevention across all ingress paths, with no concrete mechanism yet; A leaves transient authority unobserved |
| OD-W7-4 (PB-3) | **H** only if host identity and least authority can be operated and independently qualified; otherwise **N** | S (SQL signal with risk acceptance) | H needs a host agent with `CAP_KILL` in the server's PID namespace (largest custody footprint); N depends on the service draining cooperatively | H: H-0 to H-4, IL-38 to IL-41 and NC-W7-15 pass; N: a bounded drain with N-3 fail-closed qualified; S: a separate reviewed risk decision | H: C-PROV host custody and audit; N: a stuck LOGIN connection fails the phase at its deadline (rotation availability), no other subject is touched; S: native signalling race stays |
| OD-W7-5 (PB-2) | **(a)** keep A1 r4's gate; C-PROV establishes PR-3 | (b) allow the planning merge with W-R7 non-operational | (a) delays any W-R7 merge until C-PROV exists | Negative evidence: wrong server or certificate, old primary, restored state, stale ledger, unknown outcome | (a) C-PROV planning must cover TLS `verify-full`, channel binding, routing, restore and promotion; (b) is an explicit Owner amendment of the gate |
| OD-W7-6 (publication) | Authorize one Draft Planning Amendment PR for this branch and commission an independent review of its exact SHA | Keep local; review the exact diff only | None beyond the review effort | The PR is Draft, docs-only, at the exact SHA; the review is independent (not author-commissioned) | Publication needs the agent publishing identity (`DEVELOPMENT_WORKFLOW.md` §5.6); until then the branch stays local |
| OD-W7-7 (epoch boundary) | **B-H** only with independently complete authority history; otherwise **B-S by restart** with admission isolation and a verified clean server epoch | B-S by ending other subjects' pre-epoch sessions | B-H depends on an audit nobody can complete retroactively for old roles; B-S restart is a server outage | B-H: audit complete from the LOGIN's creation GT; B-S: C-PROV-attested restart, admission isolated until C-12, IL-20 and IL-27 pass | B-S restart takes the whole server down for every subject once per run; ending sessions interrupts other subjects and needs explicit, reviewed Owner approval |
| Worker profile and walsender exclusion (§6.15 (a), (b); part of OD-W7-3 / C-PROV) | Run each epoch on a server started with `max_worker_processes` = 0 and `max_logical_replication_workers` = 0; the LOGIN `NOREPLICATION` | A source-level proof of parallel-worker registration and exit coverage (would allow workers) | No parallel query, no logical replication and no extension background workers **for every workload on that server** during the epoch; changing the profile needs a restart (itself an E-inc change) | IL-35, IL-36, NC-W7-22, NC-W7-23 pass; the REL_16_16 source check of §10.4 accepted | Server-wide availability and performance cost borne by all subjects, not only the LOGIN; the walsender exclusion affects only the LOGIN (replication by other roles is unaffected). Approval: the Owner, with the C-PROV operator, because it changes the server's operating profile |

## 16. Change record

| Version | Date | Change |
|---|---|---|
| W-R7 r5 (standalone, proposed) | 2026-12-16 | Standalone successor of A1 r4 on a fresh branch from `main` `6c60de3`, after the A1-core merge. Incorporates A1 r3 P0–P8, §4.4 (ii)–(iv), (vi), (vii) and §4.5 exactly; carries A1 r4's design unchanged in meaning; drops A1-1, A1-3, AT-04-M1 and IDX-1; corrects the stale "A1-core not merged" wording; re-verifies P9's source lines (author); adds PB-1 to PB-3 analyses with Owner-selectable options W and H, experiments E-f and E-g, interleaving specifications and negative controls, traceability and the decision packet. W-R7 stays **BLOCKED**. |
| W-R7 r6 (proposed) | 2026-12-16 | Addresses the non-author review of r5 at `d745dce` (§16.1): P9 restated in snapshot-visibility form; epoch boundary B and C-12 for pre-epoch delegated authority; WAL closure K with the TOAST index, a closure comparison and an exact allowlist with its proof obligation; GT timeouts set before the lock; per-check isolation table replacing "skip one check"; NC-W7-15 forced pid reuse specified and marked not implemented; one gate rule (A1 r4's), with the looser rule as OD-W7-5 (b); option N normative text. W-R7 stays **BLOCKED**. |
| W-R7 r7 (proposed) | 2026-12-16 | Addresses the delta review of r6 at `74bbe74` (§16.2): Q, B-0a and C-8 over every backend type with a session identity, including background workers, and the superuser `SET SESSION AUTHORIZATION` path; records-level WAL scan W-3b; the gate restated as A1 r4's "resolved" (established, not chosen); whole-GT client deadline GT-3a; stale C-ranges corrected; IL-23 to IL-26, NC-W7-19 to 21. W-R7 stays **BLOCKED**. |
| W-R7 r8 (proposed, not reviewed) | 2026-12-16 | Addresses the delta review of r7 at `92334c6` (§16.3): PR-1a single superuser session per epoch as a C-PROV dependency for the post-B-0 `SET SESSION AUTHORIZATION` path; P9 and G-S marked conditional on two unverified premises; unknown cancel or rollback handled fail-closed; NC-W7-20 labelled a combined control; change-record table repaired. **Not reviewed:** the review loop stops here, and r8 goes to an independent human review at its exact SHA. W-R7 stays **BLOCKED**. |
| W-R7 r9 (proposed, not reviewed) | 2026-12-19 | Bounded correction for the Post-PR42 consolidated independent review of r8 at `bf7e9bc` (§16.4): one locked WAL target with complete readable coverage, full-K rewrite handling and detector isolation (W-3c to W-3e); admission-in-progress, effective roles, the P9 profile restriction and derivative-worker prohibition, the C-PROV authority epoch and B-H/B-S preconditions (§6.13 (b)); pre-commit versus unknown outcome, identity verification, verified release (F-0, F-2, F-3, GT-3b); the single scenario/anchor/deadline table §6.14 and the R-r/R-o/T45/T47 deltas; PB-2/PB-3 kept operational with H's host and identity requirements; OD-W7-3 to 7 recommendations restated. A1-core and IDX-1 unchanged. No backend implementation. W-R7 stays **BLOCKED**. |
| W-R7 r10 (proposed, not reviewed) | 2026-12-20 | Bounded correction for the S10 delta review of r9 at records head `5bc80eb` (author-commissioned non-author model, bundle-based; not independent closure; §16.5): walsender exclusion bound to E-attr and C-6b; worker profile E-wprof and C-13 with `max_worker_processes` = 0 (r9's user-settable `max_parallel_workers` route withdrawn, `wr7-exp5`); E-walcfg and C-11 over [E-lsn, T); F-0 before F-1 and F-1 limited to verified pre-commit; the exact deadline boundary; H-0 and the extended H-2; §8.6 restated proofs with precedence over §8; IL-27 to IL-41, NC-W7-17b, NC-W7-22, NC-W7-23 defined; §15.1 Owner decision matrix with availability consequences. Copied blocks and A1-core/IDX-1 untouched. W-R7 stays **BLOCKED**. |
| W-R7 r11 (proposed, not reviewed) | 2026-12-20 | Bounded correction for the S10 round-2 delta review of r10 at `553ae97` (author-commissioned non-author model, bundle-based; not independent closure; §16.6): P16 rewritten as three change kinds with their detectors; NC-W7-22 re-targeted to the isolating fixture IL-35 (c) and NC-W7-23 made exact; the compare-and-set checks named in full in §6.6, §6.14, §7, §8.3, §10.4 and §12 U03-T45/T47 (IL-1 to IL-41 in T45; R-s binding in T47); run `wr7-exp5` added to §1 and §10.5 with its evidence hash. PB-1 to PB-3 unsatisfied; W-R7 BLOCKED |
| W-R7 r12 (proposed, not reviewed) | 2026-12-20 | Bounded correction for the S10 consolidated independent technical review of r11 at `bb89973` (§16.7): WAL target T = the insertion frontier captured after the lock, with a bounded flush wait and coverage for both scans (§6.16 (a)); the C-PROV admission epoch with drain, unknown-authority refusal, the admission gate G-ADM for the retirement probes and the C-12 recheck (§6.16 (b), PR-1b); ledger ownership GT-4a in every GT, emergency GTs included (§6.16 (c), PR-2a); predicate tests separated from full-flow controls (§6.16 (d)); every §11 row bound for U03-T47 (§6.16 (e)); IL-42 to IL-46, IL-31 (b), NC-W7-24 to NC-W7-26; Owner directions OD-W7-3 to OD-W7-7 recorded (§15). Copied blocks, A1-core and IDX-1 untouched. PB-1 to PB-3 unsatisfied; W-R7 BLOCKED |
| W-R7 r13 (proposed, not reviewed) | 2026-12-20 | Bounded correction for the S11 consolidated independent delta review of r12 at `30271bc` (§16.8). Changes: WAL coverage from W-3b's contiguous record stream through T, with W-3's block projection reconciled by record identity (§6.17 (a)); every WAL-witness control as a detector fixture plus a full-flow control with a documented bypass, NC-W7-25's forced order and IL-31 (c) ownership transfer (§6.17 (b)); R-r replaced as a whole, R-s expanded, and an author crosswalk of the 62 T47 rows (§6.17 (c), §12.1); the §10.4 REL_16_16 erratum with the author's line re-reading (§6.17 (d)). Adds IL-47 to IL-49, NC-W7-27, NC-W7-28 and disposable run `wr7-exp6` (§10.6). Copied blocks, A1-core and IDX-1 untouched. PB-1 to PB-3 unsatisfied; W-R7 BLOCKED |
| W-R7 r14 (proposed, not reviewed) | 2026-12-21 | Bounded correction for the S12 consolidated independent review of r13 at `e2560089` (§16.9), made in place rather than as another precedence layer. Changes: the block projection is reconciled per record, as multisets of named and projected references in both directions (§6.17 (a) (4)); one guard inventory, predicate fixtures distinct from full-flow controls, and isolation claimed only where the writer leaves every other guard passing, with IL-42 / NC-W7-24 needing no bypass and IL-6 to IL-8 run as (P), (F1) and (F2) with the PB-1 residual named (§6.17 (b), §11); R-r replaced phase by phase with the counted offset t_N + V_N restored, before / equal / after stimuli, the E guard and the option-conditional termination, with R-e, R-l and R-o amended and §12.1 re-reviewed (§12); the topic map (§6.18); design readiness separated from operational qualification, with the acceptance order (§14.1); disposable run `wr7-exp7` (§10.7). Copied blocks, A1-core and IDX-1 untouched. PB-1 to PB-3 unsatisfied; W-R7 BLOCKED |
| W-R7 r15 (proposed, not reviewed) | 2026-12-21 | Bounded correction for the S13 consolidated independent runtime verification and delta review of r14 at `2adcda7` (§16.10), made in place, with no precedence layer. Changes: C's checks run in the listed order (§6.6). Every full-flow control states its first actual refusal, and nothing after it is asserted of the run. Target weakening is separated from collateral bypass, the bypass is limited to a second approved-operator session, and a void rule is added (§6.17 (b)). (F1) is refused at or before the run's first GT; (F2) adds PR-1a to its bypass and states its order, guards and IL-8's survivor; NC-W7-25 has a held startup of known, unrelated authority under B-H. In §11, IL-6 to IL-9, IL-21, IL-25, IL-28, IL-31, IL-42, NC-W7-1 to NC-W7-12, NC-W7-16, NC-W7-20, NC-W7-24, NC-W7-25 and the C-8, C-9 and C-11 rows are restated. After a foreign E change, the run refuses and recovers before a fresh trusted epoch with fresh anchors (§6.1, §6.4 (vi), §6.18 (c), §12.2 (5)). R-s item (8) is scoped (§12). Copied blocks, A1-core and IDX-1 untouched. PB-1 to PB-3 unsatisfied; W-R7 BLOCKED |

### 16.1 Review dispositions (r5 review)

Review of r5 at `d745dce7da49743876be6fab206ed97ac06e98e8`: author-commissioned, non-author model (OpenAI Codex), read-only, from an author-assembled evidence bundle; the reviewer itself verified no file, hash or source. Verdict **REJECT**. It is not an independent human review and not gate approval.

| Finding | Severity | Disposition in r6 |
|---|---|---|
| WR7-R5-01 P9 timing inference | BLOCKER | Accepted. P9 and G-S step 2 restated: the snapshot behind the view was taken after the VXID insertion and before the acknowledgement (`xact.c` 2106, 2277, 2301; `postgres.c` 1311 and 1342, 2284 and 2315); no claim about lookup timing or invalidation |
| WR7-R5-02 WAL witness underspecified | MAJOR | Accepted. W-2 closure K with the TOAST index and the (tablespace, database, filenode) identity; closure comparison; `RelMap` and `Storage` records fail; exact allowlist; proof obligation W-3a (open, §10.4); E-f marked not evidence for K |
| WR7-R5-03 pre-epoch delegated authority | BLOCKER | Accepted. §6.11 epoch boundary B with routes B-H and B-S; C-12, F-5, IL-20, NC-W7-18; the route is OD-W7-7 |
| WR7-R5-04 GT ordering | MAJOR | Accepted. `SET LOCAL` before the lock; the lock is the first state-reading statement; values read back after the lock; IL-22 |
| WR7-R5-05 negative-control isolation | MAJOR | Accepted. Per-check unit fixtures and an overlap table; "reach R8 (a) wrongly" kept only where no other check refuses |
| WR7-R5-06 NC-W7-14 does not reproduce reuse | MAJOR | Accepted. Renumbered NC-W7-15, with a forced-reuse design in a dedicated PID namespace; status not implemented, which blocks option H's acceptance |
| WR7-R5-07 PB-2 gate contradiction | MAJOR | Accepted. One rule, A1 r4's (header and §14); the looser rule only as OD-W7-5 (b) |
| WR7-R5-08 option N not normative | MINOR | Accepted. §6.12 N-1 to N-4 with a reading rule; §12 R4 delta |


### 16.2 Review dispositions (r6 delta review)

Delta review of r6 at `74bbe74ba8bd481e868473354fdd709f497c7ca4`, by the same author-commissioned, non-author model as §16.1, from an author-assembled bundle. Verdict **REJECT**. r5 findings scored: WR7-R5-01, -04, -05, -06, -08 RESOLVED; -02, -03 PARTIAL; -07 NOT RESOLVED. It is not an independent human review and not gate approval.

| Finding | Severity | Disposition in r7 |
|---|---|---|
| WR7-R6-01 background workers and `SET SESSION AUTHORIZATION` | BLOCKER | Accepted. Q, B-0a and C-8 cover every row with a session identity; B-0a fails on any other superuser or operator session; IL-23, IL-24, NC-W7-19 (also completes WR7-R5-03) |
| WR7-R6-02 `RelMap`/`Storage` not executable | MAJOR | Accepted. Records-level scan W-3b with `pg_get_wal_records_info`; format check added to the open source checks; IL-25, NC-W7-20 (also completes WR7-R5-02 as far as text can; the source checks stay open) |
| WR7-R6-03 gate weaker than A1 r4 | MAJOR | Accepted. §14 and the header require resolution (established and accepted), not decisions; option A for PB-1 and OD-W7-5 (b) are gate changes for the Owner (also resolves WR7-R5-07) |
| WR7-R6-04 timeouts bound statements, not the GT | MAJOR | Accepted. GT-3a client deadline with a per-statement refresh; IL-26, NC-W7-21 |
| WR7-R6-05 stale C-ranges | MAJOR | Accepted. §7 initial activation, §8.3 and §10.4 now name C-12 |

Note on P9 (reviewer remark): the historic-snapshot exclusion is now stated.

### 16.3 Review dispositions (r7 delta review)

Delta review of r7 at `92334c677a5e2055d912863c1648ac40d74d1faf`, by the same author-commissioned, non-author model, from an author-assembled bundle. Verdict **REJECT**. Scored: WR7-R6-02, -03, -05 and WR7-R5-07 RESOLVED; WR7-R6-01, -04 and WR7-R5-02, -03 PARTIAL. It is not an independent human review and not gate approval.

| Finding | Severity | Disposition in r8 |
|---|---|---|
| WR7-R7-01 post-B-0 superuser `SET SESSION AUTHORIZATION` | BLOCKER | Accepted as a **dependency, not closed**: the database cannot see it; PR-1a requires C-PROV to enforce and audit a single superuser session per epoch; PB-1 stays unresolved without it (§14) |
| WR7-R7-02 P9 premises beyond the evidence | MAJOR | Accepted. P9 and G-S marked conditional on (a) no pre-transaction cache entry and (b) no historic snapshot at startup, pending independent source verification |
| WR7-R7-03 unacknowledged cancel or rollback | MAJOR | Accepted. Connection close, server-side bound from C-PROV settings, unknown state handled by F-3 or F-2 and quarantine |
| WR7-R7-04 NC-W7-20 does not isolate W-3b | MINOR | Accepted. Labelled a combined control; isolation of W-3b recorded as open |
| WR7-R7-05 change-record row placement | NIT | Accepted. The r7 and r8 rows are in the main table |

**Loop stop.** Three model review rounds (r5, r6, r7) found decreasing but non-zero defects. r8 is not re-reviewed by the model. The remaining work needs an independent human review at r8's exact SHA, the open source checks (W-3a, W-3b, P9 premises), the C-PROV dependencies (PR-1a, PR-3, PR-5, PR-6) and the Owner decisions of §15.

### 16.4 Review dispositions (r8, Post-PR42 consolidated review)

Review of r8 at `bf7e9bc` (document Git LF SHA-256 `15db2f70…11ea`, 100,154 bytes): Post-PR42 consolidated independent technical review, fresh non-author reviewers, held privately. Verdict **BLOCKED**. It is not gate approval.

| Finding | Severity | Disposition in r9 |
|---|---|---|
| 1 PB-1 option W cannot prove complete WAL coverage (insert endpoint beyond readable WAL; partial ranges look clean; `Heap2`/`REWRITE` rendering) | BLOCKER | Accepted in design: W-3c one locked target with complete readable coverage and quarantine; W-3d full-K handling with a qualified decoder or conservative rejection, bounded WAL configuration, own-transaction classification; W-3e one test per detector. PB-1 stays **open** until validated and accepted |
| 2 Authority and Route B cannot be inferred from sampled sessions | BLOCKER | Accepted in design: §6.13 (b) admission in progress, effective roles, P9 profile restriction, walsender exclusion and parallel/derivative worker prohibition, C-PROV authority epoch with versioned custody and invalidation events, B-H/B-S preconditions, availability preservation; IL-27 to IL-29. The operating premise stays a C-PROV dependency |
| 3 Recovery/deadline inconsistencies | HIGH | Accepted: F-0, F-2 identity verification, F-3 immediate disable and sweep before fresh R5, GT-3b verified release, side effects recorded; IL-30 to IL-34; the blanket "nothing changed" removed |
| 4 Clause and oracle synchronization | HIGH | Accepted: §6.14 single table with E18 R8 (a)–(c) kept separate; R-r stimulus and result, R-o, T45 and T47 deltas; NC-W7-17b; unit predicates separated from whole-flow GT-4; the C-9 guarantee defined. Full semantic binding of the 62 T47 rows stays open |
| 5 PB-2 and PB-3 remain operational | BLOCKER | Accepted: PB-2 at C-PROV with its bound evidence; H's host, postmaster, namespace and identity requirements and rejection tests; N as a bounded cooperative drain; S needs its own risk decision |

PB-1, PB-2 and PB-3 remain **unsatisfied**. W-R7 stays **BLOCKED**. PB-2's C-PROV dependency is preserved. Owner decisions OD-W7-3 to OD-W7-7 are restated in §15 with options and recommendations; none is made here.

### 16.5 Review dispositions (r9, S10 delta review)

Review of r9 at records head `5bc80eb` (r9 amendment `81e3fa8`, precedence `be09ecb`): an author-commissioned review by a non-author model (Codex), from a mechanical bundle, read-only; held privately. Verdict **REJECT**. It is **not** independent closure and not gate approval.

| Finding | Severity | Disposition in r10 |
|---|---|---|
| R9-N1 walsender exclusion not enforced (C-6 has no `NOREPLICATION` predicate) | BLOCKER | Accepted: E-attr (§6.1), C-6b (§6.6), §6.15 (a); IL-35, NC-W7-22 |
| R9-N2 worker profile not bound to the epoch | BLOCKER | Accepted, and extended by an author finding: `max_parallel_workers` is user-settable (`wr7-exp5`), so the profile is `max_worker_processes` = 0 and `max_logical_replication_workers` = 0 (postmaster), recorded as E-wprof and checked by C-13 and GT-4, with invalidation events; IL-36, NC-W7-23; the source check stays open (§10.4) |
| R9-N3 IL-27 to IL-34 and NC-W7-17b undefined | HIGH | Accepted: defined in §11 with expected outcomes, plus IL-35 to IL-41 |
| R9-N4 stale proofs outside the precedence scope (§8.1 point 8, §8.5, P16) | HIGH | Accepted: precedence extended to §4.3, §6, §7, §8, §11, §12 and §15 (§6.15); §8.6 restates the statements; §8.5 and P16 corrected; the copied §8.1 block stays byte-identical |
| R9-N5 WAL retention/configuration fields absent from E; C-11 still `[E-lsn, now)` | MEDIUM | Accepted: E-walcfg; C-11 over [E-lsn, T) with E-walcfg comparison; IL-37 |
| R9-N6 Owner packet omits availability consequences | MEDIUM | Accepted: §15.1 decision matrix with the server-wide worker cost, restart outages and approvers |
| Original finding 3 residuals: deadline wording, F-1 before F-0 | — | Accepted: §6.15 (c) exact boundary; F-0 placed first, F-1 limited to verified pre-commit |
| Original finding 5 residual: H algorithm checks only `usesysid` and the handle | — | Accepted: H-0 binding and extended H-2; IL-38 to IL-41 |

PB-1, PB-2 and PB-3 remain **unsatisfied** (evidence-supported only as unsatisfied). W-R7 stays **BLOCKED**. No Owner decision is made here.

### 16.6 Review dispositions (r10, S10 round-2 delta review)

Review of r10 at `553ae97f5d7bc2d80b6c46a188a4a653d66bcf5b`: an author-commissioned review by a non-author model (Codex), read-only, from an author-assembled bundle; it is **not** independent closure. Verdict **REJECT**. On the r9 findings it judged R9-N3, R9-N5 and R9-N6 closed and R9-N1, R9-N2 and R9-N4 partially closed; the four new findings below carry the remaining parts.

| Finding | Severity | Disposition in r11 |
|---|---|---|
| R2-01 NC-W7-22 vacuous: GT-4 still refuses IL-35 (kept) on E-attr | HIGH | Accepted: isolating fixture IL-35 (c), where the LOGIN has `REPLICATION` before E is recorded and only C-6b's predicate can refuse; NC-W7-22 re-targeted to it; IL-35 (a), (b) recorded as overlap; NC-W7-23 restated on the server-profile variant of IL-36 |
| R2-02 P16 holds mutually exclusive premises | HIGH | Accepted: P16 rewritten (§4.3) as logical tuple writes (W-3), relation-file replacements (W-2 closure, W-3b) and relation-map changes (W-3b), each only within W-3c's covered range |
| R2-03 C-13 and the new tests not propagated into the acceptance mappings | HIGH | Accepted: the compare-and-set checks defined once in §6.6 and named in full in §6.14, §7, §8.3, §10.4 and §12; U03-T45 operative text lists IL-1 to IL-41 and NC-W7-1 to NC-W7-23 with NC-W7-17b; U03-T47 binds the R-s row to IL-1 to IL-41 by item |
| R2-04 `wr7-exp5` absent from the inventory | LOW | Accepted: §1 and §10.5 with scope, limits and the evidence hash |

The incorporated copies (§4.1, §6.3, §8.1), A1-core and IDX-1 are unchanged. PB-1, PB-2 and PB-3 remain **unsatisfied**. W-R7 stays **BLOCKED**. No Owner decision is made here. r11 is not re-reviewed in this session.

### 16.7 Review dispositions (r11, S10 consolidated independent technical review)

This is the Owner-commissioned S10 consolidated independent technical review. It reviewed r11 normative `bb899733a7d592436a5aee62a01d88e198f4e226` with records `bca729af16f692dcc07c1df4aee972ffdadc93f3`. The original is held privately; the task records carry a sanitized import, identified by its hash and size. Verdict on W-R7 r11: **REJECT**. W-R7 stays BLOCKED, and PB-1, PB-2 and PB-3 stay UNSATISFIED. The review confirmed that the four copied A1 r3 blocks are exact, and that OD-W7-1 (a) and OD-W7-2 (i) are preserved.

| Finding | Severity | Disposition in r12 |
|---|---|---|
| S10-W7-01: T fixed to the flush position can miss foreign writes inserted but not flushed before the lock | BLOCKER | Accepted. §6.16 (a): T is the insertion frontier captured once after the lock, with a bounded flush wait and coverage for both scans; timeout or a gap quarantines. P16, W-3, W-3c, C-11 and §6.15 (d) corrected. Tests: IL-42, NC-W7-24 |
| S10-W7-02: B-0 and IL-27 presume a published row for a held startup; only the session identity is visible; B-S excludes the retirement probes | BLOCKER | Accepted. §6.16 (b): admission close AE-1, drain AE-2, unknown-authority refusal AE-3, gate G-ADM for the recorded probes, and the C-12 recheck bound to E-inc; PR-1b. B-0 extended, B-S by restart and IL-27 corrected. Tests: IL-43 to IL-46, NC-W7-25. The REL_16_16 line re-reading stays open |
| S10-W7-03: a stale run could disable a newer generation through F-2 when identity matches | HIGH | Accepted. §6.16 (c): GT-4a ledger ownership and no newer generation, in every GT including emergency GTs; PR-2a. GT-4, F-2 and F-4 annotated. Tests: IL-31 (b), NC-W7-26 |
| S10-W7-04: isolation claims for C-4/C-6/C-7, C-6b/C-13 (NC-W7-22/23) and W-2 (NC-W7-17) do not hold in a full flow | HIGH | Accepted. §6.16 (d): standalone predicate tests are separated from full-flow controls. NC table, unit-predicate line, W-3e, NC-W7-17, NC-W7-17b, NC-W7-22 and NC-W7-23 relabelled. Invalid-E full-flow refusal kept; no wrong R8 (a) asserted where another check refuses |
| S10-W7-05: eight §11 rows lacked any T47 binding | HIGH | Accepted. §6.16 (e) and §11's last column bind every row; §12 U03-T47 corrected; the semantic verification of all 62 rows stays open |

The incorporated copies (§4.1, §6.3, §8.1), A1-core and IDX-1 are unchanged. PB-1, PB-2 and PB-3 remain **unsatisfied**, and W-R7 stays **BLOCKED**. The Owner's OD-W7-3 to OD-W7-7 directions are recorded in §15; they select routes and resolve nothing. r12 has not been reviewed; an exact-SHA independent re-review is required.

### 16.8 Review dispositions (r12, S11 consolidated independent delta review)

This is the Owner-commissioned S11 consolidated independent delta review. It reviewed r12 normative `30271bcb9d31d9882a394177d3ebbcd7a77f269d` with records `be05a9834817cfed710c58a597d5bec562571722`. The original is held privately (51 949 bytes, SHA-256 `49c22ebb026ae60ffa32f4551bef34119179923e818e70144a2ebcc21ece11e2`), and the task records carry a sanitized import. Verdict on W-R7 r12: **REJECT**. The review confirmed that the four copied A1 r3 blocks are exact, that OD-W7-1 (a) and OD-W7-2 (i) are preserved, and that the Owner directions OD-W7-3 to OD-W7-7 are recorded accurately. W-R7 stays BLOCKED, and PB-1, PB-2 and PB-3 stay UNSATISFIED.

| Finding | Severity | Disposition in r13 |
|---|---|---|
| S11-W7-01: `pg_get_wal_block_info` omits records without block references, so "both scans reach T" can fail a complete, clean range indefinitely | HIGH | Accepted. §6.17 (a): coverage from W-3b's contiguous record stream through T, with W-3's projection reconciled by record identity (or a qualified decoder); strict refusal kept. Premise measured in `wr7-exp6` (§10.6). Tests: IL-47 to IL-49, NC-W7-27, NC-W7-28 |
| S11-W7-02: IL-42 / NC-W7-24, NC-W7-25, NC-W7-16 / NC-W7-20 and the ownership cases are not isolated under G-ADM | HIGH | Accepted. §6.17 (b): detector fixtures whose foreign writes preserve E-mem (aborted variant required), full-flow controls with a documented bypass list, NC-W7-25's explicit order and void rule, and IL-31 (c) with both forced orders; NC-W7-26 extended. No withdrawn isolation label revived |
| S11-W7-03: R-r keeps the accepted timing beside §6.14; R-s items (6), (8) and (9) are incomplete | HIGH | Accepted. §12: R-r replaced as a whole; R-s items (5), (6), (8) and (9) expanded; §12.1 crosswalk of the 62 rows. The semantic verification of all 62 rows stays with the independent review |
| S11-W7-04: §10.4 wrongly says three cited sources are not among the hashed copies | LOW | Accepted. §6.17 (d) and §10.4 corrected; the author re-read the cited lines in the hashed copies. The immutable r12 report is not edited |

The incorporated copies (§4.1, §6.3, §8.1), A1-core and IDX-1 are unchanged. PB-1, PB-2 and PB-3 remain **unsatisfied**, and W-R7 stays **BLOCKED**. r13 has not been reviewed; an exact-SHA independent re-review is required.

### 16.9 Review dispositions (r13, S12 consolidated independent review)

The S12 consolidated independent runtime verification and delta review reviewed r13 normative `e2560089fe7f44a99d101a14e7c9aaf029f5eedf`, with records `b7aa2a9`. The original is held privately (49 895 bytes, SHA-256 `8d58ec55280d8cf564c18944ba7f1a07a509ee8240deccc0108b6c11209d55c7`), and the task records carry a sanitized reconciliation. Verdict on W-R7 r13: **REJECT**.

The review confirmed that the copied §4.1, §6.3 and §8.1 blocks are byte-identical, and that A1-core, IDX-1 and the historical decisions are unchanged. It independently reproduced `wr7-exp6` (7/7). S11-W7-04 is **CLOSED**. W-R7 stays BLOCKED, and PB-1, PB-2 and PB-3 stay UNSATISFIED.

| Finding | Severity | Disposition in r14 |
|---|---|---|
| S12-W7-01: §6.17 (a) (4) compares distinct record identities with one-way row membership, so one omitted K reference of a multi-block record passes | HIGH | Accepted. §6.17 (a) (4): for each record, the named and projected reference multisets must be equal in both directions, and an unparsable `block_ref` fails closed; a qualified decoder must show every reference. Tests: IL-48 (b), a within-record omission; IL-48 (c), a foreign K reference; IL-47's clean `COMMIT` tail; NC-W7-27 against r13's rule. Measured in `wr7-exp7` (§10.7): r13's rule accepts the omission, and r14's refuses it |
| S12-W7-02: the IL-42 / NC-W7-24 bypass list names only G-ADM and C-8, although the C-12 attestation, PR-1a and AE-3 can also refuse; the C-11 / IL-6 isolation entry says "none" | HIGH | Accepted. §6.17 (b) adds one guard inventory and separates predicate fixtures from full-flow controls. Each full-flow control names its writer and every guard, and asserts the exact set of refusing checks. IL-42 / NC-W7-24 use a writer that leaves every other guard passing, with no bypass. IL-6 to IL-8 run as (P), (F1) a refusal control, and (F2) the PB-1 residual under the bypass {G-ADM (1), C-12 attestation}. The C-11 row is corrected |
| S12-W7-03: R-r says that no `authentication_timeout` offset is used, contradicting §6.4 (v) and §6.3 (vi), and it rejects an observation for the anchor it is "timed from" | HIGH | Accepted. §12 replaces R-r phase by phase: the offset t_N + V_N, the phase anchor and deadline, the E guard, before / equal / after stimuli and the option-conditional termination (§6.18 (c)). R-e, R-l and R-o are amended for option H, and for option N's bounded close with fail-closed refusal. §12.1 re-reviews the 62 rows: 43 unaffected, 10 unchanged I-ROT, 4 rebound, 3 amended, R-r replaced, R-s new |

The incorporated copies (§4.1, §6.3, §8.1), A1-core and IDX-1 are unchanged. r14 has not been reviewed; an exact-SHA independent re-review is required.

### 16.10 Review dispositions (r14, S13 consolidated independent review)

The S13 consolidated independent runtime verification and delta review reviewed r14 normative `2adcda7c76e0ae56c7232d163fd69dce2bb0b20c` (233 077 LF bytes, 1 293 lines, SHA-256 `43218dee0fd87d6a38e6d97430a44f46a46166ff9eedd43243dc2cd0259f793b`, blob `f8af715b02c11f94897c57401219379243bafa19`). The original is held privately (41 431 bytes, SHA-256 `cdb1928b14e044363f8b59cfcfc3a6cdbf553444e1d41635b53c489987446b11`), and the task records carry a sanitized reconciliation. Verdict on W-R7 r14 planning readiness: **REJECT**.

The review confirmed that the copied §4.1, §6.3 and §8.1 blocks are identical, and it reviewed all 62 T47 rows and the 49 IL traceability rows. It reproduced `wr7-exp7`'s r13 and r14 projection predicates with the author's output hash. W-R7 stays BLOCKED; PB-1, PB-2 and PB-3 stay UNSATISFIED, and C-PROV is not authorized.

| Finding | Severity | Status after the S13 review | Disposition in r15 |
|---|---|---|---|
| S12-W7-01: per-reference projection | HIGH | **Resolved** (design) | None needed; §6.17 (a) (4) is unchanged |
| S12-W7-02: guard isolation and full-flow first refusal | HIGH | Partly resolved. Residuals: the bypass vocabulary (§6.17 (b), NC-W7-25, NC-W7-1 to NC-W7-12); IL-6 (F2) against PR-1a; IL-8's survivor; IL-42 / NC-W7-24 and IL-6 (F1) asserting guards after their GT had aborted | Accepted. §6.6 states C's order. In §6.17 (b), (ii) states each control's first actual refusal and forbids asserting anything of a run after it. (iii) separates target weakening from collateral bypass, limits the bypass to a second approved-operator session, and adds the void rule. (F1) is refused at G-ADM or at the run's first GT. (F2) adds PR-1a to its bypass and states its writer, order and guards. IL-8's survivor is named under B-H and B-S. NC-W7-25 names a held startup of known, unrelated authority under B-H, with AE-2 as its target. §11: IL-6 to IL-9, IL-21, IL-25, IL-28, IL-31, IL-42, NC-W7-1 to NC-W7-12, NC-W7-16, NC-W7-20, NC-W7-24, NC-W7-25, and the C-8, C-9 and C-11 rows |
| S12-W7-03: E-guard recovery and the R-s mapping | HIGH | Partly resolved. Residuals: §6.18 (c) and §12.2 (5) restart counting inside the same epoch; R-s item (8) says "not detected" too broadly | Accepted. §6.1, §6.4 (vi), §6.18 (c) and §12.2 (5): the GT that sees the change aborts. F-0, F-1 and F-2 (authenticated primary, exact LOGIN identity, GT-4a) close the epoch. Counting restarts only in a fresh trusted epoch with fresh anchors (§6.14). R-s item (8): "not detected" is scoped to the baseline predicates on a fixture and to the bypassed PB-1 residual (F2), and the item states (F1)'s first refusal and (F2)'s option-W refusal |

**Author observation (open; not a disposition).** While reconciling the guard order, the author noted that IL-1, IL-2 and NC-W7-14 hold a startup of the LOGIN in progress across B-0 or R5. Under AE-1, AE-2 and G-ADM (§6.16 (b)), such a startup either holds the drain before the run's first GT or is refused before the exchange. In a full flow these cases may therefore need the treatment of NC-W7-25 (AE-2 as a target weakening) or a predicate fixture. r15 does not change them, because they lie outside the S13 review's residuals. They are raised for the successor review.

The incorporated copies (§4.1, §6.3, §8.1), A1-core and IDX-1 are unchanged. r15 has not been reviewed. A focused, exact-SHA, non-author successor review of the r15 changes is required; commissioning it is the Owner's decision.
