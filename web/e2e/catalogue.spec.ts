/** DPT-PLAN-014 acceptance criteria that need a browser or the running server (V12-A03 to V12-A17). */
import AxeBuilder from "@axe-core/playwright";
import { entryNames, expect, noOverflow, noteRef, ORIGIN, raw, ready, record, search, send, test } from "./helpers";

const axe = (page: Parameters<typeof ready>[0]) => new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();

for (const [locale, next, first, more] of [
  ["", "Next page", "Back to first page", "More results available"],
  ["/th", "หน้าถัดไป", "กลับไปหน้าแรกของผลลัพธ์", "ยังมีผลลัพธ์เพิ่มเติม"],
] as const) {
  test(`V12-A03: ${locale || "/en"} pages through all 48 records and back to the first page`, async ({ page }) => {
    await ready(page, `${locale}/explore`);
    const ids: string[] = [];
    for (let n = 1; ; n += 1) {
      await expect(page.locator("main nav [aria-current='page']")).toContainText(String(n));
      ids.push(...(await page.locator("[data-entry]").evaluateAll((els) => els.map((e) => (e as HTMLElement).dataset.entry!))));
      const link = page.getByRole("link", { name: next });
      if (n === 5) {
        await expect(link).toHaveCount(0);
        await expect(page.locator("main")).not.toContainText(more);
        break;
      }
      await expect(page.locator("main")).toContainText(more);
      await link.click();
    }
    expect(ids).toHaveLength(48);
    expect(new Set(ids).size).toBe(48);
    // Nothing on the last page states a total.
    expect(await page.locator("[data-result-status]").innerText()).toMatch(/41–48$/);
    await page.getByRole("link", { name: first }).click();
    await expect(page).toHaveURL(`${ORIGIN}${locale}/explore`);
  });
}

test("V12-A04: Back and reload keep the page; an unknown handle shows its own state with a way back", async ({ page }) => {
  await ready(page, "/explore?family=mock-family-ember");
  await page.getByRole("link", { name: "Next page" }).click();
  await expect(page.locator("main nav [aria-current='page']")).toHaveText("Page 2");
  const second = await entryNames(page);
  await page.reload();
  expect(await entryNames(page)).toEqual(second);
  await page.locator("[data-entry] a").first().click();
  await expect(page.locator("h1")).toHaveText(second[0]!);
  await page.goBack();
  await expect.poll(() => entryNames(page)).toEqual(second);
  await expect(page).toHaveTitle(/Page 2/);
  await ready(page, "/explore?family=mock-family-ember&page=AAAAAAAAAAAAAAAAAAAAAA");
  await expect(page.locator("[data-state='expired']")).toBeVisible();
  await expect(page.locator("[data-entry]")).toHaveCount(0);
  await page.getByRole("link", { name: "Go to the first page" }).click();
  await expect(page).toHaveURL(/\/explore\?family=mock-family-ember$/);
  await expect(page.locator("[data-entry]")).toHaveCount(10);
});

test("V12-A17: the form works without scripting, in both languages, with filters visible", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 375, height: 800 }, baseURL: ORIGIN });
  const page = await context.newPage();
  for (const [path, button] of [["/explore", "Search"], ["/th/explore", "ค้นหา"]] as const) {
    await page.goto(path);
    await expect(page.locator("main select")).toHaveCount(5);
    await expect(page.locator("main select").first()).toBeVisible();
    await page.locator("main form").getByRole("textbox").fill("glass");
    await page.locator("main form").getByRole("button", { name: button, exact: true }).click();
    await expect(page).toHaveURL(new RegExp(`${path}\\?page=[\\w-]{22}$`));
    expect(await entryNames(page)).toEqual(["Glass study G", "Glass study H", "Glass study I"]);
  }
  await context.close();
});

test("V12-A17: every refusal is one fixed redirect that repeats nothing", async () => {
  const { host } = new URL(ORIGIN);
  const form = { origin: `http://${host}`, "content-type": "application/x-www-form-urlencoded" };
  for (const [name, headers] of [
    ["no origin", { "content-type": form["content-type"] }],
    ["foreign origin", { ...form, origin: "http://example.test" }],
    ["cross-site", { ...form, "sec-fetch-site": "cross-site" }],
    ["plain text", { ...form, "content-type": "text/plain" }],
  ] as const) {
    const response = await raw("POST", "/th/explore", headers, "query=probe-value");
    expect(response.status, name).toBe(303);
    expect(response.headers.location, name).toBe("/th/explore?page=invalid");
    expect(response.headers["cache-control"], name).toContain("no-store");
    expect(response.headers["set-cookie"], name).toBeUndefined();
    expect(response.body, name).not.toContain("probe-value");
  }
  const taken = await raw("POST", "/explore", form, "query=probe-value");
  expect(taken.status).toBe(303);
  expect(String(taken.headers.location)).toMatch(/^\/explore\?page=[\w-]{22}$/);
  expect(JSON.stringify(taken.headers) + taken.body).not.toContain("probe-value");
});

test("V12-A17: a refused search explains itself", async ({ page }) => {
  await ready(page, "/explore?page=invalid");
  await expect(page.locator("[data-state='invalid-request']")).toContainText("This search was not accepted");
  // The page covers every refusal, not only a search that is too long.
  await expect(page.locator("[data-state='invalid-request']")).toContainText("Check the search text and the options you chose.");
});

test("V12-A16: the Thai pages show the wording the Owner reviewed", async ({ page }) => {
  for (const [path, texts] of [
    ["/th/explore", ["ข้อมูลน้ำหอมจำลอง ค้นหาจากชื่อหรือแบรนด์ หรือใช้ตัวกรองเพื่อจำกัดผลลัพธ์", "ค้นหาเฉพาะชื่อน้ำหอมและแบรนด์", "ไม่มีภาพให้แสดง"]],
    ["/th/explore?page=invalid", ["ไม่สามารถดำเนินการค้นหานี้ได้", "ตรวจสอบคำค้นหาและตัวเลือก (คำค้นหาต้องไม่เกิน 128 อักขระ) แล้วลองค้นหาใหม่จากแคตตาล็อก"]],
    [`/th/explore?page=${"A".repeat(22)}`, ["หน้าผลลัพธ์นี้หมดอายุแล้ว", "ระบบเก็บหน้าผลลัพธ์ไว้ชั่วคราว กรุณาเริ่มใหม่จากหน้าแรกของผลลัพธ์"]],
    ["/th/explore?family=x", ["ลิงก์นี้ใช้ตัวกรองหรือลำดับการเรียงที่แคตตาล็อกไม่รองรับ"]],
    [`/th${record(1)}`, ["ปีที่เปิดตัว", "ไม่ได้บันทึกข้อมูล", "ยังไม่มีการบันทึกโน้ต รายการนี้อาจไม่ครบถ้วน", "เป็นโน้ตโดยรวมของน้ำหอม ไม่ได้ใช้แทนโน้ตในแต่ละระดับที่ขาดข้อมูล", "บันทึกสมมติที่จงใจให้ข้อมูลไม่ครบ ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต ทั้งสองกรณีไม่ได้หมายความว่าไม่มีโน้ตในระดับนั้น", "เกี่ยวกับน้ำหอมรายการนี้", "สร้างขึ้นเพื่อการสาธิตเท่านั้น ไม่มีแหล่งข้อมูลจริง"]],
    [`/th${record(39)}`, ["ไม่สามารถแสดงข้อมูลได้"]],
    ["/th/about", ["ทดลองค้นหา กรอง และเปลี่ยนหน้าจากชุดข้อมูลจำลองที่มีขนาดใหญ่ขึ้น", "การแยกกรณีที่ไม่ได้บันทึกข้อมูลออกจากกรณีที่มีรายการแต่ยังไม่มีโน้ตบันทึกไว้", "รายการว่างไม่ได้หมายความว่าไม่มีโน้ต", "สองระดับอาจดูว่างเหมือนกัน แต่ไม่ได้บอกว่าไม่มีโน้ต", "Paper study A ไม่ได้บันทึกข้อมูลฮาร์ตโน้ตไว้ และยังไม่มีการบันทึกโน้ตในรายการเบสโน้ต อย่างแรกคือไม่มีข้อมูลเลย ส่วนอย่างหลังคือรายการที่ยังไม่มีการบันทึกโน้ต ซึ่งอาจไม่ครบถ้วน", "หากแคตตาล็อกแสดงทั้งสองกรณีเป็นช่องว่างเหมือนกัน ผู้อ่านอาจเข้าใจผิดว่าไม่มีโน้ต สมุดบันทึกนี้จึงแยกข้อความให้ชัดเจน โดยไม่สรุปว่าน้ำหอมไม่มีโน้ตจากข้อมูลที่ยังไม่ครบถ้วน"]],
    ["/th", ["โน้ตในระดับสุดท้ายของพีระมิดกลิ่น ในฉบับจำลองนี้ หากรายการเบสโน้ตว่าง แสดงว่ายังไม่มีการบันทึกโน้ตในรายการนั้น ไม่ได้หมายความว่าไม่มีเบสโน้ต"]],
  ] as const) {
    await ready(page, path);
    for (const text of texts) await expect(page.locator("main").getByText(text, { exact: true }).first(), `${path} ${text}`).toBeAttached();
  }
  await page.getByRole("button", { name: "ค้นหาในแคตตาล็อกจำลอง" }).click();
  await expect(page.getByRole("dialog")).toContainText("ส่งคำค้นหาไปยังแคตตาล็อก โดยค้นหาเฉพาะชื่อน้ำหอมและแบรนด์");
});

test("the filters open from their button on a phone and keep their state", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 800 });
  await ready(page, "/explore");
  const toggle = page.getByRole("button", { name: "Filter and sort" });
  await expect(page.locator("#explore-filters")).toBeHidden();
  await toggle.click();
  await expect(toggle).toHaveAttribute("aria-expanded", "true");
  await page.locator("main").getByLabel("Concentration", { exact: true }).selectOption("Cologne");
  await send(page, () => page.getByRole("button", { name: "Apply" }).click());
  await expect(page).toHaveURL(/\/explore\?concentration=Cologne$/);
  await expect(page.getByRole("link", { name: "Cologne (remove this filter)" })).toBeVisible();
});

test("a detail page names its provenance and links its notes to the catalogue", async ({ page }) => {
  await ready(page, record(13));
  await page.getByText("About this record").click();
  await expect(page.locator("details dl")).toContainText("Synthetic record");
  await expect(page.locator("details dl")).toContainText("There is no real source.");
  await expect(page.locator("details dl")).not.toContainText(/licen[cs]e|reviewed/i);
  const link = page.locator("[data-layer='top'] a").first();
  const note = (await link.getAttribute("href"))!;
  expect(note).toMatch(/^\/explore\?note=00000003-/);
  await link.click();
  await expect(page.getByRole("link", { name: "Night ledger study" })).toBeVisible();
});

const LONG = `/explore?note=${noteRef(12)}`;
for (const path of ["/th/explore", record(13), record(49), record(13, "/th"), "/explore?page=invalid", "/th/explore?page=x", LONG]) {
  test(`V12-A15: axe and reflow ${path}`, async ({ page }) => {
    await ready(page, path);
    expect((await axe(page)).violations.map((v) => `${v.id}: ${v.nodes[0]?.html}`)).toEqual([]);
    for (const width of [320, 375, 768, 1024, 1440]) {
      await page.setViewportSize({ width, height: 800 });
      expect(await noOverflow(page), String(width)).toEqual({ scroll: 0, bad: [] });
    }
  });
}

test("V12-A15: the longest name, the no-results state and an open filter panel pass axe and reflow at 320", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 800 });
  await ready(page, "/explore");
  await page.getByRole("button", { name: "Filter and sort" }).click();
  expect((await axe(page)).violations.map((v) => v.id)).toEqual([]);
  expect(await noOverflow(page)).toEqual({ scroll: 0, bad: [] });
  await search(page, "shelf label");
  const [name] = await entryNames(page);
  expect(name).toHaveLength(256);
  expect(await noOverflow(page)).toEqual({ scroll: 0, bad: [] });
  await page.locator("[data-entry] a").first().click();
  await expect(page.locator("h1")).toHaveText(name!);
  expect(await noOverflow(page)).toEqual({ scroll: 0, bad: [] });
  await ready(page, "/explore");
  await search(page, "zzz");
  expect((await axe(page)).violations.map((v) => v.id)).toEqual([]);
});

test("V12-A13: search, filter and paging work with the keyboard alone, with a visible focus", async ({ page }) => {
  await ready(page, "/explore");
  const to = async (name: string) => {
    for (let i = 0; i < 60; i += 1) {
      await page.keyboard.press("Tab");
      const el = await page.evaluate(() => {
        const a = document.activeElement as HTMLElement;
        const label = (a as HTMLInputElement).labels?.[0]?.textContent ?? a.textContent ?? "";
        return { label: label.trim(), ring: getComputedStyle(a).outlineStyle };
      });
      if (el.label === name) return expect(el.ring, name).toBe("solid");
    }
    throw new Error(`no focus stop for ${name}`);
  };
  await to("Family");
  await page.keyboard.type("Ember");
  await to("Apply");
  await send(page, () => page.keyboard.press("Enter"));
  await expect(page).toHaveURL(/\/explore\?family=mock-family-ember$/);
  await to("Next page");
  await page.keyboard.press("Enter");
  await expect(page.locator("main nav [aria-current='page']")).toHaveText("Page 2");
});

test("V12-A05: every field state has its own words in both languages, and an empty list never reads as none", async ({ page }) => {
  const seen = { en: new Map<string, Set<string>>(), th: new Map<string, Set<string>>() };
  for (const [lang, prefix] of [["en", ""], ["th", "/th"]] as const) {
    for (let n = 1; n <= 49; n += 1) {
      const html = (await page.request.get(record(n, prefix)).then((r) => r.text())).replace(/<script\b[\s\S]*?<\/script>/g, "");
      const fields = await page.evaluate((text) => {
        const doc = new DOMParser().parseFromString(text, "text/html");
        return [...doc.querySelectorAll("[data-record-sheet] [data-field], [data-layer] [data-field]")].map((el) => {
          const list = el.querySelector("ul");
          const state = (el as HTMLElement).dataset.field!;
          return [list ? `${state} list` : state === "incomplete" ? "incomplete empty" : state, list ? el.querySelector("p")!.textContent! : state === "usable" ? "value" : el.textContent!] as const;
        });
      }, html);
      for (const [state, text] of fields) seen[lang].set(state, (seen[lang].get(state) ?? new Set()).add(text));
    }
  }
  const flat = (m: Map<string, Set<string>>) => Object.fromEntries([...m].map(([k, v]) => [k, [...v]]).sort());
  expect(flat(seen.en)).toEqual({
    "incomplete empty": ["No notes recorded; this list may be incomplete"],
    "incomplete list": ["This list may be incomplete"],
    unavailable: ["Not available"],
    unknown: ["Not recorded"],
    usable: ["value"],
  });
  expect(Object.keys(flat(seen.th))).toEqual(Object.keys(flat(seen.en)));
  expect(new Set(Object.values(flat(seen.th)).flat()).size).toBe(5);
});

test("V12-A06: the layers keep their order at every width and general notes stay outside them", async ({ page }) => {
  await ready(page, record(10));
  for (const width of [320, 768, 1440]) {
    await page.setViewportSize({ width, height: 800 });
    const tops = await page.locator("[data-layer]").evaluateAll((els) => els.map((e) => [(e as HTMLElement).dataset.layer, e.getBoundingClientRect().top] as const));
    expect(tops.map(([l]) => l)).toEqual(["top", "heart", "base", "general"]);
    expect([...tops].sort((a, b) => a[1] - b[1])).toEqual(tops);
    await expect(page.locator("[data-layer] [data-layer]")).toHaveCount(0);
  }
});
