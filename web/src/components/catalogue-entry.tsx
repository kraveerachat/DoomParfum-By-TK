import Link from "next/link";
import { localize, textLang, type Locale } from "@/i18n/locale";
import { MESSAGES, type Dictionary } from "@/i18n/messages";
import type { CatalogueItem } from "@/read/contract";
import { ImagePlaceholder } from "./image-placeholder";

type Scalar = CatalogueItem["brand"] | CatalogueItem["concentration"] | CatalogueItem["release_year"];

/** A recorded value as it was recorded, or the words for why there is none. Never blank, never zero. */
export function ScalarValue({ field, locale, t }: { field: Scalar; locale: Locale; t: Dictionary }) {
  if (field.state !== "usable") {
    return (
      <span className="text-text-secondary italic" data-field={field.state}>
        {field.state === "unknown" ? t.catalogue.notRecorded : t.catalogue.notAvailable}
      </span>
    );
  }
  const value = typeof field.value === "object" ? field.value.name : String(field.value);
  return (
    <span data-field="usable" lang={typeof field.value === "number" ? undefined : textLang(value, locale)}>
      {value}
    </span>
  );
}

/**
 * One catalogue record. Title and placeholder share a single link. Its spoken name starts with the title
 * and ends with the visible words of the placeholder ("Image not available"), because the title comes
 * first in the source; on the screen the placeholder stays above it (WEB-01, DPT-PLAN-016 section 6).
 */
export function CatalogueEntry({ item, locale }: { item: CatalogueItem; locale: Locale }) {
  const t = MESSAGES[locale];
  const name = item.name.value;
  return (
    <article className="entry-card min-w-0" data-entry={item.profile_id}>
      <Link
        href={localize(locale, `/perfume/${item.profile_id}`)}
        prefetch={false}
        data-focus-key={`entry-${item.profile_id}`}
        className="group flex flex-col"
      >
        <h3 lang={textLang(name, locale)} className="type-entry entry-title mt-4">
          <span className="underline decoration-transparent decoration-1 underline-offset-[0.25em] transition-[text-decoration-color] duration-(--motion-feedback) group-hover:decoration-gold-500">
            {name}
          </span>
        </h3>
        <ImagePlaceholder name={name} locale={locale} className="order-first aspect-[4/3] w480:aspect-[4/5]" />
      </Link>
      <p className="text-meta mt-1">
        <span className="font-medium">{t.mock}</span> · <span className="sr-only">{t.catalogue.brand}: </span>
        <ScalarValue field={item.brand} locale={locale} t={t} />
      </p>
      <dl className="entry-facts text-meta mt-2">
        <dt className="text-text-secondary">{t.catalogue.concentration}</dt>
        <dd>
          <ScalarValue field={item.concentration} locale={locale} t={t} />
        </dd>
        <dt className="text-text-secondary">{t.catalogue.releaseYear}</dt>
        <dd>
          <ScalarValue field={item.release_year} locale={locale} t={t} />
        </dd>
      </dl>
    </article>
  );
}
