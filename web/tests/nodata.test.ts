/** The no-data preview (DPT-PLAN-016): its texts, its source, its composition, and WEB-01. Runs in every build. */
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import { test } from "node:test";
import { catalogueEn, catalogueTh } from "../src/i18n/catalogue-messages.ts";
import { GLOBAL_ERROR as mockGlobalError } from "../src/i18n/global-error-text.ts";
import { en as mockEn, th as mockTh } from "../src/i18n/messages.ts";
import { createMockAdapter } from "../src/mock/adapter.ts";
import { GLOBAL_ERROR } from "../src/nodata/global-error-text.ts";
import { MESSAGES } from "../src/nodata/messages.ts";
import { PROFILE_REFS } from "../src/nodata/refs.ts";
import { emptySource } from "../src/nodata/source.ts";
import { READ_1_CAPABILITIES, type ReadAdapter } from "../src/read/contract.ts";
import { createReader } from "../src/read/reader.ts";
import { catalogueState } from "../src/server/catalogue-state.ts";
import { PageHandles } from "../src/server/page-handles.ts";

const web = join(import.meta.dirname, "..");
const read = (path: string) => readFileSync(join(web, path), "utf8");
type Pair = { readonly en: string; readonly th: string };
type Approved = Pair & { readonly key: string; readonly used: boolean };
const table = JSON.parse(read("tests/nodata-approved-texts.json")) as Record<string, Approved> & { "PN-1": Pair };
const live = Object.entries(table).filter(([id]) => /^LT-\d\d$/.test(id)) as [string, Approved][];

const leaves = (value: unknown, path = ""): [string, string][] =>
  typeof value === "string" ? [[path, value]] : Object.entries(value as object).flatMap(([k, v]) => leaves(v, path ? `${path}.${k}` : k));
const own = { en: new Map(leaves(MESSAGES.en)), th: new Map(leaves(MESSAGES.th)) };
const v12 = { en: new Map(leaves({ ...mockEn, catalogue: catalogueEn })), th: new Map(leaves({ ...mockTh, catalogue: catalogueTh })) };

/** Places of the six used texts that had no key in V1.2, and of PN-1. */
const NEW_KEYS: Record<string, string> = {
  "LT-08": "home.sources", "LT-09": "home.sourcesText", "LT-11": "notes.reading", "LT-12": "notes.readingLayers",
  "LT-13": "notes.readingImpression", "LT-14": "notes.readingMissing",
};

test("U7A-02: the 37 used live texts and PN-1 are the approved ones, character by character", () => {
  assert.equal(live.length, 44);
  const used = live.filter(([, t]) => t.used);
  assert.equal(used.length, 37);
  const keys = new Set(["preview"]);
  for (const locale of ["en", "th"] as const) {
    assert.equal(own[locale].get("preview"), table["PN-1"][locale]);
    for (const [id, text] of used) {
      const key = NEW_KEYS[id] ?? text.key;
      keys.add(key);
      assert.equal(own[locale].get(key), text[locale], `${id} ${locale}`);
    }
  }
  // Every other text is the V1.2 text of the same place, word for word.
  for (const locale of ["en", "th"] as const) {
    for (const [key, text] of own[locale]) if (!keys.has(key)) assert.equal(text, v12[locale].get(key), `${key} ${locale}`);
  }
});

test("U7A-02: LT-17, the other six unused texts and every mock word are absent", () => {
  const unused = live.filter(([, t]) => !t.used);
  assert.deepEqual(unused.map(([id]) => id), ["LT-17", "LT-23", "LT-36", "LT-37", "LT-40", "LT-43", "LT-44"]);
  for (const locale of ["en", "th"] as const) {
    const all = [...own[locale].values()];
    for (const [id, text] of unused) {
      // LT-44 has the same Thai words as LT-34, which is used.
      if (id !== "LT-44" || locale === "en") assert.ok(!all.includes(text[locale]), `${id} ${locale}`);
    }
    for (const text of all) assert.doesNotMatch(text, /\bmock\b|synthetic|fictional|จำลอง|สมมติ/i);
  }
});

test("5.2: the page for a failed frame shows PN-1 first and approved texts, and the mock page is as before", () => {
  assert.deepEqual(GLOBAL_ERROR.notice, table["PN-1"]);
  assert.deepEqual(GLOBAL_ERROR.title, { en: "This page could not be shown", th: "ไม่สามารถแสดงหน้านี้ได้" });
  assert.deepEqual(GLOBAL_ERROR.text, { en: table["LT-32"]!.en, th: table["LT-32"]!.th });
  assert.equal(mockGlobalError.notice, null);
  assert.equal(mockGlobalError.title.en, "This mock could not be shown");
  const page = read("src/app/global-error.tsx");
  assert.ok(page.indexOf("notice.en") > 0 && page.indexOf("notice.en") < page.indexOf("<h1"));
  // The other failed page and the 404 take the notice from the component that this build replaces.
  for (const view of ["src/views/system.tsx", "src/views/unavailable.tsx"]) {
    const text = read(view);
    assert.ok(text.includes("<SyntheticNotice />") && text.indexOf("<SyntheticNotice />") < text.indexOf("<h1"), view);
  }
});

const state = (adapter: ReadAdapter, params: Record<string, string> = {}, handles = new PageHandles()) =>
  catalogueState(createReader(adapter), handles, "/explore", params);
const source = (catalogue: ReadAdapter["catalogue"]): ReadAdapter => ({ ...emptySource, catalogue });

test("section 4: the empty source gives a valid empty page under the rules for real data, and no record", async () => {
  assert.equal(emptySource.origin, "live");
  assert.equal(emptySource.capabilities, READ_1_CAPABILITIES);
  const reader = createReader(emptySource);
  const request = { query_text: "", page_size: 10, cursor: null, sort: "canonical_id_asc", filters: {} } as const;
  for (const query_text of ["", "anything", "น้ำหอม"]) {
    const result = await reader.catalogue({ ...request, query_text });
    assert.deepEqual(result, { outcome: "ok", data: { items: [], next_cursor: null, has_more: false, coverage: "authorized_page_only" } });
  }
  assert.deepEqual(await reader.profile("00000001-0000-4000-8000-000000000001"), { outcome: "unavailable" });
  assert.equal(PROFILE_REFS.size, 0);
});

test("5.1: empty, searched, refused and old addresses stay apart", async () => {
  const handles = new PageHandles();
  assert.equal((await state(emptySource)).kind, "empty");
  const page = handles.issue({ query: "rose", filters: {}, sort: "canonical_id_asc", cursor: null, ordinal: 1 });
  const searched = await state(emptySource, { page }, handles);
  assert.deepEqual([searched.kind, searched.query], ["no-results", "rose"]);
  const old = await state(emptySource, { page: "A".repeat(22) }, handles);
  assert.deepEqual([old.kind, old.query], ["expired", ""]);
  assert.equal((await state(emptySource, { page: "invalid" })).kind, "invalid-request");
  assert.equal((await state(emptySource, { family: "mock-family-soft", sort: "name_desc" })).kind, "empty");
});

test("U7A-07: a source that fails, answers wrongly or sends a mock value is unavailable, never empty", async () => {
  const mock = createMockAdapter();
  const empty = JSON.parse(await emptySource.catalogue({ query_text: "", page_size: 10, cursor: null, sort: "canonical_id_asc", filters: {} }));
  const changed = (change: object) => source(async () => JSON.stringify({ ...empty, ...change }));
  const broken: Record<string, ReadAdapter> = {
    throws: source(async () => { throw new Error("probe"); }),
    "no JSON": source(async () => "<html>"),
    nothing: source(async () => ""),
    "a safe error": source(async () => JSON.stringify({ schema: "post30.error.v1", code: "temporarily_unavailable", message: "Temporarily unavailable", request_ref: "r".repeat(22) })),
    "outcome unavailable": changed({ outcome: "unavailable", data: null }),
    "a missing list": changed({ data: { next_cursor: null, has_more: false, coverage: "authorized_page_only" } }),
    "more after nothing": changed({ data: { ...empty.data, has_more: true, next_cursor: "x" } }),
    "mock records": source((request) => mock.catalogue(request)),
  };
  for (const [name, adapter] of Object.entries(broken)) assert.equal((await state(adapter)).kind, "unavailable", name);
  // The view gives those states, and records that cannot exist here, the words of a failed source.
  const view = read("src/nodata/explore.tsx");
  assert.match(view, /case "unavailable":\s*case "results":\s*return <CatalogueMessage state="unavailable" title=\{c\.unavailable\} text=\{c\.unavailableText\} \/>/);
});

/** Files reached from the routes and the proxy when tsconfig.nodata.json and next.config.ts choose the modules. */
function reached(paths: Record<string, readonly string[]>, relativeAlias: Record<string, string>): Set<string> {
  const seen = new Set<string>();
  const find = (base: string) => ["", ".ts", ".tsx"].map((e) => base + e).find((p) => existsSync(p) && /\.tsx?$/.test(p));
  const visit = (file: string) => {
    const name = relative(web, file).replaceAll("\\", "/");
    if (seen.has(name)) return;
    seen.add(name);
    for (const [, spec] of readFileSync(file, "utf8").matchAll(/^(?:import|export)\s+(?!type\b)(?:[^;"']*?\sfrom\s+)?["']([^"']+)["']/gm)) {
      const target = paths[spec!]?.[0] ?? relativeAlias[spec!];
      const next = target ? join(web, target) : spec!.startsWith("@/") ? find(join(web, "src", spec!.slice(2))) : spec!.startsWith(".") ? find(join(dirname(file), spec!)) : undefined;
      if (next) visit(next);
    }
  };
  for (const lang of ["(en)", "th"]) {
    for (const page of ["layout", "page", "error", "not-found", "about/page", "explore/page", "notes/page", "perfume/[ref]/page"]) visit(join(web, `src/app/${lang}/${page}.tsx`));
  }
  for (const file of ["src/app/global-error.tsx", "src/app/global-not-found.tsx", "src/app/catalogue-search/route.ts", "src/proxy.ts"]) visit(join(web, file));
  return seen;
}

test("section 8: the preview reaches no mock module, and the other builds reach nothing of the preview", () => {
  const paths = JSON.parse(read("tsconfig.nodata.json")).compilerOptions.paths as Record<string, string[]>;
  for (const [name, [target]] of Object.entries(paths)) if (!name.includes("*")) assert.ok(existsSync(join(web, target!)), name);
  const alias = /resolveAlias: \{ "([^"]+)": "([^"]+)" \}/.exec(read("next.config.ts"))!;
  const mockOnly = /^src\/(?:mock|fixtures)\/|^src\/i18n\/(?:messages|catalogue-messages|global-error-text)\.ts$|^src\/server\/(?:catalogue|reader)\.ts$/;
  const preview = reached(paths, { [alias[1]!]: alias[2]! });
  assert.deepEqual([...preview].filter((f) => mockOnly.test(f)), []);
  assert.ok([...preview].filter((f) => f.startsWith("src/nodata/")).length >= 11);
  const usual = reached({}, {});
  assert.deepEqual([...usual].filter((f) => f.startsWith("src/nodata/")), []);
  assert.ok([...usual].some((f) => mockOnly.test(f)));
});

test("WEB-01: in the source of a list card the title comes before the placeholder", () => {
  const card = read("src/components/catalogue-entry.tsx");
  const link = card.slice(card.indexOf("<Link"), card.indexOf("</Link>"));
  assert.ok(link.indexOf("<h3") > 0 && link.indexOf("<h3") < link.indexOf("<ImagePlaceholder"));
});
