/** Validator for the synthetic dataset V2: truthfulness rules and required state coverage (DPT-PLAN-014 section 7). */
import "server-only";
import { UNSAFE } from "../fixtures/validate.ts";
import { hasThai } from "../i18n/locale.ts";
import { BUDGET } from "../read/contract.ts";
import { CONCENTRATIONS } from "./dataset.ts";
import { REAL_HOUSES } from "./denylist.ts";
import { LISTED_RECORDS, PROFILE_REFS } from "./refs.ts";
import type { MockDataset, MockRecord } from "./types.ts";

const RECORD_KEYS = [
  "profile_id", "name", "brand", "concentration", "release_year", "top", "heart", "base", "general", "synthetic", "rights", "provenance",
];
const LISTS = ["top", "heart", "base", "general"] as const;
const SCALARS = ["name", "brand", "concentration", "release_year"] as const;

const foldName = (text: string) => text.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu, " ").trim();
/** Latin names match whole words. Thai has no spaces between words, so any occurrence counts. */
export const deniedHouse = (text: string) =>
  REAL_HOUSES.find((house) => (hasThai(house) ? foldName(text).includes(foldName(house)) : ` ${foldName(text)} `.includes(` ${foldName(house)} `)));

export function validateDataset(set: MockDataset): string[] {
  const errors: string[] = [];
  const fail = (path: string, rule: string) => void errors.push(`${path}: ${rule}`);
  const exactKeys = (path: string, value: object, keys: readonly string[]) => {
    for (const k of Object.keys(value)) if (!keys.includes(k)) fail(path, `field "${k}" is not allowed`);
    for (const k of keys) if (!(k in value)) fail(path, `field "${k}" is missing`);
  };
  const label = (path: string, text: string, max: number) => {
    if (typeof text !== "string" || text.trim() === "") return fail(path, "must be non-empty text");
    if (Array.from(text).length > max) fail(path, `exceeds ${max} characters`);
    if (UNSAFE.test(text)) fail(path, "contains markup or a URL");
    if (deniedHouse(text)) fail(path, "contains the name of a real house");
  };
  const unique = (path: string, values: readonly unknown[]) => {
    if (new Set(values).size !== values.length) fail(path, "has duplicates");
  };

  for (const key of ["brands", "notes", "families"] as const) {
    unique(key, set[key].map((x) => x.id));
    set[key].forEach((x, i) => label(`${key}[${i}]`, "name" in x ? x.name : x.label, BUDGET.label[0]));
  }
  set.brands.forEach((b, i) => {
    if (!/\bmock\b|จำลอง/i.test(b.name)) fail(`brands[${i}]`, "must be visibly mock");
  });
  const brands = new Set(set.brands.map((b) => b.name));
  const families = new Set(set.families.map((f) => f.id));

  const listed = set.records.filter((r) => r.name.state === "usable");
  if (listed.length !== LISTED_RECORDS) fail("records", `must list exactly ${LISTED_RECORDS}`);
  const refs = set.records.map((r) => r.profile_id);
  unique("records", refs);
  if (refs.length !== PROFILE_REFS.size || !refs.every((r) => PROFILE_REFS.has(r))) fail("records", "must match the known references");
  if (set.extras.map((e) => e.profile_id).join() !== refs.join()) fail("extras", "must match the records");

  set.records.forEach((r, i) => {
    const p = `records[${i}]`;
    exactKeys(p, r, RECORD_KEYS);
    if (r.synthetic !== true) fail(p, "synthetic must be literal true");
    if (r.rights !== "project_owned_synthetic") fail(p, "rights must be project_owned_synthetic");
    exactKeys(`${p}.provenance`, r.provenance ?? {}, ["kind", "fixture_version", "authored_for"]);
    if (r.provenance?.kind !== "synthetic_fixture") fail(p, "provenance must be synthetic_fixture");
    for (const key of [...SCALARS, ...LISTS]) {
      const f = r[key];
      const value = f?.state === "usable" || f?.state === "incomplete";
      if (!f || !["usable", "incomplete", "unknown", "unavailable"].includes(f.state)) fail(`${p}.${key}`, "has an unknown state");
      else exactKeys(`${p}.${key}`, f, value ? ["state", "value"] : ["state"]);
    }
    if (r.name.state === "usable") {
      label(`${p}.name`, r.name.value, BUDGET.name[0]);
      if (!/\bstudy\b|แบบศึกษา/i.test(r.name.value)) fail(`${p}.name`, "must be visibly a study");
    }
    if (r.brand.state === "usable" && !brands.has(r.brand.value)) fail(`${p}.brand`, "is not a listed brand");
    if (r.concentration.state === "usable" && !(CONCENTRATIONS as readonly string[]).includes(r.concentration.value)) {
      fail(`${p}.concentration`, "is not a generic term");
    }
    if (r.release_year.state === "usable" && !(Number.isInteger(r.release_year.value) && r.release_year.value >= 1000 && r.release_year.value <= 9999)) {
      fail(`${p}.release_year`, "is not a year");
    }
    for (const key of LISTS) {
      const f = r[key];
      if (f.state !== "incomplete") continue;
      unique(`${p}.${key}`, f.value);
      if (!f.value.every((n) => set.notes[n - 1])) fail(`${p}.${key}`, "names an unknown note");
    }
  });
  set.extras.forEach((e, i) => {
    exactKeys(`extras[${i}]`, e, ["profile_id", "family", "accords"]);
    if (e.family.state === "known" && !families.has(e.family.value)) fail(`extras[${i}].family`, "is unknown");
  });

  const some = (rule: string, check: (r: MockRecord) => boolean) => {
    if (!listed.some(check)) fail("coverage", rule);
  };
  for (const key of ["brand", "concentration", "release_year"] as const) {
    for (const state of ["usable", "unknown", "unavailable"]) {
      some(`needs ${key} ${state}`, (r) => r[key].state === state);
    }
  }
  for (const state of ["incomplete", "unknown", "unavailable"]) some(`needs a note list ${state}`, (r) => LISTS.some((k) => r[k].state === state));
  some("needs a record with every note list unknown", (r) => LISTS.every((k) => r[k].state === "unknown"));
  some("needs a record with only general notes", (r) =>
    r.general.state === "incomplete" && r.general.value.length > 0 && LISTS.slice(0, 3).every((k) => r[k].state === "unknown"));
  some("needs an incomplete and empty top list", (r) => r.top.state === "incomplete" && r.top.value.length === 0);
  some("needs a Thai name", (r) => r.name.state === "usable" && hasThai(r.name.value));
  some("needs a Thai brand", (r) => r.brand.state === "usable" && hasThai(r.brand.value));
  some("needs a name of maximum length", (r) => r.name.state === "usable" && Array.from(r.name.value).length === BUDGET.name[0]);
  if (!set.records.some((r) => r.name.state !== "usable")) fail("coverage", "needs a record without a usable name");
  return errors;
}

export function assertDataset(set: MockDataset): MockDataset {
  const errors = validateDataset(set);
  if (errors.length) throw new Error(`Synthetic dataset rejected:\n- ${errors.join("\n- ")}`);
  return set;
}
