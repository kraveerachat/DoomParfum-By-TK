---
id: POST30-APP03-SUS-1
project: DoomParfum By TK
type: contract_proposal
status: proposed
owner: human-owner
updated: 2026-11-28
timezone: Asia/Bangkok
tags: [doomparfum, planning-amendment, application, app-03, frontend-boundary, security, public-safe]
source_of_truth: "../../README.md"
---

# APP-03 alternative SEPARATE-UI-SERVER — proposed contract POST30-APP03-SUS-1

> [!WARNING]
> **PROPOSED / UNANSWERED. Planning amendment proposal (docs only).** This is the "new contract" that the frozen POST30-ODP-1 revision 1 requires for its APP-03 alternative `SEPARATE-UI-SERVER(new contract)`. It does not change the frozen packet, whose recommendation stays `APP03-COHOSTED-MINIMAL`. It selects no framework version, provider, library or host, authorizes no code, dependency, credential, Docker change or deployment, and answers no decision. **Operational / implementation authorization: NONE.**

Prepared in DPT-PLAN-011 S2 (2026-11-28) by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`. Read with [[Post_PR30_APP_Decision_Brief]], [[Post_PR30_Owner_Decision_Packet]] (APP-03), [[Post_PR30_First_Readonly_Web_Slice_ADR]] (POST30-READ-1, POST30-READ-BUDGET-1), [[Post_PR30_Principal_and_Authorization_Plan]] and [[IMP-WEB-02_Next_Slice_Decision_Packet]] §7. When this proposal and a frozen annex differ, the frozen annex governs until the Owner accepts a revised exact contract.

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
  B["Browser (untrusted)"] -- "HTTPS, one origin, __Host- session cookie" --> UI["UI server: Next.js V1.1 (presentation only)"]
  UI -- "internal network only; service credential + opaque session token" --> API["Read service: Python, FastAPI candidate (sole authority)"]
  API -- "genuine per-subject initial LOGIN, read-only tx, RLS" --> DB[("PostgreSQL")]
  API -- "server-side proof validation (OIDC+PKCE candidate)" --> IDP["Identity provider (UNSELECTED)"]
  B -. "redirect only (no data)" .-> IDP
```

| Responsibility | UI server (Next.js) | Read service (Python) | PostgreSQL |
|---|---|---|---|
| Authentication proof validation (state, nonce, PKCE, signature, issuer, audience) | Never; relays the callback parameters unchanged | **Owns** | — |
| Session creation, verifier storage, rotation, expiry, revocation | Never; sets or clears the cookie exactly as the service instructs | **Owns** | — |
| Subject → app actor → LOGIN binding | Never sees it | **Owns** (server-only binding) | Enforces through `session_user` |
| Authorization (scope, object, field, use, rights) | Never decides; renders only what the service returned | **Owns**, before lookup, count, filter or page | **Enforces** RLS and grants |
| Request validation and budgets (POST30-READ-1/-BUDGET-1) | Applies browser-facing size, method and route checks; never relaxes service limits | **Owns** the normative checks | — |
| Rendering, localization, accessibility | **Owns** | Never renders HTML | — |
| Error presentation | **Owns** the localized views for the fixed safe codes (§9) | Emits only `Post30SafeError.v1` | — |
| Cache policy | Enforces no-store end to end (§8) | Emits no-store | — |

**Trust statement.** The UI server is inside the confidentiality boundary for session tokens, because every browser request reaches it with the cookie. It is **outside the authority boundary**: no decision of the UI server can grant access. Compromise of the UI server can therefore expose the private data of sessions passing through it while compromised, and that is a residual risk the Owner accepts or rejects with this option. It cannot widen any session's scope, because the service and the database check every call.

## 3. Browser-facing origin and internal boundaries

1. **One browser origin.** Only the UI server is reachable from the browser. The read service, the database and any internal port are not published to the host network or to the browser. The current CSP `connect-src 'self'` stays: the browser never calls the read service.
2. **Internal service channel.** The UI server calls the read service over an internal-only network. The service authenticates the caller as "the approved UI server" with a service credential (mutual TLS or an equivalent secret-based channel; exact mechanism **UNSELECTED**). That credential identifies a caller, never a subject: the service must reject any request that carries the service credential but no valid user session, and must never treat the UI server's identity as user authority (principal plan: a shared service LOGIN "is not magically the browser principal").
3. **No other path.** No database driver, connection string, SQL, ORM, adapter DTO or `database.*` import exists in `web/` (enforced by test APP03-T03). The UI container receives no database host, port or credential.
4. **Forms and navigation.** The mock's CSP has `form-action 'none'`. Live sign-in start is a same-origin GET that the server answers with a redirect to the provider (no cross-origin form). Logout is a same-origin POST, so the live CSP must allow `form-action 'self'` and nothing wider. This is a required, reviewable configuration change of the future task, not made here.

## 4. Session and subject propagation

| Rule | Requirement |
|---|---|
| SP-01 | The browser holds only the opaque session secret, in a `__Host-` cookie (Secure, HttpOnly, Path=/, no Domain, SameSite=Strict), as in the principal plan. No token in URLs, `localStorage`, IndexedDB, client JavaScript or analytics |
| SP-02 | For each private read, the UI server forwards to the service only: the opaque session secret from the cookie, the validated operation and its strict request DTO, a fresh `request_ref`, and the request's language. It never forwards or invents an actor ID, subject, scope, LOGIN, role or tenant |
| SP-03 | The service reconstructs `RequestContext.v1` from the verified session every time, and rejects submitted internal-context keys (POST30-READ-1) |
| SP-04 | `Set-Cookie` values for session creation, rotation and clearing are produced by the service and passed through by the UI server byte for byte. The UI server never mints, extends or decodes a session |
| SP-05 | The UI server keeps no session store and no "authenticated=true" cache. A session check in the Next.js Proxy is **optimistic only** (cookie present, well-formed, size cap) and never a substitute for the service check (Next.js authentication guide: Proxy checks are optimistic, and "the majority of security checks should be performed as close as possible to your data source") |
| SP-06 | CSRF: SameSite=Strict, a same-origin `Origin` check at the UI server for every state-changing request (sign-in completion, logout), and the service's own check, per the exact future CSRF contract |

## 5. Authentication and authorization flow (read)

1. Browser requests a private route. UI-server Proxy: method allowlist (GET/HEAD for pages, POST only for logout and the exact auth routes), decoding check, size caps, optimistic cookie presence. No data lookup in the Proxy.
2. The route's server component calls the server-only service client (`server-only` module, the evolution of today's `web/src/server/catalogue.ts`) with the cookie value and a strict request DTO.
3. The service applies POST30-READ-1 admission (bytes, depth, schema, rate, concurrency), verifies the session, binds the subject to the genuine LOGIN, opens a read-only transaction, authorizes before any lookup, projects, runs the final gate and returns one bounded envelope or a safe error (principal plan steps 1–8).
4. The UI server maps the envelope to view props on the server, renders, and sends the response with no-store headers. It never retries a private read under another identity and never falls back to fixture data.

## 6. No direct database access from the frontend

Covered by §2–§3 and tested by APP03-T03 (dependency and import allowlist: no PostgreSQL client package, no SQL text, no `database/` import in `web/`), APP03-T04 (container environment has no database variables or credentials) and APP03-T05 (network policy: the UI container cannot open a TCP connection to the database service).

## 7. No private data in browser JavaScript

| Rule | Requirement |
|---|---|
| BJ-01 | Service DTOs, the service client and every module that touches them are `server-only` (build error if imported by a client component; Next.js data-security guide) |
| BJ-02 | Client components receive only the minimal display props they render. The mock pattern where client components filter a catalogue passed in from the server (`explore-catalogue`, `search-dialog`, `notes-index`) is acceptable for synthetic fixtures only. In live mode, search and paging are **server-side**: an explicit query submission produces a server-rendered page of at most 20 authorized items; no dataset, index, cursor store or provenance list is shipped to the client |
| BJ-03 | No `NEXT_PUBLIC_*` variable carries a URL, key or identifier of the service, the provider or the database |
| BJ-04 | The existing `scan:output` check is extended to the live build: no service URL, credential, cookie name of a secret, SQL, UUID of a live record or provenance reference in any static chunk |
| BJ-05 | React taint APIs (`experimental_taintObjectReference`, `experimental_taintUniqueValue`) may be added as defence in depth, but they are experimental and are not relied upon for any acceptance criterion |
| BJ-06 | The opaque cursor (`next_cursor`) never reaches the client in readable form; if paging uses a link, the link carries an opaque, response-scoped handle that the service validates, and the handle is bound to the session (READ-BUDGET-1 cursor rules) |

## 8. Private response caching and prefetch

| Rule | Requirement |
|---|---|
| PC-01 | Every private route is request-time dynamic. It must read the cookie (or call the framework's request-time API) before data access, and every service call uses `cache: 'no-store'`. Reason: in the current Next.js documentation, fetch defaults to "auto no cache", but a route that Next.js prerenders statically fetches once at build time; a private route must never be prerendered |
| PC-02 | No `generateStaticParams`, ISR, `revalidate`, `use cache`, data cache, or full-route cache for any private route; no prerendering of live records at build time |
| PC-03 | `Cache-Control: private, no-store, max-age=0` on every private response, error and 404 (already set by the mock proxy for all non-asset paths) |
| PC-04 | `<Link prefetch={false}>` for every link to a private route (the existing pattern). Documentation states that with `false` prefetching "will never happen both on entering the viewport and on hover" |
| PC-05 | No service worker (CSP `worker-src 'none'` stays), no `localStorage` or IndexedDB of private data or query history, no offline mode |
| PC-06 | Back/forward cache behaviour with `no-store` varies by browser and version: NEEDS VALIDATION (APP03-T13); logout must not depend on it (§11) |

## 9. Errors and localized unavailable states

| Service outcome | UI response | Status (proposed) | View |
|---|---|---|---|
| `ok` | Rendered page | 200 | Normal view; unknown and incomplete field states shown honestly (POST30-READ-1 field states) |
| `unavailable` (malformed, nonexistent, hidden, denied, revoked or expired reference: uniform) | Localized not-found | **404** | The same document, headers and size class as an unknown route in that language; no ID echo, no cause |
| `authentication_required` | Redirect to the localized sign-in route, or a localized sign-in-required view | 303 (navigation) / 401 (document) — exact choice in the future task | No hint about the target |
| `invalid_request` (non-target structural) | Localized error view | 400 | Fixed text |
| `request_too_large`, `unsupported_media_type`, `unsupported_version` | Localized error view | 413 / 415 / 406 | Fixed text |
| `rate_limited` | Localized error view | 429 | Fixed text |
| `temporarily_unavailable`, timeout, service unreachable | Localized "temporarily unavailable" view | 503 | Fixed text; never a partial or stale page, never fixture data |

Localization covers the fixed UI chrome and messages only. Live record values (names, brands, notes) have no reviewed Thai translation: on Thai routes they are shown as recorded, with their own language tag (the existing `ScriptText` component), and are never machine-translated. The 192 approved mock translations apply to the mock fixtures only.

## 10. Live-record route resolution and the 404 contract

**Current mock (accepted for the mock only).** `web/src/proxy.ts` rewrites an unknown detail slug to an unmatched path by checking the fixture slug set, so the framework answers with `app/global-not-found.tsx`; `notFound()` inside a page would produce the framework error document because the app has two root layouts. `experimental.globalNotFound` is Owner-authorized for Next.js 16.4.6 and the local mock only. Current documentation still marks `global-not-found.js` experimental. **Neither the fixture slug set nor the experimental flag is approved for live data by this proposal.**

**Normative behaviour (proposed, LR-01 to LR-08):**

| Rule | Requirement |
|---|---|
| LR-01 | Live detail addresses keep the existing route shape and languages: `/perfume/<ref>` and `/th/perfume/<ref>`, where `<ref>` is the canonical lower-case UUID (`profile_id`, 36 ASCII characters). Human-readable slugs would need a reviewed data field that POST30-READ-1 does not have; they are out of scope |
| LR-02 | The Proxy holds no list of valid live records and performs no data lookup. It keeps only the method, decoding, trailing-slash and size checks |
| LR-03 | Validity is decided by the read service at render time. Any `unavailable` outcome yields HTTP **404**, server-rendered, with the document language of the path, the same body and headers for every cause, `no-store`, and no echo of the reference |
| LR-04 | **No streaming before the outcome is known.** The detail route must complete the service read before it starts the response: no `loading.js` and no Suspense boundary above the read. Reason: the documentation states that once streaming has started, a not-found response keeps status 200 |
| LR-05 | A malformed reference may be answered by the UI server without calling the service, only if the response is byte-identical in status, headers and body class to the service-decided 404 (malformed grammar reveals nothing about hidden records). Otherwise it is forwarded and the service answers `unavailable` |
| LR-06 | The 404 for an unknown live record and the 404 for an unknown route are indistinguishable to the client in status, headers and document |
| LR-07 | Live mode and mock mode are mutually exclusive per build, through one explicit server-only setting. Synthetic fixtures (and their slugs) never appear in a live build, and live records never appear in a mock build (APP03-T09) |
| LR-08 | The mechanism that renders the localized 404 from a page in live mode needs its own Owner decision before the live task (below). Until then the live 404 is **BLOCKED**, not defaulted |

**Mechanism options for LR-08 (Owner decision; none selected):**

| Option | Description | Benefit | Risk / cost |
|---|---|---|---|
| LR-08-A | Keep `experimental.globalNotFound` and call `notFound()` before streaming; re-authorize the flag explicitly for live data on an exact pinned Next.js version after a fresh reassessment | Smallest change to V1.1 | Relies on an experimental API; must be reassessed on every Next.js upgrade; behaviour with two root layouts must be re-proven with live data |
| LR-08-B | Restructure the two root layouts into one root layout that derives `lang` from the path, so a segment `not-found.tsx` renders a localized 404 with stable APIs | Removes the experimental dependency | A structural frontend change (layout files, route groups), its own reviewed task; visual design preserved but needs regression evidence |
| LR-08-C | A Proxy pre-resolution call to the service, rewriting to the unmatched path on `unavailable` | Reuses today's rewrite path | Double read per request, a data check in the Proxy (contrary to documentation guidance), and a time-of-check gap that still needs LR-08-A or -B for the page itself. **Not recommended** |

Recommended for evaluation: **LR-08-B** for the live task, with LR-08-A acceptable only as an explicitly time-limited exception. This is a recommendation, not a selection.

## 11. Logout, session invalidation and stale responses

| Rule | Requirement |
|---|---|
| LO-01 | Logout is a same-origin POST to the UI server, which calls the service's session-end operation; the service invalidates the session and its generation **before** acknowledging (principal plan) |
| LO-02 | The UI server then passes through the service's cookie-clearing `Set-Cookie` and answers with a 303 to a public page, so the browser performs a full document load. A full load discards the client router cache and any in-memory RSC payloads of private pages |
| LO-03 | Any in-flight private render for the ended session is aborted at the UI server (request abort propagated to the service call). A response that the service returns after the session ended is never rendered (the service final gate refuses; the UI server additionally drops responses for an aborted request) |
| LO-04 | Repeated or unknown-session logout returns the same safe ended result |
| LO-05 | Session expiry or revocation mid-browse yields `authentication_required` on the next private request; no stale page is re-rendered from any cache (PC-01 to PC-05) |
| LO-06 | User switch in the same browser is a logout followed by a new sign-in; no private state carries over |

## 12. Route preservation (EN and TH)

| Existing V1.1 route | Live first-slice role (proposed) | Notes |
|---|---|---|
| `/`, `/th` | Public editorial home; no private data | Unchanged design |
| `/explore`, `/th/explore` | Maps to ADR `R-CATALOGUE`: authorized catalogue page, explicit search submission, server-side paging (BJ-02) | Honest empty state: the first live catalogue may have zero items |
| `/perfume/[slug]`, `/th/perfume/[slug]` | Maps to ADR `R-DETAIL` with `<ref>` = canonical UUID (LR-01) | Image placeholders only; matching disabled; provenance per POST30-READ-1 |
| `/notes`, `/th/notes` | No live data source in the first slice (notes are per-profile memberships only); stays mock/editorial or shows "unavailable" in live mode | **Owner decision** |
| `/about`, `/th/about` | Public static | Unchanged |
| (new) `/sign-in`, `/th/sign-in` | ADR `R-SIGNIN` | New screen within the V1.1 design system; needs its own UI approval |
| Profile dialog / (new) settings | ADR `R-SETTINGS`, logout and privacy controls only | Extends the existing Profile utility; needs its own UI approval |

The sticky header, centred navigation, language control after Profile, Search and Profile utilities and all tokens stay as merged. T1–T8 and the 192 approved mock translations are not reopened; new UI strings for sign-in, logout and error views need their own EN/TH approval.

## 13. Docker service isolation (concept only; not deployment authority)

| Element | Concept |
|---|---|
| Networks | `edge`: UI server only, published on loopback as today; `app_internal` (internal-only): UI server ↔ read service; `db_internal` (internal-only): read service ↔ PostgreSQL. The UI server is not attached to `db_internal` |
| Read service | Not published to the host; read-only root filesystem, dropped capabilities, `no-new-privileges`, bounded memory and PIDs, non-root user (the hardening pattern of today's `web/compose.yaml`) |
| Database | Not reachable from the UI container; existing local PostgreSQL foundation preserved; no role, grant or schema change implied |
| Health checks | Separate liveness for each service; a health endpoint never returns private data |

No Compose file, image, network or container is created or changed by this proposal. The running preview at `127.0.0.1:3000` is untouched.

## 14. Runtime secret handling (no secret generated or acquired)

| Secret (future) | Held by | Rule |
|---|---|---|
| Service-to-service credential (UI → service) | UI server and read service | Runtime-injected (mounted secret file or equivalent), never a build argument, image layer, `NEXT_PUBLIC_*` variable, log line or repository file |
| Identity-provider client credential (if a confidential client is selected) | Read service only | Same; never in the UI server |
| Per-subject database credentials | Read service only | Exact custody and rotation per the future APP-04 contract |
| Session verifier material | Read service only | Server-only; the UI server never sees verifiers |

Rotation of the service-to-service credential must not interrupt revocation: a rotated-out credential is refused immediately. Secret provisioning needs its own explicit Owner authorization.

## 15. Acceptance tests (SPECIFIED / NOT RUN)

| ID | Test | Required observation |
|---|---|---|
| APP03-T01 | Browser-reachability scan of every published port | Only the UI server origin is reachable; the service and database are not |
| APP03-T02 | Service call with a valid service credential but no session, a forged session, or a submitted actor/scope/LOGIN key | Refused before lookup (P30-SEC-01) |
| APP03-T03 | Static dependency and import allowlist over `web/` | No PostgreSQL client, SQL text, `database/` import or adapter DTO |
| APP03-T04 | Inspect the UI container environment and mounted files | No database host, port, user or credential |
| APP03-T05 | Network probe from the UI container to the database service | Connection impossible |
| APP03-T06 | Build-output scan (extended `scan:output`) for the live build | No service URL, credential, live UUID, provenance reference, SQL or private DTO in static chunks |
| APP03-T07 | Private route render inspection | Rendered at request time, never at build; service calls are `no-store`; `Cache-Control: private, no-store` on pages, errors and 404 |
| APP03-T08 | Link prefetch audit | No prefetch of any private route on viewport entry or hover |
| APP03-T09 | Mode isolation | A live build contains no fixture module; a mock build contains no service client |
| APP03-T10 | 404 uniformity, EN and TH: malformed, nonexistent, hidden, denied, revoked and expired references, plus an unknown route | Status 404, identical headers and document class, correct `lang`, no echo, no streaming before the outcome; timing assessed statistically (no constant-time claim) |
| APP03-T11 | Logout | Session invalid at the service before acknowledgement; cookie cleared; full document load; back navigation and history show no private content from cache; in-flight render aborted |
| APP03-T12 | Expiry or revocation mid-browse | Next private request yields `authentication_required`; no stale render |
| APP03-T13 | Back/forward cache with `no-store` in the supported browsers | Documented per browser; no private page restored after logout |
| APP03-T14 | CSRF and origin | Cross-origin logout and auth-completion requests refused; `form-action 'self'` only |
| APP03-T15 | Service unreachable, slow or returning malformed envelopes | Localized 503; no partial page, no fixture fallback, no retry under another identity |
| APP03-T16 | Two subjects interleaved through one UI server | No cross-subject response, render buffer or cache reuse (complements P30-SEC-06) |
| APP03-T17 | Accessibility and localization of the new views (sign-in, logout, error, unavailable) | Keyboard, focus, announcements and contrast as P30-SEC-16; EN/TH strings approved separately |
| APP03-T18 | Experimental-flag gate | A live build fails its check if `experimental.globalNotFound` is enabled without the LR-08-A re-authorization record |

These tests add to P30-SEC-01 to P30-SEC-17 of the principal plan; they replace none of them.

## 16. Owner decisions needed for this option

1. APP-03 disposition, in the frozen packet's format: `SEPARATE-UI-SERVER(new contract)` bound to this proposal's exact SHA-256 (published in the session report, never inside this file), or another disposition.
2. Acceptance of the UI server's confidentiality-boundary residual (§2 trust statement).
3. LR-08 mechanism (A, B or C) for the later live task.
4. The live role of `/notes` (§12).
5. Separate UI approval for the sign-in and settings additions (§12) and their EN/TH strings.
6. Later, through APP-02/APP-04 exact contracts: the service-to-service authentication mechanism and the identity provider (both UNSELECTED).

**Exact wording template — NOT an answer:**

> Packet: POST30-ODP-1, revision 1, SHA-256 e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c. Decision ID: APP-03. Disposition and exact option: <Owner supplied, e.g. ACCEPT-DESIGN SEPARATE-UI-SERVER with contract POST30-APP03-SUS-1 at SHA-256 <value>>. Exact design scope / modifications: <Owner supplied>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.

## 17. What this proposal does not do

No source, configuration, dependency, Docker, database, role, grant, schema, credential or secret change; no framework or library selection; no live data binding; no frontend design refinement; no change to the frozen packet or its nine annexes; no task ID allocation.
