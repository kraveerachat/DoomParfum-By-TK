/**
 * The one accepted write-shaped request (DPT-PLAN-014 D-V12-1 (a)): a same-origin catalogue search form.
 * It changes nothing but the page-handle memory, and always answers 303 with an address that never holds
 * the search text. Everything refused gets one fixed address without a reason.
 */
import "server-only";
import { catalogueHref } from "../catalogue/href.ts";
import { BUDGET, type ReaderCapabilities } from "../read/contract.ts";
import { isQueryText } from "../read/validate.ts";
import { readAddress, REFUSED } from "./catalogue-state.ts";
import type { PageHandles } from "./page-handles.ts";

/** The mock is served on the loopback interface only, so no other host name is ever its own origin. */
const LOOPBACK = /^(?:localhost|127\.0\.0\.1)(?::\d{1,5})?$/;

function sameOrigin(headers: Headers): boolean {
  const host = headers.get("host") ?? "";
  const site = headers.get("sec-fetch-site");
  return LOOPBACK.test(host) && headers.get("origin") === `http://${host}` && (site === null || site === "same-origin");
}

/** The body as text, or null as soon as it is larger than the limit or is not UTF-8. */
async function boundedText(request: Request, max: number): Promise<string | null> {
  if (!request.body) return "";
  const decoder = new TextDecoder("utf-8", { fatal: true });
  const reader = request.body.getReader();
  let text = "";
  let size = 0;
  try {
    for (;;) {
      const { done, value } = await reader.read();
      if (done) return text + decoder.decode();
      if ((size += value.byteLength) > max) {
        await reader.cancel();
        return null;
      }
      text += decoder.decode(value, { stream: true });
    }
  } catch {
    return null;
  }
}

export async function searchLocation(request: Request, base: string, capabilities: ReaderCapabilities, handles: PageHandles): Promise<string> {
  const refused = catalogueHref(base, {}, REFUSED);
  const { headers } = request;
  if (!sameOrigin(headers) || headers.has("content-encoding")) return refused;
  if (!/^application\/x-www-form-urlencoded(?:;\s*charset=utf-8)?$/i.test(headers.get("content-type") ?? "")) return refused;
  const body = await boundedText(request, BUDGET.requestBytes);
  if (body === null) return refused;

  const form = new URLSearchParams(body);
  const declared = ["query", ...Object.keys(capabilities.filters), ...(capabilities.sorts.length > 1 ? ["sort"] : [])];
  const keys = [...form.keys()];
  if (!form.has("query") || new Set(keys).size !== keys.length || !keys.every((k) => declared.includes(k))) return refused;
  const text = form.get("query")!;
  // A replacement character means that the escapes were not UTF-8.
  if (!isQueryText(text) || text.includes("\ufffd")) return refused;

  const chosen = Object.fromEntries([...form].filter(([key, value]) => key !== "query" && value !== ""));
  const address = readAddress(chosen, capabilities);
  if (!address) return refused;
  const { filters, sort } = address;
  const query = text.trim();
  const page = query === "" ? undefined : handles.issue({ query, filters, sort, cursor: null, ordinal: 1 });
  return catalogueHref(base, { ...filters, ...(sort === capabilities.sorts[0] ? {} : { sort }) }, page);
}
