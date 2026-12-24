/** U7A-01, -02, -03, -04 and -12 on the finished no-data preview. */
import { expect, ORIGIN, raw, ready, search, send, settled, test } from "../helpers";
import { approved, at, LANGS, LT, MISSING, PAGES, PN, V12, written } from "./preview";

const readable = (html: string) => html.replace(/<script\b[\s\S]*?<\/script>/g, "");
const unescape = (html: string) => html.replaceAll("&quot;", '"').replaceAll("&#x27;", "'").replaceAll("&amp;", "&");
const ignore404 = (problems: string[]) => problems.splice(0, problems.length, ...problems.filter((p) => !/status of 404/.test(p)));

for (const { lang, path, title, h1 } of PAGES) {
  test(`U7A-01: ${path} is complete in its first response`, async () => {
    const { status, body } = await raw("GET", path);
    expect(status).toBe(200);
    const html = unescape(readable(body));
    expect(html).toContain(`<html lang="${lang}"`);
    expect(html).toContain(`<title>${title}</title>`);
    expect(html.match(/<h1[\s>]/g)).toHaveLength(1);
    const main = /<main[\s\S]*<\/main>/.exec(html)![0];
    for (const text of [PN[lang], LT(28)[lang], h1]) expect(main).toContain(text);
    expect(main.replace(/<[^>]+>/g, "\n").trim().startsWith(PN[lang])).toBe(true);
  });

  test(`U7A-02: every text on ${path} and in its windows is an approved one`, async ({ page }) => {
    const known = approved(lang);
    const other = approved(lang === "en" ? "th" : "en");
    await ready(page, path);
    const check = async (where: string) => {
      const texts = await written(page);
      expect(texts.length).toBeGreaterThan(15);
      // The language links name the other language in its own words.
      expect(texts.filter((t) => !known.has(t) && !(/^(English|ภาษาไทย)$/.test(t) && other.has(t))), where).toEqual([]);
    };
    await check("page");
    for (const [name, width] of [[LT(25)[lang], 1280], [LT(26)[lang], 1280], [V12[lang].nav.menu, 375]] as const) {
      await page.setViewportSize({ width, height: 800 });
      await page.locator("header").getByRole("button", { name, exact: true }).click();
      await expect(page.getByRole("dialog")).toBeVisible();
      await check(name);
      await page.keyboard.press("Escape");
      await expect(page.getByRole("dialog")).toHaveCount(0);
    }
  });
}

test("section 5: each page holds what the plan lists, and nothing that belongs to the mock", async ({ page }) => {
  const expected: Record<string, readonly number[]> = {
    "/": [1, 2, 4, 5, 6, 7, 8, 9], "/explore": [35, 38, 39, 41, 42], "/notes": [10, 11, 12, 13, 14], "/about": [15, 16, 18, 19, 20, 21, 22],
  };
  for (const { lang, logical, path } of PAGES) {
    await ready(page, path);
    const text = await page.locator("main").innerText();
    for (const n of expected[logical]!) expect(text, `${path} LT-${n}`).toContain(LT(n)[lang]);
    expect(text).not.toContain(LT(17)[lang]);
    await expect(page.locator("[data-entry], [data-mock-marker], [data-synthetic-notice], main select, [data-note], article")).toHaveCount(0);
    await expect(page.locator("[data-preview-notice]")).toBeVisible();
    expect(await page.locator("main img").evaluateAll((els) => els.map((e) => new URL((e as HTMLImageElement).src).pathname))).toEqual(
      logical === "/" ? ["/studies/hero.svg", "/studies/folio-top.svg", "/studies/folio-heart.svg", "/studies/folio-base.svg"] : [],
    );
  }
});

for (const lang of LANGS) {
  const c = V12[lang].catalogue;
  const empty = async (page: Parameters<typeof ready>[0]) => {
    const state = page.locator("[data-state='empty']");
    await expect(state.getByRole("heading", { level: 2 })).toHaveText(LT(41)[lang]);
    await expect(state.locator("p")).toHaveText(LT(42)[lang]);
    await expect(state.getByRole("link")).toHaveText(LT(38)[lang]);
    await expect(state.getByRole("link")).toHaveAttribute("href", at(lang, "/about"));
    await expect(page.locator("main [data-state]")).toHaveCount(1);
    await expect(page.locator("[data-result-status], main select, main nav")).toHaveCount(0);
    expect((await page.locator("main").innerText()).replace(/\s+/g, " ")).not.toMatch(/\d/);
  };

  test(`U7A-03 (${lang}): opening, searching, old searches and mock filters all say that nothing is ready`, async ({ page }) => {
    const base = at(lang, "/explore");
    const box = page.locator("main form").getByRole("textbox");
    await ready(page, base);
    await empty(page);
    await expect(box).toHaveValue("");
    // A search on the page: the same state, the text stays in the field and out of the address.
    await search(page, "rose");
    await empty(page);
    await expect(box).toHaveValue("rose");
    expect(page.url()).toMatch(new RegExp(`${base}\\?page=[\\w-]{22}$`));
    // A search in the search window.
    await page.getByRole("button", { name: LT(25)[lang] }).click();
    await page.getByRole("dialog").getByRole("textbox").fill("cedar");
    await send(page, () => page.keyboard.press("Enter"));
    await empty(page);
    await expect(box).toHaveValue("cedar");
    // An old address of a search.
    await ready(page, `${base}?page=${"A".repeat(22)}`);
    await empty(page);
    await expect(box).toHaveValue("");
    // Filters and the order of the mock, which leave the address.
    for (const query of ["family=mock-family-soft", "sort=name_desc", "brand=x&note=y&concentration=z", "family=a&family=b"]) {
      await ready(page, `${base}?${query}`);
      await empty(page);
      await expect(page).toHaveURL(`${ORIGIN}${base}`);
    }
  });

  test(`U7A-03 (${lang}): a refused search is explained and leads back`, async ({ page }) => {
    const base = at(lang, "/explore");
    await ready(page, base);
    await page.locator("main form input").evaluate((el) => el.removeAttribute("maxlength"));
    await search(page, "x".repeat(129));
    await expect(page).toHaveURL(`${ORIGIN}${base}?page=invalid`);
    const state = page.locator("[data-state='invalid-request']");
    await expect(state.getByRole("heading")).toHaveText(c.refused);
    await expect(state.locator("p")).toHaveText(c.refusedText);
    await expect(page.locator("[data-preview-notice]")).toHaveText(PN[lang]);
    await state.getByRole("link", { name: c.refusedAction }).click();
    await expect(page).toHaveURL(`${ORIGIN}${base}`);
    await expect(page.locator("[data-state='empty']")).toBeVisible();
  });

  test(`U7A-04 (${lang}): every record address and every unknown address is the localized 404`, async ({ page, problems }) => {
    const mock = Array.from({ length: 49 }, (_, i) => `/perfume/00000001-0000-4000-8000-${String(i + 1).padStart(12, "0")}`);
    for (const path of [...mock, ...MISSING, "/perfume/paper-study-a", "/studies/glass-h.svg", "/a/b/c", "/%2f%2fexample.test", "/_unavailable"]) {
      const { status, headers, body } = await raw("GET", at(lang, path));
      expect(status, path).toBe(404);
      expect(headers.location, path).toBeUndefined();
      expect(headers["cache-control"], path).toContain("no-store");
      expect(headers["x-robots-tag"], path).toContain("noindex");
      expect(headers["content-security-policy"], path).toMatch(/script-src 'self' 'nonce-/);
      const html = unescape(readable(body));
      expect(html, path).toContain(`<html lang="${lang}"`);
      expect(html.match(/<h1[\s>]/g), path).toHaveLength(1);
      for (const text of [PN[lang], LT(28)[lang], LT(33)[lang], LT(34)[lang], V12[lang].errors.unavailableTitle]) expect(html, path).toContain(text);
    }
    await ready(page, at(lang, "/nope"));
    const known = approved(lang);
    expect((await written(page)).filter((t) => !known.has(t) && !/^(English|ภาษาไทย)$/.test(t))).toEqual([]);
    await page.getByRole("link", { name: LT(34)[lang] }).click();
    await expect(page).toHaveURL(`${ORIGIN}${at(lang, "/explore")}`);
    ignore404(problems);
  });
}

test("U7A-12: every link of every page works, and every jump target exists", async ({ page, request }) => {
  const seen = new Set<string>();
  for (const { path } of PAGES) {
    await ready(page, path);
    for (const href of await page.locator("a[href]").evaluateAll((els) => els.map((e) => (e as HTMLAnchorElement).href))) seen.add(href);
  }
  expect(seen.size).toBeGreaterThan(20);
  const pages = new Map<string, string>();
  for (const href of seen) {
    const url = new URL(href);
    expect(url.origin).toBe(ORIGIN);
    if (!pages.has(url.pathname)) {
      const response = await request.get(url.pathname);
      expect(response.status(), href).toBe(200);
      pages.set(url.pathname, await response.text());
    }
    if (url.hash) expect(pages.get(url.pathname), href).toContain(`id="${url.hash.slice(1)}"`);
  }
});

test("U7A-12: the language switch keeps the page and its jump target", async ({ page }) => {
  for (const { lang, logical, path } of PAGES) {
    const other = lang === "en" ? "th" : "en";
    await ready(page, path);
    await page.locator(`header a[hreflang="${other}"]:visible`).click();
    await expect(page).toHaveURL(`${ORIGIN}${at(other, logical)}`);
    await expect(page.locator("html")).toHaveAttribute("lang", other);
  }
  await ready(page, "/about#credits");
  await expect(page.locator('header a[hreflang="th"]:visible')).toHaveAttribute("href", "/th/about#credits");
});

test("U7A-12: Back, reload and jump links work; nothing leaves this computer and nothing is stored", async ({ page, context }) => {
  const requests: string[] = [];
  page.on("request", (r) => requests.push(`${r.method()} ${r.url()}`));
  await ready(page, "/");
  for (const name of ["Explore", "Notes", "About", "Home"]) {
    await page.getByRole("navigation", { name: "Primary" }).getByRole("link", { name }).click();
    await expect(page.locator("h1")).toBeFocused();
  }
  await page.goBack();
  await expect(page).toHaveURL(`${ORIGIN}/about`);
  await page.locator("footer").getByRole("link", { name: LT(30).en, exact: true }).click();
  await expect(page).toHaveURL(`${ORIGIN}/about#credits`);
  await expect(page.locator("#credits")).toBeFocused();
  await expect(page.locator("#credits")).toBeInViewport();
  await page.locator("footer").getByRole("link", { name: LT(29).en, exact: true }).click();
  await expect(page.locator("#scope")).toBeFocused();
  await page.goBack();
  await expect(page).toHaveURL(`${ORIGIN}/about#credits`);

  await ready(page, "/explore");
  await search(page, "rose");
  const found = page.url();
  await page.getByRole("link", { name: LT(38).en }).click();
  await expect(page.locator("h1")).toBeFocused();
  await page.goBack();
  await expect(page).toHaveURL(found);
  await expect(page.getByRole("link", { name: LT(38).en })).toBeFocused();
  await expect(page.locator("main form input")).toHaveValue("rose");
  await page.reload();
  await settled(page);
  await expect(page.locator("main form input")).toHaveValue("rose");
  await expect(page.locator("[data-state='empty']")).toBeVisible();

  for (const r of requests) {
    expect(r).toMatch(new RegExp(`^(GET ${ORIGIN}/|POST ${ORIGIN}/explore$)`));
    expect(r).not.toContain("rose");
  }
  const stored = await page.evaluate(async () => [
    localStorage.length, sessionStorage.length, (await indexedDB.databases()).length, (await caches.keys()).length,
    (await navigator.serviceWorker.getRegistrations()).length, document.cookie.length,
  ]);
  expect(stored).toEqual([0, 0, 0, 0, 0, 0]);
  expect(await context.cookies()).toEqual([]);
});

for (const lang of LANGS) {
  test(`5.2 (${lang}): a page that fails shows PN-1, LT-32 and a Retry that recovers`, async ({ page, problems }) => {
    // The layers of Home start an observer with this threshold. The router has its own, which stays whole.
    await page.addInitScript(() => {
      const original = window.IntersectionObserver;
      Object.assign(window, { repair: () => Object.assign(window, { IntersectionObserver: original }) });
      window.IntersectionObserver = class extends original {
        constructor(callback: IntersectionObserverCallback, options?: IntersectionObserverInit) {
          if (options?.threshold === 0.1) throw new Error("probe");
          super(callback, options);
        }
      };
    });
    await page.goto(at(lang, "/"));
    const main = page.locator("main");
    await expect(main.getByRole("heading", { level: 1 })).toHaveText(V12[lang].errors.renderTitle);
    await expect(main).toContainText(LT(32)[lang]);
    await expect(page.locator("[data-preview-notice]")).toHaveText(PN[lang]);
    expect((await main.innerText()).startsWith(PN[lang])).toBe(true);
    await expect(main).not.toContainText("probe");
    await page.evaluate(() => (window as unknown as { repair: () => void }).repair());
    await main.getByRole("button", { name: V12[lang].errors.retry }).click();
    await expect(page.locator("h1")).toHaveText(V12[lang].home.h1);
    problems.length = 0;
  });
}

test("5.2: when even the frame fails, one page speaks both languages and starts with PN-1", async ({ page, problems }) => {
  // The frame measures its header with a ResizeObserver, so a broken one makes the root layout fail.
  await page.addInitScript(() => {
    window.ResizeObserver = class { constructor() { throw new Error("probe"); } } as unknown as typeof ResizeObserver;
  });
  await page.goto("/th/notes");
  await expect(page.locator("h1")).toHaveText("This page could not be shown");
  await expect(page.locator("header")).toHaveCount(0);
  const words = (text: string) => text.split(/\s+/).filter(Boolean).join(" ");
  expect(words(await page.locator("main").innerText())).toBe(words([
    PN.en, PN.th, V12.en.errors.renderTitle, LT(32).en, V12.th.errors.renderTitle, LT(32).th,
    `${V12.en.errors.retry} · ${V12.th.errors.retry}`, V12.en.errors.returnExplore, V12.th.errors.returnExplore,
  ].join(" ")));
  await expect(page.locator("main [lang='th']").first()).toHaveText(PN.th);
  problems.length = 0;
});
