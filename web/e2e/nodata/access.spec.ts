/** Plan 5.5 (U7A-11), automatic part: screen sizes, keyboard, targets, contrast. It does not replace a person with a screen reader. */
import AxeBuilder from "@axe-core/playwright";
import type { Page } from "@playwright/test";
import { expect, focused, noOverflow, ready, search, test } from "../helpers";
import { at, LANGS, LT, PAGES, PN, V12 } from "./preview";

const axe = async (page: Page) =>
  (await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze()).violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(" ")}`);
const ALL = [...PAGES.map((p) => p.path), "/explore?page=invalid", "/th/explore?page=invalid", "/nope", "/th/nope"];
const ignore404 = (problems: string[]) => problems.splice(0, problems.length, ...problems.filter((p) => !/status of 404/.test(p)));
const restyle = (page: Page, css: string) =>
  page.evaluate((text) => {
    const sheet = new CSSStyleSheet();
    sheet.replaceSync(text);
    document.adoptedStyleSheets = [sheet];
  }, css);

for (const path of ALL) {
  test(`axe and heading order ${path}`, async ({ page, problems }) => {
    await ready(page, path);
    expect(await axe(page)).toEqual([]);
    const levels = await page.locator("main :is(h1,h2,h3,h4)").evaluateAll((els) => els.map((e) => Number(e.tagName[1])));
    expect(levels[0]).toBe(1);
    expect(levels.filter((l) => l === 1)).toHaveLength(1);
    levels.forEach((l, i) => expect(l - (levels[i - 1] ?? 0), path).toBeLessThanOrEqual(1));
    ignore404(problems);
  });
}

for (const [width, height] of [[320, 640], [375, 812], [768, 1024], [1024, 768], [1280, 900], [1440, 900]] as const) {
  test(`${width}x${height}: no sideways scrolling, 44px targets, the notice in full`, async ({ page, problems }) => {
    await page.setViewportSize({ width, height });
    for (const path of ALL) {
      await ready(page, path);
      expect(await noOverflow(page), path).toEqual({ scroll: 0, bad: [] });
      const small = await page.locator("button:visible, input:visible, a[href]:visible").evaluateAll((els) =>
        els.filter((el) => !el.matches("a[href='#main-content']")).map((el) => ({ t: el.outerHTML.slice(0, 90), w: el.getBoundingClientRect().width, h: el.getBoundingClientRect().height })).filter((b) => b.h < 43.5 || b.w < 43.5));
      expect(small, path).toEqual([]);
      const notice = page.locator("[data-preview-notice]");
      await expect(notice).toBeInViewport({ ratio: 1 });
      expect(await notice.evaluate((el) => [el.scrollWidth - el.clientWidth, el.scrollHeight - el.clientHeight])).toEqual([0, 0]);
    }
    ignore404(problems);
  });
}

for (const [label, width, css] of [
  ["200% text at 1280", 1280, "html{font-size:200%}"],
  ["200% text at 375", 375, "html{font-size:200%}"],
  ["400% zoom of 1280 (320 CSS px)", 320, "html{font-size:100%}"],
  ["text spacing at 320", 320, "*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}"],
] as const) {
  test(label, async ({ page, problems }) => {
    await page.setViewportSize({ width, height: 800 });
    for (const path of ALL) {
      await ready(page, path);
      await restyle(page, css);
      await page.waitForTimeout(50);
      expect(await noOverflow(page), path).toEqual({ scroll: 0, bad: [] });
    }
    ignore404(problems);
  });
}

for (const lang of LANGS) {
  const t = V12[lang];
  test(`keyboard (${lang}): skip link, header, page, footer in this order, each with a visible focus`, async ({ page }) => {
    await ready(page, at(lang, "/explore"));
    const places: string[] = [];
    const total = await page.locator("a[href]:visible, button:visible, input:visible").count();
    for (let i = 0; i < total; i += 1) {
      await page.keyboard.press("Tab");
      const now = await page.evaluate(() => {
        const el = document.activeElement!;
        const s = getComputedStyle(el);
        return { place: el.closest("header, main, footer")?.tagName ?? "SKIP", visible: s.outlineStyle === "solid" && parseFloat(s.outlineWidth) >= 2, tag: el.outerHTML.slice(0, 80) };
      });
      expect(now.visible, now.tag).toBe(true);
      if (places.at(-1) !== now.place) places.push(now.place);
    }
    expect(places).toEqual(["SKIP", "HEADER", "MAIN", "FOOTER"]);
  });

  test(`keyboard (${lang}): a search from the skip link to its result, without the mouse`, async ({ page }) => {
    await ready(page, at(lang, "/explore"));
    await page.keyboard.press("Tab");
    await page.keyboard.press("Enter");
    await expect(page.locator("#main-content")).toBeFocused();
    await page.keyboard.press("Tab");
    const box = page.locator("main form input");
    await expect(box).toBeFocused();
    await expect(box).toHaveAccessibleName(t.catalogue.searchLabel);
    await expect(box).toHaveAccessibleDescription(t.catalogue.searchHelp);
    await search(page, "rose");
    await expect(page.getByRole("heading", { name: LT(41)[lang] })).toBeVisible();
  });

  test(`windows (${lang}): menu, search and profile hold the focus, close with Escape and give it back`, async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 800 });
    await page.emulateMedia({ reducedMotion: "reduce" });
    await ready(page, at(lang, "/notes"));
    for (const [name, title] of [[t.nav.menu, t.nav.menuTitle], [LT(25)[lang], t.search.title], [LT(26)[lang], t.profile.title]] as const) {
      const button = page.locator("header").getByRole("button", { name, exact: true });
      await button.focus();
      await page.keyboard.press("Enter");
      const dialog = page.getByRole("dialog", { name: title });
      await expect(dialog).toBeVisible();
      expect(await axe(page), title).toEqual([]);
      for (let i = 0; i < 12; i += 1) {
        await page.keyboard.press(i % 5 === 4 ? "Shift+Tab" : "Tab");
        expect(await page.evaluate(() => !!document.activeElement?.closest("[role='dialog']")), title).toBe(true);
      }
      await expect(dialog.getByRole("button", { name: t.nav.close })).toBeInViewport();
      await page.keyboard.press("Escape");
      await expect(page.getByRole("dialog")).toHaveCount(0);
      await expect(button).toBeFocused();
    }
    await page.locator("header").getByRole("button", { name: LT(26)[lang] }).click();
    await expect(page.getByRole("dialog")).toContainText(LT(27)[lang]);
  });

  test(`spoken structure (${lang}): one description for the large drawing, silent ornaments, marked foreign words`, async ({ page }) => {
    await ready(page, at(lang, "/"));
    await expect(page.getByRole("img")).toHaveCount(1);
    await expect(page.getByRole("img")).toHaveAccessibleName(LT(3)[lang]);
    // The accessibility tree reads PN-1 before the main heading.
    const tree = await page.locator("main").ariaSnapshot();
    expect(tree.indexOf(PN[lang])).toBeGreaterThan(-1);
    expect(tree.indexOf(PN[lang])).toBeLessThan(tree.indexOf("heading"));
    expect(tree).not.toMatch(/\bI{1,3}\b/);
    const unmarked = await page.evaluate((pageLang) => {
      const bad: string[] = [];
      const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (walk.nextNode()) {
        const el = walk.currentNode.parentElement!;
        const text = walk.currentNode.textContent!.trim();
        if (!text || el.closest("script, style")) continue;
        const own = el.closest("[lang]")!.getAttribute("lang");
        const thai = /[\u0E00-\u0E7F]/.test(text);
        if (pageLang === "en" ? thai && own !== "th" : thai && own !== "th") bad.push(text);
      }
      return bad;
    }, lang);
    expect(unmarked).toEqual([]);
  });
}

test("reduced motion and forced colours are respected", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce", forcedColors: "active" });
  await ready(page, "/");
  await expect(page.locator("[data-armed]")).toHaveCount(0);
  expect(await page.evaluate(() => document.getAnimations().filter((a) => (a.effect!.getComputedTiming().duration as number) > 1).length)).toBe(0);
  await expect(page.locator("[data-preview-notice]")).toBeVisible();
  await page.locator("main").getByRole("link", { name: LT(2).en }).focus();
  expect(await focused(page)).toBe("hero-explore");
  expect(await page.evaluate(() => getComputedStyle(document.activeElement!).outlineStyle)).toBe("solid");
});

test("the large drawing and the page shift within the V1.2 budget", async ({ page }) => {
  for (const { path } of PAGES) {
    await page.addInitScript(() => {
      Object.assign(window, { cls: 0 });
      new PerformanceObserver((list) => {
        for (const e of list.getEntries() as unknown as { value: number; hadRecentInput: boolean }[]) if (!e.hadRecentInput) (window as unknown as { cls: number }).cls += e.value;
      }).observe({ type: "layout-shift", buffered: true });
    });
    await ready(page, path);
    expect(await page.evaluate(() => (window as unknown as { cls: number }).cls), path).toBeLessThanOrEqual(0.1);
  }
});
