---
id: DPT-PLAN-011-S6-DELTA-REVIEW-SANITIZED
project: DoomParfum By TK
type: independent_review_record
status: final
owner: human-owner
classification: SANITIZED
updated: 2026-12-01
tags: [doomparfum, planning, application, review, s6-review, part1-audit, sanitized]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S6 delta review and Part 1 audit (SANITIZED record)

> [!IMPORTANT]
> **SANITIZED. This is not the original report and does not have its hash.** The original is an Owner-supplied historical input held outside the repository. No copy is kept in any private vault for DPT-PLAN-011, and this record does not publish one: `PRIVATE_EVIDENCE_NOT_PUBLISHED`. Its Parts B to F contain local machine paths and private-custody references, so only their status-relevant substance is summarized here, with no path. Written in DPT-PLAN-011 S7 Batch 1 (2026-12-01) under DEVELOPMENT_WORKFLOW §4.7 and §5.7, because the repository is public.

## Original identity

| Item | Value |
|---|---|
| Report | "DoomParfum By TK — S6 delta review and Part 1 completion audit", dated 2026-12-01, Asia/Bangkok |
| Original bytes / SHA-256 | 30845 bytes; `2d8df15f8707cd88d2d26f7a285bf23db201a750f8d0c9eb42af7a48d8e42998` (whole raw file). **VERIFIED** 2026-12-01 in S7 Batch 1 against the re-supplied file at the expected input location |
| Part A integrity | 9449 bytes; `d08ebf0e9d9c31cf63667dded93ba6f69ddc1010cca29865774195aaa290e2dc`. Normalization: from the Part A heading through the "Draft history" paragraph, LF line endings, trailing spaces and tabs stripped per line, one terminal LF. **VERIFIED** 2026-12-01 |
| Earlier availability | In the first S7 execution the file was absent; that statement stays in register revision 5 §15.8 and the S7 report as history |
| Reviewer | Codex, GPT-6 family (serving variant not exposed), session `01a22ce4-002a-70c1-887b-2ce46c793e61`, the **same chat that performed S5**. The reviewer states that it authored none of the S6 candidates. This is a continuing non-author technical review. It does **not** meet the clean-session, no-prior-review requirement of the S6 r2 report §9, and it is **not** DPT-GATE-012 / U01 G-IND |
| Reviewed checkpoint | Branch `plan/post30-app-decision-preparation`, HEAD `868e3e77593c4a4addb25227dd25b2c82e0d0b4c` (parent `ca287ce`, grandparent `5ebfa5a`), base `main` `a926385` |
| Reviewed inputs | SUS-1 r5 `29fec125…f01e` (146247 B); stack ADR r4 `4ba92094…e380` (59340 B); U03 r4 `373da536…0a73` (121674 B); register r4 `90ebee34…46fb8` (44818 B); frozen POST30-ODP-1 r1 `e828e094…d27c`; the S6 r2 report `825fad42…1256`; both earlier review originals and both sanitized records; the manifest and 9/9 annexes |

## Verdicts (as stated)

| Candidate | Verdict |
|---|---|
| POST30-APP03-SUS-1 r5 | BLOCKED (authentication and cache clauses) |
| POST30-STACK-ADR-1 r4 | CONDITIONAL (its stated B-2 and B-3 evidence) |
| POST30-U03-CONTRACT-1 r4 | BLOCKED (the exact clauses below) |

## S5 finding dispositions (reviewer's)

| S5 finding | Reviewer's disposition (paraphrased) |
|---|---|
| 1 Immediate revocation | Partially resolved: timed grace removed; O-PUB P2 and I-PUB P-2 still expected `ABORTED` after `revoke` had made the lease terminal `INVALIDATED` |
| 2 Publication record | Partially resolved: no record transition for gate-age expiry alone; the oracle required a handed-off lease while leases are removed and PH-7 required lease-independent confirmation |
| 3 Privilege oracle | Resolved for disposable design; C-PUBLIC-H remains a live blocker |
| 4 Rotation and activation | Partially resolved: current binding and activation version not established when replayed records share the current password and role OID; the transition back to `NOLOGIN` on R8 failure unspecified; in-progress authentication not fenced |
| 5 Authentication lineage | Partially resolved: AT-08 could turn a consumed record `FAILED`; AT-17's generic failure conflicted with A-1's `SUPERSEDED`; completed tombstones must keep the session association |
| 6 Provider cache | Partially resolved: issuance not bound to key material replaced under the same `kid`; cache-owned result after its deadline ambiguous |
| 7 Failed-attempt admission | Resolved in proposed text |
| 8 Advisories and alignment | Resolved with stated conditions (AnyIO subprocess exclusion, verified non-FIPS image; B-2 and B-3 evidence pending) |

No regression requiring reopening was found in S4-07 (H1), S4-09 (audit custody) or S4-10 (inventory precision).

## Required corrections (reviewer's; no frozen amendment needed)

| Group | Severity | Clauses | Required |
|---|---|---|---|
| Publication state and oracle | MEDIUM | U03 §5B O-PUB/I-PUB, §5C PH-7/8/10 | Agree terminal lease state, connection-abort outcome and record-expiry precedence; keep handoff proof independent of lease retention; define what an unknown enqueue outcome lets a test assert (invalidate the handle, stop handoff, never assert absent transport bytes) |
| Rotation freshness and final fencing | HIGH | U03 §5A, E18, §7.4 | An operator-controlled current-version source that cannot roll back with the mount, or every relevant change advancing the server-held fence; quarantine and fresh verification after a database restore with the mount; exact `NOLOGIN` return, in-progress-authentication fence and activation evidence for the issuance predicate at an interrupted R8; tests for same-generation rollback, ambiguous probes and in-flight admission |
| Authentication terminal-state ownership | HIGH | SUS AT-05/08/16/17; U03 I-AUTH A-1/A-2 | Terminal update only by the callback that owns the live attempt; existing terminal states and completed-session links preserved; failures cookie-neutral |
| Provider key identity and cache deadline | MEDIUM | SUS PV-24/27; U03 BC-5/7 | Bind issuance to the exact verified key or re-verify against the newer key; define the result disposition at and after the assigned deadline independently of waiter cancellation |

## Parts B to F (summary only; no paths)

The audit confirmed PR #38 merged at `a926385` (current remote `main`) and the three post-PR38 lanes: application 6 commits and 34 documents; security 3 commits and 15 documents; frontend 1 commit and 1 document; four shared log paths; no source, configuration or migration files. It lists the Part 1 decision rows and their remaining boundaries, an ordered completion sequence, two eventual review scopes plus one conditional security scope, and a bounded public-history screen of the ten commits. The screen found no verbatim originals, credential patterns, private keys or personal home paths, but flagged private-custody references for classification at publication. Those findings were reconciled in DPT-PLAN-011 S7 (Batches 2 and 3).

## Executed versus not run (as stated)

Executed: candidate, draft, original and sanitized hashes; packet and 9/9 annexes; preservation of 11 earlier files; three scoped checkout comparisons and clean diff checks; ancestry; primary advisory pages. Not run: application runtime, U01 acceptance tests, installs, database access. No files changed; no Git or GitHub write.

## Where it was handled

DPT-PLAN-011 S7 Batch 1: [[Post_PR30_U03_Application_Principal_Contract_r5]], [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r6]], register revision 6 §16 ([[Post_PR30_Owner_Decision_Register]]), [[2026-12-01_DPT-PLAN-011_S7_r2_Report]]. Earlier records: [[2026-11-30_DPT-PLAN-011_S5_Delta_Review_SANITIZED]], [[2026-11-30_DPT-PLAN-011_S4_Review_r1_SANITIZED]].
