/**
 * The read port (DPT-PLAN-014 section 5). Views call only this. It checks the request, asks the one
 * configured adapter, and lets nothing through that the strict validator has not accepted.
 */
import "server-only";
import {
  BUDGET, FIELD_PATHS, READ_1_CAPABILITIES,
  type CataloguePage, type CatalogueRequest, type FieldPath, type Profile, type ReadAdapter, type ReaderCapabilities, type SafeError,
} from "./contract.ts";
import { isCatalogueRequest, isProjection, isUuid, parseStrict, validateCatalogue, validateProfile } from "./validate.ts";

type Failure = "unavailable" | "invalid_request" | "temporarily_unavailable";
export type ReadResult<T> = { readonly outcome: "ok"; readonly data: T } | { readonly outcome: Failure };

export type CatalogueReader = {
  capabilities(): ReaderCapabilities;
  catalogue(request: CatalogueRequest): Promise<ReadResult<CataloguePage>>;
  profile(ref: string, fields?: readonly FieldPath[]): Promise<ReadResult<Profile>>;
};

const failure = (outcome: Failure) => ({ outcome }) as const;

/** Codes that name neither a missing record nor a bad request share one public class. */
const failed = (error: SafeError) =>
  failure(error.code === "unavailable" || error.code === "invalid_request" ? error.code : "temporarily_unavailable");

async function settle<T>(
  read: () => Promise<{ readonly outcome: "ok"; readonly data: T } | { readonly outcome: "unavailable" } | SafeError>,
): Promise<ReadResult<T>> {
  try {
    const result = await read();
    if ("code" in result) return failed(result);
    return result.outcome === "ok" ? { outcome: "ok", data: result.data } : failure("unavailable");
  } catch {
    // An adapter fault or a contract violation is never shown, and never answered with partial data.
    return failure("temporarily_unavailable");
  }
}

export function createReader(adapter: ReadAdapter): CatalogueReader {
  const { capabilities, origin } = adapter;
  return {
    capabilities: () => capabilities,
    async catalogue(request) {
      if (!isCatalogueRequest(request, capabilities)) return failure("invalid_request");
      return settle(async () =>
        validateCatalogue(parseStrict(await adapter.catalogue(request), BUDGET.catalogueBytes), origin, request.page_size));
    },
    async profile(ref, fields = FIELD_PATHS) {
      if (!isProjection(fields)) return failure("invalid_request");
      // A malformed reference is answered exactly like an unknown one.
      if (!isUuid(ref)) return failure("unavailable");
      return settle(async () => validateProfile(parseStrict(await adapter.profile(ref, fields), BUDGET.profileBytes), origin, ref, fields));
    },
  };
}

/** Used when no data source may answer (for example the unimplemented live mode). */
export const closedReader: CatalogueReader = {
  capabilities: () => READ_1_CAPABILITIES,
  catalogue: async () => failure("temporarily_unavailable"),
  profile: async () => failure("temporarily_unavailable"),
};
