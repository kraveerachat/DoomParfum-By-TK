---
id: DPT-PLAN-011-AMENDMENT-SUS1-LR08
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-22
revision: r3
tags: [doomparfum, planning-amendment, application, frontend, not-found, public-safe]
source_of_truth: "../../README.md"
---

# Amendment to SUS-1 r8: localized 404 for missing records (PROPOSED, r3)

> **PROPOSED. Documentation only.** Not in force until it is reviewed and the Human Owner merges it. It is a separate document because the accepted contract is bound to its hash and is not edited: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62`. Until the merge, r8 applies as written and live record pages stay blocked.

| Revision | Commit | Change |
|---|---|---|
| r1 | `3cd6881479d6d75c375966534ca759871d459fd5`, published in Draft PR #51 | Recommended option A: the text of a missing record appears only with JavaScript |
| r2 | `dc5088e408429e31f4b1eaedc74f538e10e82836`, published in #51 | Withdraws that recommendation. Adds two tested options that need no JavaScript, R and S, and recommends R |
| **r3** | this revision | Records the Owner's preferred direction and spells out the tradeoff of R (section 3). **Sections 5 and 6 are unchanged** |

## 1. The question in short

A missing perfume record must give an honest "not found" page: real 404 status, right language, readable without JavaScript, and the same answer whatever the cause. The usual Next.js function for this, `notFound()`, sends an empty 404 for a record. That is an open fault (section 2).

**Recommendation: option R.** The address of a missing record sends the browser on to one fixed address, `/not-available` or `/th/not-available`. That address answers with a complete 404. It works without JavaScript, in both languages, with one standard function.

**The price:** the first answer is a redirect (307), not the 404 itself, and the address bar shows the fixed address. So r8 is not met to the letter and the Owner must agree. On 2026-12-22 the Owner named R as the **preferred direction, not as an approval**. **If the 404 has to come from the record's own address, option S does it,** with more work and more risk.

## 2. Why the usual way fails

When a page calls `notFound()`, Next.js 16.4.6 sends an internal error document: status 404, no language, no text. The browser builds the localized page afterwards. The number of root layouts makes no difference (IMP-WEB-04 S1, local, not published).

| Source, read 2026-12-22 | State |
|---|---|
| [vercel/next.js #62228](https://github.com/vercel/next.js/issues/62228) | Open since 2024-02-19 |
| [#99287](https://github.com/vercel/next.js/issues/99287), [#99793](https://github.com/vercel/next.js/issues/99793) | Open |
| [#100596](https://github.com/vercel/next.js/issues/100596) | Closed as duplicate; states that 16.5.3 and 16.6.0-canary.28 still fail |
| Proposed fixes #98583, #100648, #100606 | Not merged |
| [facebook/react #37906](https://github.com/facebook/react/pull/37906), related | Open; reports a page that stays blank for up to about 60 seconds |

An upgrade does not solve it now, and no fix date is known.

## 3. Options

All results are measured on Next.js 16.4.6, in English and Thai, also with a service that answers 1.5 s late.

| | **R. Redirect to a fixed 404** | **S. Custom server** | **P. Pages Router for this page** | **A. `notFound()` as it is** |
|---|---|---|---|---|
| Final status | 404 | 404 | 404 | 404 |
| First answer of the record address | **307**, then 404 | 404 | 404 | 404 |
| Text and language without JavaScript | **Complete** | **Complete** | **Complete** | **None** |
| Address in the bar | Fixed address | Record address | Record address | Record address |
| Repeats the requested reference | Only in the redirect's hidden data; not in the 404 page | **Nowhere** | In hidden page data | In hidden page data |
| Same page as an unknown address | Yes | Yes | No | No |
| Own code | One line for each record page | About 25 lines that hold back and replace an answer | Record page written twice | None |
| Build | Unchanged | **The `standalone` build of our Docker image cannot be used with a custom server** (Next.js documentation) | Two routers, own React copy | Unchanged |
| Meets r8 to the letter | No: first answer is a redirect | **Yes** (own address of an unknown page excepted) | No: differs from an unknown page | No |
| Security review | Normal | Needed: own code in the path of every private record page | Normal | Normal |

Not usable: the experimental function (does not solve it), asking the service from the proxy (rejected in r8), a list of records in the proxy (forbidden by LR-02), a cached page (private pages are never cached), status 200 (excluded by the Owner).

### The tradeoff of R

One request for a missing record has two answers:

| Step | Address | Answer | Content |
|---|---|---|---|
| 1 | `/perfume/<record>` | **307, temporary redirect,** `no-store` | Nothing for the visitor to read |
| 2 | `/not-available`, or `/th/not-available` | **404** | The complete page in the right language, also without JavaScript |

| Given up | Kept |
|---|---|
| The record address itself does not answer 404 | The final answer is a real 404, never a 200 |
| The address bar shows the fixed address; reloading does not try the record again | The visitor always gets a readable explanation and a way back |
| A program that does not follow redirects sees 307 only | "Temporary" and `no-store` say that the answer must not be remembered; a record that becomes available later works at its own address |
| r8 is not met to the letter in LR-03 and LR-06 | Every cause still gives the same two answers, so the cause is not revealed |

**R does not change any protected control:** permissions, the read service, the rules about what may be revealed, and UP-G1 stay as they are.

### Why R before S

- **Reliable:** R uses a documented function as intended. S catches an answer of the framework and swaps it; a framework update can break that silently.
- **Private:** in R the final page is the same page for every missing record and every unknown address.
- **Small and easy to remove** once the fault is fixed.
- **What R gives up:** the visitor cannot reload the original address from the page; they go back or search again. A program that does not follow redirects sees 307. Neither hides that the record is unavailable.

Choose S if the exact record address must answer 404 itself.

## 4. Evidence

[[2026-12-22_LR08_Localized_404_Evidence_2]] for R and S; [[2026-12-22_LR08_Localized_404_Evidence]] for A and P. Author measurements with invented data.

Not measured: the real read service, a slow phone, a screen reader, Firefox, Safari, option S inside our Docker image.

## 5. Proposed replacement text (option R)

Only these rows change. Everything else in r8 stays, including LR-01, LR-02, LR-04, LR-05, LR-07, the header rules of §10A, and UP-G1.

| Clause | Text in force after the merge |
|---|---|
| **LR-03** | Validity is decided by the read service at render time. Every `unavailable` outcome of a record ends in HTTP **404** with complete localized text, the document language of the path and `no-store`, without client-side scripts. The record address answers with a temporary redirect (307, `no-store`) to one fixed address for each language; that address answers 404 in its first response line. Status, headers and target of the redirect are the same for every cause. The 404 page contains no reference and no cause. The requested address may appear in the undisplayed body of the redirect and nowhere else |
| **LR-06** | (a) The redirects for all causes (malformed, nonexistent, hidden, denied, revoked, expired) are equivalent under §10A. (b) They lead to one and the same 404 page. (c) That page and the 404 of an unknown route are equivalent under §10A |
| **LR-08** | The method is the stable `redirect()`, called after the service read and before any output, together with one root layout and a localized not-found page. The fixed addresses are not pages of their own and carry no parameter. No `experimental.*` routing option, no data access in the proxy, no list of records, no status 200, no permanent redirect. This settles the 404 method only. Live record pages keep every other gate, including UP-G1 |
| **§10A, body and length** | Before comparison, the address of the request itself is replaced by one placeholder, in addition to the nonce. Length is compared after this step. No other value is replaced |
| **§9, `unavailable`** | Read as LR-03 and LR-06 |
| **§10B, SP-01 and SP-03** | "Unknown record" means the final answer after the redirect; the redirect itself is checked under LR-06 (a) |
| **APP03-T10** | The six record causes under LR-06 (a) and (b), and the unknown route under (c), in English and Thai |
| **APP03-T18** | Unchanged |

### If the Owner chooses S instead

LR-03 and LR-06 stay exactly as in r8. Two rows change: LR-08 names a Next.js custom server that replaces the framework's empty 404 before anything is sent, and §10A gets the placeholder rule above for unknown routes. Before that, three things need their own plan and review: a build without `standalone`, the security review of the server code, and its relation to UP-G1.

## 6. Acceptance criteria for the implementation (option R)

For the later live task (U07). **SPECIFIED, NOT RUN.**

| ID | Criterion |
|---|---|
| AC-404-1 | Each of the six record causes, in both languages, from the real read service or its contract test double, gives 307 with the fixed target, then 404 |
| AC-404-2 | A service answer delayed by 1.5 s gives the same; never a started 200 and never a redirect made by script or `meta` tag |
| AC-404-3 | No `loading.js` and no Suspense boundary above the record read; an automatic check enforces it |
| AC-404-4 | LR-06 (a), (b) and (c) pass. A deliberately added difference makes each test fail |
| AC-404-5 | **With JavaScript off:** right `lang`, one main heading, the explanation and a working return link, for a missing record and an unknown route, in Chrome and Edge |
| AC-404-6 | The return link works from the keyboard and keeps the language. No axe finding; no sideways scrolling at 375 and 1440 px. Read once with a screen reader |
| AC-404-7 | From a link inside the app, the same page appears; the browser's Back button returns to the list |
| AC-404-8 | The fixed addresses answer 404 when opened directly and take no parameter |
| AC-404-9 | No `ETag`, `Last-Modified`, `Server-Timing` or cause-specific header or cookie on the redirect or the page |
| AC-404-10 | One service read for each request, also when the page builds its title |
| AC-404-11 | Every script carries the nonce of its response; no policy error in the console |
| AC-404-12 | The proxy contains no record list and makes no service call |

## 7. When the workaround ends

At every Next.js or React upgrade, request a missing record from a page that uses `notFound()`, with JavaScript off. If it then shows the localized text with status 404 at its own address, a new amendment can replace the redirect. LR-03 of r8 applies again from its merge.

## 8. What stays as it is

- The accepted mock keeps its experimental function on Next.js 16.4.6. V1.2 (#48) does not change.
- The IMP-WEB-04 prototype is evidence. It is not merged or built into the app.
- U03, W-R7, UP-G1, T39, T46, B-2, B-3, C-PUBLIC-H, C-PROV and G-IND are unchanged.

## 9. Owner decision

| ID | Question | Recommendation |
|---|---|---|
| **L1** | How is a missing live record answered? | **Option R** (section 5). **Option S** if the record address itself must answer 404 |

The Owner's preferred direction is R (2026-12-22). It becomes a decision only with the approval of this amendment.

An independent planning review of section 5 comes before the merge, because it changes accepted text. No review has taken place.
