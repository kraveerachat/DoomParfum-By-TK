---
id: DPT-PLAN-011-LR08-EVIDENCE
project: DoomParfum By TK
type: test_evidence
status: author_evidence
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, evidence, frontend, not-found, public-safe]
source_of_truth: "../../../../README.md"
---

# Evidence: localized 404, App Router and Pages Router (PUBLIC_SAFE)

2026-12-22, Claude Code, author. For [[Post_PR30_SUS1_Amendment_LR08_Localized_404]]. A small throwaway app outside the repository, invented data, production build (`next build`, `next start`), Next.js 16.4.6, React 19.3.1, Windows 11, local machine. Not independent evidence.

## First response from the server

| Case | Status | `<html>` in the first response | Text |
|---|---|---|---|
| App Router, unknown page, EN / TH | 404 | `lang="en"` / `lang="th"` | Complete |
| App Router, `notFound()` in the record page, EN / TH | 404 | `id="__next_error__"`, no `lang` | None, no stylesheet link |
| The same, read delayed by 1.5 s | 404 | The same | None |
| Pages Router, `getServerSideProps` with `res.statusCode = 404`, EN / TH, also delayed | 404 | `lang="en"` / `lang="th"` | Complete |

## Two different missing addresses compared

The per-request nonce was replaced first.

| Pair | Headers | Body |
|---|---|---|
| App record and App record | Equal, including the nonce in the `link` header | Equal after replacing the requested address |
| Pages record and Pages record | Equal | Equal after replacing the requested address |
| App record and App unknown page | Not equal | Not equal (4,926 and 1,953 characters) |
| Pages record and Pages catch-all page | `content-length` differs by 1 | Not equal: the framework data names the route |

The requested address is in the framework data of every variant. With default settings the Pages Router adds an `ETag`; `generateEtags: false` removes it.

## Browser: time until the text is visible

Fresh browser context for each load, 4 at a time. "Delayed" means that the stylesheet arrives 400 ms late.

| Case | Chrome: visible, median, longest | Edge: visible, median, longest |
|---|---|---|
| App record, English | 40 of 40, 258 ms, 355 ms | 40 of 40, 301 ms, 408 ms |
| App record, Thai | 8 of 8, 239 ms, 292 ms | 8 of 8, 295 ms, 406 ms |
| App record, English, delayed | 40 of 40, 976 ms, 1,070 ms | 40 of 40, 1,020 ms, 1,095 ms |
| App unknown page, delayed | 16 of 16, 157 ms, 189 ms | 16 of 16, 176 ms, 197 ms |
| Pages record, delayed | 16 of 16, 981 ms, 992 ms | 16 of 16, 992 ms, 1,017 ms |
| App record, JavaScript off | **0 of 1** | **0 of 1** |
| Pages record, Thai, JavaScript off | 1 of 1, 75 ms | 1 of 1, 85 ms |

- App record with JavaScript: 176 loads, none stayed blank. The script waited up to 9 s for the text.
- The short times for the unknown page in the delayed run were not explained; that row is not used for a conclusion.
- Every script carried the nonce of its response. No console error apart from the 404 itself.

## Test app

### `lib.ts`

```tsx
export async function read(ref:string){const d=ref.startsWith("slow")?1500:20;await new Promise(r=>setTimeout(r,d));return ref==="known"?{name:"Known item"}:null}
```

### `proxy.ts`

```tsx
import {NextRequest,NextResponse} from "next/server";
export function proxy(q:NextRequest){const n=btoa(crypto.randomUUID());const c=`default-src 'self'; script-src 'self' 'nonce-${n}' 'strict-dynamic'; style-src 'self' 'nonce-${n}'; object-src 'none'; base-uri 'none'`;const h=new Headers(q.headers);h.set("x-nonce",n);h.set("Content-Security-Policy",c);h.set("x-lang",q.nextUrl.pathname.startsWith("/th")?"th":"en");const r=NextResponse.next({request:{headers:h}});r.headers.set("Content-Security-Policy",c);return r}
export const config={matcher:["/((?!_next).*)"]};
```

### `app/layout.tsx`

```tsx
import "./globals.css";import {headers} from "next/headers";
export default async function L({children}:{children:React.ReactNode}){const h=await headers();return <html lang={h.get("x-lang")??"en"}><body><header><a href="/">Home</a></header>{children}</body></html>}
```

### `app/not-found.tsx`

```tsx
import {headers} from "next/headers";
export default async function N(){const th=(await headers()).get("x-lang")==="th";return <main><h1>{th?"ไม่พบหน้านี้":"Page not found"}</h1><a href={th?"/th":"/"}>{th?"กลับ":"Back"}</a></main>}
```

### `app/item/[ref]/page.tsx`

```tsx
import {notFound} from "next/navigation";import {read} from "../../../lib";
export const dynamic="force-dynamic";
export default async function P({params}:{params:Promise<{ref:string}>}){const r=await read((await params).ref);if(!r)notFound();return <main><h1>{r.name}</h1></main>}
```

### `legacy.tsx`

```tsx
import type {GetServerSideProps} from "next";import {read} from "./lib";
type P={name:string|null;th:boolean};
export const make=(th:boolean):GetServerSideProps<P>=>async({params,res})=>{const r=await read(String(params?.ref));res.setHeader("Cache-Control","private, no-store");if(!r)res.statusCode=404;return{props:{name:r?.name??null,th}}};
export function View({name,th}:P){return <><header><a href="/">Home</a></header><main><h1>{name??(th?"ไม่พบหน้านี้":"Page not found")}</h1></main></>}
```

### `pages/legacy/[ref].tsx`

```tsx
import {make,View} from "../../legacy";export const getServerSideProps=make(false);export default View;
```

`next.config.mjs` for the comparison run: `poweredByHeader: false`, `generateEtags: false`, `compress: false`. The Thai files are the same code under `th/`.
