import assert from "node:assert/strict";
import { test } from "node:test";
import { fixtures } from "../src/fixtures/data.ts";
import { hasThai } from "../src/i18n/locale.ts";
import { createMockAdapter } from "../src/mock/adapter.ts";
import { dataset } from "../src/mock/dataset.ts";
import { LISTED_RECORDS, mockRef, recordRefOf } from "../src/mock/refs.ts";
import type { MockDataset } from "../src/mock/types.ts";
import { deniedHouse, validateDataset } from "../src/mock/validate.ts";
import { FIELD_PATHS, type CatalogueItem, type CatalogueRequest, type Filters, type Sort } from "../src/read/contract.ts";
import { createReader } from "../src/read/reader.ts";

let clock = 1_000_000;
const adapter = createMockAdapter(dataset, () => clock);
const reader = createReader(adapter);
const request = (change: Partial<CatalogueRequest> = {}): CatalogueRequest => ({ query_text: "", page_size: 10, cursor: null, sort: "name_asc", filters: {}, ...change });
async function all(change: Partial<CatalogueRequest> = {}) {
  const items: CatalogueItem[] = [];
  const sizes: number[] = [];
  let cursor: string | null = null;
  do {
    const result = await reader.catalogue(request({ ...change, cursor }));
    assert.equal(result.outcome, "ok");
    if (result.outcome !== "ok") break;
    items.push(...result.data.items);
    sizes.push(result.data.items.length);
    cursor = result.data.next_cursor;
  } while (cursor);
  return { items, sizes };
}
const names = async (query_text: string, filters: Filters = {}) => (await all({ query_text, filters })).items.map((i) => i.name.value);
const idOf = (key: "brand" | "note", label: string) => adapter.capabilities.filters[key]!.find((o) => o.label === label)!.id;

test("V12-A10: the dataset is valid and covers every required state", () => {
  assert.deepEqual(validateDataset(dataset), []);
});

// eslint-disable-next-line @typescript-eslint/no-explicit-any -- negative controls need to break the types
type Loose = any;
const rejects = (name: string, change: (s: Loose) => void, expected: RegExp) =>
  test(`V12-A10: the dataset is rejected with ${name}`, () => {
    const copy = structuredClone(dataset) as Loose;
    change(copy);
    const errors = validateDataset(copy as MockDataset);
    assert.ok(errors.some((e) => expected.test(e)), errors.join(" | ") || "no errors");
    assert.throws(() => createMockAdapter(copy as MockDataset), /rejected/);
  });
rejects("a URL in a name", (s) => (s.records[20].name.value = "See https://example.test study"), /URL/);
rejects("a licence field", (s) => (s.records[20].license = "CC0"), /"license" is not allowed/);
rejects("a score", (s) => (s.records[20].score = 9), /"score" is not allowed/);
rejects("a price", (s) => (s.records[20].price = 100), /"price" is not allowed/);
rejects("a real house as a brand", (s) => (s.brands[1].name = "Chanel mock house"), /real house/);
rejects("a real house in a name", (s) => (s.records[20].name.value = "Tom  Ford study"), /real house/);
rejects("a record that is not marked synthetic", (s) => (s.records[20].synthetic = false), /synthetic must be/);
rejects("reviewed provenance", (s) => (s.records[20].provenance.kind = "reviewed_selected_observation"), /synthetic_fixture/);
rejects("a brand that is not visibly mock", (s) => (s.brands[1].name = "Vellorne"), /visibly mock/);
rejects("a specific concentration claim", (s) => (s.records[12].concentration.value = "Parfum 22%"), /generic term/);
rejects("an unknown note", (s) => (s.records[20].top = { state: "incomplete", value: [99] }), /unknown note/);
rejects("a missing record", (s) => s.records.pop(), /known references/);

test("the house list matches whole words only", () => {
  assert.equal(deniedHouse("Lancôme"), "lancome");
  assert.equal(deniedHouse("A creed-like study"), "creed");
  assert.equal(deniedHouse("Rain on canvas study"), undefined);
  assert.equal(deniedHouse("Screeds and tzarant"), undefined);
});

for (const sort of ["canonical_id_asc", "name_asc", "name_desc"] as const satisfies readonly Sort[]) {
  test(`V12-A03: ${sort} pages through all 48 records exactly once`, async () => {
    const { items, sizes } = await all({ sort });
    assert.deepEqual(sizes, [10, 10, 10, 10, 8]);
    assert.equal(new Set(items.map((i) => i.profile_id)).size, LISTED_RECORDS);
    assert.deepEqual((await all({ sort, page_size: 7 })).items.map((i) => i.profile_id), items.map((i) => i.profile_id));
  });
}

test("V12-A03: equal names keep one order in both directions", async () => {
  const twins = async (sort: Sort) => (await all({ sort })).items.filter((i) => i.name.value === "Second thread study").map((i) => i.profile_id);
  assert.deepEqual(await twins("name_asc"), [mockRef("record", 15), mockRef("record", 48)]);
  assert.deepEqual(await twins("name_desc"), [mockRef("record", 15), mockRef("record", 48)]);
  assert.ok(hasThai((await all({ sort: "name_desc" })).items[0]!.name.value));
});

test("a record without a usable name is not listed, and its page still answers", async () => {
  const hidden = mockRef("record", 49);
  assert.ok(!(await all()).items.some((i) => i.profile_id === hidden));
  const result = await reader.profile(hidden);
  assert.ok(result.outcome === "ok" && result.data.fields[0]?.state === "unavailable");
});

test("V12-A04: a malformed, foreign or expired cursor is refused", async () => {
  const first = await reader.catalogue(request());
  assert.ok(first.outcome === "ok" && first.data.next_cursor);
  const cursor = first.data.next_cursor;
  const outcome = async (change: Partial<CatalogueRequest>) => (await reader.catalogue(request({ cursor, ...change }))).outcome;
  assert.equal(await outcome({}), "ok");
  assert.equal(await outcome({}), "ok", "a refresh reads the same page again");
  for (const change of [
    { query_text: "study" }, { sort: "name_desc" }, { page_size: 9 }, { filters: { family: "mock-family-soft" } },
    { cursor: "x" }, { cursor: `${cursor.slice(0, -2)}AA` }, { cursor: cursor.slice(4) },
  ] satisfies Partial<CatalogueRequest>[]) assert.equal(await outcome(change), "invalid_request", JSON.stringify(change));
  assert.doesNotMatch(Buffer.from(cursor, "base64url").toString("latin1"), /0000-4000/);
  clock += 59_999;
  assert.equal(await outcome({}), "ok");
  clock += 1;
  assert.equal(await outcome({}), "invalid_request");
});

test("search covers names and brands only, literally, in any case or Unicode form", async () => {
  assert.deepEqual(await names("gLaSs STUDY h"), ["Glass study H"]);
  assert.deepEqual(await names("Ｇｌａｓｓ study h"), ["Glass study H"]);
  assert.deepEqual(await names("หน้าต่าง"), ["แบบศึกษาหน้าต่างบานเก่า"]);
  assert.equal((await names("quarrow")).length, dataset.records.filter((r) => r.brand.state === "usable" && r.brand.value === "Quarrow Mock Works").length);
  assert.equal((await names("สำนักจำลอง")).length, 5);
  // C12-05: descriptions, notes and concentrations are not searched.
  for (const q of ["late ink", "หมึกยามดึก", "Ivrel", "Extrait", ".*", "(", "<b>", "%"]) assert.deepEqual(await names(q), [], q);
});

test("filters combine, and an unrecorded value matches none of them", async () => {
  const family = "mock-family-deep";
  assert.deepEqual(await names("", { family }), ["Paper study C", "Stone study J", "Stone study K"]);
  assert.deepEqual(await names("", { family, note: idOf("note", "Luthmere") }), ["Stone study J", "Stone study K"]);
  assert.deepEqual(await names("stone study j", { family, note: idOf("note", "Luthmere") }), ["Stone study J"]);
  const cologne = (await all({ filters: { concentration: "Cologne" } })).items;
  assert.ok(cologne.length > 1 && cologne.every((i) => i.concentration.value === "Cologne"));
  const brand = (await all({ filters: { brand: idOf("brand", "Isenmere Mock Atelier") } })).items;
  assert.ok(brand.length > 1 && brand.every((i) => i.brand.state === "usable" && i.brand.value.name === "Isenmere Mock Atelier"));
  const recorded = new Set((await Promise.all(["Eau de Parfum", "Eau de Toilette", "Extrait", "Cologne"].map((c) => all({ filters: { concentration: c } })))).flatMap((r) => r.items.map((i) => i.profile_id)));
  assert.ok(recorded.size < LISTED_RECORDS);
});

test("every offered filter value finds something, and a note without relationships is not offered", async () => {
  for (const [key, options] of Object.entries(adapter.capabilities.filters)) {
    for (const o of options) assert.ok((await names("", { [key]: o.id })).length > 0, `${key} ${o.label}`);
  }
  assert.ok(!adapter.capabilities.filters.note!.some((o) => o.label === "Vesk"));
});

test("Home and Notes counts of the V1.1 studies stay true for the filters they link to", async () => {
  const lists = ["top", "heart", "base", "generalNotes"] as const;
  for (const n of fixtures.notes.filter((x) => x.label !== "Vesk")) {
    const members = fixtures.perfumes.filter((p) => lists.some((k) => { const f = p[k]; return f.state === "known" && f.value.includes(n.id); }));
    assert.equal((await names("", { note: idOf("note", n.label) })).length, members.length, n.label);
  }
  for (const f of fixtures.families) {
    const count = fixtures.perfumes.filter((p) => p.family.state === "known" && p.family.value === f.id).length;
    assert.equal((await names("", { family: f.id })).length, count, f.label);
  }
});

test("C12-01 and C12-04: the V1.1 studies keep their names under new references, and an empty layer reads incomplete", async () => {
  for (const p of fixtures.perfumes) {
    const result = await reader.profile(recordRefOf(p.id));
    assert.ok(result.outcome === "ok");
    assert.equal(result.data.fields[0]!.value, p.name);
  }
  const a = await reader.profile(recordRefOf("mock-perfume-001"));
  assert.ok(a.outcome === "ok");
  const field = (path: string) => a.data.fields.find((f) => f.path === path)!;
  assert.deepEqual([field("notes.heart").state, field("notes.heart").value], ["unknown", null]);
  assert.deepEqual([field("notes.base").state, field("notes.base").value], ["incomplete", []]);
  assert.deepEqual(a.data.fields.map((f) => f.path), [...FIELD_PATHS]);
});
