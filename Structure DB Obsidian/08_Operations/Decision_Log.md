---
id: DPT-OPS-001
project: DoomParfum By TK
type: decision_log
status: draft
owner: project
updated: 2026-11-26
tags:
  - doomparfum
  - operations
  - decisions
  - governance
source_of_truth: "../../README.md"
---

# Decision Log — DoomParfum By TK

## Post-PR13–17 verified integration — 2026-11-13

Owner merge13–17 is verified, including private architecture PR15. No exact individual answer to
DM01–07/OP01–06 has been recorded or inferred. [[Next_Wave_Owner_Decision_Form]] is this wave's single
answer-entry surface, retaining canonical definitions from [[Post_Merge_Owner_Decision_Packet]].
Only actual Owner/date/reference/version/scope answers can change a decision. Source licensor rights
must still be independently evidenced; Owner task approval cannot create third-party copyright.
Current implementation gates remain blocked, independent research/planning continues. No accepted
OD/DEC/ADR is changed; changed recommendations require the appropriate Planning Amendment.


## Post-merge Waves 0–2 — 2026-11-13

Owner merge events9–12 are verified artifact-scope acceptance events, not individual answers to
DM01–07, normalization/closure, app identity, stack/cache/publication or new source/media rights.
Every unanswered choice remains PROPOSED. No accepted OD/DEC/ADR record is changed. A separate
DPT-PLAN-004 answer packet presents recommended options, alternatives, operational impacts and
unchecked answers. Only an actual Owner reply identifying choice/version/scope may update a decision.
DPT-PLAN-005 and006 remain separate Planning Gates. Current facts: [[Post_Merge_Owner_Review_Matrix]].


## 2026-11-13 — Explicit DM and operational proposals, no new acceptance

No individual DM01–07approval text/date/version is recorded. Owner-merged PR4 and the current
review request authorize bounded work, not the proposed numeric weights, closure/fallbacks, lifecycle,
stack/auth/publication/provider or source/image permissions. [[Matching_Owner_Decision_Register]]
states recommendation, alternative, operational effect and exact unapproved status for every row.

[[Matching_Nonadmin_Session_and_Publication_Proposal]] records actual immutable auth_subject and
scope owner/kind constraints: no private membership shortcut or administrative impersonation.
Recommended clean separately approved application-private pilot and alternative auth-model amendment
are proposals only; no current pilot owner, role or assessment changed. [[Matching_Data_Readiness_and_Closure_Gates]]
separates complete-as-reported from chemical/perceptual absence,43proposed duplicate membership views
from retained occurrence evidence, Khamrah conflict, selected-field rights and eligibility.

Independent source acceptance of PR11is not Owner merge, data rights or real-data matching approval.
PR9needs explicit bounded-milestone acceptance before its full-task closeout can change; otherwise
ModeA remains gated. Commons revision bindings authenticate page metadata availability only, not
ownership/effective asset rights. Existing OD/DEC rows and allDM PROPOSED statuses remain unchanged.

## 2026-11-13 — Owner merge event versus individual DM decisions

Verified origin/main aa55f8b59acb0872b3b40273a8cdd25198f3ba27. Human Owner merged PRs1–7;
PR4 GateP is merged, but DM01–07 remain PROPOSED. Historical OPEN/DRAFT/pending statements below
are dated snapshots. No source/asset/publication right, numeric default or application stack is
accepted by inference. All8migrations and every pre-existing immutable receipt remain exact.

Record the Planning Gate merge event only. The explicit post-PR4 request authorizes scoped local
adapter implementation, conservative audits, generic synthetic mathematical primitives and
application-readiness specifications. It does not accept proposed50/30/20,25/37.5/37.5,80/20,
completeness/currentness/freshness thresholds, accord presence/strength fallback, stack/auth,
public sharing, providers or new rights. All DM01–07 remain PROPOSED; no OD/DEC row changes.

[[Post_PR4_Application_Readiness]] records the concise seven-row recommendation/gate matrix.
Selected-field/rights/closure/eligibility/auth gates keep real matching disabled.43duplicate-hold
normalization sidecars are unapproved; Khamrah and21identity conflicts remain unresolved.

## DPT-PLAN-003 decision review — 2026-11-11 / PROPOSED

[[Dual_Mode_Matching_Decisions]] records DM-01..07 for independent modes, labels/weights/coverage,
accord scale/fallback, custom-query rules, current-first grouping and read-only architecture. Confirmed
owner intent is distinct from numerical proposals. No DEC/OD/ADR status or approved source grant changes.
PR #3 NEW-08/09/11 semantic overlap is reconciled against merged upstream context in
[[P2_Post_PR5_Matching_Reconciliation]] after PR #5. DM-01..07 remain PROPOSED; this feature Gate P
is pending. Intake merge does not approve weights, completeness/absence, matching flags or publication.

## Current execution event — verified planning merge / IMP-P1-01

PR #1 owner merge verified at `bffb2fab1918dc5221a6c5da7920168bcae263ca` on 2026-11-10. Gate P is satisfied;
local SQL implementation now belongs to [[IMP-P1-01_Local_PostgreSQL_Schema]], pending its own Human
Owner review/merge. Prior S1/S2/S3 gate/status statements below are historical snapshots. OD-01..06
approval rows are unchanged; no deferred decision is accepted by this event. PostgreSQL 16.15 image
is pinned for this disposable pilot only. Conservative machine-contract findings are documented in
`database/schema_findings.md`; actual SQL/RLS evidence is [[IMP-P1-01_Implementation_Evidence]].
Shared SQL tests do not activate a shared product mode. No cloud/provider/storage/retention/RPO/RTO,
external backup, regional import or unlicensed asset approval is inferred.


> **Document Type:** Architectural & Product Decision Register
> **Source Baseline:** `../README.md` (Section 10)
> **Status:** Active Decision Register

---

## 1. Overview & Rules of Decision Governance

เอกสารนี้รวบรวมการตัดสินใจระดับโครงการ ทั้งในมิติผลิตภัณฑ์ (Product Decisions) และสถาปัตยกรรมทางเทคนิค (Architectural Decisions)

> [!IMPORTANT]
> **กฎการบันทึกสถานะ:**
> - `[CONFIRMED]` คือการตัดสินใจที่ได้รับความเห็นชอบอย่างเป็นทางการจากผู้ใช้แล้ว
> - `[PROPOSED]` คือข้อเสนอทางเทคนิคที่อยู่ในระหว่างรอการรีวิวหรือทดลอง **ห้ามเปลี่ยนเป็น CONFIRMED เอง**
> - ทุกการตัดสินใจต้องระบุบริบท (Context), ทางเลือกที่พิจารณา (Alternatives), และผลกระทบ (Consequences)

---

## 2. Master Decision Register (DEC-001 ถึง DEC-009)

| ID | หัวข้อการตัดสินใจ (Decision Summary) | สถานะ | วันที่บันทึก | เอกสารอ้างอิง |
|---|---|---|---|---|
| **DEC-001** | DoomParfum By TK เป็น Research/Comparison/Collection App ไม่ใช่ E-commerce (ไม่มี Checkout หรือ Payment Gateway) | **CONFIRMED** | 2026-11-10 | [[Vision_and_Scope]], [[Domain_Model]] |
| **DEC-002** | `My Cart` เป็น Saved Items + Buying Sources ในแอป ไม่ใช่การเชื่อมต่อหรือซิงก์ตะกร้า Shopee โดยตรง | **CONFIRMED** | 2026-11-10 | [[My_Cart_and_Ownership]], [[Shopping_Tracker]] |
| **DEC-003** | การเปลี่ยนสถานะสั่งซื้อและครอบครองทำด้วยมือ (Manual Ordered / Owned Status) พร้อมแยก Purchase History ออกจาก Inventory | **CONFIRMED** | 2026-11-10 | [[My_Cart_and_Ownership]], [[Collection_Dashboard]] |
| **DEC-004** | กำหนด Designer/Niche เป็น Reference Scent และค้นหาทางเลือกที่คุ้มค่าในงบเริ่มต้น <= ฿2,000 (ปรับตัวกรองได้) | **CONFIRMED** | 2026-11-10 | [[Vision_and_Scope]], [[Scent_Matching_Spec]] |
| **DEC-005** | แยกมิติประเทศต้นกำเนิด (Origin Country) ออกจากตำแหน่งตลาด (Market Position) ไม่เหมารวมทั้งแบรนด์ | **PROPOSED** | 2026-11-10 | [[Brand_Taxonomy]] |
| **DEC-006** | เริ่มต้นด้วย Rule-Based Scent Matching (Pyramid 40%, Accords 25%, Family 15%, Evidence 20%) แทนการเทรนโมเดล ML ใหม่ | **PROPOSED** | 2026-11-10 | [[Scent_Matching_Spec]], [[Tech_Stack_and_ADRs]] |
| **DEC-007** | นำเข้าข้อมูลเฉพาะจากแหล่งที่ได้รับอนุญาต/ชุดข้อมูลเปิด (Open Datasets/APIs) และการบันทึกของผู้ใช้; ห้าม Mass Scraping | **PROPOSED** | 2026-11-10 | [[Source_Registry]], [[Rights_and_Attribution]] |
| **DEC-008** | สแต็กทางเทคนิคเริ่มต้นเสนอเป็น Next.js (App Router) + PostgreSQL + Drizzle ORM + Docker Compose | **PROPOSED** | 2026-11-10 | [[Proposed_System_Architecture]], [[Tech_Stack_and_ADRs]] |
| **DEC-009** | ใช้ Obsidian Markdown Vault สำหรับ Living Documentation และใช้ GitHub สำหรับ Version Control (Workflow exists; proposed governance acceptance pending) | **CONFIRMED** | 2026-11-10 | [[Project_Index]], [[GitHub_and_Workflow_PENDING]] |
| **DEC-010** | ใช้ Two-Gate Development Workflow (Gate P: Planning PR -> Human Merge -> Gate I: Implementation PR -> Human Merge) | **ACCEPTED BY OWNER MERGE PR #1** | 2026-11-10 | `../DEVELOPMENT_WORKFLOW.md`, [[GitHub_and_Workflow_PENDING]] |
| **DEC-011** | ข้อยกเว้นการ Push Initial Documentation Baseline ขึ้นสู่ `main` โดยตรงเพียงครั้งเดียวสำหรับ Remote ที่ว่างเปล่า | **CONFIRMED** | 2026-11-10 | `../AGENTS.md`, `../DEVELOPMENT_WORKFLOW.md` |

---

## 3. Detailed Decision Profiles

### DEC-001: Research App vs. E-Commerce Platform
- **Context:** การสร้างระบบน้ำหอมอาจทำให้เกิดความเข้าใจผิดว่าจะต้องเชื่อมต่อระบบชำระเงิน ตัดบัตรเครดิต หรือสต็อกสินค้า
- **Decision:** [CONFIRMED] มุ่งเน้นเป็นระบบผู้ช่วยวิจัย เปรียบเทียบ และเก็บบันทึกประวัติส่วนตัว ไม่มีฟังก์ชันสั่งซื้อจริง
- **Consequences:** ตัดความซับซ้อนเรื่อง Payment Gateway, PCI-DSS compliance, นโยบายคืนเงิน, และระบบจัดการสต็อกของร้านค้า

### DEC-002: In-App My Cart as a Bookmark/Shopping Tracker
- **Context:** ผู้ใช้ต้องการรวบรวมน้ำหอมที่เล็งไว้จากคลิปรีวิวและร้าน Shopee
- **Decision:** [CONFIRMED] `My Cart` เป็นเพียงกระดานจดโน้ตรายการเตรียมซื้อ และที่เก็บบันทึกลิงก์ร้านค้าภายนอก
- **Consequences:** ผู้ใช้เป็นผู้กดลิงก์ออกไปซื้อเองที่แอป Shopee

### DEC-003: Manual State Transition & Purchase Record Persistence
- **Context:** เมื่อผู้ใช้ซื้อสินค้าภายนอก ระบบไม่มี Webhook แจ้งสถานะการสั่งซื้อ
- **Decision:** [CONFIRMED] ให้ผู้ใช้กดปุ่ม `Mark as Ordered` และ `Mark as Received` ด้วยตนเอง พร้อมทั้งแยกตาราง `purchase_records` ไม่ให้ถูกลบเมื่อขวดน้ำหอมหมดลง
- **Consequences:** ได้ข้อมูลประวัติศาสตร์การซื้อที่ถูกต้องถาวร เพื่อใช้คำนวณในแดชบอร์ดระยะยาว

---

## 4. Change Notes

- `2026-11-10`: บันทึกการตัดสินใจตั้งต้น DEC-001 ถึง DEC-009 คงสถานะ Confirmed/Proposed ตามความจริงใน README


## Historical P1 planning proposals — 2026-11-10 / DPT-PLAN-001 (current resolution below)

| ID | Proposal | Status | Context / alternatives / consequence |
|---|---|---|---|
| DEC-012 | Evidence-backed normalized SQL, nullable unknowns, concentration/edition scent identity, packaging variants, typed source claims/conflicts | PROPOSED | Real source gaps/collisions invalidate complete flat schema; JSON-only and single-source alternatives considered; more validation/storage complexity; ADR-003 |
| DEC-013 | Local PostgreSQL pilot before Vercel/Supabase or Docker hosting choice | PROPOSED | No DB size/runtime/restore proof yet; managed vs self-hosted alternatives; host requires measured readiness; ADR-004 |
| DEC-014 | Portable image metadata; decide Supabase Storage vs R2 after rights/size/traffic evidence | PROPOSED | Source export lacks photos; choose simplicity vs capacity/egress; per-asset permission remains mandatory; ADR-005 |
| DEC-015 | Independent database and image/object backups, PostgreSQL/Docker restore rehearsal | PROPOSED | DB backups exclude bytes; separate manifests/storage/roles/auth mapping adds operations but tests portability; ADR-006 |

Detailed ADR context/options/consequences and acceptance: [[Tech_Stack_and_ADRs]]. Owner decisions
OD-01..OD-06 remain open in [[P1_Data_Foundation_Plan]]. No proposal is accepted through this log.
The owner's current request authorizes only documentation research, planning branch/push/Draft PR.
No historical bootstrap exception is reused and no implementation/production action is authorized.


## Historical post-review refinements — S2 / 2026-11-10 / PR #1 (current resolution below)

| ID | Recommendation and context | Alternatives / consequence | Status |
|---|---|---|---|
| DEC-016 | Preserve multiple same-record claims via section/field locator + occurrence key; introduce public/shared/private access scopes and scoped overlays | Record/field-only uniqueness loses structured/prose claims; public-entity access inheritance leaks private facts. Non-null scope and composite FKs/RLS/API rules add validation work; shared activation deferred | PROPOSED |
| DEC-017 | Bind image permission to exact scope/asset/source/capture/assessment; own derivative grant and parent transform/output-license review | Source-wide loose rights_id insufficient; new asset_permissions table/expiry/lineage and proxy tests required. No source grant or bucket approval inferred | PROPOSED |
| DEC-018 | Separate TSK-DOC-001 for future documentation CI | Keep current correction Markdown-only; future Actions/tooling/permissions need separate owner-authorized scope | PROPOSED |

Owner recommendations for OD-01..06: [[P1_Data_Foundation_Plan]]. No existing proposed decision is
accepted in S2. At that historical snapshot: repository public, workflow existed, PR #1 was OPEN/DRAFT. Historical bootstrap log
may describe earlier pending states; it does not override these current facts. Immutable receipt
[[2026-11-10_201028_DPT-PLAN-001_P1_Planning]] stays unchanged, no second receipt.


## Current Owner Decisions — S3 / 2026-11-10 / PR #1

Authority: Human Owner's current chat message, “Owner Decision Recording for Planning PR #1”.
Recorded by Codex; approval is explicit owner direction, not agent self-acceptance. This section
supersedes earlier S1/S2 all-PROPOSED/open wording for the bounded scopes below only. Historical
proposal text is retained as history. At S3 recording PR #1 was OPEN/DRAFT and Gate P was pending; the verified owner-merge event above now supersedes that gate status.

| ID | Owner-approved scope | Deferred / blocked boundary | Validation / execution gate |
|---|---|---|---|
| OD-01 | APPROVED — pinned Scento CC BY 4.0 dataset for local pilot with attribution | No broader API/official-site/image grant; no wholesale API catalogue copy | Pin 086769ecf1add770ea6646bd4d88d39f0e7cddeb, preserve attribution/license/change notices; import tests pending; owner merge before implementation |
| OD-02 | APPROVED AS LOCAL IMPLEMENTATION DESIGN TARGETS — perfume identity, source claims, conflict handling and access-scope model | No claim of final SQL/RLS correctness, production readiness or product-facing sharing/auth integration | Actual SQL/FK/uniqueness/conflict/RLS/API isolation tests required, including local public/shared/private primitives; no runtime work in this session |
| OD-03 | APPROVED — disposable local PostgreSQL pilot only | DEFERRED — permanent hosting/provider/region selection and all cloud provisioning | Pin/test local version and disposable environment in a later implementation PR after planning merge; no cloud resources now |
| OD-04 | APPROVED — portable image metadata and rights-validation design | DEFERRED — storage provider; unlicensed asset acquisition NOT AUTHORIZED, blocked until usable rights verified | Exact asset/capture/grant/hash and derivative controls must be tested; design approval grants no new third-party image rights |
| OD-05 | APPROVED — local database/object backup and restore testing | DEFERRED — final retention, RPO/RTO and external backup provisioning | Use local permitted/owned test objects or clearly labeled fixtures; measure restore integrity/time later, no accepted production recovery target |
| OD-06 | APPROVED — international licensed-data pilot | BLOCKED — regional imports until usable rights AND real samples verified | Do not invent Thai/Indonesian facts or use synthetic fixtures as coverage; narrowed pilot need not wait for unavailable regional sources |

Decision crosswalk: DEC-012/016 and ADR-003 accepted as local design targets under OD-02, subject to
actual SQL/RLS tests; DEC-013/ADR-004 accepted only for disposable local PostgreSQL; DEC-014/017 and
ADR-005 accepted for portable metadata/rights design, provider/acquisition excluded; DEC-015/ADR-006
accepted for local recovery testing only. DEC-008's broader web/cloud stack, matching ADR-002 and
DEC-018/TSK-DOC-001 CI proposal are not approved by this decision. Governance status is not changed
by inference. No permanent cloud provider, production schema, source/image grant or recovery target
is accepted beyond the explicit owner scope.

Implementation starts only in a separate task/PR after verified Human Owner merge of the accepted
planning scope. This recording session creates no SQL, database, app code, cloud resource or deployment.
PRODUCTION_MUTATION=NO. Human Owner alone merges. Original immutable receipt remains unchanged;
record this new decision event in task/change/run logs, never create a second receipt.


## DPT-PLAN-002 open decisions — 2026-11-11 (NOT OWNER-APPROVED)
| Decision | Proposed choice | Status |
|---|---|---|
| NEW-01 | Broad regional brand registry, role/taxonomy separated from verified identity, lane priorities/no hard caps | PROPOSED |
| NEW-02 | Source-by-field/use/asset rights gate; unknown=no automation/republish | PROPOSED |
| NEW-03 | Reference/alternative candidate ranking weights + per-region cohorts/min evidence | PROPOSED |
| NEW-04 | Production lifecycle vs per-market availability and historical access | PROPOSED |
| NEW-05 | Owner/admin update job, safe allowlisted promotion, conflict review, bounded scheduling | PROPOSED |
| NEW-06 | Python/Docker/local DB first, measure before choosing hosting/storage | PROPOSED |
Existing OD-01..06 limited approvals retain their current scope. No decision above is accepted by PR creation. See [[DPT-PLAN-002_Focused_Catalogue_Acquisition_and_Automation]].

## 2026-11-11 — verified gates and licensed implementation, no new owner decisions

PR3 is now owner-merged at a908711fb4f37a12fbec3665a461b75c288c7dab after merged PRs1/2. This records
Gate P, not blanket source rights, cloud approval or automatic acceptance of every proposed parameter.
OD-01..06 bounded licensed/local approvals support [[IMP-P1-02_Licensed_Scento_ETL]].1435 source-exact
profiles approved by independently reviewed mapping;44 held. No NEW/DM status is changed here.
PR4 remains Draft; capacity/restore, source-specific regional rights and per-image approval remain
separate. Human Owner reviews/merges implementation. PRODUCTION_MUTATION=NO.

## Owner execution-scope reply — 2026-11-14

Actual Owner reply in the current conversation: “คงทุกข้อ PROPOSED และทำ preparation ต่อ”.
Recorded 2026-11-14T01:59:34.926470+07:00. Execution scope is confirmed as preparation only. No DM01–07/OP01–06 choice,
normalization/closure/source right,session/stack/publication policy or implementation is accepted.
The integrated form remains unanswered for policy choices. Continue authorized independent research,
golden arithmetic,contracts,documentation,review and handoff; stop only dependent implementation.
This records the reply truthfully rather than treating it as acceptance of every recommendation.

## Current explicit Owner direction — post-PR18–21 / 2026-11-14

Authority: full Owner Master Prompt, POST-PR18–21 DEVELOPMENT & CATALOGUE COMPLETENESS WAVE,
1,376 lines/28,635 bytes; SHA256 b459c07e94ff6c68682165c3a166c7965a31b36e39e6a231118c304c1e402b23.
This later instruction supersedes the earlier preparation-only reply **at strategic direction level**.
The earlier reply remains historical evidence. It does not accept unspecified individual options.

**CONFIRMED direction:** prioritize Mode A/B1 before real B2; deterministic/synthetic first; keep
Structural/Query Fit, Data Confidence and Pair Evidence separate; preserve source claims and44holds;
do not infer absence from incomplete lists; initial local-private/no public API/shared cache;
permissioned catalogue enrichment including names,brands,notes andimages; no autonomous Production.

**UNRESOLVED exact choices:** DM03/05 formulas/constants/method/domain/fallback versions;
DM04 taxonomy/scale; DM06 lifecycle/freshness thresholds; OP01 full-task milestone scope;
OP02 closure assertions; OP03 repeated-note/Khamrah normalization; OP04 field/use/audience rights;
OP05 genuine nonadmin binding; OP06 stack/auth/transport/budgets. Individual DM/OP policy rows remain
PROPOSED unless their exact text/version/scope is explicitly answered. No third-party permission,
application principal,source acquisition,cloud or public publication is created by this direction.

Merged PR18/19/20/21 establish plan/research integration at main8c6a8376680c7a10cc3eb4b5cf80afe4376a9282,
not hidden policy defaults. Actual Wave0:55offline methods PASS; fresh leased READ ONLY audit;
all49data/security/application-role fingerprints unchanged. Matching0/holds44 remain unchanged.

## Post-PR22–25 continuation checkpoint — 2026-11-14

Actual main8c6a8376680c7a10cc3eb4b5cf80afe4376a9282 unchanged;22–25OPEN/DRAFT/clean,notmerged.
No formalreviews/comments/checkrollups;noCI PASS or exactOwneranswers. Fresh62offlinecandidate
methodsPASS(55baseline+7invariantsincluded),runtime mainbyte-exact;future/full/live testsNOTRUN.
CurrentDBrevalidationBLOCKED Dockerpipeabsent,no restart/query;03:04BangkokcountsHISTORICALONLY.
[[Post_PR22_25_Owner_Review_and_Unlock]] coordinates exact review/gate/sample/normalization/app
preparation onexistingPR25. AllindividualchoicesPROPOSED,strategicdirectionCONFIRMED. Preserve
receipts/migrations/44holds/matching0/PR8;no secondreceipt/newduplicatePR or implementationunlock.

## Exact Owner acceptance and M1 start — 2026-11-14

Human Owner explicitly accepted M1-NL-TYPED-1 SHA-256
a57f4c56e1068a3d86a99e562b31e5c3923e2d369cb4e812c1dd5f5550a5ada3,
mc-a-notes-layered-p1/config m1-nl-typed-config-1, allocating IMP-MATCH-08 to synthetic-only
pure typed Python. [[M1_Exact_Owner_Acceptance]] records the exact dated scope and exclusions.
This is explicit approval, not an inference from merged PR22–25. Other unaccepted DM/OP/B1,
real-data/source/app policies remain PROPOSED or gated in their own scopes.

Verified main/base0da217671ec6473716eea5947f013d44e6fd91cb includes Owner merges21–25.
Isolated branch codex/imp-match-08-synthetic-m1 starts there; [[IMP-MATCH-08_Synthetic_M1]] is
IN PROGRESS. All five preparation documents and existing immutable receipts/migrations are
preserved. New code/test work uses TDD and requires independent exact implementation review
before agent acceptance/one Draft PR. PR8 stays OPEN/DRAFT/BLOCKED; no timestamp experiment.
No database mutation, real ranking, acquisition, hold/eligibility or Production change.

## Owner M1 merge and B1 preparation — 2026-11-15

Verified PR26Owner merge604d447e599aa8359d3427dfbfbceaac85373e48 at2026-11-14T21:33:25Z
(2026-11-15 04:33:25 Asia/Bangkok). M1 head63cb56c54aacef99fa8937e7a5211acca8ae6a63 has exactly
the same complete Git tree as the merge. Existing M1 code/tests/contract/reports and its one receipt
are unchanged; all22receipts and8migrations are preserved. No M1 test rerun or repeated planning.

[[B1_Contract_Preparation]] is IN PROGRESS in a new detached latest-main checkout. The existing
separate IMP-MATCH-03 B1 task remains gated on one exact Owner contract.80/20 remains PROPOSED.
No B1 implementation branch/runtime/PR/receipt, data/rights/hold/eligibility or Production mutation.
PR8 remains OPEN/DRAFT/BLOCKED at84dccb117971ab65e0bf39fa3d1d84a12d344f8d, with no new causal
timestamp evidence/experiment/fix. Current database counts/role/rights are NOT REVALIDATED.
Historical pending statements and immutable receipts are retained, not rewritten.

## Owner holds implementation pending final review — 2026-11-15

Owner explicitly answered “ยังไม่อนุมัติ implementation”, then agreed in principle with method/config/
IMP-MATCH-03 synthetic-only pure typed scope while requesting a13-point final summary before Exact Approval.
[[B1_Final_Owner_Review_Summary]] now records the exact77bfca59... contract, formulas/examples, schemas,
gates, bounds, deterministic output, future tests, independent125review and exclusions. Contract bytes
and125-review artifact are unchanged. Three fresh literal rational example assertions pass; no B1
evaluator/feature test runs. No implementation branch, source, PR or receipt is created.
The previous question is answered NOT APPROVED; do not treat principle agreement as exact acceptance.
Final Owner Approval is proposed only after the summary is reviewable. Workstreams B/C resumed from
their preserved partial evidence and remain independent in this current wave; no import/asset download.

## Exact B1 Owner approval and implementation start — 2026-11-15

Human Owner explicitly accepted B1-PD-TYPED-1 revision2 SHA-256
77bfca59dab449313eb02def8c30ff355e341a2b88397dbc412a09af970a5977,
mc-b1-pyramid-positive-domain-p1/configb1-pd-typed-config-1/schemab1-pd-typed-schema-1,
IMP-MATCH-03 synthetic-only pure typed Python, including4/5Coverage+1/5Focus and all exact rules.
[[B1_Exact_Owner_Acceptance]] records the actual dated scope/exclusions. This is a new explicit
decision, not inference from prior NO/principle agreement/PR26merge. Frozen contract and preparation
snapshots remain unchanged; prior statements are retained dated history.
[[IMP-MATCH-03_Synthetic_B1]] is IN PROGRESS on codex/imp-match-03-synthetic-b1 from main604d447.
Actual tests/review are pending, no final receipt/PR. Research B/C continues independently;
no acquisition/import/rights/publication,real ranking,DB/Production/44hold/eligibility or agent merge.

## Post-PR27 consolidated planning checkpoint — 2026-11-15

Verified main `8eef8f13265adc14db0cae82ff77cfc4863853ce` includes Owner-merged PR26 (merge604d447e599aa8359d3427dfbfbceaac85373e48) and PR27 (head3ed276f298c082b7450c4bbe338c8965eacc25a7; merge equals current main). Their exact M1/B1 synthetic contracts remain accepted and implemented. Earlier awaiting-review/NOTAPPROVED snapshots are dated history; no broader policy approval is inferred.

[[DPT-PLAN-009_Post_PR27_Next_Wave]] coordinates one docs-only branch `plan/post-pr27-next-wave` and one Draft Planning PR. See [[Post_PR27_Consolidated_Next_Wave_Plan]] and [[Post_PR27_Owner_Decision_Packet]] version POST27-ODP-1. A/B/C preparation is complete; exact A–I choices remain PROPOSED/UNANSWERED. Future IMP-ENR-01 is only a proposed five-record offline preview after exact A/B/I acceptance and planning merge, not an active implementation task.

Source1479/160/420 are pinned raw-file counts, not current canonical DB counts. All44holds,43unapproved normalization proposals and independent Khamrah evidence remain unchanged. All23media leads (17note/6bottle),fourconditionaldossiers and the two-PNG proposal remain references only; no new binaries or grants. No real-data ranking, Full Mode A/B2, source adaptation/import, database or authentication change, API/UI/transport, cloud or Production operation occurred.

Docker client28.3.2 exists but engine pipe is absent: DOCKER_NOT_AVAILABLE / DB_NOT_REVALIDATED. Configured names/mounts and four backup-file metadata hashes are not live service or recovery proof. PR8 stays OPEN/DRAFT/BLOCKED at84dccb117971ab65e0bf39fa3d1d84a12d344f8d, with no new timestamp experiment, speculative fix, integration or receipt. [[DPT-PLAN-009_Post_PR27_Verification]] distinguishes lane checks,194offline regression methods, initial fixture/checker failures, future NOTRUN tests and independent review.

Decision classification: PR26/27 merge events are VERIFIED OWNER EVENTS. The original exact synthetic acceptances remain accepted only in their stated scopes. POST27-ODP-1 A–I recommendations and residual DM/OP choices are PROPOSED, not new Owner decisions. Regional grants require external permission; current DB/role/rights/eligibility facts are NOT VERIFIED. Planning merge alone will not supply those answers.

## Post-PR28 architecture refinement checkpoint — 2026-11-16

Verified main `168715bc9bc5fff968524074257dc106a8a63638` contains Owner-merged PR26, PR27 and PR28. PR28 merged from head `6521c5201f4f4d0e85c4fd8542db222284e96e9e` at UTC `2026-11-15T17:39:38Z`. Its general direction is confirmed; exact POST27 A–I choices are not accepted. POST27-ODP-1 and SHA `0ccf48fa57401635a3f1b5898f4547978ebdc408e522cd3cc52138f3f341b18c` remain unchanged. IMP-ENR-01 is not started.

[[DPT-PLAN-010_System_Architecture_Refinement]] owns one docs-only amendment branch `plan/post-pr28-architecture` and a future Draft Planning PR. [[System_Architecture_Refinement]] joins eight C4-style/sequence diagrams, 30 components and an explicit source dependency DAG, 17 proposed routes retaining the full product roadmap, 28 proposed operation interfaces, strict DTO/state/rights contracts and [[UI_Element_Function_Matrix]]. All UI handlers/application services are PROPOSED, not source APIs. No framework/driver/ORM/auth provider/port/image, numeric transport policy or new rights are selected.

[[Architecture_Alternatives_and_ADR]] recommends retaining CLI now and a Python-first boundary with logically separate UI after exact decisions; [[Architecture_Owner_Review_Packet]] version POST28-ARCH-ODP-1 proposes choices and A–I impacts without answering them. [[Dependency_Based_Implementation_Roadmap]] separates preview, selected fields/eligibility, genuine principal, read service, shell/pages, media, real methods, private records, dashboard and operations. Factual catalogue access does not require real matching eligibility, but it still needs an authorized accessible scope and field rights.

Current code remains approved Python/operator/SQL tooling plus fixed-fixture synthetic M1/B1. Real records must never be relabelled as synthetic. Genuine nonadmin initial LOGIN, object/field/use rights and current snapshots precede restricted lookup/count/page/scoring/bytes; no admin fetch/filter or browser identity claim. Fit, confidence and direct evidence remain separate. Unknown is not zero; incomplete is not absent. No new live DB/source/media/runtime proof is inferred from historical tests or diagrams.

All 24 prior receipts, eight migrations, accepted contracts, 43 proposals, 44 holds and Khamrah evidence are protected. PR8 remains OPEN/DRAFT/BLOCKED at `84dccb117971ab65e0bf39fa3d1d84a12d344f8d`; no temporal/replay experiment or speculative fix. No acquisition, image bytes, normalization, hold/eligibility change, API/UI/auth/cache/service-worker/framework implementation, installation/configuration, database operation, cloud, Production mutation or agent merge. [[DPT-PLAN-010_Architecture_Verification]] records actual research/static/independent evidence and future NOT RUN tests separately.

Decision classification: PR28 merge is a VERIFIED OWNER EVENT. The new request confirms direction but explicitly withholds exact A/B/I implementation approval. POST28-ARCH-ODP-1 choices and ADR-ARCH-POST28-1 are PROPOSED/UNANSWERED, not accepted by the coordinator. Historical offline-first/stack suggestions are not application/privacy/provider defaults. No new source or asset permission exists.

## DPT-PLAN-010 independent architecture checkpoint — 2026-11-16

Source `68488586be1a3e2edf280dd3eb4a3d16dccd5d60` independently re-reviewed: four initial P2 design findings resolved, four companion correction groups reviewed, zero open documentation findings; 13 named static verification groups. See [[DPT-PLAN-010_System_Architecture_Refinement]] and [[Architecture_Independent_Review.json]]. All new design choices remain PROPOSED; no Owner option acceptance, IMP-ENR-01 start, implementation or Production change. Original failed findings/oracles remain retained. Draft/receipt/handoff publication follows separately.

## Draft publication and immutable planning receipt — 2026-11-16

[PR29](https://github.com/kraveerachat/DoomParfum-By-TK/pull/29) is OPEN/DRAFT; base `168715bc9bc5fff968524074257dc106a8a63638`, pre-receipt publication `938d0d1c9af89a1d857fef54ff041a55302a8a65`, independently reviewed source `68488586be1a3e2edf280dd3eb4a3d16dccd5d60`. One planning-readiness receipt: [[2026-11-16_223118_DPT-PLAN-010_Architecture_Planning]]. Old24 receipts/eight migrations/source/contracts remain unchanged. This records planning readiness only, not Owner acceptance or implementation. Final publication HEAD is in the live PR description/external handoff registry; the receipt will not be rewritten.

Exact changed paths: [[Architecture_File_Manifest.json]]. Fresh final metadata verification and candidate ZIP validation follow; ZIP readiness is not claimed in this checkpoint. All new Owner ARC/A–I choices remain PROPOSED; IMP-ENR-01 not started. PR8 blocked;44 holds/rights/eligibility unchanged; no Production mutation.

## IMP-ENR-01 exact Owner authority and preimplementation gate — 2026-11-17

Current user-provided master prompt explicitly accepts POST27-ODP-1 **A-PREVIEW-5 / B-PINNED-PREVIEW / I-IMP-ENR-01**, ENR-PINNED-SCENTO-1 revision1, frozen data-note canonical SHA256 `053a7583d33beaa103e4cb94781991504aa6eee4b380fefe7cc1d2095f2c71d5`, packet SHA256 `0ccf48fa57401635a3f1b5898f4547978ebdc408e522cd3cc52138f3f341b18c`, transform `enr-pinned-scento-preview-1` and schema `enr-pinned-scento-preview-schema-1`. Only exact five-record/46-field local unselected preview is authorized. Frozen proposal files remain unchanged; this dated decision supersedes only their earlier A/B/I unanswered state. No separate unseen chat statement, human reviewer identity, other policy/ARC acceptance or new source rights are fabricated.

Merged PR28/29 and actual main81b281 satisfy Planning Gate. Fresh independent `/root/enr_architecture_compatibility` review permits bounded TDD; named `/root/enr_independent_data_review` role was assigned before implementation under the current delegated review instruction. Human/canonical acceptance remains pending. Six source pins/sidecars and25prior receipts/eight migrations verified. Current DB/Docker not probed; no service start. Existing tools only; no install/configuration.

Task/branch/source/tests/results: [[IMP-ENR-01_Pinned_Scento_Offline_Preview]], [[IMP_ENR_01_Preflight.json]], [[IMP_ENR_01_Architecture_Compatibility]]. No runtime PASS or final implementation readiness at this checkpoint. PR8 blocked;43proposals/44holds/Khamrah/rights/eligibility untouched; no API/UI/DB/acquisition/real matching/Production or merge.

## IMP-ENR-01 current delivery checkpoint — 2026-11-17

Exact corrected source 4fdbd29b3f345fcbce3eb08862748672657ef22c: independent implementation finding resolved,249offline methods passed,46data slots match with43DEFER/3UNKNOWNsemantic outcomes. One actual ignored private preview is active; no canonical/DB/rights/hold/eligibility/app activation. See [[IMP-ENR-01_Pinned_Scento_Offline_Preview]], [[IMP_ENR_01_Implementation_Boundary]] and exact review/regression evidence. Draft PR/sole receipt/handoff publication follow as delivery steps; Human Owner alone reviews/merges. A/B/I approved only for boundedpreview; other choices remain proposed.

## Draft PR30 and sole implementation receipt — 2026-11-17

[PR30](https://github.com/kraveerachat/DoomParfum-By-TK/pull/30) OPEN/DRAFT, pre-receipt publication9003d08889785fd7f47e3297abacf8531a5ba1a2, reviewed/tested runtime4fdbd29b3f345fcbce3eb08862748672657ef22c. Source/data agent checks complete; Human/canonical acceptance and merge remain PENDING. Sole immutable receipt [[2026-11-17_040641_IMP-ENR-01_Pinned_Scento_Offline_Preview]], all25old receipts unchanged. [[IMP_ENR_01_File_Manifest.json]] lists exact final paths. Final metadata parity/ZIP delivery proofs live outside the frozen ZIP and in PR description; this checkpoint does not claim future archive verification. No source/rights/hold/eligibility/Production expansion. Human Owner alone merges.

## DPT-PLAN-011 post-PR30 authority and new proposals — 2026-11-17

Confirmed event, not policy inference: Owner merged PR30 at4f23cbc858dd818b149674342bfa504e78930088 (UTC05:51:40Z / Bangkok12:51:40). Its accepted offline preview and historical synthetic M1/B1 scopes remain unchanged. Current Owner master prompt authorizes integrated docs/research/static checks/independent review/one Draft Planning PR and handoff synchronization, not implementation or operational/source rights.

New packet [[Post_PR30_Owner_Decision_Packet]] POST30-ODP-1: DATA-01..05, APP-01..07, MEDIA-01..02 and SEQ-01 all **PROPOSED / UNANSWERED**; Owner answers are null. No generic approve-all. A design answer cannot create canonical ACCEPT, completeness, normalization/hold release, image rights, credentials, runtime framework selection or Production authority. Exact packet/hash freeze follows completed independent review; material change needs a new revision/hash and Owner acceptance.

Current data dossier remains43DEFER/3UNKNOWN/0ACCEPT; all44holds/43proposals/Khamrah unchanged. Existing dpt_runtime broad grants/internal adapter are not accepted minimal app authority. Recommend separately accepted genuine initialLOGIN/new private scope and grant/repository contracts before intake, reviewed factual display independent of real eligibility, and placeholders before media. These are recommendations only; no option accepted on behalf of Owner.

## Independent planning review and proposal freeze — 2026-11-17

Original full planning review416/0 at012859 is preserved in [[Post_PR30_Initial_Planning_Review.json]]. Coordinator pre-freeze guard subsequently found P30-INT-001: a Windows checkout CRLF annex hash was incorrectly labelled canonicalLF. Freeze stopped before writes. The correction normalizes checkout bytes to the unchanged Git blob and updates hash references only; all15decision objects and other annexes are unchanged. [[Post_PR30_Integrity_Correction.json]] retains the failure and original review false negative. Focused independent re-review at exact corrected checkpoint `53555db12f179c490ef5d4adfb7eadde62af0a58` passed81checks/0failed/0openfindings, closing that blocker. [[Post_PR30_Independent_Planning_Review.json]] binds actual original final report SHA256be224671b6f0d5e8d1679614e44755bb53db75f9b619cf14ad3a14a2539dfddf. Sixteen official-text observations/12manual groups belong to initial review and are not rerun or added to focused counts. Original416report, failed freeze, reviewer77/2 stat-only attempt, exact before bytes and coordinator661/1 UNANSWERED-oracle error remain retained. Git stat-only refresh changed no bytes/HEAD/config. No runtime or Owner policy changed.

POST30-ODP-1 revision1 is now integrity-frozen after that review, canonical packet SHA256 `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c`; [[Post_PR30_Packet_Freeze.json]] binds all9normative annexes. Every one of15newdecisions remains PROPOSED/UNANSWERED, not accepted. Framework/provider/version and exact operational/security/source/media contracts remain unselected/gated. No human ACCEPT or runtime operation follows from freeze.

Actual [Draft PR31](https://github.com/kraveerachat/DoomParfum-By-TK/pull/31) is OPEN/DRAFT, base `4f23cbc858dd818b149674342bfa504e78930088`. Initial published source is the reviewed checkpoint above; later metadata-only commits are recorded in the current PR/handoff registry. Agent-side planning review is complete; one immutable readiness receipt and final metadata/archive verification follow actual checks. No future ZIP PASS is claimed here. Historical249methods NOT RERUN, currentDB NOT REVALIDATED,44holds/43proposals/Khamrah/rights/eligibility unchanged; PR8blocked. Human Owner alone answers decisions and merges.

## DPT-GOV-WORKFLOW-001 — proposed governance amendment, 2026-11-20

**PROPOSED, not an Owner decision.** The agent proposes the task-intake classification (A continuation / B new task / C planning amendment / D read-only review), the PR reuse and non-reuse rules, the required session fields and locations, the read-only reviewer exception, the public-repository evidence rules and the credential boundary for remote writes. All are drafted in `AGENTS.md` §2.1/§8.1 and `DEVELOPMENT_WORKFLOW.md` §3.6/§4.3–§4.5/§5.6/§5.7/§6.2.1. They become governance only when the Human Owner merges the Planning PR. The Two-Gate workflow and every existing rule are unchanged. No DPT-GATE-012 item (Q-F, Q-H, BatchA, U01 implementation) is decided. See [[DPT-GOV-WORKFLOW-001_Task_PR_Routing_and_Obsidian_Reporting]].

### DPT-GOV-WORKFLOW-001 — S3 addition, 2026-11-20

**Owner directive received in the session; proposed governance text, not yet in effect.** The Owner directed, in the 2026-11-20 S3 session prompt, that agents publish their own task branches and Draft PRs and that every meaningful session keep a dual Markdown execution report. The agent drafted these as `DEVELOPMENT_WORKFLOW.md` §4.7 (dual execution reports) and §5.6 (responsibility split, agent publishing identity, `AGENT_CREDENTIAL_REQUIRED`), with summaries in `AGENTS.md` §8.1. The rules take effect when the Owner merges this Planning PR. Still open, for the Owner: which agent publishing identity to provision (GitHub App or dedicated machine user) and the repository rules on `main`. Nothing about DPT-GATE-012 is decided. See [[DPT-GOV-WORKFLOW-001_Task_PR_Routing_and_Obsidian_Reporting]].

## DPT-GOV-WORKFLOW-001 — Owner GitHub publishing policy — 2026-11-21 S4

Owner decisions given in the agent chat on 2026-11-21 (the channel is not independently authenticated):

- **Hybrid GitHub workflow.** The default is a dedicated, appropriately restricted agent GitHub identity whenever one is available. As an exception, the Owner may authorize specific operations through the Owner's own login, case by case. Each exception is limited by repository, branches, allowed operations, duration or session, and prohibited operations, and it is never permanent.
- **First exception (used in S4 here and in DPT-GATE-012 / U01 S7):** Owner login; this branch and `docs/dpt-gate-012-security-history`; push, one Draft PR each to `main` ([PR33](https://github.com/kraveerachat/DoomParfum-By-TK/pull/33), [PR32](https://github.com/kraveerachat/DoomParfum-By-TK/pull/32)), documentation checkpoints, verification. Prohibited: push to `main`, merge, auto-merge, force-push, branch deletion, settings, ruleset or credential changes, production or security-gate operations, unrelated writes. It expires when both PRs and checkpoints are complete.
- **Proceed despite the missing "Restrict updates" rule** (explicit Owner confirmation). It is an **OPEN configuration item**: resolve it before granting any write-capable agent identity and before the final merge.
- **Residual risk:** an administrative Owner credential was used, with its limits enforced by agent procedure rather than technically. Owner-account authorship is not security attestation.
- **Effect on this PR:** DW §5.6 already treats Owner-run publication as an exception. Explicit Hybrid wording is an Owner review point; it is not changed here.

## DPT-GOV-WORKFLOW-001 — Owner reporting model — 2026-11-22 S5

**Owner instruction received in the agent chat (not independently authenticated; provisional until this PR is merged):**

- Every meaningful writable agent session keeps one full execution report, one short session summary and one update of the living canonical task overview, all in `Structure DB Obsidian/`, public-safe or sanitized.
- Sensitive full reports and private security artifacts go only to a separately Owner-approved private vault outside every Git repository, never to public GitHub, and no longer to persistent `Downloads` mirrors. The S3 dual-report rule is withdrawn.
- The private vault's existence, custody and backup status are recorded in the Owner's private OCD record, without publishing its path; until verified they are PENDING.
- The final immutable receipt remains one per completed reviewable task.
- Prefer Claude Code for high-complexity architecture, security and history work and Codex for bounded implementation, tests and fixes, without waiving approval gates or reviewer independence.

Proposed governance text: DW §4.7 and AGENTS §8.1 (S5). In effect only after the Owner merges PR33. See [[DPT-GOV-WORKFLOW-001_Task_PR_Routing_and_Obsidian_Reporting]] Session S5.

## DPT-GOV-WORKFLOW-001 — one-time publication of the S5 checkpoint — 2026-11-22 S6

**Owner decision given in the agent chat on 2026-11-22 (the channel is not independently authenticated):** a second one-time, narrowly scoped exception under the Hybrid policy (2026-11-21 S4 entry above).

- **Allowed:** with the Owner's GitHub login, push the existing S5 commit `8902bb7` to `plan/agent-workflow-pr-routing` and update the [PR33](https://github.com/kraveerachat/DoomParfum-By-TK/pull/33) description from the prepared public-safe body; verify the result.
- **Prohibited:** additional commits or branches, merge, auto-merge, force-push, changes to `main`, repository settings or branch protection, PR32, PR8, the r14 worktree, private security artifacts, and runtime, Docker, database or security tests.
- **Expiry:** immediately after that publication. It was used once (Session S6 records the outcome) and does not cover the S6 checkpoint.
- **Not decided here:** how the one approving review required by the `main` rules is obtained, and whether "Restrict updates" is configured before the merge. Both remain Owner decisions.

## DPT-GATE-012 / U01 decision state, recovered — 2026-11-20

Recorded by `DPT-DOC-RECOVERY-001`. No decision ID is allocated, and nothing here is an Owner decision.

**VERIFIED OWNER EVENTS relevant to U01:** none. The only verified event in this history is the GitHub merge of PR31 (2026-11-17T14:02:10Z at `183f1d857d83b64819762a2237c908fb95e36cb4`), which approved the POST30-ODP-1 planning packet for review only and decided nothing about U01.

**Owner directions reported by agents, not independently verified:** "Owner items 1–5" applied in r3 (reported by the r3 author); the r10 output folder and the instruction to proceed without the frozen r8/r7 copies (reported by the r10 author); the review and recovery assignments for r7–r11. Under r11 PG-1, a chat or GitHub action is not proof of an Owner decision.

**PROPOSED / PENDING (unchanged):** approval of any revision r1–r11; Q-F; BatchA with acknowledgements of the R7-IR-08 availability, SHA-1 object-identity and pre-OP-1 governance-channel residuals; Q-H rows; Planning PR for U01 (W-01); BatchB; OP-1 (E1–E10), OP-2 (F1–F12), OP-2-TOOL; Q-A1…Q-A7, Q-B…Q-G; DATA-01, DATA-04, D3/SEQ-01, CONTRACT, TASK-ID. Contract recommendations (OP1-A/OP2-A dedicated machine, `sk-ssh-ed25519`, validity windows, MANUAL preparation) and the r11 review's recommendations (narrow r12; different-model or human reviewer; OPR-1/OPR-2/OPR-3) are proposals only.

**Gate state:** latest candidate r11; latest review CONDITIONAL, advisory; G-IND NOT SATISFIED; R11-IR-01 and R11-IR-02 OPEN; r12 NOT STARTED; implementation NOT AUTHORIZED. See [[DPT-GATE-012_U01_Security_Gate]].

## DPT-GATE-012 / U01 decision state — 2026-11-20 S4

No decision ID is allocated, and nothing here is an Owner decision.

- **Owner directions reported through the agent chat channel, not independently verified:** commission r12 and prepare it in a new session; keep one main Draft PR for the U01 documentation workstream; Option A, a dedicated GitHub App or agent identity for publication; keep DPT-GOV-WORKFLOW-001 as a separate PR.
- **PROPOSED / PENDING (unchanged):** approval of any revision r1–r12; the r12 reviewer; Q-F; BatchA and its acknowledgements; Q-H; BatchB; OP-1 (E1–E12 in r12); OP-2; Q-A1…Q-A8; CONTRACT.
- **Gate state:** latest candidate r12 (PROPOSED, not reviewed); latest completed review r11, CONDITIONAL and advisory; G-IND NOT SATISFIED; R11-IR-01…09 ADDRESSED IN PROPOSED TEXT only; implementation NOT AUTHORIZED. See [[DPT-GATE-012_U01_Security_Gate]] §7.1.

## DPT-GATE-012 / U01 — Owner publication decision — 2026-11-21 S7

Owner decisions given in the agent chat on 2026-11-21 (the channel is not independently authenticated):

- **Hybrid GitHub workflow.** Agents use a dedicated, restricted GitHub identity when one is available. The Owner's own login may be used only through explicit, case-by-case exceptions limited by repository, branches, operations, duration and prohibitions. An exception is never permanent.
- **One-time publication exception (used in S7).** Owner login, repository `kraveerachat/DoomParfum-By-TK`, branches `docs/dpt-gate-012-security-history` and `plan/agent-workflow-pr-routing` only. Allowed: push both branches; one Draft PR each to `main` (results: [#32](https://github.com/kraveerachat/DoomParfum-By-TK/pull/32), [#33](https://github.com/kraveerachat/DoomParfum-By-TK/pull/33)); documentation checkpoints to the same branches; verification. Prohibited: direct push to `main`, merge, auto-merge, force-push, branch deletion, settings, ruleset or credential changes, production or security-gate operations, unrelated writes. It expires when both PRs and checkpoints are complete, and it does not authorize future sessions or identities.
- **Proceed despite the missing "Restrict updates" rule** (explicit Owner confirmation). The rule is recorded as an **OPEN governance/security configuration item**, to be resolved before granting any write-capable agent identity and before the final merge. Owner-only merge enforcement is not complete.
- **Residual risk accepted by the Owner:** an administrative Owner credential was used, with its limits enforced by agent procedure rather than technically. The PRs are Owner-authored, which is not security attestation (PG-1). No independent trust root is established.

Unchanged: r12 PROPOSED; independent review PENDING; G-IND NOT SATISFIED; Q-F PENDING; BatchA and Q-H NOT AUTHORIZED. See [[DPT-GATE-012_U01_Security_Gate]] §16.

## DPT-GATE-012 / U01 — Owner private-storage decision — 2026-11-22 S8

Owner decision given in the agent chat on 2026-11-22 (the channel is not independently authenticated; provisional under PG-2):

- **Private vault.** Full private U01 contracts, author tooling and complete author reports go to a new, dedicated private Obsidian vault outside every Git repository (path deliberately not published). The public project vault receives only separately written, sanitized summaries that cite hashes.
- **No new Downloads copies.** From r14 onward, no new persistent copy or handoff folder is created in the download folder; existing Downloads files are read only as historical inputs.
- **Open governance item:** the unmerged DPT-GOV-WORKFLOW-001 amendment (Draft PR #33) still names `Downloads\<TOPIC_ID>\Responses\` for private reports; the Owner decides how to align it.

Unchanged: r14 PROPOSED; independent review PENDING; G-IND NOT SATISFIED; Q-F PENDING; BatchA, BatchB and Q-H NOT AUTHORIZED. See [[DPT-GATE-012_U01_Security_Gate]] §17.

## DPT-GATE-012 / U01 — documentation closeout scope — 2026-11-22 S9

**Owner instruction given in the agent chat on 2026-11-22 (the channel is not independently authenticated; provisional under PG-2):**

- [PR #32](https://github.com/kraveerachat/DoomParfum-By-TK/pull/32) is completed as a **SECURITY_DOCUMENTATION_SNAPSHOT / PROPOSED DESIGN / NOT APPROVED**: its criterion is an accurate, public-safe record of the U01 history and continuation plan, not security approval. Merging it confirms only the documentation snapshot.
- Status to record: latest candidate PROPOSED r14, NOT APPROVED; R13-IR-01/02/03 addressed in proposed text, independent disposition pending; R14-AR-01 author-identified LOW, proposed correction, independent disposition pending; G-IND NOT SATISFIED; Q-F PENDING; 0 of 169 acceptance specifications executed; no security implementation authorization.
- Integrate the merged `main` by a non-destructive merge that keeps both histories; no rebase, reset or force-push; no r15, runtime test, Docker or database operation for the closeout.

**Not decided here:** the r14 reviewer, Q-F, every later gate, the PR8 disposition and the overall handoff PR. See [[DPT-GATE-012_U01_Security_Resumption_Handoff]] §5.

## PR8 / IMP-P1-04 disposition — 2026-11-23 (closeout Stage 4)

**Owner decision given in the agent chat on 2026-11-23 (the channel is not independently authenticated; provisional under PG-2):**

- Accept the Stage 3 recommendation ([[2026-11-23_IMP-P1-04_S6_Report]]) to **defer [PR #8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) without merging**, but **keep PR #8 OPEN / Draft** instead of closing it. This overrides the closing step of Stage 3 disposition A; the proposed closing comment is not posted.
- Record PR #8 as BLOCKED / DEFERRED / NOT MERGED / NOT ACCEPTED. Its branch, source code and historical evidence stay preserved for future reassessment. No timestamp fix, database experiment, rebase, merge or push.

**Not decided here:** PR #8 reassessment; TSK-101 retirement or re-scoping; any UI, backend or ORM selection (POST30-ODP-1 stays unanswered); the first web task's scope. See [[2026-11-23_DPT-DOC-004_Overall_Project_Handoff]] §7.

## DPT-PLAN-012 design-planning decisions — 2026-11-23

The Owner confirmed the attached luxury editorial direction in chat: ivory/ink, muted gold, deep navy, serif display, readable sans, generous spacing and restrained motion. This confirms the direction to propose, not rendered acceptance. [[Luxury_Frontend_Acceptance_and_Task_Map]] records LF-OD-01…05. Exact routes/tokens, isolated Next.js stack and loopback Docker runtime remain PROPOSED until Gate P. Public link access/noindex is a future preference; Cloudflare deployment remains separately gated. Gold `#AD9361` on ivory measures 2.706:1 and is restricted to decorative use; readable gold is separately proposed. No prior decision, U01 contract or data permission is changed.

## IMP-WEB-01 decisions — 2026-11-24

Owner-verified (chat, 2026-11-24): consolidate LF-01 to LF-04 into one implementation task with LF-05 as a separate gate; one Docker Desktop launch. PROPOSED, awaiting the Owner: the deviations numbered 1 to 7 in [[2026-11-24_IMP-WEB-01_S1_Report]] (route-loading behavior, hero padding, fixed optical size, dialog exit, accord descriptors and sort options, link size, house-label position).

## IMP-WEB-01 S3 decisions — 2026-11-25

Owner-verified (chat, 2026-11-25): one bounded stop and replacement of the `doomparfum-web` preview for A11, ending on the S3 image. PROPOSED and PENDING: deviations 1 to 7, the S2 interpretations, the S3 no-script row and method refusal, the response-header exceptions and A05 deferral, as listed in [[2026-11-25_IMP-WEB-01_S3_Report]].

## 2026-11-25 — IMP-WEB-01 S4 recovery/publication reconciliation

Verified Owner decisions from the actual PR36 body at published cda91ff, plus current explicit recovery/records instruction. Earlier PENDING rows are dated history, not current decisions.

| # | Item | Decision |
|---|---|---|
| 1 | Route loading retains the current page | ACCEPTED |
| 2 | Responsive hero padding takes precedence over the conflicting fixed padding and viewport requirements | ACCEPTED |
| 3 | Fixed optical font size | ACCEPTED |
| 4 | No Radix overlay part | ACCEPTED |
| 5 | Accord descriptors and sorting behavior | ACCEPTED |
| 6 | 16px text links | ACCEPTED |
| 7 | House-label position | ACCEPTED |
| 8 | Tablet 4:3 imagery, horizontal third Featured entry, `proxy.ts` redirect architecture | ACCEPTED |
| 9 | No-JavaScript navigation fallback, HTTP 405 for unsupported write methods | ACCEPTED |
| 10 | Documented framework/HTTP-layer header and redirect exceptions | ACCEPTED, loopback-only synthetic preview |
| 11 | Unavailable A05 manual checks | EXPLICITLY DEFERRED for this stage; A05 stays PARTIAL |

Scope: current loopback synthetic mock only. No full WCAG/final acceptance/Production/public exposure/real-data rights. The initial publication exception was used/exhausted. Current new exception authorizes one records-only commit/normal push plus corresponding PR36 description update, using existing Owner authentication only because no approved agent identity is available; no continuing authority after completion. No final receipt; no agent merge. [[IMP-WEB-01_Luxury_Frontend_Docker]], [[2026-11-25_IMP-WEB-01_S4_Report]], [[2026-11-25_IMP-WEB-01_S4_Summary]].

## 2026-11-26 — IMP-WEB-01 S5 and Frontend V1.1 gates

Owner-verified (chat, 2026-11-26): the V1 visual baseline is accepted as the foundation for future improvements; V1 is closed on PR #36 (Gate A) before a docs-only Planning Amendment (Gate B) and the V1.1 implementation (Gate C); only the Owner merges. PENDING: Owner final acceptance by merge, publication of the S5 checkpoint, and every V1.1 choice, including the Thai display font. [[IMP-WEB-01_Luxury_Frontend_Docker]], [[2026-11-26_IMP-WEB-01_S5_Report]], [[2026-11-26_010500_IMP-WEB-01_Luxury_Frontend_Docker]]

## 2026-11-26 — DPT-PLAN-013 Frontend V1.1 amendment

Verified event: the Owner merged PR #36 as `ab3351a8432d1d6664a6b4281784cfea56b0b9fa`, which accepts V1 as the baseline; A05 stays PARTIAL.

Owner-directed in the V1.1 instructions (effective when the amendment is merged): upgrade, not redesign; V11-OD-02 English paths kept and Thai under `/th`, no cookie or storage; sticky header with stable height as the default; language control after Profile; V11-OD-07 wordmark kept; fictional proper names unchanged; Trirong not approved; no Thai display font before rendered comparison; one amendment and one implementation task.

Agent proposals for Owner review, with reasons in [[DPT-PLAN-013_Frontend_V1_1_Amendment]]: measured color roles (3.1); specimen outside the application (3.4); two root layouts proven by a spike (4.2); server-only Thai overlay instead of changed fixture fields (4.3); language switch as a document navigation that resets typed text (4.4); English results unchanged by Thai text (4.5); header layer 20 instead of the proposal's 40, which equals the scrim (5.1); label in name for TH and EN (5.2); H1 outline contract from a reproduced case (6.1).

Rejected from the proposal: `dp_locale` cookie, `/dev/type-specimen` route, underline-only selects and hidden help as defaults, per-section uppercase eyebrows, recommendation list, filter bottom sheet, one PR per item. OPEN: V11-OD-01, 03 to 06, 08 to 12. [[DPT-PLAN-013_Frontend_V1_1_Design_Upgrade]]

## 2026-11-26 — IMP-WEB-02 CP4 (no new decision)

Verified: PR #37 merged; Owner authorized Gate C, the V11-OD-11 font download, the local rule update and preview replacement. Agent-side technical choices inside the merged contract are recorded in [[2026-11-26_IMP-WEB-02_S1_Report]] (two root layouts, static `unavailable` route, `scroll-margin-top` instead of `scroll-padding-top`, U+2060 in one Thai heading). OPEN for the Owner: T1–T8, V11-OD-03, 04, 08, 10 ([[IMP-WEB-02_CP4_Owner_Review]]). [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-26 — IMP-WEB-02 CP4 answered by the Owner

Owner-verified (chat, 2026-11-26): T1 Fahkwang 300; T2 C centred hero; T3 B record sheet; T4 B compact toolbar; T5 A stable header; T6 A compact language link; T7 A equal columns (the CP4 6/3/3 render was reported identical to the default; the Owner chose the default regardless); T8 B square corners; V11-OD-08 BY TK 11px; V11-OD-03 Thai terms ท็อปโน้ต / ฮาร์ตโน้ต / เบสโน้ต, โน้ตทั่วไป, ตระกูลกลิ่น, แอคคอร์ด, โครงสร้างกลิ่น 3 ระดับ, สำรวจตามตระกูลกลิ่น, เกี่ยวกับเรา, ไม่ได้ระบุ, ไม่มีรายการ; V11-OD-04 family and accord labels stay Latin; V11-OD-10 no English Paper study L this round. This supersedes "OPEN for the Owner" in the CP4 entry above. Not decided: line-by-line acceptance of the Thai drafts; A05 deferral for this stage; publication. [[IMP-WEB-02_Frontend_V1_1]]

## 2026-11-28 — IMP-WEB-02 S9: experimental globalNotFound (Owner-authorized, bounded)

Owner instruction "IMP-WEB-02 — Final 404 Resolution and Closeout" (2026-11-28): authorizes the S7-tested correction (experimental `globalNotFound` + proxy rewrites) for the pinned Next.js 16.4.6 and the local mock frontend only. No dependency upgrade, other experimental feature or routing restructure. **Condition: reassess compatibility before any future framework upgrade, live data or production deployment.** This is a deviation from the 404 mechanism stated in DPT-PLAN-013 4.2: two root layouts stay, and the 404 path changes. It is recorded here as the Owner's decision; no planning amendment was requested. The Owner also accepted the V1.1 visual design as the initial baseline (S8). [[2026-11-28_IMP-WEB-02_S9_Report]]

## 2026-11-28 — IMP-WEB-02 S10: final Owner acceptance and one-time publication

Owner instruction "IMP-WEB-02 Final Closeout and One-Time Publication Authorization" (2026-11-28):

- Frontend V1.1 is accepted as the initial visual and functional mock baseline. T1–T8 are final for this stage. The 192 Thai decisions are approved. Fictional proper names and family/accord labels stay as approved. The reviewed Thai search behavior is accepted. The 404 correction is accepted for the current pinned local mock scope. A05 stays PARTIAL with the stage deferral. A11 evidence is accepted where applicable.
- The physical Notes Win+Shift+S check is **explicitly deferred** for this stage: NOT RUN / OWNER-DEFERRED, not PASS. The earlier screenshot stays a separate observation.
- Future UI/UX refinement is deferred until representative real data and working features exist. No WCAG or production-readiness claim.
- **One-time publication authority:** local closeout commits, one normal push of `feat/frontend-v1-1-design-upgrade`, and exactly one Draft PR to `main`.
  - Prohibited: merge, force push, push to `main`, Ready for Review, other PRs, settings/rulesets/permissions, unrelated work, deployment and later cycles.
  - It expires once the push and the PR are done.
- **Owner-login exception (Hybrid GitHub workflow, 2026-11-21):** no agent publishing identity exists. The instruction said not to assume a credential exception, so the agent asked; the Owner confirmed in the session "Yes, my login, this push only". The exception is limited to this repository, branch, push and Draft PR. `AGENT_CREDENTIAL_REQUIRED` stays open for later publications.
- The `globalNotFound` conditions of the S9 entry stand; the mock-slug handling is not the live-data route-resolution contract. [[IMP-WEB-02_Frontend_V1_1]], [[2026-11-28_IMP-WEB-02_S10_Report]]

## 2026-11-28 — DPT-PLAN-011 S2: APP decision preparation (nothing accepted)

- **Prepared, not answered:** [[Post_PR30_APP_Decision_Brief]] for APP-01 to APP-07 of POST30-ODP-1 r1 (SHA-256 `e828e094…ed27c`, verified with 9/9 annexes). All 15 rows stay PROPOSED / UNANSWERED; nothing OWNER-ACCEPTED.
- **PROPOSED planning amendment:** APP-03 `SEPARATE-UI-SERVER(new contract)` with [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1, `62a60760…d54c`): the accepted Next.js V1.1 frontend as a presentation-only UI server; the Python read service is the sole authority; live 404 decided before streaming; LR-08 mechanism open. This differs from the packet recommendation `APP03-COHOSTED-MINIMAL`.
- **FastAPI** remains an evaluated candidate (no version selected); a strict pre-parse layer and explicit connection lifecycle are required mitigations.
- **Discrepancy flagged:** DATA-01, DATA-04 and SEQ-01 stay inside the U01 BatchA gate, not the IMP-WEB-02 packet's suggested order. Operational / implementation authorization: NONE. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-29 — DPT-PLAN-011 S3: Owner APP decisions recorded; APP-03 revision requested

- **Owner decisions (exact wording in [[Post_PR30_Owner_Decision_Register]], register revision 1):** APP-01, APP-02, APP-04, APP-05, APP-06, APP-07 ACCEPT-DESIGN, each with operational / implementation authorization NONE. APP-03 REQUEST-REVISION of POST30-APP03-SUS-1 (`62a60760…d54c`), scope SUS-IR-01 to SUS-IR-06; **APP-03 NOT ACCEPTED**. DATA-01 to DATA-05, MEDIA-01, MEDIA-02 and SEQ-01 UNANSWERED. Directions: evaluate LR-08-B; keep Notes. Decision time NOT CONFIRMED (chat instruction, provisional); no signature.
- **Prepared, not accepted:** SUS-1 revision 2 (`077238c7…5f3b`), POST30-STACK-ADR-1, POST30-U03-CONTRACT-1. No implementation authorized. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-30 — DPT-PLAN-011 S4: Owner design directions recorded; corrected candidates prepared

- **Owner directions (exact wording in [[Post_PR30_Owner_Decision_Register]] §6, register revision 2):** ST-D1 to ST-D7 and U03-D1 to U03-D9 accepted as design directions; identity provider direction self-hosted OIDC, Keycloak as primary evaluation candidate. Not given: exact-contract acceptance, installation, implementation, push, PR, database access, real-data binding. APP-03 stays REQUEST-REVISION / NOT ACCEPTED; DATA, MEDIA and SEQ rows unchanged. Decision time NOT CONFIRMED (chat instruction, provisional).
- **Prepared, not accepted:** SUS-1 revision 3 (`e6a4cf75…83b1`), POST30-STACK-ADR-1 revision 2 (`ed089af5…a3a1`), POST30-U03-CONTRACT-1 revision 2 (`6fbcfa74…dbe3`); consolidated decision list in the register §7. No decision made by the agent. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-11-30 — DPT-PLAN-011 S5: S4 review remediation directions recorded

- **Owner directions (register revision 3 §8, [[Post_PR30_Owner_Decision_Register]]):** D-STACK retain; D-HTTP H1 (conditional); D-WIN W1; D-S2S P1; D-KC-A retain with a critical-advisory clause; D-PUBLIC no global revoke in this remediation; E7 T2; E2 single global admission key with rolling windows; E6 in-memory audit ring only; APP-03 stays REQUEST-REVISION. Design directions only; decision time NOT CONFIRMED.
- **S4 review intake:** Codex review (verdicts BLOCKED / CONDITIONAL / BLOCKED; 4 HIGH, 5 MEDIUM, 1 LOW) recorded from the Owner's statement; report not available, integrity NOT VERIFIED. **Prepared, not accepted:** SUS-1 r4 (`5bc49ea9…97d0`), stack ADR r3 (`8b9ea19e…70d3`), U03 r3 (`abd969ae…afb8`). **Unresolved:** raw-credential least-privilege conflict blocks live provisioning (C-PUBLIC-H). [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S6: S5 delta review intake

- **No Owner decision.** The Owner supplied the S5 delta review and the S4 review without instruction text; the agent prepared targeted corrections under the recorded directions (register revision 4 §11, [[Post_PR30_Owner_Decision_Register]]). APP-03 stays REQUEST-REVISION; counts 6 / 1 / 8 unchanged.
- **Review intake:** S5 delta review (Codex; SUS-1 r4 BLOCKED, ADR r3 CONDITIONAL, U03 r3 BLOCKED; 8 findings) `57599f2f…b7ef` VERIFIED; S4 review `15c039f4…e5d3` now VERIFIED. **Prepared, not accepted:** SUS-1 r5 (`335dc52a…c751`), stack ADR r4 (`cf7437e5…e791`), U03 r4 (`b42e3470…ca6d`). **Unresolved:** UP-G1 and U06 controlled enqueue (live private UI BLOCKED); C-PUBLIC-H (live provisioning BLOCKED). [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S6 r2: formal S6 instruction recorded

- **Owner instruction (provisional chat instruction; decision time NOT CONFIRMED):** "DPT-PLAN-011 S6: Bounded Delta Review Closure". Directions recorded in register r4 §14.3: retain Next.js V1.1, Python/FastAPI/psycopg, self-hosted Keycloak, W1, P1, T2, a single authoritative process, the global admission key, rolling limits, memory-only audit and a genuine per-subject LOGIN; withdraw every pre-publication revocation grace period; C-PUBLIC-H stays BLOCKED for live; H1 stays conditional on B-3. No acceptance, implementation or amendment authorized.
- **Agent routing decision (not an Owner decision):** the observed HEAD `ca287ce` was the unreviewed pre-instruction S6 pass. It was completed in place under the same revision labels, with its hashes recorded as superseded drafts (register r4 §14.1). **Prepared, not accepted:** SUS-1 r5 `29fec125…f01e`, stack ADR r4 `4ba92094…e380`, U03 r4 `373da536…0a73`, register r4 `90ebee34…6fb8`. **Unresolved:** UP-G1 (frozen step 8 across the process boundary) and U06 controlled enqueue; C-PUBLIC-H. APP-03 REQUEST-REVISION; counts 6 / 1 / 8 unchanged. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-01 — DPT-PLAN-011 S7: five Data/Media design decisions recorded

- **Owner decisions (provisional chat instruction "DPT-PLAN-011 S7: Integrated Part 1 Completion"; decision time NOT CONFIRMED; no signature):** ACCEPT-DESIGN `DATA02-EXPLICIT-IDENTITY-EDITION`, `DATA03-SELECTED-USE-GATE`, `DATA05-PRESERVE-HOLDS-VERSIONED`, `MEDIA01-VERIFY-PAIR-METADATA`, `MEDIA02-PREREQUISITES-NO-INTAKE` against POST30-ODP-1 r1 `e828e094…d27c`; operational and implementation authorization NONE (register r5 §15). Label reconciliation with the canonical-field annex: all COMPATIBLE; no row held. Current: 11 ACCEPT-DESIGN / 1 REQUEST-REVISION (APP-03, NOT ACCEPTED) / 3 UNANSWERED (DATA-01, DATA-04, SEQ-01 in U01 BatchA). Field dispositions 43 DEFER / 3 UNKNOWN / 0 ACCEPT unchanged.
- **Agent decision (not an Owner decision):** the S6 delta review and Part 1 audit cited by the instruction was not present; integrity NOT VERIFIED. Batch 1 corrections were stopped under the instruction's mismatch rule; no successor SUS-1 or U03 candidate was created (register r5 §15.8).

## 2026-12-01 — DPT-PLAN-011 S7 r2: Batch 1 corrections prepared

- **No Owner decision.** Instruction "DPT-PLAN-011 — Resume S7 Batch 1 Only" (provisional chat instruction) authorized the four S6 correction groups only. The S6 review re-supplied: both bindings VERIFIED (register r6 §16.2).
- **Author design choices, proposed, not accepted:** G2 uses "every relevant change advances the server-held fence" (one credential generation per approved binding version, scope and activation evidence) with an operator ledger and restore quarantine as C-PROV preconditions; G3 makes terminal attempt states immutable and owner-only; G4 binds issuance to the exact RFC 7638 key thumbprint and discards cache results at or after their assigned deadline. Stack ADR r4 retained (no normative change needed).

## 2026-12-03 — DPT-PLAN-011 S8: Stage A A-2 and A-3 recorded; final-review corrections prepared

- **Owner decisions (provisional chat instruction "DPT-PLAN-011 S8: Bounded Part 1 Closure"; decision time NOT CONFIRMED; no signature):** **A-2 ACCEPT-DESIGN**: POST30-STACK-ADR-1 revision 4 `4ba92094…e380` with W1, P1, conditional H1, the AnyIO subprocess exclusion and the verified non-FIPS condition; B-2 and B-3 preserved. **A-3 ACCEPT-DESIGN**: Keycloak KC-D1, KC-D3, KC-D4 as in ADR r4 §7.7. Binding and semantics checked: MATCH (register r7 §17.4). Operational and implementation authorization NONE. Packet rows unchanged: 11 ACCEPT-DESIGN / 1 REQUEST-REVISION (APP-03) / 3 UNANSWERED; A-2 and A-3 are not packet rows. A-1 and A-4 pending.
- **Agent decisions (not Owner decisions):** the Part 1 final-review file was not available, so its integrity is NOT VERIFIED and the corrections use the findings stated in the instruction. Author design choices, proposed, not accepted: G1 first terminal wins for lease and record, with records independent of the lease outcome; G2 bootstrap verification without the `VERIFIED` predicate, plus atomic promotion of the same snapshot by load sequence number, and R7 anchored at the latest effective `NOLOGIN`; G3 AT-20 row T2a and AT-06 revocation limited to T3. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-04 — DPT-PLAN-011 S9: S8 focused-review corrections; no Owner decision

- **Owner decisions:** none recorded. A-2 and A-3 stay as recorded on 2026-12-03 (register r7 §17.3). Proposed texts for A-1, A-4 and APP-03 are in register r8 §18.5; they are **not** answers. Packet rows unchanged: 11 / 1 / 3.
- **Agent decisions (not Owner decisions; proposed, not accepted):** G1, §5B T-4 governs lease state and enqueue only, and §5C PH-10 is the single controlling record definition, so a cancellation of a `HANDED_OFF` lease still invalidates its live record; G2, one R7 window rule W-R7 with one anchor (creation, R1 (a) or the R8 return) and a strict boundary, and the full recovery order in the restart table; G3, AT-20 evaluation order with admission first, rows T0 (refused start) and T14 (no matching record), start session and cookie effects, and provider denial decided as T4 before any T3. Flagged for the reviewer: refused starts now end no session (ordering made explicit). [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-04 — DPT-PLAN-011 S10: Owner A-1, A-4 and APP-03 ACCEPT-DESIGN

- **Owner decisions (design only; operational and implementation authorization NONE):** A-1 ACCEPT-DESIGN of POST30-U03-CONTRACT-1 revision 7 (`af867de6…b076`) and A-4 ACCEPT-DESIGN of SUS-1 revision 8 (`e6f613a1…8b62`: N-5, N-6, AT-05, AT-06, AT-08, AT-11, AT-14, AT-20 rules (a) to (g) and rows T0 to T14, PV-27), recorded as one coordinated set, including the interpretation that a refused start does not end an existing valid session; then, separately, APP-03 ACCEPT-DESIGN `SEPARATE-UI-SERVER` with SUS-1 revision 8, N-1 to N-6 confirmed individually, the confidentiality-boundary, C5 and LO-07 residuals accepted exactly as defined. Packet rows 12 / 0 / 3. Register r9 §19.
- **Basis and eligibility:** the S9 focused review, a non-author, non-isolated review (not G-IND), relied on by the Owner as advisory evidence; the S9 handoff's mandatory requirement is a non-author reviewer, and isolation and a different model family are stated preferences (register r9 §19.3).
- **Agent decisions (not Owner decisions):** no contract revision (no material contradiction established); the review original is not copied anywhere (PRIVATE_RETENTION_NOT_VERIFIED); no receipt is created in this session. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-04 — DPT-PLAN-011 S11: one-time publishing exceptions and final-record decisions

- **Owner decisions:** (1) named one-time exceptions DPT-PART1-SCOPE-A-OWNER-EXCEPTION and DPT-PART1-SCOPE-B-OWNER-EXCEPTION under DEVELOPMENT_WORKFLOW §5.6 for the Owner account `kraveerachat`, limited to one exact-SHA push and one Draft PR each; used for PR #39 and PR #40 and expired; not a standing authorization and not an agent identity. (2) PR #39 is a distinct successor planning PR to PR #31 and receives exactly one receipt; the PR #31 receipt stays immutable. (3) PR #40 is a post-merge follow-up to PR #38 and receives no receipt; the PR #38 receipt stays immutable. (4) Both publications are recorded in Scope A; no Scope B commit and no new PR. (5) Private retention of the S9 focused-review original authorized. No contract revision and no design decision.
- **Agent decisions (not Owner decisions):** S11-a stopped because no §5.6 identity exists; the receipt status `planning_review_ready` is supported by the evidence ([[2026-12-04_201625_DPT-PLAN-011_Part1_APP_Decisions_Planning]]); the sanitized S9 review record is not edited (committed record; not on the permitted list), and the retention status is carried by the S11 report and the task note; the matrix OWNER row stays OWNER (publication done, Human Merge pending). [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-15 — DPT-PLAN-011 A1-core: publication authorization and one-time exception

- **Owner decisions:** (1) accepts the independently reviewed technical content of A1-core (A1-1 / E-SUB-1, A1-3, AT-04-M1) for publication and Human Owner merge review; the requirements become effective only after Human Owner merge. (2) Fresh one-time exception under DEVELOPMENT_WORKFLOW §5.6 for the Owner account `kraveerachat`, limited to one push of `d21dcb8809c99448b6864014f5799801d72f27e5` and one Draft Planning Amendment PR; used for PR #41 and expired. It does not cover the subsequent records commit. Not a standing authorization and not an agent identity.
- **Agent decisions (not Owner decisions):** the review's draft correction is applied in the PR description, not in the committed draft; the receipt status `planning_review_ready` is supported by the evidence ([[2026-12-15_153545_DPT-PLAN-011_A1_Core_Planning]]). [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-16 — DPT-PLAN-011 A1-core: final records publication authorization

- **Owner decisions:** (1) accepts the independently verified records successor `aa9ff425971d74750487fb33ebf1e8515dd8519a` for final publication to PR #41 (records review `fb605d6616ca369aec9ed8cc501e9cb05a12f1e56c373372e0fd26ead69c57ef`, READY FOR RECORDS PUBLICATION). (2) Fresh one-time exception under DEVELOPMENT_WORKFLOW §5.6 for the Owner account `kraveerachat`, limited to a fast-forward push of `aa9ff425971d74750487fb33ebf1e8515dd8519a`, an update of the PR #41 description, and marking PR #41 Ready for Review. No force push, other branches, commits or PRs, approval, merge or auto-merge. The exception expired when these operations completed on 2026-12-16.
- **Agent decisions (not Owner decisions):** push through the `gh` credential helper with the username pinned, because the credential manager also holds another account; the PR description is additive, and the historical FINAL_REVIEW_SHA `d21dcb8809c99448b6864014f5799801d72f27e5` and the 8-path reviewed scope are unchanged.

## 2026-12-16 — DPT-PLAN-011 A1-core: Human Owner merge of PR #41 (post-merge record)

- **Owner decisions (verified on GitHub):** (1) the Human Owner merged PR #41 at 2026-12-15T18:57:15Z: merge `6c60de365e55b7d46ec1ff561631a206ca8ef1eb`, parents `31fe9abf7cfb7b02e1b62925a62f829ab1f2cbe0` and `aa9ff425971d74750487fb33ebf1e8515dd8519a`; (2) the Owner authorized this local post-merge reconciliation and one local checkpoint, without remote publication.
- **Effect:** A1-1 / E-SUB-1, A1-3 (exact success bodies), AT-04-M1 r3 and annex index entry IDX-1 are effective from the merge, with their merged text unchanged. Merging accepts no implementation, image or test evidence. B-2 is not satisfied: the amendment-effective condition is met, but independently reviewed image-bound evidence is still required. Unchanged: A1-2 / W-R7 (PB-1 to PB-3 open), M6-PX, T45 and amended T47, T46, C-PUBLIC-H, C-PROV, U03 implementation acceptance, U01 / G-IND and every other external gate.
- **Exception:** the 2026-12-16 one-time publishing exception expired before the merge. No Owner credential was used in S3.
- **Agent decisions (not Owner decisions):** (a) the two merged files still carry `status: proposed` and a PROPOSED heading. Their own conditions ("effective … after … the Owner's merge") are met. They are not edited, because their merged text is preserved exactly; a status-only edit would need Owner authorization. (b) Records stay append-only; earlier statements about Draft state and local checkpoints remain as history. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-16 — DPT-PLAN-011 A1-core S4: publication authorization for the S3 reconciliation

- **Owner decisions:** fresh one-time exception under DEVELOPMENT_WORKFLOW §5.6 for the Owner account `kraveerachat`, limited to a non-forced push of exactly `ebab200a2ed59581c634d8ea97b545318392b678` to `docs/dpt-plan-011-a1-core-post-merge` and one docs-only Draft PR to `main`. No other account, force push, tags, writes to `main`, merge, approval, auto-merge, settings change, or change to the merged A1-core and IDX-1 files or the receipts. The PR stays Draft. Publication is not independent review or merge approval. The exception expired after the push and the PR creation ([#42](https://github.com/kraveerachat/DoomParfum-By-TK/pull/42)).
- **Agent decisions (not Owner decisions):** push through the `gh` credential helper with the username pinned; the PR description states the 57 validator diagnostics and their attribution, and that no independent review exists. [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-21 — DPT-PLAN-011 M6-PX: S14 planning closeout

- **Owner decisions (S14 instruction, 2026-12-21):**
  - accepts, for the S13 technical delta review, the disclosed continuing non-author lead provenance, subject to the governing independent-review requirements and the verified fresh isolated reviewer scopes; this is not strict fresh-lead eligibility and not formal G-IND;
  - directs the closeout of PR #45 for its Human Owner planning merge;
  - keeps PR #45 Draft until authorized publication of the complete closeout checkpoint.
- **Recorded dispositions:**
  - OD-M6PX-1: DELIVERED (ACCEPT for r9 at `c8203ed`);
  - OD-M6PX-2 (a): its condition is met; the merge decision is the Owner's and is pending;
  - OD-M6PX-3: needs PUB-S14.
- **Agent decisions (not Owner decisions):**
  - the receipt status `planning_review_ready` is supported by the evidence ([[2026-12-21_221500_DPT-PLAN-011_M6PX_Planning]]);
  - the normative document is not edited, so the merged bytes are the reviewed bytes.
- [[DPT-PLAN-011_Post_PR30_Data_App_Media_Readiness]]

## 2026-12-23 — Human Owner: DPT-OPS-005 is the next implementation priority

- **Owner directions** (instruction of 2026-12-23):
  - DPT-OPS-005 is the next priority implementation task;
  - **VAL1:** the scope of revision 2 with its 27 cases is preferred and kept. The decision becomes final with the Owner's merge of PR #52;
  - three older validator weaknesses stay separate follow-up items and are stated openly;
  - a read-only planning assessment by ChatGPT counts as conditional guidance only, not as test evidence or security acceptance.
- **Not decided:** the merge of #52. No change to the tool is authorized before it. All other workstreams and gates are unchanged.
- [[DPT-OPS-005_Validator_Binary_Files]]

## 2026-12-22 — Human Owner: merge of PR #52, VAL1 accepted

- **Owner decision:** PR #52 merged on 2026-12-22T19:49:44Z as `f22d6718ba1ea6e6a6bd34cb03812cc9a4adfd4e`. The plan DPT-OPS-005 with revision 2 and its 27 cases is accepted, and IMP-OPS-01 may be implemented locally.
- **Not included:** publication or acceptance of the implementation, F1 to F3, any other PR or gate.
- [[IMP-OPS-01_Validator_Attachments]]

## 2026-12-23 — Human Owner: OPS1 = A, evidence for IMP-OPS-01 sufficient

- **Owner decision:** the ChatGPT non-author source review and the recorded author tests are sufficient for IMP-OPS-01 under the acceptance conditions of the merged plan DPT-OPS-005. The final receipt may be written.
- **Stays disclosed:** OBS-01. No non-author has run the full tests.
- **Not included:** complete validator coverage, security approval, G-IND, F1 to F3, publication, the merge of #53, any other PR or gate.
- [[IMP-OPS-01_Validator_Attachments]]

## 2026-12-23 — Human Owner: L1 = option R, planning only

- **Owner decision:** a missing live record is answered as in option R of the amendment, revision 5 (`3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb`), section 5.1. The choice is for planning only.
- **Basis:** ChatGPT's bounded check of revision 5, READY FOR OWNER DECISION L1; continued session, documents only.
- **Not included:** H-1, H-2, UP-G1, U03, any passed check, use of the prototype, a live page, publication, the merge of #51. Section 5.1 is in force only after that merge.
- **Direction:** no unverified assurance about what the redirect discloses is added to the text.
- [[2026-12-23_DPT-PLAN-011_LR08_S9_Report]]

## 2026-12-25 — Human Owner: P17-1 = yes, search comparison

- **Owner decision:** search compares text as the mock does today: part of a perfume name or house, without regard to large and small letters, with Unicode forms made equal (NFKC). `cafe` does not find `café`.
- **Basis:** question P17-1 in the plan DPT-PLAN-017; recommended by the planner and the author.
- **Not included:** the two open choices of U06, publication, the merge of #57, the start of IMP-READ-01.
- [[DPT-PLAN-017_Shared_READ-1_Test_Cases]]

## 2026-12-22 — DPT-PLAN-015: Human Owner merge of PR #49 (post-merge record)

- **Owner decision:** PR #49 merged on 2026-12-22T11:00:28Z as `de3e1906668012c405116e5b28c156cfe760b57b`. This accepts the readiness plan as planning.
- **Not decided:** DATA-01, DATA-04 and SEQ-01 (PENDING, inside U01 BatchA); whether the Owner is an "independent" reviewer; every item in [[DPT-PLAN-015_Owner_Decision_Packet_S4]].
- PR #45 was merged on the same day (`c8a5181`). Its record belongs to DPT-PLAN-011.

## 2026-12-22 — Human Owner: bounded publication, hold on #48, 404 prototype

- **Owner decisions** (instruction of 2026-12-22):
  - one normal push for #43, #44, #46 and the DPT-PLAN-015 follow-up, #46 to Ready for Review. Used; ended;
  - #48 on hold; its history is not rewritten;
  - a bounded 404 prototype on synthetic data, if the workflow permits it. Done as IMP-WEB-04; LR-08-B is BLOCKED.
- **Not decided:** everything in [[DPT-PLAN-015_Owner_Decision_Packet_S5]]; DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-22 — Human Owner: publication of #48 and #50, retrieval R1

- **Owner decisions** (instruction of 2026-12-22):
  - P1: publish #48 with its history as it is, and #50, by normal pushes at exact heads. Used; ended;
  - R1: one bounded retrieval of six named files, kept private, without import. Done.
- **Not decided:** everything in [[DPT-PLAN-015_Owner_Decision_Packet_S6]]; DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-22 — Human Owner: publication of #48, #50 and #51, retrieval R-CSV

- **Owner decisions** (instruction of 2026-12-22):
  - one normal push of three exact heads and one new Draft PR for the 404 amendment. Used; ended;
  - R-CSV: one bounded retrieval of `perfumes.csv`, kept private, without import. Done;
  - draft live texts for Home, Notes and About may be prepared, apart from the accepted mock. Done; the wording is not approved.
- **Not decided:** everything in [[DPT-PLAN-015_Owner_Decision_Packet_S7]]; DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-22 — Human Owner: publication of four checkpoints, direction for the localized 404

- **Owner decisions** (instruction of 2026-12-22):
  - one non-forced push for #48, #50, #51 and a new Draft PR for DPT-OPS-005 (#52), at exact heads. Used; ended.
- **Owner directions, not approvals:**
  - **L1: option R is preferred.** A missing record redirects to a localized page that is a complete, genuine HTTP 404 and needs no JavaScript. Accepted limits: the first response is a redirect, and the browser address changes. It takes effect only after an independent planning review and the Owner's approval of the amendment;
  - **I1:** original photos of the perfume box and bottle, if available; otherwise a request for an authorized official product reference.
- **Not decided:** the live texts, VAL1, D-LIVE-1, all reviewers. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-22 — Human Owner: I1 approved, scope of the pilot

- **I1 APPROVED:** authorized official manufacturer references may be used to verify identity and edition of `afnan-9-am`. Ownership of the perfume or photos by the Owner are not required. This replaces the I1 direction in the entry above.
- **Scope:** the dataset of 1,479 perfumes, 160 houses and 420 materials and the registry of 226 brand candidates are preserved. The five-record pilot is a validation sample, not a replacement for the full catalogue.
- **Not included:** import, acceptance of claims, rights to store or show. Result: [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]].

## 2026-12-22 — Human Owner: merge of PR #46, directions for product identity

- **Owner decision:** PR #46 merged on 2026-12-22T15:57:11Z as `101df04687d638f8abab24cc23f67588a4722703`. Records only; it accepts no implementation and no gate.
- **Owner directions** (instruction of 2026-12-22):
  - the scope of 1,479 perfumes, 160 houses, 420 materials and 226 brand candidates stays; ownership of a perfume is not required;
  - no further automated request to the maker's address that answered HTTP 429;
  - no invented editions; DATA-02 is changed only through a reviewed and approved plan;
  - option R stays the proposed direction for the localized 404, with its tradeoff written down.
- **Not decided:** the U02 policy, L1, VAL1, the 44 live texts, D-LIVE-1, all reviewers. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: merge of PR #53, scope of the next sprint

- **Owner decision:** PR #53 merged on 2026-12-22T20:25:25Z as `12f829a4e07907031d65060aceaef2b9aa1fa5a4`. It accepts the validator repair with OBS-01 and F1 to F3 open. It closes no other gate.
- **Owner directions** (instruction of 2026-12-23): the full real catalogue stays the goal and the five records are a sample; brands are reviewed step by step, without invented classifications and without automatic acceptance; Home, Notes and About are prepared as pages without data; U08 to U13 are planned, not built.
- **Not decided:** D-LIVE-1, the 44 texts, L1, the U02 policy, the order of houses, all reviewers. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: publication of three checkpoints, D-LIVE-1 in principle, LT-13

- **Publication:** one non-forced update of #48, #50 and #51 to exact heads. Used and ended.
- **D-LIVE-1: approved in principle.** Home, Notes and About start with honest fixed content and no perfume data. No catalogue fact may be invented for them.
- **LT-13:** "โน้ตกลิ่นที่ระบุในแหล่งข้อมูล" is the proposed Thai wording, subject to a check of the full English text and related terms. The check is done; the full sentence waits for the Owner.
- **Not decided:** the other texts, any unit, any claim, any gate, all reviewers. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: external review handed over, remediation commissioned

- **Owner instruction:** record the review unchanged, answer its findings on the existing branches, prepare the open decisions. Local work only.
- **Kept by the instruction:** DATA-02 stays until an amendment is approved; option R stays the direction for the 404 page; the approved V1.2 frontend and texts stay.
- **Not decided:** ACC48, WEB-01, L1, ED1, the second person for identities, LT-13 (a) and the other texts, the hand-over of U01 r14, any publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: publication and eight decisions

- **Publication:** one non-forced update of #48, #50 and #51 to exact heads. Used and ended. Successor commits are not covered.
- **ACC48: option B.** A focused second reading of six files and three test files before V1.2 is accepted.
- **WEB-01: deferred to U07.** The finding stays open.
- **L1: review of revision 4 commissioned.** Option R stays the preferred direction, not a final approval of the contract text.
- **ED1: option B.** A separately reviewed amendment to DATA-02 is prepared for products whose maker states no edition. No identity is approved automatically.
- **U02-R:** an eligible, fresh reviewer who is not an author is required.
- **P2:** the second reviewer stays unassigned until an eligible person is named.
- **TXT-1: all 44 live texts approved as recommended,** LT-13 with sentence (a). English and Thai keep the same meaning. The approved V1.2 texts stay.
- **U2:** the planning review of U01 r14 by ChatGPT is prepared. Private files are not transferred without a separate, explicit authorization.
- **Not authorized:** live implementation, real data, promotion of claims, closing of a security gate, any merge. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: second publication, results of two reviews handed over

- **Publication:** one non-forced update of #48, #50 and #51 to exact heads. Used and ended. Successor commits are not covered.
- **Handed over by the Owner:** the second reading of V1.2 (ACCEPT WITH FINDINGS) and the check of 404 revision 4 (READY WITH CHANGES), both by ChatGPT in a continued session.
- **Instruction:** if the conditions for the mock are met, write the acceptance records and the receipt; correct the 404 amendment as little as possible; complete the review packages for U02, A1 and U01.
- **Not decided:** L1, A1, the U02 policy, a reviewer for both, the second person (P2), the hand-over of the private U01 files, any merge. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: third publication, #48 Ready for Review, instruction for the closeout

- **Publication:** one non-forced update of #48, #50 and #51 to exact heads, with their descriptions, and #48 set to Ready for Review. Used and ended. Successor commits are not covered.
- **Instruction:** prepare the merge of V1.2; one package for policy r3 and A1 with separate verdicts; a manifest for the private U01 files, without a hand-over; plans for U04 to U13; a proposal, not a change, for the workflow.
- **Not decided:** the merge of #48, L1, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files, W-1 to W-3. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: merge of #48, L1 = R for planning

- **Merge:** #48 at `540d0499e17b41a450bb8adbd681530f603c2f3a`, 2026-12-23T08:07:05Z. It accepts V1.2 as a mock on one computer only.
- **L1:** option R, **for planning only,** after ChatGPT's result READY FOR OWNER DECISION L1 on revision 5. The full entry and the receipt are on the branch of #51. H-1, H-2, UP-G1, U03 and all conditions for building stay pending.
- **Not decided:** publication of the new commits, the merge of #51, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files, W-1 to W-3. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: fourth publication, instruction for U07-A planning

- **Publication:** one non-forced update of #50 and #51, one new Draft PR for DPT-GOV-WORKFLOW-002, and #51 set to Ready for Review, at exact commits. Used and ended. Successor commits are not covered.
- **Instruction:** plan U07-A; build nothing before its planning conditions and the Owner's approval are met.
- **Not decided:** the merge of #51, P16-1 to P16-4, W-1 to W-3, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: merge of #51, P16-1 to P16-4, W-1 to W-3

- **Merge:** #51 at `902cf087515a456667e3bec762ba866221c581f5`, 2026-12-23T09:01:29Z. **L1 = option R is an accepted planning direction only.** H-1, H-2, UP-G1 and U03 stay pending.
- **P16-1: yes.** A separate local no-data preview. The restrictions of the live build are unchanged.
- **P16-2: yes, with conditions.** The experimental 404 function may be proposed for the local, non-production preview only, never for live or production use. If compatibility or a safeguard cannot be kept, the blocker stays and an ordinary supported alternative is proposed.
- **P16-3: yes.** The search field stays, with honest feedback for the empty catalogue.
- **P16-4: yes.** WEB-01 is part of the changes to the shared card, with the V1.2 tests afterwards.
- **P16 is for the planning closeout only.** Nothing may be built before the plan is reviewed, approved and merged.
- **W-1, W-2, W-3: yes.** The text stays a proposal until review and the Owner's merge.
- **Not decided:** publication of the new commits, reviewers for DPT-PLAN-016 and #54, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: fifth publication, reviews to be handed over

- **Publication:** one non-forced update of #50 and #54 and one new Draft PR (#55) for DPT-PLAN-016, at exact commits. Used and ended. Successor commits are not covered.
- **Instruction:** hand over four texts for review; prepare the start of the building of U07-A without building.
- **Not decided:** the reviewers, the merge of #50, #54 and #55, policy r3, A1, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: directions for plan r3 and sprint rules r5

- **Preview notice:** "Local preview — no real fragrance data" and "ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง", on the pages without mock data only.
- **LT-17** is left out of that preview until paging exists. The 44 approved text pairs are unchanged.
- **Ports:** the V1.2 demo keeps 3000; the preview gets 3100. The branch for building follows the workflow.
- **Sprint rules:** the two wording corrections of r4 are agreed in principle. The rules are not in force before review and merge.
- **For planning only.** Building, publication and merge are not allowed by this.
- **Not decided:** publication of the new commits, the second checks, the merge of #50, #54 and #55, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: sixth publication, delta review

- **Publication:** one non-forced update of #50, #54 and #55 at exact commits. Used and ended. Successor commits are not covered.
- **Review:** ChatGPT may continue its earlier non-author planning review of #55 and #54, for the changed parts only, with its continuity and limits stated.
- **Not decided:** the merge of #50, #54 and #55, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-23 — Human Owner: sprint rules r5 applied locally

- **Decision:** the exact reviewed text of revision 5 (`a9cbf5f32058b80ac1f288c6049c6ad53d614f28`) goes into `AGENTS.md` and `DEVELOPMENT_WORKFLOW.md` in one local commit. Done: `622f1949384a9400bd6bda0b3cfdf3c9cac755aa`, on the branch of #54.
- **In force only after the Owner's merge of #54.** No publication or merge is decided.
- **Reviewer's results, not Owner decisions:** plan r3 READY; sprint rules r5 READY; seven findings closed.
- **Not decided:** the merges of #50, #54 and #55, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-24 — Human Owner: seventh publication

- **Publication:** one non-forced update of #55 and #54 at exact commits, both set to Ready for Review. Used and ended. Later commits and #50 are not covered.
- **Not decided:** the merges.

## 2026-12-24 — Human Owner: eighth publication; merges of #55 and #54

- **Publication authorization:** one non-forced update of #54 from `5d7fd520d044f8835b30a18b5ce91fa45297c4f6` to `396be7b3ed0bbcaa34a74404832d8dcba9cc5414`, with its description. Used and ended after the read-back at 13:33:12Z.
- **Human Owner decision:** #55 merged at 13:17:46Z, `c90600ff07617132afad9e1c05c135057b57896c`. #54 merged at 13:57:18Z, `b4244759a119996c317bcbb5122ff4a6118e6ff4`. The sprint rules are in force since then.
- **Not decided:** the merge of #50, policy r3, A1, a reviewer for both, the second person (P2), the hand-over of the private U01 files, the U03 review (S1), P17-1. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-24 — Human Owner: ninth publication

- **Publication authorization:** #50 from `c9b8045ecf803aa018b4a6f03c26bb9604d88167` to `c3ffab4ba01a32eea6745f6032e23e4398773f1f`, and the first publication of DPT-PLAN-017 at `5adddcca432c024a7071e047e697c31efaef0a80` as one Draft PR (#57). Used and ended after the read-back at 15:02:34Z.
- **Not decided:** any merge, a reviewer for policy r3, A1 or DPT-PLAN-017, P17-1, P2, S1, the hand-over of the private U01 files. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 2026-12-24 — Human Owner: R-34, reviewers of policy r3 and amendment A1

- **Human Owner decision:** for policy r3 at `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`, a new ChatGPT chat counts as the reviewer required by U02-R. Amendment A1 waits for a person.
- **Condition:** the answer states that an earlier ChatGPT conversation reviewed revision 2 and that its findings led to revision 3.
- **Not decided:** any verdict, the policy, A1, the person for A1 (A1-P), P2, P17-1, U2-H, S1, any publication or merge. DATA-02 stays in force. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: #58 published and merged; core development first

- **Publication authorization:** [#58](https://github.com/kraveerachat/DoomParfum-By-TK/pull/58) from `52695b5749c41527e6d523999e22e1c4b4d0485b` to `41207c6afca954b8afccb80335b48ed224915ee2`, with its description, and Ready for Review. Done and read back at 2026-12-24T19:12:41Z; ended.
- **Human Owner decision:** #58 (IMP-READ-01) merged at 2026-12-24T19:15:37Z as `88576b24f4ec5b0d827b0a86b7161b12e33d32e3`. The files on `main` equal the published closeout. The Owner states that ChatGPT has checked the merge and both corrected findings.
- **Human Owner decision:** one sprint for #43, #44 and #50. Order of work: U03, U01 and U02, then U04, U05, U06, U07-B. Changes of design and wording wait for Version 2.
- **Not decided:** any merge of #43, #44 or #50; policy r3, A1, A1-P, P2, U2-H, S1, S1-R, S1-P. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: directions for the core completion sprint (DIR-25)

- **Human Owner decision, directions:** separate the acceptance of development from the acceptance of operation, where the present order blocks legitimate development. Keep every requirement for operation, security, data rights and independent review. Core functions come before visual work for Draft V1. #43, #44 and #50 are handled in one sprint. Ordinary engineering decisions are made by the agent and recorded.
- **Human Owner decision, reviewer:** ChatGPT continues the review of the identity policy in the existing conversation and states that it reviewed revision 2. This replaces the words "new chat" in R-34. The rest of R-34 stays: A1 waits for a person.
- **Prepared from it, all PROPOSED:** policy r4 (`8550fbbd140c0b2bb69f9f476803ef1920888d64`); the amendment with two steps for U03 (`eb0ec509912bb031a1afdcb61fcf7d01aa1fe471`); DPT-PLAN-018 r1 (`c5182056450c344b0d37d9331490a6c92238ed82`).
- **Not decided:** a direction accepts no contract, code, finding, claim, identity or right. Open: policy r4, A1, A1-P, P2, U2-H, S1, S1-R, S1-P, P18-1, P18-2, any publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Five targets published; consolidated review received

- **Publication authorization (Human Owner):** #43 to `30599e7c8f2ee5a1ae7aee24d86fa1cfbe4e99b2`, #44 to `d4448b0fa817cc966126c30f0b7be88e20c91f6d`, #50 to `b2f3c7390e9978475c9e6e295c228204496d0da3`, and two new Drafts, #59 at `1464df0b6f700d6e235af3e5618465a941655030` and #60 at `dfba25843577880872158b1ff0a0dc4818e06d2a`. Done and read back at 2026-12-25T02:45:44Z; ended.
- **Independent reviewer decision (ChatGPT, planning only):** policy r4 ACCEPT AS PLANNING, U02-NB only; amendment with two steps for U03 r1 and storage plan r1 CHANGES REQUIRED; W-R7 r15, B-2 correction and M6-PX REVIEW INCOMPLETE, nothing closed. [[2026-12-25_Consolidated_Planning_Review]]
- **Human Owner decision:** none. **U02-NB is reviewed, not accepted.**
- **Prepared, PROPOSED:** amendment r2 (`fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`), storage plan r2 (`d22a561b2d3618e627066181b715105b54b10db5`).
- **Not decided:** U02-A, A1, A1-P, P2, U2-H, S1, S1-R, S1-P, P18-1, P18-2, retention after a permission ends, any publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: U02-NB accepted (U02-A)

- **Human Owner decision:** U02-NB accepted. Exact words: "Accept U02-NB", in answer to "Do you accept policy r4 as the planning contract for names and brands only?". Version: [[DPT-PLAN-015_U02_Task_Proposal]] r4 at `8550fbbd140c0b2bb69f9f476803ef1920888d64`, SHA-256 `3da56a65cd744c3b79be2bc08628b29d7eb05e1aa41b18397f648912f919022d`. Recorded in [[Post_PR30_Owner_Decision_Register]], section 20. In force on `main` with the merge of #50.
- **Publication authorization (Human Owner), ended:** "Publish all three". #50 to `f041be3e8b05de83b2363e3c09933b8050e6fec6`, #59 to `0b34bfbf9e8fb6b17116a7e3f6946452968b3701`, #60 to `7309f9a7fee02ac9c5632046a31af68e8df6d2c9`. Done at 2026-12-25T03:17Z, read back at 03:18:16Z: all Draft, no conflict with `main`.
- **Not decided:** A1, A1-P, P2, U2-H, S1-R, S1-P, P18-1, P18-2, retention after a permission ends, any later publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: S1-P, P18-1 and P18-2 accepted; #50 merged

- **Human Owner decision S1-P:** "Accept S1-P". The amendment that accepts U03 in two steps, r2 at `fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`, as planning. In force with the merge of #59.
- **Human Owner decisions P18-1 and P18-2:** "Accept P18-1 and P18-2". The storage plan DPT-PLAN-018, r3 at `e9c1f721bc3b83c8aebe5cd16364c476a601d91c`, as planning; and **MC-1, section 8 of the same text, as a limited exception, for U04-NB only, to the merged dependency map and to the requirements for U04 in section 15.7 of the register. It is not a reading of them.** P18-1 is in force with the merge of #60; MC-1 when #60 and register revision 11 are both on `main`.
- All three with exact questions, versions and limits: [[Post_PR30_Owner_Decision_Register]], section 21.
- **Merge (Human Owner):** [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) at 2026-12-25T07:00:02Z, `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f`. **U02-NB is in force** as planning policy.
- **Independent reviewer decision (ChatGPT, planning only):** amendment r2 and storage plan r3 ACCEPT AS PLANNING; all their findings closed at planning level.
- **Publication authorizations (Human Owner), ended:** "Publish PR 50": #50 to `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5`, Ready for Review, read back 03:24:41Z. "Publish all three": #59 to `ed69da9dc5579f930610b3a251c0c538fff92621`, #60 to `5c7e5b472a6d82c3bc0e9dfe3cc33621088d2cdf`, #43 to `f3a74b3bb98d83a29c33318426e70127f87689f1`, read back 04:24:55Z.
- **Not decided:** A1, A1-P, P2, U2-H, S1-R, retention after a permission ends, the release of any line of list F, any later publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: a technical reviewer for E2 and E3 of U03 (S1-R, first part)

- **Human Owner decision:** "I have someone" and "Yes, all four", in answer to the question for a person and to the four conditions. **Technical Reviewer 1** does the checks E2 and E3 at `2b784642aa14b0a39a9c63bf3a6a837db06ab3a0` of [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43). The name is not published. Exact questions, conditions and limits: [[Post_PR30_Owner_Decision_Register]], section 22.
- **Merges (Human Owner):** [#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59) at 2026-12-25T07:22:28Z, `8dfd18760656e1fdb019cc21c116e88f7a5e8e97`; [#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60) at 07:22:43Z, `508fb9faa42fa40b7f7c298f759bf12926da48a1`. S1-P, P18-1 and P18-2 are in force as planning.
- **Publication authorization (Human Owner), ended:** "Publish all four", read back 07:16:05Z.
- **Not decided:** the rest of S1-R (E1, E4 to E9, AS-2b, T39, T46, W-R7 r15, the write role), U1, U2-H, A1, A1-P, P2, retention after a permission ends, the release of any line of list F, any later publication or merge. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: U01 r14 handed over for the planning review (U2-H)

- **Human Owner decision:** "Yes, I'll send it", in answer to "Will you hand the U01 r14 review folder to ChatGPT?". Scope: the private folder with contract r14, Gate Package r14 and six public notes, for the planning review only. The Owner sent it; no agent sent anything.
- **Independent reviewer decision (ChatGPT, planning only):** READY WITH FINDINGS, 3 MEDIUM, 2 LOW. [[2026-12-25_U01_r14_Planning_Review]]
- **Routine agent decision:** the findings are answered in guides; contract r14 stays unchanged. The reviewer has not confirmed this.
- **Not decided:** U3 (who answers the claims), U1, Q-F, any other hand-over, publication or merge. G-IND NOT SATISFIED. DATA-01, DATA-04 and SEQ-01 stay PENDING. BatchA is not authorized. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: another person answers the 46 claims of U01 (U3)

- **Human Owner decision:** "Another person", in answer to "Who will review the 46 claims?". The choices were another person or the Owner. This is option A of [[DPT-PLAN-015_U01_Claim_Review_Guide]], section 5: the wording "Owner-designated independent human reviewer" stays as it is.
- **Effect:** the Owner's part of finding U01-PR14-03 is answered, and this question needs no new version of contract r14. The reviewer has not confirmed the finding as closed.
- **Channel:** agent chat, a provisional workflow instruction. It is no answer to BatchA or to Q-D.
- **Not decided:** which person (U3-P), U1, Q-F, the hand-over of the check folder, any publication or merge. The claim review is not started. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: one instruction for the whole topic "Core Catalogue Foundation"

- **Human Owner direction:** Claude Code (desktop) takes the topic from U01 to U07-B as one task and decides ordinary technical questions itself. Workstream A (VS Code) is paused. Codex and Gemini are not used. All mandatory reviews, gates and Owner decisions stay. **It is no publication authorization, no acceptance and no permission to build a blocked unit.**
- **Human Owner decision, earlier the same day:** "Yes, I'll send it", in answer to "Will you send the short check folder to ChatGPT?". Scope: the corrections of the U01 planning review. No answer is recorded yet. No agent sent anything.
- **Routine agent decisions,** with reasons in [[2026-12-25_DPT-PLAN-015_S37_Report]]: a planning task for U05, name and brand only (DPT-PLAN-019); the change of the dependency map is a separate question, MC-2; no contract for U06 yet; nothing changed on #43, #44 and #56.
- **Not decided:** P19-1, P19-2, publication, every item under "Still open" in the status page. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — DPT-PLAN-019 r2: publication, planning review, answers

- **Publication authorization (Human Owner):** "Publish both", for two exact heads as new Draft PRs: [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) `19ab7e9` and [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) `a8ca040`. Done and read back at 13:43 UTC. It has ended and covers no later commit.
- **Independent reviewer decision (ChatGPT, planning only, handed over by the Owner):** DPT-PLAN-019 r2 **CHANGES REQUIRED,** F19-01 to F19-04; **MC-2 ACCEPT AS PLANNING.** No answer to P19-1 or P19-2. The record is on the branch of #61.
- **Routine agent decisions,** with reasons in [[2026-12-25_DPT-PLAN-015_S38_Report]]: all four findings accepted; every change ends open page handles; the source address belongs to the conditions for a brand; the requirement about letters is not made smaller; no plan for U06 yet.
- **Not decided:** P19-1, P19-2, **P19-3 (new),** the publication of r3 and of these records, the confirmation of the U01 corrections. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — DPT-PLAN-019 r3: publication, second planning review, answers

- **Publication authorization (Human Owner):** "Publish both", for [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) `7afcfa0` and [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) `d08d7b2` with their descriptions. Done and read back at 14:39 UTC. It has ended and covers no later commit.
- **Independent reviewer decision (ChatGPT, planning only, handed over by the Owner):** F19-01 to F19-04 CLOSED; MC-2 stays ACCEPT AS PLANNING; **CHANGES REQUIRED,** limited to F19-R3-01 and F19-R3-02. No answer to P19-1, P19-2 or P19-3.
- **Routine agent decisions,** with reasons in [[2026-12-25_DPT-PLAN-015_S39_Report]]: both findings accepted; the exception about letters is named by its cause; a small trial for E4 instead of a repetition; no plan for U06.
- **Not decided:** P19-1, P19-2, P19-3, the publication of r4 and of these records, the confirmation of the U01 corrections. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Human Owner: P19-1, P19-2 and P19-3 = yes (read contract for name and brand)

- **Human Owner decision P19-1:** "Yes, accept". DPT-PLAN-019 r4 at `6f4b4d79955f4806dbd6b0cfdf4068481ece6d58` as planning. In force with the merge of [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61).
- **Human Owner decision P19-2:** "Yes, accept". **MC-2, section 9 of the same text, a limited exception for name and brand only:** U05-NB may start when U04-NB is built, accepted and on `main`; U06-NB when U05-NB is accepted and on `main`; U07-B may use U06-NB for the list and the page of a perfume, when U06-NB is accepted and on `main`. Every other condition stays. In force when #61 and register revision 13 are both on `main`.
- **Human Owner decision P19-3:** "Yes, only these two". For U05-NB the search may differ from P17-1 for (a) texts with a character that came into Unicode after version 15.0, and (b) texts with a capital Greek Σ and ʕ (also typed as ˤ) side by side or with only skipped signs between them. For every other text P17-1 stays. T19-18 is **not satisfied** by this.
- All three with exact questions, versions and limits: [[Post_PR30_Owner_Decision_Register]], section 23.
- **Independent reviewer decision (ChatGPT, planning only, handed over by the Owner):** r4 ACCEPT AS PLANNING; F19-R3-01 and F19-R3-02 CLOSED; no new finding; nothing run; no security approval.
- **Publication authorization (Human Owner), ended:** "Publish both": #61 to `794a925888c4c6321d5390fc9c458583d21ce3a1`, #62 to `4ae632cd2f24122423fa11f93466fb379d5ee4fa`, read back 14:59Z.
- **Not decided:** the publication of these records, any merge, a building task, the security review for U04-NB and U05-NB, the confirmation of the U01 corrections. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — Merge of #61 (DPT-PLAN-015 S41)

- **Merge (Human Owner):** [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), 15:43:09Z, `d2adca8b2bc2944f83346797ddc75918f867ef2a`. P19-1 and P19-3 are in force as planning. MC-2 (P19-2) is not: register revision 13 is part of [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62).
- **Publication authorization (Human Owner), ended:** "Publish both": #61 to `f12efe9ec4a54d957f0a2523d8de4bec38758c05` with Ready for Review, #62 to `f0e05b82f6066460fa387c5862f8c31d9323a40d` as Draft, 15:30Z.
- **Direction (Human Owner):** #62 stays Draft until the check of the U01 corrections is confirmed.
- **Independent reviewer decision:** none new.
- **Not decided:** the publication of these records, any other merge, a building task, every security review, the confirmation of the U01 corrections. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-25 — U01 r14, corrections confirmed (DPT-PLAN-015 S42)

- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** CONFIRMED; U01-PR14-01 to -05 resolved; no new finding; no r15. Nothing run; no security approval; G-IND not satisfied. [[2026-12-25_U01_r14_Delta_Confirmation]]
- **Publication authorization (Human Owner), ended:** "Publish PR 62": [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) to `3b7bed6a69462379f2c54ed0eb5fc3dfa50386d2`, Draft, read back 15:51Z.
- **Not decided:** the publication of these records, Ready for Review and the merge of #62, who does the security review of U01 (U1), Q-F, BatchA, a building task. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-26 — MC-2 in force; DPT-PLAN-020 proposed (DPT-PLAN-015 S43)

- **Publication authorization (Human Owner), ended:** "Publish and set ready": [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) to `83d6fed3456360237a013e51b09c5a7cdcd9e983`, Ready for Review, read back 2026-12-25 16:26Z.
- **Merge (Human Owner):** #62 on 2026-12-25 at 16:51:16Z, `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. Its tree is equal to the tree of the published head. **With it register revision 13 is on `main`, so MC-2 (P19-2) is in force.**
- **Routine decisions of the agent:** a plan for U06 before U05 is built, because merged texts leave decisions to it ([[DPT-PLAN-020_Read_Service_Name_and_Brand]], section 2); #44 is not touched, because it has no conflict with `main`; one branch for the plan and these records, no PR for records alone.
- **Proposed, not decided:** P20-1 (accept the read service contract), P20-2 (the encrypted hop belongs to the building task of U06-NB).
- **Not decided:** publication of these commits, U1, S1-R, U3-P, A1-P, P2, P18-6a, Q-F, BatchA, any building task. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-26 — DPT-PLAN-020 r2 reviewed; r3 written (DPT-PLAN-015 S44)

- **Publication authorization (Human Owner), ended:** "Publish draft PR": [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) created as Draft at `9137118276ff22d6493414cb8923c68104ee85d1`, 2026-12-25 17:35Z.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** `CHANGES REQUIRED` for DPT-PLAN-020 r2; F20-01 HIGH, F20-02 to F20-06 MEDIUM, F20-07 LOW; Q20-2 and Q20-5 satisfied. Nothing run; no security approval. [[2026-12-26_DPT-PLAN-020_r2_Planning_Review]]
- **Routine decisions of the agent, proposals until the plan is accepted:** one number for rights and selection for each login, a shared lock and a second look at the confirmation; 401 only if the session has ended; a list shows a perfume without its source address only if that is recorded as allowed.
- **Named, not decided:** the amendment for the source address in lists, way A (READ-1) or way B (DPT-PLAN-018 and -019).
- **Not decided:** P20-1, P20-2, publication of the new commits, U1, S1-R, U3-P, A1-P, P2, P18-6a, Q-F, BatchA, any building task. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-26 — DPT-PLAN-020 r3 reviewed; r4 and DPT-PLAN-021 r1 written (DPT-PLAN-015 S45)

- **Publication authorization (Human Owner), ended:** "Publish PR 63": [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at `80d6540bb2fabdd77e7ac4aced97dabec1db0902`, still Draft, 2026-12-25 18:58Z.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** F20-01 to F20-07 closed at the planning level; new F20-R3-01, MEDIUM; `CHANGES REQUIRED` for this point only. Way A for lists, as advice. Nothing run; no security approval. [[2026-12-26_DPT-PLAN-020_r3_Delta_Review]]
- **Routine decisions of the agent, proposals until the plans are accepted:** the acceptance of U06-NB needs no page of the website, and eleven lines are carried forward to U07-B (DPT-PLAN-020 r4, section 13.1); the amendment is an own task, DPT-PLAN-021, with an own branch, because it changes an accepted contract and has an own verdict.
- **Not decided:** P20-1, P20-2, P21-1, publication of the new commits, U1, S1-R, U3-P, A1-P, P2, P18-6a, Q-F, BatchA, any building task. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2026-12-26 — P20-1 and P20-2: DPT-PLAN-020 r4 accepted; DPT-PLAN-021 r2 written (DPT-PLAN-015 S46)

- **Publication authorization (Human Owner), ended:** "Publish both": [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at `08258e43cb62688c01ed8bb025a967af5555a4bc`; [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) created as Draft at `d9f9e1e5b38be2f301f4e16c7dd2232c067e6064`, 2026-12-26 05:38Z.
- **Reviewer decisions (ChatGPT, planning only, handed over by the Owner):** DPT-PLAN-020 r4 `ACCEPT AS PLANNING`, F20-R3-01 closed; DPT-PLAN-021 r1 `CHANGES REQUIRED`, F21-01, MEDIUM. Nothing run; no security approval.
- **Human Owner, 2026-12-26: P20-1 yes** (the plan, as planning); **P20-2 yes** (the task of U06-NB also builds the service's side of the encrypted hop). [[Post_PR30_Owner_Decision_Register]], section 24. In force with the merge of #63.
- **Routine decisions of the agent:** the wording of T20-26 for the time after the amendment stands in DPT-PLAN-021, because the accepted text of DPT-PLAN-020 is not edited; #63 is merged before #64, which then carries the last records.
- **Not decided:** P21-1, publication of the new commits, U1, S1-R, U3-P, A1-P, P2, P18-6a, Q-F, BatchA, any building task. DATA-01, DATA-04 and SEQ-01 stay PENDING. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.

## 2027-01-01 — P21-1: lists may carry the source address; direction BIG-01 (DPT-PLAN-015 S47)

- **Publication authorization (Human Owner), ended:** "Publish both", 2026-12-26 06:28Z: [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at `1a4280c`, Ready for Review; [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64) at `65e89de`, Draft.
- **Merge by the Human Owner:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63), 2026-12-26 07:17:17Z, `eb792e6f834034ffb802c25ed70c209c8b0bb875`. P20-1 and P20-2 are in force.
- **Reviewer (ChatGPT, planning only):** DPT-PLAN-021 r2 `ACCEPT AS PLANNING`, F21-01 closed, no new finding. [[2027-01-01_DPT-PLAN-021_r2_Confirmation]]
- **Human Owner, 2027-01-01 13:47Z: P21-1 yes.** [[Post_PR30_Owner_Decision_Register]], section 25. In force with the merge of #64.
- **Human Owner, 2027-01-01: BIG-01,** all of U01 to U13 in scope. No gate and no reserved decision changed.
- **Routine decisions of the agent,** proposals until the Owner merges: contracts for materials and notes and for My Cart now, because they wait for nobody; U12 in six parts; both workstreams have their own plan numbers.

## 2027-01-02 — #64 merged; DPT-PLAN-022 to 025 reviewed, r2 written (DPT-PLAN-015 S48)

- **Merge by the Human Owner:** [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64), 2027-01-01 15:15:19Z, `070e1e04fdc9811ea2a215b10536e3c734153f31`. P21-1 is in force.
- **Publication authorizations (Human Owner), all ended:** "Publish all three", 14:13Z: #64 Ready for Review, [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65), [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66). "Publish draft PR", 14:41Z: [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67). "Publish draft PR", 15:03Z: [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68).
- **Reviewer (ChatGPT, planning only, handed over by the Owner):** r1 of DPT-PLAN-022, 023, 024 and 025: each `CHANGES REQUIRED`. Nothing run; no security approval.
- **Human Owner:** no decision about the content. P22 to P25 are asked after the confirmation.
- **Routine decisions of the agent,** proposals until the Owner merges: report S48, section 4. **Two of them change older texts and are named as amendments, not as explanations:** the number in place of a stored key (DPT-PLAN-023, section 3), and the planned change of U03 and of the map's wording for pictures (DPT-PLAN-025, section 2; only a proposal to plan it).

## 2027-01-02 — P22-1 to P22-3; second round of reviews for DPT-PLAN-023 to 025 (DPT-PLAN-015 S49)

- **Human Owner, 2027-01-02 06:50Z: P22-1, P22-2 and P22-3 yes.** [[Post_PR30_Owner_Decision_Register]], section 26. In force with the merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65).
- **Publication authorization (Human Owner), ended:** "Publish all four", 2027-01-01 16:17:13Z: new commits and descriptions for [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65), [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66), [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) and [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68), all stayed Drafts.
- **Reviewer (ChatGPT, planning only, handed over by the Owner):** DPT-PLAN-022 r2 `ACCEPT AS PLANNING`; DPT-PLAN-023 r2, 024 r3 and 025 r2 `CHANGES REQUIRED`, seven points. Nothing run; no security approval.
- **Routine decisions of the agent,** proposals until the Owner merges: report S49, section 4.

## 2027-01-02 — Merge of #65, publication, IMP-VOC-01

- **Publication authorization (Human Owner), ended:** "Publish all four", 2027-01-02 09:36:33Z: [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) at `44c6beb`, Ready for Review; [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) `4bd7a36`, [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) `499555b`, [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68) `ecfbece`, Drafts. Read back.
- **Human Owner, 2027-01-02 10:07:03Z: merged [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65)** as `7d23b7ccc33d367829d93f29e03c3280a732e6ae`. DPT-PLAN-022 r2 and P22-1 to P22-3 are in force. P22-3 is used for IMP-VOC-01.
- **Routine decisions of the agent,** proposals until the Owner merges: E1 to E9 in the task note of IMP-VOC-01.

## 2027-01-02 — Publication of the checker, plan for storing notes

- **Publication authorization (Human Owner), ended:** "Publish both", 2027-01-02 10:24:32Z: new Draft [#70](https://github.com/kraveerachat/DoomParfum-By-TK/pull/70) at `1f818c8ecd016ebb1ee6726cf2b534c8f9bb2f9e`; [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) at `c008768ffa93d83d45e365a22ec0791bd529800a`. Read back.
- **Decisions of the Owner about DPT-PLAN-026:** none. Its proposals, MC-4 among them, are in force only after the review, the answers to P26-1 to P26-3 and the merge.

## 2027-01-02 — Publication of the plan for storing notes, plan for taking in one picture

- **Publication authorization (Human Owner), ended:** "Publish both", 2027-01-02 10:34:41Z: new Draft [#71](https://github.com/kraveerachat/DoomParfum-By-TK/pull/71) at `0d84666a9457df9df943f52562a35b0a444e4593`; [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) at `015c213e5ae36a75d8ddbc94bec0e1eb201a599a`. Read back.
- **Decisions of the Owner about DPT-PLAN-027:** none. Its proposals, MC-5 and the exception for own photos among them, are in force only after the review, the answers to P27-1 to P27-4 and the merge. MEDIA-01 and MEDIA-02 are unchanged.
