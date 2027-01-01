/**
 * Scans a built output directory (for example the runtime image's /app, copied out) for boundary
 * violations. Usage: node scripts/scan-output.ts <directory> [mock|nodata|live]
 *
 * With the name of a build it also checks that mock and preview stay apart (DPT-PLAN-016 section 8):
 * nodata holds no mock content; mock and live hold nothing of the preview. The same search has to find
 * each kind of content in the build it belongs to, so a search that finds nothing at all fails.
 */
import { readdirSync, readFileSync, statSync } from "node:fs";
import { registerHooks } from "node:module";
import { join, relative } from "node:path";

const root = process.argv[2];
if (!root) {
  console.error("Usage: node scripts/scan-output.ts <directory> [mock|nodata|live]");
  process.exit(2);
}

const build = process.argv[3];
if (build !== undefined && !["mock", "nodata", "live"].includes(build)) {
  console.error("The build must be mock, nodata or live.");
  process.exit(2);
}

const all = readdirSync(root, { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile())
  .map((f) => join(f.parentPath, f.name));
const name = (file: string) => relative(root, file).replaceAll("\\", "/");
const problems: string[] = [];

const badPath = /(^|\/)(\.env(\..*)?|.*\.(pem|key|dump|sqlite|sql|py|map)|\.git|.*database\/.*|matching_math\/.*|Structure DB.*)$/i;
for (const file of all) {
  const path = name(file);
  if (path.startsWith("node_modules/")) continue;
  if (badPath.test(path)) problems.push(`forbidden file: ${path}`);
}

const secret = /-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAKIA[0-9A-Z]{16}\b|postgres(?:ql)?:\/\/|\bsk-[A-Za-z0-9]{30,}/;
const personal = /[A-Za-z]:[\\/]+Users[\\/]/;
// V1.2 adds the synthetic references, new names and the cursor internals: a client bundle needs none of them.
const fixture = /mock-perfume-0\d\d|paper-study-[a-l]|Luthmere|DoomParfum mock atelier|0000000[123]-0000-4000-8000|Quarrow|Isenmere|aes-256-gcm|post30\.read\.response/;
let scanned = 0;
for (const file of all) {
  const path = name(file);
  if (path.startsWith("node_modules/") || statSync(file).size > 8_000_000) continue;
  const text = readFileSync(file, "latin1");
  scanned += 1;
  if (secret.test(text)) problems.push(`secret-like content: ${path}`);
  if (personal.test(text)) problems.push(`host path: ${path}`);
  if (path.startsWith(".next/static/") && fixture.test(text)) problems.push(`fixture payload in an immutable asset: ${path}`);
  if (path.startsWith(".next/static/") && /fonts\.(googleapis|gstatic)\.com/.test(text)) problems.push(`remote font: ${path}`);
}

const immutable = all.filter((f) => /^\.next\/static\/.*\.js$/.test(name(f))).length;
if (immutable === 0) problems.push("no .next/static JavaScript found: wrong directory?");

if (build) await separation(build);

console.log(`Scanned ${scanned} of ${all.length} files outside node_modules, ${immutable} immutable scripts.`);
if (problems.length) {
  console.error(problems.join("\n"));
  process.exit(1);
}
console.log("No boundary violation found.");

/** Every text below a value. Markers of the read contract are not content: the validator names them in each build. */
function texts(value: unknown, skip: readonly string[] = []): string[] {
  if (typeof value === "string") return [value];
  if (typeof value !== "object" || value === null) return [];
  return Object.entries(value).flatMap(([key, v]) => (skip.includes(key) ? [] : texts(v, skip)));
}

async function separation(target: string) {
  // The mock modules are marked "server-only", which plain Node resolves only with this condition.
  registerHooks({ resolve: (name, context, next) => next(name, { ...context, conditions: [...context.conditions, "react-server"] }) });
  const load = (path: string) => import(new URL(`../src/${path}`, import.meta.url).href);
  const [messages, catalogueMessages, globalError, data, thai, set, houses, nodata, source] = await Promise.all(
    ["i18n/messages.ts", "i18n/catalogue-messages.ts", "i18n/global-error-text.ts", "fixtures/data.ts", "fixtures/th.ts", "mock/dataset.ts",
      "mock/denylist.ts", "nodata/messages.ts", "nodata/source.ts"].map(load),
  );
  const contract = ["state", "kind", "rights", "review", "provenance"];
  const interfaceTexts = [messages.en, messages.th, catalogueMessages.catalogueEn, catalogueMessages.catalogueTh, globalError.GLOBAL_ERROR].flatMap((v) => texts(v));
  const content = [data.fixtures, thai.thaiOverlay, set.dataset, houses.REAL_HOUSES].flatMap((v) => texts(v, contract));
  // Numbered ids are put together at run time, so their fixed part is searched instead.
  const computed = /^(?:mock-(?:perfume|note|accord)-\d{3}|0000000\d-0000-4000-8000-\d{12})$/;
  const patterns = ["mock-perfume-", "mock-note-", "mock-accord-", "-0000-4000-8000-", "จำลอง", "สมมติ"];
  const preview = new Set(texts([nodata.en, nodata.th]));
  const known = new Set(interfaceTexts);
  const mockTerms = [...new Set([...interfaceTexts, ...content.filter((t) => !computed.test(t))])].filter((t) => !preview.has(t));
  const previewTerms = [...preview].filter((t) => !known.has(t)).concat(source.EMPTY_SOURCE_REF);

  // Scripts may hold a text with escapes, so both sides are compared without them.
  const plain = (t: string) => t.replace(/\\+u([0-9a-f]{4})/gi, (_, hex: string) => String.fromCharCode(parseInt(hex, 16))).replaceAll("\\", "");
  const output = all
    .filter((f) => !name(f).startsWith("node_modules/") && /\.(?:js|mjs|cjs|json|html|rsc|css|svg|txt|md)$/.test(f))
    .map((f) => plain(readFileSync(f, "utf8")))
    .join("\n");
  const quote = /["'`<>]/;
  const holds = (term: string, whole: boolean, where = output) => {
    for (let at = where.indexOf(term); at !== -1; at = where.indexOf(term, at + 1)) {
      if (!whole || (quote.test(where[at - 1] ?? "") && quote.test(where[at + term.length] ?? ""))) return true;
    }
    return false;
  };
  /**
   * A short text, or one that is also part of a text of the other list, counts only as a whole string.
   * The longer text is taken out first: LT-14 explains the quoted words "Not recorded".
   */
  const count = (terms: readonly string[], others: Iterable<string>) => {
    const longer = [...others].map(plain);
    return terms.filter((raw) => {
      const term = plain(raw);
      const around = longer.filter((o) => o.includes(term));
      if (around.length === 0) return holds(term, term.length < 16);
      return holds(term, true, around.reduce((text, o) => text.replaceAll(o, ""), output));
    });
  };
  const mockFound = [...count(mockTerms, preview), ...patterns.filter((p) => holds(p, false))];
  const previewFound = count(previewTerms, known);
  const drawings = all.map(name).filter((p) => /^public\/studies\//.test(p)).map((p) => p.slice("public/studies/".length)).sort();
  const own = ["folio-base.svg", "folio-heart.svg", "folio-top.svg", "hero.svg"];
  const mockTotal = mockTerms.length + patterns.length;
  console.log(
    `${target}: mock content ${mockFound.length} of ${mockTotal}; preview content ${previewFound.length} of ${previewTerms.length}; ${drawings.length} drawings. ` +
      `${interfaceTexts.filter((t) => preview.has(t)).length} texts are the same in both and are not searched.`,
  );
  const missing = (terms: readonly string[], found: readonly string[]) => terms.filter((t) => !found.includes(t));
  if (target === "nodata") {
    problems.push(...mockFound.map((t) => `mock content in the preview: ${t}`));
    problems.push(...missing(previewTerms, previewFound).map((t) => `the search does not find the preview's own text: ${t}`));
    if (drawings.join() !== own.join()) problems.push(`the preview must hold its four drawings only: ${drawings.join(", ")}`);
  } else {
    problems.push(...previewFound.map((t) => `preview content in the ${target} build: ${t}`));
    if (drawings.length !== 18) problems.push(`expected 18 drawings, found ${drawings.length}`);
  }
  if (target === "mock") problems.push(...missing([...mockTerms, ...patterns], mockFound).map((t) => `the search does not find the mock's own content: ${t}`));
}
