import { entryNames, noteRef, record, search, send, expect, ORIGIN, ready, ROUTES, test } from "./helpers";

test.describe("A01 routes and navigation", () => {
  for (const { path, title } of ROUTES) {
    test(`${path} has one h1, its title and noindex`, async ({ page }) => {
      const response = await page.goto(path);
      expect(response?.status()).toBe(200);
      await expect(page).toHaveTitle(title);
      await expect(page.locator("h1")).toHaveCount(1);
      await expect(page.locator("main#main-content")).toHaveCount(1);
      await expect(page.locator("meta[name='robots']")).toHaveAttribute("content", /noindex/);
      await expect(page.locator("footer")).toBeVisible();
    });
  }

  for (const path of ["/perfume/nope", "/perfume/Paper-Study-A", "/perfume/00000001-0000-4000-8000-000000000001/x", "/login", "/journal"]) {
    test(`${path} is a real 404 with the unavailable view`, async ({ request, page, problems }) => {
      const response = await request.get(path);
      expect(response.status()).toBe(404);
      expect(response.headers()["x-robots-tag"]).toContain("noindex");
      await page.goto(path);
      await expect(page.locator("[data-state='unavailable'] h1")).toBeVisible();
      await expect(page.getByRole("link", { name: "Return to the mock catalogue" })).toBeVisible();
      await expect(page.locator("header")).toBeVisible();
      // The browser itself logs the 404 document; nothing else may be logged.
      expect(problems.filter((p) => !/status of 404/.test(p))).toEqual([]);
      problems.length = 0;
    });
  }

  test("invalid URL filters are explained, never reinterpreted", async ({ page }) => {
    for (const q of ["family=floral", "note=mock-note-999", "family=mock-family-soft&family=mock-family-deep", "note="]) {
      await ready(page, `/explore?${q}`);
      await expect(page.getByText("This filter is unavailable")).toBeVisible();
      await expect(page.locator("[data-entry]")).toHaveCount(0);
    }
    await page.getByRole("link", { name: "Reset filters" }).click();
    await expect(page).toHaveURL(/\/explore$/);
    await expect(page.locator("[data-entry]")).toHaveCount(10);
  });

  test("unsupported query keys are removed", async ({ page }) => {
    await ready(page, "/explore?q=secret&family=mock-family-soft&utm=1");
    await expect(page).toHaveURL(/\/explore\?family=mock-family-soft$/);
    await ready(page, "/about?x=1");
    await expect(page).toHaveURL(/\/about$/);
  });

  test("every internal link resolves and no dead fragment exists", async ({ page, request }) => {
    const seen = new Set<string>();
    for (const path of [...ROUTES.map((r) => r.path), "/perfume/00000001-0000-4000-8000-000000000005"]) {
      await page.goto(path);
      for (const href of await page.locator("a[href]").evaluateAll((els) => els.map((e) => (e as HTMLAnchorElement).href))) {
        seen.add(href);
      }
    }
    const pages = new Map<string, string>();
    for (const href of seen) {
      const url = new URL(href);
      expect(url.origin).toBe(ORIGIN);
      const key = url.pathname + url.search;
      if (!pages.has(key)) {
        const response = await request.get(key);
        expect(response.status(), key).toBe(200);
        pages.set(key, await response.text());
      }
      if (url.hash) expect(pages.get(key)).toContain(`id="${url.hash.slice(1)}"`);
    }
  });

  test("one activation reaches Explore, one more a fixture, one more a note's studies", async ({ page }) => {
    await ready(page, "/");
    await page.getByRole("link", { name: "Explore mock catalogue" }).click();
    await expect(page).toHaveURL(/\/explore$/);
    await search(page, "linen study e");
    await page.getByRole("link", { name: "Linen study E" }).click();
    await expect(page).toHaveURL(/\/perfume\/00000001-0000-4000-8000-000000000005$/);
    await page.locator("[data-layer='heart'] a").first().click();
    await expect(page).toHaveURL(/\/explore\?note=00000003-0000-4000-8000-000000000006$/);
    await expect(page.locator("[data-entry]")).toHaveCount(6);
  });
});

test.describe("A02 fixture truth", () => {
  test("every entry and every detail is visibly mock", async ({ page }) => {
    await ready(page, "/explore");
    const entries = page.locator("[data-entry]");
    await expect(entries).toHaveCount(10);
    for (const entry of await entries.all()) await expect(entry.getByText("Mock", { exact: true })).toBeVisible();
    const slugs = await entries.evaluateAll((els) => els.map((e) => (e as HTMLElement).dataset.entry));
    for (const slug of slugs) {
      await page.goto(`/perfume/${slug}`);
      await expect(page.locator("[data-mock-marker]")).toBeVisible();
      await expect(page.locator("[data-synthetic-notice]")).toBeVisible();
    }
  });

  test("Paper study A shows reported, reported-but-empty and unrecorded lists as different things", async ({ page }) => {
    // C12-04: the read contract has no closed note list, so V1.1's "empty" is now "incomplete, none recorded".
    await page.goto(record(1));
    await expect(page.locator("[data-layer='top'] [data-field='incomplete']")).toContainText("Ivrel");
    await expect(page.locator("[data-layer='top']")).toContainText("This list may be incomplete");
    await expect(page.locator("[data-layer='heart'] [data-field='unknown']")).toHaveText("Not recorded");
    await expect(page.locator("[data-layer='base'] [data-field='incomplete']")).toHaveText("No notes recorded; this list may be incomplete");
    await expect(page.locator("[data-layer='general'] [data-field='unknown']")).toBeVisible();
    await expect(page.locator("[data-image-placeholder]")).toContainText("Image not available");
  });

  test("an unrecorded family and an unavailable name are stated", async ({ page }) => {
    await page.goto(record(9));
    await expect(page.locator("[data-extras] dd [data-field='unknown']").first()).toHaveText("Not recorded");
    await page.goto(record(49));
    await expect(page.locator("h1")).toHaveText("Not available");
    await expect(page).toHaveTitle(/^Not available/);
  });

  test("a record shows no picture at all, only the placeholder (READ-1 image state)", async ({ page }) => {
    for (const path of ["/explore", record(8)]) {
      await ready(page, path);
      await expect(page.locator("main img")).toHaveCount(0);
      await expect(page.locator("[data-image-placeholder]").first()).toBeVisible();
    }
  });
});

// Since V1.2 the search is sent as a form and answered by the server (D-V12-1(a), C12-02, C12-05).
test.describe("A03 search and filters", () => {
  test("search, filters and order give exact records, and the search never enters an address", async ({ page }) => {
    const urls: string[] = [];
    page.on("request", (r) => urls.push(decodeURIComponent(r.url())));
    await ready(page, "/explore");
    const main = page.locator("main");
    await search(page, "  STONE study ");
    expect(await entryNames(page)).toEqual(["Stone study J", "Stone study K"]);
    await expect(main.getByRole("textbox")).toHaveValue("STONE study");
    await expect(page.locator("[data-result-status]")).toHaveText("Showing items 1–2");
    await expect(page).toHaveURL(/\/explore\?page=[\w-]{22}$/);

    await main.getByLabel("Family", { exact: true }).selectOption("mock-family-deep");
    await main.getByLabel("Note", { exact: true }).selectOption({ label: "Luthmere" });
    await main.getByLabel("Sort", { exact: true }).selectOption("name_desc");
    await expect(page, "choosing a value sends nothing").toHaveURL(/\/explore\?page=[\w-]{22}$/);
    await send(page, () => main.getByRole("button", { name: "Apply" }).click());
    expect(await entryNames(page)).toEqual(["Stone study K", "Stone study J"]);
    await expect(page).toHaveURL(new RegExp(`/explore\\?note=${noteRef(8)}&family=mock-family-deep&sort=name_desc&page=[\\w-]{22}$`));

    await page.getByRole("link", { name: "Luthmere (remove this filter)" }).click();
    await expect(page.getByRole("link", { name: "Luthmere (remove this filter)" })).toHaveCount(0);
    await expect(main.getByRole("textbox")).toHaveValue("STONE study");
    await expect(main.getByLabel("Sort", { exact: true })).toHaveValue("name_desc");
    await page.getByRole("link", { name: "Clear all" }).click();
    await expect(page).toHaveURL(/\/explore$/);
    await expect(page.locator("[data-entry]")).toHaveCount(10);
    await expect(main.getByRole("textbox")).toHaveValue("");
    expect(urls.filter((u) => /stone/i.test(u))).toEqual([]);
  });

  test("markup is literal text, no match is explained and can be cleared", async ({ page }) => {
    await ready(page, "/explore");
    await search(page, "<img src=x onerror=alert(1)>");
    await expect(page.locator("[data-state='no-results']")).toBeVisible();
    await expect(page.locator("main form").getByRole("textbox")).toHaveValue("<img src=x onerror=alert(1)>");
    await page.getByRole("link", { name: "Clear search and filters" }).click();
    await expect(page.locator("[data-entry]")).toHaveCount(10);
  });

  test("the form stops at 128 characters", async ({ page }) => {
    await ready(page, "/explore");
    const box = page.locator("main form").getByRole("textbox");
    await box.focus();
    await page.keyboard.insertText("a".repeat(140));
    expect(await box.inputValue()).toHaveLength(128);
  });

  test("the Search dialog sends one search and shows nothing before that", async ({ page }) => {
    await ready(page, "/about");
    await page.getByRole("button", { name: "Search mock catalogue" }).click();
    const dialog = page.getByRole("dialog");
    await expect(dialog.getByRole("textbox")).toBeFocused();
    await dialog.getByRole("textbox").fill("glass study h");
    await expect(dialog.getByRole("listitem")).toHaveCount(0);
    await send(page, () => dialog.getByRole("textbox").press("Enter"));
    await expect(page).toHaveURL(/\/explore\?page=[\w-]{22}$/);
    expect(await entryNames(page)).toEqual(["Glass study H"]);
  });

  test("Back restores the search, its page, the scroll position and the opened entry; so does reload", async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 700 });
    await ready(page, "/explore?family=mock-family-soft");
    await search(page, "study");
    const link = page.getByRole("link", { name: "Linen study F" });
    await link.scrollIntoViewIfNeeded();
    const before = await page.evaluate(() => scrollY);
    await link.click();
    await expect(page.locator("h1")).toHaveText("Linen study F");
    await page.goBack();
    const box = page.locator("main form").getByRole("textbox");
    await expect(box).toHaveValue("study");
    await expect(link).toBeFocused();
    expect(Math.abs((await page.evaluate(() => scrollY)) - before)).toBeLessThan(3);
    await page.reload();
    await expect(box).toHaveValue("study");
  });

  test("a fresh visit to Explore does not inherit an old search", async ({ page }) => {
    await ready(page, "/explore");
    await search(page, "zzz");
    await page.getByRole("navigation", { name: "Primary" }).getByRole("link", { name: "Notes" }).click();
    await page.locator("[data-note='mock-note-001'] a", { hasText: "Browse" }).click();
    await expect(page.locator("[data-entry]")).toHaveCount(5);
    await expect(page.locator("main form").getByRole("textbox")).toHaveValue("");
  });
});

test.describe("A04 layers and notes", () => {
  test("layers, general notes and accords stay separate", async ({ page }) => {
    await page.goto("/perfume/00000001-0000-4000-8000-000000000010");
    await expect(page.locator("[data-layer='base'] a")).toHaveCount(3);
    await expect(page.locator("[data-layer='general'] a")).toHaveCount(1);
    await expect(page.locator("[data-extras] dd").nth(1)).toHaveText("Settled weight, Open weave");
    expect(await page.locator("main").innerText()).not.toMatch(/%|\bscore|similar|confidence|\bprice|฿|\$/i);
  });

  test("note links reach exactly the stated number of studies", async ({ page }) => {
    await page.goto("/notes");
    const rows = await page.locator("[data-note]").evaluateAll((els) =>
      els.map((el) => {
        const a = [...el.querySelectorAll("a")].find((x) => x.textContent?.startsWith("Browse"));
        return { id: (el as HTMLElement).dataset.note, href: a?.getAttribute("href"), count: Number(a?.textContent?.match(/\d+/)?.[0]) };
      }),
    );
    expect(rows).toHaveLength(9);
    for (const row of rows) {
      if (!row.href) continue;
      await page.goto(row.href);
      await expect(page.locator("[data-entry]")).toHaveCount(row.count);
    }
    expect(rows.filter((r) => !r.href).map((r) => r.id)).toEqual(["mock-note-009"]);
    await page.goto("/notes");
    await expect(page.locator("[data-note='mock-note-009']")).toContainText("Relationship not supplied");
  });

  test("note search, family and empty reset", async ({ page }) => {
    await ready(page, "/notes");
    await page.getByLabel("Family", { exact: true }).selectOption("mock-family-soft");
    await expect(page.locator("[data-note]")).toHaveCount(2);
    await page.locator("main input").fill("nothing");
    await page.getByRole("button", { name: "Show all notes" }).click();
    await expect(page.locator("[data-note]")).toHaveCount(9);
    await expect(page.locator("main input")).toBeFocused();
  });
});
