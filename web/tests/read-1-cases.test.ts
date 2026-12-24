/**
 * Shared READ-1 test cases (DPT-PLAN-017 r3, IMP-READ-01). The files in read-1-cases/ are read here and by
 * the future read service (U06). This test checks the files and what the unchanged website makes of them.
 */
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join, relative } from "node:path";
import { test } from "node:test";
import { matchesText } from "../src/catalogue/search.ts";
import { deniedHouse } from "../src/mock/validate.ts";
import { FIELD_PATHS, READ_1_CAPABILITIES, type CatalogueRequest, type FieldPath, type ReadAdapter } from "../src/read/contract.ts";
import { createReader } from "../src/read/reader.ts";
import { catalogueState } from "../src/server/catalogue-state.ts";
import { PageHandles } from "../src/server/page-handles.ts";

type ListRequest = CatalogueRequest & { readonly schema: string };
type DetailRequest = { readonly schema: string; readonly profile_id: string; readonly projection_fields: readonly FieldPath[] };
type AnswerCase = {
  no: string; title: string; origin: string; file: string; bytes: number; sha256: string; basis: string; place: string;
  contract: string; additional_rule: string | null; website: string; service_duty?: string;
} & ({ operation: "catalogue"; request: ListRequest } | { operation: "profile"; request: DetailRequest });
type CatalogueRecord = { no: number; id: string; name: string | null; brand: string | null; state: string };
type Step = {
  request: ListRequest | DetailRequest; cursor_from_step: number | null; wait_seconds: number; request_id_is: string | null;
  expect: { outcome: string; records: number[]; has_more: boolean | null };
};
type BehaviourCase = {
  no: string; title: string; kind: string; released: string; basis: string; place: string; answer: string | null; rule: string | null; steps: Step[];
};
type Folder = { readonly files: Map<string, Buffer>; readonly answers: AnswerCase[]; readonly records: CatalogueRecord[]; readonly behaviour: BehaviourCase[] };

const root = join(import.meta.dirname, "read-1-cases");

function open(files: Map<string, Buffer>): Folder {
  const json = (name: string) => JSON.parse(files.get(name)?.toString("utf8") ?? "{}") as Record<string, never[]>;
  const [list, catalogue] = [json("cases.json"), json("catalogue.json")];
  return { files, answers: list.cases ?? [], records: catalogue.records ?? [], behaviour: catalogue.cases ?? [] };
}
const onDisk = () =>
  new Map(
    (existsSync(root) ? readdirSync(root, { recursive: true, withFileTypes: true }) : [])
      .filter((f) => f.isFile())
      .map((f) => join(f.parentPath, f.name))
      .map((f) => [relative(root, f).replaceAll("\\", "/"), readFileSync(f)] as const),
  );
const folder = open(onDisk());

const numbers = (letter: string, count: number) => Array.from({ length: count }, (_, i) => `${letter}-${String(i + 1).padStart(2, "0")}`);
const ANSWERS = [["C", 10], ["P", 8], ["E", 11], ["X", 24], ["Y", 11], ["D", 5], ["S", 1]] as const;
const ADDITIONAL = ["X-15", "X-16", "X-17", "X-18"];
const NOT_TESTED = ["B-01", "B-02", "B-03", "B-10", "B-11", "B-12"];
const LIST_KEYS = ["schema", "query_text", "filters", "page_size", "cursor", "sort"];
const DETAIL_KEYS = ["schema", "profile_id", "projection_fields"];
const ids = (cases: readonly { no: string }[]) => cases.map((c) => c.no);
const sameKeys = (value: object, keys: readonly string[]) => Object.keys(value).sort().join() === [...keys].sort().join();
const answer = (from: Folder, no: string) => {
  const found = from.answers.find((c) => c.no === no);
  assert.ok(found, `${no} is not in cases.json`);
  return found;
};
/** Fatal decoding: broken UTF-8 in a file is an error of the set, never a replacement character. */
const textOf = (from: Folder, c: AnswerCase) => new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(from.files.get(c.file));

function requestProblem(request: object, operation: "catalogue" | "profile"): string | null {
  const [keys, schema] = operation === "catalogue" ? [LIST_KEYS, "post30.catalogue.request.v1"] : [DETAIL_KEYS, "post30.profile.request.v1"];
  if (!sameKeys(request, keys)) return "the request does not have exactly the keys of READ-1";
  return (request as { schema: string }).schema === schema ? null : "the request has another schema";
}

/** T17-01: what is wrong with the files and the list, without asking the website. */
function fileProblems(from: Folder): string[] {
  const problems: string[] = [];
  const listed = new Set(["README.md", "cases.json", "catalogue.json", ...from.answers.map((c) => c.file)]);
  for (const name of from.files.keys()) if (!listed.has(name)) problems.push(`${name}: not listed`);
  for (const name of listed) if (!from.files.has(name)) problems.push(`${name}: missing`);
  if (new Set(from.answers.map((c) => c.file)).size !== from.answers.length) problems.push("a file is listed twice");
  for (const c of from.answers) {
    const bytes = from.files.get(c.file);
    const keys = ["no", "title", "operation", "origin", "request", "file", "bytes", "sha256", "basis", "place", "contract", "additional_rule", "website"];
    if (!sameKeys(c, c.no === "S-01" ? [...keys, "service_duty"] : keys)) problems.push(`${c.no}: missing or unknown keys`);
    const request = requestProblem(c.request, c.operation);
    if (request) problems.push(`${c.no}: ${request}`);
    if (c.origin !== "live") problems.push(`${c.no}: another origin`);
    if (!["R", "F", "Z"].includes(c.basis) || !c.place || !c.title) problems.push(`${c.no}: no basis, place or title`);
    if (bytes && bytes.length !== c.bytes) problems.push(`${c.no}: another size`);
    if (bytes && createHash("sha256").update(bytes).digest("hex") !== c.sha256) problems.push(`${c.no}: another hash`);
  }
  return problems;
}

/** T17-02: the unchanged reader, behind an adapter that answers with the recorded bytes and nothing else. */
async function publicResult(from: Folder, c: AnswerCase): Promise<string> {
  const text = textOf(from, c);
  const asked: unknown[] = [];
  const answering = (request: unknown) => {
    asked.push(request);
    return Promise.resolve(text);
  };
  const adapter: ReadAdapter = {
    origin: "live",
    capabilities: READ_1_CAPABILITIES,
    catalogue: answering,
    profile: (profile_id, projection_fields) => answering({ profile_id, projection_fields }),
  };
  const reader = createReader(adapter);
  const { schema, ...request } = c.request;
  const result = c.operation === "catalogue"
    ? await reader.catalogue(request as CatalogueRequest)
    : await reader.profile(c.request.profile_id, c.request.projection_fields);
  // Otherwise the website could have refused the request, and the answer would never have been read.
  assert.deepEqual(asked, [request], `${c.no}: the listed request (${schema}) must reach the adapter once`);
  return result.outcome;
}
async function resultProblems(from: Folder): Promise<string[]> {
  const problems: string[] = [];
  for (const c of from.answers) {
    const result = await publicResult(from, c);
    if (result !== c.website) problems.push(`${c.no}: listed ${c.website}, the website gives ${result}`);
  }
  return problems;
}

test("T17-01: 70 answers and 12 behaviour cases, every file listed once with its size and hash", () => {
  assert.deepEqual(ids(folder.answers), ANSWERS.flatMap(([letter, count]) => numbers(letter, count)));
  assert.deepEqual(ids(folder.behaviour), numbers("B", 12));
  assert.deepEqual(fileProblems(folder), []);
});

test("T17-01: the three size limits are met exactly, and Thai text separates bytes from characters", () => {
  const sizes = { "C-08": 65_536, "X-03": 65_537, "P-08": 131_072, "Y-11": 131_073, "E-11": 512, "D-05": 513 };
  for (const [no, bytes] of Object.entries(sizes)) assert.equal(folder.files.get(answer(folder, no).file)?.length, bytes, no);
  // Counted in characters, the two answers that are one byte too large would still fit.
  for (const [no, limit] of [["X-03", 65_536], ["Y-11", 131_072]] as const) assert.ok(Array.from(textOf(folder, answer(folder, no))).length < limit, no);
});

test("T17-02: the unchanged reader gives the listed public result for all 70 answers", async () => {
  assert.equal(folder.answers.length, 70);
  assert.deepEqual(await resultProblems(folder), []);
});

test("T17-03: contract, additional rule and website result stay apart", () => {
  const having = (check: (c: AnswerCase) => boolean) => ids(folder.answers.filter(check));
  const refusedByContract = [...numbers("X", 24), ...numbers("Y", 11), ...numbers("D", 5), "E-09", "E-10"].filter((no) => !ADDITIONAL.includes(no));
  assert.deepEqual(having((c) => c.contract === "refuse").sort(), refusedByContract.sort());
  assert.deepEqual(having((c) => c.contract === "not_stated"), ADDITIONAL);
  assert.deepEqual(having((c) => c.additional_rule === "refuse"), ADDITIONAL);
  assert.deepEqual(having((c) => c.basis === "Z"), ADDITIONAL);
  assert.ok(folder.answers.every((c) => ["accept", "refuse", "not_stated"].includes(c.contract) && [null, "refuse"].includes(c.additional_rule)));
});

test("T17-03: D-01 to D-05 are accepted by the website today although the contract refuses them; S-01 is no difference", async () => {
  // An answer that the contract refuses and the website does not turn into a failure is a difference.
  const differences = [];
  for (const c of folder.answers) if (c.contract === "refuse" && (await publicResult(folder, c)) !== "temporarily_unavailable") differences.push(c.no);
  assert.deepEqual(differences, numbers("D", 5));
  const duty = answer(folder, "S-01");
  assert.deepEqual([duty.contract, duty.website], ["accept", "ok"]);
  assert.match(duty.service_duty ?? "", /licence notice or a credit.*unavailable/);
});

test("T17-04: Text. The website's own comparison finds exactly the listed records of B-04 to B-09; whether a service searches notes is NOT TESTED HERE", () => {
  const cases = folder.behaviour.filter((c) => c.kind === "text");
  assert.deepEqual(ids(cases), numbers("B", 9).slice(3));
  const listed = folder.records.filter((r) => r.state === "listed");
  assert.equal(listed.length, 22);
  for (const c of cases) {
    for (const step of c.steps) {
      const query = (step.request as ListRequest).query_text;
      assert.deepEqual(listed.filter((r) => matchesText(query, [r.name, r.brand])).map((r) => r.no), step.expect.records, `${c.no} ${query}`);
    }
  }
  // B-08 means something only while the stored names keep their other Unicode form.
  for (const no of [10, 12, 22]) assert.notEqual(folder.records[no - 1]!.name, folder.records[no - 1]!.name!.normalize("NFKC"), `record ${no}`);
  const found = Object.fromEntries(cases.flatMap((c) => c.steps.map((s) => [(s.request as ListRequest).query_text, s.expect.records])));
  // Written out from the plan, section 6, so that the file cannot change the expectation by itself.
  assert.deepEqual(found, {
    LANTERN: [1, 2, 3, 13, 14, 15], "house north": [1, 4, 7, 10, 13, 16, 19, 22], "โคมไฟ": [8, 20], "%": [6, 18], _: [7, 19],
    "café": [10, 22], wide: [12], "Example note": [], zzz: [], ".*": [],
  });
  // The records have no notes, so an empty result for "Example note" says nothing about a search in notes.
  assert.ok(folder.records.every((r) => sameKeys(r, ["no", "id", "name", "brand", "state"])));
  assert.match(cases.find((c) => c.no === "B-09")!.rule ?? "", /notes is not tested here.*U06/);
});

test("T17-05: States. Four answers lead to four page states; a missing record is the public result `unavailable`", async () => {
  const kinds: string[] = [];
  for (const no of ["C-01", "C-10", "E-03", "E-07"]) {
    const c = answer(folder, no);
    assert.equal(c.operation, "catalogue");
    const { query_text: query, cursor, filters, sort } = c.request as ListRequest;
    const asked: CatalogueRequest[] = [];
    const reader = createReader({
      origin: "live",
      capabilities: READ_1_CAPABILITIES,
      catalogue: async (request) => (asked.push(request), textOf(folder, c)),
      profile: () => assert.fail("a list asks for no record"),
    });
    const handles = new PageHandles(() => 0);
    const page = query === "" && cursor === null ? {} : { page: handles.issue({ query, cursor, filters, sort, ordinal: cursor === null ? 1 : 2 }) };
    kinds.push((await catalogueState(reader, handles, "/explore", page)).kind);
    const { schema, ...request } = c.request;
    assert.deepEqual(asked, [request], `${no} (${schema})`);
  }
  assert.deepEqual(kinds, ["empty", "no-results", "expired", "unavailable"]);
  for (const no of ["E-02", "P-07"]) {
    assert.equal(answer(folder, no).operation, "profile");
    assert.equal(await publicResult(folder, answer(folder, no)), "unavailable");
  }
});

test("T17-06: Counter-test. One changed byte, one wrong expectation and one unlisted file are each found", async () => {
  const changed = new Map(folder.files);
  const { file } = answer(folder, "C-02");
  const bytes = Buffer.from(folder.files.get(file)!);
  bytes[bytes.length - 1]! ^= 1;
  assert.deepEqual(fileProblems(open(changed.set(file, bytes))), ["C-02: another hash"]);

  const wrong = { ...folder, answers: folder.answers.map((c) => (c.no === "X-15" ? { ...c, website: "ok" } : c)) };
  assert.deepEqual(await resultProblems(wrong), ["X-15: listed ok, the website gives temporarily_unavailable"]);

  assert.deepEqual(fileProblems(open(new Map(folder.files).set("answers/Z-99.json", Buffer.from("{}")))), ["answers/Z-99.json: not listed"]);
  const missing = new Map(folder.files);
  missing.delete(file);
  assert.deepEqual(fileProblems(open(missing)), [`${file}: missing`]);
});

test("T17-07: invented data only. No real house, and no address outside example.test", () => {
  assert.equal(folder.files.size, 73);
  let addresses = 0;
  for (const [name, bytes] of folder.files) {
    const text = bytes.toString("utf8");
    assert.equal(deniedHouse(text), undefined, name);
    assert.doesNotMatch(text, /\bwww\.|\b(?:ftp|file|data|javascript|mailto):|[\w.]@[\w-]+\.\w/i, name);
    for (const [, host] of text.matchAll(/\bhttps?:\/*([^/"\s)`]*)/gi)) {
      addresses += 1;
      assert.equal(host, "example.test", name);
    }
  }
  assert.ok(addresses > 100);
  for (const r of folder.records) assert.match(r.id, /^00000000-0000-4000-8000-\d{12}$/);
  for (const c of folder.answers) for (const [id] of textOf(folder, c).matchAll(/\b[0-9a-f]{8}-[0-9a-f-]{27}\b/g)) assert.match(id, /^00000000-0000-4000-8000-/, c.no);
});

test("T17-11: Complete. B-01, B-02, B-03, B-10, B-11 and B-12 are whole; their BEHAVIOUR IS NOT TESTED HERE and belongs to U06", () => {
  assert.deepEqual(ids(folder.behaviour.filter((c) => c.kind === "complete")), NOT_TESTED);
  const { records } = folder;
  assert.deepEqual(records.map((r) => r.no), Array.from({ length: 24 }, (_, i) => i + 1));
  assert.deepEqual(records.filter((r) => r.state !== "listed").map((r) => [r.no, r.state]), [[23, "no_usable_name"], [24, "hidden"]]);
  assert.deepEqual(records.filter((r) => r.name === null).map((r) => r.no), [23]);
  assert.deepEqual(records.filter((r) => r.brand === null).map((r) => r.no), [5]);
  const listed = records.filter((r) => r.state === "listed").map((r) => r.no);
  for (const c of folder.behaviour) {
    assert.ok(sameKeys(c, ["no", "title", "kind", "released", "basis", "place", "answer", "rule", "steps"]), c.no);
    assert.ok(c.title && c.basis && c.place && c.steps.length > 0 && ["all", "none"].includes(c.released), c.no);
    if (c.answer !== null) answer(folder, c.answer);
    c.steps.forEach((s, i) => {
      const at = `${c.no}, step ${i + 1}`;
      assert.ok(sameKeys(s, ["request", "cursor_from_step", "wait_seconds", "request_id_is", "expect"]) && sameKeys(s.expect, ["outcome", "records", "has_more"]), at);
      const detail = "profile_id" in s.request;
      assert.equal(requestProblem(s.request, detail ? "profile" : "catalogue"), null, at);
      assert.ok(s.cursor_from_step === null || (s.cursor_from_step >= 1 && s.cursor_from_step <= i && c.steps[s.cursor_from_step - 1]!.expect.has_more === true), at);
      // Only expected records must exist, and they are listed ones, in the only order there is.
      assert.ok(s.expect.records.every((no) => listed.includes(no)), at);
      assert.deepEqual(s.expect.records, [...new Set(s.expect.records)].sort((a, b) => a - b), at);
      // An id that is hidden, absent or malformed on purpose is marked, and the mark is true.
      if (!detail) return assert.equal(s.request_id_is, null, at);
      const id = (s.request as DetailRequest).profile_id;
      const known = records.find((r) => r.id === id);
      const wellFormed = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/.test(id);
      assert.equal(s.request_id_is, !wellFormed ? "malformed" : known ? known.state : "absent", at);
      assert.deepEqual((s.request as DetailRequest).projection_fields, FIELD_PATHS, at);
    });
  }
  assert.deepEqual(folder.behaviour.find((c) => c.no === "B-11")!.steps.map((s) => s.request_id_is), ["hidden", "absent", "malformed"]);
  // B-10: two scenarios with a token each. A shared token would already be too old for the second one.
  const tokens = folder.behaviour.find((c) => c.no === "B-10")!;
  assert.deepEqual(tokens.steps.map((s) => [(s.request as ListRequest).query_text, s.cursor_from_step, s.wait_seconds, s.expect.outcome]), [
    ["", null, 0, "ok"], ["", 1, 61, "invalid_request"],
    ["", null, 0, "ok"], ["lantern", 3, 0, "invalid_request"],
  ]);
  assert.match(tokens.rule ?? "", /own token/);
  const pages = (no: string) => folder.behaviour.find((c) => c.no === no)!.steps.map((s) => [s.expect.records.length, s.expect.has_more]);
  assert.deepEqual(pages("B-01"), [[10, true], [10, true], [2, false]]);
  assert.deepEqual(pages("B-02"), [[11, true], [11, false]]);
  for (const no of ["B-01", "B-02", "B-12"]) assert.deepEqual(folder.behaviour.find((c) => c.no === no)!.steps.flatMap((s) => s.expect.records), listed, no);
});
