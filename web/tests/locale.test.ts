import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";
import { filterNotes } from "../src/catalogue/search.ts";
import { fixtures } from "../src/fixtures/data.ts";
import { thaiOverlay } from "../src/fixtures/th.ts";
import { validateOverlay } from "../src/fixtures/validate-overlay.ts";
import { buildCatalogue } from "../src/fixtures/view-model.ts";
import { CATALOGUE_THAI_REVIEW, catalogueEn, catalogueTh } from "../src/i18n/catalogue-messages.ts";
import { hasThai, localeOf, localize, logicalPath, textLang } from "../src/i18n/locale.ts";
import { en, th } from "../src/i18n/messages.ts";

test("locale paths: English keeps V1 paths, Thai lives under /th only", () => {
  assert.equal(localeOf("/"), "en");
  assert.equal(localeOf("/explore"), "en");
  assert.equal(localeOf("/th"), "th");
  assert.equal(localeOf("/th/perfume/x"), "th");
  assert.equal(localeOf("/TH"), "en");
  assert.equal(localeOf("/thx"), "en");
  assert.equal(logicalPath("/th"), "/");
  assert.equal(logicalPath("/th/notes"), "/notes");
  assert.equal(localize("en", "/about#journal"), "/about#journal");
  assert.equal(localize("th", "/"), "/th");
  assert.equal(localize("th", "/explore?note=mock-note-001"), "/th/explore?note=mock-note-001");
  assert.equal(localize("th", "/about#credits"), "/th/about#credits");
  assert.equal(localize("th", "#purpose"), "#purpose");
  assert.equal(textLang("Paper study A", "th"), "en");
  assert.equal(textLang("แบบศึกษา", "en"), "th");
  assert.equal(textLang("Paper study A", "en"), undefined);
});

test("V02: both dictionaries have the same keys and no empty text", () => {
  const walk = (a: unknown, b: unknown, path: string): void => {
    if (typeof a === "string") {
      assert.equal(typeof b, "string", path);
      assert.ok((b as string).trim() !== "", `${path} is empty in Thai`);
      return;
    }
    const ka = Object.keys(a as object).sort();
    assert.deepEqual(Object.keys(b as object).sort(), ka, path);
    for (const k of ka) walk((a as Record<string, unknown>)[k], (b as Record<string, unknown>)[k], `${path}.${k}`);
  };
  walk(en, th, "messages");
});

test("V02: Thai interface text is Thai, apart from names, short codes and placeholders", () => {
  const latinAllowed = new Set(["site.name", "language.enShort", "language.enName", "language.thShort", "explore.sortAsc", "explore.sortDesc"]);
  const walk = (v: unknown, path: string): void => {
    if (typeof v === "string") {
      if (!latinAllowed.has(path)) assert.ok(hasThai(v), `${path} has no Thai: ${v}`);
      return;
    }
    for (const [k, x] of Object.entries(v as object)) walk(x, path ? `${path}.${k}` : k);
  };
  walk(th, "");
});

test("V04: the Thai overlay is valid and only translates existing prose", () => {
  assert.deepEqual(validateOverlay(thaiOverlay, fixtures), []);
});

// eslint-disable-next-line @typescript-eslint/no-explicit-any -- negative controls need to break the types
type Loose = any;
const broken = (change: (o: Loose) => void) => {
  const copy: Loose = structuredClone(thaiOverlay);
  change(copy);
  return validateOverlay(copy, fixtures);
};
const rejects = (name: string, change: (o: Loose) => void, expected: RegExp) =>
  test(`V04 overlay rejects ${name}`, () => {
    const errors = broken(change);
    assert.ok(errors.some((e) => expected.test(e)), `expected ${expected}, got: ${errors.join(" | ") || "no errors"}`);
  });
rejects("an unknown fixture id", (o) => (o.notes["mock-note-999"] = { descriptor: { th: "ใหม่", review: "draft" } }), /unknown fixture id/);
rejects("a new name", (o) => (o.notes["mock-note-001"].label = { th: "ไอเวรล", review: "draft" }), /"label" is not allowed/);
rejects("text for an unknown field", (o) => (o.perfumes["mock-perfume-006"] = { description: { th: "คำบรรยาย", review: "draft" } }), /source field is unknown/);
rejects("over-long text", (o) => (o.notes["mock-note-001"].descriptor.th = "ก".repeat(201)), /exceeds 200/);
rejects("markup", (o) => (o.notes["mock-note-001"].descriptor.th = "ขอบ <b>เย็น</b>"), /markup or a URL/);
rejects("a URL", (o) => (o.notes["mock-note-001"].descriptor.th = "ดูที่ https://example.test"), /markup or a URL/);
// The shipped texts carry the Owner's review record (S6), so the control removes it as well.
rejects("a reviewed mark without a review record", (o) => {
  o.notes["mock-note-001"].descriptor.review = "reviewed";
  delete o.notes["mock-note-001"].descriptor.reviewRecord;
}, /review record/);
rejects("non-Thai text", (o) => (o.notes["mock-note-001"].descriptor.th = "Cool edge"), /must be Thai/);
rejects("a changed paragraph count", (o) => o.articles["mock-article-001"].body.th.pop(), /paragraphs/);
rejects("a relationship field", (o) => (o.perfumes["mock-perfume-002"].top = ["mock-note-001"]), /"top" is not allowed/);

// Since V1.2 the catalogue searches names and brands only (C12-05), so V06 now concerns the Notes index.
const ids = (xs: readonly { id: string }[]) => xs.map((x) => x.id).sort();

test("V06: English note results do not change with the Thai overlay", () => {
  const v1 = buildCatalogue(fixtures);
  const v11 = buildCatalogue(fixtures, "en", thaiOverlay);
  for (const q of ["", "paper", "ink", "study", "a", "late", "unknown", "empty"]) {
    assert.deepEqual(filterNotes(v11.notes, q, null).map((n) => n.id), filterNotes(v1.notes, q, null).map((n) => n.id), q);
  }
});

test("V06: on English pages a Thai query adds exactly the notes whose reviewed Thai text matches (4.5)", () => {
  const v1 = buildCatalogue(fixtures);
  const v11 = buildCatalogue(fixtures, "en", thaiOverlay);
  for (const q of ["ไม่", "หมึก", "ขอบ", "หินชนวน"]) {
    const base = ids(filterNotes(v1.notes, q, null));
    const expected = v11.notes.filter((n) => base.includes(n.id) || n.extra.some((t) => t.includes(q))).map((n) => n.id);
    assert.deepEqual(ids(filterNotes(v11.notes, q, null)), expected.sort(), q);
  }
  // A text returned to draft stops taking part again.
  const draftAgain = structuredClone(thaiOverlay) as Loose;
  draftAgain.notes["mock-note-007"].descriptor = { th: draftAgain.notes["mock-note-007"].descriptor.th, review: "draft" };
  assert.ok(!ids(filterNotes(buildCatalogue(fixtures, "en", draftAgain).notes, "หมึกยามดึก", null)).includes("mock-note-007"));
  assert.ok(ids(filterNotes(v11.notes, "หมึกยามดึก", null)).includes("mock-note-007"));
});

test("V06: production builds the English view with the overlay (reviewed text can become searchable)", () => {
  const source = readFileSync(join(import.meta.dirname, "../src/server/catalogue.ts"), "utf8");
  assert.match(source, /export const catalogue = buildCatalogue\(fixtureSet, "en", overlay\)/);
});

test("V06: Thai pages search the shown Thai text and the English source of a note", () => {
  const view = buildCatalogue(fixtures, "th", thaiOverlay);
  assert.deepEqual(filterNotes(view.notes, "หินชนวน", null).map((n) => n.label), ["Quellis"]);
  assert.deepEqual(filterNotes(view.notes, "wet slate", null).map((n) => n.label), ["Quellis"]);
  // Names, IDs, relationships and order are those of the English catalogue.
  const enView = buildCatalogue(fixtures);
  assert.deepEqual(view.entries.map((e) => e.id), enView.entries.map((e) => e.id));
  assert.deepEqual(view.notes.map((n) => [n.id, n.label, n.membership?.length ?? null]), enView.notes.map((n) => [n.id, n.label, n.membership?.length ?? null]));
});

test("V06: Thai queries stay within the 120 code point limit and match literally", () => {
  const view = buildCatalogue(fixtures, "th", thaiOverlay);
  assert.deepEqual(filterNotes(view.notes, "ก".repeat(500), null), []);
  assert.deepEqual(filterNotes(view.notes, "(.*)", null), []);
});

const sha256 = (v: unknown) => createHash("sha256").update(JSON.stringify(v)).digest("hex");

// The Owner reviewed these 52 strings on 2026-12-22: 33 as drafted, 19 with a replacement (generalNote
// changed once more the same day, to use the V1.1 word for "layer"). Editing one
// changes the digest: return the mark to "draft", get the Owner's review, then update both.
const REVIEWED_CATALOGUE_SHA256 = "485504014dc6c0ef1a9d43484e8ee044bcea34069565230c3d2057b0d4f5ad87";
test("V12-A16: the V1.2 text is complete in both languages, Thai is Thai, and it is exactly the reviewed wording", () => {
  assert.deepEqual(Object.keys(catalogueTh), Object.keys(catalogueEn));
  for (const [key, text] of Object.entries(catalogueTh)) {
    assert.ok(hasThai(text), key);
    const slots = (s: string) => (s.match(/\{\w+\}/g) ?? []).sort();
    assert.deepEqual(slots(text), slots(catalogueEn[key as keyof typeof catalogueEn]), key);
  }
  assert.equal(CATALOGUE_THAI_REVIEW, "reviewed");
  assert.equal(Object.keys(catalogueTh).length, 52);
  assert.equal(sha256(Object.entries(catalogueTh)), REVIEWED_CATALOGUE_SHA256);
});

// The Owner approved the V1.1 Thai text on 2026-11-28 (IMP-WEB-02 S6, 192 entries, digest 5638f83b...).
// IMP-WEB-03 removed 32 of its strings that no page uses (C6) and reworded the entries named here (C5) on
// 2026-12-22, when the Owner approved their exact Thai wording. One digest pins the unchanged entries and
// one the reworded entries. Editing one needs the Owner's review.
const APPROVED_THAI_SHA256 = "843d04938409e75aafa91d6c077bd6654bc9902b0842e07dd13642830b7df534";
const C5_THAI_SHA256 = "0d8ad0fb1c6c2629632457e80ce4aa106df82e244c88c5d10c01ecebe6039a41";
const C5 = ["home.folioBase", "about.demo4", "mock-perfume-001.description", "mock-article-002.title", "mock-article-002.excerpt", "mock-article-002.body"];
test("V02/4.3: the Thai text is exactly the Owner-approved wording, and nothing is a draft", () => {
  const approved: [string, string][] = [];
  const c5: [string, string][] = [];
  const keep = (path: string, v: string) => void (C5.includes(path) ? c5 : approved).push([path, v]);
  const walk = (v: unknown, path: string): void => {
    if (typeof v === "string") return keep(path, v);
    for (const [k, x] of Object.entries(v as Record<string, unknown>)) walk(x, path ? `${path}.${k}` : k);
  };
  walk(th, "");
  assert.equal(approved.length, 126);
  for (const group of [thaiOverlay.families, thaiOverlay.notes, thaiOverlay.perfumes, thaiOverlay.articles]) {
    for (const [id, entry] of Object.entries(group as Loose)) {
      for (const [name, field] of Object.entries(entry as Record<string, Loose>)) {
        const path = `${id}.${name}`;
        assert.equal(field.review, "reviewed", path);
        assert.match(field.reviewRecord, C5.includes(path) ? /^Owner approval 2026-12-22, IMP-WEB-03 S4/ : /^Owner approval 2026-11-28, IMP-WEB-02 S6/);
        keep(path, JSON.stringify(field.th));
      }
    }
  }
  assert.deepEqual(c5.map(([path]) => path), C5);
  assert.equal(sha256(c5), C5_THAI_SHA256);
  assert.equal(sha256(approved), APPROVED_THAI_SHA256);
});

test("C5: no text says that an empty note list means that there are no notes", () => {
  const all = JSON.stringify([en, th, fixtures, thaiOverlay]);
  for (const old of [/authored as empty/i, /The second is an answer/, /is an answer/, /not unknown/i, /คือคำตอบ/, /เบสโน้ตไม่มีรายการ/, /ว่างเปล่า/]) assert.doesNotMatch(all, old);
});
