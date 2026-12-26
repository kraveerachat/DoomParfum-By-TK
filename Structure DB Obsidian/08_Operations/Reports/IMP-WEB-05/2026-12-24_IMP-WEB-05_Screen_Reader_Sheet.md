---
id: IMP-WEB-05-SCREEN-READER-SHEET
project: DoomParfum By TK
type: review_form
status: open
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Listening test S-1 to S-8: the one packet (PUBLIC_SAFE)

For the person who listens, on the Owner's computer. **State: NOT RUN, English and Thai.** This is the only form to fill in. It takes the place of the older version and of the local file `LISTENING_CHECKLIST_S1_S8.md`; answers already written there count too.

**How it works:** do run 1 in English and run 2 in Thai, and write your answers in section 4. **Write the words you really hear, also when something is wrong.** A wrong or unclear result is a useful result. An empty line means NOT RUN. Only the listener fills this in, never the author or an AI.

**One step at a time instead:** a page on the Owner's computer, `.local/handoffs/2026-12-26-imp-web-05-listening/WALKTHROUGH.html`, shows the same lines singly, keeps what was written and gives one block of answers at the end. It is not in the repository. Answers from it count like answers in section 4.

## 1. Before you start

Use Edge. The pages are already running; nothing has to be installed or started.

| To do this | Press |
|---|---|
| Narrator on or off | Windows + Ctrl + Enter |
| Choose the voice | Windows + Ctrl + N. English pages: an English voice. Thai pages: Microsoft Pattara |
| Hear the page title | F5 |
| Next part, previous part | Down arrow, Up arrow |
| Next heading | H |
| Next button, link or field; open it | Tab; Enter |
| Stop speaking | Ctrl |

If the arrow keys stay silent: hold Caps Lock and press Space once.

## 2. Run 1: English

| Line | Do this | You should hear |
|---|---|---|
| **S-1** | Open [Home](http://localhost:3100/). F5, then Down arrow to the large heading | Title "Home · DoomParfum By TK". Then "Local preview — no real fragrance data" **before** "A personal atlas of scent" |
| **S-2** | Press H through [Home](http://localhost:3100/), [Explore](http://localhost:3100/explore), [Notes](http://localhost:3100/notes), [About](http://localhost:3100/about) | On each page exactly one "heading level 1", and no level is skipped. On Explore also "No fragrance is ready to be shown yet" |
| **S-3** | [Home](http://localhost:3100/): Down arrow past the drawings | One description, once: "Abstract drawing: a folded paper sheet and a dark slab crossed by contour lines." The other drawings are silent |
| **S-4** | [Explore](http://localhost:3100/explore): Tab to the search field in the page. Type any word, Enter. Then H | "Search by name or brand" and "Only record names and brands are searched." After the search, H finds "No fragrance is ready to be shown yet" |
| **S-5** | Tab to "Search the catalogue", Enter; go to Close, Enter. The same with "Profile is not available yet". Make the window narrow, then the same with "Menu" | The windows are called "Search", "Profile" and **"Navigation"** (this is right for Menu). You can reach Close. Afterwards you are back on the button |
| **S-6** | Open [a wrong address](http://localhost:3100/nope) | "Unavailable · DoomParfum By TK", the "Local preview" line, "This page is unavailable", "The page you asked for cannot be shown. The link may be incomplete.", and the link "Return to the catalogue" |
| **S-7** | Listen to the name at the top and to the two language links | The name is understandable. "ภาษาไทย" is read in Thai, as far as the voice can |
| **S-8** | Open [the test copy with cards](http://localhost:3101/explore) and go through three cards | The perfume name comes **before** "Image not available", for example "Ash pencil study" |

## 3. รอบที่ 2: หน้าภาษาไทย

เลือกเสียง Microsoft Pattara ก่อนเริ่ม แล้วจดคำที่ได้ยินจริงลงในส่วนที่ 4

| บรรทัด | สิ่งที่ต้องทำ | สิ่งที่ควรได้ยิน |
|---|---|---|
| **S-1** | เปิด [หน้าแรก](http://localhost:3100/th) กด F5 แล้วกดลูกศรลงจนถึงหัวข้อใหญ่ | ชื่อหน้า "หน้าแรก · DoomParfum By TK" จากนั้น "ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง" **ก่อน** "แผนที่กลิ่นส่วนตัว" คำว่า "ส่วนตัว" ฟังเป็นคำเดียวหรือไม่ |
| **S-2** | กด H ไล่หัวข้อใน [หน้าแรก](http://localhost:3100/th) [สำรวจ](http://localhost:3100/th/explore) [โน้ตกลิ่น](http://localhost:3100/th/notes) [เกี่ยวกับเรา](http://localhost:3100/th/about) | แต่ละหน้ามีหัวข้อระดับ 1 เพียงหัวข้อเดียว และไม่ข้ามระดับ หน้าสำรวจมี "ยังไม่มีน้ำหอมที่พร้อมแสดง" |
| **S-3** | [หน้าแรก](http://localhost:3100/th): กดลูกศรลงผ่านภาพวาด | คำอธิบายภาพเพียงครั้งเดียว: "ภาพวาดนามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน" ภาพอื่นไม่มีเสียงอ่าน |
| **S-4** | [สำรวจ](http://localhost:3100/th/explore): กด Tab ไปที่ช่องค้นหาในหน้า พิมพ์คำใดก็ได้ กด Enter แล้วกด H | "ค้นหาจากชื่อหรือแบรนด์" และ "ค้นหาเฉพาะชื่อน้ำหอมและแบรนด์" หลังค้นหา กด H แล้วพบ "ยังไม่มีน้ำหอมที่พร้อมแสดง" |
| **S-5** | กด Tab ไปที่ "ค้นหาในแคตตาล็อก" กด Enter แล้วไปที่ปุ่มปิด กด Enter ทำแบบเดียวกันกับ "โปรไฟล์ยังไม่เปิดใช้งาน" จากนั้นย่อหน้าต่างให้แคบแล้วทำกับ "เมนู" | หน้าต่างชื่อ "ค้นหา" "โปรไฟล์" และ "เมนู" ไปถึงปุ่ม "ปิด" ได้ เมื่อปิดแล้วกลับมาอยู่ที่ปุ่มเดิม |
| **S-6** | เปิด [ที่อยู่ที่ไม่มีจริง](http://localhost:3100/th/nope) | "ไม่พบหน้านี้ · DoomParfum By TK" ข้อความตัวอย่างเว็บไซต์ "ไม่พบหน้านี้" "ไม่สามารถแสดงหน้าที่คุณต้องการได้ ลิงก์อาจไม่ครบถ้วน" และลิงก์ "กลับไปยังแคตตาล็อก" |
| **S-7** | ฟังชื่อเว็บไซต์ด้านบน และ "TH" กับ "EN" จากนั้นฟังย่อหน้าแรกและส่วนสุดท้ายของ [เกี่ยวกับเรา](http://localhost:3100/th/about) | คำภาษาอังกฤษอ่านเป็นภาษาอังกฤษเท่าที่เสียงทำได้ ฟังแล้วเข้าใจหรือไม่ |
| **S-8** | เปิด [ชุดทดสอบที่มีรายการน้ำหอม](http://localhost:3101/th/explore) แล้วฟังสามรายการ | ชื่อน้ำหอมมาก่อน "ไม่มีภาพให้แสดง" |

## 4. Answers / คำตอบ

Write after "heard" what you really heard, and at the end **ok** or **problem**. Short is fine. จดคำที่ได้ยินจริงหลัง "heard" แล้วลงท้ายด้วย **ok** หรือ **problem** สั้น ๆ ได้

```text
Date:
Role of the listener (no name needed):
Uses a screen reader every day (yes/no):
Understands Thai (yes/no):
Voice for English:
Voice for Thai:

ENGLISH
S-1  heard:                                                    ->
S-2  heard:                                                    ->
S-3  heard:                                                    ->
S-4  heard:                                                    ->
S-5  heard:                                                    ->
S-6  heard:                                                    ->
S-7  heard:                                                    ->
S-8  heard:                                                    ->

THAI / ภาษาไทย
S-1  heard:                                                    ->
S-2  heard:                                                    ->
S-3  heard:                                                    ->
S-4  heard:                                                    ->
S-5  heard:                                                    ->
S-6  heard:                                                    ->
S-7  heard:                                                    ->
S-8  heard:                                                    ->
```

Program versions on this computer, read on 2026-12-25: Narrator 10.0.26100.10075, Edge 159.0.4402.78. If another program was used, please write it in the first lines.

## 5. What the answers decide

| Lines | Criterion | Met when |
|---|---|---|
| S-1 to S-7, both languages | U7A-11 | Every line has words and "ok", or a problem was corrected and listened to again |
| S-8, both languages | U7A-09 condition 5, WEB-01 | The perfume name comes first in both languages |
| S-7 | F-02, a finding of the source review | The reviewer decides with these words |

- **One language only is a valid partial result.** The other one stays NOT RUN, and both criteria stay open.
- **A problem is recorded as it is.** A correction inside the approved task follows, and only the affected lines are heard again. A change of design or approved text is not made here.
- After that the reviewer has a short second look: [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]], part C.

## 6. Notes for the records

- **S-7, known before the test:** on Thai pages "DoomParfum By TK", the names of fonts and licences, and the short "TH" and "EN" have no language mark of their own.
- **S-1, Thai Home:** "ส่วนตัว" holds an invisible character that keeps the word on one line. Listen whether the voice breaks it.
- **S-8:** port 3101 is a test copy of the mock with the new order of a card. The accepted demo on port 3000 still has the old order and is not used here. If port 3101 does not answer: `docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 doomparfum-web:imp-web-05-mock`. After the test it can be stopped with `docker stop doomparfum-web-05-mock`.
- **S-5, "Menu":** the button appears only when the page is narrower than 1024 px. Half of the Owner's screen is just at that limit, so also press Ctrl and + three times; Ctrl and 0 goes back.
- **Checked on 2026-12-26 by a script:** the addresses answer, and the words of sections 2 and 3 are on the pages, except the names of the three windows, which appear only when they are opened. **This is not a listening result.**
- **Corrected in this version:** S-6 now names the sentence "The page you asked for cannot be shown. The link may be incomplete." The plan asks for it (section 10.2); the earlier version left it out.
