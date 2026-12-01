---
id: POST30-U03-CONTRACT-1
revision: 4
supersedes_candidate: "POST30-U03-CONTRACT-1 revision 3, SHA-256 abd969ae3460589acffa19d7f114b1e34e8ffd86fb5a776bf0e6bc18996aafb8 (file Post_PR30_U03_Application_Principal_Contract_r3.md, kept unchanged); revision 2, SHA-256 6fbcfa74db479ea1519d1f3ccbca192d41f949d6fee9824399e1c770820cdbe3 (file Post_PR30_U03_Application_Principal_Contract_r2.md, kept unchanged); revision 1, SHA-256 c0bcfe72c766841b5e8d52dd18ddc69638f69c6403ae10be62041cbff22736e8 (file Post_PR30_U03_Application_Principal_Contract.md, kept unchanged)"
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-12-01
timezone: Asia/Bangkok
tags: [doomparfum, application, p30-u03, principal, authorization, security, keycloak, s4-review, s5-review, public-safe]
source_of_truth: "../../README.md"
---

# P30-U03 — Genuine application principal and least-privilege boundary: contract POST30-U03-CONTRACT-1, revision 4 (PROPOSED)

> [!WARNING]
> **PROPOSED contract for review. Implementation NOT AUTHORIZED.** Revision 4 is the DPT-PLAN-011 S6 targeted correction of the **S5 delta review** (Codex, 2026-11-30, report SHA-256 `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef`, verified by the S6 author; verdict for revision 3: **BLOCKED**). It corrects delta finding **1** (single-step revocation; validity predicate and synthetic controlled enqueue in one step; barrier withdrawn), **2** (publication-record lifecycle), **3** (the disposable privilege oracle), **4** (trusted current activation state, rollback rejection, durable disable and a final backend fence) and **7** (failed-attempt budget at callback admission), and the reference part of **8**. The **least-privilege conflict** of §7.6 (C-PUBLIC-H) still blocks live provisioning, not disposable implementation. Revisions 1 to 3 stay unchanged in their own files. P30-U03 has no U01 prerequisite. This contract allocates no global task ID, creates no branch, installs nothing, connects to no database, and creates no role, credential, grant, schema, migration, certificate or account. Live database state is **NOT REVALIDATED**; every database statement is from static reading at `main` `a926385`. Every test is **SPECIFIED / NOT RUN**. **Operational / implementation authorization: NONE.**
>
> *(S6f: S6 formal pass, 2026-12-01.)* The Owner's formal S6 instruction arrived after a **pre-instruction draft** of this revision had been committed locally (commit `ca287ce`, never pushed or reviewed). This text completes that draft under the formal instruction. The additions are marked *(S6f)* and listed in §16's S6 formal map: publication-record states named exactly (§5C), marker authenticity and custody (§5A), the deterministic interleavings and the shared publication oracle O-PUB (§5B, §5E), refresh ownership (§6B BC-7), and failed-attempt accounting for cancellation, disconnect and abandonment (§6A). The draft's bytes are kept in Git history only; its hash is in the S6 r2 report.

Revision 1 prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`; revisions 2 (S4) and 3 (S5, 2026-11-30) by Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`; revision 4 (S6, 2026-12-01) by Claude Code session `829b0cf5-24d6-49b7-8493-202f117714f6`. All are Claude Code (Claude Opus 5.5) authorship; none is independent of the others. Normative inputs: the pinned [[Post_PR30_Principal_and_Authorization_Plan]] (accepted as design by APP-04), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1 and POST30-READ-BUDGET-1, accepted as design by APP-06), APP-07 no-store/no-offline, [[Post_PR30_Backend_Stack_ADR_r4]] (PROPOSED) and [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r5]] §4A, §4B and §11 (PROPOSED; APP-03 not accepted). Every authentication and session requirement U03 consumes from SUS-1 is restated or referenced here; U03 does not depend on APP-03 being accepted, nor on U06 or U07 being implemented. Where this contract and a frozen annex differ, the frozen annex governs.

## 1. Exact proposed scope

U03 delivers the **principal and session boundary of the read service**, and the **database role boundary** that a later repository (U05) uses. In detail:

1. **Authentication transaction and session authority** in the read service: the OIDC authorization-code + PKCE S256 transaction (SUS-1 r5 §4A AT-01 to AT-19, including the final compare-and-issue) with the proof-validation profile (SUS-1 r5 §4B PV-01 to PV-27) against the Keycloak candidate, session issuance, verification, rotation, idle and absolute expiry, generation and revocation, all in service memory for the single-instance pilot; and the **authorization and reservation primitive** that a future U06 final gate consumes (§5B), with publication records (§5C). *(r2; r3: S4-01, S4-02)*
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
| PR-2 | *(r4)* Owner acceptance of the exact stack (POST30-STACK-ADR-1 **revision 4**) | Open (directions ST-D1 to ST-D7 recorded, register revision 2; S5 directions, register revision 3) |
| PR-3 | Owner acceptance of this contract revision, including the §14 exact values | Open (directions U03-D1 to U03-D9 recorded) |
| PR-4 | *(r2)* Identity provider: direction **self-hosted OIDC, Keycloak** recorded; the provider items the contract depends on (stack ADR r4 KC-D1, KC-D3, KC-D4: register D-KC-A) accepted. The infrastructure items KC-D2, KC-D5 to KC-D7 (D-KC-C) are needed only before a real Keycloak instance is created | Open |
| PR-5 | A separate Owner implementation authorization: task ID, branch, allowed files, disposable-database and container permission (template §13) | Open |
| PR-6 | For provisioning (separately from implementation): operational authorization to create the LOGIN, credential, `dpt.users` row and private scope on the target database | Open |
| PR-7 | *(r2)* **Required** before PR-6 (direction U03-D9): an authorized read-only revalidation of the live roles, memberships, grants, policies, ownership, default privileges and authentication configuration (§7.5, §7.6). This revision does **not** authorize it | Open |
| PR-8 | *(new in r2)* Before PR-6 and any live integration: the DoomParfum PostgreSQL server at ≥ 16.16 (last recorded 16.15; stack ADR r4 §4.9), upgraded and revalidated under its own operational authorization | Open |

Not prerequisites for U03: P30-U01 (r14 review), DATA rows, APP-03 acceptance (U03's service is reachable only through the UI server once U07 exists; U03 tests call the service directly in a disposable environment). Not a prerequisite for disposable U03 implementation either: PR-6, PR-7 and PR-8, which concern the live database only.

## 5. Principal and authorization boundary

| Element | Contract |
|---|---|
| Trusted authentication proof | *(r2)* An ID token obtained by the service itself from the pinned Keycloak token endpoint through the authorization-code flow with PKCE S256, accepted only under SUS-1 r5 §4B PV-01 to PV-27 *(r3: including strict parsing at every provider boundary and the 4096-byte encoded-proof limit, S4-06)*: `max_age=300` requested; `auth_time` required, integer, ≤ 300 s old, not in the future beyond 30 s, not after `iat`; `iat`, `exp`, `nbf` (if present) checked with the 30 s tolerance only in the frozen direction; one allowed signing algorithm passed explicitly to the library; `none`, HMAC and unknown keys refused; header and payload token types checked; `iss` (authorization response and ID token) byte-equal to the pinned issuer; `aud` exactly the client; `azp` (if present) the client; `nonce`; `at_hash` if present. Bound to the initiating browser by the transaction of SUS-1 r5 §4A, and issued only by its final compare-and-issue (AT-16 to AT-19, S4-05). The access token is never proof. Browser-supplied identity fields are never trusted. Reconciled with the principal annex: proof age ≤ 5 minutes, clock tolerance ≤ 30 s for provider proof only, flow/`state`/`nonce` ≤ 5 minutes and single use, "token type, signature/issuer/audience/authorized-party checks, exp/nbf/iat/auth_time policy" |
| Immutable subject identity | The pair (pinned issuer, provider `sub`). E-mail, name and other mutable claims are never identity and never used for account linking |
| Subject → application actor binding | A versioned, Owner-approved binding record, server-only and runtime-mounted: issuer, subject, application actor reference, LOGIN name, credential reference, credential generation, allowed scope references, binding version. A subject with no binding is refused with the fixed failure; no auto-enrolment |
| Genuine initial PostgreSQL LOGIN | One NOLOGIN-group member LOGIN per approved subject. Its name is an opaque identifier (for example `dpta_` plus random base32), never derived from the provider subject or an e-mail, and equals the `dpt.users.auth_subject` text, so `dpt_guard.principal_id()` (which matches `auth_subject` to `session_user`) resolves it |
| Credential custody | *(r2; direction U03-D3)* A SCRAM-SHA-256 password of ≥ 32 random bytes per LOGIN, stored only as a runtime-mounted secret file readable by the service user; never in the repository, image, environment dump or log. Transport *(direction U03-D4)*: TLS with `sslmode=verify-full` against the local CA, so the server's identity is verified before the password exchange; the `pg_hba` rule for application LOGINs is `hostssl … scram-sha-256` on the internal network only (live rule NOT REVALIDATED) |
| Credential rotation | *(r2: corrected; U03-IR-02)* Revision 1 said "connections are per request, so no old-credential connection survives". That is **wrong**: in PostgreSQL, changing a role's password or setting `NOLOGIN` affects only **new** authentications; sessions already authenticated keep running. Rotation is therefore the ordered lifecycle of §5A, with outstanding leases tracked and drained or discarded before admission is re-enabled, and *(r3, S4-04)* with restart-safe, operator-controlled binding activation, in which *(r4)* the database server is the authority on currency: the LOGIN is `NOLOGIN` while disabled, every re-enable uses a new credential generation, and every connection checks the exact LOGIN and role OID |
| Clean private scope | A new `user_private` access scope owned by the new application user, created by provisioning. Existing operator-owned scopes, rows and history are never reassigned; intake of reviewed data into this scope is a later, separately approved unit (U04) |
| Minimum application permissions | *(r2; direction U03-D6)* The group role `dpt_catalogue_reader` of §7.3, whose **complete effective** privileges, including those inherited from `PUBLIC` and PostgreSQL defaults, are the manifest of §7.6. Direct grants are only `USAGE ON SCHEMA dpt_guard` and `EXECUTE ON FUNCTION dpt_guard.principal_id()`, and only if the session-status check needs them; no table, view, column or other function privilege in U03 |
| Session issuance, expiry, generation, revocation | Principal-plan profile: 32-byte random secret, `__Host-` cookie, SameSite=Strict; verifier (SHA-256 of the secret) stored server-side; 15 min idle, 8 h absolute, no extension past absolute; rotation on authentication; ≤ 3 active sessions per subject; generation counter incremented on end, revocation, privilege or binding change; one atomic update at the authority |
| Authorization before lookup | U03 supplies a reconstructed `RequestContext.v1` (actor, LOGIN, allowed scopes, session generation, policy version) and a connection that is the genuine LOGIN. Every data authorization (scope, object, field, use, rights) is the repository's duty (U05) and the database's (RLS), applied inside the query before filter, sort, page or count |
| Final authorization recheck | *(r3: S4-01; r4: S5 delta finding 1)* U03 provides the **authorization, reservation and handoff primitive** of §5B: a validity predicate (generation, binding version, credential generation, epochs, cancellation, the inclusive 100 ms gate age and strict deadlines) evaluated in the same non-yielding step as an explicitly **synthetic controlled enqueue**, and a **single-step revocation** that invalidates every unfinished lease at once; plus the publication records of §5C. It does **not** prove ASGI publication, transport acceptance or browser receipt; U06 must demonstrate the actual controlled enqueue (SUS-1 r5 §11, BLOCKED / NOT DEMONSTRATED). The 100 ms bound is never a grace period, and no wait precedes invalidation |
| Connection acquisition and cleanup | Dedicated physical connection per request; acquisition ≤ 500 ms; on open, the admission checks of §7.4; READ COMMITTED READ ONLY with `SET LOCAL` statement (≤ 3000 ms, capped by the remaining deadline), lock (≤ 1000 ms) and idle-in-transaction (≤ 2000 ms) timeouts and `row_security = on`; total deadline 5000 ms; afterwards rollback and close. On cancellation, timeout, disconnect or logout: `cancel_safe` with ≤ 1000 ms, then close; on any uncertainty, discard. Never reused, never pooled, never shared across subjects. *(r2)* Four states are distinguished and recorded per lease: **cancellation requested** (`cancel_safe` sent), **cancellation acknowledged** (the server reported the query cancelled or the call returned), **physical close** (the client closed its socket), and **confirmed backend termination** (the backend process is known to be gone). The first three are achieved by the client. The fourth needs a server-side action: PostgreSQL lets a role cancel or terminate backends **of its own role** (`pg_cancel_backend`/`pg_terminate_backend` are executable by `PUBLIC` by default and check role membership, and a role is a member of itself) and shows its own role's sessions in `pg_stat_activity`; signalling or inspecting **other** roles' backends needs `pg_signal_backend` or `pg_read_all_stats`, which the application LOGIN must never hold (§7.6). *(r3; direction E7)* The service does **not** use that same-role path: confirmed termination is an **operator** action (T2), and the application LOGIN gains no database-administration or general backend-termination authority |
| Safe failure | Fixed `Post30SafeError.v1` codes only; no SQLSTATE, constraint name, role name, LOGIN, subject or stack trace reaches the response or an unrestricted log. An admission check failure on a connection yields `temporarily_unavailable` and stops further connections for that LOGIN until an operator clears it |
| Audit and sensitive data | Only the principal plan's safe fields: opaque request correlation, server-only pseudonymous actor reference, operation class, gate result, policy version, bounded timestamp. Never tokens, cookies, codes, `state`, `nonce`, PKCE verifiers, transaction handles, `session_state`, credentials, query text or concealed identifiers. *(r2; direction U03-D7)* *(r3; direction E6, S4-09)* A bounded **in-memory ring only** (§5D); never written to stdout, stderr, container logs, files or telemetry; no persistent audit store |

**Retained prohibitions (unchanged, all enforced by tests in §9):** no shared administrator connection; no privileged fetch followed by application-side filtering; no `SET ROLE`, `SET SESSION AUTHORIZATION`, GUC-only identity or unauthenticated supplied subject as a substitute for a genuine LOGIN; no reassignment of operator-owned history; no cross-subject credential or connection reuse; no direct frontend database access. *(r2)* Keycloak roles, groups, e-mail addresses and other claims never become database authority or a binding input (stack ADR r4 §7.3); the test-only identity provider of §14 never exists in a runtime build.

### 5A. Credential rotation, active connections and restart-safe activation (new in r2; corrected in r3 and r4: U03-IR-02, S4-04, S5 delta finding 4)

**Lease tracking.** The service records every outstanding database lease in the session authority: lease ID, session, LOGIN, credential generation, physical-connection identity (the backend process ID reported at open, used only for operator correlation), state (`OPEN`, `CANCEL_REQUESTED`, `CANCEL_ACKED`, `CLOSED`, `DISCARDED`) and timestamps. A lease leaves the table only after `CLOSED` or `DISCARDED`. Lease state is in memory and is lost on restart; nothing below depends on it surviving.

**What revision 4 corrects.** Revision 3 decided admissibility from the operator's mounted records alone, so a **coherent but stale** set of activation record, binding record and secret (for example a rolled-back mount) could pass; its R4 zero-backend snapshot preceded the credential change, and its R7 probe proved only that the old secret could not start a **new** backend. Revision 4 makes the database server the authority on currency and adds a final fence.

**Trusted current activation state.** Admissibility needs both the operator's mounted records and two facts held by the PostgreSQL server that the application LOGIN cannot change for itself:

1. **Durable disable.** While a binding is not active its LOGIN is `NOLOGIN`. Changing the `LOGIN` attribute needs role-administration rights that the LOGIN never holds (§7.6 M1, M2), so no new authentication succeeds with any secret, whatever is mounted and across any restart.
2. **A new credential generation on every re-enable.** Every transition back to `ACTIVE` follows a password rotation, so only the newest secret authenticates. An older secret, including one inside a coherent stale mount, is refused by the server. A re-enable without rotation is not permitted by this procedure (U03-T45).

Each binding has an **activation record** that only the operator writes, mounted read-only into the service, versioned, and holding: record version, binding version, LOGIN name, **role OID**, credential generation, state (`ACTIVE` or `DISABLED`) and, for `ACTIVE`, a **recovery marker**: the operator's evidence references for the R1 durable disable, the R7 backend fence and the R8 old-secret refusal, or the initial-activation evidence, and their times. Each secret file is named by its credential generation. A binding is admissible **only if** its activation record is `ACTIVE` with a marker; the record's binding version, role OID and credential generation equal the binding record's and the mounted secret's; **and**, on every new connection (§7.4), the server accepts that secret for that LOGIN, `session_user` equals the LOGIN, and the LOGIN's role OID equals the recorded OID (a dropped and re-created role with the same name is refused). Any mismatch, a missing or malformed record, a missing marker, a missing secret or a server refusal leaves the binding **disabled** (fail closed) until an operator clears it. Ambiguous evidence never leads to activation. No session, lease or rotation state is persisted: a restart ends every session and drops every lease. The service cannot detect a stale mount before it connects; the server's refusal is what rejects it. Residual: the LOGIN can change its own password (§7.6 R-4), which locks the service out (availability only). (Exact record format and mount path: §14 E18.)

**Marker authenticity and custody (S6f).** The activation record and its marker are trusted **only** through custody. The operator-only mount is read-only to the service and inside the same trust boundary as the secret files: anyone who can write the record can also write a secret. The service validates the marker's format, its required evidence references and its consistency with the binding and secret. It does **not** treat the marker as proof that those operator actions happened, and it uses no cryptographic signature. That keeps the mechanism at its smallest operator-controlled form: no signing key, no application-session store. Rollback rejection never depends on the marker. It depends on the two server-held facts above (the LOGIN is `NOLOGIN` while disabled, and every re-enable rotates the credential) and on the per-connection exact-LOGIN and role-OID check. A forged or replayed `ACTIVE` record therefore cannot admit a stale secret, or a LOGIN that is still `NOLOGIN`. Its only reachable effect is to admit the **current** secret earlier than R8 (c), and that requires write access to the operator mount, which is outside the application's authority. Marker evidence (the R1 (a) attribute time, the R7 zero-backend record, the R8 (b) probe results) is retained by the operator under the separately authorized provisioning procedure, never in the repository. If the record's custody is uncertain, for example a mount that is writable to the service, a record version that goes backwards within one process lifetime (across a restart, only the server-held facts reject rollback), or a marker that names evidence the operator cannot produce, the binding stays disabled.

| Step | Action | Authority | Completion evidence |
|---|---|---|---|
| R1 | **Disable durably**, in this order: (a) `ALTER ROLE … NOLOGIN`; (b) a new activation record `DISABLED` (version + 1) and a reload signal. The service refuses new admissions for the binding at once, and after any restart. Rotation does not continue until the operator has recorded (a) and the service has reported the binding disabled | Operator, then service | Role attribute and time of (a); record version; service report |
| R2 | **Revoke the affected sessions** by the single-step revocation (§5B): every unfinished lease is invalidated at once, so no handoff follows | Service | Sessions revoked; generations incremented |
| R3 | **Cancel active work**: `cancel_safe` (≤ 1000 ms) for every `OPEN` lease of that LOGIN | Service | Each lease `CANCEL_ACKED`, or timed out |
| R4 | **Close or discard** every lease's connection; the **operator** (T2) then terminates any remaining backend of the LOGIN found in `pg_stat_activity`. Since R1 (a) no new backend can authenticate, but an authentication in progress at R1 or a backend of a crashed service can survive; R4 is an early sweep, **not** the final fence | Service (close); operator (T2) | Termination record |
| R5 | **Rotate the database credential** (`ALTER ROLE … PASSWORD …`, SCRAM-SHA-256) while the LOGIN is `NOLOGIN` | Operator, separate authority | Operator record |
| R6 | **Mount the new secret** file named by generation n + 1 and the binding record (new binding version, credential generation n + 1, role OID) | Operator | Files present; generations consistent |
| R7 | **Final backend fence**, immediately before R8: the operator confirms that **no** backend of the LOGIN exists and terminates any that does. Because the LOGIN has been `NOLOGIN` since R1 (a), no new backend can appear between this check and R8 (a) | Operator (T2) | Zero-backend record with time |
| R8 | **Re-enable**: (a) `ALTER ROLE … LOGIN`; (b) a probe with the old secret is **refused** (now a real password check) and a probe with the new secret succeeds and is closed; (c) a new activation record `ACTIVE` for generation n + 1 with a marker referencing R1, R7 and R8 (b), and a reload signal. Between (a) and (c) the record is `DISABLED`, so the service admits nothing, and any stale mount holds an old secret that the server refuses | Operator, then service | Probe records; binding admissible; first admission uses generation n + 1 |

**Initial activation.** Provisioning creates the LOGIN `NOLOGIN` with credential generation 1 and an activation record `DISABLED`. The first activation is R7 and R8 with the initial-activation evidence (zero backends; no earlier secret, recorded as such).

**Restart, crash or stale mount at each boundary.**

| Point | State at start-up | Result |
|---|---|---|
| Before R1 | Record `ACTIVE`, LOGIN enabled | Admissible as before; rotation has not begun |
| After R1 (a), before R1 (b) | LOGIN `NOLOGIN`; record still `ACTIVE` | Every connection is refused by the server; admission fails; binding disabled (fail closed) |
| After R1 (b) through R7 | LOGIN `NOLOGIN`; record `DISABLED` | Not admissible |
| A coherent stale mount (record, binding and secret of an earlier generation) restored at any point after R1 | `NOLOGIN`, or after R8 a rotated password | The server refuses the connection; binding disabled |
| During R6 (secret and binding record out of step) | Generation mismatch | Not admissible |
| After R8 (a) or (b), before R8 (c) | Record `DISABLED` | Not admissible |
| After R8 (c) | Record `ACTIVE` n + 1 with marker | Admissible only if the mount is n + 1 and the server accepts that secret for the exact LOGIN and role OID |
| Any point with ambiguous evidence (cancellation unacknowledged, termination unconfirmed, an R8 probe with an unexpected result) | — | No `ACTIVE` record is written; the binding stays disabled |

**Publication safety.** A response prepared under the old credential generation can never be handed off after R2, because the revocation is a single step and every handoff's validity predicate compares the credential generation (§5B). This holds even if R3 or R4 is slow.

**Failure and recovery.** If any step does not complete, the binding stays disabled; recovery repeats from the failed step; the LOGIN stays `NOLOGIN` throughout. There is never a partial re-enable.

**No cross-subject interruption.** Every step is scoped to one binding and LOGIN; other subjects' sessions, leases and connections are untouched.

No operator procedure is executed or authorized by this contract.

### 5B. Authorization, reservation and handoff primitive (new in r2; corrected in r3 and r4: S4-01, S5 delta finding 1)

**Boundary statement.** U03 implements and tests a reusable primitive that coordinates generation, binding version, credential generation, epochs, deadlines and cancellation with an **explicitly synthetic controlled enqueue**: a synchronous test emitter that records what it is given and can be set to accept, raise, report "would block" or report an unknown outcome. The primitive proves that coordination; it does **not** prove ASGI publication, transport acceptance or browser receipt. U06 binds the enqueue to the actual transport and must demonstrate it (SUS-1 r5 §11: BLOCKED / NOT DEMONSTRATED; the pinned Uvicorn `send()` can wait for flow control before writing, so it is not itself a controlled enqueue). No in-memory state is called "published". *(r4)* Revision 3's `REVOKING` state and revocation barrier are **withdrawn**: invalidation takes effect in the first authority transition.

**Lease states.** `ADMITTED → AUTHORIZED → RESERVED → START_HANDED_OFF → HANDED_OFF`, or a terminal `REFUSED`, `EXPIRED`, `INVALIDATED` or `ABORTED`.

**Validity predicate V (lease, now).** All of: the session is active and its generation equals the lease's `g_req`; the binding is admissible and its binding version and credential generation are unchanged; every epoch token equals the authority's current value; the lease is neither cancelled nor invalidated; **gate age** now − t_gate ≤ 100 ms (inclusive: the frozen final-gate bound); and now is **strictly** before every strict deadline (request hard deadline, session idle expiry, session absolute expiry, and any rights or selection deadline).

| Operation | Contract (each is one non-yielding step on the event-loop thread unless stated) |
|---|---|
| `admit(session) → lease` | Session active; binding admissible (§5A); in-flight and rate limits respected (§6A); records `g_req`, binding version, credential generation; lease `ADMITTED` |
| `authorize(lease)` | Records the authorization decision (PB-1); `AUTHORIZED` |
| `reserve(lease, epochs, t_gate, deadlines)` | Records caller-supplied epoch tokens (U06 rights/selection; synthetic in U03), the gate time and the strict deadlines; reserves a publication-record slot and pending handle (§5C PH-1), refused with `temporarily_unavailable` at capacity before any byte; `RESERVED` |
| `commit(lease)` | Optional: evaluates V and reports the result (the logical commit, PB-3). It changes nothing and confers nothing; every handoff evaluates V again |
| `emit_start(lease, enqueue)` | If V holds, hand the response start (with the handle metadata) to the controlled enqueue in the **same** step: outcome accepted → `START_HANDED_OFF`; any other outcome (raise, would block, unknown) → `ABORTED` (fail closed). If V fails, nothing is enqueued → `REFUSED`, `EXPIRED` or `INVALIDATED` |
| `emit_body(lease, enqueue)` | Lease `START_HANDED_OFF` and V holds → hand the body (≤ 131072 bytes) to the controlled enqueue in the same step: accepted → `HANDED_OFF`, and the publication record becomes `ELIGIBLE` (§5C) in the same step; otherwise `ABORTED`: the connection is aborted without a body and the record → `INVALIDATED` |
| `revoke(scope, reason)` | **One step, no wait:** the state change and generation + 1 (or the binding-version or credential-generation change) for the scope; every lease of the scope not yet `HANDED_OFF` → `INVALIDATED`, with its cancellation flag set; every `RESERVED` or `ELIGIBLE` publication record of the scope → `INVALIDATED` (§5C), slot reclaimed. Then it returns. Cleanup (database cancellation and close; §5A R3 and R4 for rotation) runs afterwards; a caller may await it with a bound, and cancelling or timing out that await leaves the invalidation in force |
| `cancel(lease)` | One step: unless `HANDED_OFF`, the lease → `INVALIDATED`; *(S6f)* in every case its `RESERVED` or `ELIGIBLE` record → `INVALIDATED` (O-PUB P3); every later V fails |
| Expiry | Needs no timer: V is evaluated at every step; timers only purge |
| Cleanup | Database-lease cleanup (§5A) and primitive-record removal happen on every terminal state; publication records follow §5C |
| Threads | Worker threads (for example the back-channel client, §6B) never touch session state; they post results to the event loop, which matches them against live attempts |
| Single instance | One process only; start-up refuses more than one worker. A multi-instance authority is **BLOCKED** pending its own contract |
| Not in U03 | Rights and selection re-evaluation content and epochs, catalogue publication, cursors (U05, U06); the actual controlled enqueue through the ASGI server (U06); UI confirmation placement and the UP-G1 ordering mechanism (U07) |

**Deterministic negative controls (U03-T30 to U03-T32, U03-T44).** On a controllable monotonic clock: gate age + 99 ms and + 100 ms permitted, + 101 ms refused; each strict deadline permitted at d − 1 ms and refused at exactly d; after `reserve` and before the synthetic `emit_start`, and again between `emit_start` and `emit_body`: revocation, binding-version change, credential-generation change, epoch change, each deadline and cancellation each prevent any further handoff (`ABORTED` with no body in the second position); `revoke` returns with the generation already incremented while a synthetic handoff is held, and the held handoff then fails V; a cancelled await on cleanup leaves the invalidation in force; enqueue outcomes raise, would block and unknown yield `ABORTED` and a record that is never `ELIGIBLE`; another session's operations proceed throughout (no lock held).

**Shared publication oracle O-PUB (S6f).** One oracle governs U03-T25, T30 to T33 and T44, and SUS-1 r5 APP03-T51 to T53, T56 and T68 to T70; no test restates it with different expectations.

- **Events E:** logout/revocation of the session; binding-version change; credential-generation change; change of any caller-supplied epoch token; cancellation of the lease (including a browser disconnect propagated by the caller); reaching each strict deadline (request hard deadline, session idle expiry, session absolute expiry, rights deadline, selection deadline); gate age exceeding 100 ms.
- **Positions:** **P1**, after `reserve` and before `emit_start`; **P2**, after `START_HANDED_OFF` and before `emit_body`; **P3**, after `HANDED_OFF` and before `confirm`; **P4**, after `CONSUMED`.
- **Expected outcomes**, for each e in E taking effect at the authority at each position:

  | Position | Lease | Synthetic enqueue | Publication record (§5C) | Confirmation |
  |---|---|---|---|---|
  | P1 | `INVALIDATED` (revocation, binding, credential, epoch, cancellation) or `EXPIRED` (deadline, gate age) | Receives nothing | `INVALIDATED` or `EXPIRED`, slot reclaimed in the same step | Refused |
  | P2 | `ABORTED` | Holds the start only; no body ever | `INVALIDATED` or `EXPIRED` | Refused |
  | P3 | Stays `HANDED_OFF` (bytes already handed off: C5) | Unchanged | `INVALIDATED` or `EXPIRED` | Refused |
  | P4 | `HANDED_OFF` | Unchanged | `CONSUMED` (already terminal) | Already answered; the answer conferred no window (SUS-1 r5 UP-02, UP-03) |

  Gate age is a bound **before** handoff only: at P3 and P4 it is not an event. Every other event in E applies at every position.
- **Enqueue outcomes** at `emit_start` and at `emit_body`: only *accepted* advances the lease. *Raise*, *would block*, *unknown* and *timeout* give `ABORTED`, with the record `INVALIDATED` and never `ELIGIBLE`.
- **Timing boundaries:** gate age at t_gate + 99 ms and + 100 ms passes and + 101 ms fails; each strict deadline d passes at d − 1 ms and fails at exactly d.
- **Invariants checked after every step:** the generation is incremented before `revoke` returns; no enqueue call happens after an event in E has taken effect; no record is `ELIGIBLE` without a `HANDED_OFF` lease; no lock is held across a step, so other sessions proceed.

### 5C. Publication records (new in r3: S4-02, service side; corrected in r4: S5 delta finding 2)

| ID | Rule |
|---|---|
| PH-1 | *(r4)* **Reserve before carriage.** At `reserve` (§5B), before any byte, the authority allocates a slot and a pending handle of 32 random bytes (base64url, 43 characters). It stores only the handle's SHA-256 verifier, with: the session verifier, the **request association** (lease ID and the `request_ref` the UI server supplied for that call, SUS-1 r5 SP-02), `g_req`, binding version, credential generation, epoch tokens, reservation time, expiry and state `RESERVED` *(S6f: named `PENDING` in the pre-instruction draft)*. The handle is placed in the response-start metadata at PB-4 |
| PH-2 | **Carriage.** The handle travels as **internal transport metadata** of the service → UI hop (the exact header name is a U06 binding; candidate `DPT-Publication-Handle`), never as a field of the frozen `Post30ReadEnvelope.v1`, never in any browser payload or log. If a reviewer rules that no service → UI datum may travel outside the envelope, a new envelope version (frozen amendment) is required (SUS-1 r5 §20 N-6) |
| PH-3 | *(r4; S6f)* **Expiry.** min(reservation + 2000 ms, request hard deadline, session absolute expiry, any rights or selection deadline), checked strictly (now < expiry) (§14 E15). Session idle expiry is checked at confirmation through "session active" (PH-5). A handle never extends any of these deadlines |
| PH-4 | *(r4; S6f)* **Capacity and states.** ≤ 16 records in total and ≤ 4 per session, counted from reservation; at capacity `reserve` is refused (`temporarily_unavailable`) before any byte, never an untracked response. States *(S6f: exact names)*: `RESERVED` → `ELIGIBLE` (only in the step in which `emit_body` reaches `HANDED_OFF`) → `CONSUMED`; or `RESERVED`/`ELIGIBLE` → `INVALIDATED` (abort, cancellation, revocation, binding or credential change, epoch change) or `EXPIRED` (PH-3 bound reached, or the session idle-expired). `CONSUMED`, `INVALIDATED` and `EXPIRED` are terminal. The pre-instruction draft's `PENDING`, `CONFIRMABLE` and `RELEASED` map to `RESERVED`, `ELIGIBLE` and `INVALIDATED`/`EXPIRED` |
| PH-5 | *(r4)* **Single-use atomic confirmation.** In one non-yielding step: the verifier matches an `ELIGIBLE` record; the presenting session's verifier and the presented `request_ref` equal the record's; the session is active with unchanged generation, binding version, credential generation and epochs; now < expiry → `CONSUMED` and `ok`. The answer confers **no time window** (SUS-1 r5 UP-02, UP-03) |
| PH-6 | *(r4)* **Wrong owner and replay.** A handle presented with another session or another `request_ref` is refused and the record is left **unchanged** (not consumed, invalidated or extended), so a wrong owner can neither consume nor burn another request's record. A `RESERVED`, `CONSUMED`, `INVALIDATED`, `EXPIRED` or unknown handle is refused. Refusals increment a sanitized counter only; comparison is constant-time on 256-bit values |
| PH-7 | **Independent of the database lease.** Confirmation works after the request's database lease has been cleaned up; lease cleanup never deletes publication records, and records never keep a connection open |
| PH-8 | *(r4; S6f)* **Invalidation, expiry and reclamation.** A record becomes `INVALIDATED` atomically, in the same step as an abort of either handoff, cancellation of its lease, or invalidation by `revoke` (logout, binding or credential change, privilege change, epoch change). It becomes `EXPIRED` in the first step that observes its PH-3 bound or the session's idle expiry: on access, and at least every second by the purge. The slot is reclaimed in the same step as every terminal transition. Terminal records are then removed. A removed handle is refused like an unknown one, so no terminal record needs to be kept (bounded retention: at most 16 live records, none terminal). A restart drops all records (the UI then renders `authentication_required`) |
| PH-9 | **Not authority.** A handle alone grants nothing and returns no data; it is never visible to the browser; confirmation requires the current session secret, the service credential and the P1 channel |
| PH-10 | *(S6f)* **Transitions (exhaustive).** `reserve` → `RESERVED` (slot taken). `emit_body` accepted → `ELIGIBLE`. A matching PH-5 confirmation → `CONSUMED`. Abort, cancel, `revoke` or an epoch change from `RESERVED` or `ELIGIBLE` → `INVALIDATED`. PH-3 bound or session idle expiry from `RESERVED` or `ELIGIBLE` → `EXPIRED`. A wrong-owner or wrong-request presentation leaves the state unchanged (PH-6). Database-lease cleanup has no transition (PH-7). Every other operation on a record is refused without a state change |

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

### 5E. Deterministic interleavings (new in S6f; specification evidence, SPECIFIED / NOT RUN)

Each row is an ordering on one event-loop thread with a controllable monotonic clock. "Step" means one non-yielding authority step. These tables specify expected outcomes. They are **not** executed tests; U03-T47 executes them.

**I-PUB: publication and revocation** (§5B, §5C; oracle O-PUB)

| # | Ordering | Expected |
|---|---|---|
| P-1 | `reserve` → `revoke` → `emit_start` | `revoke` returns with generation + 1; `emit_start` fails V: lease `INVALIDATED`, nothing enqueued, record `INVALIDATED` |
| P-2 | `reserve` → `emit_start` (accepted) → `revoke` → `emit_body` | `emit_body` fails V: lease `ABORTED`, no body, record `INVALIDATED` |
| P-3 | `reserve` → `emit_start` → `emit_body` (accepted) → `revoke` → `confirm` | Bytes handed off stay (C5); record `INVALIDATED` in the `revoke` step; `confirm` refused |
| P-4 | … → `emit_body` → `confirm` (`ok`, `CONSUMED`) → `revoke` | Nothing to invalidate in U03. Whether the UI server may still write is the UP-03 gap: U07, UP-G1 **BLOCKED** |
| P-5 | `reserve` → `emit_start` with enqueue *would block* | `ABORTED`; record `INVALIDATED`; no later `emit_body` accepted |
| P-6 | `reserve` → clock to t_gate + 101 ms → `emit_start` | `EXPIRED`; nothing enqueued; record `EXPIRED` |
| P-7 | `revoke` with its cleanup await cancelled → `emit_start` of another lease of the same session | The invalidation stays in force: `emit_start` fails V |
| P-8 | Session A `revoke` while session B `emit_body` | B unaffected (scope is per session; no lock held) |

**I-ROT: rotation and activation** (§5A)

| # | Ordering | Expected |
|---|---|---|
| R-a | R1 (a) `NOLOGIN` → a connection attempt for the binding | The server refuses; the binding is disabled at the next admission |
| R-b | R1 (b) record `DISABLED` → service restart → admission | Not admissible |
| R-c | R2 `revoke` while a lease is held before `emit_body` | The P-2 outcome; no handoff under the old credential generation |
| R-d | R5 rotate → a coherent stale mount of generation n restored → R8 (a) `LOGIN` → admission | The server refuses the old secret; binding disabled |
| R-e | R7 fence finds a backend (an authentication in progress at R1) | The operator terminates it; R7 repeats until zero; only then R8 |
| R-f | R8 (a) → crash → restart before R8 (c) | Record `DISABLED`: not admissible |
| R-g | R8 (c) record `ACTIVE` n + 1 → admission with mount n + 1 → role OID differs (role re-created) | Refused by the OID check; binding disabled |
| R-h | Any step → ambiguous evidence (cancellation unacknowledged, termination unconfirmed) | No `ACTIVE` record; disabled |

**I-AUTH: authentication completion** (SUS-1 r5 AT-16 to AT-19, PV-27)

| # | Ordering (one lineage unless stated) | Expected |
|---|---|---|
| A-1 | start A → callback A enters `IN_EXCHANGE` → start B (A's cookie) → A's exchange completes | A loses AT-17 (2): no session, no `Set-Cookie`; A `SUPERSEDED` tombstone; B proceeds |
| A-2 | start A → callback A → AT-17 issues S_A (`COMPLETED`) → start B carrying A's cookie | S_A revoked at B's start (AT-11 (e)) before B's transaction exists |
| A-3 | callback A in exchange → clock reaches the transaction expiry (creation + 300 s) → exchange completes | AT-17 (3) fails (strict): no session; `FAILED`; no `Set-Cookie` |
| A-4 | callback A in exchange → the subject's binding changes (epoch > E_start) → completes | AT-17 (5) fails: no session |
| A-5 | callback A in exchange → another subject's binding changes → completes | Issues (the subject's own last-change epoch ≤ E_start) |
| A-6 | callback A in exchange → a key-set refresh removes A's `kid` → completes | AT-17 (4) / PV-27 fails: no session |
| A-7 | two completions of one lineage reach AT-17 | At most one issues; the other `FAILED`, no `Set-Cookie` |
| A-8 | subject has 2 sessions; two lineages complete together | Exactly one issues (cap 3); the other fails; no eviction |
| A-9 | A wins (session + clearing `Set-Cookie`); B's start response sets B's transaction cookie; the browser applies A's clearing header last | B's cookie deleted; B's callback fails closed; S_A unusable after B's start revoked it if correlated (A-2). Ordering is not inferred by the server (AT-18) |
| A-10 | two concurrent first starts (no lineage), the browser keeps cookie 2, callback 1 arrives | Record 2 does not match `state` 1: AT-08; record 2 burned; both tabs may fail closed |

**I-ADM: failed-attempt admission** (§6A AD-4; F = failures in the rolling window, O = outstanding callbacks)

| # | Ordering | Expected |
|---|---|---|
| F-1 | F = 4, O = 0 → callback c1 admitted (O = 1) → c2 arrives | F + O = 5: c2 refused at admission, no work, no `Set-Cookie`, not recorded |
| F-2 | c1 fails | One step: O = 0, F = 5 |
| F-3 | c1 succeeds | One step: O = 0; F unchanged |
| F-4 | c1 is cancelled (browser disconnect), reaches its deadline D, or its coroutine ends on an internal error | Recorded as one failure in its `finally` step: O − 1, F + 1. A cancelled callback is never a free retry |
| F-5 | c1's worker thread outlives D | c1 is already finished at D (F-4); the thread's late result is discarded (BC-5); the thread holds a **worker** slot (BC-4), never an admission slot |
| F-6 | F = 5 at t; a start at t + 59.9 s; another at t + 60.1 s after the oldest failure leaves the window | Refused; then admitted if F + O < 5 |
| F-7 | 20 callbacks at once with F = 0 | Exactly 5 admitted; 15 refused without records; F ≤ 5 always |
| F-8 | restart | F and O reset (AD-9) |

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
| AD-4 | *(r4: S5 delta finding 7)* **Failed attempts, enforced at callback admission.** Every callback that ends in the AT-08 failure (including parameter failures before record lookup) is one failed attempt; the frozen limit is ≤ 5 in any rolling 60 s. The budget is enforced **before** any callback work, immediately after the method and size checks: in one non-yielding step, with F the failures in the rolling window and O the callbacks admitted and not yet finished, a callback is admitted only if F + O < 5, and O is then incremented. When the callback finishes, O is decremented in one step, and on failure one failure timestamp is recorded in that same step. A callback refused by the budget starts no work, receives the fixed AT-08 response with no `Set-Cookie`, and is **not** recorded as a failed attempt (a sanitized counter increments). Starts are refused with `rate_limited` while F + O ≥ 5. Hence F never exceeds 5. *(S6f)* **Accounting.** (i) **Reservation:** admission increments O in the same step as the check. (ii) **Success release:** a callback that wins AT-17 decrements O and records nothing. (iii) **Failure conversion:** every other end converts its reservation into one failure in a single step (O − 1, F + 1). That covers the AT-08 response, a loss at AT-17, cancellation or browser disconnect, reaching D or the request deadline, and an internal error. The conversion runs in the callback coroutine's `finally` path, exactly once per admitted callback, so nothing is counted twice and no reservation leaks. (iv) **Expiry:** a failure leaves F when it is 60 s old (rolling). O has no timer, because every admitted callback finishes by its 5000 ms request deadline. (v) **Abandoned attempts:** a started transaction whose callback never arrives touches neither F nor O. It occupies only the live-transaction cap (AD-5) until it expires at 300 s, then becomes a tombstone (SUS-1 r5 AT-16). (vi) **Worker threads** that outlive their callback hold a worker slot (§6B BC-4), never an admission reservation. (vii) **Bound:** F ≤ 5 timestamps, O ≤ 5, both kept with the global key; refusals add nothing to either |
| AD-5 | **In flight.** ≤ 4 live authentication transactions in total; private reads ≤ 2 per session and ≤ 8 in total (frozen) |
| AD-6 | **Read rate.** ≤ 30 accepted private reads per session in any rolling 60 s (frozen POST30-READ-BUDGET-1), checked before any object lookup |
| AD-7 | **Atomicity.** Each check-and-record is one non-yielding step on the event loop; no counter is updated from a worker thread |
| AD-8 | *(r4)* **Cleanup.** Logs are trimmed on every check; the failure log holds at most 5 timestamps, the start log at most 10, each per-session read log at most 30; per-session logs are removed with the session |
| AD-9 | **Restart.** All counters reset; stated as a residual (a restart is an operator action) |
| AD-10 | **Exhaustion.** Refuse with `rate_limited` or `temporarily_unavailable` before creating any record or opening any connection; nothing is queued |
| AD-11 | *(S6f)* **Four separate limits.** No limit substitutes for another, and each is checked in its own step. (1) **Live-transaction capacity:** ≤ 4 `PENDING` + `IN_EXCHANGE` transactions, global, a concurrency bound (AD-5; SUS-1 r5 AT-09). (2) **Start rate:** ≤ 10 accepted starts in any rolling 60 s, global key (AD-3). (3) **Failed-attempt budget:** F + O < 5 at callback admission and at start, rolling 60 s, global subject-independent key (AD-4; frozen ≤ 5 per 60 s). (4) **Per-session read rate:** ≤ 30 accepted private reads per session in any rolling 60 s (AD-6; frozen POST30-READ-BUDGET-1), alongside the in-flight limits of 2 per session and 8 in total. A start must pass (1), (2) and (3); a callback must pass (3); a read must pass (4) |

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
| BC-7 | **Coalescing.** Discovery and key-set refreshes are single-flight (SUS-1 r5 PV-24); waiting callbacks keep their own deadlines. *(S6f)* **Ownership:** a refresh is owned by the provider cache, not by any callback. It occupies one worker slot from submission until its thread returns (BC-4). Its deadline is the deadline D of the callback that started it. A callback that reaches its own D fails (AT-08) without cancelling the refresh. A refresh result is applied in one event-loop step **only if** it passes every PV-19/PV-23/pinning rule; it then becomes the newest snapshot (PV-24 (e)), whether or not any waiter is still present. A transient failure or a definitive-invalid result is classified by PV-24 (b) and (c). At most one refresh per document type is in flight, and a new one starts only after the previous thread has returned |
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

`session_user = current_user = ` the bound LOGIN, and *(r4)* that LOGIN's role OID equals the OID recorded in its binding and activation record (§5A); the LOGIN is not superuser, not BYPASSRLS, not CREATEROLE, not CREATEDB, not REPLICATION; *(r2)* the **recursive** membership closure of the LOGIN (every role reachable through `pg_auth_members`, by any path) is exactly {the application group}, so it is a member of **no** other role, `dpt_*` or not, and of no predefined `pg_*` role; its single membership row has `inherit_option = true`, `set_option = false`, `admin_option = false`; no role other than approved LOGINs is a member of the group; `current_database()`, the server identity (TLS-verified host and the configured server version floor, ≥ 16.16) equal the configured values; `row_security` is `on`; `transaction_read_only` is `on` inside the opened transaction; `search_path` is the service's fixed value (§7.6 row M8); `dpt_guard.principal_id()` returns the bound actor. Any failure: discard the connection, fixed failure, stop further connections for that LOGIN (§5 Safe failure). These checks run **before any operation statement**, so a misconfiguration is detected before application work begins (U03-T03b). The full effective-privilege comparison of §7.6 is a test and a start-up self-check (U03-T11), not a per-request check.

### 7.5 Required future verification (each separately authorized)

| Verification | Purpose |
|---|---|
| Read-only revalidation of the live database: server version, `pg_roles`, `pg_auth_members` (recursive, with options), database, schema, table, column, sequence, function, type and language ACLs, `pg_default_acl`, ownership of every object, `pg_policies`, security-definer functions, `pg_hba_file_rules`, `password_encryption`, role-level settings | Prove that the live state matches migrations 001–008 before provisioning; nothing inferred until then. *(r2; direction U03-D9)* **Required** before provisioning, under a separate explicit operational authorization; **not** authorized now |
| Disposable test database | *(r2)* A fresh PostgreSQL **16.16 or later** instance (candidate image in stack ADR r4 §3) created from migrations 001–008 plus the candidate 009, with synthetic users, scopes and rows only (no copy of live or private data), created and destroyed per test run in an isolated container network. Needs the implementation authorization's container permission |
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
| M4 | Schemas | `dpt_guard`: USAGE only if the status check needs `principal_id()`. `dpt`, `dpt_public`, `dpt_ops`: no USAGE. `public`: USAGE through `PUBLIC`, no CREATE (007). `pg_catalog`, `information_schema`: USAGE through `PUBLIC`. *(r4)* CREATE on no **persistent** schema. The session's temporary namespace is governed not by schema CREATE but by database `TEMPORARY` (M3), so temporary-object creation is the expected residual R-2, not a refusal | 007, defaults | S; D |
| M5 | Tables, views, columns, sequences | None on any user relation (`has_table_privilege`, `has_column_privilege`, `has_sequence_privilege` false for every privilege) | 007, 008, 009 | S; D |
| M6 | Functions and procedures | In `dpt_guard`: EXECUTE on `principal_id()` only (if granted); none of the other 34 distinct signatures (static count, §7.1). In `pg_catalog`: PostgreSQL's default `PUBLIC` EXECUTE remains, including large-object, advisory-lock, notification, `pg_sleep` and same-role signalling functions; their capabilities are listed as G3 residuals, not hidden. No procedures exist in 001–008. *(r4)* The accepted routine set is an **explicit allowlist**: U03-T46 enumerates every routine in every schema for which `has_function_privilege(L, oid, 'EXECUTE')` is true, with its source (`PUBLIC` default, group grant, ownership); once reviewed, that enumeration is the allowlist, and every rerun must match it exactly | 007, 008, defaults | S partly; D (U03-T43, T46 authoritative) |
| M7 | Security-definer reachability | Of the 29 distinct `SECURITY DEFINER` signatures (static count), only `principal_id()` is executable by G or L, with a fixed `search_path`, returning only the caller's own user ID | 005–008, 009 | S partly; D |
| M8 | Types and languages | USAGE on types and on the trusted `plpgsql` language through `PUBLIC` (defaults); with `TEMPORARY` this permits temporary functions (G3 R-2). *(r4)* Enumerated with `has_type_privilege` and `has_language_privilege` and compared exactly against the reviewed list (U03-T46) | Defaults | D |
| M9 | Large objects | No access to large objects owned by others unless granted (`lo_compat_privileges` off by default: live value L). Creating its **own** large objects is possible through `PUBLIC` EXECUTE: G3 residual R-3 | Defaults | D/L |
| M10 | System catalogs and role settings | Readable through `PUBLIC` by design (role names, function source, policy definitions, role and database settings); accepted because the repository and every definition are public and no secret lives in a catalog; `pg_authid` not readable; other roles' query text in `pg_stat_activity` hidden | Defaults | D |
| M11 | Ownership | G and L own nothing at provisioning (no database, schema, relation, sequence, function, type, large object or publication) | 009, provisioning | S; D/L |
| M12 | Default ACLs | No `ALTER DEFAULT PRIVILEGES` in 001–009; PostgreSQL's defaults apply to future objects (new functions `PUBLIC` EXECUTE, new types `PUBLIC` USAGE); later migrations (U05 onwards) must revoke on creation; U03-T11 re-runs after each migration | 001–009 | S |
| M13 | Row security | No policy names G; with FORCE RLS on all 47 scoped tables and no table privilege (M5), G reads zero rows by two independent controls | 007 | S; D |

**G2 — service-enforced behaviour (verified only through the service, U03-T34; *(r4)* scoped to the service's own fresh connections and operations).** Every service connection is opened for one request and never reused, and runs a `READ COMMITTED READ ONLY` transaction. In it PostgreSQL refuses DDL (including `CREATE TEMP`), large-object creation and writes, and DML on persistent tables; it would **permit** DML on an already existing temporary table, which cannot exist on a fresh service connection because creating one is refused. The connection also has `search_path = pg_catalog, pg_temp` with `pg_temp` last and schema-qualified calls, statement, lock and idle timeouts, `row_security = on` and the admission checks of §7.4. These describe the service's connections and operations, not the credential; no claim covers every possible write by the credential.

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

**Expected refusals (G1, tested with the raw credential):** any user table, view, column or sequence; any `dpt_guard` function except `principal_id()`; *(r4)* `CREATE` in any **persistent** schema (temporary objects are R-2, expected); `SET ROLE`; other roles' backends; server files; `COPY … PROGRAM`; replication; any routine outside the reviewed M6 allowlist.

**Threat boundary.** G3 matters only if the credential leaves the service: it exists only as a runtime-mounted secret in the service container and is sent only to PostgreSQL over `verify-full` TLS. Nothing in this contract claims "no writes of any kind" for the raw credential.

**Unresolved least-privilege conflict (reported, not resolved).** The frozen principal plan requires the per-subject LOGIN to have "No … broad CREATE/TEMP privileges … or arbitrary function execution". R-2 (`TEMPORARY`) and R-3 (large-object writes through `PUBLIC` EXECUTE) are inherited from `PUBLIC` and cannot be removed for one role without changing `PUBLIC`'s privileges, which the Owner directed not to do in this remediation. Therefore:

- **Disposable U03 implementation may proceed**: it measures every residual exactly (U03-T12).
- **Live provisioning is BLOCKED** until either (a) a separately reviewed **PUBLIC-hardening migration amendment** is accepted (for example revoking `TEMPORARY` on the DoomParfum database and EXECUTE on the large-object write functions from `PUBLIC`, and granting them back explicitly to the roles that need them, after a blast-radius assessment of the five existing roles, operator tooling and ETL), or (b) the Owner accepts the residual through the frozen annex's own amendment procedure (register §12, C-PUBLIC-H). Owner acceptance of a residual does not silently weaken the frozen requirement. *(r4)* Route (a) needs, before acceptance: the reviewed migration, the blast-radius assessment, and evidence for the effective `PUBLIC` and routine privileges after it, database reachability (`pg_hba`), a least-grant revalidation of every existing role, and a rehearsed rollback. A disposable result cannot satisfy the live revalidation. No global revoke is authorized.
- R-4, R-5, R-7 and R-9 cannot be removed by privileges for one role in PostgreSQL; R-6 could only be removed globally. They are availability residuals inside the credential-custody boundary.

**What must still be proven.** Every G1 row and the exact G3 set need the disposable database (D); every row needs the live revalidation (L) before provisioning.

## 8. Recovery and rollback

| Situation | Action (each under the appropriate authority) |
|---|---|
| Disable the application | Stop the read service: every session ends (memory store); no data is affected |
| Revoke one subject | *(r4)* §5A R1 (`NOLOGIN`, then activation record `DISABLED`), R2 single-step revocation of its sessions, R3 and R4 cancellation, close and operator sweep; remove its binding (new binding version); drop or rotate its credential. Any later re-activation follows R5 to R8 with a new credential generation |
| Credential compromise | *(r4)* The full §5A lifecycle R1 to R8 (R1 makes the LOGIN `NOLOGIN` first), then review audit metadata |
| Roll back the migration | A new reverse migration (never editing 009 in place) that drops the group role only after every member LOGIN has been dropped or detached; no existing role, grant, policy or row is touched |
| Preserve | Operator subjects, scopes, source evidence, holds, proposals, selections, receipts and all migrations 001–008 |

No destructive script is authorized by this contract.

## 9. Acceptance tests and negative controls (SPECIFIED / NOT RUN)

Reused without change: **P30-SEC-01** (forged subject, issuer, audience, unsigned token, supplied overrides), **P30-SEC-03** (admin, BYPASSRLS, owner/writer/curator membership, impersonation), **P30-SEC-04** (`SET ROLE`, GUC, `SET SESSION AUTHORIZATION`, escalation), **P30-SEC-05** (revoked, expired, fixed, rotated session; replay; wrong nonce, state, PKCE, redirect; CSRF), **P30-SEC-06** (interleaving, cancellation, disconnect, failed rollback, no cross-subject reuse), **P30-SEC-13** (every byte, count, depth, node cap −1/cap/+1; duplicate, unknown, coerced keys; invalid encoding — for the U03-owned routes and the shared parser), **P30-SEC-14** (deadline and cancellation at every stage), **P30-SEC-15** (logout and user switch), **P30-SEC-17** (exact grant manifest; forbidden paths fail). Also reused from SUS-1 r5 *(r4: revision updated)*: **APP03-T19 to T26, T35, T36, T40, T42, T44, T45, T49, T50, T58 to T67, T71 to T74** (authentication transaction, completion races, tombstones, proof parsing, cache, back-channel) and **T27 to T30, T37, T39, T46 to T48, T51 to T56, T68 to T70** (revocation, validity predicate, handoff and publication records, service side with the synthetic controlled enqueue; the actual-enqueue parts belong to U06, and the UI-side parts of T37 to T39, T56 and T75 to U07).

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
| U03-T08 | *(r2; r3; r4: durable disable and final fence)* Credential rotation through §5A, cases: (a) rotation during an active request; (b) the old credential used for a new connection after R1 and after R8; (c) a connection authenticated **before** R1 kept open on purpose; (d) cancellation not acknowledged within 1000 ms; (e) partial rotation failure (secret remount fails; the R8 old-secret probe succeeds); (f) a request carrying a stale binding version or credential generation; (g) another subject active throughout | (a) no handoff after the revocation step; its lease ends `CLOSED`/`DISCARDED`; (b) refused by the server in both phases (`NOLOGIN`, then the password); (c) the test first shows the server still serves it after R1 and R5 (PostgreSQL behaviour), then that the R4 sweep or the R7 fence removed it before R8; (d) lease `DISCARDED` and the backend terminated by the operator before R8; (e) binding stays disabled; (f) admission or handoff refused; (g) the other subject unaffected |
| U03-T09 | Per-session and global in-flight limits and the session rate limit | Excess rejected before any connection is opened |
| U03-T10 | Deadline paths: acquisition > 500 ms, statement timeout, lock timeout, cancellation acknowledgement > 1000 ms | Fixed failure; connection discarded; no late result |
| U03-T11 | *(r3: G1 only)* **Effective**-privilege comparison of G and L against every G1 row M1 to M13 of §7.6, computed with the `has_*_privilege` functions over every database, schema, relation, column, sequence, function, type, language and large object, the recursive `pg_auth_members` closure with options, ownership of every object class, `pg_default_acl` and the security-definer list; repeated after each migration | Exact match, with the `PUBLIC`-derived rows reported explicitly as inherited; zero user-relation privileges; only `principal_id()` executable in `dpt_guard`; no membership other than G; no ownership |
| U03-T12 | *(r3: S4-03; r4: oracle corrected)* With the **raw** LOGIN credential, outside the service, in an explicit `READ WRITE` transaction after `SET default_transaction_read_only = off`: attempt every expected refusal of §7.6 and exercise every residual R-1 to R-9 | Every expected refusal refused by the server; temporary-object creation succeeds and is recorded as R-2 (expected, not a refusal); the observed residual set equals R-1 to R-9 exactly; **any** capability outside that set, or any routine outside the M6 allowlist, fails the test; results recorded as evidence for the C-PUBLIC-H decision |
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
| U03-T24 | *(new in r2)* Proof-validation unit matrix of SUS-1 r5 §4B against a synthetic test issuer (§14) | Every APP03-T42 case refused; the positive control accepted |
| U03-T25 | *(r2; r3; r4)* Authorization, reservation and handoff primitive (§5B) under a deterministic scheduler: every interleaving of `admit`, `authorize`, `reserve`, synthetic `emit_start`/`emit_body`, `revoke`, `cancel` and `confirm` | No handoff after a revocation or cancellation took effect; no confirmation of an `INVALIDATED`, `EXPIRED`, `RESERVED` or revoked record; leases and records always cleaned up; every outcome consistent with O-PUB *(S6f)* |
| U03-T26 | *(new in r2)* Single-instance guard | Start-up refuses more than one worker or process |
| U03-T27 | *(new in r2)* Server version floor | Admission refuses a server below 16.16 |
| U03-T28 | *(new in r2)* Start-time session disposition and method allowlist at the service (SUS-1 r5 AT-04, AT-11) | Relayed methods other than `POST` (start) and `GET` (callback) refused; AT-11 cases (a) to (d) behave as specified |
| U03-T29 | *(new in r2)* Test-only identity provider containment | The synthetic issuer, its keys and any test switch are absent from the runtime build and image (build-output and dependency scan); the runtime has no code path that accepts an unsigned or test-issued proof |
| U03-T30 | *(new in r3; r4)* Primitive with the synthetic controlled enqueue: after `reserve` and before `emit_start`, and again between `emit_start` and `emit_body`, each of revocation, binding-version change, credential-generation change, epoch change, each strict deadline and cancellation | *(S6f)* Exactly the O-PUB outcomes (§5B) at P1, P2 and P3 for every event in E: no emission at P1; `ABORTED` with no body at P2; record `INVALIDATED` or `EXPIRED` and confirmation refused at P1 to P3; cleanup complete |
| U03-T31 | *(new in r3; r4)* Boundaries on a controllable clock: gate age t_gate + 99, + 100 and + 101 ms; each strict deadline at d − 1 ms and at exactly d | 99 and 100 permitted, 101 refused; d − 1 ms permitted, d refused |
| U03-T32 | *(new in r3; r4: barrier withdrawn)* Single-step revocation: `revoke` while a synthetic handoff is held before `emit_start` and before `emit_body`; an await on cleanup cancelled; a second session active | The generation is incremented before `revoke` returns; the held handoff fails V; the cancelled await leaves the invalidation in force; the second session proceeds (no lock held) |
| U03-T33 | *(new in r3; r4)* Publication records PH-1 to PH-9: reservation at capacity, handle in the start metadata, confirmation before the handoff, after an abort, after cancellation, after `revoke`, with a wrong session, with a wrong `request_ref`, replayed, at each expiry bound, after lease cleanup; purge; restart | Each rule holds; a wrong owner leaves the record unchanged; release is atomic with the terminal transition; the handle never appears in an envelope, browser-facing output or log |
| U03-T34 | *(new in r3: S4-03, G2; r4: oracle scoped)* Through the service's own fresh connections: DDL including `CREATE TEMP`, large-object creation and write, DML on persistent tables; and a check that no temporary table exists on any service connection | Each refused by the read-only transaction; no temporary table exists; `search_path`, timeouts and `row_security` as specified; no claim is made about writes outside the service's operations |
| U03-T35 | *(new in r3: S4-03)* Intentional read-write control: a disposable control role with an explicit grant performs a write in a `READ WRITE` transaction under the same harness | The write succeeds, proving the harness can observe writes, so the negative results of U03-T12 and U03-T34 are meaningful |
| U03-T36 | *(new in r3: S4-04; r4)* Restart or crash at every R1 to R8 boundary of §5A, including between R1 (a) and (b) and inside R8 | Start-up state exactly as in the §5A table; never `ACTIVE` without the operator's record and marker; never activated by a mounted secret; every stale secret refused by the server |
| U03-T37 | *(new in r3: S4-04; r4: S5 delta finding 4)* Version and identity combinations: stale secret remount; binding record ahead of the secret; activation record ahead of both; malformed or missing record or marker; a **coherent stale set** of record, binding and secret restored after R1 and after R8; a LOGIN dropped and re-created with the same name | Each disabled (fail closed): mismatches by the service, the coherent stale set by the server's refusal, the re-created role by the OID check |
| U03-T38 | *(new in r3: S4-08; r4: S5 delta finding 7)* Admission semantics, as separate cases: (a) **start rate**: 10 starts at t = 0, an 11th at t = 59.9 s (refused) and at t = 60.1 s (accepted); 20 concurrent starts (exactly 10 accepted); (b) **live-transaction cap**: 4 live transactions then a 5th start; (c) **failed-attempt budget**: 5 failures then a start (refused) and again after 60 s; 5 concurrent callbacks that all fail, then a 6th concurrent callback (refused at admission: no work, no `Set-Cookie`, not logged); saturated callbacks while failures accrue; failures before record lookup; *(S6f)* an admitted callback cancelled by browser disconnect, one that reaches D, one that ends on an internal error, and one that succeeds (each converts or releases its reservation exactly once, AD-4 (i) to (iii)); an abandoned start that never receives a callback (no effect on F or O); (d) **per-session reads**: 30 within a rolling 60 s then the 31st, including a burst straddling the window edge; (e) restart | Rolling semantics hold (no fixed-window doubling at the edge); exact counts under concurrency; the failure log never exceeds 5 entries; exhaustion refuses before any record or connection; restart resets, as documented |
| U03-T39 | *(new in r3: S4-09)* Audit custody in the running container: drive every negative test, then inspect stdout, stderr, the container's log-driver configuration and the host's persisted container logs | No audit record, actor reference, `request_ref`, token, code or handle anywhere outside the in-memory ring; diagnostics contain only DG-1 content; the log-driver policy matches the fixed configuration |
| U03-T40 | *(new in r3: S4-05; r4)* Service side of SUS-1 r5 APP03-T58 to T64 and T71 to T73 against the synthetic test issuer | Lineage, tombstones, the final predicate, cookie neutrality and cap races as specified |
| U03-T41 | *(new in r3: S4-06; r4)* Service side of APP03-T65, T66 and T74 (strict parsing, key eligibility, the cache rule and the snapshot at issuance) against the synthetic test issuer | As specified |
| U03-T42 | *(new in r3: S4-07)* Back-channel deadline and worker budget (§6B) with a fault-injecting test issuer: slow connect, slow handshake, slow headers, slow-drip body, oversized body, redirect, wrong certificate, both worker slots busy | Every attempt ends by D; each worker thread ends by D plus one operation's granularity (measured); slots released only when threads return; late results discarded; fail-fast when full. If BC-3 cannot be met: H1 BLOCKED, H1a evaluated (BC-8) |
| U03-T43 | *(new in r3: S4-10)* Catalog inventory oracle: list installed `dpt_guard` functions with signatures, OIDs, `prosecdef`, `proconfig` and ACLs in the disposable database after 001–009 | Becomes the authoritative inventory; compared with the static counts (37 statements, 35 distinct signatures, 30 / 29 definer); every difference reported |
| U03-T44 | *(new in r4: S5 delta finding 1)* Synthetic controlled-enqueue outcomes at `emit_start` and at `emit_body`: raise, would block, unknown outcome, and a timeout around the call | `ABORTED`; treated as not handed off; record `INVALIDATED` and never `ELIGIBLE` (O-PUB) |
| U03-T45 | *(new in r4: S5 delta finding 4)* Activation procedure in the disposable database: initial activation; a re-enable attempted without rotation; the R7 fence with a backend kept alive by an authentication in progress at R1 | The procedure refuses a re-enable without a new credential generation; the fence finds and terminates the surviving backend before R8; the initial-activation evidence is recorded |
| U03-T46 | *(new in r4: S5 delta finding 3)* Routine, type and language allowlists: after 001 to 009, enumerate every routine, type and language usable by L, with the source of each privilege | Exact match with the reviewed allowlists; any addition fails the test; repeated after each migration |
| U03-T47 | *(new in S6f)* Every row of the §5E tables I-PUB (P-1 to P-8), I-ROT (R-a to R-h; the operator steps simulated in the disposable database), I-AUTH (A-1 to A-10; synthetic issuer, simulated cookie jar for A-9 and A-10) and I-ADM (F-1 to F-8), run under a deterministic scheduler and clock | Each observed outcome equals the table's expected outcome; any divergence fails the test and is reported against the row number |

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

*(r4)* No new Owner direction accompanied the S5 delta review (register revision 4 §11). Revision 4 applies the recorded directions, in particular APP-03's "Do not accept a weaker pre-publication revocation residual" (single-step revocation, §5B) and E7 T2 (operator fence, §5A).

## 12. Contract acceptance wording template — NOT an answer

> Contract: POST30-U03-CONTRACT-1 revision 4 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Decisions: D-U03 <…> (including the §14 values), D-PUBLIC <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 13. Separate implementation authorization template — NOT given

> Task: <task ID allocated by the Owner>. Implements: POST30-U03-CONTRACT-1 revision 4 at SHA-256 <…> with POST30-STACK-ADR-1 revision 4 at SHA-256 <…>. Branch: <name> from `main` <SHA>. Allowed files: <exact list from §3>. Permitted operations: installing the pinned dependencies into an isolated environment; building the service container; creating and destroying a disposable PostgreSQL 16.16-or-later test database from migrations 001–009 with synthetic data only; running the synthetic test issuer of §14 inside the isolated test network. Not permitted: any connection to the live or Owner database, provisioning, credentials for real subjects, a real Keycloak realm or account, deployment, changes outside the allowed files, push or PR without a separate publication authorization. Required evidence: every §9 test and the reused P30-SEC and APP03 tests, with exact commands and results; independent review; Draft PR; Human Owner merge. Date/time and Owner reference: <Owner supplied>.

## 14. Exact remaining values and mechanisms (new in r2; revised in r3)

The contract can honestly be called **exact** only when every row has an accepted value. Values are proposals; none is accepted. Rows marked *(r4)* changed in revision 4; rows marked *(r3)* in revision 3.

| # | Item | Candidate (PROPOSED) | Needed by |
|---|---|---|---|
| E1 | *(r4)* Authentication-transaction capacity | ≤ 4 live transactions; ≤ 64 records including tombstones (SUS-1 r5 AT-16); ≤ 10 accepted starts per rolling 60 s; ≤ 5 failed attempts per rolling 60 s (frozen limit), enforced at callback admission with outstanding callbacks counted (§6A AD-4); lifetime ≤ 300 s | Contract acceptance (A) |
| E2 | *(r3; direction)* Admission key and rate-limit lifecycle | One global subject-independent authentication key; no forwarded or client address; rolling 60 s windows everywhere, including the frozen per-session read rate; reset on restart (§6A) | A |
| E3 | *(r4)* Memory limits and cleanup | Sessions ≤ 3 per subject and ≤ 16 in total; live transactions ≤ 4 and transaction records ≤ 64; leases ≤ 8 in flight; publication records ≤ 16 (≤ 4 per session), counted from reservation; key-set keys ≤ 10; back-channel workers ≤ 2; audit ring ≤ 10000 × 512 B; purge on access and at least every second | A |
| E4 | Session verifier format | Secret: 32 random bytes, base64url, 43 characters (frozen); verifier: SHA-256 of the secret's bytes, compared in constant time; lookup by the verifier; the secret itself never stored | A |
| E5 | Exact authentication-route parameters | SUS-1 r5 AT-14 | A |
| E6 | *(r3; direction)* Audit custody | §5D: in-memory ring only; no audit emission to any stream; diagnostics separate (DG-1 to DG-4) | A |
| E7 | *(r4; direction)* Credential-generation coordination | §5A R1 to R8: durable disable by `NOLOGIN`; a new credential generation on every re-enable; exact LOGIN and role-OID check on every connection; R7 final backend fence; termination path **T2** (operator) | A |
| E8 | Per-LOGIN connection limit | 9 (8 in flight plus 1 for admission self-checks) | A |
| E9 | Allowed source paths | §3, fixed as an exact file list at implementation authorization | B |
| E10 | Synthetic identity-provider test strategy | A **test-only** OIDC issuer inside the isolated test network (an in-process stub serving discovery, key set and token endpoints from throw-away keys, with fault injection for §6B, or a disposable Keycloak 26.8.2 container with a synthetic realm and user), reached through the same code path and TLS validation as production. No runtime flag, variable or code path accepts a test issuer or skips any §4B rule; the runtime image contains none of it (U03-T29) | B |
| E11 | Disposable PostgreSQL version and setup | `postgres:16.16-trixie` at a pinned digest (re-verified), created per run from migrations 001–009 with synthetic rows, destroyed afterwards, internal-only network. Live PostgreSQL maintenance is **not** a prerequisite for this | B |
| E12 | TLS test strategy without real credentials | A throw-away test CA generated inside the test run for the database, issuer and internal hops; never reused or committed; negative tests with wrong CA, wrong host name and expired certificate | B |
| E13 | Runtime and dependency verification prerequisites | Re-verify every stack-ADR pin, digest and advisory at implementation authorization; produce the hash-pinned lock and compare it with stack ADR r4 §4.1 | B |
| E14 | Live prerequisites | PostgreSQL ≥ 16.16 (PR-8); live revalidation (PR-7); `pg_hba` restriction of application LOGINs to the DoomParfum database; the C-PUBLIC-H outcome (§7.6); provisioning (PR-6); a real Keycloak realm and the Owner's account; the Owner's issuer/`sub` binding | C (each separately authorized) |
| E15 | *(r4)* Publication timing | Gate age ≤ 100 ms after the rights re-evaluation end, inclusive (frozen); strict deadlines (request hard deadline, session idle and absolute expiry, rights and selection deadlines); publication-record expiry min(reservation + 2000 ms, request hard deadline, session absolute expiry, rights or selection deadline), strict. Revision 3's UI confirmation deadline Δ_UI is **withdrawn** (SUS-1 r5 UP-02, UP-G1) | A (values); U06/U07 (demonstration) |
| E16 | *(r4)* Key-set and discovery caching | SUS-1 r5 PV-24 and PV-27: age since the last successful fetch; key set refreshed at 300 s, transient-failure fallback only below 900 s, a definitive-invalid document fails closed with no fallback; unknown-`kid` refresh ≤ 1 per 60 s, single-flight; discovery hard cutoff 3600 s with no fallback and precedence over the key-set fallback; monotonic snapshots; snapshot re-checked at issuance | A |
| E17 | *(new in r3)* Back-channel deadline | One monotonic deadline of 4000 ms per callback sequence within the 5000 ms request deadline; per-operation remaining-time timeouts; 2 workers; no DNS (§6B) | A (contract); B (H1 demonstration) |
| E18 | *(r4)* Binding activation | Operator-written, versioned, read-only activation record (fields per §5A, including the role OID); the database server as the currency authority (`NOLOGIN` while disabled; a new credential generation on every re-enable); secret files named by credential generation; exact format and mount path fixed at implementation authorization | A (model); B (format) |
| E19 | *(new in r3)* Raw-credential residuals R-2 and R-3 | Not removable without a `PUBLIC` change; live provisioning blocked pending C-PUBLIC-H (§7.6) | C |

## 15. Finding dispositions (new in r2)

No finding is closed by its author; closure needs a fresh non-author review.

**Revision 4 dispositions (S5 delta review).** Source: the S5 delta review (Codex, GPT-6 family, session `01a22ce4-002a-70c1-887b-2ce46c793e61`, 2026-11-30; report SHA-256 `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef`, 25066 bytes, verified by the S6 author against the supplied file). No finding is closed by its author; closure needs a further non-author review of the revision 4 hashes. The full matrix is in the DPT-PLAN-011 S6 report.

| Delta finding | Severity | Affected clauses (r3) | Correction (r4) | Future tests | Frozen amendment required? | Remaining blocker | Owning unit | Status |
|---|---|---|---|---|---|---|---|---|
| 1 — S4-01 / N-5 immediate invalidation (U03 part) | HIGH | §5 final recheck; §5B `commit`, `emit_*`, `revoke`; §5A R2; §14 E15 | Validity predicate with inclusive gate age and strict deadlines, evaluated in the same step as the synthetic controlled enqueue; single-step `revoke`; uncertain enqueue fails closed; `REVOKING`, barrier and Δ_UI withdrawn | U03-T25, T30 to T32 (amended); T44 (new) | No | U06 controlled enqueue (BLOCKED / NOT DEMONSTRATED, not a U03 blocker) | U03; U06 | ADDRESSED IN PROPOSED TEXT |
| 2 — S4-02 / N-6 record lifecycle | MEDIUM | §5C PH-1, PH-3 to PH-6, PH-8 | Reserve before carriage; confirmable only after handoff; request association; wrong owner leaves the record unchanged; deadline caps; atomic release on abort, cancellation, revocation, expiry | U03-T33 (amended) | No (N-6) | U06 transport, U07 consumption | U03; U06; U07 | ADDRESSED IN PROPOSED TEXT |
| 3 — S4-03 / C-PUBLIC-H disposable oracle | MEDIUM (disposable); HIGH (live) | §7.6 M4, M6, M8, G2, expected refusals; U03-T12, T34 | Persistent schemas separated from the temporary namespace; explicit routine, type and language allowlists; service oracle scoped to fresh connections; live hardening evidence listed | U03-T12, T34 (amended); T46 (new) | Live: yes unless separately reviewed hardening meets the rule (C-PUBLIC-H) | **Live provisioning BLOCKED** (C-PUBLIC-H) | U03; separate migration amendment | ADDRESSED IN PROPOSED TEXT (oracle); **BLOCKED** (live) |
| 4 — S4-04 rotation and restart | HIGH | §5A activation model, R1, R4, R7, R8, restart table; §7.4; §8 | Server as currency authority (`NOLOGIN` while disabled, rotation on every re-enable); role-OID check; durable disable before rotation continues; R7 final fence; R8 probes after re-enabling LOGIN; initial activation | U03-T08, T36, T37 (amended); T45 (new) | No | Operator procedure not executed; real T2 needs separate authority | U03 | ADDRESSED IN PROPOSED TEXT |
| 7 — S4-08 failed-attempt admission | MEDIUM | §6A AD-4, AD-8; §14 E1 | Budget at callback admission with outstanding callbacks counted; refusal without work, cookie or log entry | U03-T38 (rewritten) | No | None | U03 | ADDRESSED IN PROPOSED TEXT |
| 8 — reference alignment | MEDIUM (advisory part in stack ADR r4) | §4 PR-2 (ADR revision 2) | PR-2 now names stack ADR revision 4; the ADR's 64-transaction figure is reconciled there | — | No | Advisory exclusions verified at B-2 (stack ADR r4) | U03; stack ADR | ADDRESSED IN PROPOSED TEXT |

**S6 formal pass (S6f) additions to the revision 4 dispositions.** These are made under the Owner's formal S6 instruction of 2026-12-01. No finding is closed by its author. The complete disposition matrix, with controlling frozen clauses, is in the DPT-PLAN-011 S6 r2 report.

| Delta finding | S6f addition | Clause | Future tests | Remaining blocker | Status |
|---|---|---|---|---|---|
| 1 | Shared oracle O-PUB; interleavings I-PUB | §5B, §5E | U03-T25, T30, T44 (aligned); T47 (new) | U06 controlled enqueue; UP-G1 (U07) | ADDRESSED IN PROPOSED TEXT (U03 part) |
| 2 | Exact record states `RESERVED`, `ELIGIBLE`, `CONSUMED`, `INVALIDATED`, `EXPIRED`; exhaustive transitions; reclamation; idle expiry at confirmation | §5C PH-1, PH-3 to PH-6, PH-8, PH-10 | U03-T33; T47 | U06 transport; U07 consumption | ADDRESSED IN PROPOSED TEXT |
| 4 | Marker authenticity and custody; rollback rejection independent of the marker; interleavings I-ROT | §5A, §5E | U03-T36, T37, T45; T47 | Operator procedure not executed | ADDRESSED IN PROPOSED TEXT |
| 5 | Interleavings I-AUTH (U03 owns the authority) | §5E | T47; SUS-1 r5 APP03-T58 to T64, T71 to T73 | Browser cookie ordering (U07 evidence) | ADDRESSED IN PROPOSED TEXT |
| 6 | Refresh ownership | §6B BC-7 | APP03-T66, T74; U03-T42 | Keycloak runtime NOT VERIFIED | ADDRESSED IN PROPOSED TEXT |
| 7 | Reservation, release, conversion, expiry, cancellation, abandonment; four separate limits; interleavings I-ADM | §6A AD-4, AD-11, §5E | U03-T38 (extended); T47 | None | ADDRESSED IN PROPOSED TEXT |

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

**Revision 3 → revision 4 change map.**

| Section | Change | Finding |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 4 identity; S6 scope; companion revisions | Consistency |
| §4 | PR-2 names stack ADR revision 4 | Delta 8 |
| §5 | Credential-rotation and final-recheck rows | Delta 1, 4 |
| §5A | Rewritten: trusted current activation state, durable disable, R7 final fence, R8 probes, initial activation, restart and stale-mount table | Delta 4 |
| §5B | Rewritten: validity predicate, synthetic controlled enqueue, single-step revocation; barrier withdrawn | Delta 1 |
| §5C | Rewritten: reservation before carriage, states, request association, wrong owner, deadline caps, release | Delta 2 |
| §6A | AD-4, AD-8 | Delta 7 |
| §7.4 | Role-OID check | Delta 4 |
| §7.6 | M4, M6, M8, G2 paragraph, expected refusals, live-provisioning bullet | Delta 3 |
| §8 | Revoke-one-subject and credential-compromise rows | Delta 4 |
| §9 | Reuse list; U03-T08, T12, T25, T30 to T34, T36 to T38, T40, T41 amended; T44 to T46 new | Delta 1 to 4, 7 |
| §11 | S6 note | — |
| §12, §13 | Templates updated to revision 4 | Consistency |
| §14 | E1, E3, E7, E15, E16, E18 | Delta 1, 2, 4, 5, 6, 7 |
| §15, §16 | Revision 4 dispositions; this map | — |
| §1 to §3, §6 (table), §6B, §7.1 to §7.3, §7.5, §10 | Unchanged except reference updates (SUS-1 r4 → r5, stack ADR r3 → r4, PV-26 → PV-27) | — |

**S6 formal map (pre-instruction draft `ca287ce` → this text).** All other sections are byte-identical to the draft.

| Section | Change | Finding |
|---|---|---|
| Warning | S6f paragraph | Consistency |
| §5A | Marker authenticity and custody paragraph | Delta 4 |
| §5B | `emit_body` names `ELIGIBLE`; shared oracle O-PUB after the negative controls | Delta 1, 2 |
| §5C | PH-1, PH-3 to PH-6, PH-8 state names and transitions; PH-10 new | Delta 2 |
| §5E | New: interleavings I-PUB, I-ROT, I-AUTH, I-ADM | Delta 1, 2, 4, 5, 7 |
| §6A | AD-4 accounting; AD-11 new | Delta 7 |
| §6B | BC-7 ownership | Delta 6 |
| §9 | U03-T25, T30, T38, T44 aligned; T47 new | Delta 1, 2, 7 |
| §15, §16 | S6f additions; this map | — |
