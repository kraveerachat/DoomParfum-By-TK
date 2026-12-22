/** Pure text semantics shared by the Notes index and the mock adapter. No ranking, scoring or regular expressions built from input. */
import type { NoteView } from "../fixtures/view-model.ts";

export const QUERY_LIMIT = 120;

export const clipQuery = (raw: string) => Array.from(raw).slice(0, QUERY_LIMIT).join("");
export const fold = (text: string) => text.normalize("NFKC").toLowerCase();

export function matchesText(query: string, fields: readonly (string | null)[]): boolean {
  const needle = fold(clipQuery(query).trim());
  return needle === "" || fields.some((f) => f !== null && fold(f).includes(needle));
}

const thaiQuery = (query: string) => /[฀-๿]/.test(query);

/** Extra representations join only where DPT-PLAN-013 4.5 allows, so English results never change. */
const withExtra = (query: string, x: { readonly extra: readonly string[]; readonly extraNeedsThai: boolean }) =>
  x.extraNeedsThai && !thaiQuery(query) ? [] : x.extra;

export const collator = new Intl.Collator(["en", "th"], { sensitivity: "base", numeric: true });
const byId = (a: { id: string }, b: { id: string }) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);

export function filterNotes(notes: readonly NoteView[], query: string, family: string | null): NoteView[] {
  return notes
    .filter((n) => matchesText(query, [n.label, n.descriptor, ...withExtra(query, n)]) && (family === null || n.family?.id === family))
    .sort((a, b) => collator.compare(a.label, b.label) || byId(a, b));
}
