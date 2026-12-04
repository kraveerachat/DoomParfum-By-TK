---
id: POST30-U03-CONTRACT-1
revision: 2
supersedes_candidate: "POST30-U03-CONTRACT-1 revision 1, SHA-256 c0bcfe72c766841b5e8d52dd18ddc69638f69c6403ae10be62041cbff22736e8 (file Post_PR30_U03_Application_Principal_Contract.md, kept unchanged)"
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-11-30
timezone: Asia/Bangkok
tags: [doomparfum, application, p30-u03, principal, authorization, security, keycloak, public-safe]
source_of_truth: "../../README.md"
---

# P30-U03 — Genuine application principal and least-privilege boundary: contract POST30-U03-CONTRACT-1, revision 2 (PROPOSED)

> [!WARNING]
> **PROPOSED contract for review. Implementation NOT AUTHORIZED.** Revision 2 makes the targeted corrections the Owner directed on 2026-11-30 (register revision 2): U03-IR-01 (complete effective privileges), U03-IR-02 (credential rotation and active connections), U03-IR-03 (membership and test-oracle consistency), the Keycloak authentication-compatibility changes, and the directly necessary consistency corrections listed in §16. Revision 1 stays unchanged in [[Post_PR30_U03_Application_Principal_Contract]]. The Owner's U03-D1 to U03-D9 answers are recorded as **design directions** (§11); they are not acceptance of this exact contract. P30-U03 has no U01 prerequisite ([[Post_PR30_Dependency_and_Gate_Map]]). This contract allocates no global task ID, creates no branch, installs nothing, connects to no database, and creates no role, credential, grant, schema, migration, certificate or account. Live database state, roles, grants and actual row-security enforcement are **NOT REVALIDATED**; every statement about the database below is from static reading of the repository's migrations and code at `main` `a926385`. Every test is **SPECIFIED / NOT RUN**. **Operational / implementation authorization: NONE.**

Revision 1 prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`; revision 2 in DPT-PLAN-011 S4 (2026-11-30) by Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`. Normative inputs: the pinned [[Post_PR30_Principal_and_Authorization_Plan]] (principal annex and session profile, accepted as design by APP-04), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1 and POST30-READ-BUDGET-1, accepted as design by APP-06), APP-07 no-store/no-offline, [[Post_PR30_Backend_Stack_ADR_r2]] (candidate stack and Keycloak evaluation, PROPOSED) and [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r3]] §4A, §4B and §11 (PROPOSED; APP-03 not accepted). Every authentication and session requirement that U03 consumes from SUS-1 is restated or referenced here and reconciled with the principal annex in §5; U03 does not depend on APP-03 being accepted. Where this contract and a frozen annex differ, the frozen annex governs.

## 1. Exact proposed scope

U03 delivers the **principal and session boundary of the read service**, and the **database role boundary** that a later repository (U05) uses. In detail:

1. **Authentication transaction and session authority** in the read service: the OIDC authorization-code + PKCE S256 transaction (SUS-1 r3 §4A AT-01 to AT-15) with the proof-validation profile (SUS-1 r3 §4B PV-01 to PV-18) against the Keycloak candidate, session issuance, verification, rotation, idle and absolute expiry, generation and revocation, all in service memory for the single-instance pilot; and the **session-generation coordination primitive** that a future U06 final gate consumes (§5B). *(r2)*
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
| PR-4 | *(r2)* Identity provider: direction **self-hosted OIDC, Keycloak** recorded; the provider items the contract depends on (stack ADR r2 KC-D1, KC-D3, KC-D4: register D-KC-A) accepted. The infrastructure items KC-D2, KC-D5 to KC-D7 (D-KC-C) are needed only before a real Keycloak instance is created | Open |
| PR-5 | A separate Owner implementation authorization: task ID, branch, allowed files, disposable-database and container permission (template §13) | Open |
| PR-6 | For provisioning (separately from implementation): operational authorization to create the LOGIN, credential, `dpt.users` row and private scope on the target database | Open |
| PR-7 | *(r2)* **Required** before PR-6 (direction U03-D9): an authorized read-only revalidation of the live roles, memberships, grants, policies, ownership, default privileges and authentication configuration (§7.5, §7.6). This revision does **not** authorize it | Open |
| PR-8 | *(new in r2)* Before PR-6 and any live integration: the DoomParfum PostgreSQL server at ≥ 16.16 (last recorded 16.15; stack ADR r2 §4.9), upgraded and revalidated under its own operational authorization | Open |

Not prerequisites for U03: P30-U01 (r14 review), DATA rows, APP-03 acceptance (U03's service is reachable only through the UI server once U07 exists; U03 tests call the service directly in a disposable environment). Not a prerequisite for disposable U03 implementation either: PR-6, PR-7 and PR-8, which concern the live database only.

## 5. Principal and authorization boundary

| Element | Contract |
|---|---|
| Trusted authentication proof | *(r2)* An ID token obtained by the service itself from the pinned Keycloak token endpoint through the authorization-code flow with PKCE S256, accepted only under SUS-1 r3 §4B PV-01 to PV-18: `max_age=300` requested; `auth_time` required, integer, ≤ 300 s old, not in the future beyond 30 s, not after `iat`; `iat`, `exp`, `nbf` (if present) checked with the 30 s tolerance only in the frozen direction; one allowed signing algorithm passed explicitly to the library; `none`, HMAC and unknown keys refused; header and payload token types checked; `iss` (authorization response and ID token) byte-equal to the pinned issuer; `aud` exactly the client; `azp` (if present) the client; `nonce`; `at_hash` if present. Bound to the initiating browser by the transaction of SUS-1 r3 §4A. The access token is never proof. Browser-supplied identity fields are never trusted. Reconciled with the principal annex: proof age ≤ 5 minutes, clock tolerance ≤ 30 s for provider proof only, flow/`state`/`nonce` ≤ 5 minutes and single use, "token type, signature/issuer/audience/authorized-party checks, exp/nbf/iat/auth_time policy" |
| Immutable subject identity | The pair (pinned issuer, provider `sub`). E-mail, name and other mutable claims are never identity and never used for account linking |
| Subject → application actor binding | A versioned, Owner-approved binding record, server-only and runtime-mounted: issuer, subject, application actor reference, LOGIN name, credential reference, credential generation, allowed scope references, binding version. A subject with no binding is refused with the fixed failure; no auto-enrolment |
| Genuine initial PostgreSQL LOGIN | One NOLOGIN-group member LOGIN per approved subject. Its name is an opaque identifier (for example `dpta_` plus random base32), never derived from the provider subject or an e-mail, and equals the `dpt.users.auth_subject` text, so `dpt_guard.principal_id()` (which matches `auth_subject` to `session_user`) resolves it |
| Credential custody | *(r2; direction U03-D3)* A SCRAM-SHA-256 password of ≥ 32 random bytes per LOGIN, stored only as a runtime-mounted secret file readable by the service user; never in the repository, image, environment dump or log. Transport *(direction U03-D4)*: TLS with `sslmode=verify-full` against the local CA, so the server's identity is verified before the password exchange; the `pg_hba` rule for application LOGINs is `hostssl … scram-sha-256` on the internal network only (live rule NOT REVALIDATED) |
| Credential rotation | *(r2: corrected; U03-IR-02)* Revision 1 said "connections are per request, so no old-credential connection survives". That is **wrong**: in PostgreSQL, changing a role's password or setting `NOLOGIN` affects only **new** authentications; sessions already authenticated keep running. Rotation is therefore the ordered lifecycle of §5A, with outstanding leases tracked and drained or discarded before admission is re-enabled |
| Clean private scope | A new `user_private` access scope owned by the new application user, created by provisioning. Existing operator-owned scopes, rows and history are never reassigned; intake of reviewed data into this scope is a later, separately approved unit (U04) |
| Minimum application permissions | *(r2; direction U03-D6)* The group role `dpt_catalogue_reader` of §7.3, whose **complete effective** privileges, including those inherited from `PUBLIC` and PostgreSQL defaults, are the manifest of §7.6. Direct grants are only `USAGE ON SCHEMA dpt_guard` and `EXECUTE ON FUNCTION dpt_guard.principal_id()`, and only if the session-status check needs them; no table, view, column or other function privilege in U03 |
| Session issuance, expiry, generation, revocation | Principal-plan profile: 32-byte random secret, `__Host-` cookie, SameSite=Strict; verifier (SHA-256 of the secret) stored server-side; 15 min idle, 8 h absolute, no extension past absolute; rotation on authentication; ≤ 3 active sessions per subject; generation counter incremented on end, revocation, privilege or binding change; one atomic update at the authority |
| Authorization before lookup | U03 supplies a reconstructed `RequestContext.v1` (actor, LOGIN, allowed scopes, session generation, policy version) and a connection that is the genuine LOGIN. Every data authorization (scope, object, field, use, rights) is the repository's duty (U05) and the database's (RLS), applied inside the query before filter, sort, page or count |
| Final authorization recheck | *(r2)* U03 provides the **session-generation coordination primitive** of §5B: lease admission, the atomic publication commit shared with revocation, and the UI publication confirmation. A changed generation, binding version or credential generation discards the prepared response at the commit, whether the change came before or after the U06 rights recheck; the 100 ms bound is never a grace period |
| Connection acquisition and cleanup | Dedicated physical connection per request; acquisition ≤ 500 ms; on open, the admission checks of §7.4; READ COMMITTED READ ONLY with `SET LOCAL` statement (≤ 3000 ms, capped by the remaining deadline), lock (≤ 1000 ms) and idle-in-transaction (≤ 2000 ms) timeouts and `row_security = on`; total deadline 5000 ms; afterwards rollback and close. On cancellation, timeout, disconnect or logout: `cancel_safe` with ≤ 1000 ms, then close; on any uncertainty, discard. Never reused, never pooled, never shared across subjects. *(r2)* Four states are distinguished and recorded per lease: **cancellation requested** (`cancel_safe` sent), **cancellation acknowledged** (the server reported the query cancelled or the call returned), **physical close** (the client closed its socket), and **confirmed backend termination** (the backend process is known to be gone). The first three are achieved by the client. The fourth needs a server-side action: PostgreSQL lets a role cancel or terminate backends **of its own role** (`pg_cancel_backend`/`pg_terminate_backend` are executable by `PUBLIC` by default and check role membership, and a role is a member of itself) and shows its own role's sessions in `pg_stat_activity`; signalling or inspecting **other** roles' backends needs `pg_signal_backend` or `pg_read_all_stats`, which the application LOGIN must never hold (§7.6). Whether the service may use the same-role path for §5A step R4 is a §14 value; otherwise confirmed termination is an operator action |
| Safe failure | Fixed `Post30SafeError.v1` codes only; no SQLSTATE, constraint name, role name, LOGIN, subject or stack trace reaches the response or an unrestricted log. An admission check failure on a connection yields `temporarily_unavailable` and stops further connections for that LOGIN until an operator clears it |
| Audit and sensitive data | Only the principal plan's safe fields: opaque request correlation, server-only pseudonymous actor reference, operation class, gate result, policy version, bounded timestamp. Never tokens, cookies, codes, `state`, `nonce`, PKCE verifiers, transaction handles, `session_state`, credentials, query text or concealed identifiers. *(r2; direction U03-D7)* **Bounded process log only**: no persistent audit store is authorized; the exact size bound is a §14 value |

**Retained prohibitions (unchanged, all enforced by tests in §9):** no shared administrator connection; no privileged fetch followed by application-side filtering; no `SET ROLE`, `SET SESSION AUTHORIZATION`, GUC-only identity or unauthenticated supplied subject as a substitute for a genuine LOGIN; no reassignment of operator-owned history; no cross-subject credential or connection reuse; no direct frontend database access. *(r2)* Keycloak roles, groups, e-mail addresses and other claims never become database authority or a binding input (stack ADR r2 §7.3); the test-only identity provider of §14 never exists in a runtime build.

### 5A. Credential rotation and active connections (new in r2; U03-IR-02)

**Lease tracking.** The service records every outstanding database lease in the session authority: lease ID, session, LOGIN, credential generation, physical-connection identity (the server's backend process ID as reported at open, used only for operator correlation), state (`OPEN`, `CANCEL_REQUESTED`, `CANCEL_ACKED`, `CLOSED`, `DISCARDED`) and timestamps. A lease leaves the table only after `CLOSED` or `DISCARDED`.

| Step | Action | Authority | Completion evidence |
|---|---|---|---|
| R1 | **Stop new admissions** for the affected binding: mark the binding `ROTATING`; every new request for it is refused (`temporarily_unavailable`) before a connection is opened | Service (on an operator signal) | No `OPEN` transition for that binding after the mark |
| R2 | **Revoke the affected application sessions**: one atomic end-and-increment per session bound to that LOGIN and credential generation (the same lock as the publication commit, §5B), so no prepared response can commit | Service | Every such session `revoked`; generations incremented |
| R3 | **Cancel active work**: `cancel_safe` (≤ 1000 ms) for every `OPEN` lease of that LOGIN | Service | Each lease `CANCEL_ACKED`, or timed out |
| R4 | **Close or discard** each lease's physical connection; a lease whose cancellation timed out or whose state is uncertain is `DISCARDED` (socket closed, never reused). Where confirmed backend termination is required (a cancellation timed out, or the close cannot be confirmed), either (candidate T1) the service uses PostgreSQL's same-role rule, before R5 and with the still-valid credential, to terminate exactly the recorded backend process IDs of that LOGIN and confirms in `pg_stat_activity` that none remains, or (T2) the **operator** does so under a separately authorized procedure. The application reader never holds `pg_signal_backend`, `pg_read_all_stats` or any other predefined role (§7.6); T1 uses no privilege beyond PostgreSQL's default and is selected or rejected in §14 | Service (T1) or operator (T2) | All leases `CLOSED`/`DISCARDED`; no backend of that LOGIN remains (record of each termination) |
| R5 | **Rotate the database credential** (`ALTER ROLE … PASSWORD …`, SCRAM-SHA-256) | Operator, separate authority | Operator record |
| R6 | **Update the versioned binding and credential generation** (new binding version, credential generation + 1) and remount the new secret file; the service reloads its credential set | Operator, then service | Service reports the new credential generation; the old one is no longer loaded |
| R7 | **Verify the old credential cannot authenticate**: a probe connection with the old secret is refused by the server | Operator or service self-test | Recorded refusal |
| R8 | **Re-enable admission** for the binding only after R2 to R7 all completed | Service (on an operator signal) | Binding `ACTIVE`; first admission uses the new generation |

**Publication safety.** A response prepared under the old credential generation can never commit, because R2 increments every affected session's generation and the commit compares the credential generation too (§5B). This holds even if R3 or R4 is slow.

**Failure and recovery.** If any step does not complete (cancellation timeout without termination, the probe in R7 succeeds, the secret remount fails), the binding stays `ROTATING` and admission stays off: fail closed, never a partial re-enable. Recovery is to repeat from the failed step; if the old credential was compromised, the operator may set the LOGIN `NOLOGIN` while recovering (this blocks new authentications only; existing backends still need R4). Restarting the service ends all sessions and drops all leases' sockets, but does not by itself prove that backends are gone; R4's operator termination still applies when required.

**No cross-subject interruption.** Every step is scoped to one binding and LOGIN; other subjects' sessions, leases and connections are untouched.

### 5B. Session-generation coordination primitive (new in r2; consumed by SUS-1 r3 §11 and a future U06)

| Operation | Contract |
|---|---|
| `admit(session) → lease` | Under the session lock: session active, binding `ACTIVE`, in-flight and rate limits respected; records `g_req` (generation), binding version and credential generation in a new lease `ADMITTED` |
| `commit(lease, epochs) → PUBLISHED / REVOKED` | Under the same lock, O(1), no I/O: session active ∧ generation = `g_req` ∧ binding version and credential generation unchanged ∧ each supplied epoch token equal to the authority's current value → `PUBLISHED`; otherwise `REVOKED`. The caller sends the buffer only after `PUBLISHED`, with no other `await` in between. U03 tests it with synthetic epoch tokens; U06 supplies real ones |
| `revoke(session or binding, reason)` | Under the same lock: state change, generation + 1, every non-`PUBLISHED` lease → `REVOKED`, cancellation signalled; returns only after the lock is released |
| `confirm(publication handle) → ok / refused` | Under the same lock: handle unused, lease `PUBLISHED`, session active and generation = `g_req` → `ok` and the handle is marked used; otherwise `refused` |
| Single instance | One process only; start-up refuses more than one worker. A multi-instance authority is **BLOCKED** pending its own contract |
| Not in U03 | Rights and selection recheck content, catalogue publication, cursors (U05, U06); UI placement of `confirm` (U07) |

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

## 7. Database contract compatibility (static reading only)

### 7.1 What exists in the repository

| Item | Static finding (migrations 001–008, `database/matching_input.py`) |
|---|---|
| Roles | Five roles created NOLOGIN, NOSUPERUSER, NOBYPASSRLS: `dpt_owner`, `dpt_runtime`, `dpt_writer`, `dpt_curator`, `dpt_anonymous` (`001_identity.sql`). No LOGIN role is created by any migration |
| Identity | `dpt.users(auth_subject unique)`, `dpt.access_scopes(kind public/shared/user_private, one public, one user_private per owner)`, `dpt.scope_members(reader/editor, revoked_at)` |
| Principal resolution | `dpt_guard.principal_id()` (SECURITY DEFINER, fixed `search_path`) selects `users.id` where `auth_subject = session_user::text`. `session_user` is the authenticated LOGIN even inside a definer function |
| Row security | ENABLE and FORCE row-level security on 47 tables; 203 policies. Every one of the 47 read policies is `FOR SELECT TO dpt_runtime, dpt_curator`; 15 further read policies target `dpt_anonymous`; write policies target `dpt_writer` |
| Table grants | `SELECT ON ALL TABLES IN SCHEMA dpt TO dpt_runtime, dpt_curator`; full DML to `dpt_writer`; selected catalogue tables and some `dpt.sources` columns to `dpt_anonymous` |
| Function grants | Guard functions (`principal_id`, `is_curator`, `can_read_scope`, `can_write_scope`, `entity_visible`, `can_use_asset`, `readable_record`, `public_scope`) EXECUTE to all five roles; `matching_visible` to `dpt_runtime`, `dpt_curator`; 30 SECURITY DEFINER functions in total |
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
| Disposable test database | *(r2)* A fresh PostgreSQL **16.16 or later** instance (candidate image in stack ADR r2 §3) created from migrations 001–008 plus the candidate 009, with synthetic users, scopes and rows only (no copy of live or private data), created and destroyed per test run in an isolated container network. Needs the implementation authorization's container permission |
| Authentication configuration | The target `pg_hba` rule for application LOGINs (`hostssl`, SCRAM-SHA-256, internal network only; `sslmode=verify-full` per U03-D4) |

*(r2)* Each privilege statement in this contract is labelled by how it can be known: **S** = provable from repository source (static reading of 001–008 and the candidate 009); **D** = needs the disposable test database (effective privileges, PostgreSQL defaults, the behaviour of this server version); **L** = the actual live state, knowable only through the separately authorized revalidation. An S statement is never presented as L.

### 7.6 Complete effective-privilege manifest (new in r2; U03-IR-01)

**Direct ACL entries are not effective privileges.** A role's effective privileges also come from `PUBLIC`, from PostgreSQL's built-in defaults (which are **not** "no privilege"), from inherited memberships, from ownership and from security-definer functions it can call. The manifest below covers the group `dpt_catalogue_reader` (G) and a per-subject LOGIN (L) together. U03-T11 compares the disposable database against every row; the start-up self-check repeats rows M1 to M7.

| Row | Object class | Required effective state for G and L | Source of the state | Known by |
|---|---|---|---|---|
| M1 | Role attributes | G: NOLOGIN. L: LOGIN. Both: NOSUPERUSER, NOCREATEDB, NOCREATEROLE, NOREPLICATION, NOBYPASSRLS; no `VALID UNTIL` reliance; L has a connection limit (§14) and a SCRAM-SHA-256 verifier | 009 (G), provisioning (L) | S for G; D/L for L |
| M2 | Memberships | L → exactly one membership, in G, with INHERIT TRUE, SET FALSE, ADMIN FALSE. G → member of **nothing**. Recursive closure of L = {G}. No membership in `dpt_owner`, `dpt_runtime`, `dpt_writer`, `dpt_curator`, `dpt_anonymous`, any other non-`dpt` role, or any predefined role (`pg_read_all_data`, `pg_write_all_data`, `pg_read_all_settings`, `pg_read_all_stats`, `pg_stat_scan_tables`, `pg_monitor`, `pg_signal_backend`, `pg_read_server_files`, `pg_write_server_files`, `pg_execute_server_program`, `pg_checkpoint`, `pg_use_reserved_connections`, `pg_create_subscription`, `pg_maintain` where present). Neither owns the database, so neither is `pg_database_owner` | 009, provisioning | S for G; D/L |
| M3 | Database | `CONNECT`: effective through `PUBLIC` (PostgreSQL default; migrations 001–008 contain no `ON DATABASE` statement). Needed and accepted. `TEMPORARY`: also effective through `PUBLIC`; **not wanted**, see M8. `CREATE` on the database: none | PostgreSQL defaults | S (no statement); L (any manual change) |
| M4 | Schemas | `dpt_guard`: USAGE only if the session-status check needs `principal_id()`; otherwise none. `dpt`, `dpt_public`, `dpt_ops`: no USAGE (007 grants USAGE only to the five existing roles and revokes `dpt_public`/`dpt_ops` from `PUBLIC`). `public`: USAGE through `PUBLIC` (default), no CREATE (007 `REVOKE CREATE ON SCHEMA public FROM PUBLIC`). `pg_catalog`, `information_schema`: USAGE through `PUBLIC` (default; see M9). CREATE on no schema | 007, PostgreSQL defaults | S; D |
| M5 | Tables, views, columns, sequences | None, in every schema other than the system catalogs: `has_table_privilege`, `has_column_privilege` and `has_sequence_privilege` false for every privilege on every user relation. 007 revokes all `dpt` tables from `PUBLIC`; 008 revokes `dpt_ops.validation_pending` from `PUBLIC`; no grant names G | 007, 008, 009 | S; D |
| M6 | Functions and procedures | In `dpt_guard`: EXECUTE on `principal_id()` only (if M4 grants USAGE). Every other `dpt_guard` function not executable: 007 line 30 revokes `PUBLIC` EXECUTE from every function existing then, 007 and 008 revoke later ones explicitly (008 lines 64–65); complete coverage of all 37 functions is **proven only by the D test**, not by this reading. In `pg_catalog`: PostgreSQL's default `PUBLIC` EXECUTE applies (e.g. `pg_cancel_backend`/`pg_terminate_backend` for same-role backends only, `pg_sleep`, large-object functions); accepted as PostgreSQL's baseline, made inert for writes by M10, and **not** revoked here (a global revoke would affect every role: separate amendment) | 007, 008, PostgreSQL defaults | S partly; D |
| M7 | Security-definer reachability | Of the 30 `SECURITY DEFINER` functions, only `principal_id()` is executable by G/L (if granted); it has a fixed `search_path` and returns only the caller's own user ID. Every other definer function: `has_function_privilege` false | 005–008, 009 | S partly; D |
| M8 | Search path and temporary schema | `search_path` fixed by the service to `pg_catalog, pg_temp` (`pg_temp` last) on every connection; `TEMPORARY` remains effective through `PUBLIC` and is neutralized as described in the M8 rule below | Service configuration; PostgreSQL defaults | D |
| M9 | System catalogs | Readable through `PUBLIC` by PostgreSQL design: role names, function source text, policy definitions, schema structure. Accepted: the repository (and therefore every definition) is public; no secret lives in a catalog. `pg_authid` (password verifiers) is not readable. Other sessions' query text in `pg_stat_activity` is hidden from L unless same-role | PostgreSQL defaults | D |
| M10 | Writes of any kind | None: every U03 connection runs `READ ONLY` transactions (in which PostgreSQL refuses `CREATE`, including temporary tables, large-object creation and writes to non-temporary tables); L also has the role setting `default_transaction_read_only = on` as defence in depth | Service, provisioning | D |
| M11 | Ownership | G and L own no database, schema, relation, sequence, function, type, large object or publication, so they hold no implicit owner privilege | 009, provisioning | S; D/L |
| M12 | Default privileges | No `ALTER DEFAULT PRIVILEGES` in 001–009; PostgreSQL's defaults apply to **future** objects (new functions get `PUBLIC` EXECUTE, new types `PUBLIC` USAGE). Any later migration (U05 onwards) must revoke on creation; U03-T11 re-runs after every migration | 001–009 | S |
| M13 | Row security | No policy names G. With FORCE RLS on all 47 scoped tables and no table privilege (M5), G reads zero rows by two independent controls | 007 | S; D |

**M8 rule (search path and temporary objects).** The `TEMPORARY` privilege that `PUBLIC` holds by default lets L create temporary objects in its own session's `pg_temp` schema. Controls: every service connection sets `search_path` to `pg_catalog, pg_temp` with `pg_temp` **explicitly last**, and every service statement schema-qualifies `dpt_guard.principal_id()`; all migration functions already fix `search_path` with `pg_temp` last (005–008); transactions are `READ ONLY`, so no temporary object can be created by the service; the server must be ≥ 16.16, which fixes CVE-2026-116316 (security-restricted operations creating types in `pg_temp`). Revoking `TEMPORARY ON DATABASE FROM PUBLIC` would remove the privilege for every role, including the five existing roles and any operator tooling that uses temporary tables; its **blast radius is unassessed**, so it is **not** proposed here. If the Owner wants it, it needs a separately reviewed migration amendment (consolidated list, D-PUBLIC).

**What must still be proven.** Rows M2 (for L), M3 (live), M6 (complete function coverage), M7, M8, M9 and M10 need the disposable database (D); every row needs the live revalidation (L) before provisioning.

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

Reused without change: **P30-SEC-01** (forged subject, issuer, audience, unsigned token, supplied overrides), **P30-SEC-03** (admin, BYPASSRLS, owner/writer/curator membership, impersonation), **P30-SEC-04** (`SET ROLE`, GUC, `SET SESSION AUTHORIZATION`, escalation), **P30-SEC-05** (revoked, expired, fixed, rotated session; replay; wrong nonce, state, PKCE, redirect; CSRF), **P30-SEC-06** (interleaving, cancellation, disconnect, failed rollback, no cross-subject reuse), **P30-SEC-13** (every byte, count, depth, node cap −1/cap/+1; duplicate, unknown, coerced keys; invalid encoding — for the U03-owned routes and the shared parser), **P30-SEC-14** (deadline and cancellation at every stage), **P30-SEC-15** (logout and user switch), **P30-SEC-17** (exact grant manifest; forbidden paths fail). Also reused from SUS-1 r3 *(r2: revision updated)*: **APP03-T19 to T26, T35, T36, T40, T42, T44, T45, T49, T50** (authentication transaction and proof) and **T27 to T30, T37, T39, T46 to T48** (revocation and publication commit, service side; the UI-side parts of T37 to T39 belong to U07).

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
| U03-T08 | *(r2: rewritten, U03-IR-02)* Credential rotation through §5A, cases: (a) rotation during an active request; (b) the old credential used for a new connection after R5; (c) a connection authenticated **before** R5 kept open on purpose; (d) cancellation not acknowledged within 1000 ms; (e) partial rotation failure (secret remount fails; the R7 probe succeeds); (f) a request carrying a stale binding version or credential generation; (g) another subject active throughout | (a) its commit fails and its lease ends `CLOSED`/`DISCARDED`; (b) refused by the server; (c) the test first shows the server still serves it after R5 (PostgreSQL behaviour), then that R4 closed or terminated it before R8; (d) lease `DISCARDED` and the backend terminated (T1 or T2) before R8; (e) binding stays `ROTATING`, admission stays off; (f) admission or commit refused; (g) the other subject's sessions, leases and connections unaffected |
| U03-T09 | Per-session and global in-flight limits and the session rate limit | Excess rejected before any connection is opened |
| U03-T10 | Deadline paths: acquisition > 500 ms, statement timeout, lock timeout, cancellation acknowledgement > 1000 ms | Fixed failure; connection discarded; no late result |
| U03-T11 | *(r2: rewritten, U03-IR-01)* **Effective**-privilege comparison of G and L against every row M1 to M13 of §7.6, computed with the `has_*_privilege` functions over every database, schema, relation, column, sequence, function, type and language, the recursive `pg_auth_members` closure with options, ownership of every object class, `pg_default_acl`, and the security-definer list; repeated after each migration | Exact match, including the `PUBLIC`-derived rows (M3, M4, M6, M9) reported explicitly as inherited, not hidden; zero user-relation privileges; only `principal_id()` executable in `dpt_guard`; no membership other than G; no ownership |
| U03-T12 | *(r2)* A U03-only LOGIN attempts to read every `dpt`, `dpt_public` and `dpt_ops` table and view, to call every `dpt_guard` function other than `principal_id()`, to create any object (including a temporary table and a large object) and to `SET ROLE` | Permission denied or read-only refusal for each; never a row; never an object created |
| U03-T13 | `dpt_guard.principal_id()` under the application LOGIN | Returns exactly the bound actor; under an unbound LOGIN returns null and the request fails |
| U03-T14 | Strict parser: duplicate keys, NaN/Infinity, deep nesting beyond 8 (including far beyond the language recursion limit), node count beyond 8192, numeric strings, boolean as integer, wrong timestamp grammar, unknown keys, invalid UTF-8, NUL, surrogates | Each rejected with the fixed error before any database work; no stack trace |
| U03-T15 | Error and log inspection after every negative test | No SQLSTATE, role, LOGIN, subject, token, cookie, code or credential in any response or log |
| U03-T16 | Audit metadata | Only the allowed fields; bounded size |
| U03-T17 | Admission check failure (simulated attribute change) | Connection discarded; further connections for that LOGIN stopped |
| U03-T18 | Provisioning dry run in the disposable database | Creates exactly one LOGIN, one `dpt.users` row and one `user_private` scope; touches no existing row |
| U03-T19 | Rollback rehearsal in the disposable database | Reverse migration removes only the group after members; migrations 001–008 objects unchanged (catalog diff) |
| U03-T20 | Static import and dependency check of `service/` | No `web/` import, no operator write path, only lock-file dependencies |
| U03-T21 | *(r2)* Telemetry | `opentelemetry-api` is exactly 1.45.2; no OpenTelemetry SDK, exporter or instrumentation package is installed or importable; FastAPI's native telemetry is constructed disabled and `NativeTelemetry.enabled()` is false; start-up refuses `FASTAPI_OTEL_AUTO_CONFIGURE` and any `OTEL_*` variable; no outbound telemetry traffic |
| U03-T22 | *(retained; expected observation depends on D-WIN)* Windows development run | Under W2/W3: selector event loop in use, psycopg async operations succeed, ProactorEventLoop refused at start-up. Under W1 (after Owner acceptance only): native start-up refuses with a clear message |
| U03-T23 | *(r2)* libpq implementation and version assertion | Start-up fails closed unless `psycopg.pq.__impl__ == "python"` (Linux container, L2) and `psycopg.pq.version() >= 170000` |
| U03-T24 | *(new in r2)* Proof-validation unit matrix of SUS-1 r3 §4B against a synthetic test issuer (§14) | Every APP03-T42 case refused; the positive control accepted |
| U03-T25 | *(new in r2)* Session-generation primitive (§5B) under a deterministic scheduler: `admit`, `commit`, `revoke`, `confirm` in every interleaving, including revocation between a synthetic recheck and `commit` | No `commit` succeeds after a `revoke` of its session; no `confirm` succeeds for a revoked or uncommitted lease; leases always cleaned up |
| U03-T26 | *(new in r2)* Single-instance guard | Start-up refuses more than one worker or process |
| U03-T27 | *(new in r2)* Server version floor | Admission refuses a server below 16.16 |
| U03-T28 | *(new in r2)* Start-time session disposition and method allowlist at the service (SUS-1 r3 AT-04, AT-11) | Relayed methods other than `POST` (start) and `GET` (callback) refused; AT-11 cases (a) to (d) behave as specified |
| U03-T29 | *(new in r2)* Test-only identity provider containment | The synthetic issuer, its keys and any test switch are absent from the runtime build and image (build-output and dependency scan); the runtime has no code path that accepts an unsigned or test-issued proof |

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

## 12. Contract acceptance wording template — NOT an answer

> Contract: POST30-U03-CONTRACT-1 revision 2 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Decisions: D-U03 <…> (including the §14 values), D-PUBLIC <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 13. Separate implementation authorization template — NOT given

> Task: <task ID allocated by the Owner>. Implements: POST30-U03-CONTRACT-1 revision 2 at SHA-256 <…> with POST30-STACK-ADR-1 revision 2 at SHA-256 <…>. Branch: <name> from `main` <SHA>. Allowed files: <exact list from §3>. Permitted operations: installing the pinned dependencies into an isolated environment; building the service container; creating and destroying a disposable PostgreSQL 16.16-or-later test database from migrations 001–009 with synthetic data only; running the synthetic test issuer of §14 inside the isolated test network. Not permitted: any connection to the live or Owner database, provisioning, credentials for real subjects, a real Keycloak realm or account, deployment, changes outside the allowed files, push or PR without a separate publication authorization. Required evidence: every §9 test and the reused P30-SEC and APP03 tests, with exact commands and results; independent review; Draft PR; Human Owner merge. Date/time and Owner reference: <Owner supplied>.

## 14. Exact remaining values and mechanisms (new in r2)

The contract can honestly be called **exact** only when every row below has an accepted value. Candidate values are this revision's proposals; none is accepted.

| # | Item | Candidate (PROPOSED) | Needed by |
|---|---|---|---|
| E1 | Authentication-transaction capacity | ≤ 64 live globally, ≤ 4 per admission key, ≤ 10 starts per admission key per 60 s; lifetime ≤ 300 s; failed attempts ≤ 5 per admission key per 60 s (frozen) | Contract acceptance (A) |
| E2 | Admission key and rate-limit lifecycle | Key = HMAC-SHA-256 of the client address forwarded by the terminator, under a per-process random key (never logged; on a single loopback host it is effectively one global key, which is stated, not hidden); fixed 60 s windows; state in memory, purged when a window ends; reset on restart | A |
| E3 | Memory limits and cleanup | Sessions ≤ 3 per subject and ≤ 16 in total; transactions per E1; leases ≤ 8 in flight; cursors are U06's; purge of expired records at least every 30 s and on every access; the process's memory limit is a container setting fixed at implementation | A |
| E4 | Session verifier format | Secret: 32 random bytes, base64url, 43 characters (frozen); verifier: SHA-256 of the secret's bytes, compared in constant time; lookup by the verifier; the secret itself is never stored | A |
| E5 | Exact authentication-route parameters | SUS-1 r3 AT-14 (closed sets and lengths) | A |
| E6 | Audit/process log bound and retention | Structured lines of the allowed fields only, ≤ 512 bytes each, in a ring of ≤ 10000 lines in memory plus standard output captured by the container runtime with its own rotation; nothing persistent beyond that (U03-D7) | A |
| E7 | Credential-generation coordination | §5A R1 to R8; termination path T1 (same-role) or T2 (operator) | A |
| E8 | Per-LOGIN connection limit | 9 (8 in flight plus 1 for admission self-checks or R4) | A |
| E9 | Allowed source paths | §3, fixed as an exact file list at implementation authorization | B |
| E10 | Synthetic identity-provider test strategy | A **test-only** OIDC issuer inside the isolated test network (either an in-process stub serving discovery, key set and token endpoints from freshly generated throw-away keys, or a disposable Keycloak 26.8.2 container with a synthetic realm and user), reached through the same code path and TLS validation as production, with its CA file injected only into the test container. No runtime flag, environment variable or code path in the application accepts a test issuer or skips any §4B rule; the runtime image contains none of the test issuer's code or keys (U03-T29) | B |
| E11 | Disposable PostgreSQL version and setup | `postgres:16.16-trixie` at a pinned digest (re-verified), created per test run from migrations 001–009 with synthetic rows, destroyed afterwards, on an internal-only network | B |
| E12 | TLS test strategy without real credentials | A throw-away test CA generated **inside** the test run for the database, the issuer and the internal hops; never reused, never committed, destroyed with the run; negative tests with a wrong CA, wrong host name and expired certificate | B |
| E13 | Runtime and dependency verification prerequisites | Re-verify every stack-ADR pin, digest and advisory at implementation authorization; produce the hash-pinned lock and compare it with the stack ADR r2 §4.1 list; record differences | B |
| E14 | Live prerequisites | PostgreSQL ≥ 16.16 (PR-8); live revalidation (PR-7); provisioning (PR-6); a real Keycloak realm and the Owner's account; the Owner's issuer/`sub` binding | C (each separately authorized) |

## 15. Finding dispositions (new in r2)

No finding is closed by its author; closure needs the independent application-contract review.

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
