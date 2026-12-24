/**
 * Strict validator for POST30-READ-1 results (DPT-PLAN-014 V12-A01). Closed objects, no coercion, no
 * repair. A violation names the place, never the value.
 */
import "server-only";
import {
  BUDGET, ERROR_MESSAGES, ERROR_SCHEMA, FIELD_PATHS, RESPONSE_SCHEMA,
  type CataloguePage, type CatalogueRequest, type FieldPath, type FilterKey, type Origin, type Profile, type ReadEnvelope,
  type ReaderCapabilities, type SafeError,
} from "./contract.ts";

export class ContractViolation extends Error {
  constructor(path: string, rule: string) {
    super(`${path}: ${rule}`);
    this.name = "ContractViolation";
  }
}
const fail = (path: string, rule: string): never => {
  throw new ContractViolation(path, rule);
};

type Obj = Record<string, unknown>;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const TIMESTAMP = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/;
/** NUL and other control characters, and code units that are not Unicode text. */
const FORBIDDEN_TEXT = /[\u0000-\u001f\u007f-\u009f]|\p{Surrogate}/u;

export const isUuid = (value: string) => UUID.test(value);
export const byteLength = (text: string) => new TextEncoder().encode(text).length;

const within = (text: string, [scalars, bytes]: readonly [number, number]) =>
  !FORBIDDEN_TEXT.test(text) && Array.from(text).length <= scalars && byteLength(text) <= bytes;

export const isQueryText = (value: unknown): value is string => typeof value === "string" && within(value, BUDGET.query);

/** JSON.parse keeps the last of two equal keys, so the text is scanned for duplicates, depth and size. */
export function parseStrict(text: string, maxBytes: number): unknown {
  if (byteLength(text) > maxBytes) fail("$", "too many bytes");
  let value: unknown;
  try {
    value = JSON.parse(text);
  } catch {
    fail("$", "not JSON");
  }
  // The text is valid JSON from here on, so a string followed by a colon is always a key.
  const open: (Set<string> | null)[] = [];
  let nodes = 0;
  for (const [token, , colon] of text.matchAll(/("(?:[^"\\]|\\.)*")(\s*:)?|[{}[\]]|[^\s,:"{}[\]]+/g)) {
    if (token === "}" || token === "]") {
      open.pop();
      continue;
    }
    if ((nodes += 1) > BUDGET.nodes) fail("$", "too many nodes");
    if (token === "{" || token === "[") {
      open.push(token === "{" ? new Set() : null);
      if (open.length > BUDGET.depth) fail("$", "nested too deeply");
    } else if (colon) {
      const key = JSON.parse(token.slice(0, -colon.length)) as string;
      const keys = open.at(-1);
      if (keys?.has(key)) fail("$", "duplicate key");
      keys?.add(key);
    }
  }
  return value;
}

function closed(path: string, value: unknown, keys: readonly string[]): Obj {
  if (typeof value !== "object" || value === null || Array.isArray(value)) return fail(path, "must be an object");
  const own = Object.keys(value);
  if (own.length !== keys.length || !keys.every((k) => Object.hasOwn(value, k))) fail(path, "has missing or unknown keys");
  return value as Obj;
}
const literal = (path: string, value: unknown, expected: unknown) => {
  if (value !== expected) fail(path, "has an unexpected value");
};
function text(path: string, value: unknown, limit: readonly [number, number]) {
  if (typeof value !== "string" || value.trim() === "") return fail(path, "must be non-empty text");
  if (!within(value, limit)) fail(path, "is over a limit or has forbidden characters");
}
const matches = (path: string, value: unknown, pattern: RegExp) => {
  if (typeof value !== "string" || !pattern.test(value)) fail(path, "has an invalid form");
};
const list = (path: string, value: unknown, max: number): readonly unknown[] => {
  if (!Array.isArray(value)) return fail(path, "must be a list");
  if (value.length > max) fail(path, "has too many entries");
  return value;
};
function httpsUrl(path: string, value: unknown) {
  if (typeof value !== "string" || !/^[\x21-\x7e]+$/.test(value) || value.length > BUDGET.url) return fail(path, "is not a safe URL");
  const url = URL.canParse(value) ? new URL(value) : null;
  if (url?.protocol !== "https:" || url.username || url.password) fail(path, "is not a safe URL");
}
const orNull = (value: unknown, check: () => void) => {
  if (value !== null) check();
};

function provenance(path: string, value: unknown, origin: Origin) {
  if (origin === "mock") {
    const p = closed(path, value, ["kind", "fixture_version", "authored_for"]);
    literal(`${path}.kind`, p.kind, "synthetic_fixture");
    text(`${path}.fixture_version`, p.fixture_version, BUDGET.label);
    text(`${path}.authored_for`, p.authored_for, BUDGET.label);
    return;
  }
  const p = closed(path, value, [
    "kind", "reference", "publisher", "source_url", "license_label", "license_url", "attribution", "reviewed_at", "rights_checked_at",
  ]);
  literal(`${path}.kind`, p.kind, "reviewed_selected_observation");
  matches(`${path}.reference`, p.reference, /^[A-Za-z0-9_-]{43}$/);
  text(`${path}.publisher`, p.publisher, BUDGET.name);
  orNull(p.source_url, () => httpsUrl(`${path}.source_url`, p.source_url));
  orNull(p.license_label, () => text(`${path}.license_label`, p.license_label, BUDGET.label));
  orNull(p.license_url, () => httpsUrl(`${path}.license_url`, p.license_url));
  orNull(p.attribution, () => text(`${path}.attribution`, p.attribution, BUDGET.attribution));
  matches(`${path}.reviewed_at`, p.reviewed_at, TIMESTAMP);
  matches(`${path}.rights_checked_at`, p.rights_checked_at, TIMESTAMP);
}

function named(path: string, value: unknown) {
  const n = closed(path, value, ["id", "name"]);
  matches(`${path}.id`, n.id, UUID);
  text(`${path}.name`, n.name, BUDGET.name);
}

/** Returns the number of notes, so that the caller can apply the limit over all layers. */
function field(path: string, value: unknown, expected: FieldPath, origin: Origin): number {
  const f = closed(path, value, ["path", "state", "value", "provenance", "closure"]);
  literal(`${path}.path`, f.path, expected);
  const isNotes = expected.startsWith("notes.");
  literal(`${path}.closure`, f.closure, isNotes ? "unknown" : "not_applicable");
  if (f.state === "unknown" || f.state === "unavailable") {
    literal(`${path}.value`, f.value, null);
    literal(`${path}.provenance`, f.provenance, null);
    return 0;
  }
  literal(`${path}.state`, f.state, isNotes ? "incomplete" : "usable");
  provenance(`${path}.provenance`, f.provenance, origin);
  if (isNotes) {
    const notes = list(`${path}.value`, f.value, BUDGET.layerNotes);
    notes.forEach((n, i) => named(`${path}.value[${i}]`, n));
    return notes.length;
  }
  if (expected === "name") text(`${path}.value`, f.value, BUDGET.name);
  else if (expected === "concentration") text(`${path}.value`, f.value, BUDGET.label);
  else if (expected === "brand") named(`${path}.value`, f.value);
  else if (!Number.isInteger(f.value) || (f.value as number) < 1000 || (f.value as number) > 9999) fail(`${path}.value`, "is not a year");
  return 0;
}

const requestRef = (value: unknown) => matches("$.request_ref", value, /^[A-Za-z0-9_-]{22}$/);

function safeError(value: unknown): SafeError | null {
  if (typeof value !== "object" || value === null || (value as Obj).schema !== ERROR_SCHEMA) return null;
  const e = closed("$", value, ["schema", "code", "message", "request_ref"]);
  if (typeof e.code !== "string" || !Object.hasOwn(ERROR_MESSAGES, e.code)) fail("$.code", "is not a known code");
  literal("$.message", e.message, ERROR_MESSAGES[e.code as keyof typeof ERROR_MESSAGES]);
  requestRef(e.request_ref);
  return value as SafeError;
}

/** The envelope's data, or null for the uniform `unavailable` outcome. */
function envelope(value: unknown, operation: string): unknown {
  const e = closed("$", value, ["schema", "operation", "outcome", "request_ref", "data"]);
  literal("$.schema", e.schema, RESPONSE_SCHEMA);
  literal("$.operation", e.operation, operation);
  requestRef(e.request_ref);
  if (e.outcome === "unavailable") {
    literal("$.data", e.data, null);
    return null;
  }
  literal("$.outcome", e.outcome, "ok");
  return e.data;
}

export function validateCatalogue(value: unknown, origin: Origin, pageSize: number): ReadEnvelope<"catalogue", CataloguePage> | SafeError {
  const error = safeError(value);
  if (error) return error;
  const data = envelope(value, "catalogue");
  if (data !== null) {
    const page = closed("$.data", data, ["items", "next_cursor", "has_more", "coverage"]);
    literal("$.data.coverage", page.coverage, "authorized_page_only");
    const seen = new Set<unknown>();
    const items = list("$.data.items", page.items, Math.min(pageSize, BUDGET.pageSizeMax));
    items.forEach((raw, i) => {
      const path = `$.data.items[${i}]`;
      const item = closed(path, raw, ["profile_id", "name", "brand", "concentration", "release_year"]);
      matches(`${path}.profile_id`, item.profile_id, UUID);
      if (seen.has(item.profile_id)) fail(`${path}.profile_id`, "is repeated");
      seen.add(item.profile_id);
      for (const key of ["name", "brand", "concentration", "release_year"] as const) field(`${path}.${key}`, item[key], key, origin);
      literal(`${path}.name.state`, (item.name as Obj).state, "usable");
    });
    if (page.has_more === true) {
      matches("$.data.next_cursor", page.next_cursor, /^[\x21-\x7e]{1,1024}$/);
      if (items.length === 0) fail("$.data.has_more", "follows an empty page");
    } else {
      literal("$.data.has_more", page.has_more, false);
      literal("$.data.next_cursor", page.next_cursor, null);
    }
  }
  return value as ReadEnvelope<"catalogue", CataloguePage>;
}

export function validateProfile(
  value: unknown, origin: Origin, ref: string, fields: readonly FieldPath[],
): ReadEnvelope<"profile", Profile> | SafeError {
  const error = safeError(value);
  if (error) return error;
  const data = envelope(value, "profile");
  if (data !== null) {
    const p = closed("$.data", data, ["profile_id", "fields", "matching", "data_confidence", "pairwise_evidence", "image"]);
    literal("$.data.profile_id", p.profile_id, ref);
    const got = list("$.data.fields", p.fields, FIELD_PATHS.length);
    if (got.length !== fields.length) fail("$.data.fields", "do not match the request");
    const notes = fields.reduce((sum, path, i) => sum + field(`$.data.fields[${i}]`, got[i], path, origin), 0);
    if (notes > BUDGET.allNotes) fail("$.data.fields", "have too many notes");
    const fixed = (key: string, state: string, other: string) => {
      const o = closed(`$.data.${key}`, p[key], ["state", other]);
      literal(`$.data.${key}.state`, o.state, state);
      return o[other];
    };
    literal("$.data.matching.fit", fixed("matching", "not_enabled", "fit"), null);
    literal("$.data.data_confidence.value", fixed("data_confidence", "not_evaluated", "value"), null);
    list("$.data.pairwise_evidence.items", fixed("pairwise_evidence", "not_queried", "items"), 0);
    literal("$.data.image.asset", fixed("image", "placeholder", "asset"), null);
  }
  return value as ReadEnvelope<"profile", Profile>;
}

/** Every declared bound of a request, including that it names only declared capabilities. */
export function isCatalogueRequest(r: CatalogueRequest, capabilities: ReaderCapabilities): boolean {
  return (
    isQueryText(r.query_text) &&
    Number.isInteger(r.page_size) && r.page_size >= 1 && r.page_size <= BUDGET.pageSizeMax &&
    (r.cursor === null || (r.cursor.length <= BUDGET.cursor && /^[\x21-\x7e]+$/.test(r.cursor))) &&
    capabilities.sorts.includes(r.sort) &&
    Object.entries(r.filters).every(([key, id]) => capabilities.filters[key as FilterKey]?.some((o) => o.id === id) ?? false)
  );
}

/** A non-empty subset of the paths, unique and in the fixed order. */
export const isProjection = (fields: readonly FieldPath[]) =>
  fields.length > 0 && FIELD_PATHS.filter((p) => fields.includes(p)).join() === fields.join();
