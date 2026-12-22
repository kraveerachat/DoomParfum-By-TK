---
id: DPT-PLAN-011-AMENDMENT-SUS1-LR08
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-22
revision: r1
tags: [doomparfum, planning-amendment, application, frontend, not-found, public-safe]
source_of_truth: "../../README.md"
---

# Amendment to SUS-1 r8: localized 404 for missing records (PROPOSED, r1)

> **PROPOSED. Documentation only.** Not in force until it is reviewed and the Human Owner merges it. It is a separate document because the accepted contract is bound to its hash and is not edited: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62`. Until the merge, r8 applies as written and live record pages stay blocked.

## 1. The question in short

The contract asks that a missing perfume record gets an HTTP 404 whose **first response** already contains the text in the right language. The current Next.js version cannot do that with its stable functions.

**Recommendation: option A.** Accept, for missing **records** only, that the server sends a real 404 and the localized text appears once the page's scripts run, normally in about 0.3 seconds. Missing **pages** keep a complete 404 in the first response. The exception ends when Next.js fixes the fault.

The price: a visitor without JavaScript sees an empty page for a missing record. Status and privacy rules are not relaxed.

## 2. Why r8 cannot be met today

When a page calls `notFound()`, Next.js 16.4.6 sends an internal error document: status 404, no language, no text. The browser then builds the localized page. The number of root layouts makes no difference (IMP-WEB-04 S1, local, not published).

This is a known, open fault in Next.js:

| Source, read 2026-12-22 | State |
|---|---|
| [vercel/next.js #62228](https://github.com/vercel/next.js/issues/62228) | Open since 2024-02-19 |
| [#99287](https://github.com/vercel/next.js/issues/99287), [#99793](https://github.com/vercel/next.js/issues/99793) | Open |
| [#100596](https://github.com/vercel/next.js/issues/100596) | Closed as duplicate; states that 16.5.3 and 16.6.0-canary.28 still fail |
| Proposed fixes #98583, #100648, #100606 | Not merged |
| [facebook/react #37906](https://github.com/facebook/react/pull/37906), related | Open; reports a page that stays blank for up to about 60 seconds |

An upgrade does not solve it now, and no fix date is known.

## 3. Options

| Option | Status | Text in the first response | Cost and risk | Assessment |
|---|---|---|---|---|
| **A.** Stable `notFound()`, one root layout | 404 | Pages yes, records no | Smallest change. Empty without JavaScript. Depends on scripts loading | **Recommended, as an interim rule** |
| **P.** Record page in the older Pages Router | 404 | Yes, for both | Two routers in one app, the record page rewritten now and again later, its own React copy, different framework data | **Fallback** if text without JavaScript is required |
| **M.** A front server replaces the empty document | 404 | Yes | New component in the private response path; belongs to the open question UP-G1 | Not now |
| LR-08-A, experimental function | 404 | Pages yes, records no | Experimental, and does not solve the problem | Rejected |
| LR-08-C, proxy asks the service first | 404 | Yes | Two reads for each request, data access in the proxy | Stays rejected |
| Prebuilt 404 page, cached | 404 | Possible | Needs caching or a known list of records; private pages allow neither | Not usable |
| Status 200 with an "unavailable" text | **200** | Yes | Wrong answer to browsers and tools | Excluded by the Owner |
| Wait for a fix | – | – | No date; blocks all live record pages | Not recommended |

A list of valid records in the proxy, as the mock has, is not an option for live data (LR-02).

## 4. Evidence

Author measurements on a small test app with Next.js 16.4.6, synthetic data only: [[2026-12-22_LR08_Localized_404_Evidence]].

| Case, English and Thai | Status | First response |
|---|---|---|
| A, missing page | 404 | Complete, right language |
| A, missing record | 404 | Empty document |
| A, missing record, service answers 1.5 s late | 404 | Empty document |
| P, missing record, also late | 404 | Complete, right language |

- **Browser, option A:** the text appeared in all 96 normal loads in Chrome and Edge, longest 408 ms; the English medians were 258 and 301 ms. With the stylesheet delayed by 400 ms, all 80 loads showed the text, longest 1,095 ms; option P was about as slow (longest 1,017 ms). None of these 176 loads stayed blank.
- **Same answer for different missing records:** same status, same headers apart from the nonce, same body apart from the nonce and the requested address.
- The requested address appears in the page data of **both** A and P. "No echo" as r8 words it is met by neither.

Not measured: the real read service, a slow phone, a screen reader, Firefox, Safari. The blank-page fault from the React report was not seen, but this does not prove that it cannot happen.

## 5. Proposed replacement text

Only these rows change. Everything else in r8 stays, including LR-01, LR-02, LR-04, LR-05, LR-07, §10A for headers, and UP-G1.

| Clause | Text in force after the merge |
|---|---|
| **LR-03** | Validity is decided by the read service at render time. Any `unavailable` outcome yields HTTP **404** in the first response line, with `no-store` and all privacy headers. **For an unknown route,** the first response also contains the localized text and the document language of the path. **For a record,** the localized text and the document language may appear after the page's scripts run, while the framework fault named in §2 of this amendment exists. The answer is equivalent for every cause under LR-06. The response shows no reference in visible text and names no cause. The address that the requester sent may appear in links and framework data of the same response, and nowhere else |
| **LR-06** | (a) All `unavailable` causes of a **record** (malformed, nonexistent, hidden, denied, revoked, expired) are equivalent under §10A, in the first response and after scripts have run. (b) A missing record and an unknown route have the same status, the same privacy headers and, after scripts have run, the same language, title, visible text and landmarks. Their first response bodies may differ, because the shape of the address already tells the requester which of the two was asked for |
| **LR-08** | The method for the live 404 is one root layout, a localized not-found page and the stable `notFound()`, called after the service read and before any output. No `experimental.*` routing option, no data access in the proxy, no list of records, no status 200. This settles the 404 method only. Live record pages keep every other gate, including UP-G1 |
| **§10A, body and length** | Before comparison, every occurrence of the address that the requester sent is replaced by one placeholder, in addition to the nonce. Length is compared after this step. No other value is replaced |
| **§9, `unavailable`** | "Equivalent to an unknown route" is read as LR-06 (b). "No reference echo" is read as LR-03 |
| **§10B, SP-01** | Unknown routes: as in r8. Unknown records: status 404 and the no-store headers in the first response; language, text and return link with JavaScript on |
| **§10B, SP-03** | Pairwise comparison under LR-06 (a) and (b) |
| **APP03-T10** | The six record causes are compared under LR-06 (a), each with the unknown route under LR-06 (b), in English and Thai |
| **APP03-T18** | Unchanged; a live build with an experimental routing option fails |

### Why the difference in LR-06 (b) reveals nothing

The first response differs between `/perfume/<anything>` and `/unknown-page`. The requester already knows which address they typed. What must stay hidden is whether a record exists, and why it is not shown. All those causes stay in one group with one answer.

## 6. Acceptance criteria for the implementation

For the later live task (U07). **SPECIFIED, NOT RUN.**

| ID | Criterion |
|---|---|
| AC-404-1 | Each of the six record causes returns 404 in the first response line, in both languages, from the real read service or its contract test double |
| AC-404-2 | A service answer delayed by 1.5 s still gives 404, never a started 200 |
| AC-404-3 | No `loading.js` and no Suspense boundary above the record read; an automatic check enforces it |
| AC-404-4 | The six causes pass LR-06 (a). A deliberately added difference makes the test fail |
| AC-404-5 | A missing record and an unknown route pass LR-06 (b) in Chrome and Edge |
| AC-404-6 | An unknown route is complete with JavaScript off, in both languages |
| AC-404-7 | With JavaScript on, the record 404 shows the right `lang`, one main heading and a return link that works from the keyboard and keeps the language. No accessibility finding from axe, no sideways scrolling at 375 and 1440 px |
| AC-404-8 | Blank-page test: at least 100 fresh loads for each browser, half with a delayed stylesheet. Text visible within 3 s in every load. One failure stops the release and goes to the Owner |
| AC-404-9 | No `ETag`, `Last-Modified`, `Server-Timing` or cause-specific header or cookie |
| AC-404-10 | One service read for each request, also when the page builds its title |
| AC-404-11 | Every script carries the nonce of its response; no policy error in the console |
| AC-404-12 | The proxy contains no record list and makes no service call |

## 7. When the exception ends

1. At **every** Next.js or React upgrade, repeat AC-404-1, -2, -6 and -8 and request a missing record with JavaScript off.
2. If the first response then contains the localized text, the exception for records ends. LR-03 applies to records as it does to routes, and AC-404-6 covers both.
3. If the blank page occurs in practice, or the Owner needs text without JavaScript, option P is the documented fallback. It needs its own decision.

## 8. What stays as it is

- The accepted mock keeps its experimental function on Next.js 16.4.6. V1.2 (#48) does not change.
- The IMP-WEB-04 prototype is evidence. It is not merged or built into the app.
- U03, W-R7, UP-G1, T39, T46, B-2, B-3, C-PUBLIC-H, C-PROV and G-IND are unchanged.

## 9. Owner decision

| ID | Question | Recommendation |
|---|---|---|
| **L1** | Which behaviour applies to a missing live record? | **Option A**, with §5 to §7. Choose P only if an empty page without JavaScript is not acceptable |

An independent planning review of §5 comes before the merge, because it changes accepted text. The merge of this document's PR is the answer to L1. No review has taken place.
