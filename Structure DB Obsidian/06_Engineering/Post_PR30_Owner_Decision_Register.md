---
id: POST30-ODP-1-DECISION-REGISTER
project: DoomParfum By TK
type: owner_decision_register
status: recorded
register_revision: 4
owner: human-owner
updated: 2026-12-01
timezone: Asia/Bangkok
tags: [doomparfum, owner-decisions, post30, application, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# POST30-ODP-1 — Owner decision register (current: register revision 4)

> [!NOTE]
> Register revision 1 is §1 to §5 below, unchanged in substance (its committed bytes, SHA-256 `b46b7bce92571a9b008abd1a922432fa5a4db0d78e8ad71184a488b98896e9d7`, are preserved at commit `39acbbd`). Register revision 2 adds §6 (the Owner direction of 2026-11-30) and §7 (the consolidated decision list) and one history row. No earlier decision row is rewritten. Register revision 3 (DPT-PLAN-011 S5) adds §8 (the Owner's S5 directions and the S4 review intake record), §9 (the current staged gate list, superseding §7 for current use; §7 is kept as history) and §10 (additive clarifications of historical and current candidate references), and one history row; register revision 2's committed bytes (SHA-256 `152a602441d42d892052bbf1424aca7c5742f91712e4fbb12016711542fd0a84`) are preserved at commit `c62e296`. Register revision 4 (DPT-PLAN-011 S6) adds §11 (intake of the S5 delta review, with integrity now verified for both review reports), §12 (the current staged gate list, superseding §9 for current use; §9 is kept as history) and §13 (additive clarifications), and one history row; register revision 3's committed bytes (SHA-256 `0e8ece051944175122c07944e59f2dc05f2a7934f3ca17cfb3df2cade4a693cc`) are preserved at commit `5ebfa5a`. The S6 formal pass appends §14 and one history row to register revision 4. The bytes before that pass (SHA-256 `748d209490743f0cac99511849ef7311970fee8db2308a4c6ea1187bae340697`) are preserved at commit `ca287ce`.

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
