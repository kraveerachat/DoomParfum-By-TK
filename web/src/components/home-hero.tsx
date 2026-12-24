import Link from "next/link";
import { localize, type Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";

/** The opening of Home: title, one sentence, one way in, and the large drawing. */
export function HomeHero({ locale }: { locale: Locale }) {
  const t = MESSAGES[locale];
  return (
    <section className="wrap hero-spread" data-hero>
      <div className="grid-12 items-end gap-y-10 w768:grid-cols-2 w768:items-center w768:gap-x-6 w1024:grid-cols-12">
        <div className="w1024:col-span-5 w1024:pb-8" data-hero-text>
          <h1 className={`type-hero ${locale === "th" ? "max-w-[12ch]" : "max-w-[10ch]"}`}>{t.home.h1}</h1>
          <p className="mt-6 max-w-[38ch] w1024:mt-8">{t.home.lead}</p>
          <Link href={localize(locale, "/explore")} prefetch={false} data-focus-key="hero-explore" className="button-primary mt-8">
            {t.home.cta}
          </Link>
        </div>
        <figure className="hero-art min-w-0 w1024:col-span-7 w1600:-me-[min(12rem,calc((100cqi-1440px)/2))]">
          <img
            src="/studies/hero.svg"
            alt={t.home.heroAlt}
            width={1250}
            height={1000}
            fetchPriority="high"
            className="bg-surface-muted aspect-[5/4] w-full object-cover"
          />
          <figcaption className="text-meta text-text-secondary mt-3">{t.visual.caption}</figcaption>
        </figure>
      </div>
    </section>
  );
}
