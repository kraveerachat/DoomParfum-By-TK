import { defineConfig } from "@playwright/test";

// Runs against the Docker preview on the fixed loopback URL. E2E_ORIGIN names another loopback
// origin, so a candidate build can be tested without stopping the preview.
const build = process.env.E2E_BUILD ?? "mock";

export default defineConfig({
  // The V1.2 suite is the default. E2E_BUILD=nodata or live selects the tests of another build (DPT-PLAN-016).
  testDir: build === "mock" ? "./e2e" : `./e2e/${build}`,
  testIgnore: build === "mock" ? ["nodata/**", "live/**"] : [],
  outputDir: "./test-results",
  fullyParallel: true,
  workers: 4,
  retries: 0,
  reporter: [["list"], ["json", { outputFile: ".artifacts/e2e.json" }]],
  use: { baseURL: process.env.E2E_ORIGIN ?? "http://localhost:3000", channel: process.env.E2E_CHANNEL ?? "chrome", viewport: { width: 1280, height: 900 } },
});
