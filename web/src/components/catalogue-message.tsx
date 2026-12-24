import Link from "next/link";

type Props = { readonly state: string; readonly title: string; readonly text: string; readonly href?: string; readonly action?: string };

/** One catalogue state without a list: a heading that can be found, a sentence and, where there is one, a way on. */
export function CatalogueMessage({ state, title, text, href, action }: Props) {
  return (
    <div className="py-12" data-state={state}>
      <h2 tabIndex={-1} data-list-heading className="type-entry">
        {title}
      </h2>
      <p className="text-text-secondary mt-2 max-w-[52ch]">{text}</p>
      {href && (
        <Link href={href} prefetch={false} data-focus-key="state-action" className="button-quiet mt-5">
          {action}
        </Link>
      )}
    </div>
  );
}
