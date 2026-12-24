"use client";

import { useT } from "@/i18n/client";

/**
 * The first text of the content on every page of the no-data preview: PN-1, then LT-28 (DPT-PLAN-016
 * 5.6). It takes the place of the mock notice in components/mock-label.tsx, so the shared 404 and failed
 * pages carry it too. It cannot be closed and needs neither scripting nor colour.
 */
function PreviewNotice() {
  const t = useT();
  return (
    <div className="wrap text-meta pt-4">
      <p className="font-medium" data-preview-notice>
        {t.preview}
      </p>
      <p className="text-text-secondary mt-1">{t.notice}</p>
    </div>
  );
}

export { PreviewNotice as SyntheticNotice };
