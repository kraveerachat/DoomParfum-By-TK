/**
 * Mock cursor codec. It imitates the live rules (READ-BUDGET-1): opaque, authenticated, bound to the
 * exact query, filters, sort and page size, and valid for 60 seconds. Mock-only; a live cursor belongs
 * to the service. The key lives in process memory, so a restart invalidates every cursor.
 */
import "server-only";
import { createCipheriv, createDecipheriv, randomBytes } from "node:crypto";
import { BUDGET, type CatalogueRequest } from "../read/contract.ts";

// Shared through the process: the framework may load this module more than once.
const KEY = Symbol.for("doomparfum.mock-cursor-key");
const shared = globalThis as { [KEY]?: Buffer };
const key = (shared[KEY] ??= randomBytes(32));

const binding = (r: CatalogueRequest) =>
  Buffer.from(JSON.stringify([r.query_text, r.sort, r.page_size, Object.entries(r.filters).sort(([a], [b]) => (a < b ? -1 : 1))]));

export function sealCursor(request: CatalogueRequest, after: string, now: number): string {
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", key, iv).setAAD(binding(request));
  const body = Buffer.concat([cipher.update(`${now + BUDGET.cursorLifetimeMs} ${after}`, "utf8"), cipher.final()]);
  return Buffer.concat([iv, cipher.getAuthTag(), body]).toString("base64url");
}

/** The reference after which the page starts, or null for a malformed, foreign or expired cursor. */
export function openCursor(request: CatalogueRequest, now: number): string | null {
  try {
    const raw = Buffer.from(request.cursor ?? "", "base64url");
    const decipher = createDecipheriv("aes-256-gcm", key, raw.subarray(0, 12)).setAAD(binding(request)).setAuthTag(raw.subarray(12, 28));
    const [expires = "0", after = ""] = Buffer.concat([decipher.update(raw.subarray(28)), decipher.final()]).toString("utf8").split(" ");
    return now < Number(expires) ? after : null;
  } catch {
    return null;
  }
}
