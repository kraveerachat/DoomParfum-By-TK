import assert from "node:assert/strict";
import { test } from "node:test";
import { createMockAdapter } from "../src/mock/adapter.ts";
import { mockRef } from "../src/mock/refs.ts";
import { FIELD_PATHS, READ_1_CAPABILITIES, type CatalogueRequest, type ReadAdapter } from "../src/read/contract.ts";
import { closedReader, createReader } from "../src/read/reader.ts";
import { isCatalogueRequest, isProjection, isQueryText, parseStrict, validateCatalogue, validateProfile } from "../src/read/validate.ts";

const adapter = createMockAdapter();
const BROWSE: CatalogueRequest = { query_text: "", page_size: 10, cursor: null, sort: "name_asc", filters: {} };
const REF = mockRef("record", 1);
const page = JSON.parse(await adapter.catalogue(BROWSE));
const profile = JSON.parse(await adapter.profile(REF, FIELD_PATHS));

// eslint-disable-next-line @typescript-eslint/no-explicit-any -- negative controls need to break the types
type Loose = any;
const REVIEWED = {
  kind: "reviewed_selected_observation", reference: "r".repeat(43), publisher: "Example publisher", source_url: "https://example.test/a",
  license_label: "Example licence", license_url: null, attribution: null, reviewed_at: "2026-12-01T00:00:00Z", rights_checked_at: "2026-12-01T00:00:00Z",
};

test("V12-A01: genuine mock results pass", () => {
  assert.equal(validateCatalogue(page, "mock", 10), page);
  assert.equal(validateProfile(profile, "mock", REF, FIELD_PATHS), profile);
  assert.equal(page.data.items.length, 10);
});

const badPage = (name: string, change: (p: Loose) => void, size = 10) =>
  test(`V12-A01: a catalogue result is refused with ${name}`, () => {
    const copy = structuredClone(page);
    change(copy);
    assert.throws(() => validateCatalogue(copy, "mock", size), { name: "ContractViolation" });
  });
const usable = (p: Loose) => p.data.items.find((i: Loose) => i.brand.state === "usable");
badPage("an unknown envelope key", (p) => (p.total = 48));
badPage("an unknown page key", (p) => (p.data.total = 48));
badPage("an unknown item key", (p) => (p.data.items[0].score = 1));
badPage("a missing key", (p) => delete p.data.coverage);
badPage("another schema", (p) => (p.schema = "post30.read.response.v2"));
badPage("the wrong operation", (p) => (p.operation = "profile"));
badPage("data beside `unavailable`", (p) => (p.outcome = "unavailable"));
badPage("a name that is not usable", (p) => Object.assign(p.data.items[0].name, { state: "unknown", value: null, provenance: null }));
badPage("a value beside `unknown`", (p) => (usable(p).brand.state = "unknown"));
badPage("a usable field without provenance", (p) => (usable(p).brand.provenance = null));
badPage("a year as text", (p) => Object.assign(p.data.items[0].release_year, { state: "usable", value: "2016", provenance: p.data.items[0].name.provenance }));
badPage("the wrong closure", (p) => (p.data.items[0].name.closure = "unknown"));
badPage("an over-long name", (p) => (p.data.items[0].name.value = "a".repeat(257)));
badPage("a control character", (p) => (p.data.items[0].name.value = "a\u0000b"));
badPage("a lone surrogate", (p) => (p.data.items[0].name.value = "a\ud800"));
badPage("an upper-case reference", (p) => (p.data.items[0].profile_id = "ABCDEF00-0000-4000-8000-000000000001"));
badPage("a repeated record", (p) => (p.data.items[1] = p.data.items[0]));
badPage("more items than requested", () => undefined, 9);
badPage("a cursor without more results", (p) => (p.data.has_more = false));
badPage("more results without a cursor", (p) => (p.data.next_cursor = null));
badPage("reviewed provenance from the mock", (p) => (p.data.items[0].name.provenance = REVIEWED));

const badProfile = (name: string, change: (p: Loose) => void) =>
  test(`V12-A01: a profile is refused with ${name}`, () => {
    const copy = structuredClone(profile);
    change(copy);
    assert.throws(() => validateProfile(copy, "mock", REF, FIELD_PATHS), { name: "ContractViolation" });
  });
badProfile("another reference", (p) => (p.data.profile_id = mockRef("record", 2)));
badProfile("fields out of order", (p) => p.data.fields.reverse());
badProfile("a missing field", (p) => p.data.fields.pop());
badProfile("a usable (closed) note list", (p) => (p.data.fields[4].state = "usable"));
badProfile("a matching result", (p) => (p.data.matching.fit = 0.8));
badProfile("a confidence value", (p) => (p.data.data_confidence.value = 1));
badProfile("pairwise evidence", (p) => p.data.pairwise_evidence.items.push({}));
badProfile("an image asset", (p) => (p.data.image.asset = "/a.png"));
badProfile("too many notes in a layer", (p) => (p.data.fields[4].value = Array.from({ length: 65 }, (_, i) => ({ id: mockRef("note", i + 1), name: "x" }))));

test("5.4: each origin accepts only its own provenance", () => {
  const live = structuredClone(page) as Loose;
  for (const item of live.data.items) for (const f of [item.name, item.brand, item.concentration, item.release_year]) if (f.provenance) f.provenance = REVIEWED;
  assert.equal(validateCatalogue(live, "live", 10), live);
  assert.throws(() => validateCatalogue(page, "live", 10), { name: "ContractViolation" });
  for (const url of ["http://example.test/", "https://user@example.test/", "javascript:alert(1)"]) {
    const bad = structuredClone(live);
    bad.data.items[0].name.provenance = { ...REVIEWED, source_url: url };
    assert.throws(() => validateCatalogue(bad, "live", 10), { name: "ContractViolation" }, url);
  }
});

test("V12-A01: duplicate keys, depth, size and broken text are refused before validation", () => {
  const strict = (text: string, max = 1000) => () => parseStrict(text, max);
  assert.deepEqual(strict('{"a":{"b":1},"c":[{"b":"x\\"y:"},{"b":2}]}')(), { a: { b: 1 }, c: [{ b: 'x"y:' }, { b: 2 }] });
  assert.throws(strict('{"a":1,"a":2}'), /duplicate key/);
  assert.throws(strict('{"a":1,"\\u0061":2}'), /duplicate key/);
  assert.throws(strict('{"x":[{"a":1, "b":{} ,"a" : 2}]}'), /duplicate key/);
  assert.throws(strict("[".repeat(9) + "]".repeat(9)), /nested/);
  assert.doesNotThrow(strict("[".repeat(8) + "]".repeat(8)));
  assert.throws(strict(`[${"1,".repeat(8200)}1]`, 20_000), /too many nodes/);
  assert.throws(strict('"กกก"', 10), /too many bytes/);
  assert.throws(strict('{"a":'), /not JSON/);
});

test("a violation names the place and never the value", () => {
  const copy = structuredClone(page);
  copy.data.items[0].name.value = `secret-value${"x".repeat(300)}`;
  assert.throws(() => validateCatalogue(copy, "mock", 10), (e: Error) => !e.message.includes("secret-value") && e.message.includes("items[0].name.value"));
});

test("requests: bounds and declared capabilities", () => {
  const ok = (change: Partial<CatalogueRequest>, caps = adapter.capabilities) => isCatalogueRequest({ ...BROWSE, ...change }, caps);
  assert.ok(ok({}));
  assert.ok(ok({ query_text: "ก".repeat(128) }));
  assert.ok(!ok({ query_text: "a".repeat(129) }));
  assert.ok(!isQueryText("🜁".repeat(129)));
  assert.ok(isQueryText("🜁".repeat(128)), "128 characters of 4 bytes are exactly 512 bytes");
  assert.ok(!ok({ query_text: "a\u0000" }));
  for (const page_size of [0, 21, 1.5]) assert.ok(!ok({ page_size }));
  assert.ok(!ok({ cursor: "" }));
  assert.ok(!ok({ cursor: "a".repeat(1025) }));
  assert.ok(ok({ filters: { family: "mock-family-soft" } }));
  assert.ok(!ok({ filters: { family: "floral" } }));
  // 5.2: a request that names an undeclared capability is never silently reduced.
  assert.ok(!ok({}, READ_1_CAPABILITIES));
  assert.ok(ok({ sort: "canonical_id_asc" }, READ_1_CAPABILITIES));
  assert.ok(!ok({ sort: "canonical_id_asc", filters: { family: "mock-family-soft" } }, READ_1_CAPABILITIES));
  assert.ok(isProjection(["name", "notes.base"]));
  for (const bad of [[], ["brand", "name"], ["name", "name"]] as const) assert.ok(!isProjection(bad));
});

test("the port turns every fault into a public class without partial data", async () => {
  const answering = (text: string | Error): ReadAdapter => ({
    ...adapter,
    catalogue: async () => (text instanceof Error ? Promise.reject(text) : text),
    profile: async () => (text instanceof Error ? Promise.reject(text) : text),
  });
  const outcome = async (text: string | Error) => (await createReader(answering(text)).catalogue(BROWSE)).outcome;
  const error = (code: string, message: string) => JSON.stringify({ schema: "post30.error.v1", code, message, request_ref: "a".repeat(22) });
  assert.equal(await outcome(JSON.stringify(page)), "ok");
  assert.equal(await outcome(new Error("boom")), "temporarily_unavailable");
  assert.equal(await outcome(JSON.stringify({ ...page, total: 1 })), "temporarily_unavailable");
  assert.equal(await outcome(error("invalid_request", "Invalid request")), "invalid_request");
  assert.equal(await outcome(error("rate_limited", "Rate limited")), "temporarily_unavailable");
  assert.equal(await outcome(error("invalid_request", "Name not found: x")), "temporarily_unavailable");
  const reader = createReader(adapter);
  for (const ref of ["nope", mockRef("record", 999), REF.toUpperCase().replace("0", "A")]) assert.deepEqual(await reader.profile(ref), { outcome: "unavailable" }, ref);
  assert.equal((await reader.profile(REF)).outcome, "ok");
  assert.equal((await closedReader.catalogue(BROWSE)).outcome, "temporarily_unavailable");
  assert.equal((await closedReader.profile(REF)).outcome, "temporarily_unavailable");
});
