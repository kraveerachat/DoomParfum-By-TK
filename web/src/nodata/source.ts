/**
 * The source of the no-data preview (DPT-PLAN-016 section 4). It asks nobody and answers every catalogue
 * question with a valid empty READ-1 page. It is a "live" source, so the validator applies the rules for
 * real data and refuses a mock value. The live build never uses it: a failed service must not look like
 * an empty catalogue.
 */
import "server-only";
import { READ_1_CAPABILITIES, RESPONSE_SCHEMA, type ReadAdapter } from "../read/contract.ts";

/** Fixed, because nothing is requested. scripts/scan-output.ts looks for it in the other two builds. */
export const EMPTY_SOURCE_REF = "no-data-preview-source";

const answer = (operation: "catalogue" | "profile", data: unknown) =>
  JSON.stringify({ schema: RESPONSE_SCHEMA, operation, outcome: data === null ? "unavailable" : "ok", request_ref: EMPTY_SOURCE_REF, data });

export const emptySource: ReadAdapter = {
  origin: "live",
  capabilities: READ_1_CAPABILITIES,
  catalogue: async () => answer("catalogue", { items: [], next_cursor: null, has_more: false, coverage: "authorized_page_only" }),
  profile: async () => answer("profile", null),
};
