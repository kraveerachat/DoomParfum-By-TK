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

test("V12-A16: the V1.2 text is complete in both languages, Thai is Thai, and it is still marked draft", () => {
  assert.deepEqual(Object.keys(catalogueTh), Object.keys(catalogueEn));
  for (const [key, text] of Object.entries(catalogueTh)) {
    assert.ok(hasThai(text), key);
    const slots = (s: string) => (s.match(/\{\w+\}/g) ?? []).sort();
    assert.deepEqual(slots(text), slots(catalogueEn[key as keyof typeof catalogueEn]), key);
  }
  // Only the Owner's recorded review changes this mark.
  assert.equal(CATALOGUE_THAI_REVIEW, "draft");
});

// The Owner approved exactly these Thai strings on 2026-11-28 (IMP-WEB-02 S6, 192 entries: 160 interface,
// 32 fixture prose), and the prose carries the "reviewed" mark that lets it join English search (4.5).
// Editing any Thai string changes this digest: get the Owner's review of the new wording, then update the
// digest (and, for prose, return the text to draft until it is approved).
const APPROVED_THAI_SHA256 = "5638f83b3069aa750d020f3c1ea9c46f505893cd8d16105c6a5786bd7757f61c";
test("V02/4.3: the Thai text is exactly the Owner-approved wording, and the prose carries the Owner record", () => {
  const strings: string[] = [];
  const walk = (v: unknown): void => {
    if (typeof v === "string") return void strings.push(v);
    if (Array.isArray(v)) return void v.forEach(walk);
    if (v && typeof v === "object") for (const k of Object.keys(v)) walk((v as Record<string, unknown>)[k]);
  };
  walk(th);
  const prose: string[] = [];
  const marks: string[] = [];
  for (const group of [thaiOverlay.families, thaiOverlay.notes, thaiOverlay.perfumes, thaiOverlay.articles]) {
    for (const id of Object.keys(group)) {
      for (const field of Object.values((group as Loose)[id] as Record<string, Loose>)) {
        prose.push(...([] as string[]).concat(field.th));
        marks.push(field.review === "reviewed" ? field.reviewRecord : "draft");
      }
    }
  }
  assert.equal(strings.length, 160);
  assert.equal(prose.length, 32);
  assert.equal(createHash("sha256").update(JSON.stringify([strings, prose])).digest("hex"), APPROVED_THAI_SHA256);
  assert.ok(marks.every((m) => m.startsWith("Owner approval 2026-11-28, IMP-WEB-02 S6")), "every approved prose text carries the Owner record");
});
