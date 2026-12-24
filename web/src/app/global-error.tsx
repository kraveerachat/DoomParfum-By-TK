"use client";

import { GLOBAL_ERROR } from "@/i18n/global-error-text";
import "./globals.css";

/**
 * The root shell itself failed, so the locale is not dependable here (DPT-PLAN-013 4.2). Both
 * languages are shown, each marked with its own language.
 */
export default function GlobalError({ retry }: { error: Error; retry: () => void }) {
  const { notice, title, text } = GLOBAL_ERROR;
  return (
    <html lang="en">
      <head>
        <title>Unavailable · DoomParfum By TK</title>
        <meta name="robots" content="noindex, nofollow" />
      </head>
      <body>
        <main className="page-container">
          {/* Only the no-data preview has a notice here (DPT-PLAN-016 5.6). */}
          {notice && (
            <div className="wrap text-meta pt-4 font-medium">
              <p>{notice.en}</p>
              <p lang="th">{notice.th}</p>
            </div>
          )}
          <div className="wrap pt-20" role="alert">
            <h1 className="type-page">{title.en}</h1>
            <p className="measure mt-4">{text.en}</p>
            <p lang="th" className="type-section mt-10">
              {title.th}
            </p>
            <p lang="th" className="measure mt-3">
              {text.th}
            </p>
            <div className="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3">
              <button type="button" className="button-primary" onClick={retry}>
                Retry · <span lang="th">ลองอีกครั้ง</span>
              </button>
              {/* Full loads, not <Link>: the client router is part of what failed. */}
              <a href="/explore" className="link-action">
                Return to Explore
              </a>
              <a href="/th/explore" className="link-action" lang="th">
                กลับไปยังหน้าสำรวจ
              </a>
            </div>
          </div>
        </main>
      </body>
    </html>
  );
}
