---
id: POST30-APP-DECISION-BRIEF-1
project: DoomParfum By TK
type: decision_brief
status: proposed-unanswered
owner: human-owner
updated: 2026-11-28
timezone: Asia/Bangkok
tags: [doomparfum, application, backend, fastapi, owner-decisions, public-safe]
source_of_truth: "../../README.md"
---

# APP-01 to APP-07 — decision brief for the first real-data read-only slice

> [!WARNING]
> **Decision support only. PROPOSED / UNANSWERED.** This brief prepares the Owner's answers to the existing APP rows of **POST30-ODP-1 revision 1**. It reuses that packet; it does not replace it, does not revise any option, and marks nothing OWNER-ACCEPTED. Every technology named is an **evaluated candidate**, not a selection. **Operational / implementation authorization: NONE.** Prepared in DPT-PLAN-011 S2 (2026-11-28) by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`.

## 0. Bindings verified for this brief

| Binding | Value | Verified 2026-11-28 |
|---|---|---|
| Packet | POST30-ODP-1, revision 1, [[Post_PR30_Owner_Decision_Packet]] | SHA-256 of the Git LF bytes on `main` `a926385` = `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c`, equal to [Post_PR30_Packet_Freeze.json](../08_Operations/Test_Evidence/Post_PR30_Packet_Freeze.json) |
| Normative annexes | 9 files listed in the freeze manifest | **9/9 MATCH**; none changed since the freeze checkpoint `53555db` |
| Owner status | All 15 rows | **PROPOSED / UNANSWERED**; `owner_answer: null` |
| Accepted frontend | IMP-WEB-02 V1.1, PR #38 merged at `a926385`; `web/` tree `be5cea2608eb9e23fba8318d3fc2ea94498dfa6c` = candidate `53d0126` | Tree identity checked |
| Companion proposal | [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1) | New; PROPOSED |

Dispositions available to the Owner are the packet's: ACCEPT-DESIGN, REJECT, DEFER, REQUEST-REVISION. Answer each row separately in the packet format (packet, revision, SHA-256, decision ID, disposition and exact option, scope, "Operational / implementation authorization: NONE in this design reply", date). No "approve all".

## 1. Recommended architecture (proposed)

```mermaid
flowchart TB
  subgraph Browser["Browser (untrusted)"]
    UIc["V1.1 pages: server-rendered HTML, minimal client components"]
  end
  subgraph UIS["UI server — Next.js V1.1 (APP-03 SEPARATE-UI-SERVER candidate)"]
    PX["Proxy: method/decoding/size checks, CSP nonce, no-store (optimistic only)"]
    RSC["Server components + server-only service client"]
  end
  subgraph SVC["Read service — Python (APP-01 C), FastAPI candidate (APP-02)"]
    ADM["Admission: strict pre-parse, budgets, rate/concurrency"]
    SES["Session + subject binding (APP-04)"]
    REPO["Read-only repository (P30-U05)"]
    GATE["Final gate + bounded serialization (APP-06)"]
  end
  DB[("PostgreSQL: genuine per-subject LOGIN, RLS, new least-privilege reader")]
  IDP["Identity provider (UNSELECTED)"]
  UIc --> PX --> RSC
  RSC -- "internal network; service credential + opaque session" --> ADM --> SES --> REPO --> DB
  REPO --> GATE --> RSC
  SES -. "server-side proof validation" .-> IDP
```

**In one sentence:** the accepted Next.js V1.1 application stays the browser-facing presentation tier with no authority; a separate private Python read service is the only authentication, authorization and data-access authority; PostgreSQL enforces row security through a genuine per-subject initial LOGIN with a new least-privilege reader capability.

## 2. Trust boundaries

| ID | Boundary | Crossing data | Controls (all future, NOT RUN) |
|---|---|---|---|
| TB-1 | Browser ↔ UI server | Page requests, `__Host-` session cookie, explicit search submissions | TLS, CSP nonce, `form-action 'self'` (live), SameSite=Strict, Origin check, no-store, no private client data (SUS-1 §7–§8) |
| TB-2 | UI server ↔ read service | Opaque session secret, strict request DTO, `request_ref`, language | Internal-only network, service credential (caller identity only), service-side session verification on every call (SUS-1 §3–§4) |
| TB-3 | Read service ↔ PostgreSQL | Read-only queries over the authorized projection | Genuine initial LOGIN per subject, no admin pool, READ ONLY transaction, RLS on, bounded timeouts, dedicated connection per request in the pilot (principal plan) |
| TB-4 | Read service ↔ identity provider | Code exchange, token validation | OIDC authorization code + PKCE S256 as the evaluated candidate; exact provider/library UNSELECTED |
| TB-5 | Build and image pipeline ↔ runtime | Static chunks, images | No private data or secret in any build artifact; runtime-only secret injection (SUS-1 §14) |

## 3. Request and authorization flow

Principal plan steps 1–8 apply unchanged inside the read service. The UI server adds three obligations: forward only the opaque session and the strict DTO (never subject or scope), render only what the service returned, and never stream before the outcome is known (SUS-1 §5, §10). Rejected patterns stay rejected: shared admin connection with app-side filtering; admin connection followed by `SET ROLE` or `SET SESSION AUTHORIZATION`; GUC- or header-only identity; a service login paired with an unauthenticated supplied subject; a privileged fetch followed by filtering in Python.

## 4. Data flow

Reviewed, selected, rights-current canonical fields (after P30-U01, U02, U04) → read-only repository projection (U05) → `Post30CataloguePage.v1` / `Post30Profile.v1` inside `Post30ReadEnvelope.v1` (U06) → server-only view-model mapping in the UI server → HTML. Raw evidence, unselected claims, held items, matching, media bytes and personal records never enter this path. Missing selected data becomes an honest unknown, incomplete or unavailable state; the first live catalogue may have zero items.

## 5. Deployment concept (not deployment authority)

Local, loopback-only, Docker-first, following the existing hardened preview pattern: three services (UI server, read service, PostgreSQL) on separate internal networks, with only the UI server published to `127.0.0.1` (SUS-1 §13). Eventual private hosting is P30-U13 and needs its own exact operations contract and authority. Nothing is built, started or changed by this brief; the running preview is untouched.

## 6. Framework evaluation — FastAPI as the primary candidate

Primary documentation re-read on 2026-11-28 (public pages only; no account, no installation). Earlier research: [Post_PR30_Application_Research.json](../08_Operations/Test_Evidence/Post_PR30_Application_Research.json) (2026-11-17). Items marked † were taken from a fetch tool's summary of a long page rather than verbatim text and must be re-verified against the pinned release before any selection.

| Requirement | Finding (source, 2026-11-28) | Consequence for the contract |
|---|---|---|
| Version and Python support | FastAPI release notes list 0.165.0 (2026-11-18) as newest; 0.162.6 "Drop support for Python 3.10" †; 0.163.1 metadata required Python ≥ 3.11 (2026-11-17 research) | The observed local Python 3.11.9 meets the stated lower bound only. Python 3.11 is now the oldest supported line, so pin both FastAPI and the Python patch release, and plan the next Python move |
| Version policy | FastAPI docs: pin "to the specific latest version that you know works correctly"; do not pin Starlette separately; Pydantic range example `>=2.7.0,<3.0.0` | Exact pins plus a lock file in the future implementation task; no floating versions |
| Compatibility with existing Python code | The repository's matching and validation code is Python (`database.matching_input`, M1/B1 primitives); FastAPI is a Python ASGI framework | Same-language reuse of domain types and validation is possible; the existing `read_profile` admission (`dpt_runtime`) must **not** be reused as application authority (principal plan) |
| Typed request/response validation | Pydantic v2: `extra='forbid'` (default `'ignore'`); `allow_inf_nan` (default `True`); strict mode exists but "looser rules may apply to JSON input", and "date and time types allow strings even in strict mode" | Use `ConfigDict(strict=True, extra='forbid', allow_inf_nan=False)` on every DTO; validate the 20-byte UTC timestamp format by an explicit pattern, not by datetime coercion |
| Malformed input: duplicate keys | Pydantic JSON docs: "If a key is duplicated in a JSON object, the last value is used"; no option to reject duplicates is stated | **Gap.** POST30-READ-1 requires rejecting duplicate keys. A strict pre-parse layer (for example a standard-library parser with a duplicate-rejecting object hook and a NaN/Infinity-rejecting constant hook) must run on the raw bytes before Pydantic |
| Malformed input: depth and node caps | No maximum nesting depth stated for Pydantic JSON parsing | **Gap.** The pre-parse layer enforces nesting ≤ 8 and nodes ≤ 8192 (READ-BUDGET-1) before model validation |
| Body size before parse | Release 0.164.0 "Add configurable request body size limits" † | Promising but unverified; the contract keeps the 8192-byte cap enforced before full read at the ASGI boundary regardless, and tests it (cap−1/cap/cap+1) |
| OpenAPI and versioned DTOs | FastAPI generates OpenAPI from models (framework design; not re-verified today) | The normative contract stays POST30-READ-1 (schema IDs `post30.*.v1`); generated OpenAPI is a derived artifact, checked against the contract, never the source of truth. Public docs endpoints disabled in the private service unless separately approved |
| PostgreSQL driver and transactions | psycopg 3: current release 3.3.9; connection attributes `read_only`, `isolation_level`; "parameters can only be changed if there isn't a transaction already active" | Candidate driver: psycopg 3 (async). Explicit read-only transaction per request; READ COMMITTED READ ONLY as in the principal plan |
| Connection pooling and principal isolation | psycopg_pool creates connections from one fixed `conninfo` per pool; on return an open transaction is committed or rolled back; broken or expired connections are discarded; "The pool doesn't actively check the state of the connections" | Pilot: **dedicated per-request connections**, no pool (principal plan). A later pool only per genuine LOGIN + credential generation, with explicit rollback, a reset callback and isolation tests; never one shared pool |
| Cancellation and timeouts | psycopg: on asyncio `CancelledError` it asks the server to cancel, but "cancelling the Python Task does not guarantee that the operation will not complete"; `cancel_safe(timeout=…)` since 3.2, non-blocking only with libpq ≥ 17; FastAPI 0.162.5/0.162.7 fixed dependency cleanup on cancellation † | Deadline enforcement must not rely on task cancellation alone: server-side `statement_timeout`/`lock_timeout` per transaction, `cancel_safe` with ≤ 1000 ms, and **discard the connection** on any uncertainty (principal plan). Requires libpq ≥ 17 in the image, to be verified |
| Resource and response bounds | Not provided by the framework as a whole | Response size is checked after serialization and before the first byte; no streaming responses; concurrency (2/session, 8 global) and rate (30/60 s/session) enforced in admission |
| Security maintenance | Frequent FastAPI releases (several in November 2026) | Pin, track release notes and advisories, re-run the security suite on every upgrade; an upgrade is its own reviewed change |
| Testing and Docker | Framework supports in-process test clients (design; not re-verified today) | Boundary, negative and lifecycle tests in the future task; Linux container plus Windows development parity both tested |
| Local development and private deployment | ASGI server choice (for example Uvicorn or Hypercorn) is separate from FastAPI | ASGI server, its limits and its version are **UNSELECTED** and part of the exact stack contract |

**Alternatives that address a material requirement:**

| Alternative | Where it is stronger | Where it is weaker | Assessment |
|---|---|---|---|
| Starlette directly | Smaller surface; FastAPI is built on it | No model-driven validation or OpenAPI; more hand-written code for the same strict DTOs | Viable fallback if FastAPI's validation layer adds nothing once the strict pre-parse exists |
| Django | Mature sessions, CSRF, admin | Built around one application database user and an ORM; conflicts with genuine per-subject LOGIN and row security; much larger surface | Not recommended for this boundary |
| Continued CLI (APP01-A) | No new network surface | No web slice | Safe interim while gates are unanswered |

No benchmarking is proposed: the bounds are small and correctness, not throughput, is the risk.

**Unresolved choices (all UNSELECTED):** FastAPI exact version; Pydantic exact version; ASGI server and version; psycopg and libpq versions (libpq ≥ 17 needed for non-blocking cancel); identity provider and OIDC library (or WebAuthn alternative); service-to-service authentication mechanism; container base image; Python patch release; audit storage and retention.

## 7. APP decision matrix (exact IDs and option codes from POST30-ODP-1 r1)

Every row: **Owner status PROPOSED / UNANSWERED. Operational / implementation authorization: NONE.**

### APP-01 — Backend architecture direction

| Field | Content |
|---|---|
| Existing recommendation | `APP01-C-PYTHON-SEPARATE` |
| Proposed for the current project | `APP01-C-PYTHON-SEPARATE` (unchanged) |
| Alternatives | `APP01-A-CLI`; `APP01-B-PYTHON-INTEGRATED`; `APP01-D-TS-BRIDGE` |
| Technical rationale | Reuses the Python domain and validation code; keeps the UI replaceable; the V1.1 frontend can then be the separate UI (APP-03) without any TypeScript port of exact rational matching code |
| Dependencies | Exact future stack, principal, data and transport contracts |
| Risks and limitations | Separation supplies no security by itself; a second runtime adds operations work |
| Effect on merged contracts | None; matches the ADR and packet |
| Exact Owner decision needed | APP-01 disposition, e.g. ACCEPT-DESIGN `APP01-C-PYTHON-SEPARATE` as design direction only |

### APP-02 — Framework evaluation

| Field | Content |
|---|---|
| Existing recommendation | `APP02-EVALUATE-FASTAPI` |
| Proposed | `APP02-EVALUATE-FASTAPI` (unchanged), with the §6 gaps (duplicate keys, depth, NaN, timestamp coercion, cancellation) written into the pinned stack ADR as mandatory mitigations |
| Alternatives | `EVALUATE-OTHER-NAMED-PYTHON-FRAMEWORK` (Starlette is the natural named fallback); `DEFER-BACKEND-SELECTION` |
| Technical rationale | §6: compatible language and validation model; the gaps are closable by a strict pre-parse and explicit connection lifecycle |
| Dependencies | APP-01; exact dependency, provider, driver, security and local-runtime selection |
| Risks and limitations | Rapid release cadence; validation defaults are lax unless configured; † items unverified |
| Effect on merged contracts | None; an evaluation answer selects no version |
| Exact Owner decision needed | APP-02 disposition; acceptance would unlock preparation of a pinned backend/auth/driver ADR only |

### APP-03 — Frontend hosting and UI boundary

| Field | Content |
|---|---|
| Existing recommendation | `APP03-COHOSTED-MINIMAL` |
| Proposed | **`SEPARATE-UI-SERVER(new contract)`**, bound to [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1). This **differs from the packet's recommendation** and is the Owner's stated preference |
| Alternatives | `APP03-COHOSTED-MINIMAL`; `DEFER-UI` |
| Technical rationale | Preserves the accepted V1.1 design, components and bilingual routes; the authority stays entirely in the read service; the UI server has no database path |
| Dependencies | APP-01; APP-02; APP-05; APP-06; APP-07 (packet); plus SUS-1 decisions LR-08, `/notes`, sign-in/settings UI approval |
| Risks and limitations | One more process and network hop; the UI server is inside the session-token confidentiality boundary; the live 404 mechanism is open (SUS-1 §10); Next.js upgrade cadence and experimental APIs |
| Effect on merged contracts | Departs from the ADR note that no dedicated Next.js server is required (it is chosen here, not required); keeps the ADR's "no privileged BFF fallback"; adds UI-server obligations; frozen packet unchanged |
| Exact Owner decision needed | APP-03 disposition with SUS-1 at its exact SHA-256, and acceptance of the trust residual |

### APP-04 — Application principal and authorization model

| Field | Content |
|---|---|
| Existing recommendation | `APP04-PER-SUBJECT-LOGIN-CLEAN` |
| Proposed | `APP04-PER-SUBJECT-LOGIN-CLEAN` (unchanged), including the proposed session profile of the principal plan; the session authority is the read service, never the UI server |
| Alternatives | `SEPARATELY-REVIEWED-ISSUER-AMENDMENT`; `DEFER-APPLICATION-ACCESS` |
| Technical rationale | Only a genuine initial LOGIN aligns with the existing `session_user` row security without reassigning operator-owned data |
| Dependencies | APP-01; APP-02; exact auth proof, provider, binding, grant, credential and new-scope contracts |
| Risks and limitations | Per-subject credential custody and revocation cost; a new reader role and a new migration are needed later; live roles, grants and RLS are NOT REVALIDATED |
| Effect on merged contracts | None |
| Exact Owner decision needed | APP-04 disposition. Optional, separate: authorize a read-only revalidation of current roles, grants and schema contract as evidence (no new authority) |

### APP-05 — Initial application feature scope

| Field | Content |
|---|---|
| Existing recommendation | `APP05-READONLY-CATALOGUE-DETAIL` |
| Proposed | `APP05-READONLY-CATALOGUE-DETAIL` (unchanged), realized on the V1.1 routes `/explore` and `/perfume/<uuid>` in EN and TH (SUS-1 §12) |
| Alternatives | `STATIC-SHELL-ONLY`; `NARROW-ACCEPTED-FIELDS(new contract)`; `DEFER-SLICE` |
| Technical rationale | Text-first catalogue and detail with honest unknowns and image placeholders; independent of matching, media and personal writes |
| Dependencies | DATA-01 to DATA-05; APP-01 to APP-04; APP-06; APP-07 |
| Risks and limitations | No displayable canonical record exists today (43 DEFER / 3 UNKNOWN / 0 ACCEPT field-review slots); the first live catalogue may be empty |
| Effect on merged contracts | ADR route IDs map to V1.1 paths (UI paths are not API endpoints, per the ADR); `/sign-in` and settings are new screens needing UI approval |
| Exact Owner decision needed | APP-05 disposition |

### APP-06 — Request, response and service bounds

| Field | Content |
|---|---|
| Existing recommendation | `APP06-READ-V1-BOUNDS` |
| Proposed | `APP06-READ-V1-BOUNDS` (unchanged), applied at the read service; the UI server adds no retry and no deadline extension, and a 404 is decided before streaming |
| Alternatives | `REVISE-EXACT-DTO-BUDGET(new version)`; `DEFER-TRANSPORT` |
| Technical rationale | Closed DTOs and explicit budgets prevent coercion, unbounded responses and hidden-existence leaks; §6 shows which bounds the framework does not enforce by default |
| Dependencies | APP-04; accepted data projection; exact transport, stack and epoch contract |
| Risks and limitations | Strict limits may hide usable data; the second hop adds latency inside the 5000 ms server deadline only at the service; UI render time is outside it and needs its own measurement |
| Effect on merged contracts | None to POST30-READ-1/-BUDGET-1; SUS-1 adds UI-side rules |
| Exact Owner decision needed | APP-06 disposition binding the full annexes |

### APP-07 — Cache, storage and offline policy

| Field | Content |
|---|---|
| Existing recommendation | `APP07-NOSTORE-NOOFFLINE` |
| Proposed | `APP07-NOSTORE-NOOFFLINE` (unchanged), made concrete for Next.js by SUS-1 §8 (request-time rendering, `no-store` fetch, no static params or data cache, no private prefetch, no service worker) |
| Alternatives | `SEPARATE-EXACT-CACHE-PROPOSAL`; `DEFER-APPLICATION` |
| Technical rationale | Next.js prerenders a static route and fetches once at build unless the route is request-time; headers alone do not configure framework caches |
| Dependencies | APP-04; APP-06; exact framework, server, client and audit policy |
| Risks and limitations | Delivered bytes and screenshots cannot be recalled; back/forward cache behaviour with `no-store` needs validation |
| Effect on merged contracts | None |
| Exact Owner decision needed | APP-07 disposition |

## 8. Existing contract traceability

| Element of this brief | Merged source it follows | Change |
|---|---|---|
| Python separate backend | Packet APP-01; ADR "Four alternatives" | None |
| FastAPI as candidate | Packet APP-02; ADR research table | Adds 2026-11-28 findings and mitigations |
| Next.js V1.1 as separate UI | Packet APP-03 alternative; IMP-WEB-02 next-slice packet §7 | New contract SUS-1 (PROPOSED) |
| Genuine per-subject LOGIN, new reader role | Principal plan; packet APP-04 | None |
| Catalogue/detail scope | ADR "Smallest useful scope"; packet APP-05 | Route mapping to V1.1 paths |
| Transport and budgets | ADR POST30-READ-1/-BUDGET-1; packet APP-06 | UI-side obligations in SUS-1 |
| No-store/no-offline | ADR cache paragraph; principal plan; packet APP-07 | Next.js-specific rules in SUS-1 |
| Unit order U03 → U05 → U06 → U07 with U01, U02, U04 | [[Post_PR30_Dependency_and_Gate_Map]] | None |
| U01 security gate | DPT-GATE-012 (r14 PROPOSED) | None |

## 9. Minimal dependency-aware implementation sequence (no task allocated)

Packet-local aliases only; each step still needs its accepted exact contract, Owner task authorization, isolated branch, tests, independent review, Draft PR and Human Merge.

| Step | Unit | Prerequisites (from the merged map) | Can start preparation now? |
|---|---|---|---|
| 0 | Owner answers to APP-01 to APP-07 (this brief); optional read-only DB revalidation | None | Owner action |
| 1 | P30-U03 principal and least-privilege contract | APP-01, APP-02, APP-04, APP-07 answers. **No U01 dependency** | Contract preparation yes; implementation needs its exact accepted contract and separate authority |
| 2 | P30-U01 human field review | G-IND for r14, Q-F, then BatchA (which contains DATA-01, DATA-04 and SEQ-01) | No: r14 independent review is pending |
| 3 | P30-U02 identity and edition mapping | U01; DATA-02, DATA-03, DATA-05 | Option evidence can be prepared; nothing answered |
| 4 | P30-U04 bounded transition of reviewed claims | **U01, U02 and U03** | No |
| 5 | P30-U05 read-only repository | **U03 and U04** | No |
| 6 | P30-U06 strict read service (FastAPI candidate) | **U05**; exact pinned stack ADR | No |
| 7 | P30-U07 live UI binding of V1.1 via SUS-1 | **U06**; APP-03 answer; LR-08 decision | No. An owned-mock adaptation subtask (service-client seam against synthetic contract fixtures, `/sign-in` screen, live-mode switch) could run earlier only after its own exact UI task approval, with fixtures only |

## 10. Required future acceptance tests

All **SPECIFIED / NOT RUN**: P30-SEC-01 to P30-SEC-17 (principal plan); APP03-T01 to APP03-T18 (SUS-1 §15); and for the framework: strict pre-parse cap−1/cap/cap+1 for body, depth and nodes; duplicate-key, NaN/Infinity, boolean-as-integer, numeric-string and timestamp-format rejection before any DB work; response-size check before the first byte; cancellation at acquire, query, decode, serialize and final gate with ≤ 1000 ms cleanup or connection discard; no pool reuse across LOGINs; Windows development and Linux container parity.

## 11. Open security and data prerequisites

| Prerequisite | State |
|---|---|
| P30-U01 r14 security contract | PROPOSED; G-IND NOT SATISFIED; Q-F PENDING; CONTRACT, BatchA, BatchB, Q-H NOT AUTHORIZED; 0 of 169 specifications run |
| Field dispositions | **43 DEFER / 3 UNKNOWN / 0 ACCEPT** — 46 field-review slots, not a count of canonical perfumes. Nothing promoted, no hold released, no field selected, nothing inferred |
| Existing `dpt_runtime` role and `read_profile` | Not acceptable application credentials or authority |
| DATA-01, DATA-04, SEQ-01 | Stay inside the U01 BatchA gate (Contract r14 §7 step A2). **Discrepancy noted:** the IMP-WEB-02 next-slice packet's suggested order (step 2) lists SEQ-01 and DATA-01 to DATA-05 together; for DATA-01, DATA-04 and SEQ-01 the U01 gate governs |
| Data decisions that can be prepared in parallel (not answered) | DATA-02 (identity and edition evidence per record), DATA-03 (selected-use gate wording and rights evidence inventory), DATA-05 (hold and proposal versioning inventory) |
| MEDIA-01, MEDIA-02 | Outside the first slice (text placeholders) |
| Live DB, roles, grants, RLS | NOT REVALIDATED |
| Publishing identity | `AGENT_CREDENTIAL_REQUIRED` |

## 12. What this brief does not do

It answers no decision, allocates no task ID, installs nothing, creates no dependency manifest or backend project, writes no runtime code, opens no database connection, changes no role, grant, schema, Docker resource or frontend source, binds no real data, and acquires no source or image.
