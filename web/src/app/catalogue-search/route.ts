import { LOCALE_HEADER, localize } from "@/i18n/locale";
import { pageHandles } from "@/server/page-handles";
import { reader } from "@/server/reader";
import { searchLocation } from "@/server/search-form";

/**
 * Reached only through the proxy, which sends a POST on /explore or /th/explore here and answers every
 * direct request for this address itself. A page cannot handle a form without a server action.
 */
export async function POST(request: Request) {
  const base = localize(request.headers.get(LOCALE_HEADER) === "th" ? "th" : "en", "/explore");
  return new Response(null, { status: 303, headers: { Location: await searchLocation(request, base, reader.capabilities(), pageHandles) } });
}
