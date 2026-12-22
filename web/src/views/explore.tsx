import { ArrowRight, X } from "lucide-react";
import type { Metadata } from "next";
import Link from "next/link";
import type { ReactNode } from "react";
import { ADDRESS_KEYS } from "@/catalogue/href";
import { CatalogueEntry } from "@/components/catalogue-entry";
import { CatalogueForm, DropUnknownKeys, type FormControl } from "@/components/catalogue-form";
import { SyntheticNotice } from "@/components/mock-label";
import { localize, textLang, type Locale } from "@/i18n/locale";
import { format, MESSAGES, type Dictionary } from "@/i18n/messages";
import type { FilterKey, Sort } from "@/read/contract";
import { catalogueState, type CatalogueState, type SearchParams } from "@/server/catalogue-state";
import { pageHandles } from "@/server/page-handles";
import { reader } from "@/server/reader";

export type ExploreProps = { readonly searchParams: Promise<SearchParams> };

export async function exploreMetadata(locale: Locale, { searchParams }: ExploreProps): Promise<Metadata> {
  const t = MESSAGES[locale];
  const { page } = await searchParams;
  const ordinal = typeof page === "string" ? (pageHandles.resolve(page)?.ordinal ?? 1) : 1;
  return { title: ordinal === 1 ? t.titles.explore : `${t.titles.explore} · ${format(t.catalogue.page, { n: ordinal })}` };
}

/** One control for each capability the reader declares, and none for the rest (V12-A07). */
function controls({ capabilities, filters, sort }: CatalogueState, locale: Locale, t: Dictionary): FormControl[] {
  const words: Record<FilterKey, readonly [label: string, all: string]> = {
    brand: [t.catalogue.brand, t.catalogue.allBrands],
    concentration: [t.catalogue.concentration, t.catalogue.allConcentrations],
    note: [t.explore.note, t.explore.allNotes],
    family: [t.explore.family, t.explore.allFamilies],
  };
  const list = (Object.keys(words) as FilterKey[]).flatMap((key): FormControl[] => {
    const options = capabilities.filters[key];
    if (!options) return [];
    const [label, all] = words[key];
    return [
      {
        name: key,
        label,
        value: filters[key] ?? "",
        options: [{ value: "", label: all }, ...options.map((o) => ({ value: o.id, label: o.label, lang: textLang(o.label, locale) }))],
      },
    ];
  });
  const sorts: Partial<Record<Sort, string>> = { name_asc: t.explore.sortAsc, name_desc: t.explore.sortDesc };
  const offered = capabilities.sorts.flatMap((s) => (sorts[s] ? [{ value: s, label: sorts[s] }] : []));
  return offered.length > 1 ? [...list, { name: "sort", label: t.explore.sort, value: sort, options: offered }] : list;
}

function Message({ state, title, text, href, action }: { state: string; title: string; text: string; href?: string; action?: string }) {
  return (
    <div className="py-12" data-state={state}>
      <h2 tabIndex={-1} data-list-heading className="type-entry">
        {title}
      </h2>
      <p className="text-text-secondary mt-2 max-w-[52ch]">{text}</p>
      {href && (
        <Link href={href} prefetch={false} data-focus-key="state-action" className="button-quiet mt-5">
          {action}
        </Link>
      )}
    </div>
  );
}

function Outcome({ state, base, locale, t }: { state: CatalogueState; base: string; locale: Locale; t: Dictionary }) {
  const c = t.catalogue;
  switch (state.kind) {
    case "invalid-filter":
      return <Message state={state.kind} title={t.explore.invalidTitle} text={c.invalidFilterText} href={base} action={t.explore.resetFilters} />;
    case "invalid-request":
      return <Message state={state.kind} title={c.refused} text={c.refusedText} href={base} action={c.refusedAction} />;
    case "expired":
      return <Message state={state.kind} title={c.expired} text={c.expiredText} href={state.firstHref} action={c.expiredAction} />;
    case "unavailable":
      return <Message state={state.kind} title={c.unavailable} text={c.unavailableText} />;
    case "empty":
      return <Message state={state.kind} title={c.empty} text={c.emptyText} href={localize(locale, "/about")} action={t.explore.noDataLink} />;
    case "no-results":
      return <Message state={state.kind} title={c.noResults} text={c.noResultsText} href={base} action={c.clear} />;
    case "results":
      return (
        <>
          <h2 tabIndex={-1} data-list-heading className="sr-only">
            {t.explore.listHeading}
          </h2>
          <ul className="entry-grid mt-4 grid grid-cols-1 gap-x-4 gap-y-12 w480:grid-cols-2 w640:gap-x-5 w768:gap-x-6 w1024:grid-cols-3 w1024:gap-y-16 w1280:grid-cols-4">
            {state.items.map((item) => (
              <li key={item.profile_id} className="min-w-0">
                <CatalogueEntry item={item} locale={locale} />
              </li>
            ))}
          </ul>
          {(state.nextHref || state.firstHref) && (
            <nav aria-label={c.pages} className="rule-section mt-12 flex flex-wrap items-center gap-x-8 gap-y-3 pt-5 w1024:mt-16">
              <p className="text-text-secondary tabular-nums" aria-current="page">
                {format(c.page, { n: state.ordinal })}
              </p>
              {state.firstHref && (
                <Link href={state.firstHref} prefetch={false} data-focus-key="first-page" className="link-action type-control">
                  {c.first}
                </Link>
              )}
              {state.nextHref && (
                <Link href={state.nextHref} prefetch={false} rel="next" data-focus-key="next-page" className="button-primary group ms-auto gap-2">
                  {c.next}
                  <ArrowRight aria-hidden="true" size={16} strokeWidth={1.5} className="arrow-nudge" />
                </Link>
              )}
            </nav>
          )}
        </>
      );
  }
}

/** The page-scoped status line. It never gives a total, because the reader reports none. */
function status(state: CatalogueState, t: Dictionary): ReactNode {
  if (state.kind !== "results") return null;
  const last = state.first + state.items.length - 1;
  const range = format(state.items.length === 1 ? t.catalogue.showingOne : t.catalogue.showing, { first: state.first, last });
  return (
    <p data-result-status>
      <span className="tabular-nums">{range}</span>
      {state.nextHref && <span className="text-text-secondary"> · {t.catalogue.more}</span>}
    </p>
  );
}

export async function ExploreView({ locale, searchParams }: ExploreProps & { locale: Locale }) {
  const t = MESSAGES[locale];
  const base = localize(locale, "/explore");
  const state = await catalogueState(reader, pageHandles, base, await searchParams);
  const { active, query, sort } = state;
  const fields = controls(state, locale, t);
  const narrowed = query !== "" || active.length > 0 || sort !== state.capabilities.sorts[0];
  const line = status(state, t);

  return (
    <>
      <SyntheticNotice />
      <div className="wrap pt-8">
        <h1 className="type-page">{t.titles.explore}</h1>
        <p className="measure mt-2">{t.catalogue.lead}</p>
        {/* A new address starts from its own values, not from what was last chosen in the form. */}
        <CatalogueForm key={JSON.stringify([query, state.filters, sort, state.kind])} action={base} query={query} controls={fields} />
        <DropUnknownKeys keys={["page", ...ADDRESS_KEYS.filter((k) => fields.some((f) => f.name === k))]} />

        {(line || active.length > 0) && (
          <div className="rule-section mt-4 flex min-h-12 flex-wrap items-center gap-x-6 gap-y-2 pt-2">
            {line}
            {active.length > 0 && (
              <ul className="flex flex-wrap gap-2" aria-label={t.explore.activeFilters}>
                {active.map(({ key, label, removeHref }) => (
                  <li key={key}>
                    <Link href={removeHref} prefetch={false} data-focus-key={`remove-${key}`} className="button-quiet filter-chip text-meta">
                      <span lang={textLang(label, locale)}>{label}</span>
                      <X aria-hidden="true" size={16} strokeWidth={1.5} />
                      <span className="sr-only">{t.catalogue.removeFilter}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
            {narrowed && state.kind === "results" && (
              <Link href={base} prefetch={false} data-focus-key="clear-all" className="link-action type-control ms-auto">
                {t.explore.clearAll}
              </Link>
            )}
          </div>
        )}
        <Outcome state={state} base={base} locale={locale} t={t} />
      </div>
    </>
  );
}
