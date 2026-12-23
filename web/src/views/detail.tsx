import { ArrowLeft, Minus, Plus } from "lucide-react";
import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import type { ReactNode } from "react";
import { catalogueHref } from "@/catalogue/href";
import { ScalarValue } from "@/components/catalogue-entry";
import { ImagePlaceholder } from "@/components/image-placeholder";
import { MockMarker, SyntheticNotice } from "@/components/mock-label";
import { localize, textLang, type Locale } from "@/i18n/locale";
import { format, MESSAGES, type Dictionary } from "@/i18n/messages";
import type {
  BrandField, ConcentrationField, FieldPath, NameField, NoteField, NotePath, Profile, Provenance, YearField,
} from "@/read/contract";
import { ExtrasBlock, reader } from "@/server/reader";
import { CatalogueUnavailable } from "./catalogue-unavailable";

export type DetailProps = { readonly params: Promise<{ readonly ref: string }> };
type FieldAt = { name: NameField; brand: BrandField; concentration: ConcentrationField; release_year: YearField } & { [P in NotePath]: NoteField<P> };

/** The validator guarantees all eight paths, each with its own shape. */
const fieldAt = <P extends FieldPath>(profile: Profile, path: P) => profile.fields.find((f) => f.path === path) as FieldAt[P];

const heading = (profile: Profile, t: Dictionary) => {
  const name = fieldAt(profile, "name");
  if (name.state === "usable") return name.value;
  return name.state === "unknown" ? t.catalogue.notRecorded : t.catalogue.notAvailable;
};

export async function detailMetadata(locale: Locale, { params }: DetailProps): Promise<Metadata> {
  const t = MESSAGES[locale];
  const result = await reader.profile((await params).ref);
  // The unavailable views supply their own title.
  return result.outcome === "ok" ? { title: format(t.titles.detail, { name: heading(result.data, t) }) } : {};
}

const LAYERS = [
  ["notes.top", "top", "I"],
  ["notes.heart", "heart", "II"],
  ["notes.base", "base", "III"],
] as const;

/**
 * One note list. Unknown, not available, reported and reported-but-empty are four different sentences.
 * A reported list is always marked as possibly incomplete, because the contract has no closed list.
 */
function NoteLayer({ field, locale, t, linked }: { field: NoteField; locale: Locale; t: Dictionary; linked: boolean }) {
  const c = t.catalogue;
  if (field.state !== "incomplete" || field.value.length === 0) {
    const text = field.state === "unknown" ? c.notRecorded : field.state === "unavailable" ? c.notAvailable : c.incompleteEmpty;
    return (
      <p className={`flex min-h-11 items-center ${field.state === "incomplete" ? "" : "text-text-secondary italic"}`} data-field={field.state}>
        {text}
      </p>
    );
  }
  return (
    <div data-field="incomplete">
      <ul className="flex flex-wrap gap-x-8">
        {field.value.map((note) => {
          const name = <span lang={textLang(note.name, locale)}>{note.name}</span>;
          return (
            <li key={note.id}>
              {linked ? (
                <Link
                  href={catalogueHref(localize(locale, "/explore"), { note: note.id })}
                  prefetch={false}
                  data-focus-key={`note-${note.id}`}
                  className="link-action type-entry"
                >
                  {name}
                  <span className="sr-only">{t.detail.browseNote}</span>
                </Link>
              ) : (
                <span className="type-entry flex min-h-11 items-center">{name}</span>
              )}
            </li>
          );
        })}
      </ul>
      <p className="text-meta text-text-secondary mt-1">{c.incomplete}</p>
    </div>
  );
}

function Row({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="record-row border-divider border-b py-3">
      <dt className="text-meta text-text-secondary">{label}</dt>
      <dd>{children}</dd>
    </div>
  );
}

/** Each kind of provenance in its own words. A synthetic record never borrows the words of a reviewed one. */
function ProvenanceRows({ provenance, t }: { provenance: Provenance | null; t: Dictionary }) {
  const c = t.catalogue;
  if (!provenance) return null;
  const rows: readonly (readonly [string, string | null, boolean])[] =
    provenance.kind === "synthetic_fixture"
      ? [
          [c.kind, c.kindSynthetic, false],
          [c.source, c.sourceSynthetic, false],
          [t.detail.recordVersion, provenance.fixture_version, true],
          [t.detail.recordFor, provenance.authored_for, true],
        ]
      : [
          [c.kind, c.kindReviewed, false],
          [c.source, provenance.publisher, true],
          [c.licence, provenance.license_label, true],
          [c.attribution, provenance.attribution, true],
          [c.reviewedOn, provenance.reviewed_at.slice(0, 10), true],
          [c.rightsCheckedOn, provenance.rights_checked_at.slice(0, 10), true],
        ];
  return rows.map(([label, value, recorded]) =>
    value === null ? null : (
      <div key={label} className="contents">
        <dt>{label}</dt>
        <dd lang={recorded ? "en" : undefined}>{value}</dd>
      </div>
    ),
  );
}

export async function DetailView({ locale, params }: DetailProps & { locale: Locale }) {
  const { ref } = await params;
  const result = await reader.profile(ref);
  if (result.outcome === "temporarily_unavailable") return <CatalogueUnavailable locale={locale} />;
  if (result.outcome !== "ok") notFound();

  const t = MESSAGES[locale];
  const c = t.catalogue;
  const profile = result.data;
  const { filters, extras } = reader.capabilities();
  const linked = filters.note !== undefined;
  const title = heading(profile, t);
  const name = fieldAt(profile, "name");
  const nameLang = name.state === "usable" ? textLang(title, locale) : undefined;
  const explore = localize(locale, "/explore");

  return (
    <>
      <SyntheticNotice />
      <div className="wrap pt-6 w1024:pt-10">
        <nav aria-label={t.detail.breadcrumb}>
          <ol className="text-meta flex flex-wrap items-center gap-x-3">
            <li>
              <Link href={explore} prefetch={false} data-focus-key="breadcrumb" className="link-action">
                {t.detail.explore}
              </Link>
            </li>
            <li aria-hidden="true" className="text-text-secondary">
              /
            </li>
            <li aria-current="page" lang={nameLang} className="text-text-secondary line-clamp-1 min-w-0">
              {title}
            </li>
          </ol>
        </nav>

        <div className="mt-4 grid grid-cols-1 gap-y-8 w1024:mt-6 w1024:grid-cols-12 w1024:grid-rows-[auto_1fr] w1024:gap-x-6">
          <div className="w1024:col-span-5 w1024:col-start-8 w1024:ps-6">
            <MockMarker />
            <h1 lang={nameLang} className={`${title.length > 80 ? "type-section" : "type-page"} mt-4`}>
              {title}
            </h1>
          </div>

          <div className="min-w-0 w1024:col-span-7 w1024:col-start-1 w1024:row-span-2 w1024:row-start-1">
            <ImagePlaceholder name={title} locale={locale} className="aspect-[4/3] w1024:aspect-square" />
          </div>

          <div className="w1024:col-span-5 w1024:col-start-8 w1024:ps-6">
            <dl className="record-sheet rule-section" data-record-sheet>
              <Row label={c.brand}>
                <ScalarValue field={fieldAt(profile, "brand")} locale={locale} t={t} />
              </Row>
              <Row label={c.concentration}>
                <ScalarValue field={fieldAt(profile, "concentration")} locale={locale} t={t} />
              </Row>
              <Row label={c.releaseYear}>
                <ScalarValue field={fieldAt(profile, "release_year")} locale={locale} t={t} />
              </Row>
            </dl>
            <Link href={localize(locale, "/notes")} prefetch={false} data-focus-key="all-notes" className="link-action type-control mt-4">
              {t.detail.allNotes}
            </Link>
          </div>
        </div>

        <section className="mt-12 w768:mt-16 w1024:mt-24" aria-labelledby="layers-heading">
          <div className="flex flex-wrap items-baseline justify-between gap-x-8 gap-y-2">
            <h2 id="layers-heading" className="type-section">
              {t.detail.layersHeading}
            </h2>
            <p className="text-meta text-text-secondary">{t.detail.layersNote}</p>
          </div>
          <div className="rule-section mt-6">
            {LAYERS.map(([path, key, numeral]) => (
              <div
                key={key}
                data-layer={key}
                className="border-divider grid grid-cols-1 gap-y-2 border-b py-6 w768:grid-cols-[minmax(0,1fr)_minmax(0,3fr)] w768:gap-x-6 w1024:py-8"
              >
                <h3 className="type-section flex items-baseline gap-4">
                  <span aria-hidden="true" className="numeral text-bronze-700 w-8 flex-none text-[1.125rem]">
                    {numeral}
                  </span>
                  {t.layers[key]}
                </h3>
                <NoteLayer field={fieldAt(profile, path)} locale={locale} t={t} linked={linked} />
              </div>
            ))}
          </div>
        </section>

        <section data-layer="general" aria-labelledby="general-heading" className="mt-12 w768:mt-16">
          <h2 id="general-heading" className="type-entry">
            {t.layers.generalNotes}
          </h2>
          <p className="text-meta text-text-secondary mt-1">{c.generalNote}</p>
          <div className="mt-2">
            <NoteLayer field={fieldAt(profile, "notes.general")} locale={locale} t={t} linked={linked} />
          </div>
        </section>

        {extras && <ExtrasBlock profileId={profile.profile_id} locale={locale} />}

        <details className="disclosure group border-divider mt-12 border-y w768:mt-16">
          <summary className="flex min-h-14 cursor-pointer items-center justify-between gap-4 font-medium">
            {c.about}
            <Plus aria-hidden="true" size={20} strokeWidth={1.5} className="group-open:hidden" />
            <Minus aria-hidden="true" size={20} strokeWidth={1.5} className="hidden group-open:block" />
          </summary>
          <dl className="bg-gold-50 text-meta mb-6 grid grid-cols-[minmax(0,1fr)_minmax(0,2fr)] gap-x-6 gap-y-2 p-4 w768:grid-cols-[minmax(0,1fr)_minmax(0,5fr)] [&_dd]:min-w-0 [&_dd]:break-words [&_dt]:text-text-secondary">
            <ProvenanceRows provenance={profile.fields.find((f) => f.provenance)?.provenance ?? null} t={t} />
            <dt>{t.detail.recordId}</dt>
            <dd lang="en">{profile.profile_id}</dd>
          </dl>
        </details>

        <Link href={explore} prefetch={false} data-focus-key="back" className="link-action type-control group mt-8 gap-2">
          <ArrowLeft aria-hidden="true" size={16} strokeWidth={1.5} className="arrow-nudge-back" />
          {t.detail.back}
        </Link>
      </div>
    </>
  );
}
