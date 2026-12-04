---
id: DPT-OPS-TOOLS-002
project: DoomParfum By TK
type: tool_usage_log
status: proposed
updated: 2026-11-13
tags: [doomparfum, operations, tools]
source_of_truth: "../../README.md"
---

# Tool Usage Log

## Post-PR13–17 verified integration — 2026-11-13

New health check: ContextMode2.1.10(877eebc),Nodev24.22.1,doctor11PASS/1WARN/0FAIL;
SYNTHETIC_POST_PR13_17_SMOKE_OK passed. Caveman installed guidance read/applied. No installation,
upgrade,hook/config/account/service change. Host restart not verified; gatePARTIAL. Old temp/data
warning is retained safely, not cleaned. Full observation/evidence:[[DPT-DOC-002_Post_PR13_17_Preflight]].


## 2026-11-13 — DPT-OPS-004 user-level defaults and Context Mode repair

Owner requested Caveman/Context Mode installation and explanation of cross-chat effects. Inventory found the Caveman skill and Context Mode 2.1.8 already installed. Caveman bytes match the pinned v4.1.0 source; no duplicate installation. Context Mode initially had Node 24.14.0 below minimum and four untrusted hooks.

After explicit owner scope approval, wrote default-use instructions to previously empty `~/.codex/AGENTS.md` and used the inspected Context Mode CLI to add precisely four trust entries to `~/.codex/config.toml`. Backups: `~/.codex/tooling-backups/2026-11-13-DPT-OPS-004`, plus Context Mode's own timestamped backup. All backup bytes remain outside Git.

Automatic review rejected the initial system MSI action until the owner explicitly approved machine-wide Node/npm/PATH mutation. Silent MSI then failed with Administrator-required Error 1730/exit 1603. Same checksum/signature-verified MSI via UAC exited 0; actual system Node 24.22.3 and npm 11.19.1 verified. No forced reboot or optional build tools.

Project-local acquisitions: official portable Node archive/runtime and MSI under ignored `.agent-tools/runtime`; pinned Caveman source under ignored `.agent-tools/external/caveman`; diagnostic scripts/reports in ignored `.agent-tools/tooling-audit`. This source clone is not a Caveman CLI installation. No npm install/npx/bootstrap script, account login, paid actor, gateway or model routing used.

Evidence: SQLite FTS5 smoke, successful setup/CLI doctor, MCP tools/list and real local synthetic ctx_execute. Fresh MCP doctor: ten PASS, two WARN after process-only PATH-key normalization. Initial standalone EPERM and Windows Path/PATH casing failures were diagnosed and recorded. Existing chat MCP transport closed after MSI: Codex restart and host recheck remain pending.

Rollback: restore only this task's AGENTS preference and four hook trust entries, comparing backups against current files to preserve later edits. Any MSI-managed Node downgrade needs separate authorization and a verified official installer. Keep safe legacy files; no unsolicited cleanup. Detailed exact hashes/paths/results and next action: [[DPT-OPS-004_Agent_Tooling_Setup]]. Inventory: [[Agent_Tool_Registry]].

Session result: local setup verified; host-reload acceptance pending. Documentation-only review branch `codex/caveman-context-mode-setup`, base `aa55f8b59acb0872b3b40273a8cdd25198f3ba27`; PR publication pending at authoring. Root PR #8 branch/source and all other workstreams preserved. Human Owner alone merges; no final task receipt while host-reload acceptance remains pending.

Publication readback: payload `ce4fa34c95f5d76fa6b467979df0c8d9f37f0067` pushed; [PR #12](https://github.com/kraveerachat/DoomParfum-By-TK/pull/12) OPEN/DRAFT with exactly six Markdown files. Same-branch publication-metadata checkpoint follows. Both worktrees were clean and root HEAD unchanged at readback. No merge or host-restart completion claimed.

## Post-merge Waves 0–2 — 2026-11-13

Fresh functional observation: ContextMode2.1.10(877eebc),Nodev24.22.1,codex0.167.0-alpha.4.1;
doctor11PASS/1WARN/0FAIL and bounded pure synthetic ctx_execute PASS. Warning is safe legacy/temp
state; no cleanup or upgrade performed. All3observed relevant Codex/code-mode processes started
before PR12merge05:59:01Z. Post-merge restart NOT VERIFIED; host-reload gate remains PARTIAL.
Do not stop this active app or manufacture a PR12receipt. Owner may restart after safe handoff,
then obtain fresh host observation. Actual machine paths/process details remain private.
[[DPT-DOC-001_Post_Merge_Tool_Observation]] records the sanitized evidence. No installation,
global config, hook, model, cloud gateway, credential or paid-service change in these waves.

## 2026-11-23 — DPT-PLAN-012 local design planning

Primary Impeccable skill v4.5.2; existing engine pin 0.1.14; `impeccable context` ran once successfully. No PRODUCT.md/DESIGN.md/frontend existed initially. Existing ui-craft guided layout/state review; ui-ux-pro-max local Python searches supplemented style/accessibility/Next.js guidance. Initial Liquid Glass recommendation rejected as off-brief; one narrowed style query used. No installation, update, hooks, pin shortcuts, MCP configuration or external repository checkout. Context Mode executed/indexed long reads and search; one abbreviated source selector returned no hits, corrected by using the exact source label. Brave CUA inspected twenty official reference URLs and mobile attempts, then reset viewport and closed temporary research tabs. No account login, transaction, asset download or protected-source copy. Native web tools checked official framework/Docker/noindex/font-license texts. Tool rollback: no setup/config changes to roll back; documentation rollback only through reviewed Git change. Full outcomes/limits: [[DPT-PLAN-012_Luxury_Frontend_Editorial]].

## 2026-11-24 — IMP-WEB-01 implementation tools

Impeccable primary (context, detector, finish reviewer); `ui-craft-editorial` consulted; `ui-ux-pro-max:brand` requested but not used (out of scope by project rule); Taste Skill not used. No hook, MCP, global install or client setting was changed. New project-local dependencies are pinned in `web/package-lock.json`, installed with lifecycle scripts disabled. Task-created Docker resources: images `doomparfum-web:preview` and `doomparfum-web:dev`, container `doomparfum-web`, volumes `doomparfum-web-dev_dev-node-modules` and `doomparfum-web-dev_dev-next`. Rollback: `docker compose down` in `web/`, then remove those named images and volumes. Details: [[2026-11-24_IMP-WEB-01_S1_Report]].

## 2026-11-25 — IMP-WEB-01 S3 tools

Impeccable primary (hardening reference and detector); other requested design commands not used because the same instruction forbids a broad polish round; `ui-ux-pro-max:brand` out of scope. No hook, MCP, global install, client setting or dependency changed. Docker image tag `doomparfum-web:s2-rollback` (the previous preview) was added; temporary S3 resources were removed by name. Rollback of the preview: tag `s2-rollback` as `preview`, then `docker compose up --force-recreate --detach` without `--build` in `web/`.

## 2026-11-25 — IMP-WEB-01 S4 recovery/publication reconciliation

Used installed Caveman/ContextMode, Git/gh/Python/PowerShell, Docker Desktop supported start/restart and inspect/start frontend, CUA in-app browser availability. No setup/install/global configuration change. Sandbox pipe denial and engine probe timeouts led to supported bounded Desktop restart; no reset/network change/unrelated resource action. Existing image verified; no rebuild. A header-case checker error was corrected, not an application change. CLI/metadata/source checks and publication are bounded to current Owner instruction. Native Windows UI unnecessary. Existing Tool_Usage_Log frontmatter missing-owner finding is preserved as pre-existing. [[IMP-WEB-01_Luxury_Frontend_Docker]], [[2026-11-25_IMP-WEB-01_S4_Report]], [[2026-11-25_IMP-WEB-01_S4_Summary]].

## 2026-11-26 — IMP-WEB-01 S5 tools

Git, gh (read-only), Docker CLI, Node, Playwright with installed Chrome and Edge, curl. Design tools available and not used. No install, hook, MCP, client setting or dependency changed. An unintended `busybox:latest` pull was removed by name; container, volume and `doomparfum-web` image inventories are unchanged. [[IMP-WEB-01_Luxury_Frontend_Docker]], [[2026-11-26_IMP-WEB-01_S5_Report]], [[2026-11-26_010500_IMP-WEB-01_Luxury_Frontend_Docker]]

## 2026-11-26 — DPT-PLAN-013 S1 tools

Git and gh (read-only network), Python, Node with the V1 worktree's installed Playwright and Chrome (read-only on the running preview), Impeccable `detect` (source and five routes) and its skill text. Taste Skill, UI Craft and UI UX Pro Max not run: documentation-only task. `ui-ux-pro-max:brand` requested, out of project scope, not used. Other requested Impeccable commands not executed; they are assigned to Gate C checkpoints. No install, hook, MCP, dependency or client setting changed. [[DPT-PLAN-013_Frontend_V1_1_Design_Upgrade]]

## 2026-11-26 — IMP-WEB-02 S1 tools

Impeccable (context, detect, references), Taste Skill as composition reference only, npm with the lockfile, Node, Playwright with Chrome and Edge, Docker Compose build and recreate of `doomparfum-web` (rollback tag `doomparfum-web:v1-rollback`), ffmpeg. Bounded downloads under V11-OD-11: three `@fontsource` 5.3.0 tarballs (integrity checked) and three OFL texts from google/fonts, kept in Git-ignored `.local/specimen/`. Project-local untracked `.claude/rules/doomparfum-frontend-design-tools.md` updated (hashes in the S1 report). No global install, hook, MCP or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-26 — IMP-WEB-02 S2 tools

Impeccable doctor (one `hook-not-installed` finding, not acted on), context and detect; Taste Skill as composition reference; npm (lockfile, audit), Node, Playwright with Chrome and Edge, Docker Compose uncached builds and recreate of `doomparfum-web` (rollback tags `cp5-candidate1`, `cp4-rollback`, `v1-rollback`), ffmpeg; one fresh read-only Claude sub-agent for the independent review (report outside Git). Network: npm registry and GitHub API for re-verifying the Fahkwang package and license. No install, hook, MCP or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-27 — IMP-WEB-02 S3 tools
Impeccable doctor (`hook-not-installed`, not acted on), context, detect (source and 20 rendered views), critique (degraded single-context) and audit; Taste Skill `consistency.mjs` read-only on three routes; Node, Playwright with Chrome and Edge, npm (clean `npm ci`, audit), Docker (Desktop started; uncached builds; `compose up --no-build --force-recreate` of `web`; temporary `--rm` probes on 127.0.0.1:3100; rollback tag `cp5-s2-rollback`), ffmpeg. Agent tool refused twice by the auto-mode classifier because the context-mode hook rewrites the call; not retried. No install, hook, MCP, login or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-27 — IMP-WEB-02 S4 tools
Agent tool: three general-purpose read-only review sub-agents. Each first call was not judged by the auto-mode classifier because the context-mode hook appends to sub-agent prompts; each was re-issued once with exactly the hook-modified input, as the harness instructs, and approved. No hook, plugin or permission changed. Node, Playwright with Chrome and Edge, npm (clean `npm ci` twice, audit), Docker (uncached builds `s4-candidate`, `s4-candidate2`; temporary `--rm` containers on 127.0.0.1:3100 and 3200; `compose up --no-build --force-recreate` of `web`). No design command, install, MCP, login or client setting. Rollback of the preview: tag `s3-candidate2` as `preview`, then the same compose command. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S5 tools
Docker Compose (preview and dev projects: up, stop, start, down; one intentionally failing `--build`), Docker CLI (inspect, tag `dev-pre-a11`, volume and image listings), Node (temporary host listener on 127.0.0.1:3000; drill scripts outside the repository), Playwright with Chrome. No prune, volume removal, install, hook, MCP, login or client setting. Rollback of the preview unchanged: tag `s3-candidate2` as `preview`, then `docker compose up --no-build --force-recreate --detach` in `web/`. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S6 tools
Node scripts outside the repository (review parsing, exact replacement with uniqueness checks, 192-row reconciliation, render checks, screenshots); npm (tsc, eslint, node --test, clean `npm ci` twice, audit); Playwright with Chrome and Edge; Docker (uncached builds, temporary `--rm` loopback containers on 3100 and 3200, tag `c3f9688-rollback`, `compose up --no-build --force-recreate` of `web`); Agent tool: one read-only review sub-agent (re-issued once with the hook-modified input, then resumed for the follow-up). Requested but not used: every Impeccable command, `/ui-craft`, `/ui-ux-pro-max:brand` (the instruction forbids another design-tool cycle). No install, hook, MCP, login or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S7 tools
Node (raw HTTP probes with node:http, Playwright Chrome with JavaScript disabled), Next.js `next build` and `next start` in a scratch clean clone outside the repository on 127.0.0.1:3300 for six experiments (servers stopped), Docker (temporary `--rm` loopback containers of the v1-rollback and cp4-rollback images on 3100 and 3200, removed), reading the bundled Next.js source and documentation. No project code, configuration, install, hook, MCP or client setting changed; no Agent call (no code delta to review). [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S8 tools
Node read-only HTTP smoke of the preview; git read-only history checks; reading merged planning notes. No design skill, Agent call, Docker change, install, hook, MCP or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S9 tools
Node/npm (type check, lint, unit tests, `next build`, `next start` on loopback scratch ports, all stopped); Playwright Chrome and Edge; node raw-HTTP probes; Docker (Desktop restarted with the Owner's approval; Compose build and recreate of the preview only; one temporary hardened loopback container on 3100, removed; image tags added); one read-only same-vendor review sub-agent (two passes). No design skill, install, dependency change, hook, MCP or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S10 tools
git (state, tree identity, outgoing-range safety scan, `diff --check`, one normal push); gh CLI with the Owner's login under a one-time exception the Owner confirmed in the session (read-only checks, one Draft PR create, read-only verification); docker read-only inspect; PowerShell HTTP GET of the preview; one Node script that appends these log entries. No design skill, Agent call, install, hook, MCP, Docker change or client setting. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — DPT-PLAN-011 S2 tools
git (worktree add, show, ls-tree, local commit); gh CLI read-only; sha256sum over Git blobs; curl GET of the local preview (read-only); three web-fetch sub-agents reading public FastAPI, Pydantic, psycopg and Next.js documentation (no project data sent). No design skill, install, dependency manifest, hook, MCP, connector, Docker or client-setting change. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-29 — DPT-PLAN-011 S3 tools
git (local commit); gh CLI read-only; sha256sum; Python scripts making read-only public requests to PyPI JSON, python.org, the Python developer guide, GitHub release pages, psycopg documentation, Debian package pages, Docker Hub tag metadata and postgresql.org (no project data sent). The requested `/impeccable`, `/ui-craft` and `/ui-ux-pro-max:brand` commands were not run (protected scope). No install, manifest, hook, MCP, connector, Docker or database action. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-30 — DPT-PLAN-011 S4 tools
git (local commit); gh CLI read-only (PR state, GitHub Advisory Database, Keycloak releases and repository advisories, code search, tag refs); sha256sum; Python scripts making read-only public requests (PyPI JSON, OSV API, python.org, Docker Hub and quay.io tag metadata, keycloak.org guides, tag-pinned source on raw.githubusercontent.com, postgresql.org, Debian, psycopg documentation) with a generic client name; no project data sent. No package, Java runtime, Keycloak, image, container, hook, MCP, connector or database action. Frontend design tools not applicable. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-30 — DPT-PLAN-011 S5 tools
git (local commit); sha256; Python scripts in the session scratch area (outside the repository) for exact-match section assembly and static checks. No network research was repeated; no package, image, container, Keycloak, hook, MCP, connector or database action. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S6 tools
git (local commit); sha256; Python scripts in the session scratch area (outside the repository) for exact-match section assembly and static checks; two standard web searches and one web-fetch subagent to verify the AnyIO and CPython advisories cited by the review. No package, image, container, Keycloak, hook, MCP, connector or database action. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S6 r2 tools
git (local, one commit); gh read-only (repository visibility; PR list for the branch: none); Python scripts in the session scratch area (outside the repository) for hashing, exact-match edits and static checks; context-mode fetch-and-index for the primary AnyIO advisory and PSF CPython announcement (CVE.org page not loaded); `python database/validate_docs.py`. A web-fetch subagent was attempted twice and not run (auto mode could not review it because a hook rewrites Agent inputs). No package, image, container, Keycloak, hook, MCP configuration, connector or database action. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S7 tools
git (fetch, rev-parse, log, diff, show, worktree; local commits only); gh read-only (PR #38 state, PR lists for the local branches: none, repository visibility); sha256 and Python scripts in the session scratch area (outside the repository) for hashing, the freeze-manifest check, the historical-commit sensitive scan and reference checks; `find` searches for the missing S6 audit; Claude Code Read/Edit/Write; `python database/validate_docs.py`. No UI design tool (not a UI task); no web research, package, image, container, hook, MCP, database or credential action.

## 2026-12-01 — DPT-PLAN-011 S7 r2 tools
git (local, one commit); sha256 and Python scripts in the session scratch area (outside the repository) for the Part A normalization, exact-match edits, table and reference checks, preservation and sensitive scans; Claude Code Read/Edit/Write; `python database/validate_docs.py`. No web research, package, image, container, hook, MCP, database or credential action.

## 2026-12-03 — DPT-PLAN-011 S8 tools
git (rev-parse, status, diff, show, ls-remote read-only, worktree list; one local commit); gh read-only (open PR list, PR #8 state); sha256 and Python scripts in the session scratch area (outside the repository) for the freeze-manifest check, reference updates, table, ID, cross-reference, frozen-quote and wiki checks, and the sensitive scan; Claude Code Read/Edit/Write; `python database/validate_docs.py`. No UI design tool (not a UI task); no web research, package, image, container, hook, MCP, database or credential action.

## 2026-12-04 — DPT-PLAN-011 S9 tools
git (rev-parse, status, diff, show, log, ls-remote read-only; one local commit); gh read-only (open PR list); sha256 and Python scripts in the session scratch area (outside the repository) for review-file and freeze-manifest hashes, table, ID, cross-reference, frozen-quote and wiki checks, the history and sensitive scans; Claude Code Read/Edit/Write; `python database/validate_docs.py` (read-only). No UI design tool (not a UI task); no web research, package, image, container, hook, MCP, database or credential action.

## 2026-12-04 — DPT-PLAN-011 S10 tools
git (rev-parse, status, diff, show, log, ls-files, ls-remote, fetch read-only; one local commit); gh read-only (open PR list, PR states); sha256 and Python scripts in the session scratch area (outside the repository) for the review-original and freeze hashes, line-ending-preserving edits, the matrix recount and the history and sensitive scans; Claude Code Read/Edit/Write; `python database/validate_docs.py` (read-only). No UI design tool (not a UI task); no web research, package, image, container, hook, MCP, database or credential action.

## 2026-12-04 — DPT-PLAN-011 S11 tools
git (fetch, rev-parse, status, diff, log, show, ls-remote, ls-tree, patch-id, config read; two exact-SHA pushes to new branches; one local commit); gh (auth status, api user, repo view, pr list, pr view, pr create --draft for PR #39 and PR #40); sha256 and Python scripts in the session scratch area (outside the repository) for the private-retention copy check, PR-text extraction, line-ending-preserving edits, the matrix recount and the sensitive scans; Claude Code Read/Edit/Write; `python database/validate_docs.py` (write-blocked). Credential: the Owner account `kraveerachat` under two expired one-time exceptions; no credential created, displayed, copied or reconfigured. No UI design tool, package, hook, MCP, container, database or settings action.
