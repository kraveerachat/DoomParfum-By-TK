---
id: IMP-WEB-03-OWNER-DECISIONS
project: DoomParfum By TK
type: owner_decision_record
status: recorded
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: Owner decisions of 2026-12-22

Answers to [[2026-12-22_IMP-WEB-03_Owner_Review_Batch]], published at `e0e5c515b4151b270285c1a09eabbe3917798e57`. That document stays unchanged. Applied in `9864eb69ae6e75017c502434f32dad4f2139b1a5`.

## A. Interface texts

The Owner approved 33 Thai strings as drafted and replaced these 19. The strings in code are identical to the Owner's message (19 of 19), and a test pins all 52.

| # | Key | English | Owner's Thai text |
|---|---|---|---|
| 1 | `lead` | Synthetic records. Search for a name or a brand, or narrow the list. | ข้อมูลน้ำหอมจำลอง ค้นหาจากชื่อหรือแบรนด์ หรือใช้ตัวกรองเพื่อจำกัดผลลัพธ์ |
| 3 | `searchHelp` | Only record names and brands are searched. | ค้นหาเฉพาะชื่อน้ำหอมและแบรนด์ |
| 8 | `releaseYear` | Release year | ปีที่เปิดตัว |
| 19 | `notRecorded` | Not recorded | ไม่ได้บันทึกข้อมูล |
| 20 | `notAvailable` | Not available | ไม่สามารถแสดงข้อมูลได้ |
| 22 | `incompleteEmpty` | No notes recorded; this list may be incomplete | ยังไม่มีการบันทึกโน้ต รายการนี้อาจไม่ครบถ้วน |
| 27 | `emptyText` | This catalogue has nothing to show yet. | แคตตาล็อกนี้ยังไม่มีรายการให้แสดง |
| 28 | `expired` | This page is no longer available | หน้าผลลัพธ์นี้หมดอายุแล้ว |
| 29 | `expiredText` | Pages of results are kept for a short time only. Start again from the first page. | ระบบเก็บหน้าผลลัพธ์ไว้ชั่วคราว กรุณาเริ่มใหม่จากหน้าแรกของผลลัพธ์ |
| 31 | `invalidFilterText` | The link asks for a filter or an order that this catalogue does not offer. | ลิงก์นี้ใช้ตัวกรองหรือลำดับการเรียงที่แคตตาล็อกไม่รองรับ |
| 32 | `refused` | This search was not accepted | ไม่สามารถดำเนินการค้นหานี้ได้ |
| 33 | `refusedText` | Check the search text and the options you chose. The search text can have up to 128 characters. Then search again from the catalogue. | ตรวจสอบคำค้นหาและตัวเลือก (คำค้นหาต้องไม่เกิน 128 อักขระ) แล้วลองค้นหาใหม่จากแคตตาล็อก |
| 37 | `imageUnavailable` | Image not available | ไม่มีภาพให้แสดง |
| 38 | `dialogText` | Sends one search to the catalogue. Only record names and brands are searched. | ส่งคำค้นหาไปยังแคตตาล็อก โดยค้นหาเฉพาะชื่อน้ำหอมและแบรนด์ |
| 39 | `generalNote` | Listed for the whole record. They never fill a missing layer. | เป็นโน้ตโดยรวมของน้ำหอม ไม่ได้ใช้แทนโน้ตในแต่ละชั้นที่ขาดข้อมูล |
| 40 | `about` | About this record | เกี่ยวกับน้ำหอมรายการนี้ |
| 44 | `sourceSynthetic` | Written for this demonstration. There is no real source. | สร้างขึ้นเพื่อการสาธิตเท่านั้น ไม่มีแหล่งข้อมูลจริง |
| 47 | `attribution` | Attribution | การให้เครดิตแหล่งที่มา |
| 52 | `aboutDemo` | Searching, filtering and paging through a larger set of synthetic records. | ทดลองค้นหา กรอง และเปลี่ยนหน้าจากชุดข้อมูลจำลองที่มีขนาดใหญ่ขึ้น |

English text 33 was "A search can have up to 128 characters. Start again from the catalogue." The Owner asked for wording that covers every refused search; the row above shows the new text.

## B. Invented names

Approved for the current use, clearly labelled as mock. This is not trademark clearance. The records must not be used as facts about real perfumes or as live records. The repeated name (15 and 48), the longest name (47) and the record without a name (49) stay.

## C. Interface decisions

| # | Owner decision | Result |
|---|---|---|
| C1 | Keep 60 seconds | No change |
| C2 | Keep the notice on each list | No change |
| C3 | Keep the placeholders | No change |
| C4 | Keep two filter rows on desktop | No change |
| C5 | Correct the older wording in both languages | Seven texts changed, below |
| C6 | Remove only V1.1 strings that are really unused | 32 strings removed in each language |

**C5, approved meaning:** "An empty recorded note list does not establish that the perfume contains no notes. It means no notes have been recorded for that list, which may be incomplete."

The Owner approved the meaning, not yet these exact Thai sentences. They are marked `draft` in code.

| # | Place | English | Thai (draft) |
|---|---|---|---|
| T1 | Home, base layer | What a record lists last. In this mock an empty base list means that no notes have been recorded there yet, not that there are none. | โน้ตที่บันทึกไว้เป็นลำดับสุดท้าย ในฉบับจำลองนี้ หากรายการเบสโน้ตว่าง หมายความว่ายังไม่มีการบันทึกโน้ต ไม่ได้หมายความว่าไม่มีเบสโน้ต |
| T2 | About, list item 4 | Telling a field that was not recorded from a list in which no notes have been recorded yet. | การแยกข้อมูลที่ไม่ได้บันทึก ออกจากรายการที่ยังไม่มีการบันทึกโน้ต |
| T3 | Paper study A, description | A fictional record kept deliberately incomplete. Nothing was recorded about its heart, and its base list holds no notes yet. Neither says that the layer has none. | บันทึกสมมติที่จงใจให้ข้อมูลไม่ครบ ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต ทั้งสองกรณีไม่ได้หมายความว่าไม่มีโน้ตในระดับนั้น |
| T4 | Article 2, title | An empty list does not mean no notes | รายการว่างไม่ได้หมายความว่าไม่มีโน้ต |
| T5 | Article 2, excerpt | Two layers can look equally bare, and neither says that there are no notes. | สองระดับอาจดูว่างเหมือนกัน แต่ไม่ได้บอกว่าไม่มีโน้ต |
| T6 | Article 2, paragraph 1 | Paper study A has no information about its heart, and its base list holds no notes. The first was not recorded at all. The second is a list in which no notes have been recorded, and it may be incomplete. | Paper study A ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต อย่างแรกคือไม่มีข้อมูลเลย ส่วนอย่างหลังคือรายการที่ยังไม่มีการบันทึกโน้ต ซึ่งอาจไม่ครบถ้วน |
| T7 | Article 2, paragraph 2 | Catalogues often show both as one blank space, and a reader then takes the blank to mean that there are no notes. This notebook words them differently, and neither wording says that a fragrance contains no notes. | แคตตาล็อกจำนวนมากมักแสดงทั้งสองกรณีเป็นช่องว่างเหมือนกัน ผู้อ่านจึงอาจเข้าใจว่าไม่มีโน้ต สมุดบันทึกนี้ใช้ข้อความที่ต่างกัน และไม่มีข้อความใดบอกว่าน้ำหอมนั้นไม่มีโน้ต |

The address `#journal-empty-is-not-unknown` is unchanged, so existing links keep working.

**C6, method:** the TypeScript reference finder showed no use in source, tests or scripts, and the type check passes without the strings. Strings read by a computed name (`nav`, `layers`) and strings used inside the module (`count`) stay.

## Earlier approval

The V1.1 approval of 2026-11-28 (192 texts) and its receipt are unchanged. Of those texts, 153 are identical, 7 changed (C5) and 32 were removed (C6).
