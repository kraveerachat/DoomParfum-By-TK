/** Catalogue addresses. Filters and the order may be in the address; the search text never is. */
export const FILTER_KEYS = ["brand", "concentration", "note", "family"] as const;
export const ADDRESS_KEYS = [...FILTER_KEYS, "sort"] as const;
export type AddressKey = (typeof ADDRESS_KEYS)[number];
export type Address = { readonly [K in AddressKey]?: string };

export function catalogueHref(base: string, address: Address = {}, page?: string): string {
  const params = new URLSearchParams();
  for (const key of ADDRESS_KEYS) if (address[key]) params.set(key, address[key]);
  if (page) params.set("page", page);
  return params.size ? `${base}?${params}` : base;
}
