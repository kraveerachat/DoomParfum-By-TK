---
id: DPT-PLAN-011-AMENDMENT-SUS1-LR08
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r5
tags: [doomparfum, planning-amendment, application, frontend, not-found, public-safe]
source_of_truth: "../../README.md"
---

# Amendment to SUS-1 r8: localized 404 for missing records (PROPOSED, r5)

> **PROPOSED. Documentation only.** Not in force until it is reviewed and the Human Owner merges it. It is a separate document because the accepted contract is bound to its hash and is not edited: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8]], SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62`. Until the merge, r8 applies as written and live record pages stay blocked.

| Revision | Commit | Change |
|---|---|---|
| r1 | `3cd6881479d6d75c375966534ca759871d459fd5`, published in Draft PR #51 | Recommended option A: the text of a missing record appears only with JavaScript |
| r2 | `dc5088e408429e31f4b1eaedc74f538e10e82836`, published in #51 | Withdraws that recommendation. Adds two tested options that need no JavaScript, R and S, and recommends R |
| r3 | `fe4c757e532a84f38525ad948de2bff6856ddbbf`, published in #51, SHA-256 `265cce1f28c2cce312335e483c8cbaf59925984dbbcdaa6425f256c534aa3f0c` | Records the Owner's preferred direction and spells out the tradeoff of R (section 3) |
| r4 | `071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2`, published in #51, SHA-256 `d9e995e7c4f1dfcc9a6d8c2ce4829f0d4aabd672766ae6f0b8cc7c9d85cd2315` | Answers findings LR08-01 to LR08-03 of the bounded external review ([[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]). Section 5 now names **every** place in r8 that changes, and keeps the 404 blocked until the checks have passed. Section 5.2 holds back one exception for specialized review. Direction R is unchanged |
| **r5** | this revision | Two wording corrections from the check of r4, both in section 5.1: the explanatory paragraph of §10B gets its own row, and SP-01 to SP-08 are named as spike criteria of §10B. No rule, criterion or gate changes |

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

Author measurements on Next.js 16.4.6. **Server answers** were measured in English and Thai, also with a service that answers 1.5 s late. **In the browser with JavaScript off,** R and S were opened in Thai only. A cell marked "by design" was not measured.

| | **R. Redirect to a fixed 404** | **S. Custom server** | **P. Pages Router for this page** | **A. `notFound()` as it is** |
|---|---|---|---|---|
| Final status | 404 | 404 | 404 | 404 |
| First answer of the record address | **307**, then 404 | 404 | 404 | 404 |
| Text and language without JavaScript | **Complete** | **Complete** | **Complete** | **None** |
| Address in the bar | Fixed address | Record address | Record address | Record address |
| Repeats the requested reference | Only in the redirect's hidden data; not in the 404 page | **Nowhere** | In hidden page data | In hidden page data |
| Same page as an unknown address | **By design, not measured directly** | Yes, after replacing the requested address | No | No |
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
| r8 is not met to the letter in LR-03 and LR-06 | Every cause is designed to give the same two answers. Only "does not exist" was simulated; AC-404-1 will test the others |

**R does not change any protected control:** permissions, the read service, the rules about what may be revealed, and UP-G1 stay as they are.

### Why R before S

- **Reliable:** R uses a documented function as intended. S catches an answer of the framework and swaps it; a framework update can break that silently.
- **Private:** in R the final page is, by design, the same page for every missing record and every unknown address.
- **Small and easy to remove** once the fault is fixed.
- **What R gives up:** the visitor cannot reload the original address from the page; they go back or search again. A program that does not follow redirects sees 307. Neither hides that the record is unavailable.

Choose S if the exact record address must answer 404 itself.

## 4. Evidence

[[2026-12-22_LR08_Localized_404_Evidence_2]] for R and S; [[2026-12-22_LR08_Localized_404_Evidence]] for A and P. Author measurements with invented data.

Not measured: the real read service; the causes hidden, denied, revoked and expired; R's final page against the page of an unknown address; an English page in the browser with JavaScript off; the status of the background request for links inside the app; a slow phone; a screen reader; Firefox; Safari; option S inside our Docker image.

These are author measurements. The external reviewer read them and did not repeat them.

## 5. Proposed replacement text (option R)

Only the places in 5.1 change. Everything else in r8 stays word for word, including LR-01, LR-02, LR-04, LR-05, LR-07, the header rules of §10A, the timing rule, and UP-G1.

**Two meanings of "SP" in r8.** In this amendment, SP-01 to SP-08 always mean the **spike criteria of r8 §10B**. The session rules SP-01 to SP-06 of r8 §4, and every other place that refers to them, are different and do not change.

### 5.1 Text in force after the merge

| Place in r8 | Text after the merge |
|---|---|
| **§9, row `unavailable`** | UI response: redirect to the fixed localized address, which shows the localized not-found page. Status: **307, then 404**. View: as LR-03 and LR-06. No cause is given |
| **LR-03** | Validity is decided by the read service at render time. Every `unavailable` outcome of a record ends in HTTP **404** with complete localized text, the document language of the path and `no-store`, without client-side scripts. The record address answers with a temporary redirect (307, `no-store`) to one fixed address for each language; that address answers 404 in its first response line. Status, headers and target of the redirect are the same for every cause. The 404 page contains no reference and no cause |
| **LR-06** | (a) The redirects for all causes (malformed, nonexistent, hidden, denied, revoked, expired) are equivalent under §10A. (b) They lead to one and the same 404 page. (c) That page and the 404 of an unknown route are equivalent under §10A |
| **LR-08** | The method is the stable `redirect()`, called after the service read and before any output, together with one root layout and a localized not-found page. The fixed addresses are not pages of their own and carry no parameter. No `experimental.*` routing option, no data access in the proxy, no list of records, no status 200, no permanent redirect. **The live 404 remains BLOCKED** until the §10B spike criteria SP-01 to SP-04, as amended here, have passed and the result is accepted. There is still no silent fallback to LR-08-A or LR-08-C |
| **§10, option table, LR-08-B** | The one root layout and the localized `not-found.tsx` stay. The record page no longer uses `notFound()`, because the test showed that this gives no text (IMP-WEB-04, BLOCKED) |
| **§10B, "Unknown records"** | The detail page calls the stable `redirect()` after the service returns `unavailable` and before any output (LR-04). The target is the fixed address of the language |
| **§10B, "Unknown routes"** | Unchanged. The fixed addresses match no page, so they reach the localized not-found page in the same way as every unknown route. The words "as unknown records" there mean the final 404 page of a record |
| **§10B, paragraph "Why this is only a candidate"** | **Replaced by:** "Why this is still only a candidate. For unknown records, the stable `notFound()` was tested on Next.js 16.4.6 and gave a 404 without server-rendered text (IMP-WEB-04, BLOCKED). A record address therefore answers with the redirect of LR-03, and only the fixed address returns 404 in its first response line. For unknown routes and the fixed addresses, one root layout with the segment `not-found.tsx` and a catch-all must give a first-response 404 with the right server-rendered `lang` on the pinned Next.js version. This is not demonstrated until the spike criteria below have passed and the result is accepted." |
| **§10B, spike criterion SP-01** | On the pinned Next.js version, with JavaScript disabled: an unknown English route and an unknown Thai route each return status 404 in the first response line, as in r8. An unknown record in each language returns **307 with the fixed target and `no-store` in its first response**, and the fixed address then returns 404 **in its first response line**. Every 404 has `<html lang>` `en` or `th`, server-rendered visible content and the no-store headers |
| **§10B, spike criterion SP-03** | The four **final 404 responses** of spike criterion SP-01 are pairwise equivalent per language under §10A. The redirects are compared with each other under LR-06 (a), not with a 404 |
| **§10B, spike criterion SP-08** | No Suspense boundary or `loading.js` above any detail read. A delayed service response still yields 307 and then 404; never a streamed 200, and never a redirect made by a `meta` tag or a script |
| **§10B, spike criteria SP-02, SP-04 to SP-07** | **Unchanged.** SP-04 also covers the redirect targets: they have no `/en` prefix |
| **§10B, blocker rule** | If the §10B spike criteria SP-01 to SP-04, as amended, cannot all pass with stable APIs, the live task reports this to the Owner with evidence. The live 404, and therefore live detail pages, stay blocked until the Owner decides; LR-08-A is not used without a new explicit Owner decision |
| **§15, APP03-T10** | The six record causes under LR-06 (a) and (b), and the unknown route under (c), in English and Thai. Expected: 307 with the fixed target, then 404, for records; 404 for the unknown route. Nonce, streaming and timing rules as in r8 |
| **§15, APP03-T18 and T34** | Unchanged |
| **§16, item 4** | After the merge, the part about LR-08-B is answered by L1 for the method only. The part about UP-G1 is unchanged |

**What the merge does and does not do.** It chooses the method. It does not say that the §10B spike criteria SP-01 to SP-08 or APP03-T10 have passed: all of them stay SPECIFIED, NOT RUN. Live record pages keep every other gate, including UP-G1 and U03.

### 5.2 Held back for specialized review

The framework writes the requested address into data that the browser does not show. Two missing records therefore give redirects whose bodies differ in exactly this value. The page of an unknown address carries its own address in the same way. Under §10A of r8 both are differences. r3 proposed an exception. The external reviewer did not judge it and reserved it for specialized review, so **r4 took it out of the text that a merge puts in force.**

| Held item | Proposed text, NOT in force with this merge |
|---|---|
| **H-1, §10A, body and length** | Before comparison, the address of the request itself is replaced by one placeholder, in addition to the nonce. Length is compared after this step. No other value is replaced |
| **H-2, LR-03, last sentence** | The requested address may appear in the undisplayed body of the redirect and nowhere else |

**Consequence:** until an eligible reviewer has judged H-1 and H-2 and the Owner has approved them, §10A applies as written. With the measured answers, LR-06 (a) and (c) and the §10B spike criterion SP-03 could then not pass, **so the live 404 stays blocked.** If the live task finds a way to send no address at all, H-1 and H-2 are not needed.

### If the Owner chooses S instead

LR-03 and LR-06 stay exactly as in r8. LR-08 names a Next.js custom server that replaces the framework's empty 404 before anything is sent, §10B is adapted to it, and §10A needs the held rule H-1 for unknown routes. Before that, three things need their own plan and review: a build without `standalone`, the security review of the server code, and its relation to UP-G1.

## 6. Acceptance criteria for the implementation (option R)

For the later live task (U07). **All twelve are SPECIFIED, NOT RUN.** r4 made AC-404-4, -5 and -7 more exact; r5 changes none.

| ID | Criterion |
|---|---|
| AC-404-1 | Each of the six record causes, in both languages, from the real read service or its contract test double, gives 307 with the fixed target, then 404 |
| AC-404-2 | A service answer delayed by 1.5 s gives the same; never a started 200 and never a redirect made by script or `meta` tag |
| AC-404-3 | No `loading.js` and no Suspense boundary above the record read; an automatic check enforces it |
| AC-404-4 | LR-06 (a), (b) and (c) pass, under §10A as in force at that time (section 5.2). This includes the comparison of R's final page with the page of an unknown address, which was not measured so far. A deliberately added difference makes each test fail |
| AC-404-5 | **With JavaScript off:** right `lang`, one main heading, the explanation and a working return link, for a missing record and an unknown route, **each in English and in Thai**, in Chrome and Edge |
| AC-404-6 | The return link works from the keyboard and keeps the language. No axe finding; no sideways scrolling at 375 and 1440 px. Read once with a screen reader |
| AC-404-7 | **Two ways to arrive, tested separately, in both languages.** (a) *Address opened directly:* 307, then 404; Back returns to the page before it and does not loop. (b) *Link inside the app:* the same page and language appear; type and status of the background request are recorded and do not depend on the cause; Back returns to the list, with its filters |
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

An independent planning review of section 5 comes before the merge, because it changes accepted text.

| Review | State |
|---|---|
| Bounded external review of r3 by ChatGPT, 2026-12-23 | **READY WITH CHANGES.** Not a fresh, isolated session; the reviewer had given planning advice. No measurement was repeated |
| Check of the changes in r4 by ChatGPT, 2026-12-23, received through the Owner | **READY WITH CHANGES.** LR08-02 and LR08-03 addressed; LR08-01 largely addressed, two wording corrections asked for. Continued session, nothing run |
| Final check of r5 | OPEN. [[2026-12-23_DPT-PLAN-011_LR08_r5_Final_Review]] |
| H-1 and H-2 | OPEN, specialized review, not commissioned |
