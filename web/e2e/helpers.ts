import { request as httpRequest, type IncomingHttpHeaders } from "node:http";
import { test as base, expect, type Page } from "@playwright/test";

export const ORIGIN = process.env.E2E_ORIGIN ?? "http://localhost:3000";

export const ROUTES = [
  { path: "/", title: "Home · DoomParfum By TK" },
  { path: "/explore", title: "Explore mock fragrances · DoomParfum By TK" },
  { path: "/perfume/00000001-0000-4000-8000-000000000001", title: "Paper study A · Mock study · DoomParfum By TK" },
  { path: "/notes", title: "Notes · DoomParfum By TK" },
  { path: "/about", title: "About · DoomParfum By TK" },
] as const;

const RETIRED_POLICY_TOKEN = "Error with Permissions-Policy header: Unrecognized feature: 'browsing-topics'.";

/** Every test fails on a console error, page error, CSP violation or cross-origin request. */
export const test = base.extend<{ problems: string[] }>({
  problems: [
    async ({ page }, use) => {
      const problems: string[] = [];
      page.on("console", (m) => {
        // Current Chrome no longer knows this Permissions-Policy token and warns on every page. The header
        // is accepted V1.1 behaviour and stays unchanged (DPT-PLAN-014 V12-A14); only this text is ignored.
        if (m.text() === RETIRED_POLICY_TOKEN) return;
        if (m.type() === "error" || m.type() === "warning") problems.push(`${m.type()}: ${m.text()}`);
      });
      page.on("pageerror", (e) => problems.push(`pageerror: ${e.message}`));
      page.on("request", (r) => {
        if (new URL(r.url()).origin !== ORIGIN) problems.push(`cross-origin: ${r.url()}`);
      });
      await use(problems);
      expect(problems).toEqual([]);
    },
    { auto: true },
  ],
});

/** Waits for hydration: the client-only status element exists and a click handler is attached. */
export async function ready(page: Page, path: string) {
  await page.goto(path);
  await settled(page);
}

export async function settled(page: Page) {
  await page.waitForFunction(() => {
    const button = document.querySelector("header button");
    return !!button && Object.keys(button).some((k) => k.startsWith("__reactProps"));
  });
  await page.evaluate(() => document.fonts.ready);
}

/** V1.2 catalogue records are addressed by reference (DPT-PLAN-014 C12-01). */
export const record = (n: number, prefix = "") => `${prefix}/perfume/00000001-0000-4000-8000-${String(n).padStart(12, "0")}`;
export const noteRef = (n: number) => `00000003-0000-4000-8000-${String(n).padStart(12, "0")}`;

/** Sends the catalogue form, which is a document navigation, and waits for the answer. */
export async function send(page: Page, act: () => Promise<unknown>) {
  // The old document stays usable until the answer replaces it, so it is marked and waited out.
  await page.evaluate(() => Object.assign(window, { leaving: true }));
  await act();
  await page.waitForFunction(() => !("leaving" in window) && document.readyState === "complete");
  await settled(page);
}
export const search = (page: Page, text: string) =>
  send(page, async () => {
    const box = page.locator("main form").getByRole("textbox");
    await box.fill(text);
    await box.press("Enter");
  });
export const entryNames = (page: Page) => page.locator("[data-entry] h3").allTextContents();

/** Sends the exact request target. Browsers and HTTP clients rewrite slashes and escapes first. */
export const raw = (method: string, target: string, extra: Record<string, string> = {}, sent?: string) =>
  new Promise<{ status: number; headers: IncomingHttpHeaders; body: string }>((resolve, reject) => {
    const { hostname, port, host } = new URL(ORIGIN);
    const call = httpRequest({ hostname, port, family: 4, agent: false, method, path: target, headers: { ...extra, host, ...(sent === undefined ? {} : { "content-length": String(Buffer.byteLength(sent)) }) } }, (response) => {
      let body = "";
      response.setEncoding("utf8");
      response.on("data", (part: string) => (body += part));
      response.on("end", () => resolve({ status: response.statusCode ?? 0, headers: response.headers, body }));
    });
    call.on("error", reject);
    call.end(sent);
  });

export const focused = (page: Page) =>
  page.evaluate(() => {
    const el = document.activeElement as HTMLElement | null;
    return el ? (el.dataset.focusKey ?? el.getAttribute("aria-label") ?? el.id ?? "") || el.tagName : "";
  });

export const noOverflow = (page: Page) =>
  page.evaluate(() => {
    const width = document.documentElement.clientWidth;
    const bad = [...document.querySelectorAll<HTMLElement>("body *")]
      .filter((el) => {
        const box = el.getBoundingClientRect();
        if (box.width === 0 || el.closest(".sr-only, [aria-hidden='true'], .panel")) return false;
        return box.right > width + 1 || box.left < -1;
      })
      .map((el) => `${el.tagName}.${el.className} ${Math.round(el.getBoundingClientRect().right)}`);
    return { scroll: document.documentElement.scrollWidth - width, bad: bad.slice(0, 5) };
  });

export { expect };
