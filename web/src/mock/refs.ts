/**
 * Synthetic canonical references (DPT-PLAN-014 C12-01). The fixed pattern makes every one recognisable:
 * no real record can have it, and scripts/scan-output.ts looks for it in client files.
 * This file holds no fixture text, so the proxy may import it.
 */
const KINDS = { record: 1, brand: 2, note: 3 } as const;

export const mockRef = (kind: keyof typeof KINDS, n: number) =>
  `0000000${KINDS[kind]}-0000-4000-8000-${String(n).padStart(12, "0")}`;

/** 48 catalogue records and one whose name is unavailable, which READ-1 excludes from the catalogue. */
export const LISTED_RECORDS = 48;
export const RECORDS = LISTED_RECORDS + 1;

export const PROFILE_REFS: ReadonlySet<string> = new Set(Array.from({ length: RECORDS }, (_, i) => mockRef("record", i + 1)));

/** V1.1 fixture ids ("mock-perfume-003", "mock-note-007") keep their number in the new references. */
const numberOf = (fixtureId: string) => Number(fixtureId.slice(-3));
export const recordRefOf = (fixtureId: string) => mockRef("record", numberOf(fixtureId));
export const noteRefOf = (fixtureId: string) => mockRef("note", numberOf(fixtureId));
