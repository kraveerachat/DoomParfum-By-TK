import type { Metadata } from "next";
import { AboutContents } from "@/components/about-contents";
import { SyntheticNotice } from "@/components/mock-label";
import type { Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";

export const aboutMetadata = (locale: Locale): Metadata => ({ title: MESSAGES[locale].titles.about });

const rule = "rule-section pt-8 mt-12";

/** About without the articles and without the paging item LT-17 (DPT-PLAN-016 section 5). Same frame as views/about.tsx. */
export function AboutView({ locale }: { locale: Locale }) {
  const t = MESSAGES[locale].about;
  const sections = [
    { id: "purpose", label: t.purpose, className: "mt-2 pt-8 w1280:mt-16 w1280:rule-section", body: <p className="mt-5">{t.purposeText}</p> },
    {
      id: "demonstrates",
      label: t.demonstrates,
      className: `${rule} w1024:mt-16`,
      body: (
        <ul className="mt-5 max-w-[62ch]">
          <li>{t.demo2}</li>
        </ul>
      ),
    },
    {
      id: "scope",
      label: t.scope,
      className: `${rule} w1024:mt-16`,
      body: (
        <>
          <p className="mt-5">{t.scopeText1}</p>
          <p className="mt-4">{t.scopeText2}</p>
        </>
      ),
    },
    { id: "credits", label: t.credits, className: `${rule} w768:mt-16 w1024:mt-24`, body: <p className="mt-5">{t.creditsText}</p> },
  ];

  return (
    <>
      <SyntheticNotice />
      <div className="wrap pt-10 w1024:pt-20">
        <div className="w1024:grid w1024:grid-cols-12 w1024:gap-x-6">
          <div className="w1024:col-span-8 w1024:col-start-3">
            <h1 className="type-page max-w-[16ch]">{t.h1}</h1>
            <p className="type-long mt-6 max-w-[60ch]">{t.lead}</p>
          </div>

          <div className="mt-8 w1024:col-span-8 w1024:col-start-3 w1280:col-span-2 w1280:col-start-1 w1280:row-span-2 w1280:row-start-1 w1280:mt-2 w1280:self-stretch">
            <AboutContents anchors={sections.map(({ id, label }) => ({ id, label }))} />
          </div>

          <div className="type-long w1024:col-span-8 w1024:col-start-3 [&_p]:max-w-[62ch] [&_p:lang(th)]:max-w-[36em]">
            {sections.map(({ id, label, className, body }) => (
              <section key={id} id={id} tabIndex={-1} data-route-target className={className} aria-labelledby={`${id}-h`}>
                <h2 id={`${id}-h`} className="type-section">
                  {label}
                </h2>
                {body}
              </section>
            ))}
          </div>
        </div>
      </div>
    </>
  );
}
