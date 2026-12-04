---
id: DPT-PLAN-011-S5-DELTA-REVIEW-SANITIZED
project: DoomParfum By TK
type: independent_review_record
status: final
owner: human-owner
classification: SANITIZED
updated: 2026-12-01
tags: [doomparfum, planning, application, review, s5-review, sanitized]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 — S5 application-contract delta review (SANITIZED record)

> [!IMPORTANT]
> **SANITIZED. This is not the original report and does not have its hash.** The original is held outside the repository as an Owner-supplied historical input. No copy is kept in any private vault for DPT-PLAN-011, and this record does not publish one: `PRIVATE_EVIDENCE_NOT_PUBLISHED`. The S6 formal pass of 2026-12-01 wrote this record under DEVELOPMENT_WORKFLOW §4.7 and §5.7, because the repository is public. Removed: local absolute paths, verbatim report text, and the reviewer's tool-environment details. Kept: provenance, integrity binding, verdicts and each finding's substance in paraphrase. Its own SHA-256 is listed in the DPT-PLAN-011 task note.

## Original identity

| Item | Value |
|---|---|
| Report | "DPT-PLAN-011 S5 application contract delta review", dated 2026-11-30, Asia/Bangkok |
| Original bytes / SHA-256 | 25066 bytes; `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef` (UTF-8, canonical normalized body without integrity footer; verified against the supplied file on 2026-12-01, first in the pre-instruction S6 pass) |
| Reviewer | Codex, GPT-6 family (serving variant not exposed), session `01a22ce4-002a-70c1-887b-2ce46c793e61`. The session history shows this review as its first and only turn, and no authorship of the candidates or of S4. That establishes non-authorship and new-session status on the available record. Independence from every contribution outside that record is **not** established |
| Reviewed checkpoint | Branch `plan/post30-app-decision-preparation`, HEAD `5ebfa5aea893667117a862c9a2011a672b371a14` (parent `c62e296`), base `main` `a926385` |
| Reviewed inputs | SUS-1 r4 `5bc49ea9172bc02a87a6ab3af492ec83a5a15743b385c20de2f534523f7d97d0`; stack ADR r3 `8b9ea19ec6e4415781edcb41e53f66c3124014b5dabd9a832a7d0d9eda2d70d3`; U03 r3 `abd969ae3460589acffa19d7f114b1e34e8ffd86fb5a776bf0e6bc18996aafb8`; register r3 `0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc`; frozen POST30-ODP-1 r1 `e828e094…d27c`; 9/9 annexes; the original S4 report (29358 bytes, `15c039f4…e5d3`), which the reviewer had |
| G-IND | Not DPT-GATE-012 / U01 G-IND |
| Historical note | The reviewer confirmed that S5's statement that its own author lacked the S4 report was accurate |

## Verdicts (as stated)

| Candidate | Verdict |
|---|---|
| POST30-APP03-SUS-1 r4 | BLOCKED |
| POST30-STACK-ADR-1 r3 | CONDITIONAL |
| POST30-U03-CONTRACT-1 r3 | BLOCKED (C-PUBLIC-H a separate live-provisioning blocker) |

## S4 dispositions (reviewer's)

S4-01, S4-02, S4-03, S4-04, S4-05, S4-06 and S4-08 partially resolved; S4-07 resolved in the conditional contract; S4-09 and S4-10 resolved in text.

## Material findings (paraphrased; all static)

| # | Severity | Substance | Smallest correction (reviewer's) | Frozen amendment | Impact |
|---|---|---|---|---|---|
| 1 | HIGH | S4-01 / N-5: the revocation barrier still let unpublished data cross a boundary after revocation began; the generation changed only after the barrier; the timing bounds acted as grace; tests used no single oracle | Invalidation in the first authority transition; the last validity check and controlled enqueue together; waits only drain already handed-off bytes; inclusive 100 ms age versus strict expiry; uncertain handoff fails closed; confirmation grants no timed right | None for the correction; keeping a grace would need a material amendment | Blocks U03 design; U06 owns real enqueue, U07 UI publication |
| 2 | MEDIUM | S4-02 / N-6: handle created too late for the response header; capacity not reserved; request association, wrong-owner effect, deadlines and reclamation unclear | Reserve slot and pending handle before carriage; confirmable only after handoff; atomic release; wrong owner consumes nothing; deadline-capped | None for internal metadata | U03 record rules; U06 transport; U07 consumption |
| 3 | HIGH live / MEDIUM disposable | S4-03 / C-PUBLIC-H: test oracle contradicted the expected temporary-object residual and overstated read-only semantics | Scope the service oracle to fresh connections; separate persistent and temporary namespaces; explicit effective inventories; live hardening reviewed separately | None if reviewed hardening meets the rule | Oracle for U03 acceptance; live provisioning blocked |
| 4 | HIGH | S4-04: a coherent stale mount could pass; pre-rotation backend snapshot and old-secret refusal insufficient | Trusted current activation state and rollback rejection; durable disable first; operator fencing of old backends before re-enable; initial evidence | None | U03 design |
| 5 | HIGH | S4-05: lineage retention for completed attempts, final expiry/deadline/binding predicate and cookie neutrality incomplete | Bounded non-authorizing lineage retention; atomic final check; cookie-neutral stale paths; no claim about browser ordering | None | U03 design; browser ordering is U07 evidence |
| 6 | MEDIUM | S4-06: cache TTL, hard expiry, discovery cutoff, failure classes, key removal and issuance snapshot not unified | One cache rule from the last successful fetch; invalid documents fail closed; removed keys stay removed | None | U03 design |
| 7 | MEDIUM | S4-08: failed-attempt budget gated starts but not callbacks already admitted | Enforce the rolling budget at callback admission with outstanding attempts counted; refuse without work | None | U03 design |
| 8 | MEDIUM | Stack: AnyIO GHSA-g36m-r6gw-cj73 (4.16.0, no patch) and CPython CVE-2026-119170 (3.14.10, FIPS mode) needed explicit conditions; reference and transaction-cap misalignments | AnyIO only with an excluded subprocess path; verify OpenSSL mode at B-2; align references and the four-transaction cap | None | A-2 and B-2 conditions |

The reviewer also restated the H1 conditions (no-DNS numeric address with canonical-host TLS verification, one shared 4000 ms budget inside the 5000 ms deadline, two-worker ceiling, B-3 demonstration or H1a review), and the minimum remaining Owner decisions in stages A to D.

## Executed versus not run (as stated)

Executed: current and predecessor hash bindings, frozen-artifact parity, index and byte comparison for cleanliness, ancestry, static SQL declaration counts, a clean diff check, and a bounded primary upstream advisory scan. Not run: application tests, package installs, image pulls, database connections, production operations. No files changed, no Git write.

## Where it was handled

S6 pre-instruction pass (local commit `ca287ce`) and the S6 formal pass (S6 r2 report): SUS-1 r5, stack ADR r4, U03 r4, register r4 §11 to §14. Source review: [[2026-11-30_DPT-PLAN-011_S4_Review_r1_SANITIZED]].
