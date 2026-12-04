---
id: POST30-APP03-SUS-1
revision: 3
supersedes_candidate: "POST30-APP03-SUS-1 revision 2, SHA-256 077238c79b722b35d204ff7cf036c1fd4f62bcfbbca7c8e88dc432a28bfd5f3b (file Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2.md, kept unchanged); revision 1, SHA-256 62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c (file Post_PR30_APP03_Separate_UI_Server_Contract_Proposal.md, kept unchanged)"
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-11-30
timezone: Asia/Bangkok
tags: [doomparfum, planning-amendment, application, app-03, frontend-boundary, security, keycloak, public-safe]
source_of_truth: "../../README.md"
---

# APP-03 alternative SEPARATE-UI-SERVER — proposed contract POST30-APP03-SUS-1, revision 3

> [!WARNING]
> **PROPOSED / NOT ACCEPTED. Revised candidate (docs only).** APP-03 stays **REQUEST-REVISION / NOT ACCEPTED** ([[Post_PR30_Owner_Decision_Register]]). Revision 3 makes the targeted corrections the Owner directed on 2026-11-30 (register revision 2): the remaining gaps of SUS-IR-01 (authentication transaction and callback) and SUS-IR-02 (atomic publication and revocation), the self-hosted Keycloak evaluation direction where it touches SUS-IR-05, and a normative interpretation review of N-1 to N-4 (§20). SUS-IR-03, SUS-IR-04 and SUS-IR-06 are **carried forward unchanged**. Every section not listed in §19's revision 2 → 3 map is byte-identical to revision 2; revisions 1 and 2 stay unchanged in their own files. The SUS-IR findings come from static architecture-document reviews: they are **not** G-IND findings and have no bearing on DPT-GATE-012 / U01 r14. Keycloak is an Owner **design direction** to evaluate, not a selected provider: no Keycloak version, image, realm, client, account, credential, database or infrastructure is selected or created. This document authorizes no code, dependency, credential, certificate, network, Docker change or deployment, and answers no decision. **Operational / implementation authorization: NONE.**

Revision 1 prepared in DPT-PLAN-011 S2; revision 2 in DPT-PLAN-011 S3 (2026-11-28), both by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`; revision 3 in DPT-PLAN-011 S4 (2026-11-30) by Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`. The design directions accepted by the Owner (APP-01, APP-02, APP-04, APP-05, APP-06, APP-07) bind this revision. Read with [[Post_PR30_APP_Decision_Brief]], [[Post_PR30_Owner_Decision_Packet]] (APP-03), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1, POST30-READ-BUDGET-1), [[Post_PR30_Principal_and_Authorization_Plan]], [[Post_PR30_Backend_Stack_ADR_r2]] (POST30-STACK-ADR-1 revision 2, including the Keycloak evaluation), [[Post_PR30_U03_Application_Principal_Contract_r2]] (POST30-U03-CONTRACT-1 revision 2) and [[IMP-WEB-02_Next_Slice_Decision_Packet]] §7. When this proposal and a frozen annex differ, the frozen annex governs until the Owner accepts a revised exact contract.

## 1. What this contract changes, and what it keeps

| Topic | Frozen planning (PR #31) | This proposal |
|---|---|---|
| UI realization | Recommendation `APP03-COHOSTED-MINIMAL`; the ADR notes that "no microservice, dedicated Next.js server or TypeScript BFF is required" and rejects any "privileged BFF fallback" | The accepted Next.js V1.1 application (`web/`, merged at `a926385`, tree `be5cea26…`) becomes the separate browser-facing UI server. It holds **no authority**: it is not a BFF with its own database access, session authority or privileged fallback |
| Logical boundaries | UI depends on strict DTOs/use cases, never SQL/operator commands | Unchanged, and enforced across a process and network boundary |
| Backend | `APP01-C-PYTHON-SEPARATE`; FastAPI evaluated, not selected | Unchanged. The read service is the only component that authenticates, authorizes and reads data |
| Transport, budgets, cache | POST30-READ-1, POST30-READ-BUDGET-1, APP07 no-store | Unchanged; §8–§9 add the UI-server obligations needed to keep them true through a second hop |
| Design system | DPT-PLAN-012 as amended by DPT-PLAN-013; V1.1 accepted (IMP-WEB-02) | Preserved: components, layout, tokens, EN/TH routes, T1–T8 and the 192 approved mock translations are not reopened |

## 2. Components and responsibilities

```mermaid
flowchart LR
  B["Browser (untrusted)"] -- "HTTPS, canonical application origin; session cookie; short-lived auth-transaction cookie (§4A)" --> TLS["TLS terminator (candidate; UNSELECTED, §13)"]
  B -- "HTTPS, separate identity origin (login pages only, §13)" --> TLS
  TLS -- "fixed internal hop; forwarded headers trusted only from here" --> UI["UI server: Next.js V1.1 (presentation only)"]
  UI -- "internal network only; service credential + opaque session token" --> API["Read service: Python, FastAPI candidate (sole authority: authentication transaction, session store, generation, revocation, publication commit)"]
  API -- "genuine per-subject initial LOGIN, read-only tx, RLS" --> DB[("PostgreSQL (DoomParfum)")]
  API -- "internal only (§13): discovery, JWKS, token endpoint at the canonical issuer URL" --> TLS
  TLS -- "identity origin, allowlisted paths only; re-encrypted (§13)" --> IDP["Self-hosted Keycloak (evaluation direction; version and configuration NOT accepted)"]
  IDP --> KDB[("Keycloak's own PostgreSQL (isolated, §13)")]
```

| Responsibility | UI server (Next.js) | Read service (Python) | PostgreSQL |
|---|---|---|---|
| Authentication transaction (state, nonce, PKCE verifier, issuer binding, single use) | Never holds it; relays the start request and the callback parameters unchanged | **Owns** (§4A) | — |
| Authentication proof validation (state, nonce, PKCE S256, signature, issuer, audience) | Never | **Owns** | — |
| Session creation, verifier storage, rotation, expiry, **generation and revocation** | Never; sets or clears cookies exactly as the service instructs | **Owns** the single session authority (§11) | — |
| Subject → app actor → LOGIN binding | Never sees it | **Owns** (server-only binding) | Enforces through `session_user` |
| Authorization (scope, object, field, use, rights) and the **final authorization/publication gate** | Never decides; renders only what the service returned | **Owns**, before lookup, count, filter or page, and again at the final gate | **Enforces** RLS and grants |
| Request validation and budgets (POST30-READ-1/-BUDGET-1) | Applies browser-facing size, method and route checks; never relaxes service limits | **Owns** the normative checks | — |
| Rendering, localization, accessibility | **Owns** | Never renders HTML | — |
| Error presentation | **Owns** the localized views for the fixed safe codes (§9) | Emits only `Post30SafeError.v1` | — |
| Cache policy | Enforces no-store end to end (§8) | Emits no-store | — |
| TLS termination for the browser origin | Behind the terminator (§13) | — | — |

**Trust statement.** The UI server is inside the confidentiality boundary for session tokens, because every browser request reaches it with the cookie. It is **outside the authority boundary**: no decision of the UI server can grant access, and the UI server holds no session state of its own, so it can neither revoke a session nor enumerate a session's requests. Compromise of the UI server can therefore expose the private data of sessions passing through it while compromised, and that is a residual risk the Owner accepts or rejects with this option. It cannot widen any session's scope, because the service and the database check every call. *(r2: authority for the authentication transaction, generation and revocation stated explicitly; TLS terminator added; SUS-IR-01, SUS-IR-02, SUS-IR-05.)*

## 3. Browser-facing origin and internal boundaries

1. **One canonical application origin.** *(r3: the rule concerns the DoomParfum application; the identity provider's login origin is separate, §13.)* Only the browser-facing HTTPS application origin (TLS terminator in front of the UI server, §13) serves DoomParfum. The canonical origin is a fixed server-side configuration value; it is never derived from a request's `Host`, `Origin` or forwarded headers. The read service, both databases and any internal port are not published to the host network or to the browser. The current CSP `connect-src 'self'` stays: the browser never calls the read service, and never calls Keycloak from script (it reaches the Keycloak login origin only by top-level navigation).
2. **Internal service channel.** The UI server calls the read service over an internal-only network. The service authenticates the caller as "the approved UI server" with a service credential (mechanism **UNSELECTED**; candidates in [[Post_PR30_Backend_Stack_ADR]]). That credential identifies a caller, never a subject: the service must reject any data request that carries the service credential but no valid user session, and must never treat the UI server's identity as user authority (principal plan: a shared service LOGIN "is not magically the browser principal"). The two authentication-transaction operations of §4A are the only service operations that run without an existing application session, and they never return private data.
3. **No other path.** No database driver, connection string, SQL, ORM, adapter DTO or `database.*` import exists in `web/` (enforced by test APP03-T03). The UI container receives no database host, port or credential, has no network path to the database (APP03-T05) and has no general outbound internet access (§13).
4. **Forms and navigation.** *(r3, SUS-IR-01 C)* The mock's CSP has `form-action 'none'`. Live sign-in is two steps: the localized sign-in **page** (GET; renders a form; creates no state) and the sign-in **start** (a same-origin form POST that the server answers with a 303 redirect to the provider, §4A AT-01). The provider returns to the single registered callback with a top-level GET (§4A). Logout is a same-origin POST. The live CSP therefore allows `form-action` to `'self'` **and** to the exact Keycloak authorization endpoint origin (the 303 of the start POST is a form-submission redirect, which CSP Level 3 checks against `form-action`; exact browser behaviour **NEEDS VALIDATION**, APP03-T43), and nothing wider. This is a required, reviewable configuration change of the future task, not made here.
5. **Request classes.** *(r2, SUS-IR-01; r3)* Three classes are distinguished and handled differently: (a) **same-origin application mutations** (sign-in start, logout, and any future state-changing call): require an `Origin` header equal to the canonical origin (a missing `Origin` is refused) and, where the browser sends it, `Sec-Fetch-Site: same-origin`; logout additionally needs the SameSite=Strict session cookie; (b) **the authentication callback**: the only route exempt from the same-origin `Origin` requirement, protected by the authentication-transaction binding instead (§4A); (c) **reads** (GET/HEAD pages, and GET of the sign-in page): no state change; authorization at the service. No other route receives an exception.

## 4. Session and subject propagation

| Rule | Requirement |
|---|---|
| SP-01 | The browser holds the opaque **application-session** secret only in a `__Host-` session cookie (Secure, HttpOnly, Path=/, no Domain, **SameSite=Strict**), as in the principal plan. The only other authentication cookie is the separate, short-lived **authentication-transaction** cookie of §4A, which never carries or becomes the session secret. No token in URLs (other than the provider's one-time authorization code and `state` on the callback, §4A), `localStorage`, IndexedDB, client JavaScript or analytics. *(r2, SUS-IR-01)* |
| SP-02 | For each private read, the UI server forwards to the service only: the opaque session secret from the cookie, the validated operation and its strict request DTO, a fresh `request_ref`, and the request's language. It never forwards or invents an actor ID, subject, scope, LOGIN, role or tenant |
| SP-03 | The service reconstructs `RequestContext.v1` from the verified session every time, and rejects submitted internal-context keys (POST30-READ-1) |
| SP-04 | `Set-Cookie` values for session creation, rotation and clearing, and for the authentication-transaction cookie, are produced by the service and passed through by the UI server byte for byte. The UI server never mints, extends or decodes either cookie |
| SP-05 | The UI server keeps no session store and no "authenticated=true" cache. A session check in the Next.js Proxy is **optimistic only** (cookie present, well-formed, size cap) and never a substitute for the service check (Next.js authentication guide: Proxy checks are optimistic, and "the majority of security checks should be performed as close as possible to your data source") |
| SP-06 | CSRF: for **same-origin application mutations** (class (a) of §3 item 5, including the sign-in start): a same-origin `Origin` check at the UI server and the service's own check of the relayed `Origin`, per the exact future CSRF contract; logout also needs the SameSite=Strict session cookie. For the **callback**, CSRF and login-CSRF protection is the authentication-transaction binding of §4A, not an `Origin` check, because the callback is a cross-site top-level navigation from the provider. *(r2, SUS-IR-01; r3: sign-in start moved to class (a))* |

### 4A. Authentication transaction (new in r2; corrected in r3; SUS-IR-01)

The authentication transaction is separate from the application session. It exists only between sign-in start and callback completion, needs **no** existing application session, and is owned by the read service. *(r3: AT-01, AT-03, AT-04, AT-05, AT-07, AT-08, AT-09 and AT-G1 amended; AT-11 to AT-15 new; the proof-validation profile is §4B. AT-02, AT-06, AT-10 and AT-G2 are unchanged.)*

| Rule | Requirement |
|---|---|
| AT-01 | *(r3)* **Start.** The localized sign-in **page** (GET) only renders a form and creates nothing. The sign-in **start** is a same-origin form `POST` to one exact start path (exact path in the future UI task), class (a) of §3 item 5: the UI server and the service both refuse it before any state change unless `Origin` equals the canonical origin (a missing `Origin` is refused) and, where sent, `Sec-Fetch-Site` is `same-origin`. A cross-site page therefore cannot create, replace or exhaust transactions. Only then does the service create a transaction record: a fresh 32-byte random transaction handle, a fresh `state` (32 random bytes, base64url, 43 characters), a fresh `nonce` (same form), a PKCE S256 `code_verifier` (32 random bytes, base64url, 43 characters) and its `code_challenge`, the pinned issuer and client identifiers, the provider-configuration version, the allowlisted return-route identity, the start intent (AT-13), the start-time session disposition (AT-11), the request language, created and expiring timestamps. The service stores only a verifier of the handle (SHA-256), never the handle itself |
| AT-02 | **Transaction cookie.** The service returns a `Set-Cookie` for a `__Host-` transaction cookie carrying only the opaque handle: Secure, HttpOnly, Path=/, no Domain, **SameSite=Lax** (needed because the provider's return is a cross-site top-level GET), Max-Age ≤ 300 seconds. The cookie is distinct in name and value from the session cookie and never authorizes any read |
| AT-03 | *(r3)* **Redirect.** The UI server answers the start POST with a `303` to the service-built authorization request, whose exact parameter set is §4B PV-01 (authorization-code flow, PKCE S256, `response_mode=query`, the single registered callback URL, `state`, `nonce`, `max_age=300`). The return target is an allowlisted route identity held in the transaction record, never a URL taken from the request |
| AT-04 | *(r3)* **Exact method allowlist.** The sign-in page accepts `GET` (and `HEAD`, with no side effect). The **start** path accepts exactly `POST`. The **callback** path accepts exactly `GET`. Every other method on the start and callback paths (`HEAD`, `OPTIONS`, `PUT`, `DELETE`, `PATCH`, `GET` on start, `POST` on callback, and unknown methods) receives a fixed `405` with an `Allow` header naming only the permitted method, **before** any relay to the service, transaction lookup or consumption. This is enforced at three layers: (1) the UI-server Proxy method allowlist for the two exact paths; (2) the route handlers, which must define explicit `HEAD` and `OPTIONS` handlers returning `405`, because Next.js 16.4.6 **automatically implements `HEAD` by calling the `GET` handler and `OPTIONS` as a `204`** (verified in `next/src/server/route-modules/app-route/helpers/auto-implement-methods.ts` at tag `v16.4.6`, lines 35–44 and 49–71), so a `HEAD` to an undefended callback would execute it and consume the transaction; (3) the service, whose start and complete operations are internal-only and refuse unless the relayed browser method is exactly `POST` (start) or `GET` (callback). The service must use FastAPI path operations for these (FastAPI 0.165.0 `APIRoute` sets exactly the declared methods, `fastapi/routing.py` line 1111), never a plain Starlette `Route`, which adds `HEAD` to any `GET` route (Starlette 1.10.0 `starlette/routing.py` lines 246–247). The callback remains the **only** route exempt from the same-origin `Origin` requirement, and only for `GET` on that exact path (APP03-T35, T36) |
| AT-05 | *(r3)* **Binding and proof.** The service accepts the callback only if: the transaction cookie is present and its handle's verifier matches one unexpired, unconsumed record; the callback parameters pass AT-14; the returned `state` equals that record's `state` (constant-time comparison); the record is **consumed atomically** on first use, success or failure; the authorization-response `iss` equals the pinned issuer **before** any token request (PV-09); the token exchange sends the record's PKCE verifier and the client authentication of PV-17; and the ID token passes **every** rule of §4B. Any failure is AT-08 |
| AT-06 | **Session issuance and fixation.** Only after AT-05 succeeds does the service mint a **new** application session (new secret, new generation) for the bound subject; any application-session cookie that arrived with the callback is ignored for authentication and its session, if valid, is revoked (no reuse, no upgrade). The service returns the new session `Set-Cookie` and a clearing `Set-Cookie` for the transaction cookie (Max-Age=0) |
| AT-07 | *(r3)* **First same-site request after login.** The callback completes with a `200`, no-store, localized interstitial on the canonical origin that continues to the allowlisted return route by a same-origin navigation (a link and a `meta` refresh, no inline script), not by a 30x redirect. Reason: a redirect chain that began cross-site may be treated as cross-site, so the SameSite=Strict session cookie might not be sent on its final request. The interstitial is sent with `Referrer-Policy: no-referrer` (header and `meta`), loads no external resource and echoes no callback parameter, so the callback URL (which carries the code and `state`) is not sent as a `Referer` to the next request or anywhere else. NEEDS VALIDATION per supported browser (APP03-T24, T41) |
| AT-08 | *(r3)* **Failure.** Missing, unknown, expired, consumed or mismatched transaction evidence, an AT-14 parameter failure, any §4B failure, a token-endpoint error, or a provider error response yields one fixed, localized "sign-in could not be completed" response (no detail, no account-existence signal, no echo of any parameter, `Referrer-Policy: no-referrer`, no-store), clears the transaction cookie and consumes the record if one was found. A provider `error_description` is never displayed or logged |
| AT-09 | *(r3)* **Bounds and cleanup.** Transaction lifetime ≤ 300 seconds; expired records are purged and never revived; at most one live transaction per transaction cookie (a new start replaces and consumes the old one, AT-12); the principal plan's failed-attempt rate limit (≤ 5 per subject-independent admission key per 60 seconds) applies. Candidate capacity values, **PROPOSED, to be fixed in the U03 contract** ([[Post_PR30_U03_Application_Principal_Contract_r2]] §14): at most 64 live transactions globally, at most 4 per admission key, at most 10 starts per admission key per 60 seconds; when a cap is reached, the start is refused with `rate_limited` and no record is created. Records live in the service's session authority (§11; in-memory for the single-instance pilot) |
| AT-10 | **Replay and substitution.** A replayed callback (same `state` and code) fails AT-05 because the record is consumed; a code obtained for another browser fails because the attacker's `state` has no record bound to the victim's transaction cookie (login CSRF); a code issued for another client or issuer fails the issuer, audience and PKCE checks (callback substitution / mix-up) |
| AT-11 | *(new in r3)* **Start-time session disposition (fixation and old-session invalidation without relying on the callback).** The start POST is same-origin, so the SameSite=Strict session cookie, if the browser holds one, **is** sent with it. The service therefore decides the old session's fate **at start**, not at the callback (where the Strict cookie is normally absent): (a) a cookie whose verifier matches an **active** session: that session is ended at the authority (atomic end-and-increment, §11) **before** the transaction is created, and the start response carries a clearing `Set-Cookie` for the session cookie. Signing in always starts from no application session (LO-10); (b) a cookie that is well-formed but matches no active session (unknown, ended, expired): nothing to revoke; the cookie is cleared; the start proceeds; (c) a cookie that is malformed or over the 4096-byte budget: refused at admission (`invalid_request` or `request_too_large`) with no transaction; (d) the authority cannot be consulted, or the end-and-increment does not commit: the start **fails closed** (`temporarily_unavailable`), no transaction is created, and the cookie is left untouched so no session is silently orphaned. AT-06 is retained as defence in depth for a session cookie that reaches the callback anyway |
| AT-12 | *(new in r3)* **Concurrent, cross-browser and replayed transactions.** A transaction is bound to one browser by its cookie. A second start in the same browser (another tab) replaces and consumes the first record; the first tab's later callback fails with AT-08 (fail-closed, documented). Transactions in different browsers are independent; a callback carrying one browser's cookie and another browser's `state` fails. A callback that arrives after the record was replaced, consumed or expired fails. No transaction can be "upgraded" into another |
| AT-13 | *(new in r3)* **Explicit reauthentication and account switch.** The start form carries a closed `intent` value: `sign_in` (default) or `switch`. For `switch`, the authorization request adds `prompt=login`, so Keycloak requires fresh credentials even if its own single-sign-on session exists (an application logout does **not** end the Keycloak session; without `prompt=login`, a new sign-in could silently return the previous Keycloak user). The resulting subject must have its own approved binding; an unbound subject fails AT-08 with no account-existence signal. Provider-side logout (Keycloak RP-initiated logout) is a separate, unselected option (AT-G1); its exact behaviour is **NOT VERIFIED** |
| AT-14 | *(new in r3)* **Closed parameter sets and bounds.** Every authentication route accepts only the parameters below; a duplicate, unknown, empty-where-required or over-length parameter is refused before any work (sign-in page and start: `invalid_request`, no transaction; callback: AT-08, record consumed if found). The whole request target stays within the frozen 2048-byte budget. **Sign-in page (GET):** query key `return` only, optional, a closed route identity from {`home`, `explore`, `notes`, `about`, `settings`}. **Start (POST):** no query string; body `application/x-www-form-urlencoded`, ≤ 256 bytes, keys `return` (as above) and `intent` (AT-13) only; language from the path. **Callback (GET), success shape:** exactly `code` (1–1024 visible ASCII characters), `state` (exactly 43 base64url characters), `iss` (byte-equal to the pinned issuer) and `session_state` (1–256 visible ASCII characters; Keycloak 26.8.2 always adds it to the authorization response, `OIDCLoginProtocol.java` line 263; accepted, never used, never logged); **error shape:** `error` (an RFC 6749 error-code token, ≤ 64 characters), optional `error_description` (≤ 512) and `error_uri` (≤ 512) which are discarded unread, `state` and `iss` as above, and `session_state` if present. A response with both a `code` and an `error` is refused. Exact Keycloak behaviour for each shape is **NOT VERIFIED** at runtime |
| AT-15 | *(new in r3)* **Logging and leakage.** No component (TLS terminator, UI server, read service, error pages) logs, stores beyond its use, displays or forwards: the authorization code, `state`, `nonce`, the PKCE verifier, the transaction handle or its cookie, `session_state`, the ID, access or refresh token, the client secret, or the callback request target. Access logs on every hop either are disabled or record the path without its query for the start and callback paths (Uvicorn 0.55.0 changed its access log to the raw request target as sent, which makes this a configuration requirement, not an assumption). The callback and failure responses carry `Referrer-Policy: no-referrer` and no third-party resource; no analytics exist. Residual: the callback URL with its already-consumed code and `state` stays in the browser's local history (removing it would need script, which the CSP forbids); it is single-use and worthless after consumption (APP03-T40, T41) |
| AT-G1 | *(r3)* **Open contract gate (provider).** The Owner directed evaluation of **self-hosted Keycloak** ([[Post_PR30_Backend_Stack_ADR_r2]] §7). Keycloak supports `response_mode=query` and adds the RFC 9207 `iss` parameter by default, so no `form_post` re-specification is needed for that candidate. Still open: the exact Keycloak release and image digest, realm and client configuration (KC-D decisions in the stack ADR), the key-rotation policy, provider-side logout, and runtime verification of every NOT VERIFIED item in §4A and §4B. If the selected provider ever requires `response_mode=form_post`, AT-02 to AT-04 must be re-specified and re-reviewed before implementation |
| AT-G2 | **Open contract gate:** the alternative proof profile (local passkey / WebAuthn) would replace AT-01 to AT-10 with its own exact contract; it is not assessed here |

### 4B. Proof-validation profile (new in r3; SUS-IR-01 A)

The service accepts an authentication proof only through these rules. `now` is the service's clock at validation; **T = 30 seconds** is the frozen clock tolerance "for accepted initial provider proof only" (principal plan, session life); **A = 300 seconds** is the frozen "initial proof authentication age <= 5 minutes". T never extends A, the 300-second transaction lifetime, or any internal deadline.

| Rule | Requirement |
|---|---|
| PV-01 | **Authorization request (closed set).** `response_type=code`, `client_id`, `redirect_uri` (byte-equal to the single registered callback), `scope=openid` (no other scope; in particular no `offline_access`), `response_mode=query`, `state`, `nonce`, `code_challenge`, `code_challenge_method=S256`, `max_age=300`; `prompt=login` only for intent `switch` (AT-13); optional `ui_locales` limited to `en` or `th`. No `login_hint`, `id_token_hint`, `request`, `request_uri`, `claims` or other parameter |
| PV-02 | **`max_age` policy.** `max_age=300` equals A, so the provider is asked to re-authenticate when its own authentication is older than five minutes. The service never relies on that request being honoured; it re-checks `auth_time` (PV-05). A larger `max_age` is never sent |
| PV-03 | **Accepted token type.** The only authentication proof is the `id_token` member of the token-endpoint response obtained by this transaction's own code exchange. The response must be JSON, ≤ 65536 bytes, with `token_type` equal to `Bearer` (case-insensitive) and an `id_token`. The access token is never used as proof of authentication and is never decoded, stored or logged; it is retained only for the `at_hash` comparison of PV-14 and then discarded. A refresh token, if returned, is discarded unread (the client is configured not to issue one, stack ADR KC-D3). JOSE header: compact JWS only (an encrypted ID token is refused); `typ`, if present, equals `JWT` (case-insensitive), so an `at+jwt` access token or a `logout+jwt` token is refused; `kid` is required; `crit`, `jku`, `x5u`, `jwk`, `x5c` and `x5t` header values are never honoured (keys come only from the pinned key set). Payload `typ`, if present, must equal `ID` (Keycloak's ID-token type value, `TokenUtil.TOKEN_TYPE_ID` in 26.8.2 source; whether 26.8.2 always emits it is **NOT VERIFIED**: if it does, it becomes required) |
| PV-04 | **Signing-algorithm policy.** Exactly one allowed algorithm, candidate **RS256** (stack ADR KC-D4), configured explicitly on the client (`id.token.signed.response.alg`), never inherited from a realm default. The token's `alg` must equal it. `none`, every `HS*` algorithm (HMAC keyed with a public key or the client secret: algorithm confusion) and every other algorithm are refused. The key must be an RSA public key of ≥ 2048 bits from the pinned key set with `use` = `sig` (or absent) and `alg` = `RS256` (or absent). The algorithm allowlist is passed explicitly to the JOSE library (joserfc `jwt.decode(…, algorithms=[…])`), never left to its default |
| PV-05 | **`auth_time`.** Required (because `max_age` is always sent). Must be a JSON **integer** in 0 … 2^53−1: a boolean, string, float, null, array or object is refused (Python's `bool` is an `int` subclass and must be excluded explicitly). Refused if `auth_time > now + T` (future), if `now − auth_time > A` (stale; no tolerance added to A), or if `auth_time > iat` (authentication cannot follow issuance). Authlib 1.9.10's `IDToken.validate_auth_time` checks only presence (when `max_age` is passed to it) and numeric type (`authlib/oidc/core/claims.py` lines 62–67 at tag `v1.9.10`) and would accept `True`; the service must implement these checks itself |
| PV-06 | **`iat`.** Required JSON integer (same type rule); refused if `iat > now + T` or `now − iat > A` |
| PV-07 | **`exp`.** Required JSON integer (same type rule); refused unless `exp > iat` and `now < exp + T` |
| PV-08 | **`nbf`.** Optional; if present, a JSON integer (same type rule) and refused if `nbf > now + T`. A malformed `nbf` is refused, never ignored |
| PV-09 | **Issuer.** The authorization-response `iss` is **required** for the Keycloak profile (Keycloak adds it unless the client attribute `exclude.issuer.from.auth.response` is set; it must stay unset, `OIDCLoginProtocol.java` lines 267–268) and must be byte-equal to the pinned issuer before any token request (mix-up defence). The ID token's `iss` must be byte-equal to the same value: no case folding, trailing-slash tolerance or other normalization |
| PV-10 | **Audience.** `aud` must be exactly the pinned client identifier, either as a string or as a one-element array. Any additional audience is refused |
| PV-11 | **Authorized party.** `azp`, if present, must equal the pinned client identifier |
| PV-12 | **Nonce.** Required; constant-time equal to the transaction record's `nonce` |
| PV-13 | **Subject.** `sub` required, a string of 1–255 visible ASCII characters. The immutable identity is the pair (pinned issuer, `sub`); e-mail, name, username, roles, groups and every other claim are never identity, never authority and never used for linking |
| PV-14 | **`at_hash` / `c_hash`.** Not required. If `at_hash` is present, it must match the access-token string of the same response (computed without decoding the access token); a mismatch is refused |
| PV-15 | **Substitution.** An ID token is accepted only from the pinned token endpoint over TLS with certificate and host-name validation (§13); a token from another transaction fails PV-12; one for another client fails PV-10/PV-11; an access token, logout token or other JWT presented as an ID token fails PV-03 or PV-10 |
| PV-16 | **Keys and rotation.** The key set is fetched only from the pinned key-set endpoint (discovery and JWKS documents ≤ 65536 bytes each). An unknown `kid` triggers at most one key-set refresh per 60 seconds; if the `kid` is still unknown, the proof is refused. This supports Keycloak's key rotation (a new active key is published while the previous key remains available for verification) without trusting any key named by the token |
| PV-17 | **Client authentication.** The service is a **confidential** client. Candidate: `client_secret_basic` with a ≥ 32-byte random secret held only by the service as a runtime-mounted file (alternative `private_key_jwt`; stack ADR KC-D3). A public client relying on PKCE alone is not used |
| PV-18 | **Library boundary.** Authlib 1.9.10 and joserfc 1.8.0 are used, if accepted, for protocol primitives and JWS verification with the explicit allowlist above; every rule PV-03 to PV-16 is enforced by the service's own code and tests whether or not a library also checks it. No library default decides acceptance |

## 5. Authentication and authorization flow (read)

1. Browser requests a private route. UI-server Proxy: method allowlist (GET/HEAD for pages and for the sign-in page; **exactly POST** for the sign-in start; **exactly GET** for the callback; POST only for logout; everything else `405`, §4A AT-04), decoding check, size caps, optimistic cookie presence. No data lookup in the Proxy. *(r2: corrected for §4A. r3: reconciled with AT-04: the authentication routes no longer accept HEAD.)*
2. The route's server component calls the server-only service client (`server-only` module, the evolution of today's `web/src/server/catalogue.ts`) with the cookie value and a strict request DTO.
3. The service applies POST30-READ-1 admission (bytes, depth, schema, rate, concurrency), verifies the session, binds the subject to the genuine LOGIN, opens a read-only transaction, authorizes before any lookup, projects, runs the final gate and returns one bounded envelope or a safe error (principal plan steps 1–8).
4. The UI server maps the envelope to view props on the server, renders, and sends the response with no-store headers. It never retries a private read under another identity and never falls back to fixture data.

## 6. No direct database access from the frontend

Covered by §2–§3 and tested by APP03-T03 (dependency and import allowlist: no PostgreSQL client package, no SQL text, no `database/` import in `web/`), APP03-T04 (container environment has no database variables or credentials) and APP03-T05 (network policy: the UI container cannot open a TCP connection to the database service).

## 7. No private data in browser JavaScript

| Rule | Requirement |
|---|---|
| BJ-01 | Service DTOs, the service client and every module that touches them are `server-only` (build error if imported by a client component; Next.js data-security guide) |
| BJ-02 | Client components receive only the minimal display props they render. The mock pattern where client components filter a catalogue passed in from the server (`explore-catalogue`, `search-dialog`, `notes-index`, and the header search loaded through `root-shell`) is acceptable for synthetic fixtures only. In live mode, search and paging are **server-side**: an explicit query submission produces a server-rendered page of at most 20 authorized items; no dataset, index, cursor store or provenance list is shipped to the client *(r2: `root-shell` header search added, SUS-IR-06)* |
| BJ-03 | No `NEXT_PUBLIC_*` variable carries a URL, key or identifier of the service, the provider or the database |
| BJ-04 | The existing `scan:output` check is extended to the live build: no service URL, credential, cookie name of a secret, SQL, UUID of a live record or provenance reference in any static chunk |
| BJ-05 | React taint APIs (`experimental_taintObjectReference`, `experimental_taintUniqueValue`) may be added as defence in depth, but they are experimental and are not relied upon for any acceptance criterion |
| BJ-06 | The opaque cursor (`next_cursor`) never reaches the client in readable form; if paging uses a link, the link carries an opaque, response-scoped handle that the service validates, and the handle is bound to the session (READ-BUDGET-1 cursor rules) |
| BJ-07 | *(new in r2, SUS-IR-06)* **Live-build exclusion list.** A live build contains none of these mock modules or anything that imports them: `fixtures/data.ts`, `fixtures/th.ts`, `fixtures/types.ts` (where used for fixture records), `fixtures/validate.ts`, `fixtures/validate-overlay.ts`, `fixtures/view-model.ts`, `catalogue/search.ts` (fixture search), `server/catalogue.ts` (fixture loader), and the fixture slug set in `proxy.ts`. Live equivalents are new server-only modules bound to the read service only. Whether a module is excluded is checked on the build output, not by intent (APP03-T09) |

## 8. Private response caching and prefetch

| Rule | Requirement |
|---|---|
| PC-01 | Every private route is request-time dynamic. It must read the cookie (or call the framework's request-time API) before data access, and every service call uses `cache: 'no-store'`. Reason: in the current Next.js documentation, fetch defaults to "auto no cache", but a route that Next.js prerenders statically fetches once at build time; a private route must never be prerendered |
| PC-02 | No `generateStaticParams`, ISR, `revalidate`, `use cache`, data cache, or full-route cache for any private route; no prerendering of live records at build time |
| PC-03 | `Cache-Control: private, no-store, max-age=0` on every private response, error and 404 (already set by the mock proxy for all non-asset paths) |
| PC-04 | `<Link prefetch={false}>` for every link to a private route (the existing pattern). Documentation states that with `false` prefetching "will never happen both on entering the viewport and on hover" |
| PC-05 | No service worker (CSP `worker-src 'none'` stays), no `localStorage` or IndexedDB of private data or query history, no offline mode |
| PC-06 | Back/forward cache behaviour with `no-store` varies by browser and version: NEEDS VALIDATION (APP03-T13); logout must not depend on it (§11) |
| PC-07 | *(r2, SUS-IR-02)* No client-side reuse of a private render: the client router cache must not retain private route payloads for reuse (the dynamic-route stale time must be zero in the pinned Next.js version: NEEDS VALIDATION, APP03-T13), and no render buffer, response object or service envelope is kept by the UI server after its own request completes |

## 9. Errors and localized unavailable states

| Service outcome | UI response | Status (proposed) | View |
|---|---|---|---|
| `ok` | Rendered page | 200 | Normal view; unknown and incomplete field states shown honestly (POST30-READ-1 field states) |
| `unavailable` (malformed, nonexistent, hidden, denied, revoked or expired reference: uniform) | Localized not-found | **404** | Equivalent, under the response-equivalence oracle of §10A, to the document an unknown route receives in that language; no reference echo, no cause *(r2: "same document" replaced by the §10A oracle, SUS-IR-04)* |
| `authentication_required` | Redirect to the localized sign-in route, or a localized sign-in-required view | 303 (navigation) / 401 (document) — exact choice in the future task | No hint about the target |
| `invalid_request` (non-target structural) | Localized error view | 400 | Fixed text |
| `request_too_large`, `unsupported_media_type`, `unsupported_version` | Localized error view | 413 / 415 / 406 | Fixed text |
| `rate_limited` | Localized error view | 429 | Fixed text |
| `temporarily_unavailable`, timeout, service unreachable | Localized "temporarily unavailable" view | 503 | Fixed text; never a partial or stale page, never fixture data |

Localization covers the fixed UI chrome and messages only. Live record values (names, brands, notes) have no reviewed Thai translation: on Thai routes they are shown as recorded, with their own language tag (the existing `ScriptText` component), and are never machine-translated. The 192 approved mock translations apply to the mock fixtures only.

## 10. Live-record route resolution and the 404 contract

**Current mock (accepted for the mock only).** `web/src/proxy.ts` rewrites an unknown detail slug to an unmatched path by checking the fixture slug set, so the framework answers with `app/global-not-found.tsx`; `notFound()` inside a page would produce the framework error document because the app has two root layouts. `experimental.globalNotFound` is Owner-authorized for Next.js 16.4.6 and the local mock only. Current documentation still marks `global-not-found.js` experimental. **Neither the fixture slug set nor the experimental flag is approved for live data.** Nothing in this section changes the mock.

**Normative behaviour (proposed, LR-01 to LR-08):**

| Rule | Requirement |
|---|---|
| LR-01 | Live detail addresses keep the existing route shape and languages: `/perfume/<ref>` and `/th/perfume/<ref>`, where `<ref>` is the canonical lower-case UUID (`profile_id`, 36 ASCII characters). Human-readable slugs would need a reviewed data field that POST30-READ-1 does not have; they are out of scope |
| LR-02 | The Proxy holds no list of valid live records and performs no data lookup, no privileged pre-resolution and no duplicate read. It keeps only the method, decoding, trailing-slash, size and locale-mapping checks (§10B) |
| LR-03 | Validity is decided by the read service at render time. Any `unavailable` outcome yields HTTP **404**, server-rendered, with the document language of the path, equivalent under §10A for every cause, `no-store`, and no echo of the reference |
| LR-04 | **No streaming before the outcome is known.** The detail route must complete the service read before it starts the response: no `loading.js` and no Suspense boundary above the read. Reason: the documentation states that once streaming has started, a not-found response keeps status 200 |
| LR-05 | *(r2, SUS-IR-04)* **No UI short-circuit in the first slice.** Every reference that reaches a detail route is sent to the service, which answers `unavailable` for a malformed one exactly as for a nonexistent one. Revision 1's optional malformed-reference short-circuit is withdrawn, so a single code path produces every unavailable response |
| LR-06 | The 404 for an unknown live record and the 404 for an unknown route are equivalent under §10A (status, headers, document structure, language, length, disclosure) *(r2: "indistinguishable" made testable, SUS-IR-04)* |
| LR-07 | Live mode and mock mode are mutually exclusive per build, through one explicit server-only setting. Synthetic fixtures (and their slugs) never appear in a live build, and live records never appear in a mock build (BJ-07, §12, APP03-T09) |
| LR-08 | *(r2, SUS-IR-03)* **Owner direction: evaluate LR-08-B** (§10B). The live 404 remains **BLOCKED** until the LR-08-B spike (§10B) passes and its result is accepted. If stable APIs cannot meet LR-03, LR-04 and LR-06, the blocker is reported to the Owner; there is **no silent fallback** to `experimental.globalNotFound` (LR-08-A) or to Proxy pre-resolution (LR-08-C) |

**Mechanism options for LR-08 (r1 table, retained for traceability; Owner direction recorded):**

| Option | Description | Benefit | Risk / cost |
|---|---|---|---|
| LR-08-A | Keep `experimental.globalNotFound` and call `notFound()` before streaming; re-authorize the flag explicitly for live data on an exact pinned Next.js version after a fresh reassessment | Smallest change to V1.1 | Relies on an experimental API; must be reassessed on every Next.js upgrade; behaviour with two root layouts must be re-proven with live data. **Not selected; available only through a new explicit Owner decision** |
| LR-08-B | Restructure the two root layouts into one root layout that derives `lang` from the path, so a segment `not-found.tsx` renders a localized 404 with stable APIs | Removes the experimental dependency | A structural frontend change (layout files, route groups), its own reviewed task; visual design preserved but needs regression evidence. **Owner direction: evaluate** |
| LR-08-C | A Proxy pre-resolution call to the service, rewriting to the unmatched path on `unavailable` | Reuses today's rewrite path | Double read per request, a data check in the Proxy (contrary to documentation guidance), and a time-of-check gap that still needs LR-08-A or -B for the page itself. **Rejected** |

### 10A. Response-equivalence oracle (new in r2; SUS-IR-04)

Literal byte equality of two responses is impossible once each response carries a fresh CSP nonce. "Equivalent" in §9, LR-03, LR-06 and APP03-T10 means the following oracle passes for every pair drawn from the compared classes.

| Element | Rule |
|---|---|
| Status | Identical |
| Header **names** | Identical set, after removing only the allowlisted dynamic headers below |
| Header **values** | Identical, except the allowlist. `Cache-Control`, `Content-Type`, `X-Robots-Tag`, `Referrer-Policy`, `X-Content-Type-Options`, `Permissions-Policy`, `Cross-Origin-Opener-Policy` and any `Vary` are compared literally |
| `Content-Security-Policy` | Compared **semantically**: the same directives with the same sources in the same order after the single `'nonce-…'` source is replaced by a placeholder. The nonce must be fresh per response (≥ 128 bits from a CSPRNG, fixed length), and must equal every `nonce=` attribute in the same response |
| Allowlisted dynamic values | Exactly: the CSP nonce (header and attributes, as above) and the `Date` header. Nothing else is normalized. A per-request correlation value must not appear in a 404 document or header |
| Must be absent on private responses and 404s | `ETag`, `Last-Modified`, `Server-Timing`, `Set-Cookie` that differs by class, any header that names an object, cause, policy or timing |
| Body | Identical after replacing nonce attribute values with the placeholder; includes the `<html lang>` value, title, visible text, landmark structure and framework payload |
| Length | `Content-Length` (or total body bytes) identical across classes; the fixed nonce length keeps it so. Private HTML responses and 404s are sent **uncompressed** in the first slice so that compression cannot reveal content differences (consistent with READ-BUDGET-1's "initially no response compression"); any later compression needs its own review |
| Timing | Measured and compared statistically under controlled load; differences are reported. No constant-time claim is made (as the frozen ADR already requires) |
| Not normalizable | Any value that could disclose existence, authorization, revocation or expiry state: if such a field differs, the oracle **fails** |

**Relationship to the frozen annex.** The frozen ADR requires "identical unavailable … fixed body and privacy headers" for the service's error. That frozen error body itself contains a per-request `request_ref`, so "identical" there already means identical apart from a defined per-request value. The oracle applies the same reading to the UI document; it **clarifies implementation and does not amend** the annex. If the Owner or a reviewer reads the annex as requiring literal byte identity, that would be a conflict requiring a new reviewed annex version; it is listed for Owner confirmation in §16.

### 10B. LR-08-B single-root-layout evaluation (new in r2; SUS-IR-03) — design only, NOT DEMONSTRATED

**Candidate structure (for evaluation only; no file is created or changed):**

| Element | Candidate |
|---|---|
| Root layout | One root layout in a dynamic language segment (`app/[lang]/layout.tsx`) that renders `<html lang>` from the validated segment value; only `en` and `th` are valid (static parameters, unknown values not accepted) |
| URLs | Unchanged: English stays **without** an `/en` prefix (`/`, `/explore`, `/perfume/<ref>`, `/notes`, `/about`); Thai stays under `/th`. The Proxy maps paths deterministically to the internal segment (an English path to the `en` segment, a `/th` path to the `th` segment) by an internal rewrite, without data access |
| Unknown records | The detail page calls the stable `notFound()` after the service returns `unavailable` and before any streaming (LR-04); the language segment's `not-found.tsx` renders inside the single root layout with the right `lang` |
| Unknown routes | A catch-all under the language segment calls `notFound()`, so unknown routes reach the same localized not-found as unknown records (LR-06) |
| An external `/en/...` path | Mapped like any English path, so it becomes an unknown route under `en` and receives the English 404 (no new public `/en` tree) |
| Preserved | All components, tokens, layout, sticky header, language control after Profile, language-switch link mapping (`/x` ↔ `/th/x`), skip link, focus order, the 192 mock translations and T1–T8 |
| Experimental flag | Not used by a live build under LR-08-B. It stays authorized for the mock only, and a live build fails its check if the flag is enabled (APP03-T18) |

**Why this is only a candidate.** The current Next.js documentation describes `global-not-found.js` as useful when the root layout sits in a top-level dynamic segment, which is this candidate's shape. Whether the stable segment `not-found.tsx` plus a catch-all produces a first-response 404 with the correct server-rendered `lang` for both unknown routes and unknown records, on the pinned Next.js version, is **not demonstrated** and must be shown by the spike below.

**Spike acceptance criteria (future, separately authorized; SPECIFIED / NOT RUN):**

| ID | Criterion |
|---|---|
| SP-01 | On the pinned Next.js version, with JavaScript disabled, an unknown English route, an unknown Thai route and an unknown record in each language each return status 404 **in the first response line**, with `<html lang>` `en` or `th`, server-rendered visible content and the no-store headers |
| SP-02 | No `experimental.*` option is enabled in the spike build |
| SP-03 | The four responses of SP-01 are pairwise equivalent per language under §10A |
| SP-04 | Existing English URLs have no `/en` prefix in links, redirects or canonical metadata; the Thai tree is unchanged |
| SP-05 | Visual regression against the accepted V1.1 baseline (`53d0126`) in Chrome and Edge at the existing breakpoints: no unintended change |
| SP-06 | Existing unit and end-to-end suites pass (or every difference is explained by the route-structure change and reviewed); accessibility checks unchanged |
| SP-07 | Language switching and the language control behave as in V1.1 |
| SP-08 | No Suspense boundary or `loading.js` above any detail read; a delayed service response still yields a 404 status, never a streamed 200 |

**Blocker rule.** If SP-01 to SP-04 cannot all pass with stable APIs, the spike reports **LR-08-B BLOCKED** to the Owner, with evidence. The live 404, and therefore live detail pages, stay blocked until the Owner decides; LR-08-A is not used without a new explicit Owner decision.

## 11. Logout, session invalidation and stale responses

*(Rewritten in r2; corrected in r3; SUS-IR-02.)* The UI server has no session state, so it cannot identify or abort the requests of a session. Revocation is therefore enforced at the one place that holds the session: the read service.

**Authority.** The read service is the single session authority (U03 contract). For each session it holds the verifier, state (active, ended, revoked, expired) and a **generation** counter. Ending or revoking a session is one atomic update at the authority: state changes and the generation increments. In the single-instance pilot this authority lives in the service process; more than one service instance needs a shared authority, which is **BLOCKED** pending its own separately accepted contract (READ-BUDGET-1 already requires that for scaling). No distributed store, cache or other dependency is introduced here.

**What r3 corrects.** Revision 2's LO-03/LO-04 let a response that had passed its final gate **before** a revocation be rendered and delivered **after** it, even when the revocation happened before the response was enqueued. That reads the frozen 100 ms bound as a grace period, which it is not: READ-BUDGET-1 says "If rights deadline is reached or relevant generation changes before enqueue, discard", and the principal plan requires the service to "Publish UI only if session/view/request generation is still current". Revision 3 replaces that residual with a commit point and an explicit downstream check.

**Five cases, distinguished.**

| Case | When the revocation commits | Required outcome |
|---|---|---|
| C1 | Before the final authorization check of a request | The final check fails: the prepared projection is discarded, the request gets `authentication_required`, its database work is cancelled (LO-03). Guaranteed |
| C2 | After the final check, **before** the response is enqueued | **Discarded**, exactly as C1. The 100 ms final-gate bound is the maximum age of the rights/selection re-evaluation, **not** a grace period during which an obsolete generation may publish. Guaranteed by the publication-commit invariant below |
| C3 | After the authorized response is enqueued (publication commit, below) to the UI server | The service no longer controls those bytes. The UI server must not render or send them unless the UI publication check (UP-01) succeeds **after** the revocation would be visible to it; a failed check turns them into `authentication_required` |
| C4 | While the UI server is rendering, after its UI publication check succeeded | The residual: the page finishes rendering and is sent. The window is bounded by the UI server's synchronous render-and-flush time after its last check (no network or service I/O inside it) and is measured (APP03-T38); it is not claimed to be zero |
| C5 | After bytes reached the browser | **Cannot be recalled.** Already displayed or captured content (including screenshots and other tabs, LO-06) stays where it is; no claim otherwise is made |

**Publication-commit invariant (candidate; PROPOSED, NOT DEMONSTRATED).** For each request the service holds a **lease** at the session authority: `(session, generation g_req captured at admission, binding version, credential generation, state)`, with state `ADMITTED → GATED → PUBLISHED` or `→ REVOKED`. The **publication commit** is one atomic step, executed under the session's mutual-exclusion lock at the authority (an in-process lock in the single-instance pilot):

1. compare, in O(1) and without I/O: session state = active; the session's current generation = `g_req`; binding version and credential generation unchanged; every epoch token that the U06 final gate supplies (selection and rights epochs) equal to the authority's current values;
2. if all are equal, set the lease to `PUBLISHED` and **then** release the lock; otherwise set it to `REVOKED`, release, and discard the buffer;
3. after `PUBLISHED`, the service hands the already-serialized, size-checked buffer to the transport as one non-streaming response with no further `await` other than the send itself.

Session end, revocation, binding change and credential-generation change take the **same** lock, increment the generation, set every non-`PUBLISHED` lease of the session to `REVOKED`, signal cancellation, and only then release. Therefore every revocation is ordered either before a commit (C1/C2: discard) or after it (C3: the UI check applies). The expensive U06 rights and selection re-evaluation runs **outside** the lock, at most 100 ms before step 1 (the frozen bound); its result enters step 1 only as epoch tokens, so the critical section stays O(1) and a revocation never waits for a database call. The single-instance requirement is load-bearing: the service runs exactly one process (one ASGI worker); start-up refuses a multi-worker or multi-process configuration (U03 contract).

**UI publication check (candidate; PROPOSED, BLOCKED for the live private UI until demonstrated).**

| Rule | Requirement |
|---|---|
| UP-01 | Each `ok` envelope carries an opaque, response-scoped **publication handle** (32 random bytes, base64url; bound at the authority to the lease, session and generation; single use; expires with the request deadline). Before a private page returns its element tree (after **all** of its data I/O, as the page's last awaited operation), the UI server calls the service's `confirm-publication` operation with the session secret and the handle. The service answers `ok` only if the lease is `PUBLISHED`, the session is active and its generation still equals `g_req`, and marks the handle used, under the same lock as the commit |
| UP-02 | On any other answer, timeout or error, the UI server discards the envelope and renders `authentication_required` (or the 503 view for a service fault). It never renders a page from an envelope whose confirmation failed, and never retries the confirmation under another identity |
| UP-03 | The confirmation adds one internal call per private page. It is the UI-side counterpart of the frozen "Publish UI only if session/view/request generation is still current" |
| UP-G1 | **BLOCKED until demonstrated:** that, on the pinned Next.js version, the confirmation can be placed after all data I/O and immediately before the response begins, with no streaming before it (LR-04) and no framework-level retry that could render an unconfirmed envelope. This needs a separately authorized spike alongside LR-08-B (§10B). Until it passes, the live private UI is blocked; the guarantee is **not** weakened to revision 2's residual |

| Rule | Requirement |
|---|---|
| LO-01 | Logout is a same-origin POST to the UI server (§3 item 5(a)), which calls the service's session-end operation with the session secret. The service performs the atomic end-and-increment **before** it acknowledges |
| LO-02 | **Ordering:** (1) service commits the end of the session and its generation increment; (2) service signals cancellation to its own in-flight work for that session (it tracks these because it enforces 2 in-flight reads per session); (3) service acknowledges with a cookie-clearing `Set-Cookie`; (4) the UI server passes it through and answers 303 to a public page; (5) the browser performs a full document load, which discards the client router cache and in-memory payloads of private pages |
| LO-03 | *(r3)* **What is refused, cancelled and discarded.** Every lease of the session that is not `PUBLISHED` when (1) commits is `REVOKED`: its publication commit fails (C1, C2) whatever the UI instance or browser tab it came from, and the request gets `authentication_required`. This is guaranteed by the invariant, not by timing. Its database work is cancelled: cancellation request (`cancel_safe`, ≤ 1000 ms), then connection close; on any uncertainty (no acknowledgement, unknown transaction state, cancellation failure) the physical connection is **discarded**, never reused. Cancellation is not guaranteed to stop a query, but its result can never be committed. The UI server propagates a browser disconnect to its pending service call; that abort is best effort. Request cleanup (lease removal, buffer release) happens on every path, including failure of cancellation |
| LO-04 | *(r3)* **Exact residual.** Only C4 and C5 remain. A response committed (C3) before the revocation is refused at UP-01 if the revocation reaches the authority before the UI's confirmation; it is rendered only if the confirmation succeeded first, and then only within the measured C4 window. Bytes already sent to the browser, and anything displayed or captured, **cannot be recalled**. This matches the frozen statements that the bounds concern "controlled publication, not network receipt" and that changes "after approved enqueue cannot retract bytes already sent". **Owner acceptance of the C4/C5 residual is required** (§16); if the Owner or a reviewer reads the frozen text as forbidding even the C4 window, that is a material amendment requiring a separately reviewed annex version, not a reinterpretation here |
| LO-05 | **No late reuse.** The UI server keeps no render buffer, service envelope or response after its own request completes (PC-07); private routes are request-time and no-store (PC-01 to PC-05); so a response produced before revocation cannot be served again to any later request |
| LO-06 | **Multiple tabs and UI instances.** Other tabs keep whatever they already display until they navigate; their next private request fails with `authentication_required`. Other UI instances need no coordination, because they hold no session state; every request they forward meets the same service authority. Active cross-tab notification is not part of this contract |
| LO-07 | **Service unreachable during logout.** The UI server still clears the session cookie, and shows a localized "signed out on this device; server confirmation failed" state. Server-side revocation is then **not confirmed**: the session stays valid at the authority until its idle (15 min) or absolute (8 h) expiry unless revoked later. This residual is disclosed, not hidden |
| LO-08 | Repeated or unknown-session logout returns the same safe ended result |
| LO-09 | Session expiry or revocation mid-browse yields `authentication_required` on the next private request; no stale page is re-rendered from any cache (PC-01 to PC-07) |
| LO-10 | User switch in the same browser is a logout followed by a new sign-in (§4A); no private state carries over |
| LO-11 | *(new in r3)* **Ownership of the mechanism.** U03 implements and tests the session-authority primitives: lease admission, the generation/binding/credential-generation compare, the lock shared by commit and revocation, `REVOKED` marking, cancellation signalling and lease cleanup, and the publication-handle confirmation, all against synthetic rechecks ([[Post_PR30_U03_Application_Principal_Contract_r2]] §5B). U06 supplies the rights and selection re-evaluation and its epoch tokens; U07 places UP-01 in the pages. U03 does not implement U06, selection rights or catalogue publication |
| LO-12 | *(new in r3)* **Generation changes during construction.** Any change that increments the session's generation while a response is being built (logout, revocation, binding change, credential-generation change, privilege change) makes that response's commit fail, even if the change is unrelated to the data in it |
| LO-G1 | *(r3)* **Open contract gate:** the C4 window's measurement method and acceptable value (U07), the exact cancellation mechanism inside the U05 repository, and UP-G1. Until UP-G1 is demonstrated and accepted, the live private UI is **BLOCKED**; the service-side invariant is a PROPOSED design, not a proven implementation |

## 12. Route preservation (EN and TH) and mock/live isolation

| Existing V1.1 route | Live first-slice role (proposed) | Notes |
|---|---|---|
| `/`, `/th` | Public editorial home; no private data. In live mode the mock "featured" fixture content is **not** shown (BJ-07); the home shows only static editorial copy that does not name or depict fictional records | Unchanged design |
| `/explore`, `/th/explore` | Maps to ADR `R-CATALOGUE`: authorized catalogue page, explicit search submission, server-side paging (BJ-02) | Honest empty state: the first live catalogue may have zero items |
| `/perfume/[slug]`, `/th/perfume/[slug]` | Maps to ADR `R-DETAIL` with `<ref>` = canonical UUID (LR-01) | Image placeholders only; matching disabled; provenance per POST30-READ-1 |
| `/notes`, `/th/notes` | *(r2, SUS-IR-06; Owner direction)* **Kept, with its existing visual design.** In live mode it renders either approved static editorial content or the localized unavailable state; it never uses the mock dataset. Live notes indexing is **deferred** until an authorized Note Projection contract exists | See the isolation table below |
| `/about`, `/th/about` | Public static | Unchanged design; any fixture-derived count or example is excluded in live mode |
| (new) `/sign-in`, `/th/sign-in` | ADR `R-SIGNIN`; start of the §4A transaction | New screen within the V1.1 design system; needs its own UI approval |
| Profile dialog / (new) settings | ADR `R-SETTINGS`, logout and privacy controls only | Extends the existing Profile utility; needs its own UI approval |

**Mock/live isolation review (new in r2; SUS-IR-06).** Every public-facing surface that the merged V1.1 source feeds from the mock dataset, with its live-mode rule:

| Surface (merged source) | Mock-mode source | Live-mode rule |
|---|---|---|
| Header search (`root-shell` → `search-dialog`, `query-input`) | Fixture catalogue and fixture search | Submits an explicit query to the server-side catalogue route; no client-side dataset |
| Home (`views/home`) | Fixture catalogue and search | Static editorial copy only, or no featured block; never fictional records presented as real |
| Explore (`views/explore`, `explore-catalogue`) | Fixture catalogue, client-side filtering | Service page of ≤ 20 authorized items; honest empty state |
| Detail (`views/detail`, `perfume-entry`, `overlay`) | Fixture records, fixture accords | Service profile only; unknown/incomplete/unavailable states; placeholders |
| Notes (`views/notes`, `notes-index`) | Fixture notes and relationships | Approved static editorial content with no fixture relationships, or the localized unavailable state |
| About (`views/about`) | Imports the fixture loader | Static copy only; no fixture-derived numbers or examples |
| Proxy fixture slug set | Fixture slugs | Removed in live mode (LR-02) |

**Content allowed in both modes:** UI chrome, navigation, the language control, static editorial copy that names no fictional perfume, brand, note relationship or count, the image-placeholder treatment, and the error and unavailable views. **Content allowed only in mock mode:** anything generated from or validated against `fixtures/*`, including the mock labels that say the data is synthetic. Any new editorial copy is new content and needs its own EN/TH approval; this contract creates none.

The sticky header, centred navigation, language control after Profile, Search and Profile utilities and all tokens stay as merged. T1–T8 and the 192 approved mock translations are not reopened; new UI strings for sign-in, logout, error and unavailable views need their own EN/TH approval.

## 13. Transport, TLS, egress and service isolation (concept only; not deployment authority)

*(Expanded in r2; SUS-IR-05.)* The current HTTP loopback mock on `127.0.0.1:3000` is unchanged and is not the live transport.

**Browser-facing HTTPS.** The live slice requires HTTPS on one canonical origin, because the `__Host-` cookies must be Secure. Behaviour of Secure cookies on plain `http://localhost` varies by browser and is **not relied upon**. The pinned Next.js production server does not terminate TLS by itself, so TLS termination is a separate component in front of the UI server.

| Element | Concept | State |
|---|---|---|
| TLS termination | A TLS-terminating reverse proxy in front of the UI server **and** in front of Keycloak (a separate container serving two host names), or a custom Node HTTPS server wrapping Next.js plus Keycloak's own TLS listener | **UNSELECTED** (Owner decision; a new component or code surface either way) |
| Local certificate trust | A locally trusted development certificate authority on the Owner's machine and browsers, with certificates for the canonical application host name and the identity host name; the read service trusts **only** this CA for the issuer (a pinned CA file, not the system store) | **UNSELECTED**; no certificate or CA is generated here |
| Canonical application origin | One configured value (scheme, host, port); every `Origin` check, redirect URI and absolute link uses it | Value UNSELECTED |
| *(r3)* Identity origin | A **separate** HTTPS origin (its own host name) for the Keycloak login pages, so Keycloak's cookies and the application's `__Host-` cookies never share an origin. A path prefix under the application origin is **not** used: the frozen one-origin rule concerns the application, Keycloak's issuer and discovery behaviour behind a path prefix are **NOT VERIFIED**, and a prefix would put the provider's pages and cookies inside the application origin | Required; host name UNSELECTED |
| *(r3)* Canonical issuer | One stable issuer URL, `https://<identity host>/realms/<pilot realm>`, set through Keycloak's full-URL `hostname` option with strict hostname handling, so the issuer never depends on request headers. The browser and the read service use the **same** issuer URL: the browser resolves the identity host to the loopback terminator; inside Docker the read service resolves the same host name, through a network alias, to the terminator's internal listener. Keycloak's dynamic back-channel URLs are not used | Required; exact values UNSELECTED; behaviour **NOT VERIFIED** until a disposable test |
| `Host` header | Checked against the canonical host of each origin; mismatch is refused before any work | Required |
| Forwarded headers | `X-Forwarded-*` / `Forwarded` are trusted **only** from the terminator's fixed internal address, which overwrites (never appends to) them; from any other peer they are stripped and ignored. Keycloak is configured to accept forwarded headers only from the terminator's address (`proxy-trusted-addresses`, which its documentation calls weak protection, so network isolation is the primary control). No security decision derives an origin from request headers | Required |
| *(r3)* Identity-origin paths | The terminator forwards only Keycloak's documented public paths for the pilot realm: `/realms/<pilot realm>/`, `/resources/` and `/.well-known/`. `/admin/` and `/realms/master/` are never routed from the identity origin (Keycloak's reverse-proxy guide lists them as "only internally"); administration uses a separate loopback-only path (stack ADR KC-D6) | Required |
| Internal hop (terminator → UI server) | Internal network only | Required |
| *(r3)* Internal hop (terminator → Keycloak) | Carries passwords, codes and tokens, so a private bridge network is **not** treated as transport encryption: candidate is re-encryption to Keycloak's own TLS listener with a certificate from the local CA, verified by the terminator (alternative: plaintext on an isolated single-host network as an explicit Owner-accepted residual) | **UNSELECTED** (stack ADR KC-D5) |
| Internal hop (UI server → read service) | *(r3)* Internal network only. Owner direction ST-D4 (S2S-A, a runtime-mounted random bearer credential) authenticates the caller but does not encrypt the hop. Because this hop carries the users' session secrets and private responses, the protected-channel requirement is met only by TLS on that hop (server-authenticated with the local CA, the bearer credential inside it) or by an explicit Owner acceptance of plaintext on an isolated single-host network | **UNSELECTED** (stack ADR ST-D4a) |

**Networks and ingress.**

| Network | Members | Ingress |
|---|---|---|
| `edge` | TLS terminator (published on loopback only) | Browser → terminator only |
| `ui_internal` (internal-only) | Terminator, UI server | Terminator → UI server only |
| `app_internal` (internal-only) | UI server, read service | UI server → read service only |
| `db_internal` (internal-only) | Read service, PostgreSQL (DoomParfum) | Read service → database only; the UI server and Keycloak are never attached |
| *(r3)* `idp_internal` (internal-only) | Read service, terminator (internal listener for the identity host) | Read service → terminator, identity host only (discovery, key set, token endpoint) |
| *(r3)* `kc_internal` (internal-only) | Terminator, Keycloak | Terminator → Keycloak public listener only; Keycloak's management port (health) is reachable only from the health checker, never from the terminator's public routes |
| *(r3)* `kc_db_internal` (internal-only) | Keycloak, Keycloak's own PostgreSQL | Keycloak → its database only; no DoomParfum component is attached |

*(r3)* The revision 2 `idp_egress` network is withdrawn for the self-hosted direction: no component needs the Internet.

**Egress.** Docker network isolation controls which containers can reach each other; it is **not** an egress policy. A container attached to an ordinary bridge network can reach any external address. Therefore:

| Component | Egress rule |
|---|---|
| UI server | None. Attached only to internal-only networks |
| PostgreSQL (both instances) | None |
| *(r3)* Keycloak | None (no SMTP, no external identity provider, no update check is configured). Attached only to internal-only networks |
| Read service | *(r3)* None outside its internal networks. Its only identity-provider traffic goes to the canonical issuer URL through `idp_internal`. Because every network it joins is internal-only, the Docker-level isolation and the application-level endpoint pinning together cover the self-hosted case; a host firewall or egress proxy is needed only if an external provider is ever selected |
| Required outbound properties | *(r3)* Resolution of the identity host only through the configured network alias; TLS with certificate and host-name validation against the **pinned local CA file**; no redirects followed; connect timeout ≤ 2 s and total ≤ 5 s; response-size caps (65536 bytes) for discovery, key-set and token responses; proxy environment variables ignored; issuer and endpoints pinned in configuration and cross-checked against the discovery document, never discovered from untrusted input. The HTTP client that implements this is an open stack decision (stack ADR ST-D8) |

**Hardening** (unchanged from r1): read-only root filesystems, dropped capabilities, `no-new-privileges`, bounded memory and PIDs, non-root users; health endpoints return no private data; the existing local PostgreSQL foundation is preserved, with no role, grant or schema change implied.

No Compose file, image, network, certificate, firewall rule or container is created or changed by this proposal. The running preview at `127.0.0.1:3000` is untouched.

## 14. Runtime secret handling (no secret generated or acquired)

| Secret (future) | Held by | Rule |
|---|---|---|
| Service-to-service credential (UI → service) | UI server and read service | Runtime-injected (mounted secret file or equivalent), never a build argument, image layer, `NEXT_PUBLIC_*` variable, log line or repository file |
| Identity-provider client credential (if a confidential client is selected) | Read service only | Same; never in the UI server |
| Per-subject database credentials | Read service only | Exact custody and rotation per the U03 contract |
| Session verifier material and authentication-transaction records | Read service only | Server-only; the UI server never sees verifiers or transaction records *(r2: transaction records added, SUS-IR-01)* |
| TLS private keys for the browser-facing certificate (and for mutual TLS, if selected) | TLS terminator (and the two internal endpoints, if mutual TLS) | Runtime-injected, read-only mount, never in an image or repository; generation and the local trust decision are separate Owner actions *(r2, SUS-IR-05)* |
| *(r3)* OIDC client secret (PV-17) | Read service and Keycloak only | Runtime-mounted file in the service; in Keycloak, part of the client configuration in Keycloak's own database. Never in the UI server, a realm export committed to a repository, a log or an image |
| *(r3)* Keycloak administrative credentials | Operator only | Keycloak's bootstrap administrator is **temporary** by Keycloak's own design and is replaced by a permanent administrator, then removed; custody, rotation and recovery are an operator procedure (stack ADR KC-D6). Never given to the read service or the UI server |
| *(r3)* Keycloak database credential | Keycloak only | Distinct from every DoomParfum credential; custody mechanism **UNSELECTED** (Keycloak accepts it through its CLI, environment, configuration file or a Java KeyStore; a mounted-file mechanism is **NOT VERIFIED**, stack ADR KC-D2) |
| *(r3)* Keycloak TLS key (re-encryption, KC-D5) and realm signing keys | Keycloak | The TLS key is runtime-mounted; signing keys are generated and stored by Keycloak in its own database, never exported to the repository |

Rotation of the service-to-service credential must not interrupt revocation: a rotated-out credential is refused immediately. Secret provisioning needs its own explicit Owner authorization.

## 15. Acceptance tests (SPECIFIED / NOT RUN)

Rows marked *(r2)* are amended or new in revision 2; rows marked *(r3)* are amended or new in revision 3.

| ID | Test | Required observation |
|---|---|---|
| APP03-T01 | *(r2)* Reachability scan of every published port and of each internal network | Only the TLS terminator's loopback port is published; the UI server, the service and the database are reachable only on the networks of §13 |
| APP03-T02 | Service call with a valid service credential but no session, a forged session, or a submitted actor/scope/LOGIN key | Refused before lookup (P30-SEC-01) |
| APP03-T03 | Static dependency and import allowlist over `web/` | No PostgreSQL client, SQL text, `database/` import or adapter DTO |
| APP03-T04 | Inspect the UI container environment and mounted files | No database host, port, user or credential |
| APP03-T05 | *(r2)* Network probes from the UI container to the database and to an external address; from the service to an unpinned external address | All impossible (or, for the service, refused by the selected egress enforcement) |
| APP03-T06 | *(r2)* Build-output scan (extended `scan:output`) for the live build | No service URL, credential, live UUID, provenance reference, SQL, private DTO **or fixture-derived record, name, slug or count** in static chunks or prerendered HTML |
| APP03-T07 | Private route render inspection | Rendered at request time, never at build; service calls are `no-store`; `Cache-Control: private, no-store` on pages, errors and 404 |
| APP03-T08 | Link prefetch audit | No prefetch of any private route on viewport entry or hover |
| APP03-T09 | *(r2)* Mode isolation, on the build output | A live build contains none of the BJ-07 modules and no fixture-derived content on Home, Explore, Detail, Notes, About or the header search; a mock build contains no service client |
| APP03-T10 | *(r2)* 404 equivalence, EN and TH, as **separate cases**: malformed reference, nonexistent, hidden, denied, revoked, expired, plus an unknown route | Status 404; pairwise equivalent under §10A (headers, semantic CSP, body after nonce placeholder, `lang`, length); nonce fresh per response and consistent within it; no streaming before the outcome; timing compared statistically and reported (no constant-time claim) |
| APP03-T11 | *(r2)* Logout ordering | Session ended and generation incremented at the authority **before** the acknowledgement; cookie cleared; full document load; back navigation shows no private content from any cache |
| APP03-T12 | *(r2)* Expiry or revocation mid-browse, in two tabs and through two UI instances | Next private request from every tab and instance yields `authentication_required`; no stale render |
| APP03-T13 | *(r2)* Back/forward cache and client router cache with `no-store`, in the supported browsers | Documented per browser; no private page restored after logout; dynamic-route stale time zero in the pinned version (PC-07) |
| APP03-T14 | *(r3)* CSRF and origin for **application mutations** | Cross-origin logout **and cross-origin sign-in start** refused before any state change; a missing `Origin` is refused; `Origin` must equal the canonical origin; `form-action` limited to `'self'` and the exact authorization-endpoint origin. The callback is tested separately (T19–T26, T35, T42, T45) |
| APP03-T15 | Service unreachable, slow or returning malformed envelopes | Localized 503; no partial page, no fixture fallback, no retry under another identity |
| APP03-T16 | *(r2)* Two subjects interleaved through one UI server, including one subject's logout during the other's reads | No cross-subject response, render buffer or cache reuse; the other subject is unaffected (complements P30-SEC-06) |
| APP03-T17 | Accessibility and localization of the new views (sign-in, logout, error, unavailable) | Keyboard, focus, announcements and contrast as P30-SEC-16; EN/TH strings approved separately |
| APP03-T18 | *(r2)* Experimental-flag gate | A live build fails its check if any `experimental.globalNotFound` (or other `experimental.*` routing option) is enabled; the mock build is unaffected |
| APP03-T19 | *(new)* Callback with the transaction cookie **missing** | Fixed localized failure; no session; no transaction record affected |
| APP03-T20 | *(new)* Callback with a **wrong** `state`, or a transaction cookie from another browser | Fixed failure; record consumed; no session (login-CSRF negative) |
| APP03-T21 | *(new)* Callback after transaction **expiry** (> 300 s) | Fixed failure; record purged; no session |
| APP03-T22 | *(new)* **Replayed** callback (same `state` and code) after a successful sign-in | Fixed failure; the first session unaffected; no second session |
| APP03-T23 | *(new; r3: see also T42)* Wrong issuer, audience, nonce, signature, PKCE verifier, or a code issued for another client (substitution / mix-up) | Fixed failure before any session; no account-existence signal |
| APP03-T24 | *(new)* First same-origin request after the callback interstitial, per supported browser | The SameSite=Strict session cookie is sent; the return route renders signed in |
| APP03-T25 | *(new)* Session fixation: a callback arriving with an existing session cookie | A new session secret and generation are issued; the old session is not reused or upgraded |
| APP03-T26 | *(new)* Transaction bounds: many starts, start replacement, global cap and failed-attempt rate | Bounds hold; transaction cookie cleared on success and failure |
| APP03-T27 | *(new; r3: case C1)* Revocation **before** the final authorization check of a slow in-flight read | The lease is `REVOKED`; that read returns `authentication_required`; its database work is cancelled or its connection discarded |
| APP03-T28 | *(r3: rewritten, case C2)* Revocation **after** the final check and **before** the publication commit (forced by a deterministic test hook that pauses the request between the U06-style recheck and step 1 of the commit) | The commit fails and the buffer is discarded; `authentication_required`; **no** response is delivered, at any point inside the 100 ms bound. Revision 2's "may be delivered" observation is withdrawn |
| APP03-T29 | *(r3)* Concurrent reads at the per-session limit during logout | Every lease not `PUBLISHED` at the commit of the logout is `REVOKED` and refused; no admission-slot or lease leak; cleanup completes on every path |
| APP03-T30 | *(new)* Logout while the service is unreachable | Cookie cleared; "server confirmation failed" state shown; session later rejected once revoked or expired |
| APP03-T31 | *(new)* Forged `Host`, `Origin` and forwarded headers from a peer other than the terminator | Refused or ignored; no redirect, link or origin check uses them |
| APP03-T32 | *(new)* Outbound provider calls: wrong certificate, wrong host name, redirect to another host, slow or oversized responses | Each fails closed within the stated timeouts and caps |
| APP03-T33 | *(new)* Live `/notes` and `/th/notes` | Existing design; approved editorial content or the localized unavailable state; no fixture data, relationship or count |
| APP03-T34 | *(new)* Response-equivalence oracle self-test | The oracle detects a seeded difference in each non-allowlisted header, body field, `lang` and length; it accepts only the nonce and `Date` differences |
| APP03-T35 | *(new in r3)* Method matrix on the start and callback paths: `HEAD`, `OPTIONS`, `PUT`, `DELETE`, `PATCH`, `GET` on start, `POST` on callback, an unknown method | `405` with an `Allow` header naming only the permitted method; no service call; no transaction created, looked up or consumed |
| APP03-T36 | *(new in r3)* Framework auto-method guard: a test build of the route handlers **without** the explicit `HEAD`/`OPTIONS` handlers, and a relayed `HEAD` sent directly to the service | The test build shows that `HEAD` would execute the `GET` handler (proving the guard is needed) and the guarded build does not; the service refuses any relayed method other than `POST` (start) or `GET` (callback) |
| APP03-T37 | *(new in r3, case C3)* Revocation immediately **after** the publication commit, before the UI confirmation | The UI confirmation fails; the UI renders `authentication_required`; the envelope is discarded and never rendered |
| APP03-T38 | *(new in r3, case C4)* Revocation while the UI is rendering, after its confirmation succeeded | The page is delivered (residual); the window between confirmation and first byte is measured and reported; the next private request from that browser is refused |
| APP03-T39 | *(new in r3)* Multiple tabs and two UI instances against one authority; logout in one tab | Every non-`PUBLISHED` lease of the session is `REVOKED`; every confirmation after the logout fails in every tab and instance; no UI-instance coordination is needed |
| APP03-T40 | *(new in r3)* Log and storage inspection for the authentication routes on every hop (terminator, UI server, service), success and failure | None of the AT-15 values appears in any log, error page, response body or file; access logs record no query for the start and callback paths |
| APP03-T41 | *(new in r3)* Referrer leakage after the callback interstitial and the failure page | The next request carries no `Referer` (or none containing the code or `state`); no third-party request is made |
| APP03-T42 | *(new in r3)* Proof-validation matrix (§4B), one case each: `auth_time` missing, stale (> 300 s), future (> 30 s), boolean, float, string, negative, after `iat`; `iat` future and stale; `exp` past and ≤ `iat`; `nbf` future and malformed; `alg` `none`, `HS256`, `RS384`, `PS256`; unknown `kid` (after one refresh); header `typ` `at+jwt` and `logout+jwt`; `jku`/`x5u`/`jwk` headers pointing elsewhere; an encrypted ID token; extra audience; `azp` mismatch; nonce mismatch; ID-token `iss` with a trailing slash; authorization-response `iss` missing or different; an access token submitted as the ID token; `at_hash` mismatch; an oversized token response | Each refused with the fixed failure before any session; positive control with a correct synthetic token passes |
| APP03-T43 | *(new in r3)* CSP `form-action` during the start POST's `303` to the authorization endpoint, per supported browser | The redirect is permitted only to the exact authorization-endpoint origin; any other target is blocked |
| APP03-T44 | *(new in r3)* Start-time session disposition (AT-11 a–d): active session, unknown/ended session, malformed or oversized cookie, authority unavailable | (a) session ended before the transaction exists and its cookie cleared; (b) cookie cleared, start proceeds; (c) refused, no transaction; (d) start fails closed, no transaction, cookie untouched |
| APP03-T45 | *(new in r3)* Closed parameter sets (AT-14): unknown, duplicate, empty and oversized keys on the sign-in page, start and callback; a callback with both `code` and `error`; a callback with `session_state` | Refused as specified; `session_state` accepted but never used or logged |
| APP03-T46 | *(new in r3)* Cancellation failure during revocation (cancellation not acknowledged within 1000 ms, connection in an unknown state) | Connection discarded, never reused; lease cleaned up; no slot leak; no result committed |
| APP03-T47 | *(new in r3)* Generation change during response construction: binding change, credential-generation change, privilege change | The commit fails; `authentication_required`; no partial or stale response (LO-12) |
| APP03-T48 | *(new in r3)* Interleaving search over commit, revocation and confirmation with a deterministic scheduler (every ordering of the three operations and their internal steps) | No ordering commits after a revocation, and no ordering renders an envelope whose confirmation did not succeed |
| APP03-T49 | *(new in r3)* Account switch: start with intent `switch` while a Keycloak single-sign-on session exists; and the same without `prompt=login` (diagnostic) | `prompt=login` is sent and fresh credentials are required; the diagnostic run documents that Keycloak would otherwise reuse its session; an unbound subject fails without an account-existence signal |
| APP03-T50 | *(new in r3)* Concurrent and cross-browser transactions: two tabs start in one browser; two browsers exchange `state` values | The replaced transaction's callback fails; cross-browser mixing fails; no transaction is upgraded into another |

These tests add to P30-SEC-01 to P30-SEC-17 of the principal plan and to the U03 contract's tests; they replace none of them.

## 16. Owner decisions needed for this option

*(r3)* Decisions shared with the stack ADR and the U03 contract are listed **once**, in the consolidated decision list of [[Post_PR30_Owner_Decision_Register]] §7 (register revision 2), under coordinated references (`D-…`). This section names only what is specific to this contract and points to the others.

1. APP-03 disposition for this revision, in the frozen packet's format: `SEPARATE-UI-SERVER(new contract)` bound to **this revision's** exact SHA-256 (published in the session report, never inside this file), another REQUEST-REVISION, or another disposition. Revisions 1 and 2 are not accepted.
2. Acceptance of the UI server's confidentiality-boundary residual (§2 trust statement) and of the revocation residual, now limited to C4 and C5 (LO-04) plus LO-07.
3. Confirmation of the §20 dispositions of N-1 to N-4 (oracle, callback CSRF, transaction cookie, separate server).
4. LR-08: the Owner directed evaluation of LR-08-B. A later decision is needed after the §10B spike: accept LR-08-B, or decide what happens if it reports BLOCKED. UP-G1 (§11) is evaluated by the same kind of spike and has the same blocker rule.
5. Approved static editorial content for live Home and Notes, or the unavailable state (§12); separate UI approval for the sign-in page, settings and their EN/TH strings.
6. Through the consolidated list, not repeated here: TLS termination, local CA, host names, internal-hop protection (ST-D4a) and the terminator → Keycloak hop (KC-D5); the Keycloak release, realm and client configuration (KC-D1 to KC-D7); the transaction capacity values (AT-09, fixed in the U03 contract).

**Exact wording template — NOT an answer:**

> Packet: POST30-ODP-1, revision 1, SHA-256 e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c. Decision ID: APP-03. Disposition and exact option: <Owner supplied, e.g. ACCEPT-DESIGN SEPARATE-UI-SERVER with contract POST30-APP03-SUS-1 revision 3 at SHA-256 <value>>. Exact design scope / modifications: <Owner supplied>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 17. What this proposal does not do

No source, configuration, dependency, Docker, database, role, grant, schema, credential or secret change; no framework or library selection; no live data binding; no frontend design refinement; no change to the frozen packet or its nine annexes; no task ID allocation.

## 18. Finding dispositions (new in r2; r3 table added)

**Revision 3 dispositions.** Source of the r3 corrections: the Owner's 2026-11-30 direction (register revision 2), which identified the remaining SUS-IR-01 and SUS-IR-02 gaps in revision 2. No finding is closed by its author; closure needs the independent application-contract review.

| Finding | Original affected clauses (r2) | Exact correction (r3) | Acceptance specifications affected | Residual unknowns | Frozen-contract amendment required? | Status |
|---|---|---|---|---|---|---|
| SUS-IR-01 — authentication transaction and callback | §3 items 4, 5; SP-06; §4A AT-01, AT-03 to AT-05, AT-07 to AT-09, AT-G1; §5 step 1 | Sign-in start became a same-origin POST; exact method allowlist with the verified framework auto-HEAD/OPTIONS behaviour; start-time session disposition (AT-11); concurrency (AT-12); account switch (AT-13); closed parameter sets including Keycloak's `session_state` (AT-14); logging and referrer rules (AT-15); new §4B proof-validation profile PV-01 to PV-18 (`max_age=300`, `auth_time`, `nbf`, token type, single algorithm, issuer, audience, `azp`, keys) | T14, T23 (amended); T35, T36, T40 to T45, T49, T50 (new); T19 to T26 retained | Keycloak runtime behaviour for every NOT VERIFIED item; browser behaviour of AT-07 and of `form-action` on the start redirect (T24, T43) | No (N-2, N-3: compatible clarifications, §20) | ADDRESSED IN PROPOSED TEXT; Keycloak runtime items **NOT VERIFIED** |
| SUS-IR-02 — atomic publication and revocation | §11 publication boundary, LO-03, LO-04, LO-G1; T27 to T29 | Five cases C1 to C5; publication-commit invariant under one lock shared with revocation (C2 now discarded; the 100 ms bound is not a grace period); UI publication check UP-01 to UP-03; LO-11 (U03/U06/U07 ownership), LO-12 | T27 to T29 (amended, T28 rewritten); T37 to T39, T46 to T48 (new) | Placement of UP-01 in the pinned Next.js version (UP-G1); C4 window value | No, provided the Owner accepts the C4/C5 residual as the frozen "cannot retract bytes already sent"; otherwise yes (LO-04) | ADDRESSED IN PROPOSED TEXT; UP-G1 **BLOCKED** pending demonstration; invariant PROPOSED / NOT DEMONSTRATED |
| SUS-IR-03 — live-data 404 | — | Unchanged from r2 | — | As r2 | No | ADDRESSED IN PROPOSED TEXT (r2); outcome open |
| SUS-IR-04 — 404 uniformity | — | Unchanged from r2; §20 N-1 restates the service-level `request_ref` distinction | — | As r2 | §20 N-1 | ADDRESSED IN PROPOSED TEXT (r2) |
| SUS-IR-05 — TLS and egress | §2 diagram; §3 item 1; §13; §14 | Keycloak topology only: separate identity origin, canonical issuer, allowlisted Keycloak paths, terminator → Keycloak hop, `idp_internal`/`kc_internal`/`kc_db_internal`, no Internet egress, S2S hop protection; Keycloak secrets | T01, T05, T31, T32 (scope now includes Keycloak) | All mechanisms remain Owner selections | No | ADDRESSED IN PROPOSED TEXT; mechanisms **OPEN** |
| SUS-IR-06 — Notes and isolation | — | Unchanged from r2 | — | As r2 | No | ADDRESSED IN PROPOSED TEXT (r2) |

**Revision 2 dispositions (retained for traceability).** Source: a static architecture-document review of revision 1, supplied by the Owner with the APP-03 REQUEST-REVISION. These findings are **not** G-IND findings and are unrelated to DPT-GATE-012 / U01 r14. No finding is independently resolved: closure needs a separate review of this revision.

| Finding | Severity | Original clauses (r1) | Revised clauses (r2) | Rationale | Dependencies | Acceptance specifications | Residual unknowns | Status |
|---|---|---|---|---|---|---|---|---|
| SUS-IR-01 — authentication callback and session cookie | HIGH | §2, §3, §4, SP-01, SP-06, T14 | §2 table row 1–3; §3 items 2, 4, 5; SP-01, SP-04, SP-06; new §4A AT-01 to AT-10, AT-G1, AT-G2; §5 step 1; §14 row 4; T14 narrowed | A SameSite=Strict session cookie plus an `Origin` check cannot work for a cross-site provider callback; the transaction is now a separate, short-lived, service-owned object bound to the browser by its own cookie and `state` | Proof profile and provider (AT-G1, AT-G2); stack ADR; U03 contract (session authority) | T14 (amended), T19–T26 (new) | Provider response mode, issuer parameter support, key rotation; browser behaviour of AT-07 | ADDRESSED IN PROPOSED TEXT |
| SUS-IR-02 — logout, revocation, in-flight responses | HIGH | §2, §4, §11, LO-01 to LO-06, T11–T13, T16 | §2 table row 3 and trust statement; §11 rewritten (authority, publication boundary, LO-01 to LO-10, LO-G1); PC-07 | The UI server cannot see sessions, so revocation is enforced only at the service's final gate; the exact guarantee and its residual are stated instead of an unachievable UI-side abort | Single-instance service authority; U06/U07 render deadline and cancellation contracts (LO-G1); multi-instance authority BLOCKED | T11–T13, T16 (amended), T27–T30 (new) | Render-deadline value; client router cache setting in the pinned version | ADDRESSED IN PROPOSED TEXT; multi-instance coordination **BLOCKED** pending its own contract |
| SUS-IR-03 — live-data 404 architecture | MEDIUM | §9, §10, LR-01 to LR-08, T10, T18 | LR-02, LR-08; option table annotations; new §10B (candidate structure, spike SP-01 to SP-08, blocker rule); T18 | Owner direction LR-08-B: evaluate one root layout in a language segment with stable `notFound()`; no fixture list, no Proxy pre-resolution, no experimental fallback | A separately authorized spike on the pinned Next.js version | SP-01 to SP-08; T10, T18 (amended) | Whether stable APIs produce a first-response 404 with server-rendered `lang` for unknown routes and records: **NOT DEMONSTRATED** | ADDRESSED IN PROPOSED TEXT (evaluation defined; outcome open) |
| SUS-IR-04 — 404 uniformity and dynamic values | MEDIUM | §9, LR-03, LR-05, LR-06, T10 | §9 unavailable row; LR-03, LR-05 (short-circuit withdrawn), LR-06; new §10A oracle | Byte equality is impossible with fresh nonces; the oracle defines exact equality outside a two-item allowlist, semantic CSP comparison, length and compression rules, statistical timing | Frozen ADR reading (§10A relationship paragraph; Owner confirmation, §16 item 4) | T10 (amended), T34 (new) | Timing distributions; framework headers of the pinned version | ADDRESSED IN PROPOSED TEXT |
| SUS-IR-05 — local TLS and controlled egress | MEDIUM | §3, §4, §13, §14, T01, T05, T14 | §2 diagram and table; §3 items 1, 3; §13 rewritten; §14 row 5; T01, T05 (amended); T31, T32 (new) | Secure `__Host-` cookies need HTTPS; Docker network isolation is not egress control; origin must not be derived from request headers | TLS terminator, local CA, canonical origin, internal-hop protection, egress enforcement, provider (all UNSELECTED) | T01, T05, T31, T32 | All of the dependencies | ADDRESSED IN PROPOSED TEXT; concrete mechanisms **OPEN** (Owner selections) |
| SUS-IR-06 — Notes and mock/live isolation | MEDIUM | §7, LR-07, §12, T06, T09 | BJ-02, new BJ-07; LR-07; §12 retitled, Home/Notes/About rows, isolation table, content rules; T06, T09 (amended), T33 (new) | Owner direction: keep Notes and its design; live mode shows approved editorial content or the unavailable state; every fixture-fed surface is enumerated and excluded from live builds | Approved editorial copy (if any); future Note Projection contract | T06, T09, T33 | Whether any editorial copy will be approved for the first slice | ADDRESSED IN PROPOSED TEXT |

## 19. Revision 1 → revision 2 change map (new in r2)

| Section | Change | Finding |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 2 identity, supersession of r1 by reference, REQUEST-REVISION status, links to the register, stack ADR and U03 contract | Consistency |
| §1 | Unchanged | — |
| §2 | Diagram adds the TLS terminator, transaction cookie and controlled egress; table adds the authentication-transaction row, the generation/revocation and final-gate authority, and TLS termination; trust statement extended | SUS-IR-01, -02, -05 |
| §3 | Items 1, 2, 3, 4 amended; new item 5 (request classes) | SUS-IR-01, -05 |
| §4 | SP-01, SP-04, SP-06 amended; new §4A (AT-01 to AT-10, AT-G1, AT-G2) | SUS-IR-01 |
| §5 | Step 1 method allowlist corrected for §4A | Consistency (SUS-IR-01) |
| §6 | Unchanged | — |
| §7 | BJ-02 adds the header search; new BJ-07 exclusion list | SUS-IR-06 |
| §8 | New PC-07 | SUS-IR-02 |
| §9 | Unavailable row refers to the §10A oracle | SUS-IR-04 |
| §10 | LR-02, LR-03, LR-05, LR-06, LR-07, LR-08 amended; option table annotated; new §10A oracle; new §10B LR-08-B evaluation | SUS-IR-03, -04, -06 |
| §11 | Rewritten: authority, publication boundary, LO-01 to LO-10 (r1 LO-04, LO-05, LO-06 renumbered to LO-08, LO-09, LO-10 with unchanged meaning), LO-G1 | SUS-IR-02 |
| §12 | Retitled; Home, Notes, About rows; isolation table; content rules | SUS-IR-06 |
| §13 | Rewritten as transport, TLS, egress and isolation; hardening paragraph retained | SUS-IR-05 |
| §14 | Transaction records and TLS key rows | SUS-IR-01, -05 |
| §15 | T01, T05, T06, T09, T10, T11, T12, T13, T14, T16, T18 amended; T19 to T34 new | All six |
| §16 | Decisions renumbered and extended (residuals, LR-08 follow-up, oracle confirmation, TLS/egress, editorial content) | Consistency |
| §17 | Unchanged | — |
| §18, §19 | New | — |

**Revision 2 → revision 3 change map (new in r3).** Every section not listed is byte-identical to revision 2 (§1, §6, §7, §8, §9, §10, §10A, §10B, §12, §17).

| Section | Change | Finding |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 3 identity; supersession of r2 and r1 by reference; Owner direction of 2026-11-30; links to the revised stack ADR and U03 contract | Consistency |
| §2 | Diagram: separate identity origin, Keycloak behind the terminator, Keycloak's own database, internal issuer path, "publication commit" | SUS-IR-02, -05 |
| §3 | Item 1 (application origin vs identity origin), item 4 (sign-in page + start POST; `form-action`), item 5 (start moved to class (a)) | SUS-IR-01, -05 |
| §4 | SP-06 | SUS-IR-01 |
| §4A | AT-01, AT-03, AT-04, AT-05, AT-07, AT-08, AT-09, AT-G1 amended; AT-11 to AT-15 new | SUS-IR-01 |
| §4B | New proof-validation profile PV-01 to PV-18 | SUS-IR-01 |
| §5 | Step 1 method allowlist reconciled with AT-04 | SUS-IR-01 |
| §11 | Correction note; cases C1 to C5; publication-commit invariant; UP-01 to UP-03, UP-G1; LO-03, LO-04 rewritten; LO-11, LO-12 new; LO-G1 amended; revision 2's "Final authorization/publication boundary" paragraph replaced by the invariant | SUS-IR-02 |
| §13 | Element table (TLS, CA, origins, issuer, paths, hops), networks, egress rewritten for the self-hosted Keycloak direction | SUS-IR-05 |
| §14 | Four Keycloak secret rows | SUS-IR-01, -05 |
| §15 | T14, T23, T27, T28, T29 amended; T35 to T50 new | SUS-IR-01, -02 |
| §16 | Deduplicated against the consolidated decision list | Consistency |
| §18 | Revision 3 disposition table added; revision 2 table retained | — |
| §19 | This map | — |
| §20 | New normative interpretation review | N-1 to N-4 |

## 20. Normative interpretation review N-1 to N-4 (new in r3)

The Owner's direction to prepare corrections is **not** a blanket approval of these interpretations; each needs the Owner's confirmation (§16 item 3). Classification: **Compatible clarification** (no frozen text changes meaning), **Material amendment required** (a new reviewed annex version is needed), or **Unresolved pending exact implementation evidence**. Clause citations are to the frozen files at `main` `a926385`.

| ID | Frozen controlling clauses | This contract's reading | Classification |
|---|---|---|---|
| N-1 — response equivalence | First-slice ADR, POST30-READ-1 error rule: a valid session's malformed, nonexistent, hidden, denied/revoked/expired and inaccessible references "share identical unavailable (proposed404), fixed body and privacy headers"; the same ADR defines `Post30SafeError.v1` as exactly `{schema, code, message, request_ref}` with `request_ref` "opaque non-object correlation", 22 base64url characters per request; principal plan P30-SEC-07: "Same unavailable body/status/headers … timing/size assessed without false constant-time claim" | **Service level:** "identical" means identical except the frozen per-request `request_ref`, which the frozen DTO itself requires and whose length is fixed; nothing else is normalized. **UI document level:** the §10A oracle (only the CSP nonce and `Date` allowlisted; no `request_ref` or other correlation value in a 404 document or header) | Service level: **Compatible clarification** (the reading is forced by the frozen DTO). UI document level: **Unresolved pending exact implementation evidence**: whether the pinned Next.js version produces documents that pass the oracle is not demonstrated (T10, T34, SP-03). A literal byte-identity reading of the UI document would be a **material amendment** |
| N-2 — OIDC callback CSRF | Principal plan, session policy "Request verification": "Login/session-end require exact same-origin/CSRF contract; cookie presence is not proof"; "Initial proof and server session": the exact contract "must pin … one allowed callback … PKCE, state, nonce …, replay"; P30-SEC-05 "wrong nonce/state/PKCE/redirect, wrong cookie origin/CSRF" | The two operations the browser starts on the application origin, sign-in **start** (r3: now a POST) and session end, are same-origin by `Origin` check. The callback is the provider's redirect, which the annex itself requires ("one allowed callback"), so it cannot be same-origin; its CSRF contract is the transaction binding (cookie + `state` + PKCE + `nonce` + `iss`) | **Compatible clarification**: a conjunctive reading that also required a same-origin callback would contradict the annex's own recommended OIDC code flow |
| N-3 — transaction cookie vs session cookie | Principal plan "Browser custody": session cookie `__Host-`, Secure, HttpOnly, Path=/, no Domain, SameSite=Strict; "No token in URL"; "Proof freshness": "unused login flow/state/nonce lifetime <=5minutes and single-use" | The session cookie is unchanged. The transaction cookie (SameSite=Lax, ≤ 300 s, single use, never authorizes a read) implements the frozen login-flow lifetime and single-use rule and is not the session secret. The code and `state` in the callback URL are the provider's single-use protocol values, not session tokens | **Compatible clarification**. The browser behaviour that AT-07 relies on is implementation evidence (T24), not a normative question |
| N-4 — separate Next.js server | First-slice ADR: "No microservice, dedicated Next.js server or TypeScript BFF is required"; its comparison table: "Same plus optional UI server; no privileged BFF fallback"; named UI realizations include "a separately built Next.js/React UI"; packet POST30-ODP-1 APP-03 row: alternatives "SEPARATE-UI-SERVER(new contract); DEFER-UI" | "Not required" is not "forbidden". The packet itself offers `SEPARATE-UI-SERVER(new contract)` as an APP-03 disposition; this document is that new contract. The UI server holds no authority and has no privileged fallback (§2) | **Compatible clarification** (a packet-defined alternative, not an annex change). APP-03 remains NOT ACCEPTED until the Owner selects it |
