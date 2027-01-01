/** U7A-13: protection headers, delivery rules and refused methods are those of V1.2. */
import { expect, raw, test } from "../helpers";
import { MISSING, PAGES } from "./preview";

const POLICY = [
  "default-src 'self'", "script-src 'self' 'nonce-*'", "style-src 'self' 'nonce-*'", "img-src 'self'", "font-src 'self'", "media-src 'self'", "connect-src 'self'",
  "manifest-src 'self'", "worker-src 'none'", "object-src 'none'", "frame-src 'none'", "frame-ancestors 'none'", "form-action 'self'", "base-uri 'self'",
].join("; ");
type Answer = Awaited<ReturnType<typeof raw>>;
const protection = ({ headers }: Answer) => ({
  policy: String(headers["content-security-policy"]).replace(/'nonce-[^']+'/g, "'nonce-*'"),
  cache: headers["cache-control"], robots: headers["x-robots-tag"], sniff: headers["x-content-type-options"], referrer: headers["referrer-policy"],
  permissions: headers["permissions-policy"], opener: headers["cross-origin-opener-policy"], powered: headers["x-powered-by"], cookie: headers["set-cookie"],
});
const EXPECTED = {
  policy: POLICY, cache: "private, no-store, max-age=0", robots: "noindex, nofollow", sniff: "nosniff", referrer: "same-origin",
  permissions: "camera=(), microphone=(), geolocation=(), browsing-topics=()", opener: "same-origin", powered: undefined, cookie: undefined,
};

/** The framework writes its own, equally strict value on the 404 document; V1.2 does the same. */
const NOT_FOUND = { ...EXPECTED, cache: "private, no-cache, no-store, max-age=0, must-revalidate" };

test("every page, 404, redirect and scripted read has the V1.2 headers, with a new nonce each time", async () => {
  for (const path of [...PAGES.map((p) => p.path), ...MISSING, "/th/nope", "/explore/", "/explore?page=invalid"]) {
    const [first, second] = [await raw("GET", path), await raw("GET", path)];
    expect(protection(first), path).toEqual(first.status === 404 ? NOT_FOUND : EXPECTED);
    expect(first.headers["content-security-policy"], path).not.toBe(second.headers["content-security-policy"]);
    const nonce = /'nonce-([^']+)'/.exec(String(first.headers["content-security-policy"]))![1];
    for (const tag of first.body.match(/<script\b[^>]*>/g) ?? []) expect(tag).toContain(`nonce="${nonce}"`);
    if (first.status !== 308) expect(first.body).toContain(`<meta name="robots" content="noindex, nofollow`);
  }
  expect(protection(await raw("GET", "/about?_rsc=probe", { RSC: "1" }))).toEqual(EXPECTED);
});

test("only GET and HEAD are answered; the catalogue form is the one exception", async () => {
  for (const method of ["POST", "PUT", "PATCH", "DELETE", "OPTIONS"]) {
    for (const path of ["/", "/th", "/explore", "/th/explore", "/notes", "/about", "/nope", "/catalogue-search", "/perfume/x"]) {
      const answer = await raw(method, path);
      const form = path.endsWith("/explore");
      if (method === "POST" && form) {
        expect([answer.status, answer.headers.location], path).toEqual([303, `${path}?page=invalid`]);
      } else {
        expect([answer.status, answer.headers.allow], `${method} ${path}`).toEqual([405, form ? "GET, HEAD, POST" : "GET, HEAD"]);
      }
      expect(answer.body).toBe("");
      expect(protection(answer), `${method} ${path}`).toEqual(EXPECTED);
    }
  }
  expect((await raw("HEAD", "/about")).status).toBe(200);
  expect((await raw("GET", "/catalogue-search")).status).toBe(404);
});

test("the search form accepts only its own origin, type, size and fields", async () => {
  const type = "application/x-www-form-urlencoded";
  const origin = new URL(process.env.E2E_ORIGIN ?? "http://localhost:3100").origin;
  const post = async (headers: Record<string, string>, body: string) => (await raw("POST", "/explore", headers, body)).headers.location;
  expect(await post({ origin, "content-type": type }, "query=rose")).toMatch(/^\/explore\?page=[\w-]{22}$/);
  expect(await post({ origin, "content-type": type }, "query=")).toBe("/explore");
  for (const [headers, body] of [
    [{ origin: "http://example.test", "content-type": type }, "query=rose"],
    [{ "content-type": type }, "query=rose"],
    [{ origin, "content-type": "application/json" }, '{"query":"rose"}'],
    [{ origin, "content-type": type }, "query=rose&family=mock-family-soft"],
    [{ origin, "content-type": type }, "query=rose&sort=name_desc"],
    [{ origin, "content-type": type }, "query=a&query=b"],
    [{ origin, "content-type": type }, `query=${"x".repeat(129)}`],
    [{ origin, "content-type": type }, `query=${"x".repeat(9000)}`],
  ] as const) {
    expect(await post(headers, body), body.slice(0, 40)).toBe("/explore?page=invalid");
  }
});
