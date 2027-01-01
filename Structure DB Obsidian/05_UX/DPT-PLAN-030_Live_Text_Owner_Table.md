---
id: DPT-PLAN-030-LIVE-TEXTS
project: DoomParfum By TK
type: owner_review
status: proposed
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, texts, live-pages, public-safe]
source_of_truth: "../07_Delivery/Planning_PRs/DPT-PLAN-030_Live_Pages_Connection.md"
---

# New words for the live pages

For the Human Owner, question P030-5 of [[DPT-PLAN-030_Live_Pages_Connection]]. **Not approved.** An answer is needed before the building task U07-B1 is accepted, not for the merge of the plan. The Thai was written by an AI agent and not checked by a person.

**How to answer:** `OK`, or your own wording, in the last column. All approved words of [[DPT-PLAN-015_Live_Text_Owner_Table]] stay, except where the fourth table says so.

## 1. Sign-in and sign-out

| No. | Where | English | Thai | Answer |
|---|---|---|---|---|
| LX-01 | Sign-in page, title; link in the Profile window | Sign in | เข้าสู่ระบบ | |
| LX-02 | Sign-in page, text | The catalogue is private. Sign in to read it. | แคตตาล็อกนี้ใช้งานเป็นการส่วนตัว กรุณาเข้าสู่ระบบเพื่ออ่านข้อมูล | |
| LX-03 | Sign-in page, small text | You will go to the sign-in service and then come back here. | ระบบจะพาคุณไปยังบริการเข้าสู่ระบบ แล้วกลับมาที่นี่ | |
| LX-04 | Sign-in page, button | Continue | ดำเนินการต่อ | |
| LX-05 | After the return, title | You are signed in | เข้าสู่ระบบแล้ว | |
| LX-06 | After the return, text | The next page opens by itself. If it does not, use the link. | หน้าถัดไปจะเปิดขึ้นเอง หากไม่เปิด ให้ใช้ลิงก์ด้านล่าง | |
| LX-07 | After the return, link | Continue to the page | ไปยังหน้าถัดไป | |
| LX-08 | Failed return, title | Sign-in could not be completed | เข้าสู่ระบบไม่สำเร็จ | |
| LX-09 | Failed return, text | Try again from the sign-in page. | กรุณาลองอีกครั้งจากหน้าเข้าสู่ระบบ | |
| LX-10 | Failed return, link | Go to the sign-in page | ไปยังหน้าเข้าสู่ระบบ | |
| LX-11 | Profile window, button | Sign out | ออกจากระบบ | |
| LX-12 | Service not reachable at sign-out, title | Signed out on this device only | ออกจากระบบเฉพาะในอุปกรณ์นี้ | |
| LX-13 | The same, text | The service could not be reached, so the sign-out is not confirmed. The session ends by itself after 15 minutes without use, and after 8 hours at the latest. | ไม่สามารถติดต่อบริการได้ จึงยังยืนยันการออกจากระบบไม่ได้ เซสชันจะสิ้นสุดเองเมื่อไม่มีการใช้งาน 15 นาที และไม่เกิน 8 ชั่วโมง | |

LX-08 names no cause on purpose. LX-13 uses the times of SUS-1, LO-07.

## 2. Errors

| No. | Where | English | Thai | Answer |
|---|---|---|---|---|
| LX-14 | Status 400, 406, 413, 415, title | This request could not be processed | ไม่สามารถดำเนินการตามคำขอนี้ได้ | |
| LX-15 | The same, text | Return to the catalogue and try again from there. | กรุณากลับไปยังแคตตาล็อกแล้วลองอีกครั้ง | |
| LX-16 | Status 429, title | Too many requests | มีคำขอมากเกินไป | |
| LX-17 | The same, text | Wait one minute, then load this page again. | กรุณารอ 1 นาที แล้วโหลดหน้านี้อีกครั้ง | |

Status 503, an ended page of results, and the 404 use words that are already approved.

## 3. Credits

| No. | Where | English | Thai | Answer |
|---|---|---|---|---|
| LX-18 | Heading above the credits in the list | Sources | แหล่งที่มา | |
| LX-19 | Link to the source | Source page | หน้าเว็บของแหล่งข้อมูล | |
| LX-20 | Link to the licence | Licence text | รายละเอียดสัญญาอนุญาต | |
| LX-21 | Perfume page, under the dates | These dates are for the name of the fragrance only. | วันที่เหล่านี้เป็นของข้อมูลชื่อน้ำหอมเท่านั้น | |

**If a licence demands certain words, those words count,** not this table.

## 4. Approved words that do not fit the live pages

| No. | Today | Why | Proposed English | Proposed Thai | Answer |
|---|---|---|---|---|---|
| LX-22 | LT-23: "Fragrance information: {attribution}, {licence}. Changes are noted with each record." | The service has no field for changes, so the second sentence may promise too much | Fragrance information: {attribution}, {licence}. | ข้อมูลน้ำหอม: {attribution}, {licence} | |
| LX-23 | LT-26, Profile button: "Profile is not available yet" | The window now has sign-in and sign-out | Profile | โปรไฟล์ | |
| LX-24 | LT-27, Profile window: "No profile settings are available yet." | The same | Sign in to read the catalogue, or sign out on this device. | เข้าสู่ระบบเพื่ออ่านแคตตาล็อก หรือออกจากระบบในอุปกรณ์นี้ | |
| LX-25 | Refused search: "Check the search text and the options you chose. …" (P16-DN01) | The live list has no options | Check the search text. It can have up to 128 characters. Then search again from the catalogue. | ตรวจสอบคำค้นหา (ต้องไม่เกิน 128 อักขระ) แล้วลองค้นหาใหม่จากแคตตาล็อก | |
