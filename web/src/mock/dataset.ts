/**
 * Synthetic fixture dataset V2 (DPT-PLAN-014 section 7). Every name, brand, note, year and relationship
 * is invented for this mock. No record describes a real fragrance, house, ingredient, price or review.
 *
 * Records 1 to 12 are the V1.1 studies with their names, notes, families and accords. They never had a
 * concentration or a release year, so both stay unknown. Records 13 to 48 are new. Record 49 has no
 * usable name and is therefore never listed.
 */
import "server-only";
import { fixtures } from "../fixtures/data.ts";
import type { Field as V1Field } from "../fixtures/types.ts";
import { mockRef, recordRefOf } from "./refs.ts";
import type { ExtraField, MockDataset, MockExtras, MockRecord, NoteList, Scalar } from "./types.ts";

export const FIXTURE_VERSION = "2.0.0";
const mark = {
  synthetic: true,
  rights: "project_owned_synthetic",
  provenance: { kind: "synthetic_fixture", fixture_version: FIXTURE_VERSION, authored_for: "IMP-WEB-03" },
} as const;

/** Not recorded, and not available. Two different answers. */
const U = { state: "unknown" } as const;
const X = { state: "unavailable" } as const;
type Gap = typeof U | typeof X;
const isGap = (v: unknown): v is Gap => v === U || v === X;
const scalar = <T,>(v: T | Gap): Scalar<T> => (isGap(v) ? v : { state: "usable", value: v });
const notes = (v: readonly number[] | Gap): NoteList => (isGap(v) ? v : { state: "incomplete", value: v });

const EDP = "Eau de Parfum";
const EDT = "Eau de Toilette";
const EXT = "Extrait";
const COL = "Cologne";
export const CONCENTRATIONS = [EDP, EDT, EXT, COL] as const;

const BRANDS = [
  "DoomParfum mock atelier",
  "Vellorne Mock House",
  "Quarrow Mock Works",
  "Isenmere Mock Atelier",
  "Tolvane Mock Studio",
  "สำนักจำลองหมึกฟ้า",
] as const;
const [, VEL, QUA, ISE, TOL, THA] = BRANDS;

const NEW_NOTES = [
  "Aldrime", "Brennick", "Corvane", "Dunmarel", "Elspar", "Fennoch", "Galdrine",
  "Jorvend", "Kessaly", "Nethric", "Parrowmil", "Relquin", "Tessiven", "Umbrick",
] as const;
/** The V1.1 notes keep numbers 1 to 9; the new ones follow. */
const FIRST_NEW_NOTE = fixtures.notes.length + 1;

const NEW_FAMILIES = [
  { id: "mock-family-drift", label: "Drift study" },
  { id: "mock-family-ember", label: "Ember study" },
  { id: "mock-family-hollow", label: "Hollow study" },
] as const;
const [DRIFT, EMBER, HOLLOW] = NEW_FAMILIES.map((f) => f.id) as [string, string, string];

/** Exactly 256 characters: the longest name the read contract allows. */
export const LONGEST_NAME =
  "The very long shelf label study, written out in full so that one record in this mock carries the longest name the read contract allows, and that wrapping, zoom and larger text are checked against a title that nobody would choose for anything they had made.";

type List = readonly number[] | Gap;
type Row = readonly [
  name: string | Gap, brand: string | Gap, concentration: string | Gap, year: number | Gap,
  top: List, heart: List, base: List, general: List, family: string | Gap, accords: readonly number[] | Gap,
];

// New notes only (10 to 23), so the Notes page counts of the V1.1 notes stay true for their filters.
const ROWS: readonly Row[] = [
  ["Night ledger study", VEL, EDP, 2016, [10, 12], [14, 17], [22, 13], U, HOLLOW, [3]],
  ["Harbour chalk study", QUA, EDT, 2009, [11], [15, 10], [20], [19], DRIFT, [4]],
  ["Second thread study", ISE, EDP, 2021, [16, 11], [18], [21, 13], U, EMBER, [2]],
  ["Unlit lantern study", TOL, EXT, 2013, [12], [22], [13, 22], U, HOLLOW, [3, 1]],
  ["Rain on canvas study", VEL, EDT, 2018, [10, 19], [15], [20, 14], [11], DRIFT, [4, 2]],
  ["Folded map study", QUA, EDP, U, [16], [17, 18], U, U, EMBER, U],
  ["Quiet staircase study", ISE, U, 2004, [14], U, [21], U, HOLLOW, [1]],
  ["Copper string study", TOL, EDP, 2019, [18, 23], [12], [22], U, EMBER, [3]],
  ["Winter index study", VEL, EXT, 2022, [10], [14, 20], [13, 21], U, HOLLOW, [1, 3]],
  ["Blue margin study", THA, EDT, 2015, [19, 10], [11], [15], U, DRIFT, [4]],
  ["Open window study", QUA, COL, 1998, [10, 11, 19], [], [15], U, DRIFT, [2]],
  ["Salted paper study", ISE, EDT, 2011, [11, 16], [19], [20], [15], DRIFT, U],
  ["Long corridor study", TOL, EDP, 2007, U, U, U, [14, 21, 22], HOLLOW, [3]],
  ["Borrowed umbrella study", VEL, EDT, 2020, [15], [10, 17], [20], U, DRIFT, [1]],
  ["Half moon ruler study", QUA, EDP, 2017, [16, 18], [12, 17], [13], U, EMBER, [2, 3]],
  ["Attic light study", THA, EDP, 2012, [23], [18, 14], [21, 22], U, EMBER, [1]],
  ["Cold spoon study", ISE, COL, 2023, [10, 23], [19], [], U, DRIFT, [4]],
  ["Velvet rope study", TOL, EXT, 2014, [12, 17], [22], [13, 21, 22], U, HOLLOW, [3]],
  ["Empty theatre study", U, U, U, U, U, U, U, U, U],
  ["Tin whistle study", QUA, EDT, 2006, [23, 11], [16], [15], U, EMBER, [4]],
  ["River stair study", ISE, EDT, 2010, [19], [15, 11], [20, 14], U, DRIFT, [2]],
  ["Loose button study", TOL, COL, 2001, [16], [18], X, U, EMBER, U],
  ["Pale envelope study", VEL, EDP, 2024, [11, 17], [10], [21], [16], DRIFT, [1, 2]],
  ["Morning tram study", THA, EDT, 2018, [23, 19], [12], [13], U, EMBER, [4]],
  ["Sunken courtyard study", QUA, EDP, 2013, [15, 10], [20, 14], [22], U, HOLLOW, [3]],
  ["Last carriage study", ISE, EXT, 1995, [12], [17, 22], [13, 21], U, HOLLOW, [3, 1]],
  ["Kettle steam study", TOL, X, X, [19, 10], [18], [20], U, DRIFT, [4]],
  ["Plain gesso study", X, EDP, 2016, [11], [16], [21], U, U, [1]],
  ["Ash pencil study", VEL, EDP, 2008, [14, 12], [22, 17], [13], U, HOLLOW, [3]],
  ["Worn compass study", QUA, EXT, 2019, [18], [23, 12], [22, 13], [21], EMBER, [2]],
  ["Yellow thread study", ISE, EDT, 2022, [16, 23], [18, 11], [15], U, EMBER, [2, 4]],
  ["Zinc roof study", TOL, COL, 2003, X, X, X, X, U, U],
  ["แบบศึกษาหมึกน้ำเงิน", THA, EDP, 2020, [12, 10], [14], [22, 21], U, HOLLOW, [3]],
  ["แบบศึกษาหน้าต่างบานเก่า", THA, EDT, 2017, [19], [11, 15], [20], [10], DRIFT, [1]],
  [LONGEST_NAME, QUA, EDP, 2005, [17], [16, 18], [13], U, EMBER, [1]],
  // The same name as record 15 from another brand: the order then depends on the reference alone.
  ["Second thread study", TOL, EDT, 2012, [18], [16], [21], U, EMBER, [2]],
  // Not listed: no usable name.
  [X, VEL, EDP, 2011, [10], [14], [13], U, U, U],
];

const v1Notes = (f: V1Field<readonly string[]>): NoteList =>
  f.state === "known" ? { state: "incomplete", value: f.value.map((id) => Number(id.slice(-3))) } : U;

const v1Records = fixtures.perfumes.map((p): MockRecord => ({
  profile_id: recordRefOf(p.id),
  name: scalar<string>(p.name),
  brand: scalar<string>(p.houseLabel),
  concentration: U,
  release_year: U,
  top: v1Notes(p.top),
  heart: v1Notes(p.heart),
  base: v1Notes(p.base),
  general: v1Notes(p.generalNotes),
  ...mark,
}));
const v1Extras = fixtures.perfumes.map((p): MockExtras => ({ profile_id: recordRefOf(p.id), family: p.family, accords: p.accords }));

const refOfRow = (i: number) => mockRef("record", fixtures.perfumes.length + i + 1);
const extra = <T,>(v: T | Gap): ExtraField<T> => (isGap(v) ? { state: "unknown" } : { state: "known", value: v });

export const dataset: MockDataset = {
  brands: BRANDS.map((name, i) => ({ id: mockRef("brand", i + 1), name })),
  notes: [
    ...fixtures.notes.map((n, i) => ({ id: mockRef("note", i + 1), name: n.label })),
    ...NEW_NOTES.map((name, i) => ({ id: mockRef("note", FIRST_NEW_NOTE + i), name })),
  ],
  families: [...fixtures.families.map(({ id, label }) => ({ id, label })), ...NEW_FAMILIES],
  records: [
    ...v1Records,
    ...ROWS.map(([name, brand, concentration, year, top, heart, base, general], i): MockRecord => ({
      profile_id: refOfRow(i),
      name: scalar(name),
      brand: scalar(brand),
      concentration: scalar(concentration),
      release_year: scalar(year),
      top: notes(top),
      heart: notes(heart),
      base: notes(base),
      general: notes(general),
      ...mark,
    })),
  ],
  extras: [
    ...v1Extras,
    ...ROWS.map((row, i): MockExtras => ({
      profile_id: refOfRow(i),
      family: extra(row[8]),
      accords: extra(isGap(row[9]) ? row[9] : row[9].map((n) => `mock-accord-00${n}`)),
    })),
  ],
};
