import assert from "node:assert/strict";
import { test } from "node:test";
import { catalogueHref } from "../src/catalogue/href.ts";
import { clipQuery, filterNotes, matchesText } from "../src/catalogue/search.ts";
import { fixtures } from "../src/fixtures/data.ts";
import { buildCatalogue } from "../src/fixtures/view-model.ts";

// Record search, filters, order and addresses moved to the server in V1.2 (C12-02, C12-05, C12-06):
// their tests are in mock-catalogue.test.ts and catalogue-state.test.ts.
const view = buildCatalogue(fixtures);

test("HTML-looking and regex-looking text is literal", () => {
  for (const q of ["<script>alert(1)</script>", ".*", "(", "[a-z]", "\\"]) assert.deepEqual(filterNotes(view.notes, q, null), [], q);
  assert.equal(matchesText(".*", ["a.*b"]), true);
});

test("the query limit is 120 code points, not UTF-16 units", () => {
  assert.equal(Array.from(clipQuery("🜁".repeat(130))).length, 120);
  assert.equal(clipQuery("a".repeat(120)).length, 120);
  assert.equal(clipQuery("a".repeat(121)).length, 120);
  assert.equal(matchesText("a".repeat(121), ["a".repeat(120)]), true);
});

test("catalogue links carry ids, the order and a handle only", () => {
  assert.equal(catalogueHref("/explore"), "/explore");
  assert.equal(catalogueHref("/th/explore", { sort: "name_desc", family: "f", note: "n" }, "h"), "/th/explore?note=n&family=f&sort=name_desc&page=h");
  assert.equal(catalogueHref("/explore", { concentration: "Eau de Parfum" }), "/explore?concentration=Eau+de+Parfum");
});

test("note search covers labels and descriptors", () => {
  assert.deepEqual(filterNotes(view.notes, "ink", null).map((n) => n.label), ["Ondrith"]);
  assert.deepEqual(filterNotes(view.notes, "", "mock-family-soft").map((n) => n.label), ["Oskane", "Sendrel"]);
  assert.deepEqual(filterNotes(view.notes, "zzz", null), []);
});
