import "server-only";

/**
 * The one mode setting (DPT-PLAN-014 5.5, SUS-1 LR-07), fixed when the application is built
 * (next.config.ts). Only `mock` is implemented; every other mode fails closed.
 */
export const UI_MODE: "mock" | "live" = process.env.DPT_UI_MODE === "mock" ? "mock" : "live";
