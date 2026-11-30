---
id: POST30-U03-CONTRACT-1
revision: 3
supersedes_candidate: "POST30-U03-CONTRACT-1 revision 2, SHA-256 6fbcfa74db479ea1519d1f3ccbca192d41f949d6fee9824399e1c770820cdbe3 (file Post_PR30_U03_Application_Principal_Contract_r2.md, kept unchanged); revision 1, SHA-256 c0bcfe72c766841b5e8d52dd18ddc69638f69c6403ae10be62041cbff22736e8 (file Post_PR30_U03_Application_Principal_Contract.md, kept unchanged)"
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-11-30
timezone: Asia/Bangkok
tags: [doomparfum, application, p30-u03, principal, authorization, security, keycloak, s4-review, public-safe]
source_of_truth: "../../README.md"
---

# P30-U03 — Genuine application principal and least-privilege boundary: contract POST30-U03-CONTRACT-1, revision 3 (PROPOSED)

> [!WARNING]
> **PROPOSED contract for review. Implementation NOT AUTHORIZED.** Revision 3 is the bounded DPT-PLAN-011 S5 remediation of the S4 application-contract review (performed by Codex on 2026-11-30; review verdict for revision 2: **BLOCKED**; provenance limits and the unverified integrity of the report are recorded in the S5 report). It addresses **S4-01** (the reservation primitive; the actual publication boundary is U06's), **S4-02** (publication records), **S4-03** (effective PostgreSQL privileges), **S4-04** (restart-safe credential rotation), **S4-07** (back-channel deadline), **S4-08** (admission and rate limits), **S4-09** (audit custody) and **S4-10** (static inventory precision), and records the Owner's S5 directions (E2, E6, E7, D-PUBLIC, D-WIN, D-S2S, D-HTTP) as design directions, not acceptance. It reports one **unresolved least-privilege conflict** (§7.6) that blocks live provisioning, not disposable implementation. Revisions 1 and 2 stay unchanged in their own files. P30-U03 has no U01 prerequisite. This contract allocates no global task ID, creates no branch, installs nothing, connects to no database, and creates no role, credential, grant, schema, migration, certificate or account. Live database state is **NOT REVALIDATED**; every database statement is from static reading at `main` `a926385`. Every test is **SPECIFIED / NOT RUN**. **Operational / implementation authorization: NONE.**

Revision 1 prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`; revisions 2 (S4) and 3 (S5, 2026-11-30) by Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`, which is not independent of either. Normative inputs: the pinned [[Post_PR30_Principal_and_Authorization_Plan]] (accepted as design by APP-04), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1 and POST30-READ-BUDGET-1, accepted as design by APP-06), APP-07 no-store/no-offline, [[Post_PR30_Backend_Stack_ADR_r3]] (PROPOSED) and [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r4]] §4A, §4B and §11 (PROPOSED; APP-03 not accepted). Every authentication and session requirement U03 consumes from SUS-1 is restated or referenced here; U03 does not depend on APP-03 being accepted, nor on U06 or U07 being implemented. Where this contract and a frozen annex differ, the frozen annex governs.

## 1. Exact proposed scope

U03 delivers the **principal and session boundary of the read service**, and the **database role boundary** that a later repository (U05) uses. In detail:

1. **Authentication transaction and session authority** in the read service: the OIDC authorization-code + PKCE S256 transaction (SUS-1 r4 §4A AT-01 to AT-19, including the final compare-and-issue) with the proof-validation profile (SUS-1 r4 §4B PV-01 to PV-26) against the Keycloak candidate, session issuance, verification, rotation, idle and absolute expiry, generation and revocation, all in service memory for the single-instance pilot; and the **authorization and reservation primitive** that a future U06 final gate consumes (§5B), with publication records (§5C). *(r2; r3: S4-01, S4-02)*
2. **Subject binding**: an Owner-approved, versioned, server-only binding from (issuer, subject) to application actor, PostgreSQL LOGIN, credential reference and allowed scope references. No auto-enrolment.
3. **Genuine-LOGIN connection broker**: one dedicated physical connection per request, opened with the bound LOGIN's own credential; admission checks of that connection's identity and attributes; transaction setup; cleanup and discard.
4. **U03-owned admission controls**: the session and identity part of request admission, the per-session (2) and global (8) in-flight limits, the session-scoped rate limit (30 per 60 s), and the session/generation recheck used by the final gate.
5. **Database role boundary (a new migration, written in the implementation task)**: a new NOLOGIN group role for application reading that inherits none of the existing roles, with **no table, view or column privileges**. Per-subject LOGIN roles are members of that group only. Its **complete effective-privilege manifest** is §7.6 *(r2)*. Data-reading grants and policies belong to U05.
6. **Provisioning procedure (documented, operator-run, separately authorized)**: creation of the per-subject LOGIN, its credential, its `dpt.users` row and a clean application-private scope.

## 2. Explicit non-goals

- No catalogue, detail or search query, projection view or DTO (U05, U06). No grant on any `dpt` table, view or column. With U03 alone, an application LOGIN can read **zero rows**, by design.
- No HTTP read endpoint beyond the two authentication operations, session end and a session-status check that returns no private data. No UI change (U07).
- No change to migrations 001–008, to existing roles, grants, policies or functions, or to existing `dpt.users` rows or operator-owned scopes and history.
- No pool (dedicated connections only); no multi-instance session authority; no Redis or other new store.
- No data transition, field acceptance, hold release or real data binding; no matching; no media.
- No deployment, no external account, no certificate generation.

## 3. Proposed allowed files and code surfaces (for the later implementation task)

| Surface | Proposed path (indicative; exact list fixed at implementation authorization) | Notes |
|---|---|---|
| Service package | `service/` (new top-level directory): `service/principal/` (transaction, session, binding, broker, admission), `service/app.py` (ASGI app with only the U03 routes), `service/config.py` | No import of `web/`; no import of the operator tooling's write paths |
| Tests | `service/tests/` (unit, negative and disposable-database integration tests) | Disposable database only |
| Migration | `database/migrations/009_application_principal.sql` (new file) | Only the role boundary of §7.3; never edits 001–008 |
| Provisioning runbook and scripts | `service/provisioning/` (operator-run; no secret in the repository) | Executed only under a separate operational authorization |
| Dependency manifest and lock | `service/pyproject.toml` and a lock file pinned to the accepted stack ADR | Created only in the implementation task |
| Container | `service/Dockerfile`; a Compose fragment separate from `web/compose.yaml` | The existing preview and its Compose file stay unchanged |
| Records | The task's canonical note, reports, summaries and logs in `Structure DB Obsidian/` | — |

`web/`, `matching_math/`, the ETL and image tooling, and existing database code are outside the allowed surface.

## 4. Prerequisites before U03 implementation can be authorized

| # | Prerequisite | State |
|---|---|---|
| PR-1 | Owner design acceptance of APP-01, APP-02, APP-04, APP-07 | **Done** (register revision 1) |
| PR-2 | Owner acceptance of the exact stack (POST30-STACK-ADR-1 **revision 2**) | Open (directions ST-D1 to ST-D7 recorded, register revision 2) |
| PR-3 | Owner acceptance of this contract revision, including the §14 exact values | Open (directions U03-D1 to U03-D9 recorded) |
| PR-4 | *(r2)* Identity provider: direction **self-hosted OIDC, Keycloak** recorded; the provider items the contract depends on (stack ADR r3 KC-D1, KC-D3, KC-D4: register D-KC-A) accepted. The infrastructure items KC-D2, KC-D5 to KC-D7 (D-KC-C) are needed only before a real Keycloak instance is created | Open |
| PR-5 | A separate Owner implementation authorization: task ID, branch, allowed files, disposable-database and container permission (template §13) | Open |
| PR-6 | For provisioning (separately from implementation): operational authorization to create the LOGIN, credential, `dpt.users` row and private scope on the target database | Open |
| PR-7 | *(r2)* **Required** before PR-6 (direction U03-D9): an authorized read-only revalidation of the live roles, memberships, grants, policies, ownership, default privileges and authentication configuration (§7.5, §7.6). This revision does **not** authorize it | Open |
| PR-8 | *(new in r2)* Before PR-6 and any live integration: the DoomParfum PostgreSQL server at ≥ 16.16 (last recorded 16.15; stack ADR r3 §4.9), upgraded and revalidated under its own operational authorization | Open |

Not prerequisites for U03: P30-U01 (r14 review), DATA rows, APP-03 acceptance (U03's service is reachable only through the UI server once U07 exists; U03 tests call the service directly in a disposable environment). Not a prerequisite for disposable U03 implementation either: PR-6, PR-7 and PR-8, which concern the live database only.

## 5. Principal and authorization boundary

| Element | Contract |
|---|---|
| Trusted authentication proof | *(r2)* An ID token obtained by the service itself from the pinned Keycloak token endpoint through the authorization-code flow with PKCE S256, accepted only under SUS-1 r4 §4B PV-01 to PV-26 *(r3: including strict parsing at every provider boundary and the 4096-byte encoded-proof limit, S4-06)*: `max_age=300` requested; `auth_time` required, integer, ≤ 300 s old, not in the future beyond 30 s, not after `iat`; `iat`, `exp`, `nbf` (if present) checked with the 30 s tolerance only in the frozen direction; one allowed signing algorithm passed explicitly to the library; `none`, HMAC and unknown keys refused; header and payload token types checked; `iss` (authorization response and ID token) byte-equal to the pinned issuer; `aud` exactly the client; `azp` (if present) the client; `nonce`; `at_hash` if present. Bound to the initiating browser by the transaction of SUS-1 r4 §4A, and issued only by its final compare-and-issue (AT-16 to AT-19, S4-05). The access token is never proof. Browser-supplied identity fields are never trusted. Reconciled with the principal annex: proof age ≤ 5 minutes, clock tolerance ≤ 30 s for provider proof only, flow/`state`/`nonce` ≤ 5 minutes and single use, "token type, signature/issuer/audience/authorized-party checks, exp/nbf/iat/auth_time policy" |
| Immutable subject identity | The pair (pinned issuer, provider `sub`). E-mail, name and other mutable claims are never identity and never used for account linking |
| Subject → application actor binding | A versioned, Owner-approved binding record, server-only and runtime-mounted: issuer, subject, application actor reference, LOGIN name, credential reference, credential generation, allowed scope references, binding version. A subject with no binding is refused with the fixed failure; no auto-enrolment |
| Genuine initial PostgreSQL LOGIN | One NOLOGIN-group member LOGIN per approved subject. Its name is an opaque identifier (for example `dpta_` plus random base32), never derived from the provider subject or an e-mail, and equals the `dpt.users.auth_subject` text, so `dpt_guard.principal_id()` (which matches `auth_subject` to `session_user`) resolves it |
| Credential custody | *(r2; direction U03-D3)* A SCRAM-SHA-256 password of ≥ 32 random bytes per LOGIN, stored only as a runtime-mounted secret file readable by the service user; never in the repository, image, environment dump or log. Transport *(direction U03-D4)*: TLS with `sslmode=verify-full` against the local CA, so the server's identity is verified before the password exchange; the `pg_hba` rule for application LOGINs is `hostssl … scram-sha-256` on the internal network only (live rule NOT REVALIDATED) |
| Credential rotation | *(r2: corrected; U03-IR-02)* Revision 1 said "connections are per request, so no old-credential connection survives". That is **wrong**: in PostgreSQL, changing a role's password or setting `NOLOGIN` affects only **new** authentications; sessions already authenticated keep running. Rotation is therefore the ordered lifecycle of §5A, with outstanding leases tracked and drained or discarded before admission is re-enabled, and *(r3, S4-04)* with restart-safe, operator-controlled binding activation |
| Clean private scope | A new `user_private` access scope owned by the new application user, created by provisioning. Existing operator-owned scopes, rows and history are never reassigned; intake of reviewed data into this scope is a later, separately approved unit (U04) |
| Minimum application permissions | *(r2; direction U03-D6)* The group role `dpt_catalogue_reader` of §7.3, whose **complete effective** privileges, including those inherited from `PUBLIC` and PostgreSQL defaults, are the manifest of §7.6. Direct grants are only `USAGE ON SCHEMA dpt_guard` and `EXECUTE ON FUNCTION dpt_guard.principal_id()`, and only if the session-status check needs them; no table, view, column or other function privilege in U03 |
| Session issuance, expiry, generation, revocation | Principal-plan profile: 32-byte random secret, `__Host-` cookie, SameSite=Strict; verifier (SHA-256 of the secret) stored server-side; 15 min idle, 8 h absolute, no extension past absolute; rotation on authentication; ≤ 3 active sessions per subject; generation counter incremented on end, revocation, privilege or binding change; one atomic update at the authority |
| Authorization before lookup | U03 supplies a reconstructed `RequestContext.v1` (actor, LOGIN, allowed scopes, session generation, policy version) and a connection that is the genuine LOGIN. Every data authorization (scope, object, field, use, rights) is the repository's duty (U05) and the database's (RLS), applied inside the query before filter, sort, page or count |
| Final authorization recheck | *(r3: S4-01)* U03 provides the **authorization and reservation primitive** of §5B (authorization decision, reservation with expiry, logical commit, emission through an explicitly **synthetic** enqueue interface, the `REVOKING` state and revocation barrier) and the publication records of §5C. It coordinates generation, binding version, credential generation, expiry and cancellation. It does **not** prove ASGI publication, transport acceptance or browser receipt; U06 must demonstrate the actual bounded enqueue (SUS-1 r4 §11, BLOCKED / NOT DEMONSTRATED). The 100 ms bound is never a grace period |
| Connection acquisition and cleanup | Dedicated physical connection per request; acquisition ≤ 500 ms; on open, the admission checks of §7.4; READ COMMITTED READ ONLY with `SET LOCAL` statement (≤ 3000 ms, capped by the remaining deadline), lock (≤ 1000 ms) and idle-in-transaction (≤ 2000 ms) timeouts and `row_security = on`; total deadline 5000 ms; afterwards rollback and close. On cancellation, timeout, disconnect or logout: `cancel_safe` with ≤ 1000 ms, then close; on any uncertainty, discard. Never reused, never pooled, never shared across subjects. *(r2)* Four states are distinguished and recorded per lease: **cancellation requested** (`cancel_safe` sent), **cancellation acknowledged** (the server reported the query cancelled or the call returned), **physical close** (the client closed its socket), and **confirmed backend termination** (the backend process is known to be gone). The first three are achieved by the client. The fourth needs a server-side action: PostgreSQL lets a role cancel or terminate backends **of its own role** (`pg_cancel_backend`/`pg_terminate_backend` are executable by `PUBLIC` by default and check role membership, and a role is a member of itself) and shows its own role's sessions in `pg_stat_activity`; signalling or inspecting **other** roles' backends needs `pg_signal_backend` or `pg_read_all_stats`, which the application LOGIN must never hold (§7.6). *(r3; direction E7)* The service does **not** use that same-role path: confirmed termination is an **operator** action (T2), and the application LOGIN gains no database-administration or general backend-termination authority |
| Safe failure | Fixed `Post30SafeError.v1` codes only; no SQLSTATE, constraint name, role name, LOGIN, subject or stack trace reaches the response or an unrestricted log. An admission check failure on a connection yields `temporarily_unavailable` and stops further connections for that LOGIN until an operator clears it |
| Audit and sensitive data | Only the principal plan's safe fields: opaque request correlation, server-only pseudonymous actor reference, operation class, gate result, policy version, bounded timestamp. Never tokens, cookies, codes, `state`, `nonce`, PKCE verifiers, transaction handles, `session_state`, credentials, query text or concealed identifiers. *(r2; direction U03-D7)* *(r3; direction E6, S4-09)* A bounded **in-memory ring only** (§5D); never written to stdout, stderr, container logs, files or telemetry; no persistent audit store |

**Retained prohibitions (unchanged, all enforced by tests in §9):** no shared administrator connection; no privileged fetch followed by application-side filtering; no `SET ROLE`, `SET SESSION AUTHORIZATION`, GUC-only identity or unauthenticated supplied subject as a substitute for a genuine LOGIN; no reassignment of operator-owned history; no cross-subject credential or connection reuse; no direct frontend database access. *(r2)* Keycloak roles, groups, e-mail addresses and other claims never become database authority or a binding input (stack ADR r3 §7.3); the test-only identity provider of §14 never exists in a runtime build.

### 5A. Credential rotation, active connections and restart-safe activation (new in r2; corrected in r3: U03-IR-02, S4-04)

**Lease tracking.** The service records every outstanding database lease in the session authority: lease ID, session, LOGIN, credential generation, physical-connection identity (the backend process ID reported at open, used only for operator correlation), state (`OPEN`, `CANCEL_REQUESTED`, `CANCEL_ACKED`, `CLOSED`, `DISCARDED`) and timestamps. A lease leaves the table only after `CLOSED` or `DISCARDED`. Lease state is in memory and is lost on restart; nothing below depends on it surviving.

**Binding activation model (new in r3).** The service never decides by itself that a binding may be used, and never infers a completed rotation from the presence of a mounted secret. Each binding has an **activation record** that only the operator writes, mounted read-only into the service, versioned, and holding: record version, binding version, LOGIN name, credential generation, state (`ACTIVE` or `DISABLED`) and, for `ACTIVE`, a **recovery marker**: the operator's evidence reference for the last completed rotation or recovery (R4 zero-backend record, R7 old-secret refusal record) and its time. Each credential secret file is named by its credential generation. At start-up and on every reload, a binding is admissible **only if** its activation record is `ACTIVE` with a recovery marker, and the record's binding version and credential generation equal the binding record's and the mounted secret file's. Any mismatch, a missing or malformed record, a missing marker, or a missing secret leaves the binding **disabled** (fail closed). No session, lease or rotation state is persisted: a restart ends every session and drops every lease, and admissibility depends only on the operator's activation record. (Exact record format and mount path: §14 E18.)

| Step | Action | Authority | Completion evidence |
|---|---|---|---|
| R1 | **Disable the binding**: the operator writes a new activation record `DISABLED` (version + 1) and signals a reload; the service refuses new admissions for the binding immediately, and after any restart because the record says `DISABLED` | Operator, then service | Record version; service reports the binding disabled |
| R2 | **Revoke the affected sessions** through the revocation barrier (§5B), so no response emission follows | Service | Sessions revoked; generations incremented |
| R3 | **Cancel active work**: `cancel_safe` (≤ 1000 ms) for every `OPEN` lease of that LOGIN | Service | Each lease `CANCEL_ACKED`, or timed out |
| R4 | **Close or discard** every lease's connection. Then the **operator** (T2) confirms in `pg_stat_activity` that no backend of that LOGIN remains and terminates any that does, with operator privileges, under a separately authorized procedure. This step is mandatory whenever a cancellation timed out, a close is unconfirmed, or the service restarted or crashed at any point after R1 (backends of a dead service process can outlive it until their statements end) | Service (close); operator (T2) | Zero backends of the LOGIN; termination record |
| R5 | **Rotate the database credential** (`ALTER ROLE … PASSWORD …`, SCRAM-SHA-256) | Operator, separate authority | Operator record |
| R6 | **Mount the new secret** file named by generation n + 1 and update the binding record (new binding version, credential generation n + 1) | Operator | Files present; generations consistent |
| R7 | **Verify the old credential cannot authenticate**: a probe with the old secret is refused by the server | Operator | Refusal record |
| R8 | **Re-enable**: the operator writes an activation record `ACTIVE` for generation n + 1 with a recovery marker referencing the R4 and R7 evidence, and signals a reload; the service admits only if every version matches | Operator, then service | Binding admissible; first admission uses generation n + 1 |

**Restart or crash at each boundary.**

| Restart or crash point | State at start-up | Result |
|---|---|---|
| Before R1 is written | Old record `ACTIVE`, old secret | Admissible as before; rotation has not begun |
| After R1, during R2 to R4 | Record `DISABLED` | Not admissible; sessions and leases gone; R4 operator confirmation still required before R8 |
| After R5, before R6 | Record `DISABLED`; old secret (now refused by the server) | Not admissible |
| During R6 (secret and binding record out of step) | Generation mismatch | Not admissible |
| After R6 or R7, before R8 | Record `DISABLED` | Not admissible until the operator writes `ACTIVE` with a marker |
| After R8 | Record `ACTIVE` n + 1 with marker | Admissible only if the mounted secret and the binding record are both n + 1; a stale remount of generation n is a mismatch and fails closed |
| Any point with cancellation uncertainty | — | No `ACTIVE` record may be written without the R4 zero-backend evidence |

**Publication safety.** A response prepared under the old credential generation can never be emitted after the revocation commits, because R2 uses the barrier and the commit compares the credential generation (§5B). This holds even if R3 or R4 is slow.

**Failure and recovery.** If any step does not complete, the binding stays disabled; recovery repeats from the failed step; the operator may set the LOGIN `NOLOGIN` meanwhile (this blocks new authentications only; existing backends still need R4). There is never a partial re-enable.

**No cross-subject interruption.** Every step is scoped to one binding and LOGIN; other subjects' sessions, leases and connections are untouched.

No operator procedure is executed or authorized by this contract.

### 5B. Authorization and reservation primitive (new in r2; corrected in r3: S4-01)

**Boundary statement.** U03 implements and tests a reusable primitive that coordinates generation, binding version, credential generation, expiry and cancellation with an **explicitly synthetic enqueue** interface: a synchronous test emitter that records what it is given. The primitive proves that coordination; it does **not** prove ASGI publication, transport acceptance or browser receipt. U06 binds the emitter to the actual ASGI handoff and must demonstrate it (SUS-1 r4 §11: BLOCKED / NOT DEMONSTRATED). No in-memory state is called "published".

**Lease states.** `ADMITTED → AUTHORIZED → RESERVED → COMMITTED → EMITTED`, or a terminal `REFUSED`, `EXPIRED`, `CANCELLED` or `ABORTED`.

| Operation | Contract (each is one non-yielding step on the event-loop thread unless stated) |
|---|---|
| `admit(session) → lease` | Session active and not `REVOKING`; binding admissible (§5A); in-flight and rate limits respected (§6A); records `g_req`, binding version, credential generation; lease `ADMITTED` |
| `authorize(lease)` | Records the authorization decision (PB-1) with the session's absolute-expiry instant; `AUTHORIZED` |
| `reserve(lease, epochs, recheck_end)` | Records caller-supplied epoch tokens (U06 rights/selection; synthetic in U03) and the **reservation expiry** = min(`recheck_end` + 100 ms, request deadline, session absolute expiry, any supplied rights or selection deadline); `RESERVED` |
| `commit(lease)` | Session active and not `REVOKING`; generation = `g_req`; binding version and credential generation unchanged; every epoch token equal to the authority's current value; now ≤ reservation expiry; not cancelled → `COMMITTED`; otherwise `REFUSED` or `EXPIRED`. This is the logical commit (PB-3), **not** publication |
| `emit_start(lease, emitter)`, `emit_body(lease, emitter)` | Lease `COMMITTED` and now ≤ reservation expiry → call the emitter synchronously with the start or the body (≤ 131072 bytes) → after the body, `EMITTED`. If expired before the start: `EXPIRED`, nothing emitted; between start and body: `ABORTED`, no body. In U03 the emitter is synthetic |
| `revoke(session or binding, reason)` | Step 1 (non-yielding): `REVOKING`; refuse and cancel every lease not yet `COMMITTED`. Step 2 (awaits a condition, **holds no lock**): until every `COMMITTED` lease of the scope is `EMITTED` or `ABORTED` (a timer forces `ABORTED` at reservation expiry) and every publication confirmation deadline of the scope (§5C) has passed. Step 3 (non-yielding): commit the state change and generation + 1 |
| `cancel(lease)` | Sets the cancellation flag; a later `commit` refuses |
| Cleanup | Database-lease cleanup (§5A) and primitive-record removal happen on every terminal state; publication records are separate (§5C) |
| Threads | Worker threads (for example the back-channel client, §6B) never touch session state; they post results to the event loop, which matches them against live attempts |
| Single instance | One process only; start-up refuses more than one worker. A multi-instance authority is **BLOCKED** pending its own contract |
| Not in U03 | Rights and selection re-evaluation content and epochs, catalogue publication, cursors (U05, U06); the actual ASGI handoff (U06); UI placement of confirmation (U07) |

**Deterministic negative controls (U03-T30 to U03-T32).** On a controllable monotonic clock: commit at `recheck_end` + 99 ms and + 100 ms permitted, + 101 ms refused; after `reserve` and before the synthetic `emit_start`: revocation, binding-version change, credential-generation change, session absolute expiry, rights deadline and cancellation each prevent any emission; between `emit_start` and `emit_body`: expiry yields `ABORTED` with no body; a revocation arriving after `commit` does not commit until the synthetic emission finished or aborted; another session's operations proceed during the barrier wait (no lock held).

### 5C. Publication records (new in r3: S4-02, service side)

| ID | Rule |
|---|---|
| PH-1 | **Issue.** When an `ok` response reaches `EMITTED` (synthetic in U03, real in U06), the authority creates a publication record and a handle of 32 random bytes (base64url, 43 characters). It stores only the handle's SHA-256 verifier with: session, request (lease) ID, `g_req`, binding version, credential generation, issue time, expiry, state (`ISSUED`, `CONFIRMED`, `SPENT`, `EXPIRED`) |
| PH-2 | **Carriage.** The handle travels as **internal transport metadata** of the service → UI hop (the exact header name is a U06 binding; candidate `DPT-Publication-Handle`), never as a field of the frozen `Post30ReadEnvelope.v1`, never in any browser payload or log. If a reviewer rules that no service → UI datum may travel outside the envelope, a new envelope version (frozen amendment) is required (SUS-1 r4 §20 N-6) |
| PH-3 | **Expiry.** min(issue time + 2000 ms, request deadline) (§14 E15) |
| PH-4 | **Capacity.** ≤ 16 outstanding records in total and ≤ 4 per session; at capacity the `commit` is refused (`temporarily_unavailable`), never an untracked response |
| PH-5 | **Single-use atomic confirmation.** In one non-yielding step: the verifier matches an `ISSUED`, unexpired record; the presenting session's verifier equals the record's session; the session is active, not `REVOKING`, with unchanged generation, binding version and credential generation → `CONFIRMED` with a confirmation deadline of now + Δ_UI (§14 E15); otherwise refused and the record becomes `SPENT` |
| PH-6 | **Wrong session and replay.** A handle presented with another session, or a second time, is refused |
| PH-7 | **Independent of the database lease.** Confirmation works after the request's database lease has been cleaned up; lease cleanup never deletes publication records, and records never keep a connection open |
| PH-8 | **Abandonment and cleanup.** Unconfirmed records are purged at expiry, confirmed ones after their confirmation deadline; purging runs on access and at least every second; a restart drops all records (the UI then renders `authentication_required`) |
| PH-9 | **Not authority.** A handle alone grants nothing and returns no data; confirmation requires the session secret, the service credential and the P1 channel |

Actual transport of the handle (U06) and its consumption in the pages (U07, UP-G1) remain later work.

### 5D. Audit custody and operational diagnostics (new in r3: S4-09; direction E6)

| ID | Rule |
|---|---|
| AU-1 | **Ring.** Audit events live only in a bounded in-memory ring of ≤ 10000 records of ≤ 512 bytes, holding only the principal plan's safe fields (opaque request correlation, server-only pseudonymous actor reference, operation class, gate result, policy version, bounded timestamp) |
| AU-2 | **Overflow.** The oldest record is overwritten; an in-memory overflow counter is incremented |
| AU-3 | **Restart.** The ring and the counter are lost on restart; stated, not hidden |
| AU-4 | **Access.** No network endpoint and no file in U03; the ring is read only through in-process test interfaces. Any operator access tool is a separately reviewed future item |
| AU-5 | **No emission.** Audit records are never written to stdout, stderr, files, container logs or telemetry. No persistent audit policy is accepted |
| DG-1 | **Diagnostics are separate.** A sanitized stream to stderr carries only process lifecycle events, configuration-validation outcomes (no values), health state and aggregate counters. It never carries per-request, per-session, per-actor or `request_ref` values, so it cannot become an indirect audit stream |
| DG-2 | **Rate.** One line per lifecycle event; aggregate counters at most every 60 seconds |
| DG-3 | **Framework loggers.** Uvicorn, FastAPI, psycopg, Authlib and the standard-library HTTP client log only through the DG filter; tracebacks are not emitted (exception class only); the Uvicorn access log is off |
| DG-4 | **Container runtime.** Diagnostics may be retained by the container runtime only under a log-driver policy (driver, maximum size, maximum files) fixed at implementation and inspected by test; tests inspect the container log configuration and the host's persisted log files, not only application code (U03-T39) |

## 6. Request and resource bounds: what belongs to U03, U05 and U06

All values are the accepted POST30-READ-1 and POST30-READ-BUDGET-1 values; none is changed.

| Requirement | U03 | U05 | U06 |
|---|---|---|---|
| Session cookie and proof size ≤ 4096 B; request target ≤ 2048 B; headers ≤ 16384 B — rejected before any work | **Owns** (admission of every request, including authentication routes) | — | Reuses |
| Authentication-route bodies and parameters: exact closed set, size caps, no unknown parameters | **Owns** | — | — |
| Read request body ≤ 8192 B before full parse; no compressed body; `application/json` only | Provides the shared strict parser (below) | — | **Owns** for read operations |
| Strict parser: raw byte cap; a bounded pre-scan for nesting depth ≤ 8 and nodes ≤ 8192 **before** parsing; duplicate-key rejection; non-finite number rejection (NaN, ±Infinity); strict types (no coercion, no boolean as integer, no numeric strings); exact `YYYY-MM-DDTHH:MM:SSZ` timestamp grammar; unknown-key rejection (`extra='forbid'`); invalid UTF-8, NUL and surrogate rejection; safe bounded error output | **Owns the shared component**, and uses it for the authentication and session routes | — | Uses it for read DTOs |
| Per-session in-flight ≤ 2, global ≤ 8, 30 reads per 60 s per session, rejected before object lookup | **Owns** (admission state lives with the session authority) | — | Applies per operation |
| Failed-authentication rate ≤ 5 per subject-independent admission key per 60 s; transaction caps | **Owns** | — | — |
| Deadline 5000 ms, acquisition 500 ms, statement/lock/idle limits, cancellation ≤ 1000 ms | **Owns** the connection broker part | Uses the connection inside the deadline | Owns the end-to-end request deadline |
| Authorization before lookup, count, filter, page; uniform `unavailable` | Provides context and genuine LOGIN | **Owns** the queries | Owns the response uniformity |
| Response caps (65536 / 131072 / 512 / 4096 B) checked before the first byte; no streaming, no compression | Owns the 4096 B auth/session public response cap | — | **Owns** for reads |
| Cursor binding, lifetime 60 s, ≤ 128 per session | Supplies session and generation binding | Supplies selection snapshot | **Owns** |
| Final gate ≤ 100 ms before enqueue | Supplies the session/generation recheck | Supplies selection and rights recheck | **Owns** |
| No-store and no persistent private cache (APP-07) | Applies to its own responses | — | Applies to reads |

### 6A. Admission and rate-limit semantics (new in r3: S4-08; direction E2)

| ID | Rule |
|---|---|
| AD-1 | **Keys.** Authentication admission uses one explicit **global, subject-independent key** for the loopback single-owner pilot. No client address or forwarded header is used, and no forwarded-address trust chain is introduced. Read admission is per session (frozen) |
| AD-2 | **Windows.** Every rate is a **rolling 60-second** window on the monotonic clock: an event counts while now − t < 60 s. Implemented as bounded timestamp logs; no fixed windows anywhere |
| AD-3 | **Start rate.** ≤ 10 accepted sign-in starts in any rolling 60 s; refused starts are not logged |
| AD-4 | **Failed attempts.** Every callback that ends in the AT-08 failure (including parameter failures before record lookup) is one failed attempt; ≤ 5 in any rolling 60 s (frozen limit); while the limit is reached, starts are refused with `rate_limited` |
| AD-5 | **In flight.** ≤ 4 live authentication transactions in total; private reads ≤ 2 per session and ≤ 8 in total (frozen) |
| AD-6 | **Read rate.** ≤ 30 accepted private reads per session in any rolling 60 s (frozen POST30-READ-BUDGET-1), checked before any object lookup |
| AD-7 | **Atomicity.** Each check-and-record is one non-yielding step on the event loop; no counter is updated from a worker thread |
| AD-8 | **Cleanup.** Logs are trimmed on every check; their sizes are bounded by the limits; per-session logs are removed with the session |
| AD-9 | **Restart.** All counters reset; stated as a residual (a restart is an operator action) |
| AD-10 | **Exhaustion.** Refuse with `rate_limited` or `temporarily_unavailable` before creating any record or opening any connection; nothing is queued |

Residual: with one global key, anyone who can reach the loopback origin can exhaust the owner's sign-in budget (availability only). Accepted for the loopback single-owner pilot only; any non-loopback deployment needs a separately reviewed key design.

### 6B. Back-channel deadline and worker budget (new in r3: S4-07; direction H1, conditional)

| ID | Rule |
|---|---|
| BC-1 | **One deadline.** Each callback's back-channel sequence (optional discovery refresh, optional key-set refresh, token exchange) shares one monotonic deadline D = callback admission + 4000 ms, inside the frozen 5000 ms request deadline |
| BC-2 | **No DNS.** The client connects to a configured internal address and verifies the TLS certificate for the canonical identity host name against the pinned local CA; no redirects; proxy variables ignored |
| BC-3 | **Per-operation remaining time.** Every blocking operation (connect, TLS handshake, send, each receive) is given a timeout equal to the time remaining until D, computed immediately before it; at or below zero the attempt fails. Bodies are read in bounded chunks up to 65536 bytes. A socket timeout by itself is never treated as the total deadline |
| BC-4 | **Worker budget.** Blocking calls run in a pool of ≤ 2 threads. A slot belongs to its attempt from submission until the thread **actually returns**, not until the awaiting coroutine gives up; when no slot is free, a new callback fails fast (`temporarily_unavailable`) |
| BC-5 | **Late results.** When the awaiting coroutine reaches D, the attempt fails (AT-08); the thread's eventual result is posted to the event loop, matched against a closed attempt and discarded; its socket is closed in a `finally` block |
| BC-6 | **Containment.** Python cannot interrupt a blocking thread. Containment relies on BC-3, so each thread ends by D plus one operation's granularity; measured by U03-T42 and stated, not assumed |
| BC-7 | **Coalescing.** Discovery and key-set refreshes are single-flight (SUS-1 r4 PV-24); waiting callbacks keep their own deadlines |
| BC-8 | **Blocker rule.** If a disposable spike shows BC-3 cannot be enforced with the standard library (for example a TLS operation that overruns its remaining time), H1 is **BLOCKED**, and the narrowly scoped alternative to evaluate is **H1a**: standard-library asyncio TLS streams with the `h11` package already in the candidate closure for HTTP/1.1 framing (cancellable, no worker thread), under its own review. No client is substituted silently |

## 7. Database contract compatibility (static reading only)

### 7.1 What exists in the repository

| Item | Static finding (migrations 001–008, `database/matching_input.py`) |
|---|---|
| Roles | Five roles created NOLOGIN, NOSUPERUSER, NOBYPASSRLS: `dpt_owner`, `dpt_runtime`, `dpt_writer`, `dpt_curator`, `dpt_anonymous` (`001_identity.sql`). No LOGIN role is created by any migration |
| Identity | `dpt.users(auth_subject unique)`, `dpt.access_scopes(kind public/shared/user_private, one public, one user_private per owner)`, `dpt.scope_members(reader/editor, revoked_at)` |
| Principal resolution | `dpt_guard.principal_id()` (SECURITY DEFINER, fixed `search_path`) selects `users.id` where `auth_subject = session_user::text`. `session_user` is the authenticated LOGIN even inside a definer function |
| Row security | ENABLE and FORCE row-level security on 47 tables; 203 policies. Every one of the 47 read policies is `FOR SELECT TO dpt_runtime, dpt_curator`; 15 further read policies target `dpt_anonymous`; write policies target `dpt_writer` |
| Table grants | `SELECT ON ALL TABLES IN SCHEMA dpt TO dpt_runtime, dpt_curator`; full DML to `dpt_writer`; selected catalogue tables and some `dpt.sources` columns to `dpt_anonymous` |
| Function grants | Guard functions (`principal_id`, `is_curator`, `can_read_scope`, `can_write_scope`, `entity_visible`, `can_use_asset`, `readable_record`, `public_scope`) EXECUTE to all five roles; `matching_visible` to `dpt_runtime`, `dpt_curator`; *(r3, S4-10)* static count: 37 `CREATE FUNCTION` statements, 2 of them `CREATE OR REPLACE` of names declared earlier (`serialize_write`, `validate_all_deferred`), giving 35 distinct names and argument lists, all in `dpt_guard`, and no procedures; 30 declaration statements say `SECURITY DEFINER`, and 29 distinct signatures are `SECURITY DEFINER` in their last declaration. Installed signatures and OIDs are known only from the disposable catalog inventory (U03-T43), the authoritative installed-state oracle |
| Public views | `dpt_public.perfumes` and `dpt_public.source_attribution`, `security_invoker = true, security_barrier = true`, granted to `dpt_runtime`, `dpt_anonymous`, `dpt_curator` |
| Default privileges | No `ALTER DEFAULT PRIVILEGES` in any migration. New tables get no automatic grants; new functions get PostgreSQL's default PUBLIC EXECUTE unless revoked |
| Existing reader | `read_profile` admission requires `session_user = current_user`, membership in `dpt_runtime`, no `dpt_owner` membership, no superuser or BYPASSRLS; READ COMMITTED READ ONLY, 3 s statement / 1 s lock, `row_security = on` |

### 7.2 What must not be inherited as application authority

`dpt_runtime` holds SELECT on **every** table in `dpt`, including raw observations, rights and other users' scoped rows subject only to its policies, plus `matching_visible`. A LOGIN that is a member of `dpt_runtime` (or `dpt_curator`, `dpt_writer`, `dpt_owner`) is broader than the first slice's reviewed projection and must never be the application principal. `dpt_anonymous` is the public-catalogue role and is not an application principal either. `read_profile` cannot be used unchanged, because its admission **requires** `dpt_runtime` membership.

### 7.3 New migration surface (for the implementation task; not written here)

`009_application_principal.sql`, additive only:

| Statement class | Content |
|---|---|
| Group role | One new NOLOGIN, NOSUPERUSER, NOBYPASSRLS, NOCREATEDB, NOCREATEROLE, NOREPLICATION group role for application reading (proposed name `dpt_catalogue_reader`, as in the principal plan). It is **not** granted membership in any existing role |
| Privileges | `USAGE ON SCHEMA dpt_guard` and `EXECUTE ON FUNCTION dpt_guard.principal_id()` only, if the U03 status check needs them; **no** table, view, column or other function privilege; no `dpt_public` usage |
| Membership template | Per-subject LOGIN roles are granted the group with `INHERIT TRUE, SET FALSE, ADMIN FALSE` (PostgreSQL 16 grant options), so a LOGIN cannot `SET ROLE` to the group or administer it. LOGIN creation itself is provisioning (PR-6), not part of the migration |
| Hygiene | Any function the migration creates revokes PUBLIC EXECUTE and fixes `search_path`; no `SECURITY DEFINER` function is added in U03 |

**Consequence (important for U05):** because every existing read policy names only `dpt_runtime, dpt_curator`, and row security is forced, the new group matches **no** read policy and would see zero rows even if U05 later granted table SELECT. U05 must therefore add narrowly targeted read policies (or a security-invoker projection with its own policies) for the new group in its **own** new migration, constrained to the approved application scope, never by granting membership in `dpt_runtime`. That is a U05 contract item, recorded here so it is not missed.

### 7.4 Per-connection admission checks (each request's connection, before any statement of the operation)

`session_user = current_user = ` the bound LOGIN; the LOGIN is not superuser, not BYPASSRLS, not CREATEROLE, not CREATEDB, not REPLICATION; *(r2)* the **recursive** membership closure of the LOGIN (every role reachable through `pg_auth_members`, by any path) is exactly {the application group}, so it is a member of **no** other role, `dpt_*` or not, and of no predefined `pg_*` role; its single membership row has `inherit_option = true`, `set_option = false`, `admin_option = false`; no role other than approved LOGINs is a member of the group; `current_database()`, the server identity (TLS-verified host and the configured server version floor, ≥ 16.16) equal the configured values; `row_security` is `on`; `transaction_read_only` is `on` inside the opened transaction; `search_path` is the service's fixed value (§7.6 row M8); `dpt_guard.principal_id()` returns the bound actor. Any failure: discard the connection, fixed failure, stop further connections for that LOGIN (§5 Safe failure). These checks run **before any operation statement**, so a misconfiguration is detected before application work begins (U03-T03b). The full effective-privilege comparison of §7.6 is a test and a start-up self-check (U03-T11), not a per-request check.

### 7.5 Required future verification (each separately authorized)

| Verification | Purpose |
|---|---|
| Read-only revalidation of the live database: server version, `pg_roles`, `pg_auth_members` (recursive, with options), database, schema, table, column, sequence, function, type and language ACLs, `pg_default_acl`, ownership of every object, `pg_policies`, security-definer functions, `pg_hba_file_rules`, `password_encryption`, role-level settings | Prove that the live state matches migrations 001–008 before provisioning; nothing inferred until then. *(r2; direction U03-D9)* **Required** before provisioning, under a separate explicit operational authorization; **not** authorized now |
| Disposable test database | *(r2)* A fresh PostgreSQL **16.16 or later** instance (candidate image in stack ADR r3 §3) created from migrations 001–008 plus the candidate 009, with synthetic users, scopes and rows only (no copy of live or private data), created and destroyed per test run in an isolated container network. Needs the implementation authorization's container permission |
| Authentication configuration | The target `pg_hba` rule for application LOGINs (`hostssl`, SCRAM-SHA-256, internal network only; `sslmode=verify-full` per U03-D4) |

*(r2)* Each privilege statement in this contract is labelled by how it can be known: **S** = provable from repository source (static reading of 001–008 and the candidate 009); **D** = needs the disposable test database (effective privileges, PostgreSQL defaults, the behaviour of this server version); **L** = the actual live state, knowable only through the separately authorized revalidation. An S statement is never presented as L.

### 7.6 Effective privileges: three separate guarantees (new in r2; rewritten in r3: U03-IR-01, S4-03)

**Direct ACL entries are not effective privileges.** Effective privileges also come from `PUBLIC`, from PostgreSQL's built-in defaults (which are **not** "no privilege"), from inherited memberships, from ownership and from security-definer functions. Revision 2 also mixed three different guarantees; revision 3 separates them:

- **G1 — database-enforced** restrictions (ACLs, role attributes, memberships, row security). They hold for any client that authenticates as the LOGIN.
- **G2 — service-enforced** behaviour (read-only transactions, fixed `search_path`, timeouts). It holds only for connections the service opens and is **not** a privilege. `default_transaction_read_only` set on the role is G2 hardening only: an ordinary role may change its own role-level defaults.
- **G3 — residual capabilities** of the raw LOGIN credential if it is used directly, outside the service.

Known-by labels: **S** provable from repository source; **D** needs the disposable database; **L** needs the separately authorized live revalidation. U03-T11 compares the disposable database against every G1 row; the start-up self-check repeats M1 to M7.

**G1 — expected database-enforced state for the group G (`dpt_catalogue_reader`) and a per-subject LOGIN L.**

| Row | Object class | Required effective state | Source | Known by |
|---|---|---|---|---|
| M1 | Role attributes | G: NOLOGIN. L: LOGIN. Both NOSUPERUSER, NOCREATEDB, NOCREATEROLE, NOREPLICATION, NOBYPASSRLS; L has a connection limit (§14 E8) and a SCRAM-SHA-256 verifier. Role-level settings are G2, not G1 | 009, provisioning | S for G; D/L |
| M2 | Memberships | L → exactly one membership, in G, INHERIT TRUE, SET FALSE, ADMIN FALSE; G → member of nothing; recursive closure of L = {G}; no `dpt_*`, other or predefined role (`pg_read_all_data`, `pg_write_all_data`, `pg_read_all_settings`, `pg_read_all_stats`, `pg_stat_scan_tables`, `pg_monitor`, `pg_signal_backend`, `pg_read_server_files`, `pg_write_server_files`, `pg_execute_server_program`, `pg_checkpoint`, `pg_use_reserved_connections`, `pg_create_subscription`, `pg_maintain` where present); not the database owner | 009, provisioning | S for G; D/L |
| M3 | Databases | `CONNECT` to the DoomParfum database through `PUBLIC` (default; no `ON DATABASE` statement in 001–008): needed. **Cross-database:** `PUBLIC` also holds `CONNECT` on other databases of the cluster by default (for example `postgres`, `template1`); restricting L to the DoomParfum database is a `pg_hba` rule (authentication policy, L), required before provisioning. `TEMPORARY` through `PUBLIC`: G3 residual R-2. `CREATE`: none | PostgreSQL defaults; `pg_hba` | S; L |
| M4 | Schemas | `dpt_guard`: USAGE only if the status check needs `principal_id()`. `dpt`, `dpt_public`, `dpt_ops`: no USAGE. `public`: USAGE through `PUBLIC`, no CREATE (007). `pg_catalog`, `information_schema`: USAGE through `PUBLIC`. CREATE on no schema | 007, defaults | S; D |
| M5 | Tables, views, columns, sequences | None on any user relation (`has_table_privilege`, `has_column_privilege`, `has_sequence_privilege` false for every privilege) | 007, 008, 009 | S; D |
| M6 | Functions and procedures | In `dpt_guard`: EXECUTE on `principal_id()` only (if granted); none of the other 34 distinct signatures (static count, §7.1). In `pg_catalog`: PostgreSQL's default `PUBLIC` EXECUTE remains, including large-object, advisory-lock, notification, `pg_sleep` and same-role signalling functions; their capabilities are listed as G3 residuals, not hidden. No procedures exist in 001–008 | 007, 008, defaults | S partly; D (U03-T43 authoritative) |
| M7 | Security-definer reachability | Of the 29 distinct `SECURITY DEFINER` signatures (static count), only `principal_id()` is executable by G or L, with a fixed `search_path`, returning only the caller's own user ID | 005–008, 009 | S partly; D |
| M8 | Types and languages | USAGE on types and on the trusted `plpgsql` language through `PUBLIC` (defaults); with `TEMPORARY` this permits temporary functions (G3 R-2) | Defaults | D |
| M9 | Large objects | No access to large objects owned by others unless granted (`lo_compat_privileges` off by default: live value L). Creating its **own** large objects is possible through `PUBLIC` EXECUTE: G3 residual R-3 | Defaults | D/L |
| M10 | System catalogs and role settings | Readable through `PUBLIC` by design (role names, function source, policy definitions, role and database settings); accepted because the repository and every definition are public and no secret lives in a catalog; `pg_authid` not readable; other roles' query text in `pg_stat_activity` hidden | Defaults | D |
| M11 | Ownership | G and L own nothing at provisioning (no database, schema, relation, sequence, function, type, large object or publication) | 009, provisioning | S; D/L |
| M12 | Default ACLs | No `ALTER DEFAULT PRIVILEGES` in 001–009; PostgreSQL's defaults apply to future objects (new functions `PUBLIC` EXECUTE, new types `PUBLIC` USAGE); later migrations (U05 onwards) must revoke on creation; U03-T11 re-runs after each migration | 001–009 | S |
| M13 | Row security | No policy names G; with FORCE RLS on all 47 scoped tables and no table privilege (M5), G reads zero rows by two independent controls | 007 | S; D |

**G2 — service-enforced behaviour (verified only through the service, U03-T34).** Every service connection: a `READ COMMITTED READ ONLY` transaction (in which PostgreSQL refuses `CREATE`, including temporary objects, large-object creation and writes), `search_path = pg_catalog, pg_temp` with `pg_temp` last and schema-qualified calls, statement, lock and idle timeouts, `row_security = on`, the admission checks of §7.4. These describe the service, not the credential.

**G3 — residual capabilities of the raw credential used directly (expected under PostgreSQL 16 defaults and the 009 design; D/L).**

| ID | Residual capability | Effect |
|---|---|---|
| R-1 | Connect to the DoomParfum database; to other databases of the cluster unless `pg_hba` forbids | Needed / mitigated by `pg_hba` (M3) |
| R-2 | Create temporary tables, functions and types in its own session (`TEMPORARY` and `plpgsql` USAGE through `PUBLIC`) | Storage and CPU consumption; no effect on other sessions' name resolution given fixed `search_path`s with `pg_temp` last and PostgreSQL ≥ 16.16 (CVE-2026-116316) |
| R-3 | Create, write and delete its own large objects (persistent rows in `pg_largeobject`) through `PUBLIC`-executable large-object functions | A **persistent write** capability and a storage-exhaustion vector |
| R-4 | Change its own password (ordinary roles may) | Locks the service out (availability); no privilege gain |
| R-5 | Change its own role-level defaults, including `default_transaction_read_only` | Removes G2 hardening for its own direct sessions only |
| R-6 | Take advisory locks; use `LISTEN`/`NOTIFY` | Holding advisory-lock key `1900147`, which migrations 005 and 008 and the ETL use to serialize writes, would block every writer (availability) |
| R-7 | Consume CPU and memory with catalog queries and built-in functions, up to its connection limit and its own settable timeouts | Availability |
| R-8 | Read system catalogs (M10) | Disclosure of public definitions only |
| R-9 | Cancel or terminate backends of its own role | Interrupts the service's own work (availability) |

**Expected refusals (G1, tested with the raw credential):** any user table, view, column or sequence; any `dpt_guard` function except `principal_id()`; `CREATE` in any schema; `SET ROLE`; other roles' backends; server files; `COPY … PROGRAM`; replication.

**Threat boundary.** G3 matters only if the credential leaves the service: it exists only as a runtime-mounted secret in the service container and is sent only to PostgreSQL over `verify-full` TLS. Nothing in this contract claims "no writes of any kind" for the raw credential.

**Unresolved least-privilege conflict (reported, not resolved).** The frozen principal plan requires the per-subject LOGIN to have "No … broad CREATE/TEMP privileges … or arbitrary function execution". R-2 (`TEMPORARY`) and R-3 (large-object writes through `PUBLIC` EXECUTE) are inherited from `PUBLIC` and cannot be removed for one role without changing `PUBLIC`'s privileges, which the Owner directed not to do in this remediation. Therefore:

- **Disposable U03 implementation may proceed**: it measures every residual exactly (U03-T12).
- **Live provisioning is BLOCKED** until either (a) a separately reviewed **PUBLIC-hardening migration amendment** is accepted (for example revoking `TEMPORARY` on the DoomParfum database and EXECUTE on the large-object write functions from `PUBLIC`, and granting them back explicitly to the roles that need them, after a blast-radius assessment of the five existing roles, operator tooling and ETL), or (b) the Owner accepts the residual through the frozen annex's own amendment procedure (register §9, C-PUBLIC-H). Owner acceptance of a residual does not silently weaken the frozen requirement.
- R-4, R-5, R-7 and R-9 cannot be removed by privileges for one role in PostgreSQL; R-6 could only be removed globally. They are availability residuals inside the credential-custody boundary.

**What must still be proven.** Every G1 row and the exact G3 set need the disposable database (D); every row needs the live revalidation (L) before provisioning.

## 8. Recovery and rollback

| Situation | Action (each under the appropriate authority) |
|---|---|
| Disable the application | Stop the read service: every session ends (memory store); no data is affected |
| Revoke one subject | *(r2)* Mark the binding `ROTATING` (no admissions), revoke its sessions, cancel and close or discard its leases and confirm no backend remains (§5A R1 to R4); remove its binding (new binding version); `ALTER ROLE … NOLOGIN` by an operator (blocks new authentications only); drop or rotate its credential |
| Credential compromise | *(r2)* The full §5A lifecycle R1 to R8 (optionally `NOLOGIN` first), then review audit metadata |
| Roll back the migration | A new reverse migration (never editing 009 in place) that drops the group role only after every member LOGIN has been dropped or detached; no existing role, grant, policy or row is touched |
| Preserve | Operator subjects, scopes, source evidence, holds, proposals, selections, receipts and all migrations 001–008 |

No destructive script is authorized by this contract.

## 9. Acceptance tests and negative controls (SPECIFIED / NOT RUN)

Reused without change: **P30-SEC-01** (forged subject, issuer, audience, unsigned token, supplied overrides), **P30-SEC-03** (admin, BYPASSRLS, owner/writer/curator membership, impersonation), **P30-SEC-04** (`SET ROLE`, GUC, `SET SESSION AUTHORIZATION`, escalation), **P30-SEC-05** (revoked, expired, fixed, rotated session; replay; wrong nonce, state, PKCE, redirect; CSRF), **P30-SEC-06** (interleaving, cancellation, disconnect, failed rollback, no cross-subject reuse), **P30-SEC-13** (every byte, count, depth, node cap −1/cap/+1; duplicate, unknown, coerced keys; invalid encoding — for the U03-owned routes and the shared parser), **P30-SEC-14** (deadline and cancellation at every stage), **P30-SEC-15** (logout and user switch), **P30-SEC-17** (exact grant manifest; forbidden paths fail). Also reused from SUS-1 r4 *(r3: revision updated)*: **APP03-T19 to T26, T35, T36, T40, T42, T44, T45, T49, T50, T58 to T67** (authentication transaction, completion races, proof parsing, back-channel) and **T27 to T30, T37, T39, T46 to T48, T51 to T56** (revocation, reservation and publication records, service side with the synthetic emitter; the actual-enqueue parts belong to U06 and the UI-side parts of T37 to T39, T56 and T57 to U07).

U03-specific additions:

| ID | Test | Required observation |
|---|---|---|
| U03-T01 | Connection admission with a LOGIN that is also a member of `dpt_runtime`, `dpt_curator`, `dpt_writer`, `dpt_owner` or `dpt_anonymous` (one case each); *(r2)* also of a non-`dpt` role, of a predefined `pg_*` role, and through an indirect (two-step) membership path | Refused before any operation statement |
| U03-T02 | Admission with a superuser, BYPASSRLS, CREATEROLE, CREATEDB or REPLICATION LOGIN | Refused |
| U03-T03a | *(r2: split, U03-IR-03)* **Case A, correct provisioning:** LOGIN with membership INHERIT TRUE, SET FALSE, ADMIN FALSE attempts `SET ROLE` to the group and to every other role | The **server** refuses each `SET ROLE` (SET FALSE gives no SET path; no other membership exists); admission passes |
| U03-T03b | *(r2)* **Case B, misconfigured LOGIN:** membership granted with SET TRUE (and, separately, ADMIN TRUE, and INHERIT FALSE) | The **application admission** check refuses the connection before any operation statement (membership-option check, §7.4); further connections for that LOGIN are stopped; the test does not depend on the server refusing anything |
| U03-T03c | *(r2)* **Case C, deliberately misconfigured role:** with SET TRUE granted, the test itself runs `SET ROLE` to the group directly (outside the service) | The server **permits** it, as the grant authorizes; the test asserts that this state is detected by U03-T03b and by the U03-T11 manifest comparison, and that no service statement ever runs under it. PostgreSQL is not required to reject what the incorrect grant allows |
| U03-T04 | Two subjects with interleaved requests and failures | Every connection's `session_user` equals its own subject's LOGIN; no credential, connection or result reuse |
| U03-T05 | Subject with no binding, a stale binding version, or a binding naming another LOGIN | Fixed failure; no connection opened |
| U03-T06 | Session lifecycle: idle 15 min, absolute 8 h, rotation on authentication, ≤ 3 sessions per subject, generation increment on end and revocation | Each bound holds at the boundary values |
| U03-T07 | Service restart | All sessions invalid; no session survives in any store |
| U03-T08 | *(r2: rewritten; r3: T2 and activation model)* Credential rotation through §5A, cases: (a) rotation during an active request; (b) the old credential used for a new connection after R5; (c) a connection authenticated **before** R5 kept open on purpose; (d) cancellation not acknowledged within 1000 ms; (e) partial rotation failure (secret remount fails; the R7 probe succeeds); (f) a request carrying a stale binding version or credential generation; (g) another subject active throughout | (a) no emission after the revocation commits; its lease ends `CLOSED`/`DISCARDED`; (b) refused by the server; (c) the test first shows the server still serves it after R5 (PostgreSQL behaviour), then that R4 (operator, T2) removed it before R8; (d) lease `DISCARDED` and the backend terminated by the operator before R8; (e) binding stays disabled; (f) admission or commit refused; (g) the other subject unaffected |
| U03-T09 | Per-session and global in-flight limits and the session rate limit | Excess rejected before any connection is opened |
| U03-T10 | Deadline paths: acquisition > 500 ms, statement timeout, lock timeout, cancellation acknowledgement > 1000 ms | Fixed failure; connection discarded; no late result |
| U03-T11 | *(r3: G1 only)* **Effective**-privilege comparison of G and L against every G1 row M1 to M13 of §7.6, computed with the `has_*_privilege` functions over every database, schema, relation, column, sequence, function, type, language and large object, the recursive `pg_auth_members` closure with options, ownership of every object class, `pg_default_acl` and the security-definer list; repeated after each migration | Exact match, with the `PUBLIC`-derived rows reported explicitly as inherited; zero user-relation privileges; only `principal_id()` executable in `dpt_guard`; no membership other than G; no ownership |
| U03-T12 | *(r3: S4-03, server privileges)* With the **raw** LOGIN credential, outside the service, in an explicit `READ WRITE` transaction after `SET default_transaction_read_only = off`: attempt every expected refusal of §7.6 and every residual R-1 to R-9 | Every expected refusal refused by the server; the observed residual set equals R-1 to R-9 exactly; **any** capability outside that set fails the test; results recorded as evidence for the C-PUBLIC-H decision |
| U03-T13 | `dpt_guard.principal_id()` under the application LOGIN | Returns exactly the bound actor; under an unbound LOGIN returns null and the request fails |
| U03-T14 | Strict parser: duplicate keys, NaN/Infinity, deep nesting beyond 8 (including far beyond the language recursion limit), node count beyond 8192, numeric strings, boolean as integer, wrong timestamp grammar, unknown keys, invalid UTF-8, NUL, surrogates | Each rejected with the fixed error before any database work; no stack trace |
| U03-T15 | Error and log inspection after every negative test | No SQLSTATE, role, LOGIN, subject, token, cookie, code or credential in any response or log |
| U03-T16 | *(r3: S4-09)* Audit metadata | Only the AU-1 fields; each record ≤ 512 bytes; ring bounded at 10000 with overwrite and overflow count; nothing audit-related reaches any output stream (with U03-T39) |
| U03-T17 | Admission check failure (simulated attribute change) | Connection discarded; further connections for that LOGIN stopped |
| U03-T18 | Provisioning dry run in the disposable database | Creates exactly one LOGIN, one `dpt.users` row and one `user_private` scope; touches no existing row |
| U03-T19 | Rollback rehearsal in the disposable database | Reverse migration removes only the group after members; migrations 001–008 objects unchanged (catalog diff) |
| U03-T20 | Static import and dependency check of `service/` | No `web/` import, no operator write path, only lock-file dependencies |
| U03-T21 | *(r2)* Telemetry | `opentelemetry-api` is exactly 1.45.2; no OpenTelemetry SDK, exporter or instrumentation package is installed or importable; FastAPI's native telemetry is constructed disabled and `NativeTelemetry.enabled()` is false; start-up refuses `FASTAPI_OTEL_AUTO_CONFIGURE` and any `OTEL_*` variable; no outbound telemetry traffic |
| U03-T22 | *(r3: direction D-WIN W1)* Native Windows backend start-up (Windows remains the development host through Docker Desktop) | Native start-up refuses with a clear message; the supported runtime is the Linux container only. The Linux requirements are retained: libpq implementation and version (U03-T23) and cancellation behaviour (U03-T10) are tested in the Linux container |
| U03-T23 | *(r2)* libpq implementation and version assertion | Start-up fails closed unless `psycopg.pq.__impl__ == "python"` (Linux container, L2) and `psycopg.pq.version() >= 170000` |
| U03-T24 | *(new in r2)* Proof-validation unit matrix of SUS-1 r4 §4B against a synthetic test issuer (§14) | Every APP03-T42 case refused; the positive control accepted |
| U03-T25 | *(r2; r3: renamed primitive)* Authorization and reservation primitive (§5B) under a deterministic scheduler: every interleaving of `admit`, `authorize`, `reserve`, `commit`, synthetic `emit_start`/`emit_body`, `revoke` and `confirm` | No emission after a revocation commits; no confirmation for a revoked or unemitted lease; leases and records always cleaned up |
| U03-T26 | *(new in r2)* Single-instance guard | Start-up refuses more than one worker or process |
| U03-T27 | *(new in r2)* Server version floor | Admission refuses a server below 16.16 |
| U03-T28 | *(new in r2)* Start-time session disposition and method allowlist at the service (SUS-1 r4 AT-04, AT-11) | Relayed methods other than `POST` (start) and `GET` (callback) refused; AT-11 cases (a) to (d) behave as specified |
| U03-T29 | *(new in r2)* Test-only identity provider containment | The synthetic issuer, its keys and any test switch are absent from the runtime build and image (build-output and dependency scan); the runtime has no code path that accepts an unsigned or test-issued proof |
| U03-T30 | *(new in r3: S4-01)* Primitive state machine with the synthetic emitter: after `reserve` and before `emit_start`, each of revocation, binding-version change, credential-generation change, session absolute expiry, rights deadline (synthetic epoch) and cancellation | No emission in every case; correct terminal state; cleanup complete |
| U03-T31 | *(new in r3: S4-01)* Final-gate age boundaries on a controllable clock: commit and emission at `recheck_end` + 99, + 100 and + 101 ms | 99 and 100 permitted; 101 refused; expiry between `emit_start` and `emit_body` yields `ABORTED` with no body |
| U03-T32 | *(new in r3: S4-01)* Revocation barrier: a revocation after `commit` while the synthetic emission is held; a second session active meanwhile | The revocation commits only after `EMITTED` or `ABORTED`; the second session's operations proceed during the wait (no lock held); the wait is bounded by the reservation expiry plus Δ_UI |
| U03-T33 | *(new in r3: S4-02)* Publication records PH-1 to PH-9: issue, expiry, capacity, confirmation, wrong session, replay, confirmation after lease cleanup, abandonment purge, restart | Each rule holds; the handle never appears in an envelope, browser-facing output or log |
| U03-T34 | *(new in r3: S4-03, G2)* Through the service's own connections: every write, including a temporary table and a large object, inside the service transactions | Refused by the read-only transaction; `search_path`, timeouts and `row_security` as specified |
| U03-T35 | *(new in r3: S4-03)* Intentional read-write control: a disposable control role with an explicit grant performs a write in a `READ WRITE` transaction under the same harness | The write succeeds, proving the harness can observe writes, so the negative results of U03-T12 and U03-T34 are meaningful |
| U03-T36 | *(new in r3: S4-04)* Restart or crash at every R1 to R8 boundary of §5A | Start-up state exactly as in the §5A restart table; never `ACTIVE` without the operator's record and marker; never activated by the presence of a secret |
| U03-T37 | *(new in r3: S4-04)* Generation and version combinations: stale secret remount, binding record ahead of the secret, activation record ahead of both, malformed or missing record or marker | Each disabled (fail closed) |
| U03-T38 | *(new in r3: S4-08)* Admission semantics: 10 starts at t = 0 and an 11th at t = 59.9 s (refused) and at t = 60.1 s (accepted); 20 concurrent starts (exactly 10 accepted); 5 failures then a start (refused) and again after 60 s; 4 live transactions then a 5th start; per-session reads 30 within a rolling 60 s then the 31st, including a burst straddling the window edge; restart | Rolling semantics hold (no fixed-window doubling at the edge); exact counts under concurrency; exhaustion refuses before any record or connection; restart resets, as documented |
| U03-T39 | *(new in r3: S4-09)* Audit custody in the running container: drive every negative test, then inspect stdout, stderr, the container's log-driver configuration and the host's persisted container logs | No audit record, actor reference, `request_ref`, token, code or handle anywhere outside the in-memory ring; diagnostics contain only DG-1 content; the log-driver policy matches the fixed configuration |
| U03-T40 | *(new in r3: S4-05)* Service side of SUS-1 r4 APP03-T58 to T64 against the synthetic test issuer | Lineage, compare-and-issue, stale disposition without `Set-Cookie`, cap races as specified |
| U03-T41 | *(new in r3: S4-06)* Service side of APP03-T65 and T66 (strict parsing, key eligibility, cache and refresh) against the synthetic test issuer | As specified |
| U03-T42 | *(new in r3: S4-07)* Back-channel deadline and worker budget (§6B) with a fault-injecting test issuer: slow connect, slow handshake, slow headers, slow-drip body, oversized body, redirect, wrong certificate, both worker slots busy | Every attempt ends by D; each worker thread ends by D plus one operation's granularity (measured); slots released only when threads return; late results discarded; fail-fast when full. If BC-3 cannot be met: H1 BLOCKED, H1a evaluated (BC-8) |
| U03-T43 | *(new in r3: S4-10)* Catalog inventory oracle: list installed `dpt_guard` functions with signatures, OIDs, `prosecdef`, `proconfig` and ACLs in the disposable database after 001–009 | Becomes the authoritative inventory; compared with the static counts (37 statements, 35 distinct signatures, 30 / 29 definer); every difference reported |

Evidence status: **0 run.** Historical offline suites are not fresh evidence for any row.

## 10. Independent review requirements

- Before implementation authorization: an independent review of this contract and the stack ADR by a reviewer who did not author them (this session's model family authored them).
- After implementation, before merge: independent review of the exact candidate code, the 009 migration, the provisioning runbook and the test evidence, on a disposable database.
- Security claims about live behaviour require the §7.5 verifications; a passing disposable test is not live-state evidence.
- These reviews are application-security reviews of U03. They are unrelated to the DPT-GATE-012 / U01 G-IND review and cannot satisfy it.

## 11. Owner directions recorded for U03-D1 to U03-D9 (r2)

*(r2)* The Owner's 2026-11-30 instruction accepted the previously recommended options as **design directions** (register revision 2). Direction is recorded; acceptance of this exact contract and every operational authorization remain separate.

| ID | Direction recorded | What is still needed | Coordinated reference |
|---|---|---|---|
| U03-D1 | Stack per ST-D1 to ST-D7 | Acceptance of POST30-STACK-ADR-1 revision 2 | D-STACK |
| U03-D2 | Self-hosted OIDC; evaluate Keycloak (= ST-D2) | KC-D1, KC-D3, KC-D4 (stage A); KC-D2, KC-D5 to KC-D7 (stage C) | D-KC-A, D-KC-C |
| U03-D3 | SCRAM-SHA-256 credential in a runtime-mounted secret file | Nothing beyond contract acceptance | D-U03 |
| U03-D4 | PostgreSQL TLS with `sslmode=verify-full` | Local CA (shared with D-TLS) | D-U03, D-TLS |
| U03-D5 | In-memory, single-instance session authority (= ST-D5) | Nothing beyond contract acceptance | D-STACK |
| U03-D6 | `dpt_catalogue_reader` as the group role, with complete effective-privilege verification | Acceptance of the §7.6 manifest; D-PUBLIC (whether to pursue a separate `PUBLIC` amendment) | D-U03, D-PUBLIC |
| U03-D7 | Bounded process log only; no persistent audit store | The log bound (§14) | D-U03 |
| U03-D8 | One approved pilot subject: the Human Owner | The actual issuer/`sub` binding is created only at provisioning (PR-6); it is **not** created or inferred here | D-U03; C-PROV |
| U03-D9 | Read-only live revalidation required before provisioning | Its own explicit operational authorization (PR-7); **not authorized now** | C-REVAL |

*(r3)* **S5 directions recorded** (register revision 3 §8; design directions, not acceptance): E7 → **T2** operator-controlled termination; E2 → one **global** authentication admission key, rolling windows; E6 → **in-memory audit ring only**; D-PUBLIC → **no global `PUBLIC` revoke in this remediation** (the resulting live-provisioning blocker is §7.6); D-WIN → **W1** Linux container only; D-S2S → **P1**; D-HTTP → **H1**, conditional on §6B.

## 12. Contract acceptance wording template — NOT an answer

> Contract: POST30-U03-CONTRACT-1 revision 3 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Decisions: D-U03 <…> (including the §14 values), D-PUBLIC <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 13. Separate implementation authorization template — NOT given

> Task: <task ID allocated by the Owner>. Implements: POST30-U03-CONTRACT-1 revision 3 at SHA-256 <…> with POST30-STACK-ADR-1 revision 3 at SHA-256 <…>. Branch: <name> from `main` <SHA>. Allowed files: <exact list from §3>. Permitted operations: installing the pinned dependencies into an isolated environment; building the service container; creating and destroying a disposable PostgreSQL 16.16-or-later test database from migrations 001–009 with synthetic data only; running the synthetic test issuer of §14 inside the isolated test network. Not permitted: any connection to the live or Owner database, provisioning, credentials for real subjects, a real Keycloak realm or account, deployment, changes outside the allowed files, push or PR without a separate publication authorization. Required evidence: every §9 test and the reused P30-SEC and APP03 tests, with exact commands and results; independent review; Draft PR; Human Owner merge. Date/time and Owner reference: <Owner supplied>.

## 14. Exact remaining values and mechanisms (new in r2; revised in r3)

The contract can honestly be called **exact** only when every row has an accepted value. Values are proposals; none is accepted. Rows marked *(r3)* changed in this revision.

| # | Item | Candidate (PROPOSED) | Needed by |
|---|---|---|---|
| E1 | *(r3)* Authentication-transaction capacity | ≤ 4 live transactions in total; ≤ 10 accepted starts per rolling 60 s; ≤ 5 failed attempts per rolling 60 s (frozen limit); lifetime ≤ 300 s (§6A) | Contract acceptance (A) |
| E2 | *(r3; direction)* Admission key and rate-limit lifecycle | One global subject-independent authentication key; no forwarded or client address; rolling 60 s windows everywhere, including the frozen per-session read rate; reset on restart (§6A) | A |
| E3 | *(r3)* Memory limits and cleanup | Sessions ≤ 3 per subject and ≤ 16 in total; transactions ≤ 4; leases ≤ 8 in flight; publication records ≤ 16 (≤ 4 per session); key-set keys ≤ 10; back-channel workers ≤ 2; audit ring ≤ 10000 × 512 B; purge on access and at least every second | A |
| E4 | Session verifier format | Secret: 32 random bytes, base64url, 43 characters (frozen); verifier: SHA-256 of the secret's bytes, compared in constant time; lookup by the verifier; the secret itself never stored | A |
| E5 | Exact authentication-route parameters | SUS-1 r4 AT-14 | A |
| E6 | *(r3; direction)* Audit custody | §5D: in-memory ring only; no audit emission to any stream; diagnostics separate (DG-1 to DG-4) | A |
| E7 | *(r3; direction)* Credential-generation coordination | §5A R1 to R8 with the activation model; termination path **T2** (operator) | A |
| E8 | Per-LOGIN connection limit | 9 (8 in flight plus 1 for admission self-checks) | A |
| E9 | Allowed source paths | §3, fixed as an exact file list at implementation authorization | B |
| E10 | Synthetic identity-provider test strategy | A **test-only** OIDC issuer inside the isolated test network (an in-process stub serving discovery, key set and token endpoints from throw-away keys, with fault injection for §6B, or a disposable Keycloak 26.8.2 container with a synthetic realm and user), reached through the same code path and TLS validation as production. No runtime flag, variable or code path accepts a test issuer or skips any §4B rule; the runtime image contains none of it (U03-T29) | B |
| E11 | Disposable PostgreSQL version and setup | `postgres:16.16-trixie` at a pinned digest (re-verified), created per run from migrations 001–009 with synthetic rows, destroyed afterwards, internal-only network. Live PostgreSQL maintenance is **not** a prerequisite for this | B |
| E12 | TLS test strategy without real credentials | A throw-away test CA generated inside the test run for the database, issuer and internal hops; never reused or committed; negative tests with wrong CA, wrong host name and expired certificate | B |
| E13 | Runtime and dependency verification prerequisites | Re-verify every stack-ADR pin, digest and advisory at implementation authorization; produce the hash-pinned lock and compare it with stack ADR r3 §4.1 | B |
| E14 | Live prerequisites | PostgreSQL ≥ 16.16 (PR-8); live revalidation (PR-7); `pg_hba` restriction of application LOGINs to the DoomParfum database; the C-PUBLIC-H outcome (§7.6); provisioning (PR-6); a real Keycloak realm and the Owner's account; the Owner's issuer/`sub` binding | C (each separately authorized) |
| E15 | *(new in r3)* Publication timing | Reservation expiry ≤ rights re-evaluation end + 100 ms (frozen); publication-handle expiry min(issue + 2000 ms, request deadline); UI confirmation deadline Δ_UI = 250 ms (U07 measures and may propose a change through review) | A (values); U06/U07 (demonstration) |
| E16 | *(new in r3)* Key-set and discovery caching | Key set ≤ 300 s; unknown-`kid` refresh ≤ 1 per 60 s, single-flight; stale use ≤ 900 s after a failed refresh, then fail closed; discovery ≤ 3600 s with the same rules (SUS-1 r4 PV-24) | A |
| E17 | *(new in r3)* Back-channel deadline | One monotonic deadline of 4000 ms per callback sequence within the 5000 ms request deadline; per-operation remaining-time timeouts; 2 workers; no DNS (§6B) | A (contract); B (H1 demonstration) |
| E18 | *(new in r3)* Binding activation record | Operator-written, versioned, read-only mount; fields per §5A; secret files named by credential generation; exact format and mount path fixed at implementation authorization | A (model); B (format) |
| E19 | *(new in r3)* Raw-credential residuals R-2 and R-3 | Not removable without a `PUBLIC` change; live provisioning blocked pending C-PUBLIC-H (§7.6) | C |

## 15. Finding dispositions (new in r2)

No finding is closed by its author; closure needs a fresh non-author review.

**Revision 3 dispositions (S4 review; severities as stated in the Owner's S5 instruction; the original report's integrity is NOT VERIFIED).** The full S4-01 to S4-10 matrix is in the DPT-PLAN-011 S5 report.

| Finding | Severity | Affected clauses (r2) | Correction (r3) | Future tests | Frozen amendment required? | Remaining blocker | Owning unit | Status |
|---|---|---|---|---|---|---|---|---|
| S4-01 — publication boundary (U03 part) | HIGH | §5 final recheck; §5B | §5B authorization and reservation primitive with synthetic enqueue, `REVOKING` and barrier; no "published" flag | U03-T25, T30 to T32 | No, if SUS-1 r4 N-5 is confirmed | U06 actual enqueue (BLOCKED / NOT DEMONSTRATED, not a U03 blocker) | U03; U06 | ADDRESSED IN PROPOSED TEXT |
| S4-02 — publication handle (service side) | MEDIUM | §5B `confirm` | §5C PH-1 to PH-9 | U03-T33 | No (N-6) | U06 transport, U07 consumption | U03; U06; U07 | ADDRESSED IN PROPOSED TEXT |
| S4-03 — effective privileges | HIGH | §7.6 | G1/G2/G3 separation; complete G1 inventory; residuals R-1 to R-9; split tests; read-write control | U03-T11, T12 (rewritten), T34, T35 | Yes for live use unless the residual is removed: C-PUBLIC-H | **Least-privilege conflict R-2/R-3** blocks live provisioning | U03; migration amendment (separate) | **BLOCKED** (live provisioning); ADDRESSED IN PROPOSED TEXT (disposable scope) |
| S4-04 — restart-safe rotation | HIGH | §5A | Activation model; T2; restart table; evidence before re-enable | U03-T08 (amended), T36, T37 | No | None in contract; operator procedure not executed | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-07 — back-channel deadline | MEDIUM | (absent) | §6B BC-1 to BC-8 | U03-T42 | No | H1 must be demonstrated (BC-8) | U03 | ADDRESSED IN PROPOSED TEXT; H1 conditional |
| S4-08 — admission and rate limits | MEDIUM | §14 E1, E2 (fixed windows; forwarded address) | §6A AD-1 to AD-10; E1, E2 revised | U03-T38 | No | None | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-09 — audit custody | MEDIUM | §5 audit row; §14 E6 (stdout) | §5D AU-1 to AU-5, DG-1 to DG-4 | U03-T16 (amended), T39 | No | None | U03 | ADDRESSED IN PROPOSED TEXT |
| S4-10 — static inventory precision | LOW | §7.1 "30 SECURITY DEFINER functions"; §7.6 "all 37 functions" | Exact statement, distinct-signature and definer counts; catalog oracle | U03-T43 | No | None | U03 | ADDRESSED IN PROPOSED TEXT |

**Revision 2 dispositions (retained).**

| Finding | Original affected clauses (r1) | Exact correction (r2) | Acceptance specifications affected | Residual unknowns | Frozen-contract amendment required? | Status |
|---|---|---|---|---|---|---|
| U03-IR-01 — complete effective privileges | §5 minimum permissions; §7.3; §7.4; §7.5; U03-T01, T11, T12 | §7.4 recursive membership, predefined and non-`dpt` roles, options, server floor; §7.5 S/D/L labelling; new §7.6 manifest M1 to M13 including `PUBLIC` and default privileges, ownership, security-definer reachability, search path and temporary schema; `TEMPORARY` blast radius documented, no global revoke proposed | U03-T01, T11, T12 (amended) | Complete function coverage and all D rows need the disposable database; live state needs PR-7 | No (a `PUBLIC` revoke, if wanted, would be a separate migration amendment, D-PUBLIC) | ADDRESSED IN PROPOSED TEXT; **NOT VERIFIED** until D tests run |
| U03-IR-02 — credential rotation and active connections | §5 credential rotation; §5 connection cleanup; §8; U03-T08 | Revision 1's claim withdrawn; new §5A ordered lifecycle R1 to R8 with lease tracking, four cancellation/termination states, T1/T2 termination paths without privileged authority, fail-closed recovery, no cross-subject interruption; §5B commit compares the credential generation | U03-T08 (rewritten), U03-T25 | Choice T1/T2 (E7); timing of R3/R4 under load | No | ADDRESSED IN PROPOSED TEXT |
| U03-IR-03 — membership and test oracle | U03-T03 | Split into Case A (server refuses with SET FALSE), Case B (admission refuses SET TRUE), Case C (server may permit what the wrong grant allows; detection before work) | U03-T03a, T03b, T03c | None beyond D execution | No | ADDRESSED IN PROPOSED TEXT |
| Keycloak authentication compatibility | §5 trusted proof; §1 item 1 | Proof rules bound to SUS-1 r3 §4B; Keycloak-specific parameters; test issuer strategy (E10) | U03-T24, T28, T29 | Every Keycloak runtime behaviour marked NOT VERIFIED in stack ADR r2 §7.2 | No | ADDRESSED IN PROPOSED TEXT; runtime **NOT VERIFIED** |
| Consistency: PostgreSQL ≥ 16.16 | §4; §7.5 | PR-8; disposable database ≥ 16.16; admission version floor | U03-T27 | Live server version (PR-7) | No | ADDRESSED IN PROPOSED TEXT |

## 16. Revision 1 → revision 2 change map

| Section | Change |
|---|---|
| Frontmatter, title, warning, prepared line | Revision 2 identity; supersession by reference; Owner direction; revised companion references |
| §1 | Items 1 and 5 |
| §2, §3, §6 | Unchanged |
| §4 | PR-2, PR-3, PR-4, PR-7 amended; PR-8 new; note on live-only prerequisites |
| §5 | Trusted proof, credential custody, credential rotation, minimum permissions, final recheck, connection cleanup and audit rows; prohibitions extended; new §5A and §5B |
| §7 | §7.1 to §7.3 unchanged; §7.4 and §7.5 amended; new §7.6 |
| §8 | Two recovery rows |
| §9 | Reuse list; U03-T01, T08, T11, T12, T21, T22, T23 amended; U03-T03 split into T03a to T03c; U03-T24 to T29 new |
| §10 | Unchanged |
| §11 | Decisions replaced by recorded directions and coordinated references |
| §12, §13 | Templates updated to revision 2 |
| §14, §15, §16 | New |

**Revision 2 → revision 3 change map.**

| Section | Change | Finding |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 3 identity; S5 remediation scope; companion revisions | Consistency |
| §1 | Item 1: SUS-1 r4 references; primitive and publication records | S4-01, S4-02, S4-05, S4-06 |
| §5 | Trusted-proof, credential-rotation, final-recheck, connection-cleanup (T2) and audit rows | S4-01, S4-04, S4-06, S4-09, E7 |
| §5A | Rewritten: activation model, T2, restart table | S4-04 |
| §5B | Rewritten: authorization and reservation primitive with synthetic enqueue | S4-01 |
| §5C, §5D | New: publication records; audit custody and diagnostics | S4-02, S4-09 |
| §6A, §6B | New: admission semantics; back-channel deadline and worker budget | S4-08, S4-07 |
| §7.1 | Function-count precision | S4-10 |
| §7.6 | Rewritten: G1/G2/G3, residuals, least-privilege conflict | S4-03 |
| §9 | Reuse list; U03-T08, T11, T12, T16, T22, T25 amended; U03-T30 to T43 new | All |
| §11 | S5 directions paragraph | Directions |
| §12, §13 | Templates updated to revision 3 | Consistency |
| §14 | E1, E2, E3, E6, E7, E11, E14 revised; E15 to E19 new | S4-01, S4-02, S4-03, S4-04, S4-06, S4-07, S4-08, S4-09 |
| §15, §16 | Revision 3 dispositions; this map | — |
| §2, §3, §4, §6 (table), §7.2 to §7.5, §8, §10 | Unchanged except reference updates from SUS-1 r3 to r4 and stack ADR r2 to r3 where they appear | — |
