---
id: DPT-PLAN-023-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-01
revision: r1
tags: [doomparfum, planning, private-data, cart, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# My Cart: the first thing a person can write (U12, part 1)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-023_U12_My_Cart]]. In force only after an independent planning review, the Owner's answers to P23-1 and P23-2 and the Owner's merge. It gives no permission to build, and no login, right or deployment.

## 1. Goal

Everything planned so far only reads. The merged map ([[Post_PR30_Dependency_and_Gate_Map]]) asks for "Separate exact PRIVATE-WRITE-CONTRACTS" before any part of U12, and for U12 to be split. Neither exists. This text splits U12 and writes the first contract.

| Part of U12 | Content | Contract |
|---|---|---|
| **1. My Cart** | Save a perfume, a note to it, remove it, see the list | **This text** |
| 2. Shops | Links, prices, sizes for an item (R10, R24) | Open. A link needs a source record and a right of its own |
| 3. "Ordered" | Marked by hand (R25) | Open |
| 4. Purchases | History that stays (R26, R28, R29) | Open |
| 5. Bottles | What is there, what is used up | Open |
| 6. Dashboard | Counts from 3 to 5 | Open |

Order: 1, 2, 3, 4, 5, 6. Spending (R31) stays deferred. Wishlist and "tried" are not in part 1.

**My Cart is a private list of perfumes somebody thinks about buying.** No checkout, payment or order, no connection to Shopee. An entry proves no purchase and no ownership.

## 2. What a person can do

| Action | Result |
|---|---|
| **Add** a perfume, with or without a note | It is in the cart once. Is it there already, nothing changes, the earlier note stays, and the answer says so (R30) |
| **Change the note** | Only if nobody changed it meanwhile. Otherwise the answer shows the present note, and the person decides |
| **Remove** | The entry and its note are deleted (section 6) |
| **See** the cart | All entries, newest first, in pages |

Every brand can be added (R23), if the perfume is visible to this person.

## 3. Rules for every private write

They are meant for parts 2 to 5 too.

| No. | Rule |
|---|---|
| **W1** | Whose entry it is comes from the session and the login only. A user, area or role in the request is refused |
| **W2** | A request says **what shall be true afterwards,** not "do it once more". So the same request twice gives the same result, and no list of used keys has to be stored |
| **W3** | To change or remove, the request carries the version the person saw. An older version changes nothing: `stale` |
| **W4** | Look and change are one step, under the lock that every writer takes (`1900147`) |
| **W5** | "Does not exist", "is hidden" and "belongs to somebody else" are the same answer: 404 |
| **W6** | Everything or nothing. After a fault of unknown outcome the page loads the cart again; repeating is safe |
| **W7** | Only by `POST`. Opening, loading ahead or going back never changes anything |
| **W8** | The note is text. It is never run as HTML, turned into a link, fetched, searched by others or used for matching |
| **W9** | Notes, perfume IDs and versions do not appear in logs, addresses or error texts |
| **W10** | The list is deliberately the only place. No copy in the browser's storage, no offline queue (APP-07) |

**One limit of W2:** a request that arrives very late, after the person has removed the perfume, adds it again. That is visible and harmless for a bookmark. Parts 3 to 5 have to check this again, because a second purchase is not harmless.

## 4. Requests and answers

| Request | Body, every key required, no other key |
|---|---|
| `POST /v1/me/cart/read` | `schema` = `post30.cart.read.request.v1`, `page_size` 1 to 20, `cursor` or null |
| `POST /v1/me/cart/change` | `schema` = `post30.cart.change.request.v1`, `action` = `add`, `note` or `remove`, `perfume_id`, `note` or null, `version` or null |

`version` is null for `add` and required otherwise. `note` is null for `remove`.

| Result | HTTP | When |
|---|---|---|
| `added`, `present`, `changed`, `unchanged`, `removed`, `absent` | 200 | As the word says. `present`, `unchanged` and `absent`: it was so already |
| `stale` | 409 | With the present note and version |
| `locked` | 409 | The entry is marked as ordered. That belongs to part 3 |
| `full` | 409 | 200 entries |
| – | 400, 401, 403, 404, 429, 503 | Form; session; foreign origin; W5; too many; fault or time limit. Without details, as in DPT-PLAN-020 |

The answer to a change holds the result, the version and the note. **It holds no fact of the catalogue.** So a change needs none of the confirmation steps that a catalogue answer needs.

| Limit | Value |
|---|---|
| Note | 500 characters after cleaning. Line breaks allowed, other control characters refused |
| Cleaning by the service, before counting | CR LF and CR become LF, because browsers send CR LF; spaces at both ends removed; an empty note is null |
| Body | 8 KiB |
| Changes | 30 in 60 seconds for each session, separate from the limit for reading |
| Entries | 200 |

These numbers are proposals, as the merged [[Private_Operation_Contracts_and_UX_Acceptance]] demands a review for them.

### One entry in the list

`perfume_id`, `perfume`, `note`, `state` (`saved` or `ordered`), `added_at`, `version`. `perfume` is a `Post30CatalogueItem.v1` by the rules of READ-1, DPT-PLAN-019 and DPT-PLAN-020 without any change, **or null.**

**Null means: this perfume cannot be shown at the moment,** for example because a permission ended. The entry stays, the note is readable, the person can remove it. Name, brand and the reason are not shown, and the service does not remember the old name. If the perfume becomes visible again, it is back.

Because the list holds facts of the catalogue, it takes the whole way of DPT-PLAN-020 with last look, handing over and confirmation. Only perfumes that are shown are looked at again.

## 5. Who may write

**Not the login for reading.** U03 rests on it being unable to write, and checks that at every start.

**Not a login with `dpt_writer`.** This is the group that the older texts name. It may write in all 47 tables of its own private area, and **the catalogue lies in the same private area** (DPT-PLAN-018, section 7). In the trial such a login of the same person could end every permission of the catalogue. Row rules do not help, because it is the person's own area.

| Part | Rights |
|---|---|
| **Internal role** `dpt_cart`, nobody can log in | In the person's area: read whether an approved perfume with this ID exists; make the one cart; add, read, remove entries; change the note. **Only entries with the state `saved`.** Nothing else |
| **One function** `change` | Runs with the internal role. The only way in. It takes no table, field, user or SQL |
| **Write login,** one for each person | May call this function. No table, no other function, no other role |
| **Table: login, person, area** | Only an administrator writes it. Without an entry: refused |

**Reading the cart** goes with the login for reading. It needs a few more columns of two tables and a row rule, in the form of DPT-PLAN-019, section 5. That changes the list which U03 checks at the start, as MC-2 did for U05. The building plan brings this change with its review.

**Before a perfume is added, the service looks with the login for reading whether it is visible.** The function checks only that it exists and is approved. That is not enough: in the trial a perfume whose permission had ended could be added again. Between look and change a permission can still end. Then the entry shows null, and nothing has been disclosed.

**From the browser to the server:** SUS-1 r8, section 3, point 5, already has the class "same-origin application mutations" for "any future state-changing call": `Origin` equal to the own address, a missing one refused, checked at the website's server and again at the service. The cart belongs to this class. Nothing is loosened.

**The login for writing widens U03.** Secrets, start check, stopping and replacing have to hold for a second login of each person. So U03 needs an amendment of its own **before** building. This text does not write it.

## 6. Removing means deleting

**Proposal P23-2: the entry and its note are really deleted,** not hidden. It is private text, it proves nothing, and nothing else depends on it in part 1. There is no "undo"; the perfume can be added again.

- From part 3 on, an entry marked as ordered is `locked`. History lives in the purchases (R26), never in the cart.
- Copies in a backup last as long as the backup. How long is decided in U13.
- The database writes no record of the change. If one is wanted, it may hold the time and the kind of action, never the note.

## 7. One thing that has to be solved first

**The database checks its whole stock at every write, also for one note in the cart, and keeps every other writer out meanwhile.** The last look of a reader waits too, 1 second at most, then the page fails (DPT-PLAN-020, 8.2).

| Invented stock | One change in the cart |
|---|---|
| 1,480 perfumes, name and brand | 0.42 to 0.46 s |
| The same with 13,320 note links | **9.6 to 10.5 s** |
| The same, one more index on `dpt.notes` | 0.92 to 0.97 s |

For a catalogue with names and brands this is slow but works. **With note lists the cart would stop the website.** The index belongs to U04-MN (DPT-PLAN-022, section 7). Whether 1 second is enough beside readers is measured in the building task (T23-12). The checks are not weakened or skipped for the cart.

## 8. What was tried

Author's trial, 2027-01-01, invented data, migrations 001 to 008, the draft migration 009 of #43 (unchanged), the sketches of DPT-PLAN-018 and 019, PostgreSQL 16, throw-away container without network. **23 of 23 cases as expected. It is no acceptance evidence and no security review.**

Seen: add twice, two windows at the same time (one row; one `changed`, one `stale`), the same request again, old versions, 200 entries, text limits, another person's perfume and a missing one with the same answer, a login without an entry, seven direct attempts of the write login (all refused), an ordered entry, a permission that ends (the perfume is hidden, the entry stays, other writes work), and `dpt_writer` as described in section 5.

**Not tried:** the service, the browser, `Origin`, sessions, the list itself, backup.

| File, local only | SHA-256 |
|---|---|
| `015_cart_sketch.sql` | `833a092a2ab7aa09399340597bc925c87d58e0814217f3067067d12954e2f568` |
| `run.py`, `run.out` | `a9aed077e21fd4005642a724f960404ae0d67688c2053d0eb9ec2391c734d160`, `c4038ba5c0378eebb1fdc3970258c338f1411d1821abe676542019e30ea7b21b` |
| `size.py`, `size2.out` | `be78866763e69944b531964ad585c6a20bf62a2e70fdd649453a8318fd0d5334`, `cc63bb2a0a8566d48cf0f68b20b2ecd38695397de8f704fe3c485188bab0eb0c` |

## 9. The building task, and what it waits for

`IMP-CART-01` (proposed ID): migration, function, the two requests, tests. The page is a task of the frontend, with its own plan.

It waits for **all** of these: U06 and U07 as the map says; the amendment of U03 for a second login; the independent security review of section 5 before the start and of the finished migration before acceptance; P23-1 and P23-2; an exact task of the Owner. Use with real entries also waits for stage O of U03.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P23-1 and P23-2 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T23-01 | Each result of section 4, through the service |
| T23-02 | Same request twice, in a row and at the same time: one entry, one change |
| T23-03 | Two windows, one note: one wins, the other gets the present text |
| T23-04 | Missing, hidden and foreign perfume: same status, body and order of time |
| T23-05 | User, area, role or an unknown key in the body: refused before the database |
| T23-06 | `Origin` missing, foreign, `null`; `GET`; loading ahead: nothing changes |
| T23-07 | Session ended before, during and after the change; fault before and after the commit: nothing half, repeating is safe |
| T23-08 | The write login can do nothing but the function. The login for reading still cannot write. U03's start check holds for both |
| T23-09 | A perfume that loses its permission: null in the list, removable, no name anywhere. Visible again afterwards |
| T23-10 | Limits of section 4 at the limit and one above, Thai text, CR LF |
| T23-11 | Note and ID in no log, address or error text. HTML in a note is shown as text |
| T23-12 | With the planned stock: time of a change, and readers served meanwhile |
| T23-13 | Ordered entry: neither changed nor removed by part 1 |
| T23-14 | After removal the note is in no table |

## 11. Questions

| For the planning reviewer | |
|---|---|
| Q23-1 | Are W1 to W10 complete enough to be the base for parts 2 to 5, with the limit named under them? |
| Q23-2 | Is it right to do without a store of used keys (W2, W3)? [[Function_Interface_and_DTO_Contracts]] proposes keys |
| Q23-3 | Is the entry with `perfume` null consistent with READ-1, DPT-PLAN-019 and DPT-PLAN-020, and does it disclose nothing? |
| Q23-4 | Is section 5 right as planning, and does section 9 keep every condition of the merged map? |

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P23-1** | Is this the planning contract for My Cart? | Yes, if the reviewer accepts it |
| **P23-2** | Does "remove" really delete the entry and its note? | Yes |

## 12. Not decided

Parts 2 to 6; the amendment of U03; the page and its words; wishlist; export of the own data; how long backups live.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
