/**
 * The mock read adapter (DPT-PLAN-014 5.3): it does on this server, over synthetic records, what the
 * read service will do later. Mock-only by design; a live build excludes everything under src/mock.
 */
import "server-only";
import { randomBytes } from "node:crypto";
import { collator, fold } from "../catalogue/search.ts";
import {
  ERROR_MESSAGES, ERROR_SCHEMA, FIELD_PATHS, RESPONSE_SCHEMA,
  type CatalogueRequest, type ErrorCode, type FieldPath, type FilterKey, type Filters, type Named, type Provenance, type ReadAdapter,
  type ReaderCapabilities, type Sort,
} from "../read/contract.ts";
import { openCursor, sealCursor } from "./cursor.ts";
import { CONCENTRATIONS, dataset } from "./dataset.ts";
import type { MockDataset, MockRecord, NoteList, Scalar } from "./types.ts";
import { assertDataset } from "./validate.ts";

const requestRef = () => randomBytes(16).toString("base64url");
const answer = (operation: "catalogue" | "profile", data: unknown) =>
  JSON.stringify({ schema: RESPONSE_SCHEMA, operation, outcome: data === null ? "unavailable" : "ok", request_ref: requestRef(), data });
const refuse = (code: ErrorCode) =>
  JSON.stringify({ schema: ERROR_SCHEMA, code, message: ERROR_MESSAGES[code], request_ref: requestRef() });

const LISTS = ["top", "heart", "base", "general"] as const;
const listed = (f: NoteList) => (f.state === "incomplete" ? f.value : []);
const shown = <T>(f: Scalar<T>) => (f.state === "usable" ? f.value : null);

export function createMockAdapter(input: MockDataset = dataset, now: () => number = Date.now): ReadAdapter {
  const set = assertDataset(input);
  const brandOf = new Map(set.brands.map((b) => [b.name, b]));
  const familyOf = new Map(set.extras.map((e) => [e.profile_id, e.family.state === "known" ? e.family.value : null]));
  // READ-1: an item without a usable name is excluded before paging.
  const items = set.records.filter((r) => r.name.state === "usable");
  const noteIds = (r: MockRecord) => new Set(LISTS.flatMap((k) => listed(r[k]).map((n) => set.notes[n - 1]!.id)));
  const notesOf = new Map(items.map((r) => [r.profile_id, noteIds(r)]));

  const byLabel = (a: { label: string }, b: { label: string }) => collator.compare(a.label, b.label);
  const option = (n: Named) => ({ id: n.id, label: n.name });
  const capabilities: ReaderCapabilities = {
    sorts: ["name_asc", "name_desc", "canonical_id_asc"],
    // Only values that some listed record has: an option never leads to a certain dead end.
    filters: {
      brand: set.brands.filter((b) => items.some((r) => shown(r.brand) === b.name)).map(option).sort(byLabel),
      concentration: CONCENTRATIONS.map((c) => ({ id: c, label: c })),
      note: set.notes.filter((n) => items.some((r) => notesOf.get(r.profile_id)!.has(n.id))).map(option).sort(byLabel),
      family: set.families.map((f) => ({ id: f.id, label: f.label })),
    },
    extras: true,
  };

  const byRef = (a: MockRecord, b: MockRecord) => (a.profile_id < b.profile_id ? -1 : 1);
  const byName = (a: MockRecord, b: MockRecord) => collator.compare(shown(a.name)!, shown(b.name)!);
  const order: Record<Sort, (a: MockRecord, b: MockRecord) => number> = {
    canonical_id_asc: byRef,
    name_asc: (a, b) => byName(a, b) || byRef(a, b),
    name_desc: (a, b) => byName(b, a) || byRef(a, b),
  };
  const tests: Record<FilterKey, (r: MockRecord, id: string) => boolean> = {
    brand: (r, id) => r.brand.state === "usable" && brandOf.get(r.brand.value)?.id === id,
    concentration: (r, id) => shown(r.concentration) === id,
    note: (r, id) => notesOf.get(r.profile_id)!.has(id),
    family: (r, id) => familyOf.get(r.profile_id) === id,
  };
  const select = (query: string, filters: Filters, sort: Sort) => {
    const needle = fold(query);
    return items
      .filter(
        (r) =>
          // READ-1 search fields only: the usable name and brand.
          (needle === "" || [shown(r.name), shown(r.brand)].some((v) => v !== null && fold(v).includes(needle))) &&
          (Object.entries(filters) as [FilterKey, string][]).every(([key, id]) => tests[key](r, id)),
      )
      .sort(order[sort]);
  };

  const field = (r: MockRecord, path: FieldPath) => {
    const isNotes = path.startsWith("notes.");
    const source = isNotes ? r[path.slice(6) as (typeof LISTS)[number]] : r[path as "name" | "brand" | "concentration" | "release_year"];
    const closure = isNotes ? "unknown" : "not_applicable";
    if (source.state === "unknown" || source.state === "unavailable") return { path, state: source.state, value: null, provenance: null, closure };
    const value =
      source.state === "incomplete" ? source.value.map((n) => set.notes[n - 1]!) : path === "brand" ? brandOf.get(source.value as string)! : source.value;
    return { path, state: source.state, value, provenance: r.provenance satisfies Provenance, closure };
  };

  return {
    origin: "mock",
    capabilities,
    async catalogue(request: CatalogueRequest) {
      const found = select(request.query_text, request.filters, request.sort);
      let start = 0;
      if (request.cursor !== null) {
        const after = openCursor(request, now());
        start = after === null ? 0 : found.findIndex((r) => r.profile_id === after) + 1;
        if (start === 0) return refuse("invalid_request");
      }
      const page = found.slice(start, start + request.page_size);
      const last = page.at(-1);
      const more = last !== undefined && start + page.length < found.length;
      return answer("catalogue", {
        items: page.map((r) => ({
          profile_id: r.profile_id,
          name: field(r, "name"),
          brand: field(r, "brand"),
          concentration: field(r, "concentration"),
          release_year: field(r, "release_year"),
        })),
        next_cursor: more ? sealCursor(request, last.profile_id, now()) : null,
        has_more: more,
        coverage: "authorized_page_only",
      });
    },
    async profile(ref, fields = FIELD_PATHS) {
      const record = set.records.find((r) => r.profile_id === ref);
      return answer(
        "profile",
        record
          ? {
              profile_id: record.profile_id,
              fields: fields.map((path) => field(record, path)),
              matching: { state: "not_enabled", fit: null },
              data_confidence: { state: "not_evaluated", value: null },
              pairwise_evidence: { state: "not_queried", items: [] },
              image: { state: "placeholder", asset: null },
            }
          : null,
      );
    },
  };
}
