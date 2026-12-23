---
id: DPT-PLAN-015-LIVE-TEXTS
project: DoomParfum By TK
type: owner_review
status: wording-approved
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, ux-copy, localization]
source_of_truth: "../../README.md"
---

# Texts for the first live version: Owner review

For the Human Owner. 44 proposed texts in English and Thai for the version that will read the real catalogue: Home, Notes, About and the shared texts. **Approved on 2026-12-23 (TXT-1).** The approved wording stands in [[DPT-PLAN-015_Live_Text_Owner_Table]]. This page keeps the comparison and the reasons; the mark DRAFT in its cells is history. LT-09, LT-16, LT-19, LT-28 and LT-43 were improved before the approval and are shown here in the new form. The approved V1.2 mock keeps every word it has; no code was changed.

## 1. How it was answered

- Write **OK**, a new wording, or **no** in the last column. "All OK except LT-05" is enough.
- An approval covers the wording only. It starts no live version. That waits for U06 and the other conditions of U07.
- These drafts follow option A of decision **D-LIVE-1**: Home, Notes and About show honest text without data. If the Owner chooses another option, sections 2 to 4 change.

| Check | Result |
|---|---|
| Texts in the website today | 180 in each language |
| Of these, naming a mock, a study or invented content | 53: 30 replaced, 21 left out, 2 kept because they describe drawings |
| Proposed texts that still use such words | 0 |
| Proposed texts that name a real perfume, a number of records, an image, a recommendation or a match as available | 0 (LT-19 lists images and matching as **not** available) |

An earlier note said "48 of the 367 text strings". That count was wrong; this table replaces it.

"Depends on" names what must be true before the sentence may appear.

## 2. Home

| No. | Where | Now | Proposed for live | Reason | Depends on | Owner's answer |
|---|---|---|---|---|---|---|
| LT-01 | Text under the title<br>`home.lead` | A mock study of how a private perfume notebook could read: fictional fragrances, plainly layered.<br>ตัวอย่างสมุดบันทึกน้ำหอมส่วนตัวที่นำเสนอข้อมูลน้ำหอมสมมติผ่านโครงสร้างกลิ่นอย่างเรียบง่าย | A private notebook for reading about fragrance. It shows what has been reviewed and says when something is not known.<br>**DRAFT:** สมุดบันทึกน้ำหอมส่วนตัวที่แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และบอกตรงไปตรงมาเมื่อยังไม่ทราบข้อมูล | No longer fictional; promises no content | Review rule enforced (U04 to U06) | |
| LT-02 | Main button<br>`home.cta` | Explore mock catalogue<br>สำรวจแคตตาล็อกจำลอง | Open the catalogue<br>**DRAFT:** เปิดแคตตาล็อก | Works with an empty catalogue too | – | |
| LT-03 | Description of the large drawing, for screen readers<br>`home.heroAlt` | Abstract study: a folded paper sheet and a dark slab crossed by contour lines.<br>ภาพศึกษานามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน | Abstract drawing: a folded paper sheet and a dark slab crossed by contour lines.<br>**DRAFT:** ภาพวาดนามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน | "Study" could be read as a fragrance study | – | |
| LT-04 | Line under the large drawing<br>`visual.caption` | Synthetic visual study<br>ภาพประกอบจำลอง | Abstract drawing, not a product<br>**DRAFT:** ภาพวาดนามธรรม ไม่ใช่ภาพผลิตภัณฑ์ | The picture must not look like a product image | – | |
| LT-05 | Three layers: Top<br>`home.folioTop` | What a record lists first. In this mock it is only an order of reading, like the opening line of a page.<br>โน้ตที่บันทึกไว้เป็นลำดับแรก ในฉบับจำลองนี้หมายถึงลำดับการอ่านเท่านั้น เหมือนบรรทัดแรกของหน้ากระดาษ | What a source lists first. It names notes, not amounts.<br>**DRAFT:** โน้ตที่แหล่งข้อมูลระบุไว้เป็นลำดับแรก บอกชื่อโน้ต ไม่ได้บอกปริมาณ | Explains the layer without a mock | – | |
| LT-06 | Three layers: Heart<br>`home.folioHeart` | What a record keeps in the middle. Some studies in this mock list two labels here, and some never supplied any.<br>โน้ตที่บันทึกไว้ในระดับกลาง บางแบบศึกษาระบุไว้สองชื่อ ขณะที่บางแบบศึกษาไม่ได้ระบุข้อมูลในระดับนี้ | What a source lists in the middle. If nothing was recorded, the page says so.<br>**DRAFT:** โน้ตที่แหล่งข้อมูลระบุไว้ในระดับกลาง หากไม่มีการบันทึกข้อมูล หน้าน้ำหอมจะระบุไว้ตามจริง | The same | – | |
| LT-07 | Three layers: Base<br>`home.folioBase` | What a record lists last. In this mock an empty base list means that no notes have been recorded there yet, not that there are none.<br>โน้ตในระดับสุดท้ายของพีระมิดกลิ่น ในฉบับจำลองนี้ หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต | What a source lists last. An empty list means that no notes have been recorded there yet, not that there are none.<br>**DRAFT:** โน้ตในระดับสุดท้ายของพีระมิดกลิ่น หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต | Keeps the approved meaning and drops the mock | DATA-04 | |
| LT-08 | New section, heading<br>`home.howTitle` | (new) | How information gets here<br>**DRAFT:** ข้อมูลในสมุดบันทึกนี้มาจากไหน | New section in place of the featured records | – | |
| LT-09 | New section, text<br>`home.howText` | (new) | Each piece of information comes from a named source and is checked by a reviewer. It appears only when we may show it. The catalogue may still be empty.<br>**DRAFT:** ข้อมูลแต่ละส่วนมาจากแหล่งที่ระบุไว้ ผ่านการตรวจทานโดยผู้ตรวจทาน และแสดงเฉพาะเมื่อได้รับอนุญาต แคตตาล็อกอาจยังไม่มีรายการ | Honest while nothing is approved | U04 to U06; last sentence goes when records exist | |

## 3. Notes

| No. | Where | Now | Proposed for live | Reason | Depends on | Owner's answer |
|---|---|---|---|---|---|---|
| LT-10 | Text under the title<br>`notes.lead` | Nine invented labels. They name impressions for this mock and do not refer to any ingredient or material.<br>ชื่อโน้ตสมมติ 9 ชื่อ ใช้สื่อถึงความรู้สึกในฉบับจำลองนี้ ไม่ได้หมายถึงส่วนผสมหรือวัตถุดิบจริง | A list of notes is not available yet. Notes appear on a fragrance's page once they have been reviewed.<br>**DRAFT:** ยังไม่มีรายการโน้ตในส่วนนี้ โน้ตจะแสดงในหน้าน้ำหอมแต่ละรายการเมื่อผ่านการตรวจทานแล้ว | READ-1 has no list of notes | A later READ-1 change would add the list | |
| LT-11 | New section, heading<br>`notes.readTitle` | (new) | How to read notes here<br>**DRAFT:** วิธีอ่านโน้ตในสมุดบันทึกนี้ | New section in place of the index | – | |
| LT-12 | New section, 1st paragraph<br>`notes.readLayers` | (new) | A source may sort notes into top, heart and base, or give one general list. We keep them as the source gives them and do not fill gaps.<br>**DRAFT:** แหล่งข้อมูลอาจแบ่งโน้ตเป็นท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต หรือให้มาเป็นรายการเดียว เราแสดงตามที่แหล่งข้อมูลระบุ และไม่เติมส่วนที่ขาด | Explains general notes | – | |
| LT-13 | New section, 2nd paragraph<br>`notes.readMeaning` | (new) | A note is an impression that a source names. It is not a list of ingredients.<br>**DRAFT:** โน้ตกลิ่นที่ระบุในแหล่งข้อมูลบอกถึงกลิ่นที่รับรู้ได้ ไม่ใช่รายการส่วนผสม | Project rule: notes are not a formula | – | |
| LT-14 | New section, 3rd paragraph<br>`notes.readMissing` | (new) | "Not recorded" means that the source gives no information. "Not available" means that we cannot show it. A list may be incomplete.<br>**DRAFT:** “ไม่ได้บันทึกข้อมูล” หมายถึงแหล่งข้อมูลไม่ได้ให้ข้อมูลไว้ “ไม่สามารถแสดงข้อมูลได้” หมายถึงเราไม่สามารถแสดงข้อมูลนั้น รายการโน้ตอาจไม่ครบถ้วน | Explains the approved words | DATA-04 | |

## 4. About

| No. | Where | Now | Proposed for live | Reason | Depends on | Owner's answer |
|---|---|---|---|---|---|---|
| LT-15 | Text under the title<br>`about.lead` | DoomParfum By TK is planned as a private place to read about fragrance, follow notes and keep track of a collection. This is a mock of how that place could look and behave. Every record in it was invented.<br>DoomParfum By TK วางแนวทางไว้ให้เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม ติดตามโน้ตกลิ่น และบันทึกคอลเลกชัน ฉบับจำลองนี้แสดงตัวอย่างหน้าตาและการใช้งานของพื้นที่ดังกล่าว โดยใช้ข้อมูลสมมติทุกรายการ | DoomParfum By TK is a private place to read about fragrance. It is built in steps. Each step shows only what has been reviewed and approved.<br>**DRAFT:** DoomParfum By TK เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม พัฒนาทีละส่วน โดยแต่ละส่วนแสดงเฉพาะข้อมูลที่ผ่านการตรวจทานและได้รับอนุมัติแล้ว | No promise of a collection or of following notes | U04 to U06 | |
| LT-16 | Heading of the feature list<br>`about.demonstrates` | What this mock demonstrates<br>สิ่งที่ฉบับจำลองนี้แสดง | What this notebook offers<br>**DRAFT:** สิ่งที่มีในสมุดบันทึกนี้ | Heading of the list | – | |
| LT-17 | Feature list, 1st item<br>`catalogue.aboutDemo` | Searching, filtering and paging through a larger set of synthetic records.<br>ทดลองค้นหา กรอง และเปลี่ยนหน้าจากชุดข้อมูลจำลองที่มีขนาดใหญ่ขึ้น | Searching the catalogue by name or brand and paging through the results.<br>**DRAFT:** การค้นหาในแคตตาล็อกจากชื่อหรือแบรนด์ และเปิดดูผลลัพธ์ทีละหน้า | No filters in READ-1 | U07-1 | |
| LT-18 | Feature list, 2nd item<br>`about.demo2` | Reading top, heart and base layers as labels, with general notes and accords kept apart.<br>การอ่านรายชื่อโน้ตตามโครงสร้างท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต โดยแยกโน้ตทั่วไปและแอคคอร์ดออกจากกัน | Reading the notes of a fragrance by layer, once they have been reviewed.<br>**DRAFT:** การอ่านโน้ตของน้ำหอมตามระดับ เมื่อข้อมูลผ่านการตรวจทานแล้ว | No accords in READ-1 | Accepted notes | |
| LT-19 | Future section, 1st paragraph<br>`about.scopeText1` | Nothing here connects to a real catalogue, an account or a store. Scent matching, the private catalogue, permission to use outside sources, account security, the cart and the collection are separate pieces of work. Each has its own approval, and this mock approves none of them.<br>ฉบับจำลองนี้ไม่ได้เชื่อมต่อกับแคตตาล็อกจริง บัญชีผู้ใช้ หรือร้านค้า ระบบจับคู่กลิ่น แคตตาล็อกส่วนตัว สิทธิ์ในการใช้แหล่งข้อมูลภายนอก ความปลอดภัยของบัญชี ตะกร้า และคอลเลกชัน ล้วนเป็นงานแยกส่วนที่ต้องได้รับการอนุมัติแยกกัน ฉบับจำลองนี้ไม่ถือเป็นการอนุมัติงานใดในส่วนเหล่านั้น | These parts are not available yet: images, scent matching, the list of notes, places to buy, the personal cart list and the collection. Each needs approval before it is built.<br>**DRAFT:** ส่วนต่อไปนี้ยังไม่เปิดใช้งาน: ภาพประกอบ การจับคู่กลิ่น รายการโน้ต แหล่งซื้อ ตะกร้าส่วนตัว และคอลเลกชัน แต่ละส่วนต้องได้รับการอนุมัติก่อนพัฒนา | Names what is missing | Update when a part opens | |
| LT-20 | Future section, 2nd paragraph<br>`about.scopeText2` | The mock runs on one computer. It asks search engines not to index it, and that request is not a security control.<br>ฉบับจำลองนี้ทำงานบนคอมพิวเตอร์เครื่องเดียว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย | The notebook is private. It asks search engines not to index it, and that request is not a security control.<br>**DRAFT:** สมุดบันทึกนี้ใช้งานเป็นการส่วนตัว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย | "One computer" may stop being true | Sign-in works (U07-2) | |
| LT-21 | Heading of the credits<br>`about.credits` | Local credits<br>เครดิต | Credits<br>**DRAFT:** เครดิต | No local mock any more | – | |
| LT-22 | Credits, text<br>`about.creditsText` | The drawings, records and articles were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license. All of it is served from this computer.<br>ภาพวาด บันทึก และบทความทั้งหมดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC ทั้งหมดให้บริการจากคอมพิวเตอร์เครื่องนี้ | The drawings were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license.<br>**DRAFT:** ภาพวาดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC | Records and articles are no longer ours | – | |
| LT-23 | Credits, new line for the data<br>`about.dataCredit` | (new) | Fragrance information: {attribution}, {licence}. Changes are noted with each record.<br>**DRAFT:** ข้อมูลน้ำหอม: {attribution}, {licence} โดยระบุการเปลี่ยนแปลงไว้ในแต่ละรายการ | The licence asks for a credit | Rights decision. Shown only when a record is shown | |

## 5. Shared: header, footer, errors

| No. | Where | Now | Proposed for live | Reason | Depends on | Owner's answer |
|---|---|---|---|---|---|---|
| LT-24 | Page description in the browser and search tools<br>`site.description` | A mock-only fragrance notebook. Every record is fictional.<br>สมุดบันทึกน้ำหอมฉบับจำลอง ทุกรายการเป็นเรื่องสมมติ | A private fragrance notebook.<br>**DRAFT:** สมุดบันทึกน้ำหอมส่วนตัว | Page description | – | |
| LT-25 | Header, search button<br>`nav.search` | Search mock catalogue<br>ค้นหาในแคตตาล็อกจำลอง | Search the catalogue<br>**DRAFT:** ค้นหาในแคตตาล็อก | Button name | – | |
| LT-26 | Header, profile button<br>`nav.profile` | Profile unavailable in this mock<br>โปรไฟล์ยังไม่เปิดใช้ในฉบับจำลองนี้ | Profile is not available yet<br>**DRAFT:** โปรไฟล์ยังไม่เปิดใช้งาน | Button name | Changes with sign-in (U07-2) | |
| LT-27 | Profile window<br>`profile.text` | Profile is not available in this mock. No sign-in or account data is used.<br>ฉบับจำลองนี้ยังไม่เปิดใช้โปรไฟล์ ไม่มีการลงชื่อเข้าใช้และไม่มีการใช้ข้อมูลบัญชี | No profile settings are available yet.<br>**DRAFT:** ยังไม่มีการตั้งค่าโปรไฟล์ให้ใช้งาน | "No sign-in" would be false in a live build | Sign-in texts belong to U07-2 | |
| LT-28 | Line at the top of the pages<br>`notice` | Synthetic mock study. Nothing here describes a real fragrance.<br>นี่คือแบบศึกษาจำลอง ไม่มีข้อมูลใดในหน้านี้อ้างถึงน้ำหอมจริง | Only reviewed information is shown. It says clearly when information is not known or cannot be shown.<br>**DRAFT:** แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และระบุอย่างชัดเจนเมื่อข้อมูลยังไม่ทราบหรือไม่สามารถแสดงได้ | Replaces the mock notice | U04 to U06 | |
| LT-29 | Footer, link<br>`footer.scope` | Mock scope<br>ขอบเขตของฉบับจำลอง | Scope<br>**DRAFT:** ขอบเขตของเว็บไซต์ | Link name | – | |
| LT-30 | Footer, link<br>`footer.credits` | Local credits<br>เครดิต | Credits<br>**DRAFT:** เครดิต | Link name | – | |
| LT-31 | Footer, text<br>`footer.text` | A local mock. Every fragrance, house, note and article here is fictional.<br>ฉบับจำลองที่ทำงานบนเครื่องนี้ น้ำหอม แบรนด์ โน้ต และบทความทั้งหมดเป็นข้อมูลสมมติ | A private fragrance notebook, not a shop. If something is not known, it says so.<br>**DRAFT:** สมุดบันทึกน้ำหอมส่วนตัว ไม่ใช่ร้านค้า หากข้อมูลใดยังไม่ทราบ เราจะระบุไว้ตามจริง | Nothing is sold here | – | |
| LT-32 | Page that failed to load<br>`errors.renderText` | The local page failed to render. Try again, or return to the mock catalogue.<br>หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อกจำลอง | This page failed to load. Try again, or return to the catalogue.<br>**DRAFT:** หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อก | – | – | |
| LT-33 | 404 page, text<br>`errors.unavailableText` | Nothing in this mock uses that address. The link may be incomplete.<br>ไม่พบหน้าที่ตรงกับที่อยู่นี้ในฉบับจำลอง ลิงก์อาจไม่ครบถ้วน | The page you asked for cannot be shown. The link may be incomplete.<br>**DRAFT:** ไม่สามารถแสดงหน้าที่คุณต้องการได้ ลิงก์อาจไม่ครบถ้วน | The same text for every cause; it does not reveal whether a record exists | L1 | |
| LT-34 | 404 page, button<br>`errors.unavailableAction` | Return to the mock catalogue<br>กลับไปยังแคตตาล็อกจำลอง | Return to the catalogue<br>**DRAFT:** กลับไปยังแคตตาล็อก | – | – | |

## 6. Catalogue and fragrance page

| No. | Where | Now | Proposed for live | Reason | Depends on | Owner's answer |
|---|---|---|---|---|---|---|
| LT-35 | Catalogue, title<br>`titles.explore` | Explore mock fragrances<br>สำรวจน้ำหอมจำลอง | Explore fragrances<br>**DRAFT:** สำรวจน้ำหอม | – | – | |
| LT-36 | Perfume page, browser tab<br>`titles.detail` | {name} · Mock study<br>{name} · แบบศึกษาจำลอง | {name} · Fragrance<br>**DRAFT:** {name} · น้ำหอม | – | Accepted name | |
| LT-37 | Catalogue, heading of the list, for screen readers only<br>`explore.listHeading` | Mock studies<br>แบบศึกษาจำลอง | Fragrances<br>**DRAFT:** น้ำหอม | – | – | |
| LT-38 | Empty catalogue, link<br>`explore.noDataLink` | About this mock<br>เกี่ยวกับฉบับจำลองนี้ | About this notebook<br>**DRAFT:** เกี่ยวกับสมุดบันทึกนี้ | – | – | |
| LT-39 | Catalogue, text under the title<br>`catalogue.lead` | Synthetic records. Search for a name or a brand, or narrow the list.<br>ข้อมูลน้ำหอมจำลอง ค้นหาจากชื่อหรือแบรนด์ หรือใช้ตัวกรองเพื่อจำกัดผลลัพธ์ | Search for a name or a brand.<br>**DRAFT:** ค้นหาจากชื่อน้ำหอมหรือแบรนด์ | READ-1 offers no filters | – | |
| LT-40 | Catalogue, nothing found<br>`catalogue.noResultsText` | The search covers names and brands only. A note filter finds a record only when that note is in one of its lists.<br>ระบบค้นหาเฉพาะชื่อและแบรนด์ ส่วนตัวกรองโน้ตจะพบรายการก็ต่อเมื่อมีการบันทึกโน้ตนั้นไว้ | The search covers names and brands only.<br>**DRAFT:** ระบบค้นหาเฉพาะชื่อและแบรนด์ | The sentence about the note filter would be wrong | – | |
| LT-41 | Empty catalogue, heading<br>`catalogue.empty` | No records are available<br>ยังไม่มีรายการให้แสดง | No fragrance is ready to be shown yet<br>**DRAFT:** ยังไม่มีน้ำหอมที่พร้อมแสดง | First view before anything is approved | – | |
| LT-42 | Empty catalogue, text<br>`catalogue.emptyText` | This catalogue has nothing to show yet.<br>แคตตาล็อกนี้ยังไม่มีรายการให้แสดง | A fragrance appears here after its information has been reviewed and approved for display.<br>**DRAFT:** น้ำหอมจะแสดงที่นี่เมื่อข้อมูลผ่านการตรวจทานและได้รับอนุมัติให้แสดง | Says why it is empty. Never used when the service fails | – | |
| LT-43 | Perfume page, line at the three layers<br>`detail.layersNote` | Illustrative labels. No amounts are recorded.<br>ชื่อโน้ตใช้ประกอบการอธิบายเท่านั้น ไม่มีการบันทึกปริมาณ | Note names only. Amounts of ingredients are not given.<br>**DRAFT:** แสดงเฉพาะชื่อโน้ต ไม่ได้ระบุปริมาณของส่วนผสม | – | – | |
| LT-44 | Perfume page, link back<br>`detail.back` | Back to the mock catalogue<br>กลับไปยังแคตตาล็อกจำลอง | Back to the catalogue<br>**DRAFT:** กลับไปยังแคตตาล็อก | – | – | |

## 7. Left out of the first live version

| Part | Texts |
|---|---|
| The label "Mock" | `mock` |
| Counts such as "3 mock studies" | `count.studyOne`, `count.studyOther`, `count.noteOne`, `count.noteOther`, `count.studiesWord`, `count.studyWord` |
| "Visual unavailable in this mock"; the text "Image not available" exists already | `visual.unavailable` |
| Home: featured records, families, articles | `home.featured`, `home.viewAll`, `home.families`, `home.journal`, `home.journalIntro`, `home.journalAll` |
| Notes: the index with search and links | `notes.searchLabel`, `notes.searchHelp`, `notes.listHeading`, `notes.showAll`, `notes.none`, `notes.showAllNotes`, `notes.browse`, `notes.browseWith`, `notes.unsupplied`, `notes.listed`, `notes.jump` |
| About: following a note, articles | `about.demo3`, `about.journal`, `about.journalText` |
| Fragrance page: link from a note to a filter; synthetic source; study notes, families and accords | `detail.browseNote`, `catalogue.kindSynthetic`, `catalogue.sourceSynthetic`, `catalogue.extras`, `catalogue.extrasText`, `detail.family`, `detail.accords`, `familyUnknown` |

They stay in the mock.

## 8. Unchanged, checked one by one

| Text | English | Thai | Why it stays |
|---|---|---|---|
| `home.h1` | A personal atlas of scent. | แผนที่กลิ่นส่วน⁠ตัว | Approved title, still true |
| `about.h1` | A notebook that says what it does not know. | สมุดบันทึกที่บอกตรงไปตรงมาว่าข้อมูลใดยังไม่ทราบ | The same |
| `home.folioIntro` | Illustrative only. Each drawing carries the same number of lines, because a layer records labels and never amounts. | ภาพเหล่านี้ใช้ประกอบคำอธิบายเท่านั้น ทุกภาพมีจำนวนเส้นเท่ากัน เพราะแต่ละระดับระบุเพียงชื่อโน้ต ไม่ใช่ปริมาณ | "Illustrative" describes the drawings, which stays correct |
| `home.folioDrawing` | {layer}, illustrative drawing | ภาพประกอบ: {layer} | The same |
| `about.purposeText` | A fragrance record mixes several kinds of information: what a thing is called, which notes it declares, what people say about it, who sells it and whether you own it. Those belong in different places. This notebook is designed so that none of them can stand in for another. | บันทึกน้ำหอมหนึ่งรายการประกอบด้วยข้อมูลหลายประเภท ทั้งชื่อ โน้ตที่ระบุ ความคิดเห็นของผู้คน ผู้จำหน่าย และสถานะการเป็นเจ้าของ ข้อมูลเหล่านี้ควรจัดเก็บแยกจากกัน สมุดบันทึกนี้จึงออกแบบให้ข้อมูลแต่ละประเภทไม่ถูกนำมาใช้แทนกัน | Describes the idea, no content |
| `about.demo4` | Telling a field that was not recorded from a list in which no notes have been recorded yet. | การแยกกรณีที่ไม่ได้บันทึกข้อมูลออกจากกรณีที่มีรายการแต่ยังไม่มีโน้ตบันทึกไว้ | Still true |
| `about.scope` | What remains future | สิ่งที่ยังต้องพัฒนาในอนาคต | Heading fits |
| `errors.unavailableTitle` | This page is unavailable | ไม่พบหน้านี้ | Says no cause |
| `catalogue.notRecorded` | Not recorded | ไม่ได้บันทึกข้อมูล | Approved meaning |
| `catalogue.notAvailable` | Not available | ไม่สามารถแสดงข้อมูลได้ | Approved meaning |
| `catalogue.incomplete` | This list may be incomplete | รายการนี้อาจไม่ครบถ้วน | Approved meaning |
| `catalogue.incompleteEmpty` | No notes recorded; this list may be incomplete | ยังไม่มีการบันทึกโน้ต รายการนี้อาจไม่ครบถ้วน | Approved meaning |
| `catalogue.kindReviewed` | Reviewed observation | ข้อมูลที่ผ่านการตรวจทาน | Written for live records already |
| `catalogue.imageUnavailable` | Image not available | ไม่มีภาพให้แสดง | No image is permitted |

The remaining texts, such as "Next page" or "Search", do not depend on the kind of data. "Kept for a short time" and the search limits must be checked again when the live service exists.

## 9. Three points for the Owner

1. **"Reviewed" is a promise.** The drafts for the notice, Home and About say that only reviewed information is shown. They may go live only when the service enforces it.
2. **Thai word for "note" as an impression.** The Owner proposes "โน้ตกลิ่นที่ระบุในแหล่งข้อมูล" (2026-12-23). The choice between two full sentences is in [[DPT-PLAN-015_Live_Text_Owner_Table]], section 1.
3. **The Notes page will be short.** An index needs a later change of READ-1. The alternative is to hide the page from the menu until then; the drafts keep it, because the Owner decided earlier to keep Notes.

Sign-in texts are not included. They belong to U07-2.
