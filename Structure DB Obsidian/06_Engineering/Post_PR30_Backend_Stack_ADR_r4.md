---
id: POST30-STACK-ADR-1
revision: 4
supersedes_candidate: "POST30-STACK-ADR-1 revision 3, SHA-256 8b9ea19ec6e4415781edcb41e53f66c3124014b5dabd9a832a7d0d9eda2d70d3 (file Post_PR30_Backend_Stack_ADR_r3.md, kept unchanged); revision 2, SHA-256 ed089af50b063351ab12e2f729015f8c8bfe82b162aa56bf686cdf2f08f7a3a1 (file Post_PR30_Backend_Stack_ADR_r2.md, kept unchanged); revision 1, SHA-256 150201b74f1f37d3671630e0d5e411cdd835209570e03eb4234a4cbf5ec8bb23 (file Post_PR30_Backend_Stack_ADR.md, kept unchanged)"
project: DoomParfum By TK
type: adr_proposal
status: proposed
owner: human-owner
updated: 2026-12-01
timezone: Asia/Bangkok
tags: [doomparfum, application, backend, fastapi, keycloak, oidc, adr, s4-review, s5-review, public-safe]
source_of_truth: "../../README.md"
---

# Pinned backend, authentication, driver and identity-provider ADR — POST30-STACK-ADR-1, revision 4 (PROPOSED)

> [!WARNING]
> **PROPOSED — candidate pins and an evaluation only.** Revision 4 is the DPT-PLAN-011 S6 targeted correction of the **S5 delta review** (Codex, 2026-11-30, report SHA-256 `57599f2fb9971c997e6f121a0a469b865d977f7cf24c4b171a60109ff42bb7ef`, verified by the S6 author; verdict for revision 3: **CONDITIONAL**). It changes only delta finding **8**: two advisories that apply to retained pins (AnyIO GHSA-g36m-r6gw-cj73, no patched release; CPython CVE-2026-119170, OpenSSL FIPS mode only), each kept under an explicit condition; the stale §4.8 transaction figure and lock wording; and reference updates. **No pin changes** (direction D-STACK: retain unless a newly verified applicable advisory requires a replacement recommendation; neither advisory does, under the stated conditions). Every pin is still re-verified at implementation authorization (B-2). **Operational / implementation authorization: NONE.**
>
> *(S6f: S6 formal pass, 2026-12-01.)* The Owner's formal S6 instruction arrived after a **pre-instruction draft** of this revision had been committed locally (commit `ca287ce`, never pushed or reviewed). This text completes that draft: both advisories are now verified at their **primary** sources (§3A), the AnyIO prohibited path and its B-2 scan are exact, and the outcome if exclusion cannot be proven is stated (§4.6, §8). Pins are unchanged, and H1 stays conditional on B-3. The changes are listed in §9's S6 formal map.

Revision 1 prepared in DPT-PLAN-011 S3 by Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`; revisions 2 (S4) and 3 (S5, 2026-11-30) by Claude Code session `86cba1eb-7cc4-47c1-bf7a-a9a643838b9f`; revision 4 (S6, 2026-12-01) by Claude Code session `829b0cf5-24d6-49b7-8493-202f117714f6`. Evidence in §3 is revision 2's (retrieved 2026-11-30 between 07:40 and 08:27 UTC) except the two revision 4 advisory entries, checked by the S6 author on 2026-12-01 as stated in §3A. Companion documents: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r5]] (SUS-1 revision 5), [[Post_PR30_U03_Application_Principal_Contract_r4]] (U03 contract revision 4), [[Post_PR30_Principal_and_Authorization_Plan]], [[Post_PR30_First_Readonly_Web_Slice_ADR]].

## 1. Owner directions and their state

Three states are kept separate throughout: **direction** (recorded), **exact-contract acceptance** (not given), **operational authorization** (NONE).

| ID | Owner direction (2026-11-30) | This revision's exact recommendation | Exact acceptance | Operational authorization |
|---|---|---|---|---|
| ST-D1 | CPython 3.14.10 | CPython **3.14.10** (§3) | Not given | NONE |
| ST-D2 | Self-hosted OIDC; evaluate Keycloak | Keycloak **26.8.2**, image digest in §7.1; configuration decisions KC-D1 to KC-D7 | Not given | NONE |
| ST-D3 | L2: system libpq ≥ 17 in the Linux container | Debian 13 `libpq5 17.12-0+deb13u1` with the pure-Python psycopg implementation (§4.2); Windows native: decision ST-D3W (§4.5) | Not given | NONE |
| ST-D4 | S2S-A: runtime-mounted random bearer credential over a protected internal channel | *(r3)* Direction **P1** recorded (D-S2S): server-authenticated TLS on the UI → service hop plus the S2S-A bearer; no plaintext fallback (§4.7) | Not given | NONE |
| ST-D5 | In-memory, single authoritative service instance | Exactly one service process; restart ends every session and transaction (§4.8) | Not given | NONE |
| ST-D6 | Keep the mandatory OpenTelemetry API only | `opentelemetry-api` **exactly 1.45.2** (patched), FastAPI native telemetry disabled explicitly (§4.3) | Not given | NONE |
| ST-D7 | Evaluate Uvicorn 0.54.0 and 0.55.0 | Uvicorn **0.54.0** (§4.4) | Not given | NONE |
| ST-D3W *(r3)* | **W1**: Linux container-only backend runtime; Windows stays the development host through Docker Desktop (S5) | W1 (§4.5) | Not given | NONE |
| ST-D8 *(r3)* | **H1** preferred: hardened standard-library `urllib`, conditional on an enforceable deadline and bounded worker resources (S5) | H1 under the §4.6 contract; H1a evaluated only if H1 is BLOCKED | Not given | NONE |
| KC-D1/3/4 *(r3)* | Retain Keycloak 26.8.2 and its recorded digest (re-verified); confidential client, `client_secret_basic`, authorization-code flow, PKCE S256, one exact callback, RS256 only, refresh tokens off; patch obligation retained for review (S5) | §7.7 | Not given | NONE |

## 2. Recommended candidate set (revision 2)

Recommendation codes: **RETAIN** (revision 1 candidate kept), **REPLACE** (changed, with reason), **BLOCKED** (cannot be used as is), **NOT VERIFIED** (evidence missing).

| Component | Revision 1 candidate | Revision 2 recommendation | Code |
|---|---|---|---|
| Python runtime | CPython 3.14.10 | CPython 3.14.10 | RETAIN |
| Web framework | FastAPI 0.165.0 | FastAPI 0.165.0, native telemetry disabled (§4.3) | RETAIN |
| ASGI toolkit (transitive) | Starlette 1.10.0 | Starlette 1.10.0, through the lock only | RETAIN |
| Validation | Pydantic 2.14.4 + pydantic-core 2.50.5 | Same | RETAIN |
| ASGI server | Uvicorn 0.54.0 (0.55.0 not evaluated) | Uvicorn 0.54.0, `h11` protocol, one worker, no extras (§4.4) | RETAIN |
| PostgreSQL driver | psycopg 3.3.9 + psycopg-binary 3.3.9 | psycopg 3.3.9, **pure-Python implementation** with the system libpq; no `binary` or `c` extra in the Linux runtime | REPLACE (binary package removed under ST-D3 L2) |
| libpq | Bundled in psycopg-binary (L1) or Debian `libpq5` (L2) | Debian 13 `libpq5 17.12-0+deb13u1` (L2) | REPLACE (L2 per direction) |
| OIDC library | Authlib 1.9.10 + joserfc 1.8.0 + cryptography 50.0.2 | Same, for primitives only; every §4B rule of SUS-1 r5 enforced by the service (§4.6) | RETAIN |
| OIDC back-channel HTTP client | Not identified in revision 1 | *(r3)* Direction **H1**: standard-library `urllib.request` with a hardened opener, **conditional** on the §4.6 deadline and worker-resource contract; if not demonstrable, H1 is BLOCKED and H1a is evaluated | NEW decision → direction recorded |
| Async runtime | anyio 4.16.0 | Same | RETAIN |
| Telemetry API | `opentelemetry-api>=1.44.0` (FastAPI floor) | **Exactly 1.45.2**; a lock resolving anything lower is BLOCKED (§3A) | REPLACE (security pin) |
| Container base | `python:3.14.10-slim-trixie` | Same, by index digest `sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604` (tag last pushed 2026-11-27T23:08Z) | RETAIN |
| Session handling | In-memory, single instance | Same (ST-D5) | RETAIN |
| Service-to-service | S2S-A (recommended) or S2S-B mTLS | *(r3)* Direction **P1**: S2S-A bearer inside server-authenticated TLS; no plaintext fallback | RETAIN + direction |
| Identity provider | UNSELECTED | Keycloak 26.8.2 (§7) | NEW candidate |
| Keycloak database | — | Dedicated PostgreSQL instance (KC-D2, §7.4) | NEW candidate |
| DoomParfum PostgreSQL | PostgreSQL 16 (live NOT REVALIDATED) | Major 16 retained; **minimum 16.16** required; the last recorded local server is **16.15** (§4.9) | **BLOCKED** for provisioning and live integration until upgraded and revalidated under separate authorization |

## 3. Exact-release evidence

Published dates are the earliest file upload time on PyPI (UTC) unless noted. "Advisories" lists the exact-version result of OSV and of the GitHub Advisory Database (GHSA DB) and the PyPI `vulnerabilities` field; "none applicable" means **no published advisory affecting this exact version was found in those sources on 2026-11-30**, not that the release has no vulnerabilities.

| Component | Exact version | Published | Source | Runtime compatibility | Declared constraints | Advisories (exact version) | Patched-version note | Unresolved transitive | Code |
|---|---|---|---|---|---|---|---|---|---|
| CPython | 3.14.10 | 2026-10-25 (python.org) | python.org release API; release-cycle data | 3.14 **bugfix**, end of life 2030-10; newest 3.14 release at retrieval | — | No exact-version feed checked for CPython: python/cpython repository advisories API returned none; no PSF announcement list checked in revision 2 (*(S6f)* the PSF security-announce record of CVE-2026-119170 was read in the S6 formal pass, §3A) *(r4)* **CVE-2026-119170** (disclosed 2026-11-06): a `hashlib` regression in 3.14.10 only stops FIPS enforcement of hash algorithms when OpenSSL runs in FIPS mode; other configurations are unaffected (§3A) | No later 3.14 release exists | — | RETAIN, conditional: B-2 must verify that the image's OpenSSL is **not** in FIPS mode; if FIPS mode is ever required, a verified fixed Python build or a separately reviewed pin is needed first; CPython advisory coverage otherwise remains limited (§3A) |
| FastAPI | 0.165.0 | 2026-11-18T19:15Z | pypi.org/project/fastapi/0.165.0 | `>=3.11`; classifiers 3.11–3.15 | starlette≥1.6.0, anyio≥4.1.0, pydantic≥2.9.0, typing-extensions≥4.8.0, typing-inspection≥0.4.2, annotated-doc≥0.0.2, opentelemetry-api≥1.44.0 | None applicable (3 historical, all fixed ≤ 0.109.1) | — | The OTel floor admits vulnerable versions (§3A) | RETAIN |
| Starlette | 1.10.0 | 2026-10-24T15:04Z | pypi | `>=3.11`; 3.11–3.15 | anyio<5,≥4.0.0 | None applicable (20 historical, latest fixed 0.49.1) | — | — | RETAIN |
| Pydantic | 2.14.4 | 2026-11-19T12:57Z | pypi | `>=3.10`; 3.10–3.15 | pydantic-core==2.50.5, annotated-types≥0.6.0, typing-extensions≥4.16.0, typing-inspection≥0.4.4 | None applicable (4 historical, fixed ≤ 2.4.0) | — | — | RETAIN |
| pydantic-core | 2.50.5 | 2026-11-19T12:53Z | pypi | `>=3.10`; 3.10–3.14 | typing-extensions≥4.16.0 | None found (no history) | — | — | RETAIN |
| Uvicorn | 0.54.0 | 2026-09-25T06:52Z | pypi; GitHub release `0.54.0` | `>=3.10`; 3.10–3.14 | click≥7.0, h11≥0.8 | None applicable (4 historical, fixed 0.11.7) | — | h11 must resolve to ≥ 0.16.0 (h11 advisory GHSA-vqfr-h8mv-ghfj fixed in 0.16.0) | RETAIN (recommended) |
| Uvicorn | 0.55.0 | 2026-11-28T13:03Z | pypi; GitHub release `0.55.0` | `>=3.11`; 3.11–3.15 | click≥7.0, h11≥0.8 | None applicable | — | As above | Not recommended (§4.4) |
| psycopg | 3.3.9 | 2026-11-12T08:58Z | pypi; psycopg news | `>=3.10`; 3.10–3.15 | typing-extensions (py<3.13), tzdata (Windows) | None found | — | Needs a libpq ≥ 17 shared library on the system (L2) | RETAIN (pure Python) |
| psycopg-binary | 3.3.9 | 2026-11-12T08:58Z | pypi | wheels incl. `win_amd64`, manylinux | — | None found | Bundled libpq version **NOT VERIFIED**; last documented Windows bump is libpq 16.4 (psycopg 3.2.4) | — | REPLACE in Linux runtime; Windows use per ST-D3W |
| System libpq | Debian 13 `libpq5 17.12-0+deb13u1` | Debian trixie (PostgreSQL 17.12 released 2026-11-12 with 16.16) | packages.debian.org, security-tracker.debian.org | trixie = the base image's distribution | — | Debian tracker lists the 2026 PostgreSQL CVEs as resolved in this version; 17.12 is the current 17 minor | libpq client CVEs (e.g. CVE-2026-6477, fixed 17.10) are fixed | — | RETAIN (L2) |
| Authlib | 1.9.10 | 2026-11-20T09:31Z | pypi; tag `v1.9.10` source | `>=3.10`; 3.10–3.14 | cryptography≥45.0.1, joserfc≥1.6.8 | None applicable (40 historical, latest fixed 1.9.1) | — | Its httpx client integration needs `httpx`, which is not a declared dependency (§4.6) | RETAIN (primitives only) |
| joserfc | 1.8.0 | 2026-11-03T10:45Z | pypi; tag `1.8.0` source | `>=3.11`; 3.11–3.15 | cryptography≥45.0.1 | None applicable (10 historical, latest fixed 1.7.6) | — | — | RETAIN |
| cryptography | 50.0.2 | 2026-09-30T14:43Z | pypi | `>=3.9` (excl. 3.9.0/3.9.1); abi3 wheels | cffi≥2.0.0 | None applicable (42 historical, latest fixed 50.0.0) | — | cffi 2.1.1 → pycparser 3.12 | RETAIN |
| anyio | 4.16.0 | 2026-11-01T11:20Z | pypi | `>=3.10`; 3.10–3.15 | idna≥2.8 | *(r4)* **GHSA-g36m-r6gw-cj73** (published 2026-11-19; High, CVSS 3.1 7.5; affected `>= 4.5.0, <= 4.16.0`; patched versions: **none**): `anyio.run_process()` and `anyio.open_process()` run a single `os.PathLike` command through the shell (command injection). Revision 2 recorded "None applicable (6 historical, latest fixed 4.14.2)"; its exact-version queries did not return this advisory (§3A) | No fixed release | — | RETAIN WITH EXCLUSION (§4.6): the subprocess path is outside the accepted service and dependency usage, verified at B-2 |
| opentelemetry-api | 1.45.2 | 2026-10-29T17:29Z | pypi | `>=3.10` | typing-extensions≥4.5.0 | None applicable at 1.45.2. **1.44.0 is affected** by GHSA-xcq7-p3pf-p88h (unbounded `tracestate` parsing, fixed 1.45.1) and GHSA-mf5v-w3w3-f6cg (quadratic `traceparent` parsing, fixed 1.45.2) | Patched in 1.45.2 | — | RETAIN at exactly 1.45.2 |
| Transitive set | annotated-doc 0.0.7; annotated-types 0.8.0; typing-extensions 4.16.0; typing-inspection 0.4.5; idna 3.20; click 8.5.1; h11 0.16.0; cffi 2.1.1; pycparser 3.12; tzdata 2026.6 (Windows only) | 2025-04-24 to 2026-11-18 | pypi | All allow 3.14 | — | None applicable for any exact version (OSV and GHSA DB) | idna 3.20 includes the 2026 fix (3.15); h11 0.16.0 includes its fix | — | RETAIN as lock candidates |
| Container base | `python:3.14.10-slim-trixie` index digest `sha256:f57c4c23…0a604` | Tag last pushed 2026-11-27T23:08Z | Docker Hub tag API | Multi-architecture (incl. amd64, arm64) | — | OS packages inside the image **NOT SCANNED** (no image pulled) | Tags are re-pushed when Debian updates | — | RETAIN; advisory status **NOT VERIFIED** |
| Keycloak | 26.8.2 | 2026-11-05T16:00Z (GitHub release) | GitHub releases; keycloak.org guides; tag-pinned source | Official image runs OpenJDK 21 (26.8 release notes) | PostgreSQL 14.x–18.x supported, 18 tested (database guide) | None applicable (§7.1) | Current patch of the only maintained stream | Embedded Java dependencies not enumerated | RETAIN as candidate (KC-D1) |
| Keycloak image | `quay.io/keycloak/keycloak:26.8.2` manifest-list digest `sha256:7e66a96e4739239070aeaf72e4c5decf0f7f682cfc725b9f7ea2b336eaba38b3` | Tag last modified 2026-11-19T07:42Z (after the release: a rebuild) | quay.io tag API | — | — | OS packages and Java libraries inside **NOT SCANNED** | `26.8` and `latest` pointed to the same digest at retrieval | — | Candidate; advisory status of image contents **NOT VERIFIED** |
| PostgreSQL (DoomParfum) | 16.16 minimum | 16.16 released 2026-11-12; 16 supported to 2028-11-09 | postgresql.org versioning, security, release notes | — | — | 16.15 is affected by the CVEs fixed in 16.16, including CVE-2026-120154 (`INSERT … ON CONFLICT` reads rows despite row security), CVE-2026-116327 (security-barrier analysis exposes hidden values), CVE-2026-116311 (`DROP OWNED` can remove restrictive policies), CVE-2026-116316 (security-restricted operations create types in `pg_temp`) and several authenticated code-execution issues | Fixed in 16.16 | — | **BLOCKED** at 16.15; requires ≥ 16.16 |
| PostgreSQL image (disposable tests, Keycloak DB candidate) | `postgres:16.16-trixie` digest `sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` | Last pushed 2026-11-26T22:07Z | Docker Hub | — | — | Image contents **NOT SCANNED** | Alternatives observed: `17.12-trixie` `sha256:97fb5337…a1a9`, `18.7-trixie` `sha256:64c8b0d3…9328` | — | Candidate |

### 3A. Advisory-check method, coverage and limits

- **Sources and coverage.** For every Python package and exact version above: OSV `/v1/query` (which aggregates the PyPA advisory database and GitHub-reviewed advisories), the GHSA DB REST API, and PyPI's `vulnerabilities` field. For Keycloak: the keycloak/keycloak repository security advisories (all published, most recent 2026-11-19), OSV `Maven` queries for nine `org.keycloak` artifacts at 26.8.2, 26.8.1 and 26.7.5, the GHSA DB for four artifacts at 26.8.2, and the 26.8.1 and 26.8.2 release notes' security-fix lists. For PostgreSQL: the postgresql.org security page (every 2026 entry affecting 16) and the Debian security tracker for `postgresql-17`.
- **Positive controls (the method detects advisories):** GHSA DB returned GHSA-mf5v-w3w3-f6cg and GHSA-xcq7-p3pf-p88h for `opentelemetry-api@1.44.0`, and GHSA-4gv3-mc9p-5wqc for `org.keycloak:keycloak-services@26.7.1`.
- **Resolved data artefact:** OSV reports GHSA-jgwc-jh89-rpgq (Keycloak proxy-header denial of service) for `keycloak-quarkus-server` 26.8.2 because one of its OSV ranges has no fixed event. The source advisory's ranges are `< 24.0.9` and `>= 25.0.0, < 26.0.6` (patched 26.0.6); the GHSA DB does not list 26.8.2. Classified **not applicable**, recorded rather than dropped.
- **Not covered (NOT VERIFIED):** operating-system packages and Java libraries inside the Python, Keycloak and PostgreSQL images (no image was pulled or scanned); CPython beyond the release list and repository advisories; advisories published after 2026-11-30T08:27Z. **Runtime compatibility was not tested for any component.** Every pin must be re-verified at implementation authorization (recorded as B-2 in the register's consolidated list).
- **Interpretation.** No candidate has an applicable unresolved advisory in the checked sources, with two exceptions that change the recommendation: `opentelemetry-api` must be exactly 1.45.2 (anything FastAPI's floor would otherwise allow below it is BLOCKED), and the DoomParfum PostgreSQL server must be ≥ 16.16.
- *(r4)* **Advisories found after revision 2's retrieval (S5 delta review; checked by the S6 author on 2026-12-01).** (1) AnyIO **GHSA-g36m-r6gw-cj73**: the advisory page on the agronholm/anyio repository was read directly: title "AnyIO runs a single `PathLike` command through the shell, so an untrusted path component is command injection", affected `>= 4.5.0, <= 4.16.0`, patched versions "None", severity High (CVSS 3.1 7.5), CWE-78, no CVE, published 2026-11-19; affected mechanism `run_process()` / `open_process()` with a single `os.PathLike` command (asyncio backend: `loop.subprocess_shell()`; Trio backend: `shell=True`). A standard web search did not surface it; revision 2's OSV, GHSA DB and PyPI exact-version queries at 08:27Z on 2026-11-30 also did not return it (the cause was not determined). (2) CPython **CVE-2026-119170**: corroborated through secondary trackers (oss-security list, Debian tracker, OpenCVE and others): a `hashlib` FIPS-enforcement regression in 3.14.10 only, affecting only OpenSSL FIPS mode; severity differs between sources and the primary CVE record was not read. Neither advisory changes a pin under the conditions in §3 and §4.6; both are re-verified at B-2.
- *(S6f: primary-source verification, 2026-12-01, S6 formal pass)* Both advisories were re-read **at their primary upstream sources**, fetched into a local index and queried. This supersedes the secondary corroboration in the bullet above. (1) **AnyIO GHSA-g36m-r6gw-cj73** (`github.com/agronholm/anyio/security/advisories/GHSA-g36m-r6gw-cj73`, loaded): published by the maintainer on 2026-11-19; High; `CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H`; CWE-78; "No known CVE"; patched versions "None". It affects "all versions that support a `PathLike` command (since 4.5.0), including the latest release `4.16.0`" and `master` at `b8eb6ef`. The mechanism is exactly a **single** `os.PathLike` command passed to `run_process()` or `open_process()`: the asyncio backend calls `os.fspath()` and then `loop.subprocess_shell()`, and the Trio backend passes it with `shell=True`. No workaround is stated. Thread offload (`to_thread`) is not mentioned. (2) **CPython CVE-2026-119170**: the Python Software Foundation security-announce list (`mail.python.org/archives/list/security-announce@python.org`, thread "[CVE-2026-119170] Regression in FIPS enforcement of hash algorithms affecting only Python 3.14.10", posted 2026-11-06, loaded) says: "There is a HIGH severity vulnerability affecting CPython … Only users that are using OpenSSL in FIPS mode are affected. Only Python 3.14.10 is affected, all other Python versions are unaffected." It names fix pull request python/cpython#160984. The CVE.org record page needs JavaScript and returned no content to the fetch: **NOT LOADED**. A released fixed 3.14 build was **NOT CHECKED** in this pass. Result: the applicability statements of §3 and §4.6 stand, now on primary evidence. Severity is HIGH per the PSF announcement.
- *(r4)* **Interpretation update.** Four conditions now shape the recommendation: `opentelemetry-api` exactly 1.45.2; the DoomParfum PostgreSQL server ≥ 16.16; the AnyIO subprocess exclusion (§4.6); and a non-FIPS OpenSSL mode for CPython 3.14.10 (verified at B-2).

## 4. Compatibility findings

### 4.1 Candidate dependency closure (derived from declared metadata; **not** a lock file)

For CPython 3.14 on Linux, the declared requirements of the candidates are satisfied by exactly these 20 distributions: annotated-doc 0.0.7, annotated-types 0.8.0, anyio 4.16.0, authlib 1.9.10, cffi 2.1.1, click 8.5.1, cryptography 50.0.2, fastapi 0.165.0, h11 0.16.0, idna 3.20, joserfc 1.8.0, opentelemetry-api 1.45.2, psycopg 3.3.9, pycparser 3.12, pydantic 2.14.4, pydantic-core 2.50.5, starlette 1.10.0, typing-extensions 4.16.0, typing-inspection 0.4.5, uvicorn 0.54.0. Markers that do not apply on 3.14: `exceptiongroup` (< 3.11), the `typing-extensions` markers of Starlette, cryptography and psycopg (< 3.11 / < 3.13; typing-extensions is still required by Pydantic). On Windows, psycopg adds `tzdata` 2026.6. This list was derived by hand from each release's metadata; **no resolver was run and no lock file exists**. The implementation task must produce a hash-pinned lock (`--require-hashes`, `--no-deps` install from it) and compare it with this list; any difference is reviewed, never silently accepted.

### 4.2 libpq route L2 (exact future installation method; not executed)

1. Base: `python:3.14.10-slim-trixie@sha256:f57c4c23…0a604` (index digest, re-verified at implementation).
2. Install the shared library only: `apt-get install --no-install-recommends libpq5=17.12-0+deb13u1` from Debian trixie (with `trixie-security`), with no `-dev` package and no compiler in the runtime image. For a reproducible rebuild, the apt sources point at a fixed `snapshot.debian.org` timestamp recorded with the build, because superseded versions leave the normal mirrors after a security update.
3. Install `psycopg==3.3.9` without extras from the hash-pinned lock; set `PSYCOPG_IMPL=python` so that import **fails** if the pure-Python implementation over the system libpq is not the one in use (psycopg installation guide).
4. At start-up, fail closed unless `psycopg.pq.__impl__ == "python"` and `psycopg.pq.version() >= 170000` (U03-T23); libpq ≥ 17 is what makes `cancel_safe()` non-blocking (psycopg 3.2.1 notes) and is required by a psycopg 3.3.6 fix.
5. Alternative not recommended: `psycopg[c]` built from source against `libpq-dev` 17.12 in a separate build stage (faster, but adds a compiler stage and build-time dependencies). The pure-Python implementation's lower speed is not material for a single-owner pilot.

### 4.3 OpenTelemetry API (ST-D6)

- FastAPI 0.165.0 ships native telemetry (`fastapi/telemetry/`). Its configuration defaults to tracing, metrics and logs **on** (`fastapi/applications.py` lines 1040–1052), but `NativeTelemetry.enabled()` is true only when a provider is passed or a non-default global provider is installed (`fastapi/telemetry/_asgi.py` lines 174–198). With the API package alone, the global providers stay the default proxies, the middleware is bypassed (`applications.py` lines 1219–1225), and `propagate.extract()` on incoming headers (`_asgi.py` line 299) is never reached. Environment auto-configuration runs only with `FASTAPI_OTEL_AUTO_CONFIGURE=true` or `auto_configure=True` (`fastapi/telemetry/_runtime.py` lines 91–98), and then imports the OpenTelemetry SDK and OTLP exporters.
- **Contract (candidate):** construct the application with `telemetry={"tracing": False, "metrics": False, "logs": False, "auto_configure": False}`; install no OpenTelemetry SDK, exporter or instrumentation package; start-up fails if `FASTAPI_OTEL_AUTO_CONFIGURE` or any `OTEL_*` variable is set, or if `opentelemetry.sdk` is importable; pin `opentelemetry-api==1.45.2`. Even though the 2026 parsing advisories are not reachable in this configuration, the pin removes them from the dependency graph (U03-T21 amended).
- Fallback if the Owner rejects any telemetry package: FastAPI 0.163.x, which loses the 0.164.0 body-limit feature (the service enforces its own caps regardless). Not recommended.

### 4.4 Uvicorn 0.54.0 versus 0.55.0 (ST-D7)

| Aspect | 0.54.0 | 0.55.0 |
|---|---|---|
| Published | 2026-09-25 | 2026-11-28 (two days before this evaluation) |
| Python | `>=3.10`, classifiers to 3.14 | `>=3.11`, classifiers to 3.15 |
| Advisories | None applicable | None applicable |
| Changes (release notes) | HTTP/2 trailers and `103 Early Hints` in the experimental, opt-in `zttp` HTTP/2 implementation | Drops 3.10, adds 3.15; removes a 40 ms keep-alive delay that occurs only with `--workers` or `--reload`; WebSocket handshake and denial fixes; HTTP/2 `zttp` fixes; access log now prints the raw request target as sent; `httptools` header whitespace stripping; CLI validation fixes; version taken from Git tags for source builds |
| Relevance to this service | None of its changes is used | None of its fixes applies to a single-worker, HTTP/1.1, `h11`, no-WebSocket, no-reload, access-log-disabled private service; the access-log change only increases what a log could contain |
| Lifecycle behaviour | No lifespan or shutdown change noted in either release's notes | Same |

**Recommendation: Uvicorn 0.54.0**, run as `uvicorn --http h11 --loop asyncio --workers 1 --lifespan on --no-access-log` (no `[standard]` extras, so neither `uvloop` nor `httptools` is installed). It has two months of field exposure, satisfies every requirement, and the newer release offers no fix this service needs. Re-evaluate at implementation authorization. Uvicorn's own limit options (concurrency, keep-alive, header sizes) remain **NOT VERIFIED** and no contract requirement relies on them; the service enforces POST30-READ-BUDGET-1 itself.

### 4.5 Native Windows (ST-D3W; direction W1 recorded in r3)

- *(r3)* Owner direction **W1**: the backend runtime is supported **only** in the Linux container; Windows remains the development host through Docker Desktop. Native Windows backend execution is outside the supported runtime scope.
- Retained Linux requirements: the pure-Python psycopg implementation over Debian `libpq5 17.12-0+deb13u1`, the start-up assertion `psycopg.pq.version() >= 170000` (U03-T23), and the cancellation behaviour that depends on libpq ≥ 17 (`cancel_safe()`, U03-T10).
- U03-T22 is revised accordingly in U03 contract revision 4: a native Windows start-up refuses with a clear message. The selector-event-loop requirement applied only to native Windows and no longer applies to a supported runtime.
- Background facts kept from revision 2: Windows has no system libpq; psycopg-binary's Windows wheels bundle libpq from vcpkg, last documented as 16.4 (psycopg 3.2.4), and the version inside 3.3.9 is NOT VERIFIED. W2 and W3 are not pursued.

### 4.6 OIDC library boundary and back-channel HTTP client (ST-D8; direction H1, conditional; corrected in r3: S4-07)

- Authlib 1.9.10's `IDToken.validate_auth_time` checks only that `auth_time` exists when `max_age` is passed and that it is an `int` or `float` (`authlib/oidc/core/claims.py` lines 62–67); it does not reject stale, future or boolean values, and its `validate()` uses `leeway=0` unless told otherwise. SUS-1 r5 §4B PV-05 to PV-08 therefore make those checks the service's own.
- Authlib's ready-made clients (`authlib/integrations/httpx_client`, `starlette_client`) need `httpx`, which is neither an Authlib dependency nor in the candidate set. The contract uses only Authlib's protocol primitives and joserfc's verification with an explicit algorithm list.
- *(r3, S4-06)* The JOSE library verifies signatures only; claim values come from the service's own strict parse of the verified segment bytes (SUS-1 r5 PV-19 to PV-22), so the library's separate decoding path is never trusted for claims.
- *(r4: S5 delta finding 8)* **AnyIO subprocess exclusion.** AnyIO 4.16.0 is retained only because the service uses AnyIO for worker-thread offload (`anyio.to_thread`) and the event loop, never for subprocesses. Accepted usage excludes `anyio.run_process()`, `anyio.open_process()` and every other subprocess API (AnyIO's and the standard library's) from the service code; B-2 must verify, by a static scan of the resolved, hash-pinned closure, that no dependency calls AnyIO's subprocess functions in any path the service uses, and U03-T20 checks the service code. If either check fails, or a later AnyIO release fixes the advisory, a pin change is recommended through review. *(S6f)* **Exact prohibited path** (primary advisory, §3A): any call of `anyio.run_process()` or `anyio.open_process()` whose command is a single `os.PathLike`, on either backend. The accepted service goes further and uses **no** AnyIO or standard-library subprocess API at all. **B-2 verification:** (a) a static scan of the service code and of every module of the resolved, hash-pinned closure for references to `run_process`, `open_process`, `subprocess_shell`, `create_subprocess_*` and `subprocess` (Starlette, FastAPI, Uvicorn, Authlib, joserfc and psycopg are expected to have none on any path the service uses; the scan proves it); (b) U03-T20 on the service code. **If exclusion cannot be proven:** AnyIO 4.16.0 becomes **BLOCKED**. No fixed release exists. A downgrade below 4.5.0 avoids this advisory but reintroduces the historical AnyIO advisories fixed up to 4.14.2 (not re-verified here), so it is **not** recommended. The smallest verified alternative is then to wait for an upstream fixed release, re-verified at B-2. Any vendored patch would need its own review. No alternative is selected now.
- *(r3)* Owner direction **H1**: the standard library's `urllib.request` (with `http.client` and `ssl`) and a hardened opener, **conditional** on the contract below. Revision 2's "connect and total timeouts (2 s / 5 s)" is withdrawn: a socket timeout applies to one blocking operation, not to a whole exchange, and an abandoned worker thread is not a cancelled operation.

| ID | H1 contract (implemented in U03 contract revision 4 §6B) |
|---|---|
| H1-1 | **One monotonic end-to-end deadline** shared by every phase of a callback's back-channel sequence (optional discovery refresh, optional key-set refresh, token exchange): D = callback admission + 4000 ms, inside the frozen 5000 ms request deadline |
| H1-2 | **No DNS phase**: connect to a configured internal address; verify the certificate for the canonical identity host name against the pinned local CA file; no redirects; no environment proxies |
| H1-3 | Every blocking operation (connect, TLS handshake, send, each receive of headers and body chunks) receives the time **remaining** until D, computed immediately before it; at or below zero the attempt fails; bodies are read in bounded chunks up to 65536 bytes |
| H1-4 | Blocking work runs in a pool of ≤ 2 worker threads; a slot is released only when its thread **returns**, never when the awaiting coroutine gives up; when the pool is full, new callbacks fail fast |
| H1-5 | A result arriving after D is discarded on the event loop; sockets are closed in `finally` blocks |
| H1-6 | Containment without hard interruption: because of H1-3 each thread ends by D plus one operation's granularity; this is measured in the disposable implementation (U03-T42), not assumed |
| H1-7 | **Blocker rule:** if the disposable spike shows that H1-3 cannot be enforced with the standard library (for example a TLS handshake or read that overruns its remaining time), H1 is **BLOCKED** and the smallest alternative to evaluate is **H1a**: standard-library asyncio TLS streams with the `h11` package, already in the candidate closure, for HTTP/1.1 framing (cancellable, no worker thread), under its own review. `httpx` (H2) is not selected; no client is installed or substituted silently |

### 4.7 Service-to-service authentication and channel protection (ST-D4; direction P1 recorded in r3)

- S2S-A: a 32-byte random bearer credential, runtime-mounted as a read-only file in the UI server and the service, compared in constant time, refused if absent or wrong before any operation. It identifies the calling component, **never** a subject, and grants **no** application-subject authority (SUS-1 r5 §3 item 2).
- *(r3)* Owner direction **P1**: the bearer travels **inside** server-authenticated TLS on the UI → service hop, with a certificate from the local CA (the service's listener with a mounted key, or a TLS sidecar; exact mechanism fixed at implementation). **No plaintext fallback**: if TLS cannot be established or verified, the call fails. A private Docker bridge network is not treated as transport encryption.
- Rotation of the bearer credential refuses the rotated-out value immediately (SUS-1 §14).

### 4.8 Session store (ST-D5)

Exactly one service process: Uvicorn `--workers 1`, no process manager spawning replicas, and start-up refuses any multi-worker configuration, because the single-step revocation and the handoff validity predicate (SUS-1 r5 §11; U03 contract revision 4 §5B) need one in-process session authority whose steps run on one event-loop thread. *(r4: S5 delta finding 8; revision 3 referred to "one in-process lock per session", which no longer describes the design.)* Restart or crash ends every application session and every authentication transaction (fail-safe; U03-T07). Memory bounds come from the U03 caps (sessions ≤ 3 per subject, approved subjects = 1 for the pilot, live authentication transactions ≤ 4 and transaction records including tombstones ≤ 64, leases ≤ 8 in flight); exact values are fixed in U03 contract revision 4 §14 (E1, E3). *(r4: revision 3's "transactions ≤ 64" conflated records with live transactions.)* Redis, a session table and multi-instance authority remain out of scope.

### 4.9 DoomParfum PostgreSQL foundation

The repository's most recent recorded server version is **PostgreSQL 16.15** (`IMP-P1-01_Implementation_Evidence.md`, captured 2026-11-11; `database/evidence/schema_inventory.json`). 16.16 (2026-11-12) fixes the advisories listed in §3, several of which concern row security, security-barrier views, temporary-schema objects and authenticated code execution: exactly the controls U03 and U05 depend on. The live server is **NOT REVALIDATED** in this session. Consequences: the disposable U03 test database must be ≥ 16.16; provisioning (U03 PR-6) and live integration are **BLOCKED** until the foundation is upgraded to ≥ 16.16 and revalidated, each under its own operational authorization (register list, stage C). No upgrade is proposed or authorized here.

### 4.10 Reproducibility

Container images are pinned by digest, never by tag (tags were observed being re-pushed: the Python tag on 2026-11-27, the Keycloak `26.8.2` tag on 2026-11-19 after its 2026-11-05 release). Debian packages use a recorded snapshot timestamp. Python packages use a hash-pinned lock installed with `--require-hashes --no-deps`. The image digests in this document are observations to be re-verified at implementation; none was pulled.

## 5. Compatibility assessment carried from revision 1

Revision 1 §3 rows remain valid except where §4 above supersedes them: Python support (now resolved: all candidates support 3.14; the observed Windows host's Python 3.11.9 still does not match), Windows event loop (retained, §4.5), libpq (superseded by §4.2 and §4.5), cancellation and transaction handling (retained), validation limits and the strict pre-parse layer (retained), body limits (retained), ASGI server limits (still **NOT VERIFIED**), OIDC library (superseded by §4.6), proxy headers (retained: the service trusts no forwarded headers).

## 6. Advisories that shape configuration

| Advisory family | Fixed in | Why it matters here |
|---|---|---|
| Keycloak CVE-2026-11800 (JWT algorithm confusion, GHSA-j97h-3f8r-mrjr) | 26.6.4 | Supports the single-algorithm rule PV-04 on both sides |
| Keycloak CVE-2026-107124 (session takeover through an injected `id_token_hint` at logout) | 26.8.2 | Provider-side logout stays an unselected option (AT-13, KC-D3) |
| Keycloak CVE-2026-97175 (unverified identity-provider e-mail auto-linking) | 26.8.2 | No identity brokering, no linking by e-mail (KC-D7) |
| Keycloak 2026 dynamic-client-registration, SAML and fine-grained-admin advisories (many) | 26.7.1–26.8.2 | Dynamic client registration, SAML and delegated administration are not used and stay disabled (KC-D3, KC-D7) |
| PostgreSQL 16.16 set | 16.16 | §4.9 |
| opentelemetry-api parsing advisories | 1.45.1 / 1.45.2 | §4.3 |

## 7. Keycloak evaluation — self-hosted OIDC (documentation research only)

### 7.1 Candidate release

| Item | Finding | Evidence status |
|---|---|---|
| Recommended release | **Keycloak 26.8.2**, published 2026-11-05T16:00Z; stream 26.8 (26.8.0 on 2026-10-01, 26.8.1 on 2026-10-13) | Verified (GitHub releases) |
| Support and maintenance | Keycloak's `SECURITY.md`: fixes go to the current `major.minor` (lower-severity ones possibly only to the next); long-term support exists only in the separate Red Hat build. 26.7.5 (2026-09-30) was the last 26.7 release before 26.8.0. 26.8.2 is therefore the only maintained line, not merely the newest | Verified (repository) |
| Security fixes | 26.8.1 lists 22 entries under "Security fixes" (19 with CVE identifiers); 26.8.2 lists 33, all with CVE identifiers (authentication, OIDC, SAML, dynamic client registration, administration, a bundled Brotli decoder). Keycloak's fix rate is high, so a patch obligation is part of choosing it (KC-D1) | Verified (release notes) |
| Outstanding advisories | None applicable to 26.8.2 in the repository advisories (the most recent, GHSA-6qm4-x97f-55fh, critical, 2026-11-19, affects up to 26.7.1 only), OSV (one artefact, §3A) or GHSA DB | Verified within §3A coverage |
| Official image | `quay.io/keycloak/keycloak:26.8.2`, manifest-list digest `sha256:7e66a96e4739239070aeaf72e4c5decf0f7f682cfc725b9f7ea2b336eaba38b3` (last modified 2026-11-19T07:42Z) | Observed; per-architecture manifests **NOT VERIFIED** |
| Runtime and Java | The server container image "continues to use OpenJDK 21 for now to support FIPS mode" (26.8 release notes); Keycloak also supports OpenJDK 25 outside the image. No Java installation is needed on the host | Verified (release notes); image base details **NOT VERIFIED** |
| Supported databases | PostgreSQL 18.x, 17.x, 16.x, 15.x, 14.x; tested 18 (database guide) | Verified |
| Production mode | `start` (production) with a prior `build` stage and `start --optimized`; development mode (`start-dev`, with its file-based default database) is **never** used for live private data | Verified (container and production guides) |
| Preview and experimental features | 26.8.0 adds several preview or experimental features (verifiable credentials, OID4VP, Shared Signals, parameterized scopes, token-exchange delegation). Preview features are disabled by default; none is needed and none may be enabled | Verified (release notes, features guide) |
| Upgrade and rollback | Candidate assumption: an upgrade migrates Keycloak's database schema forward, so a rollback means restoring the pre-upgrade database backup together with the previous image digest. Every upgrade is preceded by a backup of Keycloak's database. Zero-downtime patch updates exist (26.8 release notes) but are not needed for one instance | Forward-only migration **NOT VERIFIED** in the guide text this session; rollback procedure is this ADR's proposal |
| Resources | Keycloak's sizing guide: base memory about 1250 MB per instance (including realm caches and 10,000 cached sessions), 70 % of the container limit used as heap plus about 300 MB non-heap. For one owner, a memory limit of about 1.4 GB and one virtual CPU is the candidate; Keycloak's own PostgreSQL adds a small instance | Guide verified; pilot figures are estimates, **NOT VERIFIED** |

### 7.2 Protocol compatibility

| Requirement | Keycloak 26.8.2 | Evidence status | Contract use |
|---|---|---|---|
| Authorization-code flow, `response_mode=query` | Standard OIDC endpoints under `/realms/{realm}/protocol/openid-connect/` | Documented | AT-03, PV-01 |
| PKCE S256 | Per-client attribute `pkce.code.challenge.method` (`OIDCConfigAttributes.java` line 64) | Source-verified at tag; runtime **NOT VERIFIED** | Set to `S256` (required) |
| One exact callback | "Valid Redirect URIs": exact, case-sensitive matching; wildcards are allowed only at the end; client policy executor `secure-redirect-uris-enforcer` can forbid wildcards | Documented | One exact URI, no wildcard, executor enabled (KC-D3) |
| Confidential client | Client authentication with a secret or signed JWT | Documented | PV-17, KC-D3 |
| `state`, `nonce` | Standard; `nonce` echoed in the ID token | OIDC Core; runtime **NOT VERIFIED** | AT-05, PV-12 |
| `max_age`, `auth_time` | `max_age` request parameter handled (`OIDCLoginProtocol.MAX_AGE_PARAM`, `AuthorizationEndpoint`); `AUTH_TIME` session note set at authentication (`AuthenticationManager.java` lines 1072–1078) | Source-present; enforcement and `auth_time` emission **NOT VERIFIED** at runtime | PV-02, PV-05 |
| ID-token signing algorithm | Per-client `id.token.signed.response.alg` (`OIDCConfigAttributes.java` line 51); realm default algorithm configurable | Source-verified; default value **NOT VERIFIED** | Set explicitly to the KC-D4 value |
| Issuer and audience | Issuer `https://<host>/realms/<realm>`; ID-token `aud` = client identifier | Documented / OIDC Core | PV-09, PV-10 |
| Authorization-response issuer (RFC 9207) | Added by default unless `exclude.issuer.from.auth.response` is set (upgrading guide; `OIDCLoginProtocol.java` lines 267–268) | Documented and source-verified | Required (PV-09) |
| `session_state` | Always added to the authorization response; the exclusion switch is deprecated (`OIDCLoginProtocol.java` lines 263–265) | Source-verified | Accepted and ignored (AT-14) |
| JWKS and rotation | `/protocol/openid-connect/certs` returns the realm's enabled public keys; several keys can be enabled for verification | Documented | PV-16 |
| Token types | `TokenUtil`: ID-token type `ID`, access-token JWT type `at+jwt`, logout token `logout+jwt` | Source constants verified; emitted values **NOT VERIFIED** | PV-03 |
| Refresh tokens | Per-client `use.refresh.tokens` (`OIDCConfigAttributes.java` line 79) | Source-verified | Off (KC-D3) |
| Expiry and revocation | Keycloak token lifespans and SSO idle/max settings are Keycloak's own; DoomParfum never uses Keycloak tokens after the callback, so their revocation does not affect the application session | Documented | Application session is the authority (§7.3) |
| Account switching and reauthentication | `prompt=login` forces re-authentication | OIDC Core; Keycloak behaviour **NOT VERIFIED** | AT-13 |
| Keycloak session vs DoomParfum session | Independent. Keycloak's release notes describe "persistent user sessions" stored in its database; whether they are on by default in 26.8.2 is **NOT VERIFIED**. The DoomParfum session ends on service restart regardless | Partly documented | AT-13, ST-D5 |
| Provider logout | RP-initiated logout (`end_session_endpoint`), front-channel and back-channel logout per client | Documented; behaviour **NOT VERIFIED** | Not used in the pilot; application-local logout only (LO-01); KC-D3 |

### 7.3 Three separate layers

| Layer | Holder | Rule |
|---|---|---|
| A. Authentication | Keycloak | Proves that an end user authenticated recently, as the subject `sub` of the pinned issuer. Nothing more is taken from it |
| B. Application session and authorization | The Python service | Issues its own opaque session after §4B validation, looks up the Owner-approved, versioned, immutable binding (issuer, `sub`) → application actor → LOGIN → allowed scopes, and decides every authorization |
| C. Database authority | PostgreSQL, through the genuine per-subject LOGIN | Enforces grants and row security for that LOGIN only |

Keycloak realm roles, client roles, groups, e-mail addresses, usernames and any other claim **never** become database authority or an input to the binding. There is no public registration, no automatic enrolment and no account linking. Keycloak can hold the single pilot user as a **local** user with a password and a second factor (one-time passwords and WebAuthn/passkeys are documented in its administration guide) without any external identity provider; neither is enabled or configured here (KC-D7).

### 7.4 Keycloak storage boundary

| Option | Isolation | Backup | Resource contention | Blast radius | Complexity |
|---|---|---|---|---|---|
| **K1 — dedicated PostgreSQL instance for Keycloak** (recommended) | Separate server process, data directory, superuser, `pg_hba` and network (`kc_db_internal`); no shared catalog or role namespace with DoomParfum | Independent dump and restore; Keycloak rollback does not touch DoomParfum data | Separate memory and connections | A Keycloak or Keycloak-database compromise does not reach DoomParfum's roles, policies or data | One more small container |
| K2 — separate database and principal on the DoomParfum server | Shared cluster: roles are cluster-wide, the superuser and `pg_hba` are shared, `CONNECT`/`TEMPORARY` defaults apply to every database unless revoked, and a PostgreSQL vulnerability affects both | One cluster backup holds both; restoring one affects the other's availability | Shared memory, connections and I/O | Larger: Keycloak's principal becomes a role in the same cluster as the application LOGINs | Fewer containers, more privilege review |

**Recommendation K1.** It keeps the identity store out of the DoomParfum cluster entirely and adds only one small container. Its major version is decision KC-D2: 16.16 (recommended, so that one PostgreSQL major is patched across the pilot) or 17.12 / 18.7 (18 is Keycloak's tested version). Neither the DoomParfum database, its schemas, `dpt_catalogue_reader`, nor any per-subject credential is ever used by Keycloak.

### 7.5 Browser versus back-channel reachability

- The browser needs the Keycloak **login origin** (top-level navigation only). The read service needs **discovery, the key set and the token endpoint**. These are different needs; satisfying the first never requires exposing the read service or either database.
- Candidate arrangement (SUS-1 r5 §13): a separate identity host name on the same loopback TLS terminator; one canonical issuer URL set with Keycloak's full-URL `hostname` option and strict hostname handling; *(r3, S4-07)* the read service reaches the same issuer URL by connecting, without DNS, to a configured internal address of the terminator and validating TLS for the identity host name against the pinned local CA; the terminator forwards only `/realms/<pilot realm>/`, `/resources/` and `/.well-known/`, never `/admin/` or `/realms/master/`; Keycloak trusts forwarded headers only from the terminator (`proxy-headers` with `proxy-trusted-addresses`; its guide calls address trust weak, so network isolation is primary).
- A path prefix under the application origin is not used (issuer and discovery behaviour behind a prefix **NOT VERIFIED**, and it would mix provider pages and cookies into the application origin).
- Administration: the admin console and admin API are reachable only through a separate loopback-only route (for example Keycloak's `hostname-admin` with a loopback-only listener), never from the identity origin (KC-D6). Health checks use Keycloak's management interface (port 9000 by default, `health-enabled`), reachable only on the internal network.
- Egress: Keycloak, its database and the read service need no Internet access in this topology (no SMTP, no external identity provider); they sit only on internal-only networks.

### 7.6 Smallest viable configuration concept (no file generated)

One Keycloak instance in production mode from an optimized build of the pinned image; one dedicated PostgreSQL instance; one pilot realm separate from the administrative realm; one confidential OIDC client for the read service (standard flow only; implicit, direct-access grants, device, CIBA, service accounts, token exchange and dynamic client registration off; PKCE S256 required; one exact redirect URI; refresh tokens off; RFC 9207 `iss` kept; explicit ID-token algorithm); registration, identity brokering, user federation and e-mail off; brute-force detection on; one local user for the Owner with a second factor. Signing-key rotation: add a new realm key, make it active, keep the previous key enabled for verification for at least the ID-token lifetime plus the 60-second key-set refresh interval, then disable it. Administrative credential custody: the bootstrap administrator Keycloak creates is temporary by design; it is replaced by a permanent administrator with a second factor and then removed; credentials are held by the operator only. Recovery after restart: Keycloak keeps its configuration (and, if persistent user sessions are enabled, its own user sessions) in its database; DoomParfum sessions do not survive a restart of the read service. Backup: a dump of Keycloak's database before every upgrade and on a schedule (KC-D1), plus a secret-free realm configuration export kept privately, never in this repository. Least privilege: non-root container user, dropped capabilities, `no-new-privileges`, bounded memory and PIDs; whether the image supports a read-only root filesystem with a writable data volume is **NOT VERIFIED**. Patch process: watch Keycloak releases and repository advisories; apply a security release within the KC-D1 window after a backup.

No realm file, client configuration, credential, certificate, key or account identifier is generated by this document.

### 7.7 Outcome

**Recommended candidate:** Keycloak **26.8.2**, `quay.io/keycloak/keycloak@sha256:7e66a96e4739239070aeaf72e4c5decf0f7f682cfc725b9f7ea2b336eaba38b3` (re-verified at implementation), with a dedicated PostgreSQL instance (K1). Selecting Keycloak as a design direction does **not** establish any provider configuration or acceptance. Minimum remaining decisions for an exact provider contract:

| ID | Decision | Options (recommendation first) |
|---|---|---|
| KC-D1 | Release, digest and patch obligation | *(r3; direction retained)* 26.8.2 at the recorded digest, re-verified at implementation; routine security releases applied within 14 days after a backup. **Critical-advisory clause:** a critical (or otherwise applicable high-severity) advisory affecting the deployed version is acted on immediately, by patching or by disabling the affected feature or taking the identity service offline (sign-in unavailable, fail closed), without waiting for the routine window / another window |
| KC-D2 | Keycloak database | K1 dedicated instance on PostgreSQL 16.16 / K1 on 17.12 or 18.7 / K2 shared server; plus the Keycloak database credential custody mechanism (CLI, environment, configuration file or Java KeyStore; a mounted-file mechanism is **NOT VERIFIED**) |
| KC-D3 | Client profile | Confidential, `client_secret_basic`, standard flow only, PKCE S256 required, one exact redirect URI with the secure-redirect-URI executor, refresh tokens off, no provider logout in the pilot / `private_key_jwt`; RP-initiated logout |
| KC-D4 | ID-token signing algorithm | RS256 only / PS256 only / ES256 only |
| KC-D5 | Terminator → Keycloak hop | Re-encryption to Keycloak's TLS listener / plaintext on an isolated network as an accepted residual |
| KC-D6 | Administration access | Loopback-only administration route, administrative realm never routed from the identity origin, temporary bootstrap administrator removed, permanent administrator with a second factor / other |
| KC-D7 | Pilot realm policy | Registration, brokering, federation and e-mail off; local user with password plus TOTP or WebAuthn; brute-force detection on / other second factor or none |

## 8. Choices that remain (revision 4)

Recorded directions are not asked again. The consolidated, staged gate list is [[Post_PR30_Owner_Decision_Register]] §12 (register revision 4); this table maps this ADR's identifiers to it.

| ADR ID | State | Gate |
|---|---|---|
| ST-D1, ST-D3, ST-D5, ST-D6, ST-D7 | Directions recorded; exact pins as revision 2 (D-STACK: retain) | A-2 (exact acceptance of this revision) |
| ST-D2 / KC-D1, KC-D3, KC-D4 | Directions recorded (D-KC-A retain) | A-3 (exact acceptance) |
| KC-D2, KC-D5, KC-D6, KC-D7 | Open infrastructure items | C (before a real Keycloak instance) |
| ST-D3W | Direction W1 recorded | A-2 |
| ST-D4 / ST-D4a | Direction P1 recorded | A-2 |
| ST-D8 | Direction H1 recorded, conditional | A-2 (contract); B-3 (demonstration, or H1a evaluation if BLOCKED) |
| PostgreSQL ≥ 16.16 | Live requirement; upgrade is operational; not required before disposable implementation | C |
| Re-verification at implementation | Requirement | B-2 |
| AnyIO subprocess exclusion *(r4)* | Condition of retaining AnyIO 4.16.0 (§4.6) | A-2 (accept the condition); B-2 (verify the closure) |
| CPython FIPS mode *(r4)* | Condition of retaining CPython 3.14.10 (§3). *(S6f)* B-2 verifies on the selected image that OpenSSL is not in FIPS mode (provider configuration and the runtime FIPS indicator). If that cannot be shown, or FIPS mode is ever required, the explicit **proposal** is a later 3.14 bugfix release that contains python/cpython#160984, verified at B-2 (none was checked in this pass). Moving to 3.14.9 (unaffected per the PSF announcement) would drop 3.14.10's other fixes and is not proposed without its own review. No safe image configuration is claimed without that evidence | A-2 (accept the condition); B-2 (verify the image) |

## 9. Revision 1 → revision 2 change map

| Section | Change |
|---|---|
| Frontmatter, title, warning | Revision 2 identity; supersession of revision 1 by reference; Owner direction; identity provider added to the title |
| §1 | New: Owner directions and their three states |
| §2 | Candidate table rewritten with recommendation codes; psycopg-binary removed from the Linux runtime; libpq L2; OTel exact pin; HTTP client; Keycloak; Keycloak database; PostgreSQL 16.16 minimum |
| §3, §3A | Exact-release evidence re-verified on 2026-11-30 with advisory columns; new advisory-method section |
| §4 | New compatibility findings (closure, L2 method, telemetry, Uvicorn, Windows, OIDC library and HTTP client, S2S channel, session store, PostgreSQL foundation, reproducibility) |
| §5 | Revision 1 §3 carried with supersessions noted |
| §6 | New: advisories that shape configuration |
| §7 | New: Keycloak evaluation |
| §8 | Revision 1 §4 choices replaced by states and coordinated references |
| §9, §10 | This map; acceptance template updated |

**Revision 2 → revision 3 change map.** Sections not listed are byte-identical to revision 2 except reference updates from SUS-1 r3 to r4 and U03 r2 to r3.

| Section | Change | Source |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 3 identity; S5 scope; research not repeated | Consistency |
| §1 | ST-D4 row (P1); new rows ST-D3W (W1), ST-D8 (H1), KC-D1/3/4 (retained) | S5 directions |
| §2 | HTTP-client and service-to-service rows | D-HTTP, D-S2S |
| §4.5 | W1 recorded; U03-T22 revision noted | D-WIN |
| §4.6 | H1 contract H1-1 to H1-7; withdrawn total-timeout claim; JOSE decoding boundary | S4-07, S4-06 |
| §4.7 | P1 recorded; no plaintext fallback | D-S2S |
| §4.8, §7.5 | Reference updates; §7.5 reachability without DNS | S4-07 |
| §7.7 | KC-D1 critical-advisory clause | D-KC-A |
| §8 | Rewritten against register §9 gates | Consistency |
| §9, §10 | This map; template | — |

**Revision 3 → revision 4 change map.** Sections not listed are byte-identical to revision 3 except reference updates from SUS-1 r4 to r5 and U03 r3 to r4.

| Section | Change | Source |
|---|---|---|
| Frontmatter, title, warning, prepared line | Revision 4 identity; S6 scope; no pin change | Consistency |
| §3 | CPython and anyio rows: advisory, condition and code | S5 delta finding 8 |
| §3A | Advisories found after revision 2; interpretation update | S5 delta finding 8 |
| §4.6 | AnyIO subprocess exclusion | S5 delta finding 8 |
| §4.8 | Single-step authority wording; live transactions ≤ 4, records ≤ 64 | S5 delta finding 8 |
| §8 | Register §12 reference; two condition rows | S5 delta finding 8 |
| §9, §10 | This map; template | — |

**S6 formal map (pre-instruction draft `ca287ce` → this text).** All other sections are byte-identical to the draft. No pin changes.

| Section | Change | Source |
|---|---|---|
| Warning | S6f paragraph | Consistency |
| §3 | CPython row: PSF record now read | Formal S6 §6 |
| §3A | Primary-source verification of AnyIO GHSA-g36m-r6gw-cj73 and CPython CVE-2026-119170 | S5 delta finding 8; formal S6 §6 |
| §4.6 | Exact prohibited path; B-2 scan list; outcome if exclusion cannot be proven | S5 delta finding 8; formal S6 §6 |
| §8 | CPython condition row: fallback proposal | Formal S6 §6 |
| §9 | This map | — |

## 10. Acceptance of this ADR

Acceptance would bind the exact versions and configuration directions above (or the Owner's alternatives) as the U03 implementation stack and the provider candidate. It would install nothing; installation, a lock file, container builds and any Keycloak instance belong to separately authorized tasks, and every pin is re-verified against its release page and advisories at that time.

**Exact wording template — NOT an answer:**

> Contract: POST30-STACK-ADR-1 revision 4 at SHA-256 <value from the session report>. Disposition: <ACCEPT-DESIGN / REQUEST-REVISION / DEFER>. Choices: D-STACK <…>, D-KC-A (KC-D1 <…>, KC-D3 <…>, KC-D4 <…>), D-WIN <…>, D-S2S <…>, D-HTTP <…>, the AnyIO subprocess exclusion and the CPython non-FIPS condition <…>. Operational / implementation authorization: NONE in this design reply. Date/time and Owner reference: <Owner supplied>.
