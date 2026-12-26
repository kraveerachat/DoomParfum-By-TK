/** Shared by the tests of the no-data preview (DPT-PLAN-016). Run with E2E_BUILD=nodata and E2E_ORIGIN. */
import { readFileSync } from "node:fs";
import { join } from "node:path";
import type { Browser, Page } from "@playwright/test";
import { catalogueEn, catalogueTh } from "../../src/i18n/catalogue-messages";
import { en, th } from "../../src/i18n/messages";
import { ORIGIN } from "../helpers";

type Pair = { en: string; th: string };
export const LANGS = ["en", "th"] as const;
export type Lang = (typeof LANGS)[number];
const table = JSON.parse(readFileSync(join(import.meta.dirname, "../../tests/nodata-approved-texts.json"), "utf8")) as Record<string, Pair & { used?: boolean }>;
/** An approved text by its number: LT(41).en, PN.th. */
export const LT = (n: number) => table[`LT-${String(n).padStart(2, "0")}`]!;
export const PN = table["PN-1"]!;
export const at = (lang: Lang, path: string) => (lang === "en" ? path : path === "/" ? "/th" : `/th${path}`);
export const V12 = { en: { ...en, catalogue: catalogueEn }, th: { ...th, catalogue: catalogueTh } };

export const PAGES = LANGS.flatMap((lang) =>
  ([["/", V12[lang].titles.home, V12[lang].home.h1], ["/explore", LT(35)[lang], LT(35)[lang]], ["/notes", V12[lang].titles.notes, V12[lang].titles.notes], ["/about", V12[lang].titles.about, V12[lang].about.h1]] as const).map(
    ([logical, title, h1]) => ({ lang, logical, path: at(lang, logical), title: `${title} · DoomParfum By TK`, h1 }),
  ),
);
/** A mock address, another record address, an unknown one, and a damaged one. */
export const MISSING = ["/perfume/00000001-0000-4000-8000-000000000001", "/perfume/12345678-1234-4234-8234-123456789012", "/nope", "/perfume/%E0%A4%A"];

const strings = (v: unknown): string[] => (typeof v === "string" ? [v] : Object.values(v as object).flatMap(strings));
/** Every approved text: the used live texts, PN-1, and the V1.2 texts without a mock word. */
export function approved(lang: Lang): Set<string> {
  const live = Object.entries(table).filter(([id, t]) => id === "PN-1" || t.used).map(([, t]) => t[lang]);
  const shared = strings(V12[lang]).filter((t) => !/\bmock\b|synthetic|fictional|จำลอง|สมมติ/i.test(t));
  const layers = V12[lang].layers;
  const drawings = [layers.top, layers.heart, layers.base].map((l) => V12[lang].home.folioDrawing.replace("{layer}", l));
  return new Set([...live, ...shared, ...drawings, "DOOMPARFUM", "BY TK"]);
}

/** Every text written for the website that a visitor can see or hear, in the page as it is now. */
export const written = (page: Page) =>
  page.evaluate(() => {
    const found: string[] = [document.querySelector<HTMLMetaElement>("meta[name='description']")?.content ?? ""];
    const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      if (walk.currentNode.parentElement?.closest("script, style, noscript, .numeral[aria-hidden='true']")) continue;
      found.push(walk.currentNode.textContent ?? "");
    }
    for (const el of document.querySelectorAll("body *")) {
      for (const name of ["aria-label", "aria-description", "aria-roledescription", "aria-valuetext", "alt", "title", "placeholder"]) found.push(el.getAttribute(name) ?? "");
    }
    return [...new Set(found.map((t) => t.trim()).filter(Boolean))];
  });

export async function plain(browser: Browser, width: number) {
  const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width, height: 900 }, baseURL: ORIGIN });
  return { context, page: await context.newPage() };
}
