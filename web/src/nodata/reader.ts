/** Composition root of the no-data preview; it takes the place of server/reader.ts in that build. */
import "server-only";
import { createReader } from "../read/reader.ts";
import { emptySource } from "./source.ts";

export const reader = createReader(emptySource);
