import { textLang, type Locale } from "@/i18n/locale";
import { MESSAGES } from "@/i18n/messages";

/** The first letter that can stand alone: a Thai word may begin with a vowel sign that cannot. */
const initial = (name: string) => /[A-Za-z0-9ก-ฮ]/.exec(name)?.[0]?.toUpperCase() ?? "";

/** The image state of every record (READ-1 `placeholder`): type on paper, no product and no bottle. */
export function ImagePlaceholder({ name, locale, className = "aspect-[4/3] w480:aspect-[4/5]" }: { name: string; locale: Locale; className?: string }) {
  return (
    <div className={`bg-surface-muted visual-fallback relative w-full overflow-hidden ${className}`} data-image-placeholder>
      <span aria-hidden="true" lang={textLang(name, locale)} className="visual-fallback-letter placeholder-letter">
        {initial(name)}
      </span>
      <span className="text-meta text-text-secondary absolute inset-x-4 top-3">{MESSAGES[locale].catalogue.imageUnavailable}</span>
    </div>
  );
}
