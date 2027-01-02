---
id: IMP-APP-01-S6-SUMMARY
project: DoomParfum By TK
type: session_summary
status: final
owner: human-owner
updated: 2026-12-15
tags: [doomparfum, implementation, application, p30-u03, remediation, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S6 summary

PUBLIC_SAFE.
- Full report: [[2026-12-14_IMP-APP-01_S6_Report]].
- Task: [[IMP-APP-01_P30_U03_Disposable_Principal]].
- Review record: [[2026-12-14_IMP-APP-01_S5_Focused_Delta_Review_Record]].
- Handoff: [[2026-12-14_IMP-APP-01_S6_Review_Handoff]].

**Verdict: still BLOCKED.** S6 is the Owner-instructed split delivery and focused remediation after the S5 focused independent delta review. Only the reviewer closes findings: **R1-a is CLOSED by the review**, and every other blocker is preserved.

**Scope A (`plan/p30-u03-a1-core`, local `d21dcb8`).** A standalone docs-only amendment, A1-core, carrying A1-1, A1-3 and AT-04-M1 r3. Each item is byte-equal to A1 r3. It is a publication candidate, PROPOSED, awaiting an exact-scope independent review and the Owner's publication authorization.

**Scope B (`plan/p30-u03-amendment-a1`, local `8e7cf88`).** A1-2 / W-R7 stays **BLOCKED**. Upstream PostgreSQL 16.16 source and a disposable experiment show that the scoped fence role cannot hold or check continuous authority through R8. The report requests Owner decisions OD-W7-1 (R8 trust boundary) and OD-W7-2 (recovery order). No speculative revision was written.

**Scope C (code `82683c0`, then the test-only fix `7b8eb85`).**
- **R2:** sign-in publication is now bound to the ASGI send outcome, and an unpublished issued session is revoked. The disconnect drain is bounded, including for a non-cooperative child. RED on the S5 code (7 failures), then GREEN (9/9).
- **T11:** an exact per-prefix G/L comparison from contract-written expectations. Raw M6 is CONTRACT-OPEN.
- **T15:** a derived negative population plus a response oracle: 271 tests, 136 error responses, 0 violations.
- **T39:** 16 more cases, and readable persisted logs including rotations are now required: PASS.
- **T46:** the OCI descriptor chain was verified offline. The independent built-in membership is still missing, so T46 stays BLOCKED.
- **T36:** open.

**Final S6b image pair (LF-exact `7b8eb85`).**
- E-SUB-1: identical to S4 and S5.
- T29: OK.
- Static startup: 17 OK.
- T39: PASS.
- Full suite (`s6bfinal`): 319 run, OK, 3 skipped.
- H1: strict at D.

**Incident.** The first full run (`s6final`, code `82683c0`) had 1 error. The cause was a test-isolation defect that S6's own derived T15 population exposed in T26: the lock was taken in-process and never released. It was fixed test-only in `7b8eb85`, with the filename recorded beforehand and RED → GREEN shown. The images were rebuilt and the suite re-run. The failed run is retained.

**Open.**
- Independent reviews of A1-core and of the S6 delta.
- The Owner's W-R7 decisions.
- T36 and the raw-M6 contract reading.
- T46 and C-PUBLIC-H stay BLOCKED; B-2 is not satisfied; B-3 is CONDITIONAL.

**LOCAL_ONLY / NOT_PUSHED / PR_NOT_CREATED.** No push, PR, merge, live database or production action.
