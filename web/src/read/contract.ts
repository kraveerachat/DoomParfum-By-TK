/**
 * TypeScript mirror of the accepted read contract POST30-READ-1 with POST30-READ-BUDGET-1
 * (DPT-PLAN-014 section 6). Everything marked "mock extension" is offered only through a declared
 * capability, so a reader that does not declare it never receives it.
 */
import "server-only";

export const RESPONSE_SCHEMA = "post30.read.response.v1";
export const ERROR_SCHEMA = "post30.error.v1";

export const FIELD_PATHS = [
  "name", "brand", "concentration", "release_year", "notes.top", "notes.heart", "notes.base", "notes.general",
] as const;
export type FieldPath = (typeof FIELD_PATHS)[number];
export type NotePath = Extract<FieldPath, `notes.${string}`>;

/** Limits of POST30-READ-BUDGET-1. Text limits are [Unicode scalars, UTF-8 bytes]. */
export const BUDGET = {
  pageSizeMax: 20,
  uiPageSize: 10,
  query: [128, 512],
  name: [256, 1024],
  label: [64, 256],
  attribution: [1024, 4096],
  url: 2048,
  cursor: 1024,
  cursorLifetimeMs: 60_000,
  layerNotes: 64,
  allNotes: 256,
  depth: 8,
  nodes: 8192,
  catalogueBytes: 65_536,
  profileBytes: 131_072,
  errorBytes: 512,
  requestBytes: 8192,
} as const;

/** Fixed safe messages, one for each error code. No other text may accompany a code. */
export const ERROR_MESSAGES = {
  authentication_required: "Authentication required",
  unavailable: "Unavailable",
  invalid_request: "Invalid request",
  request_too_large: "Request too large",
  unsupported_media_type: "Unsupported media type",
  unsupported_version: "Unsupported version",
  temporarily_unavailable: "Temporarily unavailable",
  rate_limited: "Rate limited",
} as const;
export type ErrorCode = keyof typeof ERROR_MESSAGES;

export type SyntheticProvenance = {
  readonly kind: "synthetic_fixture";
  readonly fixture_version: string;
  readonly authored_for: string;
};
export type ReviewedProvenance = {
  readonly kind: "reviewed_selected_observation";
  readonly reference: string;
  readonly publisher: string;
  readonly source_url: string | null;
  readonly license_label: string | null;
  readonly license_url: string | null;
  readonly attribution: string | null;
  readonly reviewed_at: string;
  readonly rights_checked_at: string;
};
export type Provenance = SyntheticProvenance | ReviewedProvenance;
/** Which provenance a reader may emit. Neither side can speak for the other. */
export type Origin = "mock" | "live";

export type Named = { readonly id: string; readonly name: string };

type Absent<P extends FieldPath, C> = {
  readonly path: P;
  readonly state: "unknown" | "unavailable";
  readonly value: null;
  readonly provenance: null;
  readonly closure: C;
};
export type ScalarField<P extends FieldPath, T> =
  | {
      readonly path: P;
      readonly state: "usable";
      readonly value: T;
      readonly provenance: Provenance;
      readonly closure: "not_applicable";
    }
  | Absent<P, "not_applicable">;
/** READ-1 has no usable or known-empty note list: a reported list is always `incomplete`. */
export type NoteField<P extends NotePath = NotePath> =
  | {
      readonly path: P;
      readonly state: "incomplete";
      readonly value: readonly Named[];
      readonly provenance: Provenance;
      readonly closure: "unknown";
    }
  | Absent<P, "unknown">;

export type NameField = ScalarField<"name", string>;
export type BrandField = ScalarField<"brand", Named>;
export type ConcentrationField = ScalarField<"concentration", string>;
export type YearField = ScalarField<"release_year", number>;
export type Field = NameField | BrandField | ConcentrationField | YearField | NoteField;

export type CatalogueItem = {
  readonly profile_id: string;
  /** An item without a usable name is excluded before paging. */
  readonly name: Extract<NameField, { state: "usable" }>;
  readonly brand: BrandField;
  readonly concentration: ConcentrationField;
  readonly release_year: YearField;
};

export type CataloguePage = {
  readonly items: readonly CatalogueItem[];
  readonly next_cursor: string | null;
  readonly has_more: boolean;
  readonly coverage: "authorized_page_only";
};

export type Profile = {
  readonly profile_id: string;
  readonly fields: readonly Field[];
  readonly matching: { readonly state: "not_enabled"; readonly fit: null };
  readonly data_confidence: { readonly state: "not_evaluated"; readonly value: null };
  readonly pairwise_evidence: { readonly state: "not_queried"; readonly items: readonly [] };
  readonly image: { readonly state: "placeholder"; readonly asset: null };
};

export type ReadEnvelope<Op extends "catalogue" | "profile", T> = {
  readonly schema: typeof RESPONSE_SCHEMA;
  readonly operation: Op;
  readonly request_ref: string;
} & ({ readonly outcome: "ok"; readonly data: T } | { readonly outcome: "unavailable"; readonly data: null });

export type SafeError = {
  readonly schema: typeof ERROR_SCHEMA;
  readonly code: ErrorCode;
  readonly message: string;
  readonly request_ref: string;
};

/** `name_asc` and `name_desc` are mock extensions; READ-1 has `canonical_id_asc` only. */
export type Sort = "canonical_id_asc" | "name_asc" | "name_desc";
/** All filters are mock extensions; READ-1 accepts only `{}`. */
export type FilterKey = "brand" | "concentration" | "note" | "family";
export type Filters = { readonly [K in FilterKey]?: string };

export type CatalogueRequest = {
  readonly query_text: string;
  readonly page_size: number;
  readonly cursor: string | null;
  readonly sort: Sort;
  readonly filters: Filters;
};

export type FilterOption = { readonly id: string; readonly label: string };
/** What a reader supports. The interface renders a control only for what is declared here. */
export type ReaderCapabilities = {
  /** The first entry is the default order. */
  readonly sorts: readonly [Sort, ...Sort[]];
  readonly filters: { readonly [K in FilterKey]?: readonly FilterOption[] };
  /** Mock extension: the separate "mock study notes" block of a detail page. */
  readonly extras: boolean;
};

/** Exactly what POST30-READ-1 offers. A future live reader starts from this. */
export const READ_1_CAPABILITIES: ReaderCapabilities = { sorts: ["canonical_id_asc"], filters: {}, extras: false };

/**
 * One data source behind the port. It answers with wire text, never with objects, so the same strict
 * parser and validator stand between every source and the views.
 */
export type ReadAdapter = {
  readonly origin: Origin;
  readonly capabilities: ReaderCapabilities;
  catalogue(request: CatalogueRequest): Promise<string>;
  profile(ref: string, fields: readonly FieldPath[]): Promise<string>;
};
