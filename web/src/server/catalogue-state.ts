/** Turns a catalogue address into exactly one page state. No text of the request is echoed by a failure state. */
import "server-only";
import { catalogueHref, FILTER_KEYS } from "../catalogue/href.ts";
import { BUDGET, type CatalogueItem, type FilterKey, type FilterOption, type Filters, type ReaderCapabilities, type Sort } from "../read/contract.ts";
import type { CatalogueReader } from "../read/reader.ts";
import type { PageHandles } from "./page-handles.ts";

/** The fixed address of the refused-search view. It is not a handle, and it carries nothing about the request. */
export const REFUSED = "invalid";

export type SearchParams = Readonly<Record<string, string | readonly string[] | undefined>>;
export type ActiveFilter = { readonly key: FilterKey; readonly label: string; readonly removeHref: string };
type Shown = { readonly query: string; readonly filters: Filters; readonly sort: Sort; readonly active: readonly ActiveFilter[] };
export type CatalogueState = { readonly capabilities: ReaderCapabilities } & Shown &
  (
    | {
        readonly kind: "results";
        readonly items: readonly CatalogueItem[];
        readonly ordinal: number;
        readonly first: number;
        readonly nextHref: string | null;
        /** Null on the first page. */
        readonly firstHref: string | null;
      }
    | { readonly kind: "no-results" | "empty" | "invalid-filter" | "invalid-request" | "unavailable" }
    | { readonly kind: "expired"; readonly firstHref: string }
  );

const sameFilters = (a: Filters, b: Filters) => FILTER_KEYS.every((k) => a[k] === b[k]);

/** Declared filters and order of an address, or null when a value is repeated or not offered. */
export function readAddress(params: SearchParams, capabilities: ReaderCapabilities): { filters: Filters; sort: Sort } | null {
  const filters: { [K in FilterKey]?: string } = {};
  for (const key of FILTER_KEYS) {
    const value = params[key];
    const options: readonly FilterOption[] | undefined = capabilities.filters[key];
    // A key this reader does not declare is not part of the address; the page drops it.
    if (!options || value === undefined) continue;
    if (typeof value !== "string" || !options.some((o) => o.id === value)) return null;
    filters[key] = value;
  }
  const sort = params.sort;
  if (capabilities.sorts.length === 1 || sort === undefined) return { filters, sort: capabilities.sorts[0] };
  const known = capabilities.sorts.find((s) => s === sort);
  return known ? { filters, sort: known } : null;
}

export async function catalogueState(
  reader: CatalogueReader, handles: PageHandles, base: string, params: SearchParams,
): Promise<CatalogueState> {
  const capabilities = reader.capabilities();
  const fresh: Shown = { query: "", filters: {}, sort: capabilities.sorts[0], active: [] };
  const address = readAddress(params, capabilities);
  if (!address) return { ...fresh, capabilities, kind: "invalid-filter" };
  const { filters, sort } = address;

  const at = (f: Filters) => ({ ...f, ...(sort === capabilities.sorts[0] ? {} : { sort }) });
  /** The first page of a search. The text stays on the server, so a search needs a handle. */
  const firstPage = (query: string, f: Filters) =>
    catalogueHref(base, at(f), query === "" ? undefined : handles.issue({ query, filters: f, sort, cursor: null, ordinal: 1 }));
  const shown = (query: string): Shown => ({
    query,
    filters,
    sort,
    active: FILTER_KEYS.flatMap((key) => {
      const option = capabilities.filters[key]?.find((o) => o.id === filters[key]);
      if (!option) return [];
      const rest = Object.fromEntries(Object.entries(filters).filter(([k]) => k !== key));
      return [{ key, label: option.label, removeHref: firstPage(query, rest) }];
    }),
  });

  let query = "";
  let cursor: string | null = null;
  let ordinal = 1;
  if (params.page !== undefined) {
    if (params.page === REFUSED) return { ...shown(""), capabilities, kind: "invalid-request" };
    const page = typeof params.page === "string" ? handles.resolve(params.page) : null;
    // A handle belongs to the filters and order it was issued with.
    if (!page || !sameFilters(page.filters, filters) || page.sort !== sort) {
      return { ...shown(""), capabilities, kind: "expired", firstHref: firstPage("", filters) };
    }
    ({ query, cursor, ordinal } = page);
  }

  const result = await reader.catalogue({ query_text: query, page_size: BUDGET.uiPageSize, cursor, sort, filters });
  if (result.outcome === "invalid_request" && cursor !== null) {
    return { ...shown(query), capabilities, kind: "expired", firstHref: firstPage(query, filters) };
  }
  if (result.outcome === "invalid_request") return { ...shown(""), capabilities, kind: "invalid-request" };
  if (result.outcome !== "ok") return { ...shown(query), capabilities, kind: "unavailable" };

  const { items, next_cursor } = result.data;
  if (items.length === 0) {
    const narrowed = query !== "" || Object.keys(filters).length > 0;
    return { ...shown(query), capabilities, kind: narrowed ? "no-results" : "empty" };
  }
  return {
    ...shown(query),
    capabilities,
    kind: "results",
    items,
    ordinal,
    first: (ordinal - 1) * BUDGET.uiPageSize + 1,
    nextHref: next_cursor === null ? null : catalogueHref(base, at(filters), handles.issue({ query, filters, sort, cursor: next_cursor, ordinal: ordinal + 1 })),
    firstHref: ordinal === 1 ? null : firstPage(query, filters),
  };
}
