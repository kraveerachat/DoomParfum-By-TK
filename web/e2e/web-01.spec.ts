/** DPT-PLAN-016 section 6: WEB-01 in the shared card (U7A-09), and the two tests that V1.2 lacked (U7A-10). */
import { expect, focused, noteRef, ORIGIN, ready, test } from "./helpers";

for (const [lang, path, picture] of [
  ["English", "/explore", "Image not available"],
  ["Thai", "/th/explore", "ไม่มีภาพให้แสดง"],
] as const) {
  test(`WEB-01: the spoken name of every card starts with the perfume name (${lang})`, async ({ page }) => {
    await ready(page, path);
    const cards = await page.locator("[data-entry]").all();
    expect(cards).toHaveLength(10);
    for (const card of cards) {
      const name = (await card.locator("h3").innerText()).trim();
      const link = card.getByRole("link");
      await expect(link).toHaveCount(1);
      await expect(link).toHaveAccessibleName(`${name} ${picture}`);
      // The picture text stays visible, and the picture stays above the title.
      await expect(card.getByText(picture)).toBeVisible();
      const [image, title] = [(await card.locator("[data-image-placeholder]").boundingBox())!, (await card.locator("h3").boundingBox())!];
      expect(image.y + image.height).toBeLessThanOrEqual(title.y);
      expect(image.width).toBeCloseTo((await link.boundingBox())!.width, 0);
    }
  });

  test(`WEB-01: Tab visits the cards once each, in reading order (${lang})`, async ({ page }) => {
    await ready(page, path);
    const ids = await page.locator("[data-entry]").evaluateAll((els) => els.map((e) => `entry-${(e as HTMLElement).dataset.entry}`));
    await page.locator("[data-entry] a").first().focus();
    const visited = [await focused(page)];
    for (let i = 1; i < ids.length; i += 1) {
      await page.keyboard.press("Tab");
      visited.push(await focused(page));
    }
    expect(visited).toEqual(ids);
  });
}

test("U7A-10: without JavaScript the language switch keeps filters and order, both ways", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, baseURL: ORIGIN });
  const page = await context.newPage();
  const query = `?note=${noteRef(12)}&family=mock-family-hollow&sort=name_desc`;
  const order = () => page.locator("[data-entry]").evaluateAll((els) => els.map((e) => (e as HTMLElement).dataset.entry));
  await page.goto(`/explore${query}`);
  const shown = await order();
  expect(shown.length).toBeGreaterThan(1);
  await page.locator('header a[hreflang="th"]:visible').click();
  await expect(page).toHaveURL(`${ORIGIN}/th/explore${query}`);
  await expect(page.locator("html")).toHaveAttribute("lang", "th");
  await expect(page.locator("main select[name='family']")).toHaveValue("mock-family-hollow");
  await expect(page.locator("main select[name='note']")).toHaveValue(noteRef(12));
  await expect(page.locator("main select[name='sort']")).toHaveValue("name_desc");
  expect(await order()).toEqual(shown);
  await page.locator('header a[hreflang="en"]:visible').click();
  await expect(page).toHaveURL(`${ORIGIN}/explore${query}`);
  expect(await order()).toEqual(shown);
  await context.close();
});

test("U7A-10: without JavaScript a wrong filter is explained in Thai, with a way back", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, baseURL: ORIGIN });
  const page = await context.newPage();
  await page.goto("/th/explore?family=nope");
  await expect(page.locator("html")).toHaveAttribute("lang", "th");
  const state = page.locator("[data-state='invalid-filter']");
  await expect(state.getByRole("heading")).toHaveText("ใช้ตัวกรองนี้ไม่ได้");
  await expect(state).toContainText("ลิงก์นี้ใช้ตัวกรองหรือลำดับการเรียงที่แคตตาล็อกไม่รองรับ");
  await expect(page.locator("[data-entry]")).toHaveCount(0);
  await state.getByRole("link", { name: "ล้างตัวกรอง" }).click();
  await expect(page).toHaveURL(`${ORIGIN}/th/explore`);
  await expect(page.locator("[data-entry]")).toHaveCount(10);
  await context.close();
});
