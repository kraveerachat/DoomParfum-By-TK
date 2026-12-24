"use client";

import { useEffect } from "react";
import { useLocale, useT } from "@/i18n/client";
import { localize } from "@/i18n/locale";
import { keepFocus, type OverlayDialogProps } from "./menu-dialog";
import { SearchField } from "./search-field";
import { Dialog, DialogDescription, DialogHeader, DialogPanel, DialogTitle } from "./ui/dialog";

/** Keeps the panel inside the visual viewport while a virtual keyboard is open. */
function useVisualViewport(active: boolean) {
  useEffect(() => {
    const viewport = window.visualViewport;
    if (!active || !viewport) return;
    const root = document.documentElement;
    const update = () => {
      root.style.setProperty("--vv-height", `${viewport.height}px`);
      root.style.setProperty("--vv-top", `${viewport.offsetTop}px`);
    };
    update();
    viewport.addEventListener("resize", update);
    viewport.addEventListener("scroll", update);
    return () => {
      viewport.removeEventListener("resize", update);
      viewport.removeEventListener("scroll", update);
      root.style.removeProperty("--vv-height");
      root.style.removeProperty("--vv-top");
    };
  }, [active]);
}

/** Sends one explicit search to the catalogue. No record reaches the browser before that (SUS-1 section 12). */
export function SearchDialog({ open, onClose }: Pick<OverlayDialogProps, "open" | "onClose">) {
  const t = useT();
  const locale = useLocale();
  useVisualViewport(open);
  return (
    <Dialog open={open} onOpenChange={(next) => !next && onClose()}>
      <DialogPanel
        className="panel panel-search"
        data-panel
        onCloseAutoFocus={keepFocus}
        onOpenAutoFocus={(event) => {
          event.preventDefault();
          (event.currentTarget as HTMLElement).querySelector<HTMLElement>("input")?.focus();
        }}
      >
        <DialogHeader closeLabel={t.nav.close}>
          <DialogTitle className="text-entry font-medium">{t.search.title}</DialogTitle>
        </DialogHeader>
        <DialogDescription className="sr-only">{t.catalogue.dialogText}</DialogDescription>
        <form method="post" action={localize(locale, "/explore")} role="search" autoComplete="off" className="overflow-y-auto px-4 pb-6 md:px-6">
          <SearchField label={t.catalogue.searchLabel} help={t.catalogue.searchHelp} />
        </form>
      </DialogPanel>
    </Dialog>
  );
}
