---
id: POST30-U03-CONTRACT-1
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-11-29
timezone: Asia/Bangkok
tags: [doomparfum, application, p30-u03, principal, authorization, security, public-safe]
source_of_truth: "../../README.md"
---

# P30-U03 — Genuine application principal and least-privilege boundary: exact contract POST30-U03-CONTRACT-1 (PROPOSED)

> [!WARNING]
> **PROPOSED contract for review. Implementation NOT AUTHORIZED.** Prepared because the Owner accepted the designs of APP-01, APP-02, APP-04 and APP-07 ([[Post_PR30_Owner_Decision_Register]]); P30-U03 has no U01 prerequisite ([[Post_PR30_Dependency_and_Gate_Map]]). This contract allocates no global task ID, creates no branch, installs nothing, connects to no database, and creates no role, credential, grant, schema, migration, certificate or account. Live database state, roles, grants and actual row-security enforcement are **NOT REVALIDATED**; every statement about the database below is from static reading of the repository's migrations and code at `main` `a926385`. Every test is **SPECIFIED / NOT RUN**. **Operational / implementation authorization: NONE.**

Prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`. Normative inputs: the pinned [[Post_PR30_Principal_and_Authorization_Plan]] (principal annex and session profile, accepted as design by APP-04), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1 and POST30-READ-BUDGET-1, accepted as design by APP-06), APP-07 no-store/no-offline, [[Post_PR30_Backend_Stack_ADR]] (candidate stack, PROPOSED) and [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2]] §4A and §11 (PROPOSED; APP-03 not accepted). Where this contract and a frozen annex differ, the frozen annex governs.

## 1. Exact proposed scope

U03 delivers the **principal and session boundary of the read service**, and the **database role boundary** that a later repository (U05) uses. In detail:

1. **Authentication transaction and session authority** in the read service: the OIDC authorization-code + PKCE S256 transaction (SUS-1 r2 §4A AT-01 to AT-10), session issuance, verification, rotation, idle and absolute expiry, generation and revocation, all in service memory for the single-instance pilot.
2. **Subject binding**: an Owner-approved, versioned, server-only binding from (issuer, subject) to application actor, PostgreSQL LOGIN, credential reference and allowed scope references. No auto-enrolment.
3. **Genuine-LOGIN connection broker**: one dedicated physical connection per request, opened with the bound LOGIN's own credential; admission checks of that connection's identity and attributes; transaction setup; cleanup and discard.
4. **U03-owned admission controls**: the session and identity part of request admission, the per-session (2) and global (8) in-flight limits, the session-scoped rate limit (30 per 60 s), and the session/generation recheck used by the final gate.
5. **Database role boundary (a new migration, written in the implementation task)**: a new NOLOGIN group role for application reading that inherits none of the existing roles, with **no table, view or column privileges**. Per-subject LOGIN roles are members of that group only. Data-reading grants and policies belong to U05.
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
| PR-2 | Owner acceptance of the exact stack (POST30-STACK-ADR-1), including ST-D1 to ST-D7 | Open |
| PR-3 | Owner acceptance of this contract, including U03-D1 to U03-D9 (§11) | Open |
| PR-4 | An identity provider or proof profile selected (ST-D2) and, for an external provider, an account and its controlled egress decided | Open |
| PR-5 | A separate Owner implementation authorization: task ID, branch, allowed files, disposable-database and container permission (template §13) | Open |
| PR-6 | For provisioning (separately from implementation): operational authorization to create the LOGIN, credential, `dpt.users` row and private scope on the target database | Open |
| PR-7 | Optional but recommended before PR-6: an authorized read-only revalidation of the live roles, memberships, grants, policies and authentication configuration (§7.5) | Open |

Not prerequisites for U03: P30-U01 (r14 review), DATA rows, APP-03 acceptance (U03's service is reachable only through the UI server once U07 exists; U03 tests call the service directly in a disposable environment).

## 5. Principal and authorization boundary

| Element | Contract |
|---|---|
| Trusted authentication proof | An ID token obtained by the service itself through the authorization-code flow with PKCE S256, validated against the pinned issuer, client identifier, key set and algorithm allowlist, with `state`, `nonce`, `aud`, `azp`, `exp`, `iat` and `auth_time` checks (proof age ≤ 5 min, provider clock tolerance ≤ 30 s), bound to the initiating browser by the transaction of SUS-1 r2 §4A. Browser-supplied identity fields are never trusted |
| Immutable subject identity | The pair (pinned issuer, provider `sub`). E-mail, name and other mutable claims are never identity and never used for account linking |
| Subject → application actor binding | A versioned, Owner-approved binding record, server-only and runtime-mounted: issuer, subject, application actor reference, LOGIN name, credential reference, credential generation, allowed scope references, binding version. A subject with no binding is refused with the fixed failure; no auto-enrolment |
| Genuine initial PostgreSQL LOGIN | One NOLOGIN-group member LOGIN per approved subject. Its name is an opaque identifier (for example `dpta_` plus random base32), never derived from the provider subject or an e-mail, and equals the `dpt.users.auth_subject` text, so `dpt_guard.principal_id()` (which matches `auth_subject` to `session_user`) resolves it |
| Credential custody | Candidate: a SCRAM-SHA-256 password of ≥ 32 random bytes per LOGIN, stored only as a runtime-mounted secret file readable by the service user; never in the repository, image, environment dump or log (U03-D3 alternative: client-certificate authentication) |
| Credential rotation | Operator-run under separate authority: set the new credential, increment the credential generation in the binding, restart or reload the service's credential set; connections are per request, so no old-credential connection survives; sessions bound to the old credential generation are revoked |
| Clean private scope | A new `user_private` access scope owned by the new application user, created by provisioning. Existing operator-owned scopes, rows and history are never reassigned; intake of reviewed data into this scope is a later, separately approved unit (U04) |
| Minimum application permissions | The group role of §7.3: schema usage needed to call `dpt_guard.principal_id()` and nothing else; no table, view, column or other function privilege in U03 |
| Session issuance, expiry, generation, revocation | Principal-plan profile: 32-byte random secret, `__Host-` cookie, SameSite=Strict; verifier (SHA-256 of the secret) stored server-side; 15 min idle, 8 h absolute, no extension past absolute; rotation on authentication; ≤ 3 active sessions per subject; generation counter incremented on end, revocation, privilege or binding change; one atomic update at the authority |
| Authorization before lookup | U03 supplies a reconstructed `RequestContext.v1` (actor, LOGIN, allowed scopes, session generation, policy version) and a connection that is the genuine LOGIN. Every data authorization (scope, object, field, use, rights) is the repository's duty (U05) and the database's (RLS), applied inside the query before filter, sort, page or count |
| Final authorization recheck | U03 provides the session/generation/binding recheck that the U06 final gate calls ≤ 100 ms before enqueue; a changed generation or binding discards the prepared response |
| Connection acquisition and cleanup | Dedicated physical connection per request; acquisition ≤ 500 ms; on open, the admission checks of §7.4; READ COMMITTED READ ONLY with `SET LOCAL` statement (≤ 3000 ms, capped by the remaining deadline), lock (≤ 1000 ms) and idle-in-transaction (≤ 2000 ms) timeouts and `row_security = on`; total deadline 5000 ms; afterwards rollback and close. On cancellation, timeout, disconnect or logout: `cancel_safe` with ≤ 1000 ms, then close; on any uncertainty, discard. Never reused, never pooled, never shared across subjects |
| Safe failure | Fixed `Post30SafeError.v1` codes only; no SQLSTATE, constraint name, role name, LOGIN, subject or stack trace reaches the response or an unrestricted log. An admission check failure on a connection yields `temporarily_unavailable` and stops further connections for that LOGIN until an operator clears it |
| Audit and sensitive data | Only the principal plan's safe fields: opaque request correlation, server-only pseudonymous actor reference, operation class, gate result, policy version, bounded timestamp. Never tokens, cookies, codes, credentials, query text or concealed identifiers. Sink and retention are **UNSELECTED** (U03-D7); until decided, nothing persistent beyond the process's bounded log |

**Retained prohibitions (unchanged, all enforced by tests in §9):** no shared administrator connection; no privileged fetch followed by application-side filtering; no `SET ROLE`, `SET SESSION AUTHORIZATION`, GUC-only identity or unauthenticated supplied subject as a substitute for a genuine LOGIN; no reassignment of operator-owned history; no cross-subject credential or connection reuse; no direct frontend database access.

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

`session_user = current_user = ` the bound LOGIN; the LOGIN is not superuser, not BYPASSRLS, not CREATEROLE, not CREATEDB, not REPLICATION; it is a member of the application group and of **no** other `dpt_*` role (checked through `pg_has_role` for MEMBER and USAGE, and through `pg_auth_members` for SET and INHERIT options); `current_database()` and the server identity equal the configured values; `row_security` is `on`; `dpt_guard.principal_id()` returns the bound actor. Any failure: discard the connection, fixed failure, stop further connections for that LOGIN (§5 Safe failure). A full privilege-manifest comparison is a test (U03-T11), not a per-request check.

### 7.5 Required future verification (each separately authorized)

| Verification | Purpose |
|---|---|
| Read-only revalidation of the live database: server version, `pg_roles`, `pg_auth_members`, table/column/function grants, `pg_policies`, schema ownership, `pg_hba_file_rules`, `password_encryption` | Prove that the live state matches migrations 001–008 before provisioning; nothing inferred until then |
| Disposable test database | A fresh PostgreSQL 16 instance created from migrations 001–008 plus the candidate 009, with synthetic users, scopes and rows only (no copy of live or private data), created and destroyed per test run in an isolated container network. Needs the implementation authorization's container permission |
| Authentication configuration | The target `pg_hba` rule for application LOGINs (SCRAM-SHA-256 over the internal network; TLS mode per U03-D4) |

## 8. Recovery and rollback

| Situation | Action (each under the appropriate authority) |
|---|---|
| Disable the application | Stop the read service: every session ends (memory store); no data is affected |
| Revoke one subject | Remove its binding (new binding version) and revoke its sessions; `ALTER ROLE … NOLOGIN` by an operator; drop or rotate its credential |
| Credential compromise | Rotate the credential (§5), revoke all sessions of that LOGIN, review audit metadata |
| Roll back the migration | A new reverse migration (never editing 009 in place) that drops the group role only after every member LOGIN has been dropped or detached; no existing role, grant, policy or row is touched |
| Preserve | Operator subjects, scopes, source evidence, holds, proposals, selections, receipts and all migrations 001–008 |

No destructive script is authorized by this contract.

## 9. Acceptance tests and negative controls (SPECIFIED / NOT RUN)

Reused without change: **P30-SEC-01** (forged subject, issuer, audience, unsigned token, supplied overrides), **P30-SEC-03** (admin, BYPASSRLS, owner/writer/curator membership, impersonation), **P30-SEC-04** (`SET ROLE`, GUC, `SET SESSION AUTHORIZATION`, escalation), **P30-SEC-05** (revoked, expired, fixed, rotated session; replay; wrong nonce, state, PKCE, redirect; CSRF), **P30-SEC-06** (interleaving, cancellation, disconnect, failed rollback, no cross-subject reuse), **P30-SEC-13** (every byte, count, depth, node cap −1/cap/+1; duplicate, unknown, coerced keys; invalid encoding — for the U03-owned routes and the shared parser), **P30-SEC-14** (deadline and cancellation at every stage), **P30-SEC-15** (logout and user switch), **P30-SEC-17** (exact grant manifest; forbidden paths fail). Also reused from SUS-1 r2: **APP03-T19 to T26** (authentication transaction) and **T27 to T30** (revocation).

U03-specific additions:

| ID | Test | Required observation |
|---|---|---|
| U03-T01 | Connection admission with a LOGIN that is also a member of `dpt_runtime`, `dpt_curator`, `dpt_writer`, `dpt_owner` or `dpt_anonymous` (one case each) | Refused before any operation statement |
| U03-T02 | Admission with a superuser, BYPASSRLS, CREATEROLE, CREATEDB or REPLICATION LOGIN | Refused |
| U03-T03 | Membership granted with SET TRUE: attempt `SET ROLE` to the group or any other role | Refused at admission (membership option check) and by the server |
| U03-T04 | Two subjects with interleaved requests and failures | Every connection's `session_user` equals its own subject's LOGIN; no credential, connection or result reuse |
| U03-T05 | Subject with no binding, a stale binding version, or a binding naming another LOGIN | Fixed failure; no connection opened |
| U03-T06 | Session lifecycle: idle 15 min, absolute 8 h, rotation on authentication, ≤ 3 sessions per subject, generation increment on end and revocation | Each bound holds at the boundary values |
| U03-T07 | Service restart | All sessions invalid; no session survives in any store |
| U03-T08 | Credential rotation | Old credential refused; sessions of the old credential generation revoked |
| U03-T09 | Per-session and global in-flight limits and the session rate limit | Excess rejected before any connection is opened |
| U03-T10 | Deadline paths: acquisition > 500 ms, statement timeout, lock timeout, cancellation acknowledgement > 1000 ms | Fixed failure; connection discarded; no late result |
| U03-T11 | Grant-manifest comparison of the group and a member LOGIN against the 009 manifest | Exact match; zero table, view or column privileges; no PUBLIC function EXECUTE added |
| U03-T12 | A U03-only LOGIN reads any `dpt` table or `dpt_public` view | Permission denied or zero rows; never a row |
| U03-T13 | `dpt_guard.principal_id()` under the application LOGIN | Returns exactly the bound actor; under an unbound LOGIN returns null and the request fails |
| U03-T14 | Strict parser: duplicate keys, NaN/Infinity, deep nesting beyond 8 (including far beyond the language recursion limit), node count beyond 8192, numeric strings, boolean as integer, wrong timestamp grammar, unknown keys, invalid UTF-8, NUL, surrogates | Each rejected with the fixed error before any database work; no stack trace |
| U03-T15 | Error and log inspection after every negative test | No SQLSTATE, role, LOGIN, subject, token, cookie, code or credential in any response or log |
| U03-T16 | Audit metadata | Only the allowed fields; bounded size |
| U03-T17 | Admission check failure (simulated attribute change) | Connection discarded; further connections for that LOGIN stopped |
| U03-T18 | Provisioning dry run in the disposable database | Creates exactly one LOGIN, one `dpt.users` row and one `user_private` scope; touches no existing row |
| U03-T19 | Rollback rehearsal in the disposable database | Reverse migration removes only the group after members; migrations 001–008 objects unchanged (catalog diff) |
| U03-T20 | Static import and dependency check of `service/` | No `web/` import, no operator write path, only lock-file dependencies |
| U03-T21 | Telemetry | No OpenTelemetry SDK or exporter installed; no outbound telemetry traffic |
| U03-T22 | Windows development run | Selector event loop in use; psycopg async operations succeed; ProactorEventLoop refused at start-up |
| U03-T23 | libpq version assertion | Start-up fails closed if `psycopg.pq.version()` < 170000 |

Evidence status: **0 run.** Historical offline suites are not fresh evidence for any row.

## 10. Independent review requirements

- Before implementation authorization: an independent review of this contract and the stack ADR by a reviewer who did not author them (this session's model family authored them).
- After implementation, before merge: independent review of the exact candidate code, the 009 migration, the provisioning runbook and the test evidence, on a disposable database.
- Security claims about live behaviour require the §7.5 verifications; a passing disposable test is not live-state evidence.
- These reviews are application-security reviews of U03. They are unrelated to the DPT-GATE-012 / U01 G-IND review and cannot satisfy it.

## 11. Remaining Owner decisions before U03 implementation

| ID | Decision | Options (recommendation first) |
|---|---|---|
| U03-D1 | Accept the stack ADR and its choices ST-D1 to ST-D7 | See [[Post_PR30_Backend_Stack_ADR]] §4 |
| U03-D2 | Identity provider or proof profile (= ST-D2) | External OIDC provider; self-hosted OIDC provider; local passkey / WebAuthn |
| U03-D3 | Database credential type | SCRAM-SHA-256 password file; client certificate |
| U03-D4 | Database connection transport | `sslmode=verify-full` with a local certificate authority; plaintext on the isolated single-host `db_internal` network (pilot only) |
| U03-D5 | Session store (= ST-D5) | In-memory single instance; session table with a separate write principal |
| U03-D6 | Group role name and the exact 009 privilege list (§7.3) | As proposed, or revised |
| U03-D7 | Audit sink and retention | Bounded process log only; a reviewed persistent store with access and retention rules |
| U03-D8 | Number and identity of approved subjects for the pilot | One (the Owner); more |
| U03-D9 | Whether to authorize the read-only live revalidation (PR-7) before provisioning | Yes (recommended); no |

## 12. Contract acceptance wording template — NOT an answer

> Contract: POST30-U03-CONTRACT-1 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Decisions: U03-D1 <…> … U03-D9 <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 13. Separate implementation authorization template — NOT given

> Task: <task ID allocated by the Owner>. Implements: POST30-U03-CONTRACT-1 at SHA-256 <…> with POST30-STACK-ADR-1 at SHA-256 <…>. Branch: <name> from `main` <SHA>. Allowed files: <exact list from §3>. Permitted operations: installing the pinned dependencies into an isolated environment; building the service container; creating and destroying a disposable PostgreSQL 16 test database from migrations 001–009 with synthetic data only. Not permitted: any connection to the live or Owner database, provisioning, credentials for real subjects, external provider accounts, deployment, changes outside the allowed files, push or PR without a separate publication authorization. Required evidence: every §9 test and the reused P30-SEC tests, with exact commands and results; independent review; Draft PR; Human Owner merge. Date/time and Owner reference: <Owner supplied>.
