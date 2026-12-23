"use client";

import { Search } from "lucide-react";
import { useId, type Ref } from "react";
import { useT } from "@/i18n/client";

type Props = { readonly label: string; readonly help: string; readonly value?: string; readonly ref?: Ref<HTMLInputElement> };

/**
 * The catalogue's search text with its submit button, inside a form that posts it. The text is never
 * filtered or kept in the browser. 128 UTF-16 units can never exceed the contract's 128 characters.
 */
export function SearchField({ label, help, value = "", ref }: Props) {
  const id = useId();
  const t = useT();
  return (
    <div>
      <div className="flex flex-wrap items-baseline justify-between gap-x-6">
        <label htmlFor={id} className="type-control font-medium">
          {label}
        </label>
        <p id={`${id}-help`} className="text-meta text-text-secondary">
          {help}
        </p>
      </div>
      <div className="mt-1.5 flex gap-3">
        <div className="relative min-w-0 flex-1">
          <Search
            aria-hidden="true"
            size={20}
            strokeWidth={1.5}
            className="text-text-secondary pointer-events-none absolute start-3.5 top-1/2 -translate-y-1/2"
          />
          <input
            ref={ref}
            id={id}
            name="query"
            type="text"
            inputMode="search"
            enterKeyHint="search"
            autoComplete="off"
            autoCorrect="off"
            spellCheck={false}
            maxLength={128}
            defaultValue={value}
            aria-describedby={`${id}-help`}
            className="field-control ps-11"
          />
        </div>
        <button type="submit" className="button-primary flex-none">
          {t.catalogue.search}
        </button>
      </div>
    </div>
  );
}
