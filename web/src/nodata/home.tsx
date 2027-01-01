import type { Metadata } from "next";
import { HomeHero } from "@/components/home-hero";
import { SyntheticNotice } from "@/components/mock-label";
import { ScentFolio } from "@/components/scent-folio";
import type { Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";

export function homeMetadata(locale: Locale): Metadata {
  const t = MESSAGES[locale];
  return { title: { absolute: `${t.titles.home} · ${t.site.name}` } };
}

/** Home without a record: the opening, the three layers, and where information comes from (DPT-PLAN-016 section 5). */
export function HomeView({ locale }: { locale: Locale }) {
  const t = MESSAGES[locale].home;
  return (
    <>
      <SyntheticNotice />
      <HomeHero locale={locale} />
      <ScentFolio />
      <section className="wrap section-gap-top" aria-labelledby="sources-heading">
        <div className="grid-12 gap-y-6">
          <h2 id="sources-heading" className="type-section w1024:col-span-4">
            {t.sources}
          </h2>
          <div className="rule-section pt-6 w1024:col-span-8">
            <p className="type-long max-w-[62ch]">{t.sourcesText}</p>
          </div>
        </div>
      </section>
    </>
  );
}
