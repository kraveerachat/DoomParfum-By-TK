import { SyntheticNotice } from "@/components/mock-label";
import type { Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";
import { UI_MODE } from "@/server/mode";

/** The one public view for every reader fault, and for a mode that is not implemented. It gives no cause. */
export function CatalogueUnavailable({ locale }: { locale: Locale }) {
  const { catalogue: c } = MESSAGES[locale];
  return (
    <>
      {UI_MODE !== "live" && <SyntheticNotice />}
      <div className="wrap pt-10 w1024:pt-20" data-state="unavailable">
        <h1 className="type-page max-w-[24ch]">{c.unavailable}</h1>
        <p className="measure mt-4">{c.unavailableText}</p>
      </div>
    </>
  );
}
