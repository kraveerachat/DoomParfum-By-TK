---
id: DPT-PLAN-011-LR08-EVIDENCE-2
project: DoomParfum By TK
type: test_evidence
status: author_evidence
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, evidence, frontend, not-found, public-safe]
source_of_truth: "../../../../README.md"
---

# Evidence 2: redirect and custom server for the localized 404 (PUBLIC_SAFE)

2026-12-22, Claude Code, author. For revision r2 of [[Post_PR30_SUS1_Amendment_LR08_Localized_404]]. The same throwaway app as in [[2026-12-22_LR08_Localized_404_Evidence]] (Next.js 16.4.6, React 19.3.1, production build, invented data), with two more variants. Not independent evidence.

## Answers from the server

| Request | Option | Status | Text and language |
|---|---|---|---|
| Missing record, EN / TH | R | 307 to `/not-available` / `/th/not-available` | None; browsers do not show it |
| The same, service 1.5 s late | R | 307 after 1.5 s | The same |
| `/not-available`, `/th/not-available` | R | 404 | Complete, `lang="en"` / `lang="th"` |
| Existing record | R, S | 200 | Complete |
| Missing record, EN / TH | S | 404 | Complete, `lang="en"` / `lang="th"` |
| The same, service 1.5 s late | S | 404 | Complete |
| Unknown page, TH | S | 404 | Complete |

All answers were `no-store` and had no `ETag`.

## Comparison

The per-request nonce was replaced first.

| Pair | Status | Headers | Body |
|---|---|---|---|
| R: redirects of two missing records | Equal | Equal | Differ only by the requested address, which stands in the framework data |
| S: two missing records, addresses of different length | Equal | Equal | **Equal** |
| S: missing record and the fixed address | Equal | Equal | **Equal** |
| S: missing record and unknown page | – | – | Equal after replacing the address of the unknown page |
| S: 80 requests at once, both languages mixed | 80 of 80 are 404 | – | 80 of 80 with the localized text |

## Browser, Chrome and Edge

| Case | Result in both browsers |
|---|---|
| R, record address opened, JavaScript on | Right text; 307, then 404; 158 and 192 ms |
| R, Thai, **JavaScript off** | Right text, `lang="th"` |
| R, link inside the app, EN and TH | Right text and language |
| S, record address opened, JavaScript on | Right text; 404; address unchanged |
| S, Thai, **JavaScript off** | Right text, `lang="th"` |
| S, link inside the app | Right text |

Each case ran once in each browser. The only console message was the browser's own line about the status 404.

## From the Next.js documentation, version 16.4.6

- Custom server: "When using standalone output mode, it does not trace custom server files. […] These cannot be used together."
- `redirect`: in a streaming context it inserts a `meta` tag instead of an HTTP redirect. So LR-04 (no output before the read) stays necessary.

## Code

### Option R: `app/moved/[ref]/page.tsx`

```tsx
import {redirect} from "next/navigation";import {read} from "../../../lib";
export const dynamic="force-dynamic";
export default async function P({params}:{params:Promise<{ref:string}>}){const r=await read((await params).ref);if(!r)redirect("/not-available");return <main><h1>{r.name}</h1></main>}
```

### Option S: `server.mjs`

```js
// Option S: standard Next.js custom server. An empty framework 404 for a record is dropped before anything is sent,
// and the fixed "not available" address is rendered in its place, still as status 404.
import http from "node:http"; import next from "next";
const port=Number(process.argv[2]); const app=next({dev:false,hostname:"localhost",port}); await app.prepare(); const handle=app.getRequestHandler();
const fresh=(q,url)=>{const r=new http.IncomingMessage(q.socket);Object.assign(r,{method:q.method,url,httpVersion:q.httpVersion,headers:{...q.headers},rawHeaders:[...q.rawHeaders]});r.push(null);return r};
http.createServer((q,s)=>{
  const m=/^(\/th)?\/item\/[^/]+$/.exec(q.url.split("?")[0]); if(!m) return handle(q,s);
  const o={write:s.write,end:s.end,writeHead:s.writeHead,flushHeaders:s.flushHeaders}; let drop=false;
  const test=()=>drop||=!s.headersSent&&s.statusCode===404;
  s.writeHead=(c,...a)=>{s.statusCode=c;return test()?s:o.writeHead.call(s,c,...a)};
  s.flushHeaders=()=>test()?undefined:o.flushHeaders.call(s);
  s.write=(...a)=>test()?true:o.write.apply(s,a);
  s.end=(...a)=>{if(!test())return o.end.apply(s,a);Object.assign(s,o);for(const h of s.getHeaderNames())s.removeHeader(h);s.statusCode=200;handle(fresh(q,(m[1]??"")+"/not-available"),s);return s};
  handle(q,s);
}).listen(port,"localhost");
```
