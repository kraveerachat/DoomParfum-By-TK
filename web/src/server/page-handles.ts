/**
 * Response-scoped page handles (SUS-1 BJ-06, DPT-PLAN-014 D-V12-1). A link carries a random handle; the
 * search text and the reader's cursor stay here, in process memory. Nothing is written anywhere, the
 * number of handles is bounded, and a restart forgets them all.
 *
 * A handle outlives the 60-second cursor inside it, so an expired page can still offer its own search
 * from the first page. The cursor's lifetime is enforced by the reader.
 */
import "server-only";
import { randomBytes } from "node:crypto";
import type { Filters, Sort } from "../read/contract.ts";

export type PageState = {
  readonly query: string;
  readonly filters: Filters;
  readonly sort: Sort;
  readonly cursor: string | null;
  readonly ordinal: number;
};

export class PageHandles {
  readonly #entries = new Map<string, { readonly state: PageState; readonly expires: number }>();
  readonly #now: () => number;
  readonly #max: number;
  readonly #lifetime: number;

  constructor(now: () => number = Date.now, max = 2048, lifetime = 10 * 60_000) {
    this.#now = now;
    this.#max = max;
    this.#lifetime = lifetime;
  }

  issue(state: PageState): string {
    const now = this.#now();
    // Insertion order is age order, so the first live entry ends the sweep.
    for (const [handle, entry] of this.#entries) {
      if (entry.expires > now && this.#entries.size < this.#max) break;
      this.#entries.delete(handle);
    }
    const handle = randomBytes(16).toString("base64url");
    this.#entries.set(handle, { state, expires: now + this.#lifetime });
    return handle;
  }

  resolve(handle: string): PageState | null {
    const entry = this.#entries.get(handle);
    return entry && entry.expires > this.#now() ? entry.state : null;
  }
}

// Shared through the process: the form handler and the pages are separate bundles of one server.
const KEY = Symbol.for("doomparfum.page-handles");
const shared = globalThis as { [KEY]?: PageHandles };
export const pageHandles = (shared[KEY] ??= new PageHandles());
