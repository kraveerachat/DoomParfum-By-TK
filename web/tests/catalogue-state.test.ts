import assert from "node:assert/strict";
import { test } from "node:test";
import { catalogueHref } from "../src/catalogue/href.ts";
import { createMockAdapter } from "../src/mock/adapter.ts";
import { dataset } from "../src/mock/dataset.ts";
import { noteRefOf } from "../src/mock/refs.ts";
import { READ_1_CAPABILITIES, type ReadAdapter } from "../src/read/contract.ts";
import { closedReader, createReader } from "../src/read/reader.ts";
import { catalogueState, type SearchParams } from "../src/server/catalogue-state.ts";
import { PageHandles } from "../src/server/page-handles.ts";
import { searchLocation } from "../src/server/search-form.ts";

const setup = () => {
  const clock = { now: 5_000_000 };
  const adapter = createMockAdapter(dataset, () => clock.now);
  const reader = createReader(adapter);
  const handles = new PageHandles(() => clock.now);
  const at = (params: SearchParams, r = reader) => catalogueState(r, handles, "/explore", params);
  const open = (href: string, r = reader) => at(Object.fromEntries(new URL(href, "http://localhost").searchParams), r);
  return { clock, adapter, reader, handles, at, open };
};
const results = async (state: ReturnType<ReturnType<typeof setup>["at"]>) => {
  const s = await state;
  assert.equal(s.kind, "results");
  return s as Extract<typeof s, { kind: "results" }>;
};

test("browsing pages forward to the end and back to the first page", async () => {
  const { at, open } = setup();
  let page = await results(at({}));
  const seen: string[] = [];
  const firsts: number[] = [];
  for (;;) {
    seen.push(...page.items.map((i) => i.profile_id));
    firsts.push(page.first);
    if (!page.nextHref) break;
    assert.match(page.nextHref, /^\/explore\?page=[A-Za-z0-9_-]{22}$/);
    page = await results(open(page.nextHref));
  }
  assert.deepEqual(firsts, [1, 11, 21, 31, 41]);
  assert.equal(new Set(seen).size, 48);
  assert.equal(page.ordinal, 5);
  assert.equal(page.firstHref, "/explore");
});

test("V12-A04: a wrong, foreign or old handle shows the expired state, never another page", async () => {
  const { at, open, clock } = setup();
  const first = await results(at({ family: "mock-family-ember" }));
  const next = new URL(first.nextHref!, "http://localhost").searchParams;
  const page = next.get("page")!;
  assert.equal((await open(first.nextHref!)).kind, "results");
  for (const params of [
    { page: "nope" }, { page: "" }, { page: [page, page] }, { page }, { page, family: "mock-family-drift" },
    { page, family: "mock-family-ember", sort: "name_desc" },
  ] as SearchParams[]) assert.equal((await at(params)).kind, "expired", JSON.stringify(params));
  clock.now += 60_000;
  const expired = await open(first.nextHref!);
  assert.ok(expired.kind === "expired");
  assert.equal(expired.firstHref, "/explore?family=mock-family-ember");
});

test("an expired page of a search can start its own search again, until the handle is forgotten", async () => {
  const { reader, handles, open, clock } = setup();
  const start = catalogueHref("/explore", {}, handles.issue({ query: "study", filters: {}, sort: "name_asc", cursor: null, ordinal: 1 }));
  const first = await results(open(start));
  assert.equal(first.query, "study");
  clock.now += 61_000;
  const expired = await open(first.nextHref!);
  assert.ok(expired.kind === "expired");
  const again = await results(open(expired.firstHref));
  assert.deepEqual([again.query, again.ordinal], ["study", 1]);
  clock.now += 10 * 60_000;
  assert.equal((await open(start)).kind, "expired");
  void reader;
});

test("V12-A08: values that are not offered show the filter state, undeclared keys are not part of the address", async () => {
  const { at } = setup();
  for (const params of [
    { family: "floral" }, { family: "" }, { note: "__proto__" }, { brand: ["a", "b"] }, { sort: "price" }, { concentration: "eau de parfum" },
  ] as SearchParams[]) assert.equal((await at(params)).kind, "invalid-filter", JSON.stringify(params));
  const extra = await results(at({ q: "glass", utm: "x" }));
  assert.equal(extra.query, "");
});

test("active filters are named and each can be removed without losing the search", async () => {
  const { at, handles, open } = setup();
  const note = noteRefOf("mock-note-008");
  const page = handles.issue({ query: "stone", filters: { note, family: "mock-family-deep" }, sort: "name_desc", cursor: null, ordinal: 1 });
  const state = await results(at({ note, family: "mock-family-deep", sort: "name_desc", page }));
  assert.deepEqual(state.active.map((a) => [a.key, a.label]), [["note", "Luthmere"], ["family", "Deep study"]]);
  assert.deepEqual(state.items.map((i) => i.name.value), ["Stone study K", "Stone study J"]);
  assert.doesNotMatch(state.active[0]!.removeHref, /stone|note=/);
  const without = await results(open(state.active[0]!.removeHref));
  assert.deepEqual([without.query, without.sort, Object.keys(without.filters)], ["stone", "name_desc", ["family"]]);
});

test("no match, an empty catalogue, a refusal and a fault are four different states", async () => {
  const { at, adapter, handles } = setup();
  const page = handles.issue({ query: "zzz", filters: {}, sort: "name_asc", cursor: null, ordinal: 1 });
  assert.equal((await at({ page })).kind, "no-results");
  assert.equal((await at({ page: "invalid" })).kind, "invalid-request");
  const empty: ReadAdapter = {
    ...adapter,
    catalogue: async () => JSON.stringify({
      schema: "post30.read.response.v1", operation: "catalogue", outcome: "ok", request_ref: "a".repeat(22),
      data: { items: [], next_cursor: null, has_more: false, coverage: "authorized_page_only" },
    }),
  };
  assert.equal((await at({}, createReader(empty))).kind, "empty");
  assert.equal((await at({}, closedReader)).kind, "unavailable");
});

test("V12-A07: a reader with only READ-1 capabilities still pages and searches, without filters or name order", async () => {
  const { adapter, handles, at, open } = setup();
  const plain = createReader({ ...adapter, capabilities: READ_1_CAPABILITIES });
  const first = await results(at({ family: "mock-family-soft", sort: "name_desc" }, plain));
  assert.deepEqual([first.sort, first.filters, first.active], ["canonical_id_asc", {}, []]);
  assert.deepEqual(first.capabilities, { sorts: ["canonical_id_asc"], filters: {}, extras: false });
  assert.equal((await results(open(first.nextHref!, plain))).first, 11);
  const page = handles.issue({ query: "glass", filters: {}, sort: "canonical_id_asc", cursor: null, ordinal: 1 });
  assert.equal((await results(at({ page }, plain))).items.length, 3);
});

test("handles are random, bounded and forgotten in order of age", () => {
  const clock = { now: 0 };
  const handles = new PageHandles(() => clock.now, 3, 100);
  const state = { query: "q", filters: {}, sort: "name_asc", cursor: null, ordinal: 1 } as const;
  const [a, b, c, d] = [1, 2, 3, 4].map(() => handles.issue(state)) as [string, string, string, string];
  assert.equal(handles.resolve(a), null);
  assert.ok([b, c, d].every((h) => handles.resolve(h) === state && /^[A-Za-z0-9_-]{22}$/.test(h)));
  clock.now = 100;
  assert.equal(handles.resolve(d), null);
});

// ---------------------------------------------------------------- V12-A17: the form handler
const HOST = "localhost:3000";
const SENT = { host: HOST, origin: `http://${HOST}`, "content-type": "application/x-www-form-urlencoded", "sec-fetch-site": "same-origin" };
const send = (body: string | Uint8Array<ArrayBuffer>, change: Record<string, string | null> = {}) => {
  const { adapter, handles, open } = setup();
  const headers = new Headers(SENT);
  for (const [k, v] of Object.entries(change)) {
    if (v === null) headers.delete(k);
    else headers.set(k, v);
  }
  const request = new Request(`http://${HOST}/explore`, { method: "POST", body });
  // Request drops forbidden header names, so the handler is given the headers a server would see.
  const seen = { headers, body: request.body } as unknown as Request;
  return { location: searchLocation(seen, "/explore", adapter.capabilities, handles), open };
};
const REFUSED = "/explore?page=invalid";

test("V12-A17: a search is answered with an address that does not hold it", async () => {
  const { location, open } = send("query=+Glass+study+&brand=&concentration=&note=&family=mock-family-bright&sort=name_desc");
  const href = await location;
  assert.match(href, /^\/explore\?family=mock-family-bright&sort=name_desc&page=[A-Za-z0-9_-]{22}$/);
  const state = await results(open(href));
  assert.equal(state.query, "Glass study");
  assert.deepEqual(state.items.map((i) => i.name.value), ["Glass study H", "Glass study G"]);
  assert.equal(await send("query=").location, "/explore");
  assert.equal(await send("query=+++&sort=name_asc").location, "/explore");
  assert.match(await send(`query=${encodeURIComponent("ก".repeat(128))}`).location, /page=.{22}$/);
});

for (const [name, body, change] of [
  ["a missing Origin", "query=a", { origin: null }],
  ["another Origin", "query=a", { origin: "http://example.test" }],
  ["the null Origin", "query=a", { origin: "null" }],
  ["an https Origin", "query=a", { origin: `https://${HOST}` }],
  ["a cross-site request", "query=a", { "sec-fetch-site": "cross-site" }],
  ["a same-site request", "query=a", { "sec-fetch-site": "same-site" }],
  ["a rebound host", "query=a", { host: "rebound.test", origin: "http://rebound.test" }],
  ["a missing content type", "query=a", { "content-type": null }],
  ["multipart content", "query=a", { "content-type": "multipart/form-data; boundary=x" }],
  ["plain text", "query=a", { "content-type": "text/plain" }],
  ["a compressed body", "query=a", { "content-encoding": "gzip" }],
  ["an over-long search", `query=${"a".repeat(129)}`, {}],
  ["a control character", "query=a%00b", {}],
  ["escapes that are not UTF-8", "query=%E0%B8", {}],
  ["no search field", "family=mock-family-bright", {}],
  ["a repeated field", "query=a&query=b", {}],
  ["an undeclared field", "query=a&q=b", {}],
  ["a page handle", "query=a&page=x", {}],
  ["a filter value that is not offered", "query=a&family=floral", {}],
  ["an order that is not offered", "query=a&sort=price", {}],
  ["an empty body", "", {}],
  ["a body over the limit", `query=a&x=${"a".repeat(8192)}`, {}],
] as const) {
  test(`V12-A17: ${name} is refused with one fixed address`, async () => {
    assert.equal(await send(body, change).location, REFUSED);
  });
}

test("V12-A17: raw bytes that are not UTF-8 are refused", async () => {
  assert.equal(await send(new Uint8Array([...new TextEncoder().encode("query="), 0xff, 0xfe])).location, REFUSED);
});
