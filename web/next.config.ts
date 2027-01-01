import type { NextConfig } from "next";

// Docker Desktop bind mounts do not always deliver file events. The dev Compose
// file opts in to bounded polling; preview builds never set this variable.
const poll = Number(process.env.WEB_DEV_POLL_MS ?? 0);

// One server-only mode, fixed at build time (DPT-PLAN-014 5.5). `nodata` is the local no-data preview
// (DPT-PLAN-016 section 4); `live` is not implemented and fails closed.
const mode = process.env.DPT_UI_MODE ?? "mock";
if (mode !== "mock" && mode !== "nodata" && mode !== "live") throw new Error("DPT_UI_MODE must be mock, nodata or live");
const nodata = mode === "nodata";

const config: NextConfig = {
  env: { DPT_UI_MODE: mode },
  output: "standalone",
  outputFileTracingRoot: import.meta.dirname,
  turbopack: {
    root: import.meta.dirname,
    // The proxy's one relative import of mock data. Its unit tests run without a bundler, so it has no "@/" path.
    ...(nodata ? { resolveAlias: { "./mock/refs.ts": "./src/nodata/refs.ts" } } : {}),
  },
  // Composition by build (DPT-PLAN-016 section 8): this file maps each module that holds mock content to
  // its counterpart in src/nodata, for the bundler and the type check alike.
  ...(nodata ? { typescript: { tsconfigPath: "tsconfig.nodata.json" } } : {}),
  // `next dev` must not write its own AGENTS.md beside the repository's.
  agentRules: false,
  poweredByHeader: false,
  reactStrictMode: true,
  // src/proxy.ts redirects trailing slashes with the no-store and noindex headers.
  skipTrailingSlashRedirect: true,
  productionBrowserSourceMaps: false,
  images: { unoptimized: true },
  // Keep title and robots metadata in the initial <head> for every client.
  htmlLimitedBots: /.*/,
  // EXPERIMENTAL, Owner-authorized for IMP-WEB-02 on Next.js 16.4.6 and the local mock only (S9).
  // With two root layouts, app/global-not-found.tsx is the only 404 the framework renders on the
  // server with `lang` and content. Reassess before any Next.js upgrade or production deployment.
  experimental: { globalNotFound: true },
  ...(poll > 0 ? { watchOptions: { pollIntervalMs: poll } } : {}),
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "X-Robots-Tag", value: "noindex, nofollow" },
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "same-origin" },
          { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=(), browsing-topics=()" },
          { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
        ],
      },
    ];
  },
};

export default config;
