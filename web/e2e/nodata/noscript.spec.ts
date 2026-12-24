/** Plan 10.1: cases N-1 to N-7 with JavaScript switched off, in both languages, at 375 and 1280 px. */
import { expect, ORIGIN, test } from "../helpers";
import { at, LANGS, LT, MISSING, PAGES, plain, PN, V12 } from "./preview";

for (const width of [375, 1280]) {
  for (const lang of LANGS) {
    const t = V12[lang];
    const base = at(lang, "/explore");
    const other = lang === "en" ? "th" : "en";
    test.describe(`${width}px ${lang}`, () => {
      test("N-1 the four pages are complete", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        for (const { path, h1, logical } of PAGES.filter((p) => p.lang === lang)) {
          await page.goto(path);
          await expect(page.locator("html")).toHaveAttribute("lang", lang);
          await expect(page.locator("h1")).toHaveText(h1);
          for (const text of [PN[lang], LT(28)[lang]]) await expect(page.locator("main").getByText(text, { exact: true })).toBeVisible();
          if (logical === "/") await expect(page.getByRole("img", { name: LT(3)[lang] })).toBeVisible();
          if (logical === "/") await expect(page.locator(".folio-layer p").first()).toBeVisible();
        }
        await context.close();
      });

      test("N-2 header and footer links lead to every page, and no menu button is offered", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        await page.goto(at(lang, "/"));
        await expect(page.getByRole("button", { name: t.nav.menu, exact: true })).toHaveCount(0);
        for (const [key, logical] of [["explore", "/explore"], ["notes", "/notes"], ["about", "/about"], ["home", "/"]] as const) {
          await page.getByRole("navigation", { name: t.nav.primary }).getByRole("link", { name: t.nav[key], exact: true }).click();
          await expect(page).toHaveURL(`${ORIGIN}${at(lang, logical)}`);
        }
        for (const [name, hash] of [[t.footer.about, ""], [LT(29)[lang], "#scope"], [LT(30)[lang], "#credits"]] as const) {
          await page.locator("footer").getByRole("link", { name, exact: true }).click();
          await expect(page).toHaveURL(`${ORIGIN}${at(lang, "/about")}${hash}`);
        }
        await context.close();
      });

      test("N-3 a search keeps its text and says that nothing is ready; N-6 the language link after it", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        await page.goto(base);
        await page.locator("main form input").fill("rose");
        await page.locator("main form").getByRole("button", { name: t.catalogue.search }).click();
        await expect(page).toHaveURL(new RegExp(`${base}\\?page=[\\w-]{22}$`));
        const state = page.locator("[data-state='empty']");
        await expect(state).toContainText(LT(41)[lang]);
        await expect(state).toContainText(LT(42)[lang]);
        await expect(page.locator("main form input")).toHaveValue("rose");
        await page.locator(`footer a[hreflang="${other}"]`).click();
        await expect(page).toHaveURL(`${ORIGIN}${at(other, "/explore")}`);
        await expect(page.locator("main form input")).toHaveValue("");
        await page.goBack();
        await state.getByRole("link", { name: LT(38)[lang] }).click();
        await expect(page).toHaveURL(`${ORIGIN}${at(lang, "/about")}`);
        await context.close();
      });

      test("N-4 a refused search is explained and leads back", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        await page.goto(base);
        const box = page.locator("main form input");
        await box.evaluate((el) => el.removeAttribute("maxlength"));
        await box.fill("x".repeat(129));
        await box.press("Enter");
        const state = page.locator("[data-state='invalid-request']");
        await expect(state).toContainText(t.catalogue.refused);
        await expect(state).toContainText(t.catalogue.refusedText);
        await state.getByRole("link", { name: t.catalogue.refusedAction }).click();
        await expect(page).toHaveURL(`${ORIGIN}${base}`);
        await context.close();
      });

      test("N-5 an old search and a mock filter show the empty catalogue", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        for (const query of [`page=${"A".repeat(22)}`, "family=mock-family-soft&sort=name_desc"]) {
          await page.goto(`${base}?${query}`);
          await expect(page.locator("[data-state='empty']")).toContainText(LT(41)[lang]);
          await expect(page.locator("[data-state='empty']")).toContainText(LT(42)[lang]);
        }
        await context.close();
      });

      test("N-6 the language links keep the page, also on the 404", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        for (const logical of ["/", "/explore", "/notes", "/about", "/nope"]) {
          await page.goto(at(lang, logical));
          await page.locator(`header a[hreflang="${other}"]:visible`).click();
          await expect(page).toHaveURL(`${ORIGIN}${at(other, logical)}`);
          await expect(page.locator("html")).toHaveAttribute("lang", other);
        }
        await context.close();
      });

      test("N-7 the 404 is complete and leads on", async ({ browser }) => {
        const { context, page } = await plain(browser, width);
        for (const path of MISSING) {
          const response = await page.goto(at(lang, path));
          expect(response!.status(), path).toBe(404);
          await expect(page.locator("html")).toHaveAttribute("lang", lang);
          await expect(page.locator("[data-preview-notice]")).toHaveText(PN[lang]);
          await expect(page.locator("main")).toContainText(LT(33)[lang]);
          await page.getByRole("link", { name: LT(34)[lang], exact: true }).click();
          await expect(page).toHaveURL(`${ORIGIN}${base}`);
        }
        await context.close();
      });
    });
  }
}
