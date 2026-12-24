import "server-only";

/**
 * The one mode setting (DPT-PLAN-014 5.5, SUS-1 LR-07, DPT-PLAN-016 C16-01), fixed when the application
 * is built (next.config.ts). `mock` and `nodata` are implemented; everything else is `live` and fails closed.
 */
const MODE = process.env.DPT_UI_MODE;
export const UI_MODE: "mock" | "nodata" | "live" = MODE === "mock" || MODE === "nodata" ? MODE : "live";
