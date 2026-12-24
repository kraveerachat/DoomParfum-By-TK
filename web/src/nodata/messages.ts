/**
 * The text list of the no-data preview (DPT-PLAN-016 section 8). In that build it takes the place of
 * i18n/messages.ts, so no mock text reaches the server or the browser. "LT" and "PN" name the approved
 * text; every other string is the V1.2 text, word for word. tests/nodata.test.ts compares each one with
 * the approved list. A changed string needs the Owner's approval.
 */
import { format } from "../i18n/format.ts";
import type { Locale } from "../i18n/locale.ts";

export { format };

export const en = {
  site: {
    name: "DoomParfum By TK",
    description: "A private fragrance notebook.", // LT-24
    homeLink: "DoomParfum By TK home",
  },
  titles: {
    home: "Home",
    explore: "Explore fragrances", // LT-35
    notes: "Notes",
    about: "About",
    unavailable: "Unavailable",
  },
  skip: "Skip to content",
  nav: {
    primary: "Primary",
    home: "Home",
    explore: "Explore",
    notes: "Notes",
    about: "About",
    menu: "Menu",
    menuTitle: "Navigation",
    menuList: "Menu",
    search: "Search the catalogue", // LT-25
    profile: "Profile is not available yet", // LT-26
    close: "Close",
  },
  language: {
    group: "Language",
    enShort: "EN",
    enName: "English",
    thShort: "TH",
    thName: "ภาษาไทย",
  },
  preview: "Local preview — no real fragrance data", // PN-1
  notice: "Only reviewed information is shown. It says clearly when information is not known or cannot be shown.", // LT-28
  layers: {
    top: "Top",
    heart: "Heart",
    base: "Base",
  },
  visual: {
    caption: "Abstract drawing, not a product", // LT-04
  },
  footer: {
    about: "About",
    scope: "Scope", // LT-29
    credits: "Credits", // LT-30
    text: "A private fragrance notebook, not a shop. If something is not known, it says so.", // LT-31
  },
  home: {
    h1: "A personal atlas of scent.",
    lead: "A private notebook for reading about fragrance. It shows what has been reviewed and says when something is not known.", // LT-01
    cta: "Open the catalogue", // LT-02
    heroAlt: "Abstract drawing: a folded paper sheet and a dark slab crossed by contour lines.", // LT-03
    folio: "Read it in three layers",
    folioIntro: "Illustrative only. Each drawing carries the same number of lines, because a layer records labels and never amounts.",
    folioTop: "What a source lists first. It names notes, not amounts.", // LT-05
    folioHeart: "What a source lists in the middle. If nothing was recorded, the page says so.", // LT-06
    folioBase: "What a source lists last. An empty list means that no notes have been recorded there yet, not that there are none.", // LT-07
    folioDrawing: "{layer}, illustrative drawing",
    sources: "How information gets here", // LT-08
    sourcesText: "Each piece of information comes from a named source and is checked by a reviewer. It appears only when we may show it. The catalogue may still be empty.", // LT-09
  },
  explore: {
    filterToggle: "Filter and sort",
    noDataLink: "About this notebook", // LT-38
  },
  notes: {
    lead: "A list of notes is not available yet. Notes appear on a fragrance's page once they have been reviewed.", // LT-10
    reading: "How to read notes here", // LT-11
    readingLayers: "A source may sort notes into top, heart and base, or give one general list. We keep them as the source gives them and do not fill gaps.", // LT-12
    readingImpression: "A note is an impression that a source names. It is not a list of ingredients.", // LT-13
    readingMissing: "\"Not recorded\" means that the source gives no information. \"Not available\" means that we cannot show it. A list may be incomplete.", // LT-14
  },
  search: {
    title: "Search",
  },
  profile: {
    title: "Profile",
    text: "No profile settings are available yet.", // LT-27
  },
  route: {
    missing: "The entry you opened is no longer in this list.",
    pending: "Opening the next page",
  },
  errors: {
    renderTitle: "This page could not be shown",
    renderText: "This page failed to load. Try again, or return to the catalogue.", // LT-32
    retry: "Retry",
    returnExplore: "Return to Explore",
    unavailableTitle: "This page is unavailable",
    unavailableText: "The page you asked for cannot be shown. The link may be incomplete.", // LT-33
    unavailableAction: "Return to the catalogue", // LT-34
  },
  about: {
    h1: "A notebook that says what it does not know.",
    lead: "DoomParfum By TK is a private place to read about fragrance. It is built in steps. Each step shows only what has been reviewed and approved.", // LT-15
    contents: "On this page",
    purpose: "Purpose",
    purposeText: "A fragrance record mixes several kinds of information: what a thing is called, which notes it declares, what people say about it, who sells it and whether you own it. Those belong in different places. This notebook is designed so that none of them can stand in for another.",
    demonstrates: "What this notebook offers", // LT-16
    demo2: "Reading the notes of a fragrance by layer, once they have been reviewed.", // LT-18
    scope: "What remains future",
    scopeText1: "These parts are not available yet: images, scent matching, the list of notes, places to buy, the personal cart list and the collection. Each needs approval before it is built.", // LT-19
    scopeText2: "The notebook is private. It asks search engines not to index it, and that request is not a security control.", // LT-20
    credits: "Credits", // LT-21
    creditsText: "The drawings were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license.", // LT-22
  },
  catalogue: {
    lead: "Search for a name or a brand.", // LT-39
    searchLabel: "Search by name or brand",
    searchHelp: "Only record names and brands are searched.",
    search: "Search",
    apply: "Apply",
    empty: "No fragrance is ready to be shown yet", // LT-41
    emptyText: "A fragrance appears here after its information has been reviewed and approved for display.", // LT-42
    refused: "This search was not accepted",
    refusedText: "Check the search text and the options you chose. The search text can have up to 128 characters. Then search again from the catalogue.",
    refusedAction: "Return to the catalogue",
    unavailable: "The catalogue is temporarily unavailable",
    unavailableText: "Nothing can be shown at the moment. Try again later.",
    dialogText: "Sends one search to the catalogue. Only record names and brands are searched.",
  },
};

export type Messages = typeof en;

type Shape<T> = { readonly [K in keyof T]: T[K] extends string ? string : Shape<T[K]> };

export const th: Shape<Messages> = {
  site: {
    name: "DoomParfum By TK",
    description: "สมุดบันทึกน้ำหอมส่วนตัว", // LT-24
    homeLink: "หน้าแรก DoomParfum By TK",
  },
  titles: {
    home: "หน้าแรก",
    explore: "สำรวจน้ำหอม", // LT-35
    notes: "โน้ตกลิ่น",
    about: "เกี่ยวกับเรา",
    unavailable: "ไม่พบหน้านี้",
  },
  skip: "ข้ามไปยังเนื้อหาหลัก",
  nav: {
    primary: "เมนูหลัก",
    home: "หน้าแรก",
    explore: "สำรวจ",
    notes: "โน้ตกลิ่น",
    about: "เกี่ยวกับเรา",
    menu: "เมนู",
    menuTitle: "เมนู",
    menuList: "เมนูนำทาง",
    search: "ค้นหาในแคตตาล็อก", // LT-25
    profile: "โปรไฟล์ยังไม่เปิดใช้งาน", // LT-26
    close: "ปิด",
  },
  language: {
    group: "ภาษา",
    enShort: "EN",
    enName: "English",
    thShort: "TH",
    thName: "ภาษาไทย",
  },
  preview: "ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง", // PN-1
  notice: "แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และระบุอย่างชัดเจนเมื่อข้อมูลยังไม่ทราบหรือไม่สามารถแสดงได้", // LT-28
  layers: {
    top: "ท็อปโน้ต",
    heart: "ฮาร์ตโน้ต",
    base: "เบสโน้ต",
  },
  visual: {
    caption: "ภาพวาดนามธรรม ไม่ใช่ภาพผลิตภัณฑ์", // LT-04
  },
  footer: {
    about: "เกี่ยวกับเรา",
    scope: "ขอบเขตของเว็บไซต์", // LT-29
    credits: "เครดิต", // LT-30
    text: "สมุดบันทึกน้ำหอมส่วนตัว ไม่ใช่ร้านค้า หากข้อมูลใดยังไม่ทราบ เราจะระบุไว้ตามจริง", // LT-31
  },
  home: {
    h1: "แผนที่กลิ่นส่วน\u2060ตัว",
    lead: "สมุดบันทึกน้ำหอมส่วนตัวที่แสดงเฉพาะข้อมูลที่ผ่านการตรวจทาน และบอกตรงไปตรงมาเมื่อยังไม่ทราบข้อมูล", // LT-01
    cta: "เปิดแคตตาล็อก", // LT-02
    heroAlt: "ภาพวาดนามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน", // LT-03
    folio: "อ่านโครงสร้างกลิ่น 3 ระดับ",
    folioIntro: "ภาพเหล่านี้ใช้ประกอบคำอธิบายเท่านั้น ทุกภาพมีจำนวนเส้นเท่ากัน เพราะแต่ละระดับระบุเพียงชื่อโน้ต ไม่ใช่ปริมาณ",
    folioTop: "โน้ตที่แหล่งข้อมูลระบุไว้เป็นลำดับแรก บอกชื่อโน้ต ไม่ได้บอกปริมาณ", // LT-05
    folioHeart: "โน้ตที่แหล่งข้อมูลระบุไว้ในระดับกลาง หากไม่มีการบันทึกข้อมูล หน้าน้ำหอมจะระบุไว้ตามจริง", // LT-06
    folioBase: "โน้ตในระดับสุดท้ายของพีระมิดกลิ่น หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต", // LT-07
    folioDrawing: "ภาพประกอบ: {layer}",
    sources: "ข้อมูลในสมุดบันทึกนี้มาจากไหน", // LT-08
    sourcesText: "ข้อมูลแต่ละส่วนมาจากแหล่งที่ระบุไว้ ผ่านการตรวจทานโดยผู้ตรวจทาน และแสดงเฉพาะเมื่อได้รับอนุญาต แคตตาล็อกอาจยังไม่มีรายการ", // LT-09
  },
  explore: {
    filterToggle: "ตัวกรองและการเรียงลำดับ",
    noDataLink: "เกี่ยวกับสมุดบันทึกนี้", // LT-38
  },
  notes: {
    lead: "ยังไม่มีรายการโน้ตในส่วนนี้ โน้ตจะแสดงในหน้าน้ำหอมแต่ละรายการเมื่อผ่านการตรวจทานแล้ว", // LT-10
    reading: "วิธีอ่านโน้ตในสมุดบันทึกนี้", // LT-11
    readingLayers: "แหล่งข้อมูลอาจแบ่งโน้ตเป็นท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต หรือให้มาเป็นรายการเดียว เราแสดงตามที่แหล่งข้อมูลระบุ และไม่เติมส่วนที่ขาด", // LT-12
    readingImpression: "โน้ตกลิ่นที่ระบุในแหล่งข้อมูลบอกถึงกลิ่นที่รับรู้ได้ ไม่ใช่รายการส่วนผสม", // LT-13
    readingMissing: "“ไม่ได้บันทึกข้อมูล” หมายถึงแหล่งข้อมูลไม่ได้ให้ข้อมูลไว้ “ไม่สามารถแสดงข้อมูลได้” หมายถึงเราไม่สามารถแสดงข้อมูลนั้น รายการโน้ตอาจไม่ครบถ้วน", // LT-14
  },
  search: {
    title: "ค้นหา",
  },
  profile: {
    title: "โปรไฟล์",
    text: "ยังไม่มีการตั้งค่าโปรไฟล์ให้ใช้งาน", // LT-27
  },
  route: {
    missing: "รายการที่คุณเปิดไว้ไม่อยู่ในรายการนี้แล้ว",
    pending: "กำลังเปิดหน้าถัดไป",
  },
  errors: {
    renderTitle: "ไม่สามารถแสดงหน้านี้ได้",
    renderText: "หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อก", // LT-32
    retry: "ลองอีกครั้ง",
    returnExplore: "กลับไปยังหน้าสำรวจ",
    unavailableTitle: "ไม่พบหน้านี้",
    unavailableText: "ไม่สามารถแสดงหน้าที่คุณต้องการได้ ลิงก์อาจไม่ครบถ้วน", // LT-33
    unavailableAction: "กลับไปยังแคตตาล็อก", // LT-34
  },
  about: {
    h1: "สมุดบันทึกที่บอกตรงไปตรงมาว่าข้อมูลใดยังไม่ทราบ",
    lead: "DoomParfum By TK เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม พัฒนาทีละส่วน โดยแต่ละส่วนแสดงเฉพาะข้อมูลที่ผ่านการตรวจทานและได้รับอนุมัติแล้ว", // LT-15
    contents: "ในหน้านี้",
    purpose: "จุดประสงค์",
    purposeText: "บันทึกน้ำหอมหนึ่งรายการประกอบด้วยข้อมูลหลายประเภท ทั้งชื่อ โน้ตที่ระบุ ความคิดเห็นของผู้คน ผู้จำหน่าย และสถานะการเป็นเจ้าของ ข้อมูลเหล่านี้ควรจัดเก็บแยกจากกัน สมุดบันทึกนี้จึงออกแบบให้ข้อมูลแต่ละประเภทไม่ถูกนำมาใช้แทนกัน",
    demonstrates: "สิ่งที่มีในสมุดบันทึกนี้", // LT-16
    demo2: "การอ่านโน้ตของน้ำหอมตามระดับ เมื่อข้อมูลผ่านการตรวจทานแล้ว", // LT-18
    scope: "สิ่งที่ยังต้องพัฒนาในอนาคต",
    scopeText1: "ส่วนต่อไปนี้ยังไม่เปิดใช้งาน: ภาพประกอบ การจับคู่กลิ่น รายการโน้ต แหล่งซื้อ ตะกร้าส่วนตัว และคอลเลกชัน แต่ละส่วนต้องได้รับการอนุมัติก่อนพัฒนา", // LT-19
    scopeText2: "สมุดบันทึกนี้ใช้งานเป็นการส่วนตัว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย", // LT-20
    credits: "เครดิต", // LT-21
    creditsText: "ภาพวาดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC", // LT-22
  },
  catalogue: {
    lead: "ค้นหาจากชื่อน้ำหอมหรือแบรนด์", // LT-39
    searchLabel: "ค้นหาจากชื่อหรือแบรนด์",
    searchHelp: "ค้นหาเฉพาะชื่อน้ำหอมและแบรนด์",
    search: "ค้นหา",
    apply: "ใช้ตัวกรอง",
    empty: "ยังไม่มีน้ำหอมที่พร้อมแสดง", // LT-41
    emptyText: "น้ำหอมจะแสดงที่นี่เมื่อข้อมูลผ่านการตรวจทานและได้รับอนุมัติให้แสดง", // LT-42
    refused: "ไม่สามารถดำเนินการค้นหานี้ได้",
    refusedText: "ตรวจสอบคำค้นหาและตัวเลือก (คำค้นหาต้องไม่เกิน 128 อักขระ) แล้วลองค้นหาใหม่จากแคตตาล็อก",
    refusedAction: "กลับไปยังแคตตาล็อก",
    unavailable: "แคตตาล็อกไม่พร้อมใช้งานชั่วคราว",
    unavailableText: "ขณะนี้ยังไม่สามารถแสดงข้อมูลได้ โปรดลองอีกครั้งภายหลัง",
    dialogText: "ส่งคำค้นหาไปยังแคตตาล็อก โดยค้นหาเฉพาะชื่อน้ำหอมและแบรนด์",
  },
};

export type Dictionary = Shape<Messages>;
export const MESSAGES: Record<Locale, Dictionary> = { en, th };
