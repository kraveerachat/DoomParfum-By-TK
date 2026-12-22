---
id: DPT-PLAN-011-M6PX-R4-REPORT
project: DoomParfum By TK
type: execution_report
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-19
tags: [doomparfum, planning-amendment, p30-u03, m6, t11, report, owner-packet, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011: amendment M6-PX r4 (raw M6 exception at prefixes 005 and 006), Owner packet and review handoff

PUBLIC_SAFE. Author report for the S9 session on the branch `plan/p30-u03-m6-prefix-exception`. This report is not a review or a gate approval, and it is not an Owner decision.

## 1. Authority and classification

- **Instruction:** Owner instruction "DoomParfum By TK — Integrated Development S9: Independent Review Remediation", Topic D.
- **Classification (DEVELOPMENT_WORKFLOW §3.6):** C. This continues the existing M6-PX planning amendment on its own branch. It creates no new task, branch or PR.
- **Input:** the Post-PR42 consolidated independent technical review of r3 at `16fae18`. Fresh non-author reviewers wrote it, and the Owner holds it privately. Its verdict on M6-PX is **ACCEPT-WITH-CHANGES before Owner merge**. The original review file is preserved byte-for-byte.

## 2. Start state

| Item | Value |
|---|---|
| Branch tip at start | `d6cb2277fa7ad8f960b777bb90b6e62cf1b5cfce` (r3 records) |
| r3 amendment | `16fae186eaa238fa94920b4f7f02aa66a5ed4a86`, document Git LF SHA-256 `1016f29225e0639166e69463220fd7201c239c4947d9df8fef20492e0f1f830e` |
| Base | `main` `6c60de365e55b7d46ec1ff561631a206ca8ef1eb` (merged at `b6408ef`) |
| Diff to base | documentation only: the amendment, the DPT-PLAN-011 task note, Change_Log, Agent_Run_Log, reports and summaries; no migration, code or test file |

## 3. Commits (S9)

| Commit | Content |
|---|---|
| `7a724b22c05b05543019d5773f71b0ef98444328` | r4: condition 3 (a)–(g), full dependency oracle, effectivity, custody, NC-M6PX-9..20 with diagnostics, §3 r4 measurements, §9 dispositions |
| `b8e8f2b385742840567577cdc82a833c1acddd83` | r4 consistency: §4 aligned with the user-relation M5 boundary; nothing else |
| records commit | this report, the summary, the task note, Change_Log and Agent_Run_Log |

**Final r4 document:** `Structure DB Obsidian/06_Engineering/Post_PR30_U03_Amendment_M6_Prefix_Exception.md` at `b8e8f2b`. Git LF SHA-256 `b372cd22e680bb6b0f1837be0e847f3f49bc99de76ab3e036ee50a78810272d6`, 43,381 bytes. The intermediate r4 at `7a724b2` was `fc99fcb35c4dfc1d03081eeb4ec00bc8fd1a1023971fb9c72472ab929b9275a4`, 43,145 bytes.

## 4. Finding-by-finding correction

| Review finding (r3) | Severity | r4 correction | Where |
|---|---|---|---|
| Condition 3 / AC-M6PX-4 required literal zero privilege on every relation. That contradicts accepted M5 (user relations) and M10 (expected catalog reads). The probe excluded system schemas. The M2 closure and the SET-only path were missing. | HIGH | Condition 3 (a)–(g): zero table, column and sequence privilege on every **persistent user relation in every schema**. Expected system access and the TEMPORARY/CONNECT residual are bound **separately**, with measured values. Adds the exact M2 membership and grant-option closure, a separate SET-only check, no USAGE on `dpt`, and the global M7 check. §4 is aligned in `b8e8f2b`. | §2 cond. 3, §2.3 AC-M6PX-4, §3, §4 |
| Dependency evidence was incomplete. The r3 measure excluded function-class dependents from the count. The test filtered dependency types and omitted identities. Custody and the scanner were too narrow. | HIGH | Full `pg_depend` enumeration over every `classid` and `deptype`, with identities from `pg_identify_object`, failing closed on unresolved or forbidden rows. The exact 196 trigger tuples (timing, level, events, constraint flag, function) are bound by hash. Custody binds the loaded bytes. A grammar-bounded static scanner refuses unclassified dynamic SQL. | §2 cond. 3/5, AC-M6PX-5, §3, §3.2 |
| §2.1/§5.1 effectivity: no provisional status, and a circular merge gate | MEDIUM | 005/006 observations are **PROVISIONAL** until condition 5 passes across 007–009 in the same run (AC-M6PX-10). The circular "implementation PR merges first" requirement is removed. The planning merge makes the rule effective, and condition 5 verifies the exact implementation checkpoint before that checkpoint merges. | §2.1, §2.3, §5.1 |
| NC-9..NC-20 specified but unrun; diagnostics not bound | specification | Re-specified with primary and secondary diagnostics. Adds NC-M6PX-20b. AC-M6PX-11 requires the named diagnostics. **Still unrun**: they are test-only work for after the amendment takes effect. | §2.4, AC-M6PX-11 |

**Preserved unchanged:** S005 = 24 and S006 = 30 routines by exact identity, the 196 trigger dependents on 47 relations, migrations 001–008 byte-for-byte, and raw-versus-reachable reporting at every prefix. The raw predicate is still computed and reported, and the exception does not replace it with reachability.

## 5. Disposable measurement `m6px-r4` (author-run; not U03-T11)

PostgreSQL 16.16 at the pinned digest, `--network none`, migrations 001–006 applied after a custody check. The run used a membership-free probe role, and every resource was disposable and removed afterwards.

| Quantity | 005 | 006 |
|---|---|---|
| S005 / S006 identity hash (source-derived, reproduced) | `4852c009aab7dea10c94f30947ce3e204f14faef65801fddef7953350c3271c2` | `db38f7670d3d0013b983d0aac7e1bd403220684cf1e3bae53040454de82dba6a` |
| `pg_depend` rows referencing set routines | 0 | 196, all `pg_trigger`, `deptype = 'n'`, 0 unresolved |
| Trigger identity fixture (r3) | — | `9d1f62fc40558b7821c4d14aeb6f5d77b4796feb90b1cc33e16249741694f3ee` (reproduced) |
| Full trigger tuple hash (r4) | — | `b219ad8d0a670f85d1ea0e0a7766aa6303e14c762cc5625006683dbfdf03ef03` |
| Persistent user relations / privileges | 48 / 0 | 48 / 0 |
| `pg_catalog` readable / writable | 126 of 140 / 1 (`pg_settings`) | same |
| `information_schema` readable / writable | 62 of 69 / 0 | same |
| Reachable M7 (raw security-definer EXECUTE, default ACL) | 0 (17) | 0 (23) |

The run was by the author, and it is not U03-T11 for G and L, which needs the implementation checkpoint after the amendment takes effect. The private evidence hashes (SHA-256) are: launcher `4304c4647373a6ccca33dde9c39bdcbd8efe8072d82895c6f299eabb09391e24`, 005 output `6be87d4dda9e0fc4eee5155c486f0748b386a32925b88c1f578f65a813b2c0fa`, 006 output `500cbeb68370730c425188cb2694cd7921da36959b8f38224858ba45220b3a93`.

## 6. Checks

| Check | Result |
|---|---|
| `git diff --check` (each commit) | clean |
| Diff to `main` `6c60de3` | documentation only; no migration, code or test file |
| Migrations 001–008 | unchanged; the custody check passed in `m6px-r4` |
| Validator `database/validate_docs.py` (records working tree) | 35 errors. That is the unchanged r3 baseline (2 inherited from a stale test source, 33 pre-existing unresolved wiki links already in `origin/main`). 0 new, 0 in the new files, 0 secret-pattern candidates. |
| Privacy and secret scan (added lines, records against `b8e8f2b`) | 0 hits (vault path, local paths, accounts, e-mail, tokens, scratch paths) |

## 7. Owner packet

| Decision | Options | Recommendation | Consequence of deferral |
|---|---|---|---|
| OD-M6PX-1: commission an independent review of r4 | (a) a fresh non-author reviewer at exact `b8e8f2b` and the records commit; (b) no review (r4 cannot take effect) | (a). Review only the r3→r4 delta (§4) plus the §3 measurement values. | Raw M6 stays CONTRACT-OPEN. U03-T11 keeps its raw M6 blocker at 005/006. |
| OD-M6PX-2: after review, the planning merge | (a) the ordinary Human merge of the Draft Planning Amendment PR; (b) reject the exception and authorize a migration-history change under its own plan | (a) if the review finds every condition enforceable as written; otherwise (b). | The implementation cannot apply M6-PX. NC-M6PX-1..20b stay unrun. |
| OD-M6PX-3: publish this branch | (a) a fresh bounded exception or an authorized agent identity, to push and open one Draft Planning Amendment PR; (b) keep it local | (a). The consolidated S9 publication packet carries the exact SHAs. | The review must use a bundle, not a PR diff. |

The Owner decides. The author does not infer any of these decisions from design acceptance.

## 8. Review handoff (exact SHA; non-author reviewer)

| Item | Value |
|---|---|
| Branch | `plan/p30-u03-m6-prefix-exception` (`LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`) |
| Document under review | r4 at `b8e8f2b385742840567577cdc82a833c1acddd83`, Git LF SHA-256 `b372cd22e680bb6b0f1837be0e847f3f49bc99de76ab3e036ee50a78810272d6` |
| Delta base | r3 at `16fae186eaa238fa94920b4f7f02aa66a5ed4a86` (`1016f292…f830e`) |
| Records | the records commit after `b8e8f2b` |

**What to review:**
1. Is condition 3 (a)–(g) consistent with accepted M5, M7 and M10? Is every bound value measurable?
2. Does the `pg_depend` oracle fail closed on every class and dependency type?
3. Is the effectivity rule free of circularity?
4. Can each NC-M6PX-9..20b be implemented with its named diagnostics?
5. Does §4 match condition 3?

**Expected output:** findings with a severity and a location, a verdict for each item, an overall verdict, and the reviewer's provenance.

**Out of scope:** T46 acceptance, C-PUBLIC-H, W-R7, and any implementation.

## 9. Status and next actions

- **M6-PX:** PROPOSED r4. Independent review PENDING. Not effective.
- **Gates:** raw M6 **CONTRACT-OPEN**; T46 **BLOCKED** (oracle candidate only, IMP-APP-01 S9); C-PUBLIC-H **BLOCKED**; migrations 001–008 unchanged.
- **Git:** `LOCAL_ONLY` / `NOT_PUSHED` / `PR_NOT_CREATED`; `AGENT_CREDENTIAL_REQUIRED`.
- **Next:** OD-M6PX-1, then OD-M6PX-3, then OD-M6PX-2.
