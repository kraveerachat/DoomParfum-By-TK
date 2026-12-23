"use client";

import { ChevronDown } from "lucide-react";
import { useEffect, useState } from "react";
import { useT } from "@/i18n/client";
import { navigation } from "./navigation-memory";
import { SearchField } from "./search-field";
import { SelectField, type SelectOption } from "./select-field";

export type FormControl = { readonly name: string; readonly label: string; readonly value: string; readonly options: readonly SelectOption[] };
type Props = { readonly action: string; readonly query: string; readonly controls: readonly FormControl[] };

/**
 * Search text, filters and order in one form that works without scripting. Choosing a value changes
 * nothing until the form is sent, so a keyboard user can move through the options safely.
 */
export function CatalogueForm({ action, query, controls }: Props) {
  const t = useT();
  const [open, setOpen] = useState(false);
  return (
    <form method="post" action={action} role="search" aria-label={t.catalogue.searchLabel} autoComplete="off" className="mt-4">
      <SearchField label={t.catalogue.searchLabel} help={t.catalogue.searchHelp} value={query} />
      {controls.length > 0 && (
        <>
          <button
            type="button"
            className="filter-toggle button-quiet mt-5 w640:hidden"
            aria-expanded={open}
            aria-controls="explore-filters"
            onClick={() => setOpen(!open)}
          >
            {t.explore.filterToggle}
            <ChevronDown
              aria-hidden="true"
              size={20}
              strokeWidth={1.5}
              className={`transition-transform duration-(--motion-feedback) ${open ? "rotate-180" : ""}`}
            />
          </button>
          <div
            id="explore-filters"
            data-open={open || undefined}
            className="filter-panel mt-4 grid-cols-1 gap-4 w640:mt-3 w640:grid-cols-2 w640:gap-x-6 w640:gap-y-3 w1024:grid-cols-3"
          >
            {controls.map(({ name, label, value, options }) => (
              <SelectField key={name} inline name={name} label={label} defaultValue={value} options={options} />
            ))}
            <button type="submit" className="button-quiet justify-self-start">
              {t.catalogue.apply}
            </button>
          </div>
        </>
      )}
    </form>
  );
}

/** Removes address keys the reader does not declare. The page already ignored them. */
export function DropUnknownKeys({ keys }: { keys: readonly string[] }) {
  useEffect(() => {
    // Deferred so that the router's own history patch is already installed.
    const timer = setTimeout(() => {
      const url = new URL(window.location.href);
      const unknown = [...new Set(url.searchParams.keys())].filter((k) => !keys.includes(k));
      if (unknown.length === 0) return;
      for (const key of unknown) url.searchParams.delete(key);
      navigation.set(null);
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    }, 0);
    return () => clearTimeout(timer);
  });
  return null;
}
