---
id: DPT-PLAN-016-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r1
tags: [doomparfum, planning, frontend, live-pages, localization, accessibility, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Pages without mock data (U07-A): planning proposal

**Planning only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-016_Pages_Without_Mock_Data]]. Nothing here is in force before the Owner merges it.

## 1. Goal

The website gets a second build that contains **no invented perfume and no real one**. Home, Catalogue, Notes and About work in English and Thai and say honestly that nothing is released yet. This settles the texts, the empty states and the removal of the mock before the first real record exists.

**It is not the live website.** It runs on one computer, asks no service, has no sign-in and stores nothing. It does not bring the first real record closer; U01 to U03 decide that.

## 2. What it is based on

| Source | What it says | State |
|---|---|---|
| [[Post_PR30_Dependency_and_Gate_Map]], P30-U07 | A presentation part on own invented content may run beside the other units "after its separate exact UI approval"; real data still needs U06 | Merged |
| [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], §12, BJ-07, LR-07, APP03-T09, T18, T33 | Home: fixed text only. Catalogue: honest empty state. Notes: approved text, no list. About: fixed text. No mock module in such a build | Accepted design |
| [[DPT-PLAN-014_Mock_Catalogue_V1_2_Plan]], §5.5, §5.6, §17 | One setting chooses the build; list of what leaves with the mock | Merged; V1.2 is on `main` at `540d049` |
| [[DPT-PLAN-012_Luxury_Frontend_Editorial]], [[DPT-PLAN-013_Frontend_V1_1_Amendment]] | Colours, fonts, lines, header, routes | Merged; **unchanged here** |
| 44 texts, LT-01 to LT-44 | Approved word for word by the Owner on 2026-12-23 (TXT-1); copied in section 12 | Approved wording |
| D-LIVE-1 | Home, Notes and About start without perfume data | Owner, in principle, 2026-12-23 |
| WEB-01 and two missing tests of V1.2 | Moved to U07 by the Owner on 2026-12-23 | Open |

## 3. Four points the first outline did not see

An outline of this task stands in `DPT-PLAN-015_U04_U07_Task_Proposals.md` (PR #50, section 14). Reading the code against the accepted contract changed it:

1. **"Live" must stay closed.** Today every build that is not the mock shows only "The catalogue is temporarily unavailable". That is an accepted safety rule. This plan keeps it and adds a third build next to it.
2. **The 404 page.** The localized 404 of V1.2 uses an experimental function of Next.js. The Owner allowed it for the local mock only, and the contract forbids it in a live build (T18). Today the setting is on in every build, also in the closed `live` one; U07-B has to settle that. The replacement is not demonstrated yet. So this build needs an explicit answer (P16-2).
3. **Mock texts travel to the browser.** The browser receives the complete list of texts, used or not. Hiding a page is not enough: the texts of the mock must be absent from the build.
4. **WEB-01 changes the mock too.** The list card exists once. Its new spoken order also applies to V1.2.

## 4. The three builds

| Setting `DPT_UI_MODE` | Shows | Changed here |
|---|---|---|
| `mock` | V1.2 as merged | Only the spoken order of a list card (WEB-01) |
| **`nodata`, new** | The pages of this plan | New |
| `live` | "The catalogue is temporarily unavailable" on every page | **No.** Opened later by U07-B |

- The setting is fixed when the website is built. An unknown value stops the build, as today. The default stays `mock`.
- **One source for each build, never a fallback.** `nodata` answers each question with a valid, empty READ-1 page that passes the existing validator under the rules for real data. A mock value would be refused there. `live` never uses this empty source: **a failed service must not look like an empty catalogue.**
- `nodata` contains no service address, no credential and no code for a service.

## 5. Pages

The layout, colours, fonts, header and footer of V1.2 stay. New sections use patterns that V1.2 already has; no new colour, font or component style.

| Page | Top to bottom | Left out |
|---|---|---|
| **Home** | Title (as today), LT-01, button LT-02, drawing with LT-03 and LT-04; three layers with LT-05 to LT-07; new section LT-08, LT-09 | Featured, families, articles |
| **Catalogue** | LT-35, LT-39, search field; heading LT-41, text LT-42, link LT-38 | Filters and order (READ-1 offers none), list, paging |
| **Notes** | Title, LT-10; section LT-11 with LT-12 to LT-14 | List of notes, search, letters, links |
| **About** | Title and purpose (as today), LT-15; LT-16 with LT-17, LT-18; "What remains future" with LT-19, LT-20; LT-21, LT-22 | Articles, "following a note", LT-23 |
| **Every page** | LT-28 at the top; LT-24 to LT-27 and LT-29 to LT-31 in header, footer and windows | The word "Mock" and its marker |
| **Perfume address** | Always the 404 page, because no record exists: LT-33, LT-34 | The record page |
| **Page failed** | LT-32 | |

### States

| State | Where in this build | Words |
|---|---|---|
| **Empty** | Catalogue, also after any search | LT-41, LT-42 |
| **Not available yet** | Notes: no list of notes | LT-10 |
| **Unknown and unavailable values** | Explained on Notes. The values themselves appear with the first record | LT-14: "Not recorded" and "Not available" have different meanings |
| **Source failed** | Not reachable here; shown by the `live` build | "The catalogue is temporarily unavailable" (approved with V1.2) |

### Images

No record, so no record image. The placeholder of V1.2 (first letter, "Image not available") stays in the shared list card for later records. **No picture of a product, a shop or the dataset is added or linked;** that belongs to U08 and U09. The drawings on Home are the project's own. The drawings that belong to invented perfumes and families are not part of this build.

### Language

- Every visible text is an approved one: LT-01 to LT-44, or a V1.2 text without a mock word. **No new text is needed.** A check of all 180 texts found 21 more with a mock word; each belongs only to a part that is left out.
- The words for the same thing are the same on every page: โน้ต, ท็อปโน้ต, ฮาร์ตโน้ต, เบสโน้ต, แคตตาล็อก, แบรนด์.
- LT-28 is longer than the line it replaces. It is checked at 320 and 375 px.
- **"Reviewed" is a promise.** Seven texts say that information is reviewed (LT-01, -09, -10, -15, -18, -28, -42). They are true while nothing is shown. Before real data, U06 and the permissions must enforce them.

## 6. WEB-01: the spoken name of a list card

**Today** the picture text comes first in the link, so a screen reader probably says "Image not available" before the perfume name. **Proposed:** in the page source the title comes first and the placeholder second; on the screen the picture stays above the title.

Done when all five conditions of V1.2 are met:

1. The perfume name comes first in the spoken name, in English and Thai.
2. The visible picture text stays, and the card looks the same.
3. The comment in the code describes the real behaviour.
4. A test checks the spoken name and the keyboard order.
5. **A person has listened to one list page with a screen reader.** An automatic test does not replace this.

## 7. Scope

| In scope | Out of scope |
|---|---|
| The `nodata` build, its empty source, separate text lists for each build | Any connection to a service or database; real data; import |
| Home, Catalogue, Notes, About and the 404 in both languages | Sign-in, session, sign-out (U07-2); record pages with real values |
| A check that no mock content is in the finished build | Opening the `live` build; status 503 and the redirect for missing records (U07-5, #51) |
| WEB-01 | New design, images, matching, collection, cart |
| The two missing tests of V1.2 | Publication outside this computer |

### Changes to accepted behaviour, accepted only by merging this plan

| ID | Change | Why |
|---|---|---|
| C16-01 | `DPT_UI_MODE` accepts `nodata` | Keeps `live` closed |
| C16-02 | The rule "any mode but mock shows no page content" becomes "`live` shows no page content" | The new build has pages |
| C16-03 | The experimental 404 function is also used by the local `nodata` build | P16-2 |
| C16-04 | Spoken order of a list card, also in the mock | WEB-01 |

## 8. Keeping mock and real apart

1. **By build:** each build includes only its own source, texts, record addresses and drawings. An unused import is not proof.
2. **Checked on the finished build,** server and browser parts, by a search for every invented record, house, note, article sentence, reference and mock text. The search list is made from the mock files, so new mock content is covered automatically.
3. **The check must be able to fail:** the same search on a mock build has to find them.
4. **The other direction:** a mock build contains no text or source of `nodata`, and neither build contains a service address or credential.
5. Existing checks for secrets, computer paths, outside addresses and storage run on both builds.

*Suggested way, not binding:* one small module for each build, chosen by an alias in `next.config.ts`. The installed Next.js 16.4.6 has this option. Whether it removes everything is shown by check 2 and not assumed.

## 9. Acceptance criteria

All are SPECIFIED, NOT RUN.

| ID | Criterion |
|---|---|
| U7A-01 | `nodata`: the eight pages answer 200, in the right language from the first byte, with one main heading and the approved title |
| U7A-02 | Every visible or spoken text equals an approved text, compared character by character with section 12 or the V1.2 list |
| U7A-03 | The catalogue shows LT-41 and LT-42; any search does the same. No count, record or filter appears |
| U7A-04 | Every perfume address, also those of the mock, gives the localized 404. No redirect, no search for a record |
| U7A-05 | The finished `nodata` build passes the check of section 8, and the same check fails on a mock build |
| U7A-06 | The `live` build still shows only "The catalogue is temporarily unavailable", in both languages, and never LT-41 |
| U7A-07 | A source that fails, answers wrongly or sends a mock value leads to "temporarily unavailable", never to the empty text |
| U7A-08 | V1.2 is unchanged except C16-04: all its existing tests pass; a changed test is named with its reason |
| U7A-09 | WEB-01: conditions 1 to 4 pass; condition 5 is recorded with program, version, page, language and person |
| U7A-10 | New tests, without JavaScript: the language switch keeps filters and order; a wrong filter is explained in Thai |
| U7A-11 | Accessibility, section 10 |
| U7A-12 | Every link works; the language switch keeps the page; Back, reload and jump links work; no outside request; nothing stored in the browser |
| U7A-13 | Protection headers, no-store, noindex and the refusal of other methods are the same as in V1.2, on both builds |
| U7A-14 | The Owner has looked at the four pages in both languages on phone and desktop and approved them |

## 10. Tests

| Kind | What | Where |
|---|---|---|
| Unit | Empty source through the validator; three states apart; refused mock value; separate text lists; addresses | Node, inside the Docker build |
| Build | Section 8 on both finished builds, with the negative control | Output folder of the Docker image |
| Browser | U7A-01 to -04, -06, -10, -12, -13 | Chrome and Edge, against the Docker build |
| Regression | The complete V1.2 suite on the mock build | Chrome and Edge |
| Look | Phone 375, tablet 768, desktop 1280 and 1440 px, English and Thai | Screenshots for the Owner |

**Accessibility (target WCAG 2.1 AA, no claim of conformity):** no axe finding on all pages and windows; one main heading and a correct order; everything reachable by keyboard with visible focus; targets of 44 px; no sideways scrolling at 320 px and at 400 % zoom; text spacing; reduced motion; forced colours; Thai marks not cut off; every page readable without JavaScript.

**Named as NOT RUN unless somebody does it:** Firefox, Safari, a real phone, a second screen reader.

## 11. Decisions, dependencies and review

**Merging this plan accepts the recommendations below** and C16-01 to C16-04, unless the Owner writes otherwise.

| ID | Question | Recommended | Otherwise |
|---|---|---|---|
| **P16-1** | An own build `nodata`, with `live` closed? | **Yes** | Open `live` now. It would then need the new 404 first |
| **P16-2** | Use the experimental 404 function also for this local build, on Next.js 16.4.6 only? | **Yes.** It never goes online. The ban for a real live build (T18) stays | Wait for the tested replacement of #51; this task then waits too |
| **P16-3** | Keep the search field although the catalogue is empty? | **Yes.** Same page as later; every search says that nothing is released | Hide it until the first record |
| **P16-4** | Fix WEB-01 in the mock as well? | **Yes,** it is the same card | Two different cards |

| Needed before | What | State |
|---|---|---|
| The merge of this plan | V1.2 merged | Done, `540d049` |
| The merge of this plan | #51 merged. *Not a technical need of this build; the order agreed so far, so that the later 404 is settled first* | Open, Owner |
| Building | This plan merged; a task of its own (proposed ID IMP-WEB-05) | Open |
| Acceptance | A functional review by somebody who did not write it; U7A-14; condition 5 of WEB-01 | Open |
| **Not needed** | U01, U02, U03, UP-G1, H-1, H-2: no real data, no session, no redirect | They stay open and stay required for U07-B |

**Security:** no approval follows from this task. If the work needs a change to the protection headers, methods, form checks or sessions, it stops and asks.

### Steps of the later task

1. Three builds, empty source, `live` unchanged. 2. Separate text lists with the approved texts. 3. The four pages. 4. Check of the finished build with its negative control. 5. WEB-01 and the two missing tests. 6. Tests in both browsers, screenshots, demo for the Owner. 7. Functional review, corrections, records.

**Files expected to change:** `next.config.ts`, `Dockerfile`, `scripts/scan-output.ts`; in `src`: `server/mode.ts`, `server/reader.ts`, `server/catalogue-state.ts`, `proxy.ts` (only where it takes its record addresses from), `components/root-shell.tsx`, `mock-label.tsx`, `catalogue-entry.tsx`, `image-placeholder.tsx`, `query-input.tsx`, `views/`, `i18n/`; `tests/`, `e2e/`. **Not:** `read/contract.ts`, `read/validate.ts`, database, service.

**Going back:** build with `mock`, or revert the one implementation PR. No data, setting or account is touched.

**Risks:** mock text left in a shared file (check 2 of section 8); the empty page taken for a finished live website (LT-28, LT-42 and this plan say otherwise); a changed V1.2 test hiding a fault (U7A-08).

## 12. The approved texts

Copied by script from `DPT-PLAN-015_Live_Text_Owner_Table.md` (PR #50, commit `cd1492c0dd7fbc30637f4acbc836e76d0190c30a`), so that this plan does not depend on that PR. **If the two ever differ, the Owner table wins.** "Key" is the place in the V1.2 text files; all 37 existing keys were found.

| No. | Place | Key | English | Thai | In this build |
|---|---|---|---|---|---|
| LT-01 | Text under the title | `home.lead` | A private notebook for reading about fragrance. It shows what has been reviewed and says when something is not known. | สมุดบันทึกน้ำหอมส่วนตัวที่แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และบอกตรงไปตรงมาเมื่อยังไม่ทราบข้อมูล | Yes |
| LT-02 | Main button | `home.cta` | Open the catalogue | เปิดแคตตาล็อก | Yes |
| LT-03 | Description of the large drawing, for screen readers | `home.heroAlt` | Abstract drawing: a folded paper sheet and a dark slab crossed by contour lines. | ภาพวาดนามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน | Yes |
| LT-04 | Line under the large drawing | `visual.caption` | Abstract drawing, not a product | ภาพวาดนามธรรม ไม่ใช่ภาพผลิตภัณฑ์ | Yes |
| LT-05 | Three layers: Top | `home.folioTop` | What a source lists first. It names notes, not amounts. | โน้ตที่แหล่งข้อมูลระบุไว้เป็นลำดับแรก บอกชื่อโน้ต ไม่ได้บอกปริมาณ | Yes |
| LT-06 | Three layers: Heart | `home.folioHeart` | What a source lists in the middle. If nothing was recorded, the page says so. | โน้ตที่แหล่งข้อมูลระบุไว้ในระดับกลาง หากไม่มีการบันทึกข้อมูล หน้าน้ำหอมจะระบุไว้ตามจริง | Yes |
| LT-07 | Three layers: Base | `home.folioBase` | What a source lists last. An empty list means that no notes have been recorded there yet, not that there are none. | โน้ตในระดับสุดท้ายของพีระมิดกลิ่น หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต | Yes |
| LT-08 | New section, heading | `new` | How information gets here | ข้อมูลในสมุดบันทึกนี้มาจากไหน | Yes |
| LT-09 | New section, text | `new` | Each piece of information comes from a named source and is checked by a reviewer. It appears only when we may show it. The catalogue may still be empty. | ข้อมูลแต่ละส่วนมาจากแหล่งที่ระบุไว้ ผ่านการตรวจทานโดยผู้ตรวจทาน และแสดงเฉพาะเมื่อได้รับอนุญาต แคตตาล็อกอาจยังไม่มีรายการ | Yes |
| LT-10 | Text under the title | `notes.lead` | A list of notes is not available yet. Notes appear on a fragrance's page once they have been reviewed. | ยังไม่มีรายการโน้ตในส่วนนี้ โน้ตจะแสดงในหน้าน้ำหอมแต่ละรายการเมื่อผ่านการตรวจทานแล้ว | Yes |
| LT-11 | New section, heading | `new` | How to read notes here | วิธีอ่านโน้ตในสมุดบันทึกนี้ | Yes |
| LT-12 | New section, 1st paragraph | `new` | A source may sort notes into top, heart and base, or give one general list. We keep them as the source gives them and do not fill gaps. | แหล่งข้อมูลอาจแบ่งโน้ตเป็นท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต หรือให้มาเป็นรายการเดียว เราแสดงตามที่แหล่งข้อมูลระบุ และไม่เติมส่วนที่ขาด | Yes |
| LT-13 | New section, 2nd paragraph | `new` | A note is an impression that a source names. It is not a list of ingredients. | โน้ตกลิ่นที่ระบุในแหล่งข้อมูลบอกถึงกลิ่นที่รับรู้ได้ ไม่ใช่รายการส่วนผสม | Yes |
| LT-14 | New section, 3rd paragraph | `new` | "Not recorded" means that the source gives no information. "Not available" means that we cannot show it. A list may be incomplete. | “ไม่ได้บันทึกข้อมูล” หมายถึงแหล่งข้อมูลไม่ได้ให้ข้อมูลไว้ “ไม่สามารถแสดงข้อมูลได้” หมายถึงเราไม่สามารถแสดงข้อมูลนั้น รายการโน้ตอาจไม่ครบถ้วน | Yes |
| LT-15 | Text under the title | `about.lead` | DoomParfum By TK is a private place to read about fragrance. It is built in steps. Each step shows only what has been reviewed and approved. | DoomParfum By TK เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม พัฒนาทีละส่วน โดยแต่ละส่วนแสดงเฉพาะข้อมูลที่ผ่านการตรวจทานและได้รับอนุมัติแล้ว | Yes |
| LT-16 | Heading of the feature list | `about.demonstrates` | What this notebook offers | สิ่งที่มีในสมุดบันทึกนี้ | Yes |
| LT-17 | Feature list, 1st item | `catalogue.aboutDemo` | Searching the catalogue by name or brand and paging through the results. | การค้นหาในแคตตาล็อกจากชื่อหรือแบรนด์ และเปิดดูผลลัพธ์ทีละหน้า | Yes |
| LT-18 | Feature list, 2nd item | `about.demo2` | Reading the notes of a fragrance by layer, once they have been reviewed. | การอ่านโน้ตของน้ำหอมตามระดับ เมื่อข้อมูลผ่านการตรวจทานแล้ว | Yes |
| LT-19 | Future section, 1st paragraph | `about.scopeText1` | These parts are not available yet: images, scent matching, the list of notes, places to buy, the personal cart list and the collection. Each needs approval before it is built. | ส่วนต่อไปนี้ยังไม่เปิดใช้งาน: ภาพประกอบ การจับคู่กลิ่น รายการโน้ต แหล่งซื้อ ตะกร้าส่วนตัว และคอลเลกชัน แต่ละส่วนต้องได้รับการอนุมัติก่อนพัฒนา | Yes |
| LT-20 | Future section, 2nd paragraph | `about.scopeText2` | The notebook is private. It asks search engines not to index it, and that request is not a security control. | สมุดบันทึกนี้ใช้งานเป็นการส่วนตัว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย | Yes |
| LT-21 | Heading of the credits | `about.credits` | Credits | เครดิต | Yes |
| LT-22 | Credits, text | `about.creditsText` | The drawings were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license. | ภาพวาดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC | Yes |
| LT-23 | Credits, new line for the data | `new` | Fragrance information: {attribution}, {licence}. Changes are noted with each record. | ข้อมูลน้ำหอม: {attribution}, {licence} โดยระบุการเปลี่ยนแปลงไว้ในแต่ละรายการ | No: needs a record |
| LT-24 | Page description in the browser and search tools | `site.description` | A private fragrance notebook. | สมุดบันทึกน้ำหอมส่วนตัว | Yes |
| LT-25 | Header, search button | `nav.search` | Search the catalogue | ค้นหาในแคตตาล็อก | Yes |
| LT-26 | Header, profile button | `nav.profile` | Profile is not available yet | โปรไฟล์ยังไม่เปิดใช้งาน | Yes |
| LT-27 | Profile window | `profile.text` | No profile settings are available yet. | ยังไม่มีการตั้งค่าโปรไฟล์ให้ใช้งาน | Yes |
| LT-28 | Line at the top of the pages | `notice` | Only reviewed information is shown. It says clearly when information is not known or cannot be shown. | แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และระบุอย่างชัดเจนเมื่อข้อมูลยังไม่ทราบหรือไม่สามารถแสดงได้ | Yes |
| LT-29 | Footer, link | `footer.scope` | Scope | ขอบเขตของเว็บไซต์ | Yes |
| LT-30 | Footer, link | `footer.credits` | Credits | เครดิต | Yes |
| LT-31 | Footer, text | `footer.text` | A private fragrance notebook, not a shop. If something is not known, it says so. | สมุดบันทึกน้ำหอมส่วนตัว ไม่ใช่ร้านค้า หากข้อมูลใดยังไม่ทราบ เราจะระบุไว้ตามจริง | Yes |
| LT-32 | Page that failed to load | `errors.renderText` | This page failed to load. Try again, or return to the catalogue. | หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อก | Yes |
| LT-33 | 404 page, text | `errors.unavailableText` | The page you asked for cannot be shown. The link may be incomplete. | ไม่สามารถแสดงหน้าที่คุณต้องการได้ ลิงก์อาจไม่ครบถ้วน | Yes |
| LT-34 | 404 page, button | `errors.unavailableAction` | Return to the catalogue | กลับไปยังแคตตาล็อก | Yes |
| LT-35 | Catalogue, title | `titles.explore` | Explore fragrances | สำรวจน้ำหอม | Yes |
| LT-36 | Perfume page, browser tab | `titles.detail` | {name} · Fragrance | {name} · น้ำหอม | No: record page |
| LT-37 | Catalogue, heading of the list, for screen readers only | `explore.listHeading` | Fragrances | น้ำหอม | No: needs records |
| LT-38 | Empty catalogue, link | `explore.noDataLink` | About this notebook | เกี่ยวกับสมุดบันทึกนี้ | Yes |
| LT-39 | Catalogue, text under the title | `catalogue.lead` | Search for a name or a brand. | ค้นหาจากชื่อน้ำหอมหรือแบรนด์ | Yes |
| LT-40 | Catalogue, nothing found | `catalogue.noResultsText` | The search covers names and brands only. | ระบบค้นหาเฉพาะชื่อและแบรนด์ | No: replaced by LT-41, LT-42 |
| LT-41 | Empty catalogue, heading | `catalogue.empty` | No fragrance is ready to be shown yet | ยังไม่มีน้ำหอมที่พร้อมแสดง | Yes |
| LT-42 | Empty catalogue, text | `catalogue.emptyText` | A fragrance appears here after its information has been reviewed and approved for display. | น้ำหอมจะแสดงที่นี่เมื่อข้อมูลผ่านการตรวจทานและได้รับอนุมัติให้แสดง | Yes |
| LT-43 | Perfume page, line at the three layers | `detail.layersNote` | Note names only. Amounts of ingredients are not given. | แสดงเฉพาะชื่อโน้ต ไม่ได้ระบุปริมาณของส่วนผสม | No: record page |
| LT-44 | Perfume page, link back | `detail.back` | Back to the catalogue | กลับไปยังแคตตาล็อก | No: record page |
