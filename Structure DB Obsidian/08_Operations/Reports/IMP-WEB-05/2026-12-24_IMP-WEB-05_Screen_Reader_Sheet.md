---
id: IMP-WEB-05-SCREEN-READER-SHEET
project: DoomParfum By TK
type: review_form
status: open
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Listening test with a screen reader: S-1 to S-8 (PUBLIC_SAFE)

For the person who listens. It takes place on the Owner's computer, because the pages open only there. **Write the words you really hear, also when something is wrong.** Leave a field empty if you did not do it; empty means NOT RUN. The author and an AI must not fill it in.

| About you and the program | |
|---|---|
| Your role (no name needed), date | |
| Do you use a screen reader every day? | |
| Do you understand Thai? | |
| Program and version, browser and version | |
| English voice, Thai voice | |

**Narrator:** start and stop Ctrl+Windows+Enter. Next heading H. List of headings Narrator+F6. Page title Narrator+T. Next voice Narrator+Alt+Plus. **What was just said, to copy the exact words: Narrator+Alt+X.** The Narrator key is Caps Lock or Insert. Use Edge.

| Line | Do this | Expected | Heard, English page | Heard, Thai page | OK? |
|---|---|---|---|---|---|
| **S-1** | Open [Home](http://localhost:3100/) and [Thai Home](http://localhost:3100/th) | Page title in the right language. The notice "Local preview — no real fragrance data" comes before the main heading | | | |
| **S-2** | List the headings of Home, Explore, Notes, About | One main heading, no skipped level. Explore has "No fragrance is ready to be shown yet" | | | |
| **S-3** | Home: read past the drawings | The large drawing is described once. Other drawings and ornaments are silent | | | |
| **S-4** | [Explore](http://localhost:3100/explore), [Thai](http://localhost:3100/th/explore): search for any word | The field says its name and help text. After the search you can find the heading of S-2 | | | |
| **S-5** | Open and close Search and Profile. Make the window narrow and do the same with Menu | The name of each window is read. You can reach Close. Afterwards you are back on the button | | | |
| **S-6** | Open a wrong address: [English](http://localhost:3100/nope), [Thai](http://localhost:3100/th/nope) | Title, notice, heading and the link to the catalogue are read | | | |
| **S-7** | Listen to: the brand name at the top; the two language links; on [Thai About](http://localhost:3100/th/about) the first paragraph and the last section | Foreign words are read in their own language, as far as a voice is installed | | | |
| **S-8** | The Owner starts the test copy first. Then the list on [port 3101](http://localhost:3101/explore), [Thai](http://localhost:3101/th/explore) | The perfume name comes **before** "Image not available" | | | |

**S-7:** in Thai text, "DoomParfum By TK" and the names of fonts and licences have no language mark of their own; the same is true for the short "TH" and "EN". Please say whether you can understand them.

**S-8, for the Owner:** `docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 doomparfum-web:imp-web-05-mock`, and at the end `docker stop doomparfum-web-05-mock`. This does not touch the demo on port 3000, which still has the old order.

**Words on the Thai pages, for comparison only; they are not results:**

| Line | Text on the page |
|---|---|
| S-1 | Title "หน้าแรก · DoomParfum By TK"; notice "ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง" |
| S-2 | Explore: "ยังไม่มีน้ำหอมที่พร้อมแสดง" |
| S-4 | "ค้นหาจากชื่อหรือแบรนด์"; help "ค้นหาเฉพาะชื่อน้ำหอมและแบรนด์" |
| S-5 | Windows "ค้นหา", "โปรไฟล์", "เมนู"; Close is "ปิด" |
| S-6 | "ไม่พบหน้านี้"; link "กลับไปยังแคตตาล็อก" |
| S-8 | "ไม่มีภาพให้แสดง" comes after the perfume name |

## What the Thai column needs

1. **A Thai voice.** Found on this computer on 2026-12-24: Narrator and three English voices, no Thai one; NVDA is not installed. Microsoft lists one Thai voice for Windows 11, **Pattara**, and no natural Thai voice for Narrator ([list and steps](https://support.microsoft.com/en-us/windows/appendix-a-supported-languages-and-voices-4486e345-7730-53da-fcfe-55cc64300f01)): Narrator's settings, "Add legacy voices", "Add voices", Thai, "Add".
2. **The Owner's permission,** because this changes Windows. Nothing has been installed.
3. **The right voice for each page.** Not confirmed: whether Narrator changes the voice by itself. So choose Pattara by hand for the Thai pages and write it down.
4. **A listener who understands Thai.**

NVDA with Chrome is the other possibility. It is a new program and needs the Owner's permission too. Its guide describes automatic change of language; a Thai voice is still needed.

**Without a Thai voice** only the English column can be done. Then the Thai part stays NOT RUN, and U7A-09 and U7A-11 stay open.
