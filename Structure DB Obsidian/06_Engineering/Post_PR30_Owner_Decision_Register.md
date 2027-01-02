---
id: POST30-ODP-1-DECISION-REGISTER
project: DoomParfum By TK
type: owner_decision_register
status: recorded
register_revision: 16
owner: human-owner
updated: 2027-01-02
timezone: Asia/Bangkok
tags: [doomparfum, owner-decisions, post30, application, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# POST30-ODP-1 — Owner decision register (current: register revision 16)

> [!NOTE]
> Register revision 1 is §1 to §5 below, unchanged in substance (its committed bytes, SHA-256 `b46b7bce92571a9b008abd1a922432fa5a4db0d78e8ad71184a488b98896e9d7`, are preserved at commit `39acbbd`). Register revision 2 adds §6 (the Owner direction of 2026-11-30) and §7 (the consolidated decision list) and one history row. No earlier decision row is rewritten. Register revision 3 (DPT-PLAN-011 S5) adds §8 (the Owner's S5 directions and the S4 review intake record), §9 (the current staged gate list, superseding §7 for current use; §7 is kept as history) and §10 (additive clarifications of historical and current candidate references), and one history row; register revision 2's committed bytes (SHA-256 `152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84`) are preserved at commit `c62e296`. Register revision 4 (DPT-PLAN-011 S6) adds §11 (intake of the S5 delta review, with integrity now verified for both review reports), §12 (the current staged gate list, superseding §9 for current use; §9 is kept as history) and §13 (additive clarifications), and one history row; register revision 3's committed bytes (SHA-256 `0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc`) are preserved at commit `5ebfa5a`. The S6 formal pass appends §14 and one history row to register revision 4. The bytes before that pass (SHA-256 `748d209490743f0cac99511849ef7311970fee8db2308a4c6ea1187bae340697`) are preserved at commit `ca287ce`. Register revision 5 (DPT-PLAN-011 S7) appends §15 (five Data/Media design decisions, label reconciliation, the current 15-row status and the S6 audit intake status) and one history row; register revision 4's final bytes (SHA-256 `90ebee34acd7928d67d9e0f94e6ff19f9aca4b7c7ec1f709f0521c2720646fb8`) are preserved at commit `868e3e7`. Register revision 6 (DPT-PLAN-011 S7 Batch 1) appends §16 (verification of the re-supplied S6 review, the Batch 1 successor candidates and the refined Stage A list) and one history row; §15, including its historical statement that the S6 audit was not received, is unchanged; register revision 5's bytes (SHA-256 `2cf4cf7c0264b19db29b3da2daa0039b6bb2df597889f65fa935947c2b1fcf0a`) are preserved at commit `fcd9215`. Register revision 7 (DPT-PLAN-011 S8) appends §17 (intake status of the Part 1 final review, the Owner's design-only ACCEPT-DESIGN for Stage A items A-2 and A-3, the S8 successor candidates and the current Stage A list) and one history row; §16 is unchanged; register revision 6's bytes (SHA-256 `9344a359f780a804881762754815079fce7102f69bdf177db0ce4f9e1452d8e4`) are preserved at commit `b6b6445`. Register revision 8 adds §18 (DPT-PLAN-011 S9: the S8 focused review and the later verification of the Part 1 final review; corrected candidates U03 revision 7 and SUS-1 revision 8; proposed, unanswered texts for A-1, A-4 and APP-03; **no new Owner decision**). Register revision 9 adds §19 (DPT-PLAN-011 S10: intake of the S9 focused review, the reviewer-eligibility determination, the resolution of its findings F-1 to F-3 in the decision wording, the Owner's coordinated decision set **A-1 and A-4** and the separate **APP-03** disposition) and one history row; §18, including its proposed texts, is unchanged; register revision 8's bytes (SHA-256 `52b161e9006c8bcd9c936a792bfb3e733f34be5f6c84b2f9fc3efedf54ce3dbc`) are preserved at commit `1988e17`. Register revision 10 adds §20 (DPT-PLAN-015 S34: U02-NB accepted) and one history row; register revision 9's bytes (SHA-256 `7474afa36ca2f79533533ce5155811f96979a6c763afaa48c7f378a144e65def`) are preserved at commit `c2a9a80`. Register revision 11 adds §21 (DPT-PLAN-011 AS-S4: the Owner's decisions S1-P, P18-1 and P18-2) and one history row; register revision 10's bytes (SHA-256 `622b12b5a7a48b10fcca26ba0ceeb38cef421af6b4d97711a639f0463aaf6ad5`) are preserved at commit `902f34f`.

> [!IMPORTANT]
> **A record of Owner decisions, separate from the frozen packet.** [[Post_PR30_Owner_Decision_Packet]] (POST30-ODP-1 revision 1) and its nine normative annexes are frozen and unchanged; their text still reads "PROPOSED / UNANSWERED" because it records the proposal as reviewed. This register records what the Owner decided afterwards. Where the two differ, the packet is the proposal history and this register is the decision record. No signature or authenticated authorization artifact exists for these decisions; none is claimed.

## 1. Binding

| Item | Value |
|---|---|
| Packet | POST30-ODP-1 |
| Revision | 1 |
| Packet SHA-256 (Owner-supplied; verified against the Git LF bytes on `main` `a926385` and the freeze manifest) | `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` |
| Normative annexes | 9/9 match [Post_PR30_Packet_Freeze.json](../08_Operations/Test_Evidence/Post_PR30_Packet_Freeze.json) (verified 2026-11-28) |
| Documents the Owner reviewed before deciding | [[Post_PR30_APP_Decision_Brief]] (`48d734d79dbf5bc343a60efd1c1defaded38ef337331cc4c4993cef5b1ffae53`); [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1 revision 1, `62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c`); the DPT-GATE-012 continuation proposal (recorded on the security workstream) |
| Channel | Owner instruction "Owner APP Decisions, Targeted SUS-1 Revision and U03 Contract Preparation", supplied through the agent chat. Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority |
| Exact Owner decision time | **NOT CONFIRMED** (the instruction carries no decision timestamp) |
| Recorded by | Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`, DPT-PLAN-011 S3 |
| Recording time | 2026-11-28T16:52Z (23:52 Asia/Bangkok), session recording time only |

## 2. Decisions — Owner's exact wording

Each block reproduces the Owner's submitted text. Bracketed headings are added for navigation only.

### APP-01

> Disposition:
> ACCEPT-DESIGN APP01-C-PYTHON-SEPARATE
>
> Exact scope:
> Python backend/domain with logically separate UI; no framework or runtime selected.
>
> Operational / implementation authorization:
> NONE.

### APP-02

> Disposition:
> ACCEPT-DESIGN APP02-EVALUATE-FASTAPI
>
> Exact scope:
> Pinned backend/auth/driver ADR preparation only; no installation or framework selection.
>
> Operational / implementation authorization:
> NONE.

### APP-04

> Disposition:
> ACCEPT-DESIGN APP04-PER-SUBJECT-LOGIN-CLEAN
>
> Exact scope:
> Pinned principal annex and session profile; no provisioning, credentials, role or grant change.
>
> Operational / implementation authorization:
> NONE.

### APP-05

> Disposition:
> ACCEPT-DESIGN APP05-READONLY-CATALOGUE-DETAIL
>
> Exact scope:
> Authorized catalogue/detail and session/privacy controls, unknown states and image placeholders only.
>
> Operational / implementation authorization:
> NONE.

### APP-06

> Disposition:
> ACCEPT-DESIGN APP06-READ-V1-BOUNDS
>
> Exact scope:
> POST30-READ-1 and POST30-READ-BUDGET-1 including exact values in the pinned ADR/principal annexes, design only.
>
> Operational / implementation authorization:
> NONE.

### APP-07

> Disposition:
> ACCEPT-DESIGN APP07-NOSTORE-NOOFFLINE
>
> Exact scope:
> Private/no-store, no persistent/shared/offline private cache, clear managed buffers on logout/user switch.
>
> Operational / implementation authorization:
> NONE.

### APP-03

> Disposition:
> REQUEST-REVISION
>
> Target:
> POST30-APP03-SUS-1
>
> Expected SHA-256:
> 62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c
>
> Revision scope:
> SUS-IR-01 through SUS-IR-06 only.
>
> Preserve the separate Next.js UI server direction and the accepted V1.1 visual baseline.
>
> APP-03 is NOT ACCEPTED.

The expected SHA-256 equals the committed bytes of SUS-1 revision 1 (verified 2026-11-28). The SUS-IR findings come from a static architecture-document review of SUS-1. **They are not G-IND findings and have no bearing on DPT-GATE-012 / U01 r14.**

### Additional Owner directions (not packet rows)

> Live-data 404:
> LR-08-B — evaluate a stable Single Root Layout architecture.
>
> This is a design/evaluation direction, not permission to implement the routing change.

> Notes:
> Preserve the existing visual design and route. Use editorial content or an honest unavailable state in the first live slice, without relying on the mock dataset.

## 3. Resulting status of the 15 packet rows

| Row | Status after this register | Notes |
|---|---|---|
| APP-01 | **ACCEPT-DESIGN** `APP01-C-PYTHON-SEPARATE` | Design only; authorization NONE |
| APP-02 | **ACCEPT-DESIGN** `APP02-EVALUATE-FASTAPI` | ADR preparation only; no framework selected |
| APP-04 | **ACCEPT-DESIGN** `APP04-PER-SUBJECT-LOGIN-CLEAN` | Design only; no provisioning |
| APP-05 | **ACCEPT-DESIGN** `APP05-READONLY-CATALOGUE-DETAIL` | Design only |
| APP-06 | **ACCEPT-DESIGN** `APP06-READ-V1-BOUNDS` | Design values only |
| APP-07 | **ACCEPT-DESIGN** `APP07-NOSTORE-NOOFFLINE` | Design only |
| APP-03 | **REQUEST-REVISION** of POST30-APP03-SUS-1 | **NOT ACCEPTED**; revised candidate: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2]] (revision 2), awaiting Owner review |
| DATA-01 | UNANSWERED | Inside the U01 BatchA gate (DPT-GATE-012, Contract r14 §7 step A2) |
| DATA-02 | UNANSWERED | |
| DATA-03 | UNANSWERED | |
| DATA-04 | UNANSWERED | Inside the U01 BatchA gate |
| DATA-05 | UNANSWERED | |
| MEDIA-01 | UNANSWERED | Outside the first slice |
| MEDIA-02 | UNANSWERED | Outside the first slice |
| SEQ-01 | UNANSWERED | Inside the U01 BatchA gate |

**Counts:** 6 ACCEPT-DESIGN (APP-01, -02, -04, -05, -06, -07); 1 REQUEST-REVISION (APP-03); 8 UNANSWERED (5 DATA, 2 MEDIA, SEQ-01). Total 15.

## 4. What these decisions unlock, and what they do not

| Unlocked (preparation only) | Not unlocked |
|---|---|
| A pinned backend/auth/driver ADR (APP-02): [[Post_PR30_Backend_Stack_ADR]] | Any package installation, dependency manifest, backend project or framework selection |
| P30-U03 contract preparation (APP-01, -02, -04, -07; U03 has no U01 prerequisite): [[Post_PR30_U03_Application_Principal_Contract]] | U03 implementation, a task ID, an implementation branch, provisioning, credentials, roles, grants or migrations |
| A revised APP-03 candidate (REQUEST-REVISION) | APP-03 acceptance, frontend code, configuration or route changes |
| | Any data transition, field acceptance, hold release or promotion (DATA rows remain UNANSWERED); media; matching; deployment |

Operational / implementation authorization for every row: **NONE**.

## 5. Register history

| Register revision | Date | Change |
|---|---|---|
| 1 | 2026-11-28 | First record of Owner dispositions for APP-01 to APP-07 and the two additional directions |
| 2 | 2026-11-30 | Owner design directions ST-D1 to ST-D7, U03-D1 to U03-D9 and the Keycloak evaluation (§6); consolidated decision list for SUS-1 r3, stack ADR r2 and U03 contract r2 (§7). No packet row changes status |
| 3 | 2026-11-30 | S5: Owner directions for remediating the S4 review (§8); S4 review intake record (§8.3); staged gate list A to D (§9); clarifications (§10). No packet row changes status |
| 4 | 2026-12-01 | S6: intake of the S5 delta review and verification of both review reports (§11); staged gate list for SUS-1 r5, stack ADR r4 and U03 r4 (§12); clarifications (§13). No new Owner direction; no packet row changes status |
| 4 (S6 formal pass) | 2026-12-01 | The Owner's formal S6 instruction recorded after the pre-instruction pass (§14): routing discrepancy, review provenance, sanitized review records, directions, conformance completion of the same candidate revisions, and gate-list amendments. No packet row changes status |
| 5 | 2026-12-01 | S7: Owner design-only dispositions ACCEPT-DESIGN for DATA-02, DATA-03, DATA-05, MEDIA-01 and MEDIA-02 (§15); label reconciliation with the canonical-field annex; current 15-row status (11 ACCEPT-DESIGN, 1 REQUEST-REVISION, 3 UNANSWERED); S6 audit not received, integrity NOT VERIFIED |
| 6 | 2026-12-01 | S7 Batch 1 (§16): the re-supplied S6 review VERIFIED (both bindings); SUS-1 revision 6 and U03 revision 5 prepared (PROPOSED); stack ADR revision 4 retained; Stage A refined. No new Owner decision; no packet row changes status (11 / 1 / 3) |
| 7 | 2026-12-03 | S8 (§17): Part 1 final review intake (original NOT VERIFIED: file not available); Owner design-only ACCEPT-DESIGN for Stage A **A-2** (POST30-STACK-ADR-1 revision 4) and **A-3** (KC-D1, KC-D3, KC-D4); U03 revision 6 and SUS-1 revision 7 prepared (PROPOSED); A-1 and A-4 pending. No packet row changes status (11 / 1 / 3); A-2 and A-3 are contract-level Stage A decisions, not packet rows |
| 8 | 2026-12-04 | S9 (§18): the S8 focused review VERIFIED (10361 B, `5da9117c…3bb`) and the Part 1 final review VERIFIED later (14585 B, `7ecbbf00…aa26`); U03 revision 7 and SUS-1 revision 8 prepared (PROPOSED); stack ADR revision 4 retained; proposed texts for A-1, A-4 and APP-03 (not answers). No Owner decision recorded; packet rows unchanged (11 / 1 / 3) |
| 9 | 2026-12-04 | S10 (§19): the S9 focused review VERIFIED (18619 B, `d939102b…cc67`; non-author, non-isolated, not G-IND) and imported as a sanitized record; reviewer eligibility determined (non-author required and met; isolation and a different model family stated preferences); findings F-1 to F-3 resolved in the decision wording; Owner **A-1** and **A-4** ACCEPT-DESIGN as one coordinated set; Owner **APP-03** ACCEPT-DESIGN `SEPARATE-UI-SERVER` with SUS-1 revision 8. Packet rows now **12 ACCEPT-DESIGN / 0 REQUEST-REVISION / 3 UNANSWERED** |
| 10 | 2026-12-25 | DPT-PLAN-015 S34 (§20): Owner decision U02-A, **U02-NB accepted** as the planning contract for names and brands (policy r4). Packet rows unchanged (12 / 0 / 3); no claim, identity, right, amendment or gate |
| 11 | 2026-12-25 | DPT-PLAN-011 AS-S4 (§21): Owner decisions **S1-P** (U03 accepted in two steps, amendment r2), **P18-1** (storage plan DPT-PLAN-018 r3) and **P18-2** (MC-1, a limited exception for U04-NB), all as planning. Packet rows unchanged (12 / 0 / 3); no code, claim, identity, right, release of list F or gate |
| 12 | 2026-12-25 | IMP-APP-01 (§22): Owner decision **S1-R, first part:** a technical reviewer for the two checks E2 and E3 of U03. No result, no approval and no other review. Packet rows unchanged (12 / 0 / 3); no claim, right or gate changed |
| 13 | 2026-12-25 | DPT-PLAN-019 (§23): Owner decisions **P19-1** (read contract for name and brand, r4), **P19-2** (MC-2, a limited exception for U05 to U07, name and brand only) and **P19-3** (two named exceptions from P17-1 for U05-NB), all as planning. Packet rows unchanged (12 / 0 / 3); no code, claim, identity, right or gate |
| 16 | 2027-01-02 | DPT-PLAN-022 (§26): Owner decisions **P22-1** (contract for materials and notes, r2), **P22-2** (one person for a word taken over as it is) and **P22-3** (a checker may be built after the merge, invented words only), all as planning. Revisions 14 and 15 have no row here; they are §24 and §25. Packet rows unchanged (12 / 0 / 3); no claim, identity, right or gate changed |

A later decision is recorded as a new register revision; earlier rows are never rewritten.

## 6. Register revision 2 — Owner direction of 2026-11-30

### 6.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "Final Targeted Application Contract Corrections and Keycloak Evaluation", supplied through the agent chat: a provisional workflow instruction, not authenticated authority |
| Exact Owner decision time | **NOT CONFIRMED** |
| Recorded by | Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`, DPT-PLAN-011 S4 |
| Recording time | 2026-11-30 (session recording time only) |
| Documents the direction refers to | SUS-1 revision 2 (`077238c79b722b35d204ff7cf036c1fd4f62bcfbbca7c8e88dc432a28bfd5f3b`), POST30-STACK-ADR-1 revision 1 (`150201b74f1f37d3671630e0d5e411cdd835209570e03eb4234a4cbf5ec8bb23`), POST30-U03-CONTRACT-1 revision 1 (`c0bcfe72c766841b5e8d52dd18ddc69638f69c6403ae10be62041cbff22736e8`); all verified against their committed bytes before use |

### 6.2 Owner's exact wording

> เลือก Identity Provider: Self-hosted OIDC ให้ประเมิน Keycloak
> เห็นชอบแนวทาง ST-D1–D7 และ U03-D1–D9 ที่แนะนำในรอบก่อน ให้แก้ SUS และ U03 findings เฉพาะจุด พร้อมตรวจ dependency compatibility และ security advisories จัดทำ Prompt สำหรับ Claude Code โดยยังไม่อนุญาตติดตั้ง Implementation, Push, PR creation, Database access หรือ Real Data Binding

Recorded interpretation (supplied with the instruction): **acceptance of design directions** and authorization to prepare **corrected documentation only**. It is not acceptance of an exact stack, a revised contract, an implementation task or any operational authority. Installation, implementation, push, PR creation, database access and real-data binding are **not** authorized.

### 6.3 Directions recorded (three separate states)

| Item | Direction recorded | Exact-contract acceptance | Operational authorization |
|---|---|---|---|
| ST-D1 | CPython 3.14.10 (verify release, lifecycle, compatibility) | Not given | NONE |
| ST-D2 / U03-D2 | Self-hosted OIDC; Keycloak as primary evaluation candidate; no version, image, realm, account, credential, database or infrastructure selected or authorized | Not given | NONE |
| ST-D3 | L2: system libpq ≥ 17 in the Linux container; Docker primary; native Windows compatibility remains a verification requirement | Not given | NONE |
| ST-D4 | S2S-A: runtime-mounted random bearer credential through a protected internal channel; caller authentication never grants subject authority | Not given | NONE |
| ST-D5 / U03-D5 | In-memory, single authoritative service instance; restart ends all sessions and transactions | Not given | NONE |
| ST-D6 | Mandatory OpenTelemetry API may be retained; no SDK, exporter, external service, auto-instrumentation or telemetry egress | Not given | NONE |
| ST-D7 | Evaluate Uvicorn 0.54.0 and 0.55.0; recommend one | Not given | NONE |
| U03-D1 | Stack per the directions above, pending the corrected stack ADR | Not given | NONE |
| U03-D3 | SCRAM-SHA-256 credential in a runtime-mounted secret file | Not given | NONE |
| U03-D4 | PostgreSQL TLS with `sslmode=verify-full` | Not given | NONE |
| U03-D6 | `dpt_catalogue_reader` as the proposed group role, with complete effective-privilege verification | Not given | NONE |
| U03-D7 | Bounded process log only; no persistent audit store | Not given | NONE |
| U03-D8 | One approved pilot subject, the Human Owner; the actual issuer/`sub` binding is not created or inferred | Not given | NONE |
| U03-D9 | Read-only live revalidation required before future provisioning, subject to a separate explicit operational authorization; **not** authorized now | Not given | NONE (revalidation itself not authorized) |

**Unchanged by revision 2:** APP-01, APP-02, APP-04, APP-05, APP-06, APP-07 remain ACCEPT-DESIGN; APP-03 remains **REQUEST-REVISION / NOT ACCEPTED**; DATA-01 to DATA-05, MEDIA-01, MEDIA-02 and SEQ-01 remain **UNANSWERED** (DATA-01, DATA-04 and SEQ-01 inside the U01 BatchA gate). Counts stay 6 ACCEPT-DESIGN / 1 REQUEST-REVISION / 8 UNANSWERED. The prior directions (evaluate LR-08-B; keep Notes) stand.

### 6.4 Documents prepared under this direction (PROPOSED, not accepted)

[[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r3]] (POST30-APP03-SUS-1 revision 3), [[Post_PR30_Backend_Stack_ADR_r2]] (POST30-STACK-ADR-1 revision 2, including the Keycloak evaluation), [[Post_PR30_U03_Application_Principal_Contract_r2]] (POST30-U03-CONTRACT-1 revision 2). Their exact SHA-256 values are published in the DPT-PLAN-011 S4 session report and the task note, never inside the documents themselves.

## 7. Consolidated decision list (register revision 2)

One coordinated reference per decision; where the stack ADR, SUS-1 and the U03 contract name the same choice, it appears **once** here. A direction already given (§6.3) is not asked again: what remains is the exact acceptance or a genuinely open choice. Recommendations are listed first.

### A. Required before the planning contracts can be accepted

| Ref | Decision | Covers | Options (recommendation first) |
|---|---|---|---|
| D-APP03 | APP-03 disposition for SUS-1 r3; acceptance of its residuals (UI-server confidentiality boundary; revocation residual now C4/C5 only; LO-07); confirmation of the N-1 to N-4 dispositions (SUS-1 r3 §20) | SUS-1 r3 §16 items 1–3 | ACCEPT-DESIGN `SEPARATE-UI-SERVER` with SUS-1 r3 at its SHA-256 / REQUEST-REVISION / DEFER-UI |
| D-STACK | Acceptance of the exact stack: CPython 3.14.10; FastAPI 0.165.0 (telemetry disabled); Starlette 1.10.0; Pydantic 2.14.4 / pydantic-core 2.50.5; Uvicorn **0.54.0**; psycopg 3.3.9 pure-Python with Debian `libpq5 17.12-0+deb13u1`; Authlib 1.9.10 / joserfc 1.8.0 / cryptography 50.0.2; anyio 4.16.0; `opentelemetry-api` **exactly 1.45.2**; base image by digest | ST-D1, ST-D3, ST-D5, ST-D6, ST-D7, U03-D1, U03-D5 | Accept stack ADR r2 / request revision |
| D-HTTP | OIDC back-channel HTTP client | ST-D8 | H1 standard-library `urllib` with a hardened opener / H2 `httpx` (not evaluated) |
| D-WIN | Native Windows support for the service | ST-D3W; U03-T22 expected observation | W1 Linux container only / W2 native with verified bundled libpq ≥ 17 / W3 native with a separate client library |
| D-S2S | Protection of the UI → service hop with the directed S2S-A bearer | ST-D4a; SUS-1 r3 §13 | P1 server-authenticated TLS + bearer / P2 mutual TLS / P3 plaintext as an accepted pilot residual |
| D-KC-A | Provider items the contracts depend on: KC-D1 (Keycloak 26.8.2 at its digest, patch window 14 days), KC-D3 (confidential client, `client_secret_basic`, standard flow only, PKCE S256, one exact redirect URI, refresh tokens off), KC-D4 (RS256 only) | ST-D2, U03-D2; SUS-1 r3 PV-04, PV-17 | As recommended in stack ADR r2 §7.7 / alternatives listed there |
| D-U03 | Acceptance of U03 contract r2 including the §7.6 manifest and the §14 values E1 to E8 (transaction capacity, admission key, memory bounds, verifier format, route parameters, log bound, rotation path T1/T2, connection limit) | U03-D3, U03-D4, U03-D6, U03-D7, U03-D8 | Accept / request revision |
| D-PUBLIC | Whether to pursue, separately, a reviewed migration amendment removing `PUBLIC`'s default `TEMPORARY` (blast radius unassessed) | U03 r2 §7.6 M8 | Not now; neutralize as in M8 / commission a separate amendment |

### B. Required before isolated disposable implementation can begin

| Ref | Decision |
|---|---|
| B-1 | Separate implementation authorization (U03 r2 §13 template): task ID, branch, exact allowed files (E9), permission to install pinned dependencies in isolation, build containers, and run a disposable PostgreSQL ≥ 16.16 (E11), a synthetic test issuer (E10) and a throw-away test CA (E12) |
| B-2 | Re-verification of every pin, digest and advisory at authorization time and acceptance of the produced lock (E13) |

### C. Required only before real-provider provisioning or live integration (each its own operational authorization)

| Ref | Decision |
|---|---|
| D-PG | Upgrade of the DoomParfum PostgreSQL foundation from the last recorded 16.15 to ≥ 16.16, then revalidation (U03 PR-8) |
| C-REVAL | Read-only live revalidation (U03-D9 direction; PR-7) |
| D-KC-C | Keycloak infrastructure items: KC-D2 (dedicated PostgreSQL instance, its major version and credential custody), KC-D5 (terminator → Keycloak re-encryption), KC-D6 (loopback-only administration, temporary bootstrap administrator removed), KC-D7 (pilot realm policy: no registration, brokering, federation or e-mail; local user with a second factor); creation of the real Keycloak instance, realm, client and the Owner's account |
| D-TLS | TLS terminator component, local CA, application and identity host names, canonical origin (SUS-1 r3 §13) |
| C-PROV | Provisioning of the Owner's LOGIN, credential, `dpt.users` row, private scope and issuer/`sub` binding (U03 PR-6; U03-D8 direction) |

### D. Deferred to U05, U06 or U07 (not decided now)

| Unit | Items |
|---|---|
| U05 | Narrow read policies and grants for the group in its own migration; catalogue repository; revoke-on-create for new functions (U03 r2 §7.3, M12) |
| U06 | Final-gate rights and selection re-evaluation and their epoch tokens; cursors; response caps for reads |
| U07 | LR-08-B spike and its decision; UP-G1 spike (UI publication check placement); the C4 window value; sign-in page, settings and EN/TH string approval; editorial content for live Home and Notes; the live CSP `form-action` change |

Not in this list: DATA-01 to DATA-05, MEDIA-01, MEDIA-02, SEQ-01 (unanswered packet rows; DATA-01, DATA-04, SEQ-01 inside the U01 BatchA gate) and everything in DPT-GATE-012.

## 8. Register revision 3 — Owner directions for the S4 review remediation (2026-11-30)

### 8.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DPT-PLAN-011 S5: Bounded S4 Review Remediation", supplied through the agent chat: a provisional workflow instruction, not authenticated authority |
| Exact Owner decision time | **NOT CONFIRMED** |
| Recorded by | Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`, DPT-PLAN-011 S5 |
| Candidates the directions refer to (verified on Git LF bytes at `c62e296` before use) | SUS-1 r3 `e6a4cf75d0da95f778baa7595c8b0b404cbd0bc66a298eac8080f89d7c4e83b1`; stack ADR r2 `ed089af50b063351ab12e2f729015f8c8bfe82b162aa56bf686cdf2f08f7a3a1`; U03 r2 `6fbcfa74db479ea1519d1f3ccbca192d41f949d6fee9824399e1c770820cdbe3`; register r2 `152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84` |
| Scope | Design directions for preparing revised contracts only; **not** exact acceptance and **not** operational authorization. No installation, implementation, database access, publication or real-data operation |

### 8.2 Directions recorded (each: direction recorded; exact acceptance not given; operational authorization NONE)

| Ref | Owner direction (wording from the S5 instruction, condensed only where marked …) |
|---|---|
| D-STACK | "Retain the existing candidate architecture and package pins unless a newly verified applicable advisory or incompatibility requires an explicit replacement recommendation." |
| D-HTTP | "H1 remains preferred: hardened standard-library urllib. It remains conditional on an enforceable deadline and bounded worker-resource contract." |
| D-WIN | "W1 — Linux container-only backend runtime. Windows remains the development host through Docker Desktop. Native Windows backend execution is outside the supported runtime scope." |
| D-S2S | "P1 — server-authenticated TLS plus runtime-mounted bearer credential. The service credential grants no application-subject authority. No plaintext fallback." |
| D-KC-A | "Retain the evaluated Keycloak 26.8.2 candidate and recorded digest, subject to re-verification. Confidential client, client_secret_basic, authorization-code flow, PKCE S256, one exact callback, RS256 only, refresh tokens off." … "Critical applicable advisories must not be ignored merely because the proposed routine patch window has not elapsed." |
| D-PUBLIC | "Do not introduce a global PUBLIC revoke in this remediation. However, the decision not to revoke PUBLIC globally is not acceptance of arbitrary credential-level write capabilities." |
| E7 | "Prefer T2 — operator-controlled backend termination." |
| E2 | "Use an explicit single global subject-independent authentication admission key for the loopback single-owner pilot." "Preserve the frozen rolling 60-second read limit." |
| E6 | "Audit events remain in a bounded in-memory ring only. No persistent audit store and no audit-event emission to container stdout/stderr." |
| APP-03 | "Remain REQUEST-REVISION / NOT ACCEPTED." … "Do not accept a weaker pre-publication revocation residual." |

Unchanged: APP-01, APP-02, APP-04, APP-05, APP-06, APP-07 ACCEPT-DESIGN; APP-03 REQUEST-REVISION / NOT ACCEPTED; DATA-01 to DATA-05, MEDIA-01, MEDIA-02, SEQ-01 UNANSWERED (DATA-01, DATA-04, SEQ-01 inside the U01 BatchA gate). Counts 6 / 1 / 8.

### 8.3 S4 application-contract review — intake record (sanitized; not the original)

| Item | Value |
|---|---|
| Reviewer and date | Codex, 2026-11-30 (as stated by the Owner) |
| Provenance (as stated by the Owner) | A bounded non-author technical review conducted in an existing conversation, not a fresh clean-room session; independence from every earlier contribution was **not** established; it must not be described as unconditional clean-session independence; it is **not** DPT-GATE-012 / U01 G-IND |
| Integrity binding (Owner-supplied) | Normalized SHA-256 `15c039f4cac3520ee373cd4e55c7c179e78cc75ec2912fe3277f2b22311ae5d3`, 29358 UTF-8 bytes (normalization: report heading through the final implementation paragraph, LF line endings, trailing whitespace removed per line, one terminal LF; separator and integrity footer excluded) |
| Verification by the S5 author | **NOT VERIFIED**: the report was not supplied with the instruction and no matching file was found in the repository checkouts. The reviewer's original wording is therefore not reproduced here; this record is not the reviewer artifact |
| Verdicts (as stated) | SUS-1 r3 **BLOCKED**; stack ADR r2 **CONDITIONAL**; U03 r2 **BLOCKED** |
| Findings (as stated) | S4-01 HIGH, S4-02 MEDIUM, S4-03 HIGH, S4-04 HIGH, S4-05 HIGH, S4-06 MEDIUM, S4-07 MEDIUM, S4-08 MEDIUM, S4-09 MEDIUM, S4-10 LOW (4 HIGH, 5 MEDIUM, 1 LOW); all static; no runtime test executed |
| Handling | None downgraded or closed. Corrections prepared in SUS-1 r4, stack ADR r3, U03 r3; disposition matrix in the DPT-PLAN-011 S5 report. Closure requires a fresh non-author review |

## 9. Current staged gate list (register revision 3; supersedes §7 for current use)

Directions already recorded (§6.3, §8.2) are not asked again; what remains is exact acceptance, an authorization, a demonstration, or a genuinely open item. Mapping of the §7 references still cited in unchanged sections of earlier text: D-U03 → A-1; D-STACK, D-WIN, D-S2S, D-HTTP → A-2; D-KC-A → A-3; D-PUBLIC → C-PUBLIC-H (direction: no global revoke in this remediation); D-APP03 → D/U07; D-PG → C-PG; B-1, B-2, C-REVAL, C-PROV, D-KC-C, D-TLS unchanged.

### A. U03 exact design acceptance

| Ref | Item |
|---|---|
| A-1 | Exact acceptance of POST30-U03-CONTRACT-1 **revision 3**: the §5A activation model, §5B primitive, §5C publication records, §5D audit custody, §6A admission, §6B back-channel contract, §7.6 G1 inventory and G3 residual list, and the §14 values E1 to E8 and E15 to E18 |
| A-2 | Exact acceptance of POST30-STACK-ADR-1 **revision 3** (pins retained; W1; P1; H1 under its conditional contract) |
| A-3 | Exact acceptance of the Keycloak items KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 |
| A-4 | Confirmation of the two interpretations U03's primitive relies on: SUS-1 r4 §20 N-5 (revocation barrier) and N-6 (publication handle as internal transport metadata) |

### B. Disposable U03 implementation authorization

| Ref | Item |
|---|---|
| B-1 | Separate implementation authorization (U03 r3 §13 template): task ID, branch, exact files (E9), isolated dependency installation, containers, a disposable PostgreSQL ≥ 16.16 (E11), the synthetic test issuer (E10), a throw-away test CA (E12). **Live PostgreSQL maintenance is not a prerequisite** |
| B-2 | Re-verification of every pin, digest and advisory at authorization time, and acceptance of the produced hash-pinned lock (E13) |
| B-3 | H1 demonstration inside the disposable implementation (U03-T42); if BLOCKED, a separate decision to evaluate H1a |

### C. Live provisioning and PostgreSQL maintenance (each its own operational authorization)

| Ref | Item |
|---|---|
| C-PG | Upgrade of the DoomParfum PostgreSQL server from the last recorded 16.15 to ≥ 16.16, then revalidation |
| C-REVAL | Read-only live revalidation (U03-D9 direction), including `pg_hba` restriction of application LOGINs to the DoomParfum database |
| C-PUBLIC-H | **Blocker:** the raw-credential residuals R-2 (`TEMPORARY`) and R-3 (large-object writes) conflict with the frozen least-privilege requirement (U03 r3 §7.6). Resolve by a separately reviewed `PUBLIC`-hardening migration amendment (with a blast-radius assessment) or by the frozen annex's own amendment procedure |
| D-KC-C | Keycloak infrastructure: KC-D2, KC-D5, KC-D6, KC-D7; creation of the real instance, realm, client and the Owner's account |
| D-TLS | TLS terminator component, local CA, application and identity host names, canonical origin |
| C-PROV | Provisioning of the Owner's LOGIN, credential, `dpt.users` row, private scope, issuer/`sub` binding and the first activation record |

### D. Deferred U05 / U06 / U07 obligations (not decided now)

| Unit | Items |
|---|---|
| U05 | Narrow read policies and grants for the group in its own migration; catalogue repository; revoke-on-create for new functions |
| U06 | Demonstration of actual bounded enqueue coordination through the ASGI server (**BLOCKED / NOT DEMONSTRATED**), rights and selection epochs and expiry, backpressure, the 100 ms bound in the real path, the publication-handle transport binding, cursors and read response caps |
| U07 | UP-G1 spike (UI publication within the confirmation deadline, **BLOCKED**); the Δ_UI measurement; the LR-08-B spike and its decision; the APP-03 disposition for SUS-1 r4 with confirmation of N-1 to N-6 and the C5 / LO-07 / UI-server-boundary residuals (no pre-publication window is offered); sign-in, settings and EN/TH approvals; editorial content for live Home and Notes; the live CSP `form-action` change |

Not in this list: DATA-01 to DATA-05, MEDIA-01, MEDIA-02, SEQ-01, and everything in DPT-GATE-012.

## 10. Additive clarifications (register revision 3; earlier text unchanged)

1. §3's APP-03 note ("revised candidate … revision 2, awaiting Owner review") is historical. The current candidate is SUS-1 **revision 4**; revisions 1 to 3 are superseded and none is accepted.
2. §4's links to [[Post_PR30_Backend_Stack_ADR]] and [[Post_PR30_U03_Application_Principal_Contract]] name revision 1 of each, as prepared then. The current candidates are [[Post_PR30_Backend_Stack_ADR_r3]] and [[Post_PR30_U03_Application_Principal_Contract_r3]].
3. §6.4 lists the candidates prepared under the 2026-11-30 direction (SUS-1 r3, stack ADR r2, U03 r2); they are superseded by SUS-1 r4, stack ADR r3 and U03 r3 ([[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r4]]), whose hashes are published in the S5 report and task note, never inside the documents.
4. §7 remains as recorded; for current use, §9 replaces it. D-HTTP, D-WIN, D-S2S and D-PUBLIC from §7 now carry recorded directions (§8.2); the static counts quoted in earlier candidates (for example "30 SECURITY DEFINER functions") are refined in U03 r3 §7.1 (37 declaration statements, 35 distinct signatures, 30 / 29 definer), with the disposable catalog inventory as the authoritative installed-state oracle.

## 11. Register revision 4 — S5 delta review intake (2026-12-01)

### 11.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | The Owner supplied, through the agent chat, the S5 delta review report and the original S4 review report, **without accompanying instruction text**. The S6 session treated the supply as a request to prepare the review's own "smallest corrections" for re-review. That reading is the agent's inference, recorded as such; it is **not** an Owner decision, acceptance or authorization |
| Exact Owner decision time | Not applicable (no decision was given) |
| Recorded by | Claude Code session `829b0cf5-24d6-49b7-8493-202f117714f6`, DPT-PLAN-011 S6 |
| Candidates reviewed (verified on Git LF bytes at `5ebfa5a` before use) | SUS-1 r4 `5bc49ea9172bc02a87a6ab3af492ec83a5a15743b385c20de2f534523f7d97d0`; stack ADR r3 `8b9ea19ec6e4415781edcb41e53f66c3124014b5dabd9a832a7d0d9eda2d70d3`; U03 r3 `abd969ae3460589acffa19d7f114b1e34e8ffd86fb5a776bf0e6bc18996aafb8`; register r3 `0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc` |
| Scope | Targeted proposed corrections only. No installation, implementation, database access, publication or real-data operation |

### 11.2 S5 delta review — intake record

| Item | Value |
|---|---|
| Reviewer and date | Codex, GPT-6 family (serving variant not exposed), session `01a22ce4-002a-70c1-887b-2ce46c793e61`, 2026-11-30 Asia/Bangkok, as stated in the report |
| Provenance (as stated in the report) | Non-author, new session on the available record; independence from every contribution outside that record not established; **not** DPT-GATE-012 / U01 G-IND |
| Integrity | SHA-256 `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef`, 25066 UTF-8 bytes (normalized scope: heading through the last bullet of the tool execution report, LF, trailing whitespace removed, one terminal LF; separator and footer excluded). **VERIFIED** by the S6 author: the supplied file is exactly that scope and hashes to the stated value |
| Verdicts | SUS-1 r4 **BLOCKED**; stack ADR r3 **CONDITIONAL**; U03 r3 **BLOCKED** |
| S4 dispositions (reviewer's) | S4-01, S4-02, S4-03, S4-04, S4-05, S4-06, S4-08 partially resolved; S4-07 resolved in the conditional contract; S4-09, S4-10 resolved in text |
| Material findings | 1 HIGH (S4-01 / N-5 immediate invalidation); 2 MEDIUM (S4-02 / N-6 record lifecycle); 3 HIGH live / MEDIUM disposable oracle (S4-03 / C-PUBLIC-H); 4 HIGH (S4-04 rotation and restart); 5 HIGH (S4-05 authentication completion); 6 MEDIUM (S4-06 cache policy); 7 MEDIUM (S4-08 failed-attempt admission); 8 MEDIUM (stack advisories and reference alignment). All static |
| Handling | None downgraded or closed by the author. Corrections prepared in SUS-1 r5, stack ADR r4, U03 r4; disposition matrix in the DPT-PLAN-011 S6 report. Closure requires a further non-author review of the new hashes |

### 11.3 S4 review report — integrity now verified

The original S4 review report (`DPT-PLAN-011_S4_Application_Contract_Review_r1.md`) was supplied with the delta review: 29358 bytes, SHA-256 `15c039f4cac3520ee373cd4e55c7c179e78cc75ec2912fe3277f2b22311ae5d3`, matching the Owner-supplied binding of §8.3. §8.3's "NOT VERIFIED" was accurate when recorded and stays as history; the binding is now **VERIFIED**.

### 11.4 Directions

No new Owner direction was given. The corrections apply the recorded directions (§6.3, §8.2), in particular APP-03's "Do not accept a weaker pre-publication revocation residual", which decides delta finding 1 without a further Owner choice. Counts unchanged: 6 ACCEPT-DESIGN / 1 REQUEST-REVISION / 8 UNANSWERED.

## 12. Current staged gate list (register revision 4; supersedes §9 for current use)

Directions already recorded are not asked again. §9 references map one to one onto this list; the changes are the candidate revisions, the A-4 wording, two A-2/B-2 conditions, the C-PUBLIC-H evidence list and the U06/U07 obligations.

### A. U03 exact design acceptance

| Ref | Item |
|---|---|
| A-1 | Exact acceptance of POST30-U03-CONTRACT-1 **revision 4**: the §5A activation model (server as currency authority, R7 fence), §5B primitive (validity predicate, synthetic controlled enqueue, single-step revocation), §5C publication records, §5D audit custody, §6A admission (budget at callback admission), §6B back-channel contract, §7.6 G1 inventory with the routine, type and language allowlists and the G3 residual list, and the §14 values E1 to E8 and E15 to E18 |
| A-2 | Exact acceptance of POST30-STACK-ADR-1 **revision 4** (pins retained; W1; P1; H1 under its conditional contract; the AnyIO subprocess exclusion; the CPython non-FIPS condition) |
| A-3 | Exact acceptance of the Keycloak items KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 |
| A-4 | Confirmation of N-6 (publication handle as internal transport metadata, with the revision 5 lifecycle) and review of the corrected N-5 in SUS-1 **revision 5** §20 (immediate invalidation; no grace; UI side stated as an unmet requirement, not an interpretation) |

### B. Disposable U03 implementation authorization

| Ref | Item |
|---|---|
| B-1 | Separate implementation authorization (U03 r4 §13 template), as §9 B-1. **Live PostgreSQL maintenance is not a prerequisite** |
| B-2 | Re-verification of every pin, digest and advisory at authorization time, and acceptance of the produced hash-pinned lock (E13); **plus** the static scan of the resolved closure for AnyIO subprocess use and the verification of the Python image's OpenSSL mode (stack ADR r4 §3, §4.6) |
| B-3 | H1 demonstration inside the disposable implementation (U03-T42); if BLOCKED, a separate decision to evaluate H1a |

### C. Live provisioning and PostgreSQL maintenance (each its own operational authorization)

| Ref | Item |
|---|---|
| C-PG | As §9 |
| C-REVAL | As §9, including `pg_hba` restriction of application LOGINs to the DoomParfum database |
| C-PUBLIC-H | **Blocker** (U03 r4 §7.6): resolve by a separately reviewed `PUBLIC`-hardening migration with a blast-radius assessment of existing roles, operator tooling and ETL, and evidence for effective `PUBLIC` and routine privileges, database reachability, least-grant revalidation and rollback; or by the frozen annex's own amendment procedure. A disposable result cannot satisfy the live revalidation. No global revoke is authorized |
| D-KC-C | As §9 |
| D-TLS | As §9 |
| C-PROV | As §9; the first activation follows U03 r4 §5A (LOGIN created `NOLOGIN`, initial activation through R7 and R8) |

### D. Deferred U05 / U06 / U07 obligations (not decided now)

| Unit | Items |
|---|---|
| U05 | As §9 |
| U06 | Demonstration of an actual **controlled enqueue** for the response start and body (**BLOCKED / NOT DEMONSTRATED**; the pinned Uvicorn `send()` can wait for flow control before writing); rights and selection epochs and deadlines; backpressure; the 100 ms bound in the real path; the publication-handle transport binding; cursors and read response caps |
| U07 | UP-G1 (**BLOCKED**): a mechanism that orders the UI server's private handoff under the session authority (candidates M1, M2; none selected; a timed confirmation is not a candidate); the LR-08-B spike and its decision; the APP-03 disposition for SUS-1 r5 with confirmation of N-1 to N-6 and the C5 / LO-07 / UI-server-boundary residuals; sign-in, settings and EN/TH approvals; editorial content for live Home and Notes; the live CSP `form-action` change. Revision 4's Δ_UI measurement is withdrawn |

Not in this list: DATA-01 to DATA-05, MEDIA-01, MEDIA-02, SEQ-01, and everything in DPT-GATE-012.

## 13. Additive clarifications (register revision 4; earlier text unchanged)

1. The current candidates are SUS-1 **revision 5** ([[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r5]]), stack ADR **revision 4** ([[Post_PR30_Backend_Stack_ADR_r4]]) and U03 contract **revision 4** ([[Post_PR30_U03_Application_Principal_Contract_r4]]). SUS-1 r1 to r4, stack ADR r1 to r3 and U03 r1 to r3 are superseded and none is accepted; their hashes are published in the session reports and task note, never inside the documents themselves.
2. §8.3's integrity row and §10's references to the revision 3/4 candidates are historical; §11.3 records the verification, and item 1 above names the current candidates.
3. §9 remains as recorded; for current use, §12 replaces it. Revision 4 of SUS-1 offered A-4 a "revocation barrier" interpretation; it is withdrawn in revision 5.

## 14. S6 formal instruction and conformance pass (register revision 4, appended 2026-12-01)

§11 to §13 are unchanged. This section records what the S6 formal pass added.

### 14.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DPT-PLAN-011 S6: Bounded Delta Review Closure", submitted through the agent chat on 2026-12-01. Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority. It authorizes preparation of corrections only. It grants no exact acceptance and no implementation, installation, database, GitHub or production authority |
| Exact Owner decision time | **NOT CONFIRMED** (the instruction carries no timestamp) |
| Recorded by | Claude Code session `374f7fd7-2d9a-4f19-8653-bd633b12fa89` (Claude Opus 5.5), DPT-PLAN-011 S6 formal pass. Same model family as every candidate author, so this is **author work**, not review |
| Routing discrepancy | The instruction expected HEAD `5ebfa5aea893667117a862c9a2011a672b371a14`. The observed HEAD was `ca287ce300e8b01c848ef72a228394485b4cbd05`, its direct child: the pre-instruction S6 pass of §11.1, local and never pushed or reviewed. Handling: no reset and no history rewrite. The pre-instruction candidates were completed **in place, under the same revision labels** the instruction names (SUS-1 r5, stack ADR r4, U03 r4, register r4). Their pre-instruction bytes stay in Git at `ca287ce`: SUS-1 r5 draft `335dc52ab5405252c1a01ed19fa5818274d79e6f3b3fee57fed158a78c73c751`, stack ADR r4 draft `cf7437e5084a45caad5c2d73d24741ccee9a3305afb8a343d4d6ce5be902e791`, U03 r4 draft `b42e34703533feca22aca6bb64441ba286b02f7fa5100a3fb419ae23fe96ca6d`, register r4 draft `748d209490743f0cac99511849ef7311970fee8db2308a4c6ea1187bae340697`. They are superseded before any review and are not review targets. The final hashes are published in the S6 r2 report and the task note, never inside the documents. The pre-instruction S6 report and summary stay unchanged (DEVELOPMENT_WORKFLOW §4.7 item 2); the S6 r2 records name them |
| Inputs verified (Git LF bytes) | SUS-1 r4 `5bc49ea9…d7d0`, stack ADR r3 `8b9ea19e…70d3`, U03 r3 `abd969ae…afb8`, register r3 `0e8ece05…93cc` (all at `5ebfa5a` and unchanged at HEAD); frozen POST30-ODP-1 r1 `e828e094…d27c`; 9/9 annexes match the freeze manifest at HEAD and at `main` `a926385` |

### 14.2 Review evidence and provenance (appended; historical text unchanged)

| Item | Value |
|---|---|
| S4 review r1 | 29358 bytes, SHA-256 `15c039f4cac3520ee373cd4e55c7c179e78cc75ec2912fe3277f2b22311ae5d3`: **VERIFIED** again in this pass. Bounded non-author Codex review in an existing conversation |
| S5 delta review | 25066 bytes, SHA-256 `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef`: **VERIFIED** again in this pass. Codex, GPT-6 family, session `01a22ce4-002a-70c1-887b-2ce46c793e61`. Its session history establishes new-session status and non-authorship of the reviewed candidates. Independence from every contribution outside that record is **not** established |
| S5 author and the S4 artifact | The S5 remediation session (Claude Code `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`) did **not** have the original S4 report when it worked; its "NOT VERIFIED" binding (§8.3) was accurate then and stays as history. The later verifications (§11.3 and this pass) are appended evidence and do not rewrite that report |
| G-IND | Neither review satisfies DPT-GATE-012 / U01 G-IND |
| Sanitized records | Two SANITIZED review records are in `08_Operations/Reports/DPT-PLAN-011/`, one per review. Each carries the original's hash and provenance and its own different hash. Neither claims to be the original. The originals stay as Owner-supplied historical inputs outside the repository. No new copy was made in `Downloads`, and no private vault holds them for DPT-PLAN-011: `PRIVATE_EVIDENCE_NOT_PUBLISHED` |

### 14.3 Directions recorded (formal S6 §4; direction recorded, exact acceptance not given, operational authorization NONE)

Retained: the existing Next.js V1.1; the Python/FastAPI/psycopg architecture; the self-hosted Keycloak direction; W1 (Linux-container-only backend runtime); P1 (TLS plus service bearer); T2 (operator-only backend termination); a single authoritative service process; the global authentication admission key; rolling rate limits; memory-only audit; a genuine per-subject PostgreSQL LOGIN. **Withdrawn:** every pre-publication revocation grace period. The frozen security requirements are not weakened. C-PUBLIC-H stays **BLOCKED** for live provisioning, with a separately reviewed security-hardening migration preferred later; neither that migration nor a global revoke is authorized now. H1 stays conditional on B-3, and no HTTP-client replacement is authorized. No normative amendment is authorized. Counts unchanged: 6 ACCEPT-DESIGN / 1 REQUEST-REVISION (APP-03, NOT ACCEPTED) / 8 UNANSWERED (DATA-01 to DATA-05, MEDIA-01, MEDIA-02, SEQ-01).

### 14.4 Gate-list amendments (§12 stays current; these refine it)

| Ref | Amendment |
|---|---|
| A-1 | The U03 r4 text to accept also includes §5B O-PUB, §5C record states and PH-10, §5A marker custody, §5E interleavings, §6A AD-4 accounting and AD-11, and §6B BC-7, at the final hash |
| A-2 | The AnyIO exclusion and CPython non-FIPS conditions now rest on primary advisories (stack ADR r4 §3A). The outcomes if they cannot be met are stated (§4.6, §8) |
| A-4 | N-5 and N-6 as in SUS-1 r5 at its final hash; the publication-record states are named exactly |
| Exact unresolved normative conflict (U07, not a U03 blocker) | The frozen principal plan step 8 ("Publish UI only if session/view/request generation is still current") and immediate invalidation at the authority cannot be shown to hold across the separate-UI-server process boundary by a point-in-time confirmation (SUS-1 r5 UP-03). Either a mechanism under UP-G1 demonstrates it, which may change the §2 topology (M1) and needs its own review, or the live private UI stays BLOCKED, or the frozen requirement is amended through its own procedure. No amendment is proposed |
| Exact unresolved normative conflict (live, not disposable) | C-PUBLIC-H: `PUBLIC` defaults give a raw LOGIN temporary-object and large-object write capability against the frozen least-privilege rule (U03 r4 §7.6) |

## 15. Register revision 5 — DPT-PLAN-011 S7: five Data/Media design decisions (appended 2026-12-01)

§1 to §14 are unchanged. §3 stays as the register revision 1 history; §15.5 is the current status of the 15 rows.

### 15.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DoomParfum By TK — DPT-PLAN-011 S7: Integrated Part 1 Completion", submitted through the agent chat on 2026-12-01. It states that the five dispositions below "are explicit Owner design-only decisions upon submission of this instruction" and that all operational and implementation authorizations are NONE. Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority |
| Packet | POST30-ODP-1 revision 1, SHA-256 `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` (supplied by the Owner in the instruction). Verified on Git LF bytes at branch HEAD `868e3e7` and at `origin/main` `a926385`; [Post_PR30_Packet_Freeze.json](../08_Operations/Test_Evidence/Post_PR30_Packet_Freeze.json) 10/10 entries match (packet and the nine annexes) at both refs |
| Exact Owner decision time | **NOT CONFIRMED** (the instruction carries no timestamp). The only available time is the session recording date, 2026-12-01 (Asia/Bangkok) |
| Signature | None exists; none is claimed |
| Recorded by | Claude Code session `11fe5941-700e-40ec-8c7c-e3819f8b793a` (Claude Opus 5.5), DPT-PLAN-011 S7. Recording is author work, not review |

### 15.2 Decisions — Owner's exact wording

Each block reproduces the Owner's submitted text.

#### DATA-02

> Disposition:
> ACCEPT-DESIGN DATA02-EXPLICIT-IDENTITY-EDITION
>
> Exact scope:
> Source keys, ordinals and names are not canonical IDs or sufficient edition evidence. Require independently reviewed exact identity, edition, concentration, field meaning and existing allowlisted target. NOT_DEFINED remains unmapped.
>
> No alias acceptance, new field definition, canonical merge, source acquisition or database write.

#### DATA-03

> Disposition:
> ACCEPT-DESIGN DATA03-SELECTED-USE-GATE
>
> Exact scope:
> Future projection requires reviewed selected-field provenance, genuine authorized scope and current source, field, action and audience rights.
>
> Source URL or catalogue visibility is insufficient.
>
> Private evidence remains private.
>
> No selection, source grant, data access, display operation or real-data binding is authorized.

#### DATA-05

> Disposition:
> ACCEPT-DESIGN DATA05-PRESERVE-HOLDS-VERSIONED
>
> Exact scope:
> Preserve 43 normalization proposals, 44 holds and all independent Khamrah conflicts.
>
> Every future normalization, alias equivalence, conflict resolution, hold release or eligibility change requires exact per-item versioned evidence, an approved transition task and tests.
>
> No mutation or release is authorized.

#### MEDIA-01

> Disposition:
> ACCEPT-DESIGN MEDIA01-VERIFY-PAIR-METADATA
>
> Exact scope:
> Metadata-only preparation for exactly B1-MEDIA-021 and B1-MEDIA-022, including creator and authority, exact original file version, locator, license and terms, subject and proposed method.
>
> Preserve the 23-lead inventory.
>
> No binary request, storage, canonical association, display, derivative, redistribution, contact or actual acquisition task.

#### MEDIA-02

> Disposition:
> ACCEPT-DESIGN MEDIA02-PREREQUISITES-NO-INTAKE
>
> Exact scope:
> Future intake requires a separately approved exact task/version/hash, original files, rights evidence, permitted operations and audiences, bounded request and payload limits, retention and backup policy, reviewer, tests and recovery.
>
> No acquisition or media operation is authorized.

Operational / implementation authorization for all five: **NONE**.

### 15.3 Label and semantic reconciliation (both frozen artifacts unchanged)

The instruction required a comparison of the packet options with the older option labels in the canonical-field annex ([[Post_PR30_Canonical_Field_Review_Packet]], section "Proposed human review record and exact Owner choices") before recording. Both are frozen and hashed in the packet; neither is edited.

| Row | Packet and decisions-JSON label (recorded) | Older annex label | Semantic comparison | Result |
|---|---|---|---|---|
| DATA-02 | `DATA02-EXPLICIT-IDENTITY-EDITION` | `DATA02-EVIDENCE-FIRST` | Both: a source key, name or concentration string does not verify entity or edition; missing identity evidence blocks mapping; acquisition and canonical writes need separate approval. The Owner's scope adds field meaning, an existing allowlisted target, NOT_DEFINED unmapped and no alias acceptance, new field definition or canonical merge. These additions narrow the design and match the annex's own identity section ("Do not invent those columns"; no alias equivalence accepted) | COMPATIBLE; no material conflict |
| DATA-03 | `DATA03-SELECTED-USE-GATE` | `DATA03-SELECTED-USE-GATED` | Both require a reviewed selection, exact provenance and current source/field/action/audience rights, and grant no operation. The annex wording also names a "genuine nonadmin principal"; the Owner's wording says "genuine authorized scope". The principal requirement is not removed: it stays in force through APP-04 (ACCEPT-DESIGN, §2) and annex operation M6. The annex also names cache operations; none is granted (authorizations NONE; APP-07 no-store) | COMPATIBLE; no material conflict |
| DATA-05 | `DATA05-PRESERVE-HOLDS-VERSIONED` | `DATA05-PRESERVE-REVIEW` | Both preserve 43 proposals, 44 holds and the Khamrah alternatives and approve no alias, winner or release. The annex also names taxonomy and repeated-list promotion; both fall under the Owner's "every future normalization … requires …" and "No mutation or release is authorized" | COMPATIBLE; no material conflict |
| MEDIA-01, MEDIA-02 | `MEDIA01-VERIFY-PAIR-METADATA`, `MEDIA02-PREREQUISITES-NO-INTAKE` | None: [[Post_PR30_Media_Rights_Readiness]] uses only "MEDIA-01 metadata-only verify or defer; MEDIA-02 no intake approval" and keeps the 23-lead inventory | Same semantics; no competing label | COMPATIBLE |

The recorded label is the packet's, because the packet's Owner reply form binds the packet. The annex labels are historical aliases only. **No decision is held pending for a semantic conflict.**

### 15.4 Dependency conditions (packet "Dependencies" fields; "partial approvals affect only their dependencies")

| Row | Packet dependencies | Current state | Effect |
|---|---|---|---|
| DATA-02 | DATA-01; existing allowlist and field definitions; evidence for the exact five records | DATA-01 UNANSWERED; evidence not reviewed | Design recorded. P30-U02 contract work that relies on the DATA-01 review process stays gated by DATA-01 |
| DATA-03 | DATA-01; DATA-02; APP-04; exact source/use and writer/read contracts | DATA-01 UNANSWERED; DATA-02 and APP-04 ACCEPT-DESIGN; contracts absent | Design recorded; no projection contract can be accepted before DATA-01 |
| DATA-05 | DATA-01; DATA-02; a future normalization/conflict transition contract | DATA-01 UNANSWERED; contract absent | Design recorded; every transition stays blocked |
| MEDIA-01 | Retained evidence; a named reviewer and an exact bounded verification task | Neither exists | Design recorded; the verification task needs its own approval |
| MEDIA-02 | MEDIA-01; APP-04; exact file/use/method/byte/request/deadline/retention/recovery approval | MEDIA-01 and APP-04 ACCEPT-DESIGN; approval absent | Design recorded; no intake |

### 15.5 Current status of the 15 packet rows (supersedes the §3 table for current use)

| Row | Status | Source |
|---|---|---|
| APP-01 | **ACCEPT-DESIGN** `APP01-C-PYTHON-SEPARATE` | §2 |
| APP-02 | **ACCEPT-DESIGN** `APP02-EVALUATE-FASTAPI` | §2 |
| APP-03 | **REQUEST-REVISION**, **NOT ACCEPTED**; current candidate SUS-1 revision 5 (`29fec125…f01e`) under review | §2, §13, §14 |
| APP-04 | **ACCEPT-DESIGN** `APP04-PER-SUBJECT-LOGIN-CLEAN` | §2 |
| APP-05 | **ACCEPT-DESIGN** `APP05-READONLY-CATALOGUE-DETAIL` | §2 |
| APP-06 | **ACCEPT-DESIGN** `APP06-READ-V1-BOUNDS` | §2 |
| APP-07 | **ACCEPT-DESIGN** `APP07-NOSTORE-NOOFFLINE` | §2 |
| DATA-01 | UNANSWERED; inside the U01 BatchA gate (DPT-GATE-012) | §3 |
| DATA-02 | **ACCEPT-DESIGN** `DATA02-EXPLICIT-IDENTITY-EDITION` | §15.2 |
| DATA-03 | **ACCEPT-DESIGN** `DATA03-SELECTED-USE-GATE` | §15.2 |
| DATA-04 | UNANSWERED; inside the U01 BatchA gate | §3 |
| DATA-05 | **ACCEPT-DESIGN** `DATA05-PRESERVE-HOLDS-VERSIONED` | §15.2 |
| MEDIA-01 | **ACCEPT-DESIGN** `MEDIA01-VERIFY-PAIR-METADATA` | §15.2 |
| MEDIA-02 | **ACCEPT-DESIGN** `MEDIA02-PREREQUISITES-NO-INTAKE` | §15.2 |
| SEQ-01 | UNANSWERED; inside the U01 BatchA gate | §3 |

**Counts:** 11 ACCEPT-DESIGN (APP-01, -02, -04, -05, -06, -07; DATA-02, -03, -05; MEDIA-01, -02); 1 REQUEST-REVISION (APP-03, NOT ACCEPTED); 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Total 15. Human field dispositions are unchanged: 43 DEFER, 3 UNKNOWN, 0 ACCEPT. Exact Stage-A acceptance of U03, the stack ADR and the provider items stays pending (§12, §14.4).

### 15.6 What these five decisions unlock, and what they do not

| Unlocked (text preparation only) | Not unlocked |
|---|---|
| Drafting the DATA-02/03/05 parts of a P30-U02 contract checklist and the P30-U04/U10 dependency notes, all still gated by DATA-01 | Any human field acceptance, alias acceptance, field definition, canonical merge, selection, normalization, conflict resolution, hold release, eligibility change or database write |
| Drafting a metadata-only verification task proposal for exactly B1-MEDIA-021 and B1-MEDIA-022 (P30-U08 preparation) | Any binary request, download, storage, canonical association, display, derivative, redistribution, contact, acquisition task or media operation |
| Listing MEDIA-02 intake prerequisites for a later separately approved task | Any intake, source grant, data access, display operation or real-data binding |

### 15.7 Smallest remaining Data/Media contract checklist (built only from the frozen annexes)

| Unit (DAG prerequisites) | Still needed before its contract can be accepted | Annex source |
|---|---|---|
| P30-U01 (none) | Owner answers to DATA-01 and DATA-04 (U01 BatchA, protected; not collected here); a named human reviewer; the append-only review record of the annex section "Proposed human review record" | Canonical-field annex; packet DATA-01, DATA-04 |
| P30-U02 (U01) | DATA-01; reviewed house/product/edition/material evidence for the five records; a `house_id` → `brand_id` crosswalk; per-field meaning and existing allowlisted target; the NOT_DEFINED list; the DATA-02 negative tests; the DATA-03 selected-use proof; the DATA-05 per-item versioned record format | Annex "Identity, semantics and completeness dependencies"; packet test lines |
| P30-U04 (U01, U02, U03) | Accepted U01, U02 and U03 contracts; operation rows M1 to M5 with their authority, provenance and rollback; a separate exact Owner task | Annex "Future transition design" M1–M5 |
| P30-U08 (U02, U03, U04) | A named reviewer and a bounded metadata-only verification task for B1-MEDIA-021/022 (creator and authority, exact original file version, locator, license and terms, subject, proposed method); the MEDIA-01 evidence-completeness tests; a later separate intake task carrying every MEDIA-02 prerequisite | Media annex; packet MEDIA-01, MEDIA-02 |
| P30-U09, P30-U10, P30-U11 | Deferred until their upstream units are accepted | Gate map, dependency model |

### 15.8 S6 delta review and Part 1 audit — intake status (NOT RECEIVED)

The S7 instruction cites a review file "DPT-PLAN-011_S6_Delta_Review_and_Part1_Audit.md" in the Owner's download folder: full raw file 30845 bytes, SHA-256 `2d8df15f8707cd88d2d26f7a285bf23db201a750f8d0c9eb42af7a48d8e42998`; Part A normalized 9449 bytes, SHA-256 `d08ebf0e9d9c31cf63667dded93ba6f69ddc1010cca29865774195aaa290e2dc`. The Owner describes the reviewer as Codex session `01a22ce4-002a-70c1-887b-2ce46c793e61`, a continuation of S5, not a fresh clean-session independent closure review.

On 2026-12-01 the file was **not present** at the given path, and a search of the Owner's user profile found no file of 30845 bytes or with that name. Integrity is **NOT VERIFIED** and its content was not read. Under the instruction ("If the supplied audit differs, stop affected work and report the mismatch"), the Batch 1 corrections were **not made**: SUS-1 r5, U03 r4 and stack ADR r4 are unchanged, and no successor revision exists. The four correction groups are recorded only as the instruction names them, unverified and open:

| Group | Severity (as stated by the Owner) | Targets (as stated) |
|---|---|---|
| Publication state and oracle consistency | MEDIUM | U03 §5B, O-PUB, I-PUB, §5C PH-7/8/10; affected SUS tests |
| Rotation freshness and final fencing | HIGH | U03 §5A, E18, §7.4; authentication and admission predicates |
| Authentication terminal-state ownership | HIGH | SUS AT-05/08/16/17; U03 I-AUTH A-1/A-2 |
| Provider key identity and cache deadline | MEDIUM | SUS PV-24/27; U03 BC-5/7 |

The instruction also lists items not to reopen (the disposable privilege oracle, failed-attempt admission accounting, memory-only audit, function-inventory precision, the H1 conditional contract and the existing advisory conditions). They are not reopened here; their closure level is whatever the unverified audit records and is not asserted by this register. Stage-A items A-1 and A-4 (§12, §14.4) cannot be decided on the current candidates until these groups are corrected and reviewed.

## 16. Register revision 6 — DPT-PLAN-011 S7 Batch 1: verified S6 review and successor candidates (appended 2026-12-01)

§1 to §15 are unchanged. §15.8's statement that the S6 audit was not received is accurate for the first S7 execution and stays as history; this section adds later evidence.

### 16.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DPT-PLAN-011 — Resume S7 Batch 1 Only", submitted through the agent chat on 2026-12-01, with the S6 review re-supplied. A provisional workflow instruction, not authenticated authority. It authorizes the Batch 1 corrections and one local documentation checkpoint only |
| Exact Owner decision time | **NOT CONFIRMED**; no Owner decision is recorded in this section |
| Recorded by | Claude Code session `11fe5941-700e-40ec-8c7c-e3819f8b793a` (Claude Opus 5.5), S7 Batch 1. Author work, not review |
| Start state | Branch HEAD `fcd92153e8dcbcabb92d57f16d18a94de5d9f470`; base `main` `a926385`; frontend follow-up `25b4bdd` and security `a19257a` unchanged |

### 16.2 S6 review integrity (new evidence)

| Binding | Expected | Observed (2026-12-01, S7 Batch 1) |
|---|---|---|
| Whole raw file | 30845 B, `2d8df15f8707cd88d2d26f7a285bf23db201a750f8d0c9eb42af7a48d8e42998` | **MATCH** at the exact expected input location (no wider search) |
| Part A normalized | 9449 B, `d08ebf0e9d9c31cf63667dded93ba6f69ddc1010cca29865774195aaa290e2dc` | **MATCH** (normalization as stated in the review) |

Provenance: Codex, GPT-6 family, session `01a22ce4-002a-70c1-887b-2ce46c793e61`, the same chat that performed S5. A continuing non-author technical review, **not** a clean-session closure review and **not** G-IND. Verdicts: SUS-1 r5 BLOCKED; stack ADR r4 CONDITIONAL; U03 r4 BLOCKED. The original is not published: [[2026-12-01_DPT-PLAN-011_S6_Delta_Review_SANITIZED]] is a separately hashed SANITIZED record (`PRIVATE_EVIDENCE_NOT_PUBLISHED`).

### 16.3 Successor candidates (PROPOSED, not accepted)

| Candidate | File | Corrected groups | Hash |
|---|---|---|---|
| POST30-U03-CONTRACT-1 revision 5 | [[Post_PR30_U03_Application_Principal_Contract_r5]] | G1 publication state and oracle; G2 rotation freshness and fencing; G3 (U03 side); G4 (U03 side) | Published in the S7 r2 report and the task note, never inside the documents |
| POST30-APP03-SUS-1 revision 6 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r6]] | G3 authentication terminal-state ownership; G4 provider key identity and cache deadline; G1 (SUS side) | As above |
| POST30-STACK-ADR-1 revision 4 | [[Post_PR30_Backend_Stack_ADR_r4]] | None: no Batch 1 correction changes its normative text or bindings. Retained | `4ba92094…e380` |

U03 revision 4 and SUS-1 revision 5 are unchanged in their own files. No frozen amendment is made. C-PUBLIC-H stays **BLOCKED** for live provisioning; U06 real enqueue and U07 UP-G1 stay **BLOCKED / NOT DEMONSTRATED**; T2 stays operator-only; no revocation grace period, general termination privilege or persistent application-session database is introduced.

### 16.4 Current Stage A list (refines §12 and §14.4; earlier text unchanged)

| Ref | Item |
|---|---|
| A-1 | Exact acceptance of POST30-U03-CONTRACT-1 **revision 5** at its S7 r2 hash: everything listed in §12 A-1 and §14.4 A-1, plus §5A currency fence items 1 to 5, R7 and R8 (r5), §5B T-1 to T-6, §5C PH-10 to PH-12, §5E P-9 to P-12, R-i to R-n, A-11 to A-16, §6B BC-7 (r5), and §14 E16 and E18 (r5) |
| A-2 | Unchanged: exact acceptance of POST30-STACK-ADR-1 revision 4 (`4ba92094…e380`) with its conditions |
| A-3 | Unchanged: Keycloak KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 |
| A-4 | Confirmation of N-6 and review of N-5 in POST30-APP03-SUS-1 **revision 6** at its S7 r2 hash (N-5 and N-6 unchanged from revision 5), together with AT-20 and PV-27 (r6) |

All four wait for a fresh non-author review of the corrected hashes (handoff in the S7 r2 report). §12 B, C and D are unchanged, with one addition to C-PROV: the operator ledger and restore quarantine of U03 r5 §5A are its preconditions. Counts unchanged: 11 ACCEPT-DESIGN, 1 REQUEST-REVISION (APP-03, NOT ACCEPTED), 3 UNANSWERED (DATA-01, DATA-04, SEQ-01 in U01 BatchA).

## 17. Register revision 7 — DPT-PLAN-011 S8: Part 1 final review intake and Stage A decisions A-2 and A-3 (appended 2026-12-03)

§1 to §16 are unchanged.

### 17.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DoomParfum By TK — DPT-PLAN-011 S8: Bounded Part 1 Closure", submitted through the agent chat on 2026-12-03 (Asia/Bangkok, session date). Its §7 states: "The Owner's submission of this instruction records the following exact design-only decisions." Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority |
| Exact Owner decision time | **NOT CONFIRMED** (the instruction carries no decision timestamp) |
| Signature or authenticated authorization artifact | None exists; none is claimed |
| Recorded by | Claude Code session `1735d64a-7d7f-4637-a596-f79f0a1387dd` (Claude Opus 5.5), S8. Author work, not review |
| Start state | Branch HEAD `b6b64452ad1b677140c2cf69ab89097a35940db4`, clean; base and `origin/main` `a926385`; frontend follow-up `25b4bdd` and security `a19257a` unchanged |

### 17.2 Part 1 final review — intake status

| Item | Value |
|---|---|
| Expected file | The Owner-supplied report at its stated input location (path not published) |
| Expected binding | Canonical report body, UTF-8, LF, one terminal LF, excluding the integrity footer: 14585 bytes, SHA-256 `7ecbbf005a88bc7fdc8c70c9fdb65b1a5870c085a839596f121efcaa7578aa26` |
| Observed (2026-12-03) | **NOT FOUND** at the expected location; no attachment in the instruction. Per the instruction, no wider search of the user profile was made |
| Integrity | **ORIGINAL_FINAL_REVIEW_NOT_VERIFIED**. Nothing in this register claims the report was independently verified |
| Provenance as reported by the Owner | A fresh Codex session, GPT-6 family, non-author of the candidates, no participation in S4 to S6. No session identifier was supplied; none is recorded or invented |
| Classification | A non-author application-contract review of DPT-PLAN-011 Part 1. **Not** DPT-GATE-012 / U01 G-IND |
| Findings used (from the instruction text, not from the report) | G1 publication terminal-state consistency (MEDIUM); G2 bootstrap verification and repeated final fencing (HIGH); G3 exhaustive authentication transitions (MEDIUM); G4 resolved in design; stale current-status entries in Backlog and the general Roadmap |
| Evidence custody | The original stays with the Owner. No raw or sanitized copy is published; no repository review summary is created from an unverified file |

### 17.3 Owner decisions A-2 and A-3 — Owner's exact wording

Reproduced from the instruction's §7. Operational authorization: NONE. Implementation authorization: NONE.

#### A-2 — ACCEPT-DESIGN

> Accept POST30-STACK-ADR-1 revision 4.
>
> Exact SHA-256:
> 4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380
>
> Accept its recorded candidate stack and:
>
> - W1 Linux-container-only backend runtime.
> - P1 TLS plus service bearer.
> - Conditional H1.
> - Exclusion of affected AnyIO subprocess usage.
> - Verified non-FIPS condition for the CPython candidate.
>
> Preserve all B-2 dependency, digest, lock, advisory and usage verification conditions.
>
> Preserve B-3 H1 demonstration.
>
> This acceptance does not claim runtime compatibility or vulnerability-free deployment.

#### A-3 — ACCEPT-DESIGN

> Accept KC-D1, KC-D3 and KC-D4 as specified in ADR r4 §7.7.
>
> KC-D1:
> Keycloak 26.8.2 at the exact recorded candidate digest, subject to re-verification. Routine patching within 14 days after backup, with immediate appropriate patching, feature disablement or shutdown for applicable high or critical advisories.
>
> KC-D3:
> Confidential client, client_secret_basic, standard authorization-code flow, required PKCE S256, one exact redirect URI and the secure-redirect-URI executor. Refresh tokens and provider logout remain off for the pilot.
>
> KC-D4:
> RS256 only.
>
> No Keycloak installation, account creation, credential generation or provisioning.

### 17.4 Binding and semantic check (performed before recording; both decisions MATCH)

| Item | Owner's statement | [[Post_PR30_Backend_Stack_ADR_r4]] | Result |
|---|---|---|---|
| ADR binding | `4ba92094…e380` | Git LF bytes at `b6b6445`: `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380`, 59340 B; unchanged in this session | MATCH |
| Candidate stack | "its recorded candidate stack" | The whole §2 recommended candidate set, including CPython 3.14.10, FastAPI 0.165.0, Starlette 1.10.0, Pydantic 2.14.4, Uvicorn 0.54.0, psycopg 3.3.9 pure-Python with Debian `libpq5` 17.12, Authlib 1.9.10 with joserfc and cryptography, anyio 4.16.0, `opentelemetry-api` 1.45.2 and the digest-pinned base image | MATCH (D-STACK) |
| W1 | Linux-container-only backend runtime | §1 ST-D3W; §4.5 | MATCH (D-WIN) |
| P1 | TLS plus service bearer | §1 ST-D4; §4.7 | MATCH (D-S2S) |
| H1 | Conditional H1 | §1 ST-D8; §4.6 (H1a only if H1 is BLOCKED) | MATCH (D-HTTP) |
| AnyIO | Exclusion of affected subprocess usage | §8 "AnyIO subprocess exclusion"; §4.6 | MATCH |
| CPython | Verified non-FIPS condition | §8 "CPython FIPS mode" (B-2 verifies OpenSSL is not in FIPS mode) | MATCH |
| B-2, B-3 | Preserved | §8 rows "Re-verification at implementation" (B-2) and ST-D8 (B-3) | MATCH |
| KC-D1 | 26.8.2 at the recorded digest, re-verified; 14 days after backup; immediate action for applicable high or critical advisories | §7.1 digest `sha256:7e66a96e…a38b3`; §7.7 KC-D1 including the critical-advisory clause ("a critical (or otherwise applicable high-severity) advisory … is acted on immediately, by patching or by disabling the affected feature or taking the identity service offline") | MATCH |
| KC-D3 | Confidential, `client_secret_basic`, standard code flow, PKCE S256, one exact redirect URI with the secure-redirect-URI executor, refresh tokens and provider logout off | §7.7 KC-D3, first (recommended) option | MATCH |
| KC-D4 | RS256 only | §7.7 KC-D4, first option | MATCH |

No discrepancy was found, so neither decision was stopped. ADR revision 4 is **retained unchanged**: its own references to SUS-1 revision 5 and U03 revision 4 are its historical bindings, and no new ADR revision is made for them.

### 17.5 What A-2 and A-3 decide, and what they do not

- **Decided (design only):** POST30-STACK-ADR-1 revision 4 is the accepted design stack for U03 and the provider candidate, with W1, P1, conditional H1, the AnyIO subprocess exclusion and the CPython non-FIPS condition. KC-D1, KC-D3 and KC-D4 are accepted as the Keycloak release, patch, client-profile and signing-algorithm design.
- **Not decided or authorized:** runtime compatibility or vulnerability-free deployment (not claimed); any installation, lock file, image build or container; any Keycloak instance, realm, client, account, credential or key; KC-D2 and KC-D5 to KC-D7 (stage C); B-1 (disposable U03 implementation); the B-2 re-verification itself; the B-3 H1 demonstration; every stage C operational item.

### 17.6 Decisions not accepted in this revision

| Item | State |
|---|---|
| A-1 (POST30-U03-CONTRACT-1) | Pending the review of the corrected contract, now **revision 6** |
| A-4 (N-5 and N-6 of POST30-APP03-SUS-1, with AT-20 and PV-27) | Pending the review of the corrected contract, now **revision 7** |
| APP-03 | **REQUEST-REVISION / NOT ACCEPTED** |
| DATA-01, DATA-04, SEQ-01 | **UNANSWERED**, inside U01 BatchA |

Packet-row counts are unchanged: **11 ACCEPT-DESIGN** (APP-01, APP-02, APP-04 to APP-07, DATA-02, DATA-03, DATA-05, MEDIA-01, MEDIA-02), **1 REQUEST-REVISION** (APP-03), **3 UNANSWERED** (DATA-01, DATA-04, SEQ-01). A-2 and A-3 are Stage A contract-level decisions (§9, §12, §16.4); they are **not** additional packet rows.

### 17.7 Successor candidates (PROPOSED, not accepted)

| Candidate | File | Corrected findings | Hash |
|---|---|---|---|
| POST30-U03-CONTRACT-1 revision 6 | [[Post_PR30_U03_Application_Principal_Contract_r6]] | G1 (U03 side), G2, G3 (U03 side) | Published in the S8 report and the task note, never inside the documents |
| POST30-APP03-SUS-1 revision 7 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r7]] | G1 (SUS side: §11 rules 2 and 4), G3 (AT-06, AT-11 (e), AT-16, AT-20 T2a) | As above |
| POST30-STACK-ADR-1 revision 4 | [[Post_PR30_Backend_Stack_ADR_r4]] | None; retained; A-2 ACCEPT-DESIGN | `4ba92094…e380` |

U03 revision 5 and SUS-1 revision 6 are unchanged in their own files. G4 is not reopened. No frozen amendment is made.

### 17.8 Current Stage A list (refines §16.4; earlier text unchanged)

| Ref | Item | State |
|---|---|---|
| A-1 | Exact acceptance of POST30-U03-CONTRACT-1 **revision 6** at its S8 hash: everything in §16.4 A-1, plus §5A currency fence item 5 (a) to (c), the R7 window anchor, R8 (r6), §5B T-1 (r6), §5C PH-10 (r6), §7.4 bootstrap and ordinary checks, and §5E P-13, P-14, R-o to R-q, A-17, A-18 | Pending the corrected-contract review |
| A-2 | Exact acceptance of POST30-STACK-ADR-1 revision 4 | **ACCEPT-DESIGN** (§17.3) |
| A-3 | Keycloak KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 | **ACCEPT-DESIGN** (§17.3) |
| A-4 | Confirmation of N-6 and review of N-5 in POST30-APP03-SUS-1 **revision 7** at its S8 hash (N-5 and N-6 unchanged), together with AT-20 (including T2a), AT-06 (r7) and PV-27 | Pending the corrected-contract review; then the APP-03 disposition |

§12 B, C and D are unchanged, including §16.4's C-PROV addition. Protected gates: C-PUBLIC-H **BLOCKED** for live provisioning; U06 actual enqueue **BLOCKED / NOT DEMONSTRATED**; U07 UP-G1 **BLOCKED**; LR-08-B pending; T2 operator-only. A-1 and A-4 wait for the narrow delta review prepared in the S8 report (not commissioned).

## 18. Register revision 8 — DPT-PLAN-011 S9: S8 focused review intake, corrected candidates and proposed remaining decision texts (appended 2026-12-04)

§1 to §17 are unchanged. §17.2's **ORIGINAL_FINAL_REVIEW_NOT_VERIFIED** stays as the S8 author's historical intake record; §18.2 adds the later verification as new evidence.

### 18.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DoomParfum By TK — S9 Consolidated Part 1 Closure and Delivery Preparation", submitted through the agent chat on 2026-12-04 (Asia/Bangkok, session date). Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority |
| Owner decisions in this revision | **None.** A-2 and A-3 stay exactly as §17.3 records them and are not repeated |
| Recorded by | Claude Code session `1735d64a-7d7f-4637-a596-f79f0a1387dd` (Claude Opus 5.5), S9, continuing the S8 session. Author work, not review |
| Start state | Branch HEAD `aecc07a9c21d28eeefca00564a3cceac31c01947`, clean, parent `b6b64452ad1b677140c2cf69ab89097a35940db4`; base and `origin/main` `a926385dee376cb3172ce756cbe16e77dfc589ad`; frontend follow-up `25b4bdd` and security `a19257a` unchanged; the remote holds neither delivery branch; the only open PR is #8 (Draft, unrelated) |

### 18.2 Review evidence intake

| Report | Expected binding (canonical body, UTF-8, LF, one terminal LF, excluding the integrity footer) | Observed by the S9 author (2026-12-04) | Integrity |
|---|---|---|---|
| S8 focused review of `aecc07a` | 10361 bytes, SHA-256 `5da9117caaccea531985b0631cbdfd01f417e0193f09d48dd61232fb709cd3bb` | The supplied attachment and the copy at the Owner's stated input location (path not published) are byte-identical and match | **VERIFIED** |
| Part 1 final review (the report §17.2 could not find) | 14585 bytes, SHA-256 `7ecbbf005a88bc7fdc8c70c9fdb65b1a5870c085a839596f121efcaa7578aa26` | Now present at the Owner's stated input location and matching | **VERIFIED later**: by the S8 reviewer and again by the S9 author |

| Item | Value |
|---|---|
| Reviewer of the S8 focused review | An isolated Codex reviewer identified as `/root/s8_fresh_reviewer`, commissioned with no inherited conversation; author of none of the candidates; no part in S4 to S8; reported as satisfying the S8 §9 clean-session requirements. Its exact serving model and separate session UUID were unavailable; none is recorded or invented |
| Coordination | The continuing parent chat session coordinated and summarized the findings; it had also performed the preceding Part 1 review. This qualification is kept; no stronger provenance is claimed |
| Classification | A focused non-author review of application contracts. **Not** DPT-GATE-012 / U01 G-IND |
| Custody | Both originals stay outside the repository, with the Owner. This session did not verify any private-vault retention (**PRIVATE_RETENTION_NOT_VERIFIED**). Only this sanitized summary, with hashes, is in the repository; no local path, reviewer chat text or raw report is copied |
| Sanitized findings | G1 MEDIUM, partially resolved (U03 §5B T-4 against the cancellation row and O-PUB P3). G2 partially resolved (R7, E18 and U03-T45 kept R1 (a) timing; two equality boundaries; the restart row omitted the repeated R7). G3 MEDIUM, partially resolved (missing or unmatched callback evidence and overlapping admission rows; start session and cookie effects and refused starts; provider denial before T3). G4 preserved. Current-status contradictions MEDIUM (U03 preamble, §4 PR-2, PR-4; SUS AT-G1). Validator totals 58, 60 and 62 (§18.6) |
| Verdicts in the review | U03 r6 / A-1 **BLOCKED**; SUS-1 r7 / A-4 **BLOCKED**; stack ADR r4 **ACCEPT-DESIGN as recorded**; Scope A **BLOCKED** pending corrections, evidence reconciliation, successor review, A-1, A-4 and APP-03; Scope B **CONDITIONAL** (docs-only readiness at the unchanged head, subject to fresh publication authority and an authorized publishing identity) |

### 18.3 Corrected candidates (PROPOSED, not accepted)

| Candidate | File | Corrected findings | Git LF bytes, SHA-256 |
|---|---|---|---|
| POST30-U03-CONTRACT-1 revision 7 | [[Post_PR30_U03_Application_Principal_Contract_r7]] | G1 (T-4, O-PUB, PH-10, P-13, P-15), G2 (W-R7 and its references, R-r), G3 U03 side (A-18 to A-20), current decision status (§4 PR-2, PR-4) | 186912 bytes, `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` |
| POST30-APP03-SUS-1 revision 8 | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]] | G3 (AT-05, AT-06, AT-08, AT-11, AT-14, AT-20 rules (f), (g), rows T0, T14 and amended rows), G1 oracle alignment (APP03-T56), current decision status (AT-G1) | 189043 bytes, `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| POST30-STACK-ADR-1 revision 4 | [[Post_PR30_Backend_Stack_ADR_r4]] | None; retained unchanged; A-2 ACCEPT-DESIGN | 59340 bytes, `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` |

U03 revisions 1 to 6 and SUS-1 revisions 1 to 7 are unchanged in their own files. G4 is not reopened. No frozen amendment is made or needed. Every rule and test in the candidates is **SPECIFIED / NOT RUN**.

### 18.4 Decision status (no change in this revision)

| Item | State |
|---|---|
| A-1 (POST30-U03-CONTRACT-1) | Pending a focused independent review of **revision 7** at the §18.3 hash, then the Owner's exact disposition |
| A-2 (POST30-STACK-ADR-1 revision 4) | **ACCEPT-DESIGN** (§17.3); implementation conditions B-1, B-2 (including the non-FIPS check) and B-3 remain |
| A-3 (KC-D1, KC-D3, KC-D4) | **ACCEPT-DESIGN** (§17.3); digest re-verification and D-KC-C remain |
| A-4 (N-5 and N-6 of POST30-APP03-SUS-1, with AT-20, AT-06 and PV-27) | Pending a focused independent review of **revision 8** at the §18.3 hash, then the Owner's exact disposition |
| APP-03 | **REQUEST-REVISION / NOT ACCEPTED**; a separate disposition after A-4 |
| DATA-01, DATA-04, SEQ-01 | **UNANSWERED**, inside U01 BatchA |

Packet-row counts are unchanged: **11 ACCEPT-DESIGN** (APP-01, APP-02, APP-04 to APP-07, DATA-02, DATA-03, DATA-05, MEDIA-01, MEDIA-02), **1 REQUEST-REVISION** (APP-03), **3 UNANSWERED** (DATA-01, DATA-04, SEQ-01). A-1 to A-4 are Stage A contract-level items, not packet rows.

### 18.5 Proposed Owner decision texts — NOT answers

These are proposed texts for the Owner to use, change or reject. None is an Owner decision, and none should be submitted before the focused review of §18.3's hashes has reported.

**A-1 (proposed):**

> Decision A-1. Contract: POST30-U03-CONTRACT-1 revision 7, SHA-256 af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Basis: the focused independent review of this exact hash, report SHA-256 <value>, reviewer <identity and independence statement>. Scope if accepted: the whole contract as design, including the §14 exact values, §5A (currency fence items 1 to 5, W-R7, R1 to R8), §5B T-1 to T-6 and O-PUB, §5C PH-1 to PH-12, §5E I-PUB, I-ROT, I-AUTH and I-ADM, §6A and §6B. Not authorized by this decision: implementation (B-1), any migration, provisioning (PR-6), live revalidation (PR-7), the PostgreSQL upgrade (PR-8), any C-PROV operator procedure, or live provisioning while C-PUBLIC-H is BLOCKED. Operational / implementation authorization: NONE. Date/time and Owner reference: <Owner supplied>.

**A-4 (proposed):**

> Decision A-4. Contract: POST30-APP03-SUS-1 revision 8, SHA-256 e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62. N-6 (publication handle as internal service-to-UI metadata, not an envelope field): <CONFIRM / REQUEST-REVISION>. N-5 (immediate invalidation reading): <ACCEPT / REQUEST-REVISION>. Together with AT-20 (rules (a) to (g), rows T0 to T14 including T2a), AT-06 and PV-27: <ACCEPT-DESIGN / REQUEST-REVISION>. Basis: the focused independent review of this exact hash, report SHA-256 <value>. This decision does not decide APP-03. Operational / implementation authorization: NONE. Date/time and Owner reference: <Owner supplied>.

**APP-03 (proposed, separate, after A-4):**

> Packet: POST30-ODP-1, revision 1, SHA-256 e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c. Decision ID: APP-03. Disposition and exact option: <ACCEPT-DESIGN SEPARATE-UI-SERVER with contract POST30-APP03-SUS-1 revision 8 at SHA-256 e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62 / REQUEST-REVISION / DEFER>. Residuals (SUS-1 §16 item 2): the UI server's confidentiality-boundary residual, C5 and LO-07: <accepted / not accepted>. Exact design scope / modifications: <Owner supplied>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

**Residual implementation gates that none of these texts removes:** U06 actual controlled enqueue **BLOCKED / NOT DEMONSTRATED**; U07 UP-G1 **BLOCKED**; LR-08-B pending; B-1 (disposable U03 implementation authority), B-2 (dependency, digest, lock, advisory, usage and non-FIPS re-verification), B-3 (H1 demonstration); C-PUBLIC-H **BLOCKED** for live provisioning; C-REVAL, D-KC-C, D-TLS and C-PROV; PostgreSQL maintenance (≥ 16.16, PR-8); the N-6 transport binding in U06; T2 operator-only.

**Recommended order:** focused review of both hashes → A-1 and A-4 → APP-03 → separately, any B-stage authority.

### 18.6 Validator erratum for S8 (appended; the S8 report is unchanged)

The S8 report §12 said the documentation validator reported 60 diagnostics, 58 pre-existing plus 2 historical Roadmap `.json` links newly in scope, and that S8 added 0. That is wrong for the committed S8 checkpoint `aecc07a`: the validator reports **62** there (reproduced by the S8 reviewer and by the S9 author). The 2 further diagnostics come from the two `.json` wiki-link examples that the S8 report quoted inside inline code, which the validator scans. So S8 **introduced 2 diagnostics**; its claims that every wiki link resolved and that it added 0 diagnostics are corrected here. Exact-checkpoint totals for S9 are in the S9 report.

### 18.7 Current Stage A list (refines §17.8; earlier text unchanged)

| Ref | Item | State |
|---|---|---|
| A-1 | Exact acceptance of POST30-U03-CONTRACT-1 **revision 7** at `af867de6…b076`: everything in §17.8 A-1, plus W-R7, §5B T-4 (r7), PH-10 as the controlling record definition, and §5E P-15, R-r, A-18 to A-20 | Pending the focused review of revision 7 |
| A-2 | Exact acceptance of POST30-STACK-ADR-1 revision 4 | **ACCEPT-DESIGN** (§17.3) |
| A-3 | Keycloak KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 | **ACCEPT-DESIGN** (§17.3) |
| A-4 | Confirmation of N-6 and review of N-5 in POST30-APP03-SUS-1 **revision 8** at `e6f613a1…8b62`, with AT-20 (rules (a) to (g), T0 to T14 including T2a), AT-06 and PV-27 | Pending the focused review of revision 8; then the APP-03 disposition |

§12 B, C and D are unchanged. Protected gates: C-PUBLIC-H **BLOCKED** for live provisioning; U06 actual enqueue **BLOCKED / NOT DEMONSTRATED**; U07 UP-G1 **BLOCKED**; LR-08-B pending; T2 operator-only; G-IND **NOT SATISFIED**; Q-F **PENDING**; U01 BatchA unauthorized; U01 acceptance 0/169.

## 19. Register revision 9 — DPT-PLAN-011 S10: S9 focused review intake, Owner decisions A-1, A-4 and APP-03 (appended 2026-12-04)

§1 to §18 are unchanged. The proposed texts of §18.5 stay as history; §19.4 records how the review's findings F-1 to F-3 were resolved in the decision wording actually recorded here. No contract is revised: U03 revision 7 and SUS-1 revision 8 are recorded byte-for-byte as reviewed.

### 19.1 Binding and provenance

| Item | Value |
|---|---|
| Channel | Owner instruction "DoomParfum By TK — Part 1 Final Owner Decision and Documentation Closeout", submitted through the agent chat on 2026-12-04 (Asia/Bangkok, session date; the exact time was not supplied and none is recorded). Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority; no signature or authenticated authorization artifact is claimed |
| Recorded by | Claude Code session `441c2107-3a7a-4117-a162-8ee7509942cc` (`claude-opus-5-5`), DPT-PLAN-011 S10. This session wrote the S9 focused review (§19.2). Here it only records that review and the Owner's decisions: it changes no contract, closes no gate on its own authority and certifies no acceptance. As author of this register revision it is ineligible to review it |
| Start state | Branch `plan/post30-app-decision-preparation` at `1988e17b5f3a0509e66c9970620b19cabd8033d6`, clean; `origin/main` and the remote `main` both `a926385dee376cb3172ce756cbe16e77dfc589ad` (ancestor); Scope B `25b4bdd` and Scope C `a19257a` unchanged; neither delivery branch on the remote; the only open PR is #8 (Draft, unrelated) |
| Bindings (Git LF bytes) | U03 revision 7 `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` (186912 B); SUS-1 revision 8 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` (189043 B); register revision 8 `52b161e9006c8bcd9c936a792bfb3e733f34be5f6c84b2f9fc3efedf54ce3dbc` (86457 B); stack ADR revision 4 `4ba92094e52273f4fef4260232a4931f81cc230917b2395c50c54ec2f87ee380` (59340 B); POST30-ODP-1 revision 1 `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` and its nine annexes 10/10: all **MATCH** |

### 19.2 S9 focused review — intake (sanitized summary)

| Item | Value |
|---|---|
| Original | "DPT-PLAN-011 — S9 focused review of `1988e17` (read-only)", 18619 bytes, SHA-256 `d939102bb4f0c37f116ce92ddc030087a7f34dbec76dc5363c70be7b93f1cc67`. **VERIFIED** 2026-12-04 at the input location the Owner's instruction named (not published) |
| Retention | The original stays outside every repository. **PRIVATE_RETENTION_NOT_VERIFIED:** this session knows no Owner-approved private-vault location, did not search for one and made no copy; the original's present location is session-local and not durable. Custody and backup: **PENDING** (Owner action). `PRIVATE_EVIDENCE_NOT_PUBLISHED` |
| Reviewer provenance | Model `claude-opus-5-5`; Claude Code session `441c2107-3a7a-4117-a162-8ee7509942cc`, started by `/clear` in the client where the prompt had first been submitted to the S9 author session; **not** a resumed author session; **not** an author of any reviewed candidate; the project's Claude Code auto-memory was inherited and the authors' memory notes were consulted; same model family as the authors. Classification: **NON-AUTHOR / NON-ISOLATED REVIEW**; **not** G-IND; not fully isolated and not fully independent |
| Sanitized record | [[2026-12-04_DPT-PLAN-011_S9_Focused_Review_SANITIZED]] (its own hash is in the S10 report and the task note; it is not the original and does not have the original's hash) |
| Results (as stated) | Q1 / G1 **RESOLVED**; Q2 / G2 **RESOLVED**; Q3 / G3 transition coverage **RESOLVED**; Q4 / G3 provider denial **RESOLVED**; Q5 / refused starts **compatible with the existing frozen requirements** (existing reading; no policy decision needed); Q6 / A-2 and A-3 **CORRECT**; Q7 / regression **NONE REPORTED**; Q8 / validator **62 diagnostics, set-identical to `aecc07a`** |
| Content verdicts | U03 revision 7: **READY FOR DESIGN ACCEPTANCE** on content. SUS-1 revision 8: **READY FOR DESIGN ACCEPTANCE** on content. Stack ADR revision 4: ACCEPT-DESIGN as recorded. These content verdicts are separate from the provenance limitation above |
| Findings | No material contract contradiction. Three LOW findings, all in the proposed texts of §18.5: F-1 (APP-03 text omitted N-1 to N-4), F-2 (A-1 not linked to A-4), F-3 (A-4 scope and basis under-specified). Editorial notes N-a to N-d: not material |
| Implementation-time verification (carried, not executed) | IV-1: the PostgreSQL premise of U03 §5A W-R7 (post-authentication startup visibility; a reload of `authentication_timeout` during an in-flight authentication) → U03-T45 in the disposable database under B-1 on PostgreSQL ≥ 16.16, and the C-PROV operator procedure before any live use. IV-2: Keycloak behaviour of each AT-14 callback shape → APP03-T78 case 3 and U03-T40 against the synthetic issuer, then SUS-1 AT-G1 runtime verification against a real instance after D-KC-C |
| Not executed by the reviewer | Any runtime, database or security acceptance test |

### 19.3 Reviewer eligibility determination (controlling language)

| Source | Exact language | Scope |
|---|---|---|
| S9 report §8 (the handoff that governs this review) | "**Reviewer eligibility:** a non-author. Ineligible as reviewer of its own work: every Claude Code authoring session of the candidates (`aeca52c3`, `86cba1eb`, `829b0cf5`, `11fe5941`, and this session `1735d64a`). The S8 focused reviewer, which authored nothing, is eligible if the Owner accepts reviewer continuity; a fresh isolated reviewer is the stronger choice. The parent chat that coordinated S8 should not be the sole reviewer. State the exact provenance actually available; do not claim G-IND." | The S9 hashes |
| S8 report §9 | "Reviewer: a clean session that authored none of SUS-1 r1–r7, STACK-ADR-1 r1–r4, U03 r1–r6, register r1–r7, and did not perform S4, S5, S6, S7, S7 r2 or S8 (…); preferably a different model family." | The S8 hashes; that review was performed by the S8 reviewer (§18.2) |
| Register revision 8 §18.4 | A-1: "Pending a focused independent review of **revision 7** at the §18.3 hash, then the Owner's exact disposition"; A-4: the same for **revision 8** | The precondition of A-1 and A-4 |
| DEVELOPMENT_WORKFLOW §2 | "The choice never waives an approval gate, the Owner-only merge, or reviewer independence." | General |
| DEVELOPMENT_WORKFLOW §6.2.1 | "Independent reviews, security reviews in particular, keep the reviewer's independence and any declared read-only restriction." … "A review report is never automatic security approval. Only a verified Owner decision approves a gate." | General |
| AGENTS.md §8 | "Never create a self-approving workflow or use automated merge." | General |
| Frozen POST30-ODP-1 rows | "… still requires accepted exact implementation contract/task, applicable rights, source/data/principal prerequisites, isolated branch, tests, independent review, Draft PR and Human Merge." | Future implementation, not design decisions |

**Determination.** For this S9 application-document review the **mandatory** requirement is that the reviewer is a non-author (S9 §8); it is **met**. Clean isolation ("a fresh isolated reviewer is the stronger choice") and a different model family ("preferably", S8 §9) are **stated preferences** for this review. The S8 §9 "clean session" wording bound the review of the S8 hashes, which the S8 reviewer performed. No clause of AGENTS.md, DEVELOPMENT_WORKFLOW.md, the frozen packet or its annexes makes isolation or a different model family mandatory for an Owner **design** decision. The §18.4 precondition is therefore satisfied **in the sense S9 §8 defines** (a focused non-author review of the exact hashes), with the provenance limitation retained. The workflow is not self-approving: the reviewer authored no candidate and the acceptances below are the Owner's. The Owner relies on the review as **advisory evidence** (instruction §4). This determination waives nothing: every implementation-stage independent review, and DPT-GATE-012 / U01 G-IND, stay required and unchanged.

### 19.4 Resolution of the review's findings F-1 to F-3 (decision wording only)

| Finding | Resolution in this revision |
|---|---|
| F-1 — APP-03 completeness | §19.7 confirms N-1 to N-4 individually, in addition to N-5 and N-6 (confirmed in §19.5 and restated in §19.7), so N-1 to N-6 are collectively addressed; SUS-1 §16 items 4 and 5 are stated as open |
| F-2 — A-1 and A-4 linkage | A-1 and A-4 are recorded as **one coordinated decision set** (§19.5). Acceptance of every U03 clause that depends on SUS-1 is linked to A-4 at the exact SUS-1 revision 8 hash. The linkage concerns design acceptance only: it creates no dependency of the standalone disposable U03 implementation (B-1) on APP-03, U07 or any UI-server implementation; U03 revision 7 §4 ("Not prerequisites for U03: … APP-03 acceptance … U03 tests call the service directly in a disposable environment") is preserved |
| F-3 — A-4 scope completeness | §19.5 A-4 enumerates N-5, N-6, AT-05, AT-06, AT-08, AT-11, AT-14, AT-20 (rules (a) to (g), rows T0 to T14 including T2a) and PV-27, as their revision 8 text reads, and states the review basis with its provenance limitation |

### 19.5 Owner decision set A-1 and A-4 (coordinated; ACCEPT-DESIGN)

Owner's wording (instruction §8, reproduced):

> **A-1 — ACCEPT-DESIGN.** Accept U03 r7 at exactly: af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076. Accept the reviewed design, including the G1–G3 corrected clauses, specified acceptance-test semantics and the retained bootstrap and provider-cache boundaries. Acceptance of SUS-dependent clauses is linked to A-4 at the exact SUS-1 r8 hash below. This decision does not authorize implementation or live provisioning.
>
> **A-4 — ACCEPT-DESIGN.** Accept the reviewed interpretations and contract clauses in SUS-1 r8 at exactly: e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62. Confirm the scope defined in F-3 above. Confirm the reviewed interpretation that a refused start does not terminate an existing valid session. Preserve the existing request-verification, authentication, publication and revocation requirements. This decision does not authorize implementation or demonstrate runtime behavior.
>
> Implementation authorization: NONE. Operational authorization: NONE.

Recorded form:

| Item | A-1 | A-4 |
|---|---|---|
| Contract and hash | POST30-U03-CONTRACT-1 revision 7, [[Post_PR30_U03_Application_Principal_Contract_r7]], `af867de68f53c95cf806699bb838cb1089256fac187b19a83fe6d21230bdb076` | POST30-APP03-SUS-1 revision 8, [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| Disposition | **ACCEPT-DESIGN** | **ACCEPT-DESIGN** |
| Scope | The reviewed design as a whole, including the §14 exact values; the G1 to G3 corrected clauses (§5B T-4 and O-PUB, §5C PH-10, §5A W-R7 and every clause that refers to it, §5E P-13, P-15, R-k, R-l, R-o, R-r, A-18 to A-20); the acceptance-test semantics of §9 (SPECIFIED / NOT RUN); the retained bootstrap boundary (§5A currency fence item 5, §7.4, R-n, R-p, R-q); and the retained provider-cache boundary (§6B BC-5, BC-7, §14 E16) | N-5 (§20: service side compatible clarification with a runtime evidence gap at U06; UI side a requirement not met, UP-G1 BLOCKED; no timed UI right and no grace) **ACCEPTED**; N-6 (§20: the publication handle is internal service → UI metadata, never an envelope field or browser datum; new implementation binding, the closed DTO unchanged) **CONFIRMED**; AT-05, AT-06, AT-08, AT-11, AT-14, AT-20 (rules (a) to (g), rows T0 to T14 including T2a) and PV-27, as their revision 8 text reads |
| Confirmed interpretation | — | A refused start (AT-01 `Origin` or `Sec-Fetch-Site`, AT-14, AT-11 (c) or (d), an AT-09 or AT-19 bound, the failed-attempt budget) is decided before any state change and does **not** end or revoke an existing valid session (AT-11 revision 8 "Accepted and refused starts"; AT-20 T0). Compatible with the frozen principal plan: "Login/session-end require exact same-origin/CSRF contract; cookie presence is not proof" and "Rotate on successful authentication and explicit reauthentication; … no session fixation reuse." |
| Linkage | Every U03 revision 7 clause whose text cites POST30-APP03-SUS-1 revision 8 is accepted as bound to SUS-1 revision 8 at the A-4 hash and stands with A-4 | A-1 and A-4 form one coordinated decision set |
| Preserved | Implementation (B-1), every migration, provisioning (PR-6), live revalidation (PR-7), the PostgreSQL upgrade (PR-8), every C-PROV operator procedure and live provisioning while C-PUBLIC-H is BLOCKED are **not** authorized | The frozen request-verification, authentication, publication and revocation requirements and SUS-1 §4A, §4B and §11 as written; no runtime behaviour is demonstrated; APP-03 is not decided here (§19.7) |
| Basis | The S9 focused review (§19.2), report SHA-256 `d939102bb4f0c37f116ce92ddc030087a7f34dbec76dc5363c70be7b93f1cc67`; reviewer Claude Code session `441c2107-3a7a-4117-a162-8ee7509942cc`, `claude-opus-5-5`: NON-AUTHOR / NON-ISOLATED REVIEW (author memory inherited, same model family, not G-IND), relied on by the Owner as advisory evidence (§19.3) | Same |
| Authorization | Operational / implementation: **NONE** | Operational / implementation: **NONE** |
| Date/time and Owner reference | The instruction named in §19.1, 2026-12-04 (Asia/Bangkok); exact time not supplied | Same |

**Effectiveness.** Under §19.3 no mandatory acceptance requirement is unmet, so A-1 and A-4 are recorded as **effective design decisions** (ACCEPT-DESIGN), with the provenance limitation of their basis retained.

### 19.6 Consistency checks performed before recording (both decision sets MATCH)

| Check | Result |
|---|---|
| Hashes named by the Owner against the committed blobs | U03 revision 7 and SUS-1 revision 8 MATCH; both unchanged by this session |
| A-1 "retained bootstrap and provider-cache boundaries" | Present and unchanged in revision 7 (S9 review Q7) |
| A-4 scope against the revision 8 change map | Every §4A clause amended in revision 8 (AT-05, AT-06, AT-08, AT-11, AT-14, AT-20) is in scope, with N-5, N-6 and PV-27 |
| Refused-start interpretation against the frozen principal plan | Compatible (S9 review Q5; clauses quoted above) |
| APP-03 against the frozen packet | `SEPARATE-UI-SERVER(new contract)` is a listed APP-03 alternative of POST30-ODP-1; its packet dependencies APP-01, APP-02, APP-05, APP-06 and APP-07 are ACCEPT-DESIGN (§2) |
| APP-03 against the Owner's earlier direction (§8.2) "Do not accept a weaker pre-publication revocation residual." | Consistent: SUS-1 revision 8 §16 item 2 offers **no** pre-publication window; the UI-side gap is an unmet requirement (UP-03, UP-G1), not a residual |
| N-1 to N-6 against SUS-1 §20 | None is adopted as a material amendment; no frozen requirement is relaxed |

### 19.7 APP-03 — separate disposition (recorded after A-1 and A-4; ACCEPT-DESIGN)

Owner's wording (instruction §8, reproduced): "SELECT: SEPARATE-UI-SERVER. DISPOSITION: ACCEPT-DESIGN. Candidate: SUS-1 r8, exact SHA-256 stated above. Confirm N-1 through N-6 individually according to their exact reviewed wording in SUS-1 r8. Accept the disclosed confidentiality-boundary, C5 and LO-07 residuals exactly as defined in the reviewed contract. Do not broaden those residuals. Do not accept an unreviewed relaxation of a frozen requirement." Retained by the Owner: SUS-1 §16 items 4 and 5 open; actual U06 controlled transport evidence unmet; UP-G1 BLOCKED / NOT DEMONSTRATED; LR-08-B pending; all later browser, framework and implementation verification.

Recorded in the frozen packet's reply format:

```text
Packet: POST30-ODP-1
Revision: 1
SHA-256: e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c
Decision ID: APP-03
Disposition and exact option: ACCEPT-DESIGN, SEPARATE-UI-SERVER(new contract), with contract
  POST30-APP03-SUS-1 revision 8 at SHA-256 e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62
Exact design scope / modifications: the whole revision 8 contract as design, with no modification; N-1 to N-6
  confirmed as their revision 8 section 20 text reads; the section 2 confidentiality-boundary residual, C5 and
  LO-07 accepted exactly as defined there; no pre-publication window; open items as listed in register
  revision 9 section 19.7
Operational / implementation authorization: NONE in this design reply
Date/time and Owner reference: Owner instruction "DoomParfum By TK - Part 1 Final Owner Decision and
  Documentation Closeout", 2026-12-04 (Asia/Bangkok); exact time not supplied
```

**N-1 to N-6 (SUS-1 revision 8 §20), confirmed individually as written:**

| ID | Reviewed reading (summary; the §20 text controls) | Classification in §20 | Owner disposition | Stays open |
|---|---|---|---|---|
| N-1 response equivalence | Service level: "identical" means identical except the frozen per-request `request_ref`; UI document level: the §10A oracle (only the CSP nonce and `Date` allowlisted) | Service level: compatible clarification. UI document level: unresolved pending exact implementation evidence; a literal byte-identity reading would be a material amendment and is **not** adopted | **CONFIRMED** | UI-document evidence (T10, T34, SP-03) |
| N-2 OIDC callback CSRF | Sign-in start and session end are same-origin by `Origin` check; the callback's CSRF contract is the transaction binding (cookie, `state`, PKCE, `nonce`, `iss`) | Compatible clarification | **CONFIRMED** | — |
| N-3 transaction vs session cookie | The session cookie is unchanged; the transaction cookie (SameSite=Lax, ≤ 300 s, single use, never authorizes a read) implements the frozen login-flow lifetime and single-use rule | Compatible clarification; browser behaviour is implementation evidence (T24) | **CONFIRMED** | Browser evidence (AT-07, T24) |
| N-4 separate Next.js server | "Not required" is not "forbidden"; the packet offers `SEPARATE-UI-SERVER(new contract)`; the UI server holds no authority and has no privileged fallback | Compatible clarification (packet-defined alternative) | **CONFIRMED** (selected by this decision) | — |
| N-5 revocation | As accepted in A-4 (§19.5) | Service side compatible clarification plus a runtime evidence gap (U06); UI side requirement not met, BLOCKED (UP-G1) | **CONFIRMED** (A-4) | U06 controlled enqueue; UP-G1 |
| N-6 publication handle | As confirmed in A-4 (§19.5) | New implementation binding (closed DTO unchanged) | **CONFIRMED** (A-4) | U06 transport binding of the handle |

**Residuals accepted exactly as defined (not broadened):**
- **§2 trust statement (confidentiality boundary):** "Compromise of the UI server can therefore expose the private data of sessions passing through it while compromised, and that is a residual risk the Owner accepts or rejects with this option. It cannot widen any session's scope, because the service and the database check every call."
- **C5 (§11; LO-04):** after bytes were handed off they "Cannot be recalled (frozen: "cannot retract bytes already sent"); content already displayed or captured stays (LO-06)". LO-04: "Only C5 … Invalidation is immediate at the authority; no bounded wait or grace precedes it."
- **LO-07:** "**Service unreachable during logout.** The UI server still clears the session cookie, and shows a localized "signed out on this device; server confirmation failed" state. Server-side revocation is then **not confirmed**: the session stays valid at the authority until its idle (15 min) or absolute (8 h) expiry unless revoked later."

**Retained as open, not decided by APP-03:** SUS-1 §16 item 4 (the LR-08-B and UP-G1 spike outcomes, each after its own separately authorized spike; UP-G1 candidates M1, M2, none selected) and item 5 (approved static editorial content for live Home and Notes, or the unavailable state; UI approval for the sign-in page, settings and their EN/TH strings); actual U06 controlled-transport evidence (**unmet**); U07 UP-G1 **BLOCKED / NOT DEMONSTRATED**, so the live private UI stays BLOCKED (SUS-1 UP-05); LR-08-B pending; every later browser, framework and implementation verification (each NEEDS VALIDATION or NOT VERIFIED item; every APP03 test SPECIFIED / NOT RUN).

**Effectiveness.** No controlling clause prevents the decision: the option is packet-defined, its dependencies are accepted, it relaxes no frozen requirement, and the review requirement of §19.3 is met. APP-03 is recorded as an **effective design decision**: ACCEPT-DESIGN `SEPARATE-UI-SERVER` with SUS-1 revision 8. It supersedes the REQUEST-REVISION of §2 to §18 for current use; those records stay as history.

### 19.8 Current status of the 15 packet rows (supersedes §15.5, §17.6 and §18.4 for current use)

| Disposition | Rows |
|---|---|
| ACCEPT-DESIGN (12) | APP-01, APP-02, APP-03 (*new:* `SEPARATE-UI-SERVER` with SUS-1 revision 8), APP-04, APP-05, APP-06, APP-07, DATA-02, DATA-03, DATA-05, MEDIA-01, MEDIA-02 |
| REQUEST-REVISION (0) | — |
| UNANSWERED (3) | DATA-01, DATA-04, SEQ-01, inside U01 BatchA (DPT-GATE-012) |

**Counts: 12 ACCEPT-DESIGN / 0 REQUEST-REVISION / 3 UNANSWERED** (total 15). A-1 to A-4 are Stage A contract-level decisions and are **not** packet rows. Human field dispositions are unchanged (43 DEFER / 3 UNKNOWN / 0 ACCEPT).

### 19.9 Current Stage A list (refines §18.7; earlier text unchanged)

| Ref | Item | State |
|---|---|---|
| A-1 | POST30-U03-CONTRACT-1 revision 7 at `af867de6…b076` | **ACCEPT-DESIGN** (§19.5), linked to A-4 |
| A-2 | POST30-STACK-ADR-1 revision 4 | **ACCEPT-DESIGN** (§17.3), unchanged and not repeated |
| A-3 | Keycloak KC-D1 (with the critical-advisory clause), KC-D3, KC-D4 | **ACCEPT-DESIGN** (§17.3), unchanged and not repeated |
| A-4 | SUS-1 revision 8 at `e6f613a1…8b62`: N-5, N-6, AT-05, AT-06, AT-08, AT-11, AT-14, AT-20, PV-27 | **ACCEPT-DESIGN** (§19.5), linked to A-1 |

Stage A is complete at design level. Nothing here authorizes Stage B, C or D.

### 19.10 Gates and obligations that none of these decisions removes

B-1 (disposable U03 implementation authority), B-2 (dependency, digest, lock, advisory, usage and non-FIPS re-verification), B-3 (H1 demonstration); PostgreSQL maintenance and the ≥ 16.16 floor (PR-8), PR-6 and PR-7; C-PUBLIC-H **BLOCKED** for live provisioning; C-REVAL; D-KC-C; D-TLS; C-PROV (operator ledger and restore quarantine); U05 grants and policies; actual U06 transport verification (controlled enqueue **NOT DEMONSTRATED**) and the N-6 transport binding; U07 UP-G1 **BLOCKED**; LR-08-B pending; T2 operator-only; IV-1 and IV-2 at their owning tests (§19.2); SUS-1 §16 items 4 and 5; the independent review, Draft PR and Human Merge that every future implementation PR requires; DATA-01, DATA-04 and SEQ-01 UNANSWERED in U01 BatchA; G-IND **NOT SATISFIED**; Q-F **PENDING**; U01 BatchA unauthorized; U01 acceptance 0/169. Every acceptance test remains SPECIFIED / NOT RUN.

## 20. Register revision 10 — DPT-PLAN-015 S34: Owner decision U02-A, U02-NB accepted (appended 2026-12-25)

§1 to §19 are unchanged. Owner decisions between 2026-12-04 and this revision that do not concern a packet row or a unit contract are recorded in [[Decision_Log]]; they are not copied here.

### 20.1 Binding and provenance

| Item | Value |
|---|---|
| Question put to the Owner | "Do you accept policy r4 as the planning contract for names and brands only?" |
| Owner's answer, exact words | "Accept U02-NB" |
| Exact version | [[DPT-PLAN-015_U02_Task_Proposal]] revision r4 at commit `8550fbbd140c0b2bb69f9f476803ef1920888d64`, Git LF bytes SHA-256 `3da56a65cd744c3b79be2bc08628b29d7eb05e1aa41b18397f648912f919022d`. The commit had been named to the Owner together with the question's explanation |
| Channel and time | Agent chat, 2026-12-25 (Asia/Bangkok); exact time not recorded. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author, 2026-12-25: ACCEPT AS PLANNING, U02-NB only, by reading. [[2026-12-25_Consolidated_Planning_Review]] |
| Recorded by | Claude Code, author of the policy. It records the decision; it did not make or review it |

### 20.2 What is accepted

**U02-NB accepted:** sections 1 to 8 of the policy as the planning contract for names and brands, in the scope that its section 9 gives to U02-NB. It comes into force on `main` with the Owner's merge of [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50).

### 20.3 What is not accepted

- Amendment A1 to DATA-02 and option B of section 8. **DATA-02 stays in force word for word;** A1 still waits for a review by a person.
- U02-MN (materials and notes), and U02 as a whole. The requirements of §15.7 for P30-U02 stay open: DATA-01, reviewed evidence for the five records, the brand crosswalk, and everything for materials.
- Any claim, identity, right to store or show, database write or building. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
- DPT-PLAN-018 (P18-1, P18-2) and the amendment with two steps for U03 (S1-P). Both have a revision 2 that waits for a second look.

### 20.4 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Every gate and obligation of §19.10 stays as it is.

## 21. Register revision 11 — DPT-PLAN-011 AS-S4: Owner decisions S1-P, P18-1 and P18-2 (appended 2026-12-25)

§1 to §20 are unchanged. The last line of §20.3, about the two steps for U03 and about DPT-PLAN-018, describes the state of revision 10. U02-NB (§20) is in force since the Owner's merge of [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) on 2026-12-25, `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f`.

### 21.1 S1-P: binding and provenance

| Item | Value |
|---|---|
| Question put to the Owner | "Do you accept the two steps for U03 (PR 59, revision 2) as planning?" |
| Owner's answer, exact words | "Accept S1-P" |
| Exact version | [[Post_PR30_U03_Amendment_Acceptance_Stages]] revision 2 at commit `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`, Git LF bytes SHA-256 `4188dba0865f4e623056a997782b47c40377cd7a380822c84744f534d2c8c20a` |
| Channel and time | Agent chat, 2026-12-25, before 04:33Z; exact time not recorded. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author, 2026-12-25: ACCEPT AS PLANNING, by reading. [[2026-12-25_U03_U04_Second_Planning_Review]] |
| Recorded by | Claude Code, author of the amendment. It records the decision; it did not make or review it |

### 21.2 S1-P: what is accepted

The amendment as planning: section 10A for contract U03 r7 (stage D with D-1 to D-9, stage O, the prohibition of AS-4, the order S1 to S12) and the clause of AS-5 for U03-T39. It comes into force on `main` with the Owner's merge of [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59).

### 21.3 S1-P: what is not accepted

- U03, its code, its images or any test result. Every line D-1 to D-9 is open.
- A release of a line of list F. That needs the independent assessment of AS-2b and a decision of its own.
- The known HIGH finding about the window rule: OPEN, severity unchanged.
- W-R7, PB-1 to PB-3, C-PUBLIC-H, C-REVAL, C-PROV-A, C-PROV-B, or any step of S1 to S12.

### 21.4 P18-1 and P18-2: storage plan for name and brand (DPT-PLAN-018)

Two separate decisions, given in one answer. Channel, limits of a chat message and recorder as in §21.1.

| Item | P18-1, the plan | P18-2, MC-1 |
|---|---|---|
| Question put to the Owner | "Which of the two decisions on the storage plan (PR 60, revision 3) do you accept?" Both were explained separately in the same message | The same |
| Owner's answer, exact words | "Accept P18-1 and P18-2", 2026-12-25, before 05:51:55Z | "Accept P18-1 and P18-2", 2026-12-25, before 05:51:55Z |
| Exact version | `DPT-PLAN-018_Storage_Contract_Name_and_Brand` r3 at commit `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, SHA-256 `f62e201f30f139721a2a7fa20b78c54287d26ca3890ef65b1e492ec98d908495` (branch of #60) | The same text, section 8 |
| Review before the decision | ChatGPT, not the author, 2026-12-25: ACCEPT AS PLANNING, r3, by reading | The same reviewer: ACCEPT AS PLANNING on r2; r3 did not materially change it |
| What is accepted | The planning contract for storing a perfume name and its brand (U04-NB) | **A limited exception,** for U04-NB only, to the merged dependency map and to the requirements for U04 in §15.7. It is not a reading of them. The table in section 8 lists every condition; a requirement that is not in it applies in full |
| In force | With the Owner's merge of [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) | When #60 and this revision are both on `main` |
| Not accepted | Building, the write role (its security review is open), a right to store or to show, a real row | A real row before the third column of the table is complete; any change for U04-MN, U05, U08 or U10 |

### 21.5 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. Every gate and obligation of §19.10 stays; C-PROV gets the preparing step of the amendment in front, with every live gate before it. A1 to DATA-02 is not accepted.

## 22. Register revision 12 — Owner decision S1-R, first part: a technical reviewer for E2 and E3 (appended 2026-12-25)

§1 to §21 are unchanged. Revision 11 is on `main` since the merges of [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59) and [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60), so S1-P, P18-1 and P18-2 (§21) are in force as planning.

### 22.1 Binding and provenance

| Item | Value |
|---|---|
| Questions put to the Owner | "Do you have a person for the independent technical review?", then "Does your reviewer meet all four conditions?" The conditions and the scope of a yes were in the same message |
| Owner's answers, exact words | "I have someone", then "Yes, all four" |
| Channel and time | Agent chat, 2026-12-25, before 07:36:43Z; exact time not recorded. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| The reviewer | A person, called **Technical Reviewer 1** here, because the repository is public. The name is known to the Owner only. The recorder does not know it |
| Recorded by | Claude Code, author of the code under review. It chose nobody, contacted nobody and has not checked the conditions |

### 22.2 The conditions, as confirmed by the Owner

1. Has written nothing in this repository, neither code nor plans. Earlier help or advice is stated.
2. A person who does the runs personally, not an AI agent that does the review for them.
3. Knows Python, Docker, and PostgreSQL roles and rights.
4. Has an own computer with Docker and Git.

### 22.3 What the decision covers

| Check | Exact change |
|---|---|
| **E2,** the scanner for started programs (correction B-2) | `d3301dec30e5a23f0ee9cb48cd1ac47d747b5d1d` to `821ff4181d0bb243342110834106f555e2abaa49` |
| **E3,** the agreed exception for database rights in U03-T11 (M6-PX) | `821ff4181d0bb243342110834106f555e2abaa49` to `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` |

Both are read and run at `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` of [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43). Questions and answer form: evidence inventory of 2026-12-25 on that branch, E2 and E3.

**When an answer counts:** it names the person to the Owner, the full commits, the commands and results of the own runs, and what was not run; and the Owner confirms that it came from Technical Reviewer 1. An answer with the author's results only does not count.

### 22.4 What the decision does not cover

- Any result. E2 and E3 are **OPEN** until the answer is there, and an answer is a review, not an approval.
- The rest of S1-R, for which **nobody is named:** E1 and E4 to E9, the separation of the window rule (AS-2b), T39, T46, W-R7 r15, and the write role of DPT-PLAN-018. E5, E7, E9, AS-2b and the write role need security experience with PostgreSQL. The Owner decides about the rest separately.
- The security review of U01 (U1, G-IND), which has conditions of its own.
- U03, stage D, a release of a line of list F, the known HIGH finding, or any merge.

### 22.5 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. U03 and W-R7 stay BLOCKED.

## 23. Register revision 13 — Owner decisions P19-1, P19-2 and P19-3: read contract for name and brand (appended 2026-12-25)

§1 to §22 are unchanged.

### 23.1 Binding and provenance

| Item | Value |
|---|---|
| Exact version | `DPT-PLAN-019_Read_Contract_Name_and_Brand` **r4** at commit `6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`, SHA-256 `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd` (branch of [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61)) |
| Channel and time | Three separate questions in one dialog of the agent chat, 2026-12-25, before 15:23:47Z; exact time not recorded. The Owner chose one of two prepared answers for each. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author, 2026-12-25: r4 ACCEPT AS PLANNING, no open finding, by reading. It recommended yes to all three; that was not the Owner's answer. Record on the branch of #61, commit `2ad672cfa913f5ac7c6f45fcbf223ac866220c7d` |
| Recorded by | Claude Code, author of the plan. It records the decisions; it did not make or review them |

| No. | Question put to the Owner | Chosen answer, exact words |
|---|---|---|
| P19-1 | "Do you accept the read contract for perfume name and brand (DPT-PLAN-019, revision 4) as planning?" | "Yes, accept (Recommended)" |
| P19-2 | "Do you accept MC-2, the limited exception in section 9 of that plan? For name and brand only, reading, service and pages (U05 to U07) may follow once storing name and brand (U04) is built, accepted and on main, without waiting for the notes." | "Yes, accept (Recommended)" |
| P19-3 | "You decided (P17-1) that search finds the same as the website for every text. May it differ in two cases, and only there: (a) texts with a character added to Unicode after version 15.0 (September 2022), and (b) texts with the Greek capital Σ and the sign ʕ (also typed ˤ) side by side, or with only signs between them that both sides skip?" | "Yes, only these two (Recommended)" |

### 23.2 P19-1: the plan

The planning contract for reading a perfume name and its brand (U05-NB). In force with the Owner's merge of #61.

### 23.3 P19-2: MC-2, a limited exception from the merged dependency map

Only for name and brand. In force when #61 and this revision are both on `main`.

| Edge in force | With MC-2, for name and brand only |
|---|---|
| U04 → U05 | **U05-NB** may start when **U04-NB** is built, accepted and on `main` |
| U05 → U06 | **U06-NB,** the service for these two fields, may start when U05-NB is accepted and on `main` |
| U06 → U07 | **U07-B** may use U06-NB for the list and the page of a perfume, when U06-NB is accepted and on `main` |

**Every other condition stays.** The second table in section 9 of the plan lists them; a requirement that is not in it applies in full. U05-NB is not U05, and the same holds for U06 and U07. U09 to U13 keep their conditions.

### 23.4 P19-3: two exceptions from P17-1, for U05-NB

| | Exception |
|---|---|
| **(a)** | Texts with a character that came into Unicode **after version 15.0** (September 2022). Equality is promised for none of them |
| **(b)** | Texts that hold, after they are prepared for the search, a capital Greek sigma (Σ) and the letter ʕ (U+0295, also typed as ˤ, U+02E4) side by side, or with only signs between them that both sides skip |

**For every other text P17-1 stays in force without change.** The decision changes only the wording of the test T19-18, as section 11a of the plan says. It does not make the test pass: **T19-18 is not satisfied** until the building task has shown it. The comparison set is a test with many texts, not a proof for every text. A further difference is a defect and goes back to the Owner. In force with the merge of #61.

### 23.5 What is not accepted

- Building U05-NB (proposed ID IMP-DB-03), or any other building start. It waits for U03 stage D, U04-NB, DATA-04, the security review of sections 2, 4, 5 and 7, and an exact task of the Owner.
- A real perfume, a claim, an identity, a right to store or to show, or a login for reading.
- A security approval, or any result of the author's trial as acceptance evidence.
- The merge of #61 or #62.

### 23.6 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. U03 and W-R7 stay BLOCKED.

## 24. Register revision 14 — Owner decisions P20-1 and P20-2: read service for name and brand (appended 2026-12-26)

§1 to §23 are unchanged.

### 24.1 Binding and provenance

| Item | Value |
|---|---|
| Exact version | `DPT-PLAN-020_Read_Service_Name_and_Brand` **r4** at commit `64e8eae09c24ee80b8a21cb5aab0ddef3b518de2`, SHA-256 `44ea7bfa8d40ca4e013d2afdf5aaa7835b8ed49e797b8defda217fe3dcaa36eb` (branch of [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63)) |
| Channel and time | Two separate questions in one dialog of the agent chat, 2026-12-26, before 06:20:36Z; exact time not recorded. The Owner chose one of two prepared answers for each. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author, 2026-12-26: r4 ACCEPT AS PLANNING, no open finding, by reading. It said that both questions still need the Owner. The Owner's working document of the same day names yes to P20-2 as the recommendation. Neither was the Owner's answer |
| Recorded by | Claude Code, author of the plan. It records the decisions; it did not make or review them |

| No. | Question put to the Owner | Chosen answer, exact words |
|---|---|---|
| P20-1 | "Do you accept the plan for the read service for perfume name and brand (DPT-PLAN-020, revision 4) as planning?" | "Yes, accept (Recommended)" |
| P20-2 | "Shall the later building task of that service (U06-NB) also build the service's side of the encrypted connection between the website's server and the service, as section 10 of the plan describes?" | "Yes, with U06-NB (Recommended)" |

### 24.2 P20-1: the plan

The planning contract for the service that answers the website for name and brand (U06-NB). In force with the Owner's merge of #63.

### 24.3 P20-2: who builds the encrypted hop

The building task of U06-NB builds and tests **the service's side,** for every route, as section 10 of the plan says. **The website's side stays with U07-B.** A real certificate and a real credential stay in stage O of U03, each step with its own authorization. In force with the merge of #63.

### 24.4 What is not accepted

- Building U06-NB (proposed ID IMP-READ-02), or any other building start. It waits for section 14 of the plan: U05-NB on `main`, a merged decision about the source address in lists, the security review of sections 4, 5, 8, 9 and 10, and an exact task of the Owner.
- P21-1, the source address in lists. It is not asked yet.
- A security approval, a real certificate or credential, or any result of the author's trials as acceptance evidence. SUS-1's gate for the controlled sending stays BLOCKED / NOT DEMONSTRATED; UP-G1 stays BLOCKED.
- A real perfume, a claim, an identity, a right.
- The merge of #63.

### 24.5 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. U03 and W-R7 stay BLOCKED.

## 25. Register revision 15 — Owner decision P21-1: source address in lists; direction BIG-01 (appended 2027-01-01)

§1 to §24 are unchanged. **The Owner merged [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) on 2026-12-26 at 07:17:17 UTC (`eb792e6f834034ffb802c25ed70c209c8b0bb875`). So P20-1 and P20-2 (§24) are in force since then.**

### 25.1 Binding and provenance

| Item | Value |
|---|---|
| Exact version | `DPT-PLAN-021_READ-1_Source_Address_in_Lists` **r2** at commit `462ede33e11f53009efe2ca6ef9142965b6d4b1e`, SHA-256 `3d42c2ffd30478856ed84e5491f766d0addb7fff8e509c7e9c57a4264fc5c917` (branch of [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64)) |
| Channel and time | One question in a dialog of the agent chat, answered 2027-01-01 at 13:47:01Z. The Owner chose one of the prepared answers. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author: r2 ACCEPT AS PLANNING, no open finding, by reading. It said that P21-1 remains a decision of the Owner |
| Recorded by | Claude Code, author of the text. It records the decision; it did not make or review it |

| No. | Question put to the Owner | Chosen answer, exact words |
|---|---|---|
| P21-1 | "P21-1 (PR 64, DPT-PLAN-021 r2): may catalogue lists carry the source address of each shown perfume name and brand (way A)? ChatGPT accepted r2 as planning, with no open finding. Without this change the list stays empty whenever a source requires its address as credit." | "Yes, accept (Recommended)" |

### 25.2 P21-1: what it means

One sentence of READ-1 is replaced as section 2 of the text says, with the rules R1 to R4. In force with the Owner's merge of #64. **Until then READ-1 applies as written.**

### 25.3 Direction BIG-01

On 2027-01-01 the Owner put the whole programme U01 to U13 in scope for both workstreams, until all its criteria are verified. Routine engineering and the order of work are left to the agents. **It answers no open row of this register** and leaves every gate as it is: data, rights, reviewers, publication, merge and production stay with the Owner. So planning texts for later units may be written now; none of them may be built before its conditions are met.

### 25.4 What is not accepted

A building start, a claim, an identity, a right to store or show, a source, a security approval, the merge of #64, and every planning text that was written after this decision (DPT-PLAN-022, DPT-PLAN-023).

### 25.5 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. U03 and W-R7 stay BLOCKED.

## 26. Register revision 16 — Owner decisions P22-1 to P22-3: materials and notes (appended 2027-01-02)

§1 to §25 are unchanged. **The Owner merged [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) on 2027-01-01 at 15:15:19 UTC (`070e1e04fdc9811ea2a215b10536e3c734153f31`). So P21-1 (§25) is in force since then.**

### 26.1 Binding and provenance

| Item | Value |
|---|---|
| Exact version | `DPT-PLAN-022_Notes_and_Materials_Contract` **r2** at commit `9e56a90f8caa8a55f69388238238594b6117541a`, SHA-256 `cc774a594a42131b60807a72e88169e77f660616cbe1e27ab1d55a3edc30ef0e` (branch of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)) |
| Channel and time | Three questions in a dialog of the agent chat, answered 2027-01-02 at 06:50:56Z. The Owner chose prepared answers. As in §1, a chat message is a provisional workflow instruction, not authenticated authority; no signature is claimed |
| Review before the decision | ChatGPT, not the author: r2 ACCEPT AS PLANNING, no open finding, by reading |
| Recorded by | Claude Code, author of the text. It records the decision; it did not make or review it |

| No. | Question put to the Owner | Chosen answer, exact words |
|---|---|---|
| P22-1 | "P22-1 (PR 65, DPT-PLAN-022 r2): is this the planning contract for materials and notes? It sets when two words are the same note, who decides, and how note lists are taken over. ChatGPT accepted it as planning with no open finding. It accepts no single word, stores nothing and starts no building." | "Yes, accept (Recommended)" |
| P22-2 | "P22-2 (DPT-PLAN-022, section 3): is one person enough to take over a word exactly as the source writes it, while a second named person is needed when two different words are declared equal (beyond pure spelling form) or a used entry is changed or withdrawn?" | "Yes, one is enough (Recommended)" |
| P22-3 | "P22-3 (DPT-PLAN-022, section 8): may a small checking program for vocabulary files (IMP-VOC-01) be built after PR 65 is merged, with invented words only and without database, network or real data?" | "Yes, after the merge (Recommended)" |

### 26.2 What it means

All three are in force with the Owner's merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65), not before. P22-2 counts for words only: an identity still needs two named persons for every record (policy r4). P22-3 is the yes that section 8 of the contract asks for; the task gets its own branch, plan note and PR, and its merge is a decision of its own.

### 26.3 What is not accepted

Any single word, its source or permission; who fills and who checks the vocabulary; DATA-04; storing, showing or comparing notes; a claim, an identity, a right; a security approval; the merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65); DPT-PLAN-023, 024, 025 and 030.

### 26.4 Current state

Packet rows unchanged: 12 ACCEPT-DESIGN, 0 REQUEST-REVISION, 3 UNANSWERED (DATA-01, DATA-04, SEQ-01). Claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. U03 and W-R7 stay BLOCKED.
