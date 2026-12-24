import type { Metadata } from "next";
import { SyntheticNotice } from "@/components/mock-label";
import type { Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";

export const notesMetadata = (locale: Locale): Metadata => ({ title: MESSAGES[locale].titles.notes });

/** Notes without a list: what is missing, and how to read notes once they appear (DPT-PLAN-016 section 5). */
export function NotesView({ locale }: { locale: Locale }) {
  const { titles, notes: t } = MESSAGES[locale];
  return (
    <>
      <SyntheticNotice />
      <div className="wrap pt-10 w1024:pt-16">
        <h1 className="type-page">{titles.notes}</h1>
        <p className="measure mt-4">{t.lead}</p>
        <section aria-labelledby="reading-heading" className="rule-section mt-12 pt-6 w1024:mt-16">
          <div className="grid-12 gap-y-6">
            <h2 id="reading-heading" className="type-section w1024:col-span-4">
              {t.reading}
            </h2>
            <div className="type-long w1024:col-span-8 [&_p]:max-w-[62ch] [&_p:lang(th)]:max-w-[36em]">
              <p>{t.readingLayers}</p>
              <p className="mt-5">{t.readingImpression}</p>
              <p className="mt-5">{t.readingMissing}</p>
            </div>
          </div>
        </section>
      </div>
    </>
  );
}
