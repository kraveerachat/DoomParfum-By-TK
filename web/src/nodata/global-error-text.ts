/** Failed-frame text of the no-data preview (DPT-PLAN-016 5.2). It takes the place of i18n/global-error-text.ts. */
import type { GlobalErrorText } from "../i18n/global-error-text.ts";
import { MESSAGES } from "./messages.ts";

const both = (pick: (t: (typeof MESSAGES)["en"]) => string) => ({ en: pick(MESSAGES.en), th: pick(MESSAGES.th) });

export const GLOBAL_ERROR: GlobalErrorText = {
  notice: both((t) => t.preview),
  title: both((t) => t.errors.renderTitle),
  text: both((t) => t.errors.renderText),
};
