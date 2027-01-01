import type { Metadata } from "next";
import { CatalogueForm, DropUnknownKeys } from "@/components/catalogue-form";
import { CatalogueMessage } from "@/components/catalogue-message";
import { SyntheticNotice } from "@/components/mock-label";
import { localize, type Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";
import { catalogueState, type CatalogueState, type SearchParams } from "@/server/catalogue-state";
import { pageHandles } from "@/server/page-handles";
import { reader } from "@/server/reader";

export type ExploreProps = { readonly searchParams: Promise<SearchParams> };

export const exploreMetadata = async (...[locale]: [Locale, ExploreProps]): Promise<Metadata> => ({ title: MESSAGES[locale].titles.explore });

/**
 * Every state of a catalogue without records (DPT-PLAN-016 5.1). A search, an old search address and an
 * address with a filter all say the same: nothing is ready yet. "Nothing found" would suggest that there
 * is something to find. This rule belongs to this build only.
 */
function Outcome({ state, base, locale }: { state: CatalogueState; base: string; locale: Locale }) {
  const { catalogue: c, explore } = MESSAGES[locale];
  switch (state.kind) {
    case "empty":
    case "no-results":
    case "expired":
    case "invalid-filter":
      return <CatalogueMessage state="empty" title={c.empty} text={c.emptyText} href={localize(locale, "/about")} action={explore.noDataLink} />;
    case "invalid-request":
      return <CatalogueMessage state={state.kind} title={c.refused} text={c.refusedText} href={base} action={c.refusedAction} />;
    // A failed source must not look like an empty catalogue. Records cannot come from the empty source,
    // so they would be a fault as well (U7A-07).
    case "unavailable":
    case "results":
      return <CatalogueMessage state="unavailable" title={c.unavailable} text={c.unavailableText} />;
  }
}

export async function ExploreView({ locale, searchParams }: ExploreProps & { locale: Locale }) {
  const t = MESSAGES[locale];
  const base = localize(locale, "/explore");
  const state = await catalogueState(reader, pageHandles, base, await searchParams);
  return (
    <>
      <SyntheticNotice />
      <div className="wrap pt-8">
        <h1 className="type-page">{t.titles.explore}</h1>
        <p className="measure mt-2">{t.catalogue.lead}</p>
        <CatalogueForm key={JSON.stringify([state.query, state.kind])} action={base} query={state.query} controls={[]} />
        <DropUnknownKeys keys={["page"]} />
        <Outcome state={state} base={base} locale={locale} />
      </div>
    </>
  );
}
