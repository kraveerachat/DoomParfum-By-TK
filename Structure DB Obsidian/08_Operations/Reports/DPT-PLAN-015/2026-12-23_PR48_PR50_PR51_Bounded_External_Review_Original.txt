# DoomParfum By TK — bounded external review of PRs #48, #50 and #51
Date: 2026-12-23 (Asia/Bangkok)
Reviewer: ChatGPT, non-author of the implementation and documents examined. Prior planning advice and continuing conversation are disclosed. This is not a fresh isolated reviewer session, not a security review, and not G-IND. The Owner must decide whether this ordinary review provenance is eligible under each applicable handoff. No repository, GitHub or Obsidian write was made; synchronization PENDING. No claim, gate, contract, receipt or publication has been approved by this report.

## 1. Exact checkpoints
Read back via GitHub: main base 12f829a4e07907031d65060aceaef2b9aa1fa5a4; #48 1a33491974f0821e9656aa677b57fcd287aeaa59 (149 files), #50 36d4a83d99e80bb3605d1baf9b702d500299be94 (47 files), #51 f6ca6455481c4bcf6dbe4a70ebcf82825333c66a (12 files). All open Draft, unmerged. Local successor 09b771a is reported by the author, not inspected. Read current AGENTS and DEVELOPMENT_WORKFLOW at base. Public only, no retrieval of private dataset.

## 2. #48 V1.2 — ACCEPT WITH FINDINGS (bounded level-1 source/visual opinion only)
Reviewed technical checkpoint 1f54af83276ca871594c402473c6a69fa2ff3080: external review package, DPT-PLAN-014 acceptance criteria and scope, 18 selected source files (mock adapter/dataset/validate/refs, reader/contract, server reader/mode, explore/detail, card/form/language/image components, href, messages and CSS), approved localization record, checklist and screenshot index. Visually examined exactly four kept author screenshots: catalogue TH 375, catalogue EN 1440, missing-notes record TH 375, missing-record TH 375. No browser or full runtime suite was independently run; the screenshots were created by the author, not the reviewer. No code tree or whole screenshot manifest independently rehashed. Source review covered ordinary functionality only. Other areas including specialized security are NOT CHECKED.

Evidence: desktop and mobile pages show synthetic markers, page-scoped ranges, mock cards, language controls and explicit missing-information states. Source shows filtering of usable-name records, name/brand search, combined filters and ordering tie-break, distinct states and note-layer order, capability-driven controls, localized link switching. Static evidence does not establish interactive behavior, complete fixture coverage or all widths. No material functional defect found in reviewed ordinary scope.

Finding WEB-01 (LOW, nonblocking): catalogue-entry.tsx says the link is named by the title, but the link includes the visible image-unavailable message in image-placeholder.tsx before the heading, not just the product title. Author accessibility-tree evidence agrees. Prefer product-name-first accessible naming while preserving visible missing-image information. For this mock it remains distinguishable; a real screen reader has not been used. If the Owner decides to fix it now, test changed accessible naming and its keyboard behavior, with the change reviewed on its new SHA; alternatively log as a deferred accessibility improvement for U07. Do not reopen approved copy unnecessarily.
Question 2: accepted 60-second local single-process page history is reasonable within mock scope; localized expired-state text directs user to restart. Runtime expiry remains unverified by this reviewer.
Question 3: removal of instant search, description search and readable links is an approved tradeoff; name/brand search, stable record navigation and visible filters are an ordinary replacement. Do not reinstate unapproved behavior.

Criteria (partial evidence is NOT full confirmation):
A01 NOT CHECKED — read port calls validation; validator negative suite not independently run.
A02 NOT CONFIRMED — server adapter is visible; build output and complete pagination not verified.
A03 NOT CONFIRMED — sort/slice and range display read; no full 48-record traversal independently performed.
A04 NOT CHECKED — expiry wording read; behavior not exercised.
A05 NOT CONFIRMED — distinct scalar and note text supported by source/screenshots, not all matrix cells checked.
A06 NOT CONFIRMED — source and missing-note screenshot support separation/order; not every width tested.
A07 NOT CONFIRMED — controls depend on declared capabilities; live-shape test not executed.
A08 NOT CONFIRMED — invalid-filter outcome/reset and unknown-key cleanup exist; interactive behavior not tested.
A09 NOT CONFIRMED — Thai not-found screenshot viewed, not independent status verification.
A10 NOT CONFIRMED — synthetic data/marker and fixture validation source read; complete fixture test not run.
A11 NOT CONFIRMED — language href source shows declared keys retained and search/page dropped; no-script navigation not run.
A12 NOT CHECKED — author regressions only.
A13 NOT CONFIRMED — visual samples and code considered; keyboard/axe/screen reader not independently exercised (WEB-01).
A14 NOT CHECKED — deferred specialized review.
A15 NOT CHECKED — independent build and CLS measurements unavailable.
A16 NOT CONFIRMED in full — final localization approval record observed, and sample text renders; complete approved string-to-build parity not checked.
A17 NOT CHECKED — deferred specialized review.

The 215/215 unit and 330/330 each Chrome/Edge remain author evidence. The 44-file documentation validator is not a website test and the inherited diagnostics remain. Owner may decide bounded level-1 review plus the author tests are sufficient for ordinary mock functional acceptance only if the merged plan permits; otherwise obtain the outstanding independent checks. Keep deferred gates open. No new final receipt or merge solely on this report.

## 3. #51 localized 404 r3 — READY WITH CHANGES (ordinary planning, not security approval)
Read handoff, r3 amendment at published #51 head, accepted SUS-1 r8 at main (relevant section 10B), evidence 1 and 2 as author measurements. Source commits read on GitHub, not separately rehashed by reviewer.
Recommendation: R can be an honest interim presentation for a missing record if the Owner explicitly accepts the first response being 307, final 404, and address changing. Do not call this original-URL first-response 404. No 200 fallback, and no actual framework behavior independently reproduced here.

LR08-01 (BLOCKS planning closure): agree O-1. Amendment must explicitly reconcile the original section 10B 'Unknown records' method and blocker rule. In addition, SP-01, SP-03 and SP-08 wording must explicitly reflect R's final 404 vs its original first-response condition. Write a single consistent normative amendment including these affected clauses, without altering unrelated prerequisites; do not edit accepted r8 directly. Preserve SP-02, SP-04 through SP-08 requirements except the expressly amended status semantics. Do not mark any of these implementation criteria passed.
LR08-02 (SHOULD CHANGE before merge): agree O-2/O-3 at a functional-planning level. AC-404-5 should explicitly cover both English and Thai; AC-404-7 should distinguish normal direct navigation from internal navigation and include Back behavior and the observed response type/status, with ordinary consistency expectations. Specialized privacy/security equivalence and response constraints remain for the eligible reviewer; no security attestation here.
LR08-03 (SHOULD CHANGE): in option comparison, label R's same-page-as-unknown-route conclusion as designed/not directly measured in retained author evidence. Test it in later implementation. Keep author evidence coverage accurate: JS-disabled browser measurement is Thai only; both server languages measured. Other accessibility and live-service cases not tested. All twelve criteria remain SPECIFIED NOT RUN.
Questions 3/4 on data exposure and response comparison: reserve for specialized review, do not approve exceptions merely on a functional opinion. No additional security reproduction steps supplied.
Result: retain R as recommended direction, revise r4 on the same branch, then review the bounded changes. Owner decides L1; only approved merge changes the contract. U03/UP-G1 and other prerequisites remain.

## 4. #50 U02 policy r2 — CHANGES NEEDED (advisory planning review; fresh-session restriction not met)
Read U02 handoff, policy r2, I1 manufacturer reference and catalogue expansion plan at published head. No direct manufacturer product page read or private evidence verified. Nine handoff questions answered:
Q1 Disagree as written: NOT STATED is evidence of missing edition wording, not proof of the exact edition of a historical dataset record. One current product does not establish historical formulation/edition identity. Keep OPEN under current DATA-02 unless exact edition is proven or an explicit planning amendment defines an acceptable narrower identity without an edition claim. Never infer a year, edition or formula. Record limitations and reopen on contradictory evidence.
Q2 Agree unknown concentration remains OPEN for exact identity.
Q3 Agree a separate named decision checker is required. OWNER_SELF is a disclosure, not a substitute for the independent second person.
Q4 Agree no sample-only acceptance under current rule.
Q5 H/L/D/S useful; reconcile precise house proof requirement across policy and expansion plan, distinguish evidence of faithful copying from identity, rights and display approval.
Q6 Nine cases tried conceptually, no real record execution. Key mismatch: reject proposed linkage; additional neighbor, ambiguous same-name pair, refused evidence, search-only, missing concentration: OPEN; different concentrations: distinguish only on sufficient evidence; disagreement in notes: keep separately; no-edition single current product: OPEN under current DATA-02 unless amendment. No canonical merge or database write.
Q7 Reproducibility not demonstrated: define bounded neighbor inventory, evidence per source/date and what 'ruled out' means, then exercise nine paper cases; do not automatically decide identity based on label overlap.
Q8 Prefer mostly-clear medium houses after the pilot and Mancera trial; reconcile contradictory order, distinguish pilot two perfumes from remaining 51 Afnan records; resolve all wave scheduling before operational review.
Q9 File-level hash equality helps prove fidelity of retrieved file, not truth of each derived claim, identity, rights or field extraction. Any batch proof replacing authorized manual check needs separate approved U01 revision, not a shortcut.

U02-01 (BLOCKS): reconcile explicit DATA-02 exact-edition requirement with proposed NOT STATED; present Owner choice of retaining or formally amending the rule.
U02-02 (BLOCKS before accepting records): specify relevant U01 accepted claims, exact house proof and second checker consistently; current section 7 says only 'an accepted U01 claim' whereas first-product and expansion work distinguish multiple fields. Identity may not promote claims, override rights or authorize canonical merge.
U02-03 (SHOULD CHANGE): expansion says 'only one house' per batch but later combines very small houses; distinguish scheduling bundle from house-specific evidence and individual decisions. Pilot/trial wave ordering as above. 6,236 and 20,187 arithmetic matches the stated counts but is a planning estimate, not independently verified dataset. Measure before dates.
U02-04 (SHOULD CHANGE): document neighbor search scope and historical vs current evidence, treat overlap threshold and sorting word list as unvalidated prioritization only. No claim acceptance today.
Result: no acceptance of afnan-9-am, no BatchA/U02 implementation or retrieval authorized. Keep all 46 claims 43 DEFER, 3 UNKNOWN, 0 ACCEPT. Policy review is advisory pending eligibility/fresh session or Owner-approved alternative if workflow permits.

## 5. U01 r14 — BLOCKED FOR REVIEW INPUT
Public handoff read. Exact private contract and gate package required and not provided to this reviewer. Do not infer answers G1-G11 from handoff alone. Owner may provide private files through an approved channel for a bounded data-governance planning review. No review of private security materials or G-IND/Q-F status asserted.

## 6. Live copy (44 draft texts at published #50 head) — recommendations, not Owner approval
Read all 44 English/Thai pairs. Recommend LT-13 (a): "โน้ตกลิ่นที่ระบุในแหล่งข้อมูลบอกถึงกลิ่นที่รับรู้ได้ ไม่ใช่รายการส่วนผสม". Keep wording of all 10 group A entries recommended, subject to Owner approval and final context. Recommend all remaining entries as drafted except these proposed readability/precision changes:
LT-09: "ข้อมูลแต่ละส่วนมาจากแหล่งที่ระบุไว้ ผ่านการตรวจทานโดยผู้ตรวจทาน และแสดงเฉพาะเมื่อได้รับอนุญาต แคตตาล็อกอาจยังไม่มีรายการ"
LT-16: "สิ่งที่มีในสมุดบันทึกนี้"
LT-19: "ส่วนต่อไปนี้ยังไม่เปิดใช้งาน: ภาพประกอบ การจับคู่กลิ่น รายการโน้ต แหล่งซื้อ ตะกร้าส่วนตัว และคอลเลกชัน แต่ละส่วนต้องได้รับการอนุมัติก่อนพัฒนา" — align English shops/cart wording with personal bookmark non-commerce intent, not checkout.
LT-28: "แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และระบุอย่างชัดเจนเมื่อข้อมูลยังไม่ทราบหรือไม่สามารถแสดงได้" — align English to distinguish unavailable/unknown, not imply nonexistent facts.
LT-43: "แสดงเฉพาะชื่อโน้ต ไม่ได้ระบุปริมาณของส่วนผสม" — align English, clarify notes not disclosed formula.
Reviewed/approved-for-display promises only go live after service and rights gates are actually enforced; LT-23 only with accepted attribution and actual displayed record, no permission inferred from license statement. Current V1.2 copy unchanged. D-LIVE-1 in principle, not implementation.
 
## 7. Tool execution and publication
USED GitHub read-only PR metadata, exact public file reads, visual inspection of four kept screenshots, manual source/plan/table comparison. No application tests, database tests, browser navigation, independent security tests, full diff inspection or full manifest reproduction.
NEW OWNER ACTIONS: choose LT-13 and other recommended copy changes; approve any ordinary bounded-review treatment subject to actual workflow; provide U01 private files only for authorized review. Author may prepare narrowly scoped r4 and U02 successor plan, preserving all protected content. No push/merge/implementation authorized by this review.
GIT_WRITE=NO; GITHUB_WRITE=NO; OBSIDIAN_WRITE=NO; OBSIDIAN_SYNCHRONIZATION=PENDING; PRODUCTION_MUTATION_PERFORMED=NO.
