/**
 * Interface text in English and Thai (DPT-PLAN-013 4.3). One shape: a missing Thai key fails the type
 * check. Plain strings only, so the active dictionary can be handed to client components. The Owner
 * reviewed and approved the V1.1 Thai strings word for word on 2026-11-28 (IMP-WEB-02 S6 translation
 * review); a changed string needs the Owner's review again. IMP-WEB-03 removed the strings no page uses
 * any more (C6) and changed the two in THAI_DRAFTS (C5). Fictional proper names are never translated.
 */
import { catalogueEn, catalogueTh, type CatalogueMessages } from "./catalogue-messages.ts";
import type { Locale } from "./locale.ts";

export const en = {
  site: {
    name: "DoomParfum By TK",
    description: "A mock-only fragrance notebook. Every record is fictional.",
    homeLink: "DoomParfum By TK home",
  },
  titles: {
    home: "Home",
    explore: "Explore mock fragrances",
    detail: "{name} · Mock study",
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
    search: "Search mock catalogue",
    profile: "Profile unavailable in this mock",
    close: "Close",
  },
  language: {
    group: "Language",
    enShort: "EN",
    enName: "English",
    thShort: "TH",
    thName: "ภาษาไทย",
  },
  notice: "Synthetic mock study. Nothing here describes a real fragrance.",
  mock: "Mock",
  familyUnknown: "Family unknown",
  count: {
    studyOne: "{n} mock study",
    studyOther: "{n} mock studies",
    noteOne: "{n} mock note",
    noteOther: "{n} mock notes",
    studiesWord: "mock studies",
    studyWord: "mock study",
  },
  layers: { top: "Top", heart: "Heart", base: "Base", generalNotes: "General notes" },
  visual: { unavailable: "Visual unavailable in this mock", caption: "Synthetic visual study" },
  footer: {
    about: "About",
    scope: "Mock scope",
    credits: "Local credits",
    text: "A local mock. Every fragrance, house, note and article here is fictional.",
  },
  home: {
    h1: "A personal atlas of scent.",
    lead: "A mock study of how a private perfume notebook could read: fictional fragrances, plainly layered.",
    cta: "Explore mock catalogue",
    heroAlt: "Abstract study: a folded paper sheet and a dark slab crossed by contour lines.",
    featured: "Featured discoveries",
    viewAll: "View all mock fragrances",
    families: "Explore by scent",
    folio: "Read it in three layers",
    folioIntro:
      "Illustrative only. Each drawing carries the same number of lines, because a layer records labels and never amounts.",
    folioTop: "What a record lists first. In this mock it is only an order of reading, like the opening line of a page.",
    folioHeart:
      "What a record keeps in the middle. Some studies in this mock list two labels here, and some never supplied any.",
    folioBase: "What a record lists last. In this mock an empty base list means that no notes have been recorded there yet, not that there are none.",
    folioDrawing: "{layer}, illustrative drawing",
    journal: "From the scent notebook",
    journalIntro: "Sample articles, written for this mock.",
    journalAll: "Read the scent notebook",
  },
  explore: {
    filterToggle: "Filter and sort",
    family: "Family",
    note: "Note",
    sort: "Sort",
    allFamilies: "All families",
    allNotes: "All notes",
    sortAsc: "Name A–Z",
    sortDesc: "Name Z–A",
    activeFilters: "Active filters",
    clearAll: "Clear all",
    listHeading: "Mock studies",
    invalidTitle: "This filter is unavailable",
    resetFilters: "Reset filters",
    noDataLink: "About this mock",
  },
  detail: {
    breadcrumb: "Breadcrumb",
    explore: "Explore",
    family: "Family",
    allNotes: "Read about the notes",
    layersHeading: "Three layers",
    layersNote: "Illustrative labels. No amounts are recorded.",
    emptyEntries: "No entries",
    browseNote: ", browse mock studies",
    accords: "Accords",
    recordId: "Record",
    recordVersion: "Version",
    recordFor: "Authored for",
    back: "Back to the mock catalogue",
  },
  notes: {
    lead: "Nine invented labels. They name impressions for this mock and do not refer to any ingredient or material.",
    searchLabel: "Search mock notes",
    searchHelp: "Searches labels and descriptions.",
    listHeading: "Mock notes",
    showAll: "Show all",
    none: "No mock notes found",
    showAllNotes: "Show all notes",
    browse: "Browse {count}",
    browseWith: " with {note}",
    unsupplied: "Relationship not supplied",
    listed: "Where {note} is listed",
    jump: "Jump to letter",
  },
  search: {
    title: "Search",
  },
  profile: {
    title: "Profile",
    text: "Profile is not available in this mock. No sign-in or account data is used.",
  },
  route: {
    missing: "The entry you opened is no longer in this list.",
    pending: "Opening the next page",
  },
  errors: {
    renderTitle: "This page could not be shown",
    renderText: "The local page failed to render. Try again, or return to the mock catalogue.",
    retry: "Retry",
    returnExplore: "Return to Explore",
    unavailableTitle: "This page is unavailable",
    unavailableText: "Nothing in this mock uses that address. The link may be incomplete.",
    unavailableAction: "Return to the mock catalogue",
  },
  about: {
    h1: "A notebook that says what it does not know.",
    lead: "DoomParfum By TK is planned as a private place to read about fragrance, follow notes and keep track of a collection. This is a mock of how that place could look and behave. Every record in it was invented.",
    contents: "On this page",
    purpose: "Purpose",
    purposeText:
      "A fragrance record mixes several kinds of information: what a thing is called, which notes it declares, what people say about it, who sells it and whether you own it. Those belong in different places. This notebook is designed so that none of them can stand in for another.",
    demonstrates: "What this mock demonstrates",
    demo2: "Reading top, heart and base layers as labels, with general notes and accords kept apart.",
    demo3: "Following a note to every study that lists it.",
    demo4: "Telling a field that was not recorded from a list in which no notes have been recorded yet.",
    scope: "What remains future",
    scopeText1:
      "Nothing here connects to a real catalogue, an account or a store. Scent matching, the private catalogue, permission to use outside sources, account security, the cart and the collection are separate pieces of work. Each has its own approval, and this mock approves none of them.",
    scopeText2:
      "The mock runs on one computer. It asks search engines not to index it, and that request is not a security control.",
    journal: "The scent notebook",
    journalText: "Two sample articles about reading this mock. They make no claim about any real product.",
    credits: "Local credits",
    creditsText:
      "The drawings, records and articles were made for this project. Type is set in Bodoni Moda, Fahkwang and Noto Sans Thai under the SIL Open Font License 1.1, and icons come from Lucide under the ISC license. All of it is served from this computer.",
  },
};

/** Reworded for C5 on the meaning the Owner approved on 2026-12-22; the exact Thai wording awaits review. */
export const THAI_DRAFTS = ["home.folioBase", "about.demo4"] as const;

export type Messages = typeof en;

type Shape<T> = { readonly [K in keyof T]: T[K] extends string ? string : Shape<T[K]> };

export const th: Shape<Messages> = {
  site: {
    name: "DoomParfum By TK",
    description: "สมุดบันทึกน้ำหอมฉบับจำลอง ทุกรายการเป็นเรื่องสมมติ",
    homeLink: "หน้าแรก DoomParfum By TK",
  },
  titles: {
    home: "หน้าแรก",
    explore: "สำรวจน้ำหอมจำลอง",
    detail: "{name} · แบบศึกษาจำลอง",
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
    search: "ค้นหาในแคตตาล็อกจำลอง",
    profile: "โปรไฟล์ยังไม่เปิดใช้ในฉบับจำลองนี้",
    close: "ปิด",
  },
  language: {
    group: "ภาษา",
    enShort: "EN",
    enName: "English",
    thShort: "TH",
    thName: "ภาษาไทย",
  },
  notice: "นี่คือแบบศึกษาจำลอง ไม่มีข้อมูลใดในหน้านี้อ้างถึงน้ำหอมจริง",
  mock: "จำลอง",
  familyUnknown: "ไม่ทราบตระกูลกลิ่น",
  count: {
    studyOne: "แบบศึกษาจำลอง {n} รายการ",
    studyOther: "แบบศึกษาจำลอง {n} รายการ",
    noteOne: "โน้ตจำลอง {n} รายการ",
    noteOther: "โน้ตจำลอง {n} รายการ",
    studiesWord: "แบบศึกษาจำลอง",
    studyWord: "แบบศึกษาจำลอง",
  },
  layers: { top: "ท็อปโน้ต", heart: "ฮาร์ตโน้ต", base: "เบสโน้ต", generalNotes: "โน้ตทั่วไป" },
  visual: { unavailable: "ฉบับจำลองนี้ยังไม่มีภาพประกอบ", caption: "ภาพประกอบจำลอง" },
  footer: {
    about: "เกี่ยวกับเรา",
    scope: "ขอบเขตของฉบับจำลอง",
    credits: "เครดิต",
    text: "ฉบับจำลองที่ทำงานบนเครื่องนี้ น้ำหอม แบรนด์ โน้ต และบทความทั้งหมดเป็นข้อมูลสมมติ",
  },
  home: {
    // U+2060 keeps "ส่วนตัว" whole: the browser's Thai word breaker splits it (DPT-PLAN-013 3.3).
    h1: "แผนที่กลิ่นส่วน⁠ตัว",
    lead: "ตัวอย่างสมุดบันทึกน้ำหอมส่วนตัวที่นำเสนอข้อมูลน้ำหอมสมมติผ่านโครงสร้างกลิ่นอย่างเรียบง่าย",
    cta: "สำรวจแคตตาล็อกจำลอง",
    heroAlt: "ภาพศึกษานามธรรม: แผ่นกระดาษพับและแท่งสีเข้มที่มีเส้นชั้นความสูงพาดผ่าน",
    featured: "รายการคัดสรร",
    viewAll: "ดูน้ำหอมจำลองทั้งหมด",
    families: "สำรวจตามตระกูลกลิ่น",
    folio: "อ่านโครงสร้างกลิ่น 3 ระดับ",
    folioIntro: "ภาพเหล่านี้ใช้ประกอบคำอธิบายเท่านั้น ทุกภาพมีจำนวนเส้นเท่ากัน เพราะแต่ละระดับระบุเพียงชื่อโน้ต ไม่ใช่ปริมาณ",
    folioTop: "โน้ตที่บันทึกไว้เป็นลำดับแรก ในฉบับจำลองนี้หมายถึงลำดับการอ่านเท่านั้น เหมือนบรรทัดแรกของหน้ากระดาษ",
    folioHeart: "โน้ตที่บันทึกไว้ในระดับกลาง บางแบบศึกษาระบุไว้สองชื่อ ขณะที่บางแบบศึกษาไม่ได้ระบุข้อมูลในระดับนี้",
    folioBase: "โน้ตที่บันทึกไว้เป็นลำดับสุดท้าย ในฉบับจำลองนี้ หากรายการเบสโน้ตว่าง หมายความว่ายังไม่มีการบันทึกโน้ต ไม่ได้หมายความว่าไม่มีเบสโน้ต",
    folioDrawing: "ภาพประกอบ: {layer}",
    journal: "จากสมุดบันทึกกลิ่น",
    journalIntro: "บทความตัวอย่างที่เขียนขึ้นสำหรับฉบับจำลองนี้",
    journalAll: "อ่านสมุดบันทึกกลิ่น",
  },
  explore: {
    filterToggle: "ตัวกรองและการเรียงลำดับ",
    family: "ตระกูลกลิ่น",
    note: "โน้ต",
    sort: "เรียงตาม",
    allFamilies: "ทุกตระกูลกลิ่น",
    allNotes: "ทุกโน้ต",
    sortAsc: "ชื่อ A–Z",
    sortDesc: "ชื่อ Z–A",
    activeFilters: "ตัวกรองที่เลือก",
    clearAll: "ล้างทั้งหมด",
    listHeading: "แบบศึกษาจำลอง",
    invalidTitle: "ใช้ตัวกรองนี้ไม่ได้",
    resetFilters: "ล้างตัวกรอง",
    noDataLink: "เกี่ยวกับฉบับจำลองนี้",
  },
  detail: {
    breadcrumb: "เส้นทางนำทาง",
    explore: "สำรวจ",
    family: "ตระกูลกลิ่น",
    allNotes: "อ่านเกี่ยวกับโน้ตกลิ่น",
    layersHeading: "โครงสร้างกลิ่น 3 ระดับ",
    layersNote: "ชื่อโน้ตใช้ประกอบการอธิบายเท่านั้น ไม่มีการบันทึกปริมาณ",
    emptyEntries: "ไม่มีรายการ",
    browseNote: " ดูแบบศึกษาที่มีโน้ตนี้",
    accords: "แอคคอร์ด",
    recordId: "รหัสบันทึก",
    recordVersion: "เวอร์ชัน",
    recordFor: "จัดทำสำหรับ",
    back: "กลับไปยังแคตตาล็อกจำลอง",
  },
  notes: {
    lead: "ชื่อโน้ตสมมติ 9 ชื่อ ใช้สื่อถึงความรู้สึกในฉบับจำลองนี้ ไม่ได้หมายถึงส่วนผสมหรือวัตถุดิบจริง",
    searchLabel: "ค้นหาโน้ตจำลอง",
    searchHelp: "ค้นหาจากชื่อและคำบรรยาย",
    listHeading: "โน้ตจำลอง",
    showAll: "แสดงทั้งหมด",
    none: "ไม่พบโน้ตจำลอง",
    showAllNotes: "แสดงโน้ตทั้งหมด",
    browse: "ดู {count}",
    browseWith: " ที่มี {note}",
    unsupplied: "ไม่ได้ระบุความเชื่อมโยง",
    listed: "{note} อยู่ในแบบศึกษาใดบ้าง",
    jump: "ไปยังตัวอักษร",
  },
  search: {
    title: "ค้นหา",
  },
  profile: {
    title: "โปรไฟล์",
    text: "ฉบับจำลองนี้ยังไม่เปิดใช้โปรไฟล์ ไม่มีการลงชื่อเข้าใช้และไม่มีการใช้ข้อมูลบัญชี",
  },
  route: {
    missing: "รายการที่คุณเปิดไว้ไม่อยู่ในรายการนี้แล้ว",
    pending: "กำลังเปิดหน้าถัดไป",
  },
  errors: {
    renderTitle: "ไม่สามารถแสดงหน้านี้ได้",
    renderText: "หน้านี้แสดงผลไม่สำเร็จ ลองอีกครั้ง หรือกลับไปยังแคตตาล็อกจำลอง",
    retry: "ลองอีกครั้ง",
    returnExplore: "กลับไปยังหน้าสำรวจ",
    unavailableTitle: "ไม่พบหน้านี้",
    unavailableText: "ไม่พบหน้าที่ตรงกับที่อยู่นี้ในฉบับจำลอง ลิงก์อาจไม่ครบถ้วน",
    unavailableAction: "กลับไปยังแคตตาล็อกจำลอง",
  },
  about: {
    h1: "สมุดบันทึกที่บอกตรงไปตรงมาว่าข้อมูลใดยังไม่ทราบ",
    lead: "DoomParfum By TK วางแนวทางไว้ให้เป็นพื้นที่ส่วนตัวสำหรับอ่านเรื่องน้ำหอม ติดตามโน้ตกลิ่น และบันทึกคอลเลกชัน ฉบับจำลองนี้แสดงตัวอย่างหน้าตาและการใช้งานของพื้นที่ดังกล่าว โดยใช้ข้อมูลสมมติทุกรายการ",
    contents: "ในหน้านี้",
    purpose: "จุดประสงค์",
    purposeText:
      "บันทึกน้ำหอมหนึ่งรายการประกอบด้วยข้อมูลหลายประเภท ทั้งชื่อ โน้ตที่ระบุ ความคิดเห็นของผู้คน ผู้จำหน่าย และสถานะการเป็นเจ้าของ ข้อมูลเหล่านี้ควรจัดเก็บแยกจากกัน สมุดบันทึกนี้จึงออกแบบให้ข้อมูลแต่ละประเภทไม่ถูกนำมาใช้แทนกัน",
    demonstrates: "สิ่งที่ฉบับจำลองนี้แสดง",
    demo2: "การอ่านรายชื่อโน้ตตามโครงสร้างท็อปโน้ต ฮาร์ตโน้ต และเบสโน้ต โดยแยกโน้ตทั่วไปและแอคคอร์ดออกจากกัน",
    demo3: "การเลือกดูแบบศึกษาทุกรายการที่ระบุโน้ตนั้น",
    demo4: "การแยกข้อมูลที่ไม่ได้บันทึก ออกจากรายการที่ยังไม่มีการบันทึกโน้ต",
    scope: "สิ่งที่ยังต้องพัฒนาในอนาคต",
    scopeText1:
      "ฉบับจำลองนี้ไม่ได้เชื่อมต่อกับแคตตาล็อกจริง บัญชีผู้ใช้ หรือร้านค้า ระบบจับคู่กลิ่น แคตตาล็อกส่วนตัว สิทธิ์ในการใช้แหล่งข้อมูลภายนอก ความปลอดภัยของบัญชี ตะกร้า และคอลเลกชัน ล้วนเป็นงานแยกส่วนที่ต้องได้รับการอนุมัติแยกกัน ฉบับจำลองนี้ไม่ถือเป็นการอนุมัติงานใดในส่วนเหล่านั้น",
    scopeText2: "ฉบับจำลองนี้ทำงานบนคอมพิวเตอร์เครื่องเดียว มีการขอไม่ให้เครื่องมือค้นหาจัดทำดัชนี แต่คำขอนั้นไม่ใช่มาตรการด้านความปลอดภัย",
    journal: "สมุดบันทึกกลิ่น",
    journalText: "บทความตัวอย่างสองบทเกี่ยวกับการอ่านข้อมูลในฉบับจำลองนี้ โดยไม่มีการกล่าวอ้างถึงผลิตภัณฑ์จริง",
    credits: "เครดิต",
    creditsText:
      "ภาพวาด บันทึก และบทความทั้งหมดจัดทำขึ้นสำหรับโครงการนี้ ใช้แบบอักษร Bodoni Moda, Fahkwang และ Noto Sans Thai ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 และไอคอนจาก Lucide ภายใต้สัญญาอนุญาต ISC ทั้งหมดให้บริการจากคอมพิวเตอร์เครื่องนี้",
  },
};

/** The approved V1.1 text, with the V1.2 additions under their own key and review state. */
export type Dictionary = Shape<Messages> & { readonly catalogue: CatalogueMessages };
export const MESSAGES: Record<Locale, Dictionary> = { en: { ...en, catalogue: catalogueEn }, th: { ...th, catalogue: catalogueTh } };

/** Replaces {name} placeholders. Values are plain text; nothing is parsed as markup. */
export function format(template: string, values: Record<string, string | number>): string {
  return template.replace(/\{(\w+)\}/g, (whole, key: string) => (key in values ? String(values[key]) : whole));
}

export function studies(t: Dictionary, n: number): string {
  return format(n === 1 ? t.count.studyOne : t.count.studyOther, { n });
}

export function notesCount(t: Dictionary, n: number): string {
  return format(n === 1 ? t.count.noteOne : t.count.noteOther, { n });
}
