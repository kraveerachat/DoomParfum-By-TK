import "server-only";
import Link from "next/link";
import type { ReactNode } from "react";
import { catalogueHref } from "@/catalogue/href";
import { localize, textLang, type Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";
import { catalogueFor, fixtureSet } from "@/server/catalogue";
import { dataset } from "./dataset";

/**
 * Mock-only additions (DPT-PLAN-014 D-V12-4): family, description and accords. They are not part of the
 * read contract, so they are set apart from the record and disappear with this module.
 */
export function ExtrasBlock({ profileId, locale }: { profileId: string; locale: Locale }) {
  const t = MESSAGES[locale];
  const extras = dataset.extras.find((e) => e.profile_id === profileId);
  if (!extras) return null;
  const family = extras.family.state === "known" ? dataset.families.find((f) => f.id === (extras.family as { value: string }).value) : undefined;
  // Only the twelve V1.1 records have a description, with its approved translation.
  const description = catalogueFor(locale).entries.find((e) => e.ref === profileId)?.description ?? null;
  const accords = extras.accords.state === "known" ? extras.accords.value : null;
  const missing = (text: string) => <span className="text-text-secondary italic" data-field="unknown">{text}</span>;
  const rows: readonly (readonly [string, ReactNode])[] = [
    [
      t.detail.family,
      family ? (
        <Link href={catalogueHref(localize(locale, "/explore"), { family: family.id })} prefetch={false} data-focus-key="family" className="link-action">
          <span lang={textLang(family.label, locale)}>{family.label}</span>
        </Link>
      ) : (
        missing(t.catalogue.notRecorded)
      ),
    ],
    [
      t.detail.accords,
      accords === null ? (
        missing(t.catalogue.notRecorded)
      ) : accords.length === 0 ? (
        t.detail.emptyEntries
      ) : (
        <span lang={locale === "th" ? "en" : undefined}>{accords.map((id) => fixtureSet.accords.find((a) => a.id === id)?.label).join(", ")}</span>
      ),
    ],
  ];
  return (
    <section data-extras aria-labelledby="extras-heading" className="bg-gold-50 mt-12 px-4 py-6 w768:mt-16 w768:px-6">
      <h2 id="extras-heading" className="type-entry">
        {t.catalogue.extras}
      </h2>
      <p className="text-meta text-text-secondary mt-1">{t.catalogue.extrasText}</p>
      <dl className="record-sheet mt-3">
        {rows.map(([label, value]) => (
          <div key={label} className="record-row items-center">
            <dt className="text-meta text-text-secondary">{label}</dt>
            <dd className="flex min-h-11 items-center">{value}</dd>
          </div>
        ))}
      </dl>
      {description && (
        <p lang={textLang(description, locale)} className="mt-3 max-w-[60ch]">
          {description}
        </p>
      )}
    </section>
  );
}
