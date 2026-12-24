---
id: IMP-WEB-03-LOCALIZATION-APPROVAL
project: DoomParfum By TK
type: owner_decision_record
status: recorded
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, catalogue, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: Owner approval of the final Thai wording

Given on 2026-12-22, after [[2026-12-22_IMP-WEB-03_Owner_Decisions]]. It replaces that record's "draft" state for T1 to T7 and its text 39. Applied in `1f54af83276ca871594c402473c6a69fa2ff3080`.

| # | Place | Owner's answer | English | Thai |
|---|---|---|---|---|
| T1 | Home, base layer | New text | What a record lists last. In this mock an empty base list means that no notes have been recorded there yet, not that there are none. | โน้ตในระดับสุดท้ายของพีระมิดกลิ่น ในฉบับจำลองนี้ หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต
| T2 | About, list item 4 | New text | Telling a field that was not recorded from a list in which no notes have been recorded yet. | การแยกกรณีที่ไม่ได้บันทึกข้อมูลออกจากกรณีที่มีรายการแต่ยังไม่มีโน้ตบันทึกไว้
| T3 | Paper study A, description | Approved as presented | A fictional record kept deliberately incomplete. Nothing was recorded about its heart, and its base list holds no notes yet. Neither says that the layer has none. | บันทึกสมมติที่จงใจให้ข้อมูลไม่ครบ ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต ทั้งสองกรณีไม่ได้หมายความว่าไม่มีโน้ตในระดับนั้น
| T4 | Article 2, title | Approved as presented | An empty list does not mean no notes | รายการว่างไม่ได้หมายความว่าไม่มีโน้ต
| T5 | Article 2, excerpt | Approved as presented | Two layers can look equally bare, and neither says that there are no notes. | สองระดับอาจดูว่างเหมือนกัน แต่ไม่ได้บอกว่าไม่มีโน้ต
| T6 | Article 2, paragraph 1 | Approved as presented | Paper study A has no information about its heart, and its base list holds no notes. The first was not recorded at all. The second is a list in which no notes have been recorded, and it may be incomplete. | Paper study A ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต อย่างแรกคือไม่มีข้อมูลเลย ส่วนอย่างหลังคือรายการที่ยังไม่มีการบันทึกโน้ต ซึ่งอาจไม่ครบถ้วน
| T7 | Article 2, paragraph 2 | New text | If a catalogue shows both as the same blank space, a reader may wrongly take it to mean that there are no notes. This notebook therefore words them clearly apart, and does not conclude from incomplete information that a fragrance has no notes. | หากแคตตาล็อกแสดงทั้งสองกรณีเป็นช่องว่างเหมือนกัน ผู้อ่านอาจเข้าใจผิดว่าไม่มีโน้ต สมุดบันทึกนี้จึงแยกข้อความให้ชัดเจน โดยไม่สรุปว่าน้ำหอมไม่มีโน้ตจากข้อมูลที่ยังไม่ครบถ้วน
| 39 | Record page, general notes | New text ("ระดับ" for "ชั้น") | Listed for the whole record. They never fill a missing layer. | เป็นโน้ตโดยรวมของน้ำหอม ไม่ได้ใช้แทนโน้ตในแต่ละระดับที่ขาดข้อมูล

- **Term for "layer":** "ระดับ", as in the approved V1.1 texts. "ชั้น" remains only where it means a physical layer, a shelf or a contour line.
- **English:** only T7 changed. The old sentence said that catalogues often do this; the approved Thai says "if". T1, T2 and 39 already matched.
- **Meaning kept:** information that was not recorded, and a recorded list that is empty and may be incomplete, stay two different cases.

With this, the Owner has reviewed all Thai text in V1.2: 52 V1.2 texts, 7 C5 texts and 153 unchanged V1.1 texts. No text is a draft. Tests pin the exact wording.

This approves wording. It is not an acceptance of the implementation.
