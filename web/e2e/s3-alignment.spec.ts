import { expect, ready, test } from "./helpers";

// IMP-WEB-02 S3: alignment defects found in the Impeccable critique of the CP5 candidate.

for (const width of [1440, 390, 320]) {
  for (const path of ["/perfume/00000001-0000-4000-8000-000000000001", "/th/perfume/00000001-0000-4000-8000-000000000003"]) {
    test(`T3 record sheet values start on one column (${path}, ${width})`, async ({ page }) => {
      await page.setViewportSize({ width, height: 900 });
      await ready(page, path);
      const starts = await page.locator("[data-record-sheet] dd").evaluateAll((dds) => dds.map((dd) => Math.round(dd.getBoundingClientRect().left)));
      expect(starts).toHaveLength(3);
      expect(new Set(starts).size).toBe(1);
      const room = await page.locator("[data-record-sheet] dd").first().evaluate((dd) => dd.getBoundingClientRect().width);
      expect(room).toBeGreaterThan(120);
      // Two columns where they fit; a label above its value on the smallest phones.
      const beside = await page.locator("[data-record-sheet] > div").first().evaluate((row) => {
        return row.querySelector("dd")!.getBoundingClientRect().left > row.querySelector("dt")!.getBoundingClientRect().right;
      });
      expect(beside).toBe(width > 320);
    });
  }
}

test("T3 record sheet stacks under 200% text at 320 without sideways scroll", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 800 });
  await ready(page, "/perfume/00000001-0000-4000-8000-000000000011");
  await page.evaluate(() => document.documentElement.style.setProperty("font-size", "200%"));
  const [stacked, scroll] = await page.evaluate(() => {
    const row = document.querySelectorAll("[data-record-sheet] > div")[1]!;
    const dt = row.querySelector("dt")!.getBoundingClientRect();
    const dd = row.querySelector("dd")!.getBoundingClientRect();
    return [dd.top >= dt.bottom - 1, document.documentElement.scrollWidth - document.documentElement.clientWidth] as const;
  });
  expect(stacked).toBe(true);
  expect(scroll).toBe(0);
});

test("T3 record sheet stacks from enlarged text alone at 390 (every row)", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await ready(page, "/perfume/00000001-0000-4000-8000-000000000001");
  const rows = () =>
    page.locator("[data-record-sheet] > div").evaluateAll((divs) =>
      divs.map((row) => row.querySelector("dd")!.getBoundingClientRect().top >= row.querySelector("dt")!.getBoundingClientRect().bottom - 1),
    );
  expect(await rows()).toEqual([false, false, false]);
  await page.evaluate(() => document.documentElement.style.setProperty("font-size", "200%"));
  await expect.poll(rows).toEqual([true, true, true]);
  expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
});

for (const path of ["/", "/th"]) {
  test(`footer language names start on the footer column (${path})`, async ({ page }) => {
    await ready(page, path);
    const [links, lang] = await page.evaluate(() => [
      Math.round(document.querySelector("footer ul a")!.getBoundingClientRect().left),
      Math.round(document.querySelector("footer .lang-footer .lang-label")!.getBoundingClientRect().left),
    ]);
    expect(lang).toBe(links);
  });
}
