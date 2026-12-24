import type { Metadata } from "next";
import { notFound } from "next/navigation";
import type { Locale } from "@/i18n/locale";

export type DetailProps = { readonly params: Promise<{ readonly ref: string }> };

/** No record exists here. The proxy already answers every record address with the 404 page; this is the second lock. */
export const detailMetadata = (...[]: [Locale, DetailProps]): Metadata => ({});

export function DetailView({}: DetailProps & { locale: Locale }): never {
  notFound();
}
