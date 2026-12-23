---
id: IMP-WEB-03-OWNER-BATCH
project: DoomParfum By TK
type: owner_review_batch
status: pending-owner-review
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, thai-review, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: Owner review batch (one batch)

Everything here is **PENDING**. The Thai text is an agent draft and is marked `draft` in code (`web/src/i18n/catalogue-messages.ts`). Only your recorded answer changes that mark. Candidate: `fe046df4d8c8cefb518ca6aa8f8600796614dc1e`.

You can answer in one message, for example: "A: all approved except 14 (use ...). B: approved. C1 yes, C2 ...".

## A. New interface text (52 strings)

`{first}`, `{last}` and `{n}` are replaced by numbers.

| # | Key | English | Thai draft | Decision |
|---|---|---|---|---|
| 1 | `lead` | Synthetic records. Search for a name or a brand, or narrow the list. | รายการสมมติ ค้นหาจากชื่อหรือแบรนด์ หรือใช้ตัวกรองเพื่อจำกัดรายการ | PENDING |
| 2 | `searchLabel` | Search by name or brand | ค้นหาจากชื่อหรือแบรนด์ | PENDING |
| 3 | `searchHelp` | Only record names and brands are searched. | ค้นหาเฉพาะชื่อรายการและแบรนด์ | PENDING |
| 4 | `search` | Search | ค้นหา | PENDING |
| 5 | `apply` | Apply | ใช้ตัวกรอง | PENDING |
| 6 | `brand` | Brand | แบรนด์ | PENDING |
| 7 | `concentration` | Concentration | ความเข้มข้น | PENDING |
| 8 | `releaseYear` | Release year | ปีที่ออก | PENDING |
| 9 | `allBrands` | All brands | ทุกแบรนด์ | PENDING |
| 10 | `allConcentrations` | All concentrations | ทุกระดับความเข้มข้น | PENDING |
| 11 | `removeFilter` | (remove this filter) | (ล้างตัวกรองนี้) | PENDING |
| 12 | `showing` | Showing items {first}–{last} | แสดงรายการที่ {first}–{last} | PENDING |
| 13 | `showingOne` | Showing item {first} | แสดงรายการที่ {first} | PENDING |
| 14 | `more` | More results available | ยังมีผลลัพธ์เพิ่มเติม | PENDING |
| 15 | `page` | Page {n} | หน้า {n} | PENDING |
| 16 | `pages` | Pages of results | หน้าผลลัพธ์ | PENDING |
| 17 | `next` | Next page | หน้าถัดไป | PENDING |
| 18 | `first` | Back to first page | กลับไปหน้าแรกของผลลัพธ์ | PENDING |
| 19 | `notRecorded` | Not recorded | ไม่มีการบันทึก | PENDING |
| 20 | `notAvailable` | Not available | ไม่พร้อมแสดง | PENDING |
| 21 | `incomplete` | This list may be incomplete | รายการนี้อาจไม่ครบถ้วน | PENDING |
| 22 | `incompleteEmpty` | No notes recorded; this list may be incomplete | ยังไม่มีโน้ตที่บันทึกไว้ รายการนี้อาจไม่ครบถ้วน | PENDING |
| 23 | `noResults` | No records fit this search | ไม่พบรายการที่ตรงกับการค้นหา | PENDING |
| 24 | `noResultsText` | The search covers names and brands only. A note filter finds a record only when that note is in one of its lists. | ระบบค้นหาเฉพาะชื่อและแบรนด์ ส่วนตัวกรองโน้ตจะพบรายการก็ต่อเมื่อมีการบันทึกโน้ตนั้นไว้ | PENDING |
| 25 | `clear` | Clear search and filters | ล้างคำค้นหาและตัวกรอง | PENDING |
| 26 | `empty` | No records are available | ยังไม่มีรายการให้แสดง | PENDING |
| 27 | `emptyText` | This catalogue has nothing to show yet. | แคตตาล็อกนี้ยังไม่มีข้อมูล | PENDING |
| 28 | `expired` | This page is no longer available | หน้านี้ไม่พร้อมใช้งานแล้ว | PENDING |
| 29 | `expiredText` | Pages of results are kept for a short time only. Start again from the first page. | ระบบเก็บหน้าผลลัพธ์ไว้เพียงช่วงสั้น ๆ โปรดเริ่มใหม่จากหน้าแรก | PENDING |
| 30 | `expiredAction` | Go to the first page | ไปหน้าแรกของผลลัพธ์ | PENDING |
| 31 | `invalidFilterText` | The link asks for a filter or an order that this catalogue does not offer. | ลิงก์นี้ระบุตัวกรองหรือลำดับที่ไม่มีในแคตตาล็อกนี้ | PENDING |
| 32 | `refused` | This search was not accepted | ไม่สามารถรับคำค้นหานี้ได้ | PENDING |
| 33 | `refusedText` | A search can have up to 128 characters. Start again from the catalogue. | คำค้นหามีได้ไม่เกิน 128 อักขระ โปรดเริ่มใหม่จากแคตตาล็อก | PENDING |
| 34 | `refusedAction` | Return to the catalogue | กลับไปยังแคตตาล็อก | PENDING |
| 35 | `unavailable` | The catalogue is temporarily unavailable | แคตตาล็อกไม่พร้อมใช้งานชั่วคราว | PENDING |
| 36 | `unavailableText` | Nothing can be shown at the moment. Try again later. | ขณะนี้ยังไม่สามารถแสดงข้อมูลได้ โปรดลองอีกครั้งภายหลัง | PENDING |
| 37 | `imageUnavailable` | Image not available | ไม่มีภาพ | PENDING |
| 38 | `dialogText` | Sends one search to the catalogue. Only record names and brands are searched. | ส่งคำค้นหาไปยังแคตตาล็อก โดยค้นหาเฉพาะชื่อรายการและแบรนด์ | PENDING |
| 39 | `generalNote` | Listed for the whole record. They never fill a missing layer. | เป็นโน้ตของรายการทั้งหมด ไม่นำไปเติมในระดับที่ขาดข้อมูล | PENDING |
| 40 | `about` | About this record | เกี่ยวกับรายการนี้ | PENDING |
| 41 | `kind` | Kind | ประเภท | PENDING |
| 42 | `kindSynthetic` | Synthetic record | รายการสมมติ | PENDING |
| 43 | `source` | Source | แหล่งที่มา | PENDING |
| 44 | `sourceSynthetic` | Written for this demonstration. There is no real source. | เขียนขึ้นสำหรับการสาธิตนี้ ไม่มีแหล่งที่มาจริง | PENDING |
| 45 | `kindReviewed` | Reviewed observation | ข้อมูลที่ผ่านการตรวจทาน | PENDING |
| 46 | `licence` | Licence | สัญญาอนุญาต | PENDING |
| 47 | `attribution` | Attribution | การอ้างอิงที่มา | PENDING |
| 48 | `reviewedOn` | Reviewed on | วันที่ตรวจทาน | PENDING |
| 49 | `rightsCheckedOn` | Rights checked on | วันที่ตรวจสอบสิทธิ์ | PENDING |
| 50 | `extras` | Mock study notes | บันทึกประกอบฉบับจำลอง | PENDING |
| 51 | `extrasText` | Written for this mock only. A real catalogue would not show this part. | เขียนขึ้นสำหรับฉบับจำลองนี้เท่านั้น แคตตาล็อกจริงจะไม่แสดงส่วนนี้ | PENDING |
| 52 | `aboutDemo` | Searching, filtering and paging through a larger set of synthetic records. | การค้นหา กรอง และเปิดดูรายการสมมติชุดใหญ่ขึ้นทีละหน้า | PENDING |

## B. Invented names

Every record is marked "Mock" on the page. A check in the code refuses names of well-known houses. It is a short list, not a trademark search, so please look for any name that sounds like a real brand.

- **New brands (5).** Vellorne Mock House; Quarrow Mock Works; Isenmere Mock Atelier; Tolvane Mock Studio; สำนักจำลองหมึกฟ้า
- **New notes (14).** Aldrime, Brennick, Corvane, Dunmarel, Elspar, Fennoch, Galdrine, Jorvend, Kessaly, Nethric, Parrowmil, Relquin, Tessiven, Umbrick
- **New families (3).** Drift study, Ember study, Hollow study
- **New records (37).** Number 49 has no usable name. It is not listed and exists to test that state. Numbers 15 and 48 share a name on purpose. Number 47 is the longest name the contract allows.

| Record | Name | Brand | Concentration | Year |
|---|---|---|---|---|
| 13 | Night ledger study | Vellorne Mock House | Eau de Parfum | 2016 |
| 14 | Harbour chalk study | Quarrow Mock Works | Eau de Toilette | 2009 |
| 15 | Second thread study | Isenmere Mock Atelier | Eau de Parfum | 2021 |
| 16 | Unlit lantern study | Tolvane Mock Studio | Extrait | 2013 |
| 17 | Rain on canvas study | Vellorne Mock House | Eau de Toilette | 2018 |
| 18 | Folded map study | Quarrow Mock Works | Eau de Parfum | (unknown) |
| 19 | Quiet staircase study | Isenmere Mock Atelier | (unknown) | 2004 |
| 20 | Copper string study | Tolvane Mock Studio | Eau de Parfum | 2019 |
| 21 | Winter index study | Vellorne Mock House | Extrait | 2022 |
| 22 | Blue margin study | สำนักจำลองหมึกฟ้า | Eau de Toilette | 2015 |
| 23 | Open window study | Quarrow Mock Works | Cologne | 1998 |
| 24 | Salted paper study | Isenmere Mock Atelier | Eau de Toilette | 2011 |
| 25 | Long corridor study | Tolvane Mock Studio | Eau de Parfum | 2007 |
| 26 | Borrowed umbrella study | Vellorne Mock House | Eau de Toilette | 2020 |
| 27 | Half moon ruler study | Quarrow Mock Works | Eau de Parfum | 2017 |
| 28 | Attic light study | สำนักจำลองหมึกฟ้า | Eau de Parfum | 2012 |
| 29 | Cold spoon study | Isenmere Mock Atelier | Cologne | 2023 |
| 30 | Velvet rope study | Tolvane Mock Studio | Extrait | 2014 |
| 31 | Empty theatre study | (unknown) | (unknown) | (unknown) |
| 32 | Tin whistle study | Quarrow Mock Works | Eau de Toilette | 2006 |
| 33 | River stair study | Isenmere Mock Atelier | Eau de Toilette | 2010 |
| 34 | Loose button study | Tolvane Mock Studio | Cologne | 2001 |
| 35 | Pale envelope study | Vellorne Mock House | Eau de Parfum | 2024 |
| 36 | Morning tram study | สำนักจำลองหมึกฟ้า | Eau de Toilette | 2018 |
| 37 | Sunken courtyard study | Quarrow Mock Works | Eau de Parfum | 2013 |
| 38 | Last carriage study | Isenmere Mock Atelier | Extrait | 1995 |
| 39 | Kettle steam study | Tolvane Mock Studio | (unavailable) | (unavailable) |
| 40 | Plain gesso study | (unavailable) | Eau de Parfum | 2016 |
| 41 | Ash pencil study | Vellorne Mock House | Eau de Parfum | 2008 |
| 42 | Worn compass study | Quarrow Mock Works | Extrait | 2019 |
| 43 | Yellow thread study | Isenmere Mock Atelier | Eau de Toilette | 2022 |
| 44 | Zinc roof study | Tolvane Mock Studio | Cologne | 2003 |
| 45 | แบบศึกษาหมึกน้ำเงิน | สำนักจำลองหมึกฟ้า | Eau de Parfum | 2020 |
| 46 | แบบศึกษาหน้าต่างบานเก่า | สำนักจำลองหมึกฟ้า | Eau de Toilette | 2017 |
| 47 | The very long shelf label study, written out in full so that one record in this mock carries the longest name the read contract allows, and that wrapping, zoom and larger text are checked against a title that nobody would choose for anything they had made. | Quarrow Mock Works | Eau de Parfum | 2005 |
| 48 | Second thread study | Tolvane Mock Studio | Eau de Toilette | 2012 |
| 49 | (unavailable) | Vellorne Mock House | Eau de Parfum | 2011 |

Years and concentrations are invented too.

## C. Interface decisions

| # | Question | Built now | Alternative |
|---|---|---|---|
| C1 | A results page can be reopened for how long? | 60 seconds, the limit in the accepted read contract. After that the page says it is no longer available and offers the first page of the same search | A longer time in the mock only. It would then behave differently from the later live site |
| C2 | Every note list says "This list may be incomplete" | Yes. The accepted read contract has no complete note list, so the plan's mention of "usable" note lists cannot be shown | Show the sentence once per page instead of once per layer |
| C3 | Records show a large letter and "Image not available" | Yes, for all records, including the twelve V1.1 studies that had drawings. Home keeps its drawings | None within the plan: the read contract has only a placeholder |
| C4 | The filter bar has five controls in two rows | Yes. The V1.1 choice was one row of three. The first row of records still starts within the approved 560 px | Hide some filters behind a button on desktop too |
| C5 | Approved V1.1 wording that no longer matches V1.2 | Unchanged. Paper study A's description and the article "Empty is not unknown" say an empty layer means "no notes". The catalogue now says "No notes recorded; this list may be incomplete" | New wording for these texts in both languages |
| C6 | V1.1 strings that are no longer shown | Kept in the file, because a test pins the approved text | Remove them after your approval |
