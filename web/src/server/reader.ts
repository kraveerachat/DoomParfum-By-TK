/**
 * Composition root: the only place, apart from the proxy's reference set, where the application meets
 * the mock. A future live build replaces this file's imports and excludes src/mock (SUS-1 BJ-07).
 */
import "server-only";
import { createMockAdapter } from "@/mock/adapter";
import { closedReader, createReader } from "@/read/reader";
import { UI_MODE } from "./mode";

export { ExtrasBlock } from "@/mock/extras-block";
export const reader = UI_MODE === "mock" ? createReader(createMockAdapter()) : closedReader;
