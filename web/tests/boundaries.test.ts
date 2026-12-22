import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { join, relative } from "node:path";
import { test } from "node:test";

const root = join(import.meta.dirname, "../src");
const files = readdirSync(root, { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile() && /\.(ts|tsx|css)$/.test(f.name))
  .map((f) => join(f.parentPath, f.name));
const sources = files.map((f) => ({ name: relative(root, f).replaceAll("\\", "/"), text: readFileSync(f, "utf8") }));
const hits = (pattern: RegExp, except: readonly string[] = []) =>
  sources.filter((s) => !except.includes(s.name) && pattern.test(s.text)).map((s) => s.name);

test("no import leaves web/src for the database, matching or vault workstreams", () => {
  assert.deepEqual(hits(/from\s+["'][^"']*(database|matching_math|Structure DB)/), []);
  assert.deepEqual(hits(/from\s+["'](?:\.\.\/){3,}/), []);
});

test("no network, storage, cookie, worker or environment access in application code", () => {
  assert.deepEqual(hits(/\b(fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon)\s*\(/), []);
  assert.deepEqual(hits(/\b(localStorage|sessionStorage|indexedDB|serviceWorker|document\.cookie)\b/), []);
  assert.deepEqual(hits(/process\.env/, ["proxy.ts", "server/mode.ts"]), []);
  assert.deepEqual(hits(/["']use server["']/), []);
});

test("no external URL in application code", () => {
  // proxy.ts names the loopback dev WebSocket; search-form.ts compares Origin with the request's own loopback host.
  assert.deepEqual(hits(/https?:\/\/|wss?:\/\//, ["proxy.ts", "server/search-form.ts"]), []);
});

test("fixture data is imported by the server module only", () => {
  // V1.2: the proxy needs only the reference pattern (mock/refs.ts), which holds no fixture text.
  assert.deepEqual(hits(/fixtures\/data/), ["mock/dataset.ts", "server/catalogue.ts"]);
  const clientFiles = sources.filter((s) => /^["']use client["']/.test(s.text));
  assert.ok(clientFiles.length > 5);
  for (const s of clientFiles) assert.doesNotMatch(s.text, /server\/catalogue/, s.name);
});

test("5.6: the mock is reached only through the composition root, the proxy and the mock-only V1.1 fixtures", () => {
  const outside = sources.filter((s) => !s.name.startsWith("mock/") && /from\s+["'][^"']*mock\//.test(s.text)).map((s) => s.name).sort();
  assert.deepEqual(outside, ["fixtures/view-model.ts", "proxy.ts", "server/reader.ts"]);
});

test("BJ-01, BJ-02: client components take nothing but types from the read, mock and server modules", () => {
  for (const s of sources.filter((x) => /^["']use client["']/.test(x.text))) {
    assert.doesNotMatch(s.text, /import\s+(?!type\b)[^;]*from\s+["']@\/(?:read|mock|server)\//, s.name);
  }
  for (const s of sources.filter((x) => /^(?:read|server)\//.test(x.name) || (x.name.startsWith("mock/") && !/refs|types|denylist/.test(x.name)))) {
    assert.match(s.text, /import "server-only";/, s.name);
  }
});

test("no inline style attribute that the nonce policy would reject, and no raw HTML", () => {
  assert.deepEqual(hits(/\sstyle=\{/), []);
  assert.deepEqual(hits(/dangerouslySetInnerHTML/), []);
});

test("no score, price or rating vocabulary reaches the interface", () => {
  assert.deepEqual(hits(/\b(similarity|match score|% match|rating|best[- ]seller|add to cart|checkout)\b/i), []);
});

test("colors come from tokens", () => {
  // The theme colour in the document head moved from app/layout.tsx to the shared root shell (V1.1).
  assert.deepEqual(hits(/#[0-9a-f]{6}\b/i, ["app/globals.css", "components/root-shell.tsx"]), []);
});

test("5.5: in any mode but mock, the views that hold V1.1 mock content render nothing", () => {
  for (const name of ["views/home.tsx", "views/notes.tsx", "views/about.tsx"]) {
    const text = sources.find((s) => s.name === name)!.text;
    assert.match(text, /function \w+View\([^\n]*\{\r?\n(?:\s*\/\/[^\n]*\n)?\s*if \(UI_MODE !== "mock"\) return null;/, name);
  }
});
