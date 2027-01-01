/** U7A-06: the closed live build shows its one message and nothing else. Run with E2E_BUILD=live and E2E_ORIGIN. */
import { expect, raw, ready, test } from "../helpers";
import { LT, PN, V12 } from "../nodata/preview";

for (const lang of ["en", "th"] as const) {
  for (const logical of ["", "/explore", "/notes", "/about", "/explore?page=invalid", "/explore?family=mock-family-soft"]) {
    const path = `${lang === "th" ? "/th" : ""}${logical}` || "/";
    test(`${path} says only that the catalogue is temporarily unavailable`, async ({ page }) => {
      const { status, body } = await raw("GET", path);
      expect(status).toBe(200);
      expect(body).toContain(`<html lang="${lang}"`);
      for (const text of [PN.en, PN.th, LT(41).en, LT(41).th, LT(28).en, LT(28).th]) expect(body).not.toContain(text);
      await ready(page, path);
      const c = V12[lang].catalogue;
      expect((await page.locator("main").innerText()).split("\n").filter(Boolean)).toEqual([c.unavailable, c.unavailableText]);
      await expect(page.locator("main :is(a, button, input, img)")).toHaveCount(0);
    });
  }

  test(`the ${lang} 404 is as it was, without PN-1`, async () => {
    const { status, body } = await raw("GET", `${lang === "th" ? "/th" : ""}/nope`);
    expect(status).toBe(404);
    expect(body).toContain(V12[lang].catalogue.unavailable);
    for (const text of [PN.en, PN.th, LT(41).en, LT(41).th]) expect(body).not.toContain(text);
  });
}
