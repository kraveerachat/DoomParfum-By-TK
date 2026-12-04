---
id: POST30-STACK-ADR-1
project: DoomParfum By TK
type: adr_proposal
status: proposed
owner: human-owner
updated: 2026-11-29
timezone: Asia/Bangkok
tags: [doomparfum, application, backend, fastapi, adr, public-safe]
source_of_truth: "../../README.md"
---

# Pinned backend, authentication and driver ADR — POST30-STACK-ADR-1 (PROPOSED)

> [!WARNING]
> **PROPOSED — candidate pins only.** Prepared under the Owner's **ACCEPT-DESIGN APP02-EVALUATE-FASTAPI** ("Pinned backend/auth/driver ADR preparation only; no installation or framework selection") and **ACCEPT-DESIGN APP01-C-PYTHON-SEPARATE** ([[Post_PR30_Owner_Decision_Register]]). Nothing here is selected: every version below is a **recommended candidate** until the Owner accepts an exact stack contract. No package was installed, no dependency manifest or lock file created, no backend project initialized, no account opened. **Operational / implementation authorization: NONE.**

Prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`. Evidence retrieved 2026-11-28 (UTC) from primary sources by read-only public requests: PyPI JSON metadata of each exact release, python.org release API, the Python developer guide's version table, GitHub release pages, psycopg documentation, Debian package pages, Docker Hub tag metadata and the PostgreSQL versioning page. Earlier summary-derived claims in [[Post_PR30_APP_Decision_Brief]] §6 (marked †) are re-verified below against exact releases. Companion documents: [[Post_PR30_U03_Application_Principal_Contract]], [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2]], [[Post_PR30_Principal_and_Authorization_Plan]], [[Post_PR30_First_Readonly_Web_Slice_ADR]].

## 1. Recommended candidate set

| Component | Recommended candidate | Alternative | Status |
|---|---|---|---|
| Python runtime | **CPython 3.14.10** (released 2026-10-25; 3.14 branch in **bugfix** status, end of life 2030-10) | CPython 3.13.18 (2026-10-25; 3.13 in **security** status, end of life 2029-10) | PROPOSED |
| Web framework | **FastAPI 0.165.0** (2026-11-18; `requires-python >=3.11`) | FastAPI 0.164.0 (2026-11-18); Starlette directly | PROPOSED |
| ASGI toolkit (transitive) | Starlette 1.10.0 (2026-10-24; satisfies FastAPI's `starlette>=1.6.0`), pinned through the lock file only | — | PROPOSED |
| Validation | **Pydantic 2.14.4** (2026-11-19) with **pydantic-core 2.50.5** (exact pin required by Pydantic) | Pydantic 2.14.3 (2026-11-05) | PROPOSED |
| ASGI server | **Uvicorn 0.54.0** (2026-09-25; `requires-python >=3.10`) | Uvicorn 0.55.0 (published 2026-11-28, the evaluation day: not evaluated); Hypercorn 0.18.0 (2025-11-08) | PROPOSED |
| PostgreSQL driver | **psycopg 3.3.9** (2026-11-12; `requires-python >=3.10`) with **psycopg-binary 3.3.9** | psycopg 3.3.9 with the system libpq (L2 below) | PROPOSED |
| libpq | The libpq bundled in psycopg-binary 3.3.9, **required ≥ 17** and asserted at service start (L1) | Debian 13 `libpq5 17.12-0+deb13u1` in the container (L2) | PROPOSED; bundled version **NOT VERIFIED** |
| Container base image | **`python:3.14.10-slim-trixie`**, pinned by full digest at implementation time (observed 2026-11-27, digest prefix `sha256:f57c4c23b985d95d…`) | `python:3.13.18-slim-trixie` (observed prefix `sha256:168d3a5d10f2152f…`) | PROPOSED |
| Authentication protocol | **OpenID Connect authorization code flow with PKCE S256** (principal plan) | Local passkey / WebAuthn (separate contract, not assessed) | Protocol PROPOSED; **provider UNSELECTED** |
| OIDC client library | **Authlib 1.9.10** (2026-11-20) with joserfc 1.8.0 and cryptography 50.0.2 | joserfc directly with a hand-written client flow | PROPOSED; framework-integration documentation **NOT VERIFIED** (see §3) |
| Session handling | **Server-side opaque sessions held in the read service's memory** (single-instance pilot) | A session table in a new schema written by a separate session-writer principal (needs its own migration and write principal) | PROPOSED |
| Service-to-service authentication | **S2S-A:** a 32-byte random bearer secret, runtime-mounted in the UI server and the service, compared in constant time, internal network only | **S2S-B:** mutual TLS with a local certificate authority (couples to the TLS decision of SUS-1 r2 §13) | PROPOSED |
| PostgreSQL server | Existing foundation: PostgreSQL 16 (migration `001_identity.sql` header; 16.16 current, supported until 2028-11) | — | Live server **NOT REVALIDATED** |

## 2. Exact-release evidence

| Release | Published (UTC) | `requires-python` | Python classifiers | Declared runtime dependencies | Notes |
|---|---|---|---|---|---|
| FastAPI 0.165.0 | 2026-11-18T19:15 | `>=3.11` | 3.11–3.15 | starlette>=1.6.0, anyio>=4.1.0, pydantic>=2.9.0, typing-extensions>=4.8.0, typing-inspection>=0.4.2, annotated-doc>=0.0.2, **opentelemetry-api>=1.44.0** | Release note: "Add configurable form parsing limits" |
| FastAPI 0.164.0 | 2026-11-18T13:09 | `>=3.11` | — | — | Release note (verbatim): "Add configurable request body size limits" — **verified**, replaces the earlier † claim |
| FastAPI 0.162.6 | 2026-11-13 (release page) | — | — | — | Release note: "Drop support for Python 3.10" (Breaking Changes) — **verified** |
| FastAPI 0.162.7 | 2026-11-13 (release page) | — | — | — | Release note: "Fix async yield dependency cleanup on cancellation" — **verified** |
| Starlette 1.10.0 | 2026-10-24 | `>=3.11` | 3.11–3.15 | anyio<5,>=4.0.0 | — |
| Pydantic 2.14.4 | 2026-11-19 | `>=3.10` | 3.10–3.15 | pydantic-core==2.50.5, annotated-types>=0.6.0, typing-extensions>=4.16.0, typing-inspection>=0.4.4 | — |
| pydantic-core 2.50.5 | 2026-11-19 | `>=3.10` | 3.10–3.14 | — | Wheels present for cp313 and cp314, `win_amd64` and manylinux |
| Uvicorn 0.54.0 | 2026-09-25 | `>=3.10` | — | click>=7.0, h11>=0.8 (0.55.0 metadata) | 0.55.0 published 2026-11-28; not evaluated |
| psycopg 3.3.9 | 2026-11-12 | `>=3.10` | 3.10–3.15 | typing-extensions (py<3.13), tzdata (Windows) | — |
| psycopg-binary 3.3.9 | 2026-11-12 | `>=3.10` | 3.10–3.15 | — | Wheels present for cp313 and cp314, `win_amd64` and manylinux |
| Authlib 1.9.10 | 2026-11-20 | `>=3.10` | 3.10–3.14 | cryptography>=45.0.1, joserfc>=1.6.8 | Python 3.15 not yet in its classifiers |
| joserfc 1.8.0 | 2026-11-03 | `>=3.11` | 3.11–3.15 | cryptography>=45.0.1 | — |
| cryptography 50.0.2 | 2026-09-30 | `>=3.9` (excl. 3.9.0/3.9.1) | 3.9–3.15 | cffi>=2.0.0 | abi3 wheels for manylinux |
| anyio 4.16.0 | 2026-11-01 | `>=3.10` | 3.10–3.15 | idna>=2.8 | — |
| CPython 3.14.10 / 3.13.18 / 3.11.18 | 2026-10-25 | — | — | — | Developer guide: 3.15 bugfix (EOL 2031-10), 3.14 bugfix (2030-10), 3.13 security (2029-10), 3.12 security (2028-10), 3.11 security (2027-10) |
| Debian 13 `libpq5` | — | — | — | — | `17.12-0+deb13u1` (trixie); Debian 12 ships 15.20 |
| PostgreSQL | — | — | — | — | 19.0 released 2026-11-19; 16 supported to 2028-11-09; 17 to 2029-11-08 |

## 3. Compatibility and limitation assessment

| Check | Finding | Consequence |
|---|---|---|
| Supported Python | Every candidate supports 3.13 and 3.14; FastAPI, Starlette and joserfc require ≥ 3.11; pydantic-core and Authlib classifiers stop at 3.14 | 3.14.10 is the newest line all candidates support. **The observed Windows development host Python 3.11.9 (2026-11-17 record) is an outdated patch of a security-only branch** and does not match the candidate; installing a pinned interpreter is a separate Owner-authorized action |
| Dependency constraints | No conflict among the candidates' declared ranges (FastAPI's floors are met by Starlette 1.10.0, Pydantic 2.14.4, anyio 4.16.0) | A future lock file pins the whole resolved set, including transitive packages; FastAPI's guidance not to pin Starlette separately is satisfied by pinning it only through the lock |
| New mandatory dependency | FastAPI 0.165.0 declares `opentelemetry-api>=1.44.0` as a runtime dependency (not an extra) | The API package alone emits nothing, but the contract must forbid installing any OpenTelemetry SDK or exporter and setting `OTEL_*` exporter variables; a test asserts no telemetry egress (U03-T21). If unacceptable, FastAPI 0.163.x is the fallback, which loses the 0.164.0 body limits (the service enforces its own cap regardless) |
| Maintenance and security | FastAPI ships several releases a month; uvicorn released on the evaluation day | Pin exact versions; re-verify every pin, release note and advisory at implementation-authorization time; an upgrade is its own reviewed change. No security advisory was reviewed in this session: **advisory status NOT VERIFIED** |
| Windows development | Binary wheels exist for `win_amd64`. psycopg documentation: "On Windows, Psycopg is not compatible with the default ProactorEventLoop. Please use a different loop, for instance the SelectorEventLoop." | The service must run a selector event loop on Windows, set explicitly and tested (U03-T22) |
| Linux container | manylinux wheels exist; `python:3.14.10-slim-trixie` is Debian 13 with `libpq5` 17.12 available | Digest pin at implementation time; non-root, read-only root filesystem (SUS-1 r2 §13) |
| libpq version | psycopg's install page: "the libpq version included in the binary packages depends on the version available on the runners"; the news page records "Bump libpq to 17" and later PostgreSQL 18 libpq support. The exact libpq inside psycopg-binary 3.3.9 is **NOT VERIFIED** without an install | L1: assert `psycopg.pq.version() >= 170000` at start-up and fail closed; L2: use the system `libpq5` 17.12 in the container. `cancel_safe()` is non-blocking only with libpq ≥ 17 |
| Cancellation | psycopg: on `CancelledError` it asks the server to cancel, but cancelling the task "does not guarantee that the operation will not complete"; `cancel_safe(timeout=…)` since 3.2. FastAPI 0.162.7 fixed async-yield dependency cleanup on cancellation (verified; a similar 0.162.5 entry from the earlier summary is **not** re-verified) | Deadlines are enforced by server-side `statement_timeout`/`lock_timeout` per transaction plus `cancel_safe` with ≤ 1000 ms, and the connection is **discarded** on any uncertainty (principal plan) |
| Transactions | psycopg connection attributes `read_only` and `isolation_level` can only change outside an active transaction | Each read uses a fresh dedicated connection: set READ COMMITTED READ ONLY, `SET LOCAL statement_timeout`, `lock_timeout`, `idle_in_transaction_session_timeout` and `row_security=on`, then roll back and close |
| Validation limits | Pydantic: duplicate JSON keys keep the last value (no reject option); `extra` defaults to `'ignore'`; `allow_inf_nan` defaults to `True`; date and time types accept strings even in strict mode; no nesting limit stated | A strict pre-parse layer is mandatory (U03 contract §6): raw byte cap, bounded depth and node pre-scan, duplicate-key and non-finite rejection, then Pydantic with `strict=True, extra='forbid', allow_inf_nan=False`, and explicit timestamp grammar checks |
| Body limits | FastAPI 0.164.0 adds configurable body limits (verified) | Used as an additional layer; the normative 8192-byte cap is enforced by the service's own admission before the body is fully read, and tested at cap−1/cap/cap+1 |
| ASGI server limits | Uvicorn's settings page could not be reached in this session (name resolution failure) | Uvicorn's own concurrency, keep-alive and header-size options are **NOT VERIFIED**; no contract requirement relies on them |
| OIDC library | Authlib's documentation pages for its Starlette/FastAPI client returned 404 at the URLs tried | Authlib's framework integration is **NOT VERIFIED**; the contract requires only its protocol primitives (authorization URL, PKCE, token exchange, JWT validation via joserfc), each to be verified against the pinned release before acceptance |
| Proxy headers | Not assessed for the ASGI server | The service is not browser-facing; it trusts no forwarded headers at all (SUS-1 r2 §13) |

## 4. Choices that remain unresolved

| ID | Choice | Alternatives | Why it cannot be settled here |
|---|---|---|---|
| ST-D1 | Python line | 3.14.10 (recommended) or 3.13.18 | Owner preference between the newer bugfix line and the older security-only line |
| ST-D2 | Identity provider / proof profile | External hosted OIDC provider (needs an account and controlled egress); self-hosted OIDC provider (new infrastructure component); local passkey / WebAuthn (no external provider; separate contract) | Requires an Owner preference and, for the first two, an account or infrastructure decision |
| ST-D3 | libpq source | L1 bundled with assertion, or L2 system `libpq5` | L1's bundled version is unverified until an authorized install |
| ST-D4 | Service-to-service authentication | S2S-A bearer secret (recommended for the single-host pilot) or S2S-B mutual TLS | Depends on the TLS and certificate-trust decision of SUS-1 r2 §13 |
| ST-D5 | Session store | In-memory (recommended) or a session table with a separate write principal | The table needs a migration and a write principal; in-memory ends all sessions on restart (fail-safe) and blocks multi-instance |
| ST-D6 | OpenTelemetry API dependency | Accept with the no-SDK/no-exporter rule, or fall back to FastAPI 0.163.x | Owner tolerance for a mandatory telemetry API package |
| ST-D7 | Uvicorn 0.55.0 | Re-evaluate at selection time | Published on the evaluation day |

## 5. Acceptance of this ADR

Acceptance would bind the exact versions above (or the Owner's alternatives) as the U03 implementation stack. It would not install anything; installation, a lock file and a container build are part of the separately authorized U03 implementation task. Every pin must be re-verified against its release page and security advisories when that task is authorized.

**Exact wording template — NOT an answer:**

> Contract: POST30-STACK-ADR-1 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Choices: ST-D1 <…>, ST-D2 <…>, ST-D3 <…>, ST-D4 <…>, ST-D5 <…>, ST-D6 <…>, ST-D7 <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.
