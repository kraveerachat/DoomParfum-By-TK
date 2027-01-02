---
id: DPT-PLAN-023-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-02
revision: r3
tags: [doomparfum, planning, private-data, cart, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# My Cart: the first thing a person can write (U12, part 1)

**PROPOSED, revision 3. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-023_U12_My_Cart]]. In force only after an independent planning review, the Owner's answers to P23-1 and P23-2 and the Owner's merge. It gives no permission to build, and no login, right or deployment.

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
| **Change the note** | Only if nobody changed it meanwhile. Otherwise nothing is changed, the page loads the cart again, and the person decides |
| **Remove** | The entry and its note are deleted (section 6) |
| **See** the cart | All entries, newest first, in pages |

Every brand can be added (R23), if the perfume is visible to this person.

## 3. Rules for every private write

They are meant for parts 2 to 5 too.

| No. | Rule |
|---|---|
| **W1** | Whose entry it is comes from the session and the login only. A user, area or role in the request is refused |
| **W2** *(r2)* | **Every request carries the number of what the person saw,** adding too. A late repeat therefore changes nothing that came after it (next part) |
| **W3** *(r2)* | The number of an entry names **which entry** it is and **which state** of it. An entry that was removed and added again is another entry; an old request never touches it |
| **W4** | Look and change are one step, under the lock that every writer takes (`1900147`). The order is in section 5A *(r2)* |
| **W5** *(r2)* | For a perfume: "does not exist", "is hidden" and "belongs to somebody else" are the same answer, 404. **The own entry is another question** and has its own rule (section 4) |
| **W6** | Everything or nothing. After a fault of unknown outcome nobody repeats by itself; the page loads the cart again. Repeating is safe |
| **W7** | Only by `POST`. Opening, loading ahead or going back never changes anything |
| **W8** | The note is text. It is never run as HTML, turned into a link, fetched, searched by others or used for matching |
| **W9** | Notes, perfume IDs and versions do not appear in logs, addresses or error texts |
| **W10** | The list is deliberately the only place. No copy in the browser's storage, no offline queue (APP-07) |

### Numbers instead of a store of used keys *(r2)*

| Number | What it is | When it changes |
|---|---|---|
| **Of an entry** | Its own ID, new and random at every adding; **a counter; a random mark** *(r3)* | At every change of the note |
| **Of the cart** | **A counter and a random mark** for the whole cart *(r3)* | **Only when something is removed.** Adding and changing leave it as it is |

**How the two numbers move** *(r3)***.** r2 used the time of the last change. A clock can show the same time twice, and it can be set back; then an old number fits a newer state. The same was true for the number of the cart.

- The counter goes up by exactly one with every change that really changes something. It never goes down and no value is used twice for one entry or one cart. `unchanged`, `present`, `absent`, `stale` and every refusal leave it as it is.
- Counter and mark are written in the same transaction as the change, under the lock `1900147`, by the function alone. No request can set them.
- **With every step of the counter the mark is drawn anew.** The counter alone is not enough: after the restore of an old copy (DPT-PLAN-024) it starts again from the old value, and a page from before the restore could fit.
- A number fits only if **every** part is equal. "Higher" or "newer" is never asked. The website passes it on as it is.
- No time decides anything here. `updated_at` stays for showing. The columns for counter and mark come with the migration of `IMP-CART-01`.

| What happens | Result |
|---|---|
| Add, and the same request again while the entry is there | `present`. The first note stays. If the perfume is hidden by then: 404, and nothing changes either *(r3)* |
| **Add, remove, and then the first request arrives late** | The cart has another number now: **`stale`.** The perfume does not come back |
| The person wants it again | The page has the new number: `added`, as a new entry |
| Change, and the same request again | `unchanged` |
| Change to A, change to B, and then the first request arrives late | `stale`. B stays |
| Two windows change the same note | One `changed`, one `stale` |
| **Remove, add again, and then an old change or an old removal arrives** | `stale`. The new entry is not touched, even if the old request has the same text |
| Remove twice | `removed`, then `absent` |

One consequence: whoever removes one perfume and has another page open must load that page again before adding from it. That is a moment of inconvenience, and nothing is ever added against the last decision.

**What the older texts ask for, and how this answers it.** [[Function_Interface_and_DTO_Contracts]] asks every writing interface for an expected version, **an idempotency key for person and scope,** and all or nothing. [[Private_Operation_Contracts_and_UX_Acceptance]] says that such a key must belong to the person, the action and the exact content, and that a store for keys needs its own approval.

| Asked for | Here |
|---|---|
| Bound to the person and the area | From the session and the login (W1) |
| Bound to the action and the content | Action, perfume, note and number are in the request; the same four give the same state |
| No second effect | Shown above, and T23-02, T23-15 |
| Expected version | Yes, for adding too |
| A stored key | **No** |

**So this is an amendment of the first text, for part 1 of U12 only:** the number that was seen stands in place of the stored key. It comes into force with the merge of this contract and P23-1, and not before. **Parts 3 to 5 do not inherit it.** A second purchase is not a repeated wish but a second fact; there the key is needed, or another reviewed answer.

## 4. Requests and answers

| Request | Body, every key required, no other key |
|---|---|
| `POST /v1/me/cart/read` | `schema` = `post30.cart.read.request.v1`, `page_size` 1 to 20, `cursor` or null |
| `POST /v1/me/cart/change` | `schema` = `post30.cart.change.request.v1`, `action` = `add`, `note` or `remove`, `perfume_id`, `note` or null, `version` |

`version` is **always required** *(r2)*: for `add` the number of the cart, otherwise the number of the entry. `note` is null for `remove`.

**Where a page gets the number** *(r2)***:** the list of the cart carries both. A perfume page that offers "add" needs the number of the cart too. It may not ask a second time for it: "One service read for each request" (AC-404-10) is in force. So it comes as one more part of the one answer for this page. Its form is fixed in the building plan, together with DPT-PLAN-025, section 4, which needs the same for the picture. Lists and search results offer no "add" in the first version.

| Result | HTTP | When |
|---|---|---|
| `added`, `present`, `changed`, `unchanged`, `removed`, `absent` | 200 | As the word says. `present`, `unchanged` and `absent`: it was so already. **`added`, `changed` and `removed` only after the database has said "stored"** (A6) *(r3)* |
| `stale` | 409 | Nothing was changed. **Without the present note** *(r2)*; the page loads the cart again |
| `locked` | 409 | The entry is marked as ordered. That belongs to part 3 |
| `full` | 409 | 200 entries |
| – | 400, 401, 403, 404, 429, 503 | Form; session; foreign origin; W5; too many; fault or time limit, **also "it is not known whether it was stored"**. Without details, as in DPT-PLAN-020 |

### Every answer about the cart is private *(r2)*

**Correction of r1:** it said that the answer to a change needs no confirmation, because it holds no fact of the catalogue. That was wrong. That somebody has this perfume in the cart is private too, and so is a note.

- **The answer to a change holds only the result, the number of the entry and the number of the cart.** No note, no name. What is not sent cannot leak.
- **It goes the whole way of DPT-PLAN-020 all the same,** like every private answer under SUS-1, section 11: reservation, one step for start and body, page handle, confirmation by the website's server, only then to the browser. The refusals are those of DPT-PLAN-020, section 9.
- **UP-G1 holds for it without any exception.** Until it is solved there is no live cart, neither reading nor writing.

| When the session ends, by signing out, revocation or time | What was stored | What the person gets |
|---|---|---|
| Before the boundary A5 of section 5A | Nothing | 401 |
| **After A5, before the database has answered (A6)** *(r3)* | **Allowed, but not yet stored.** The database finishes it or not; the end of the session changes nothing about that | 401, without the result, also if the outcome is unknown |
| After A6 "stored", before the answer is handed over | The change stays | 401, without the result |
| After the handing over, before the confirmation | The change stays | Confirmation refused, the website throws the answer away: 401 |

A stored change is not taken back when the session ends: the person wanted it, and it was allowed at that moment. After signing in again the cart shows what is true.

### The own entry, and the perfume behind it *(r2)*

Two permissions, never mixed:

| | The own entry | The perfume |
|---|---|---|
| Who decides | The session: it is this person's entry | The catalogue, now: source, selection, permission |
| What it allows | See the note, the state and the times; change the note; remove it | See name, brand and everything else |
| If the perfume is hidden | **Still allowed** | Not allowed: `perfume` is null |
| Adding | – | **Needs the perfume to be visible now, always.** An entry that is there already does not help *(r3)* |

| Case | Answer |
|---|---|
| Add: no such ID, hidden, or of another person | The same 404, **and the same way to it:** the look at the catalogue is made in all three cases, and the slow full check comes only after it (section 5A). So the time tells nothing either, as far as it can be measured (T23-04) |
| **Add a hidden perfume that is in the own cart already** *(r3)* | **The same 404.** The entry and its note stay as they are. r2 said `present` here and demanded the look in A3; both could not be true |
| Change or remove with the ID of a perfume that is not in the own cart, whatever it is | `absent`. The same for a missing, a hidden and a foreign perfume. **Nothing of the catalogue is asked** |
| The number of another person's entry | As if it were wrong: `absent` or `stale`, depending only on the own cart |
| The list: why `perfume` is null | Not said. "Hidden", "ended" and "gone" look the same |

**The order of the results of `add`** *(r3)***.** The first that fits counts:

| No. | Question | Result |
|---|---|---|
| 1 | The perfume is **not** in the own cart, and the number of the cart is not the present one | `stale`. Only the own cart was asked, so it says nothing about the perfume |
| 2 | **The look A3:** the perfume is missing, hidden or of another person, **whether it is in the own cart or not** | 404 |
| 3 | It is in the own cart | `present` |
| 4 | 200 entries are there | `full` |
| 5 | – | `added` |

So `present` and `full` are said only about a perfume that this person may see now. Why not `present` for a hidden one: it would be the only exception from "adding needs the look", and it gives nothing that the own list does not show anyway.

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

Because the list holds private entries and facts of the catalogue, it takes the whole way of DPT-PLAN-020 with last look, handing over and confirmation. Only perfumes that are shown are looked at again.

## 5. Who may write

**Not the login for reading.** U03 rests on it being unable to write, and checks that at every start.

**Not a login with `dpt_writer`.** This is the group that the older texts name. It may write in all 47 tables of its own private area, and **the catalogue lies in the same private area** (DPT-PLAN-018, section 7). In the trial such a login of the same person could end every permission of the catalogue. Row rules do not help, because it is the person's own area.

| Part | Rights |
|---|---|
| **Internal role** `dpt_cart`, nobody can log in | In the person's area: read whether an approved perfume with this ID exists; make the one cart; add, read, remove entries; change the note; move the two counters with their marks *(r3)*. **Only entries with the state `saved`.** Nothing else |
| **One function** `change` | Runs with the internal role. The only way in. It takes no table, field, user or SQL |
| **Write login,** one for each person | May call this function. No table, no other function, no other role |
| **Table: login, person, area** | Only an administrator writes it. Without an entry: refused |

**Reading the cart** goes with the login for reading. It needs a few more columns of two tables and a row rule, in the form of DPT-PLAN-019, section 5. That changes the list which U03 checks at the start, as MC-2 did for U05. The building plan brings this change with its review.

**When a perfume is added, the service looks with the login for reading whether it is visible.** The function checks only that it exists and is approved. That is not enough: in the trial a perfume whose permission had ended could be added again. Section 5A says when the look happens.

**From the browser to the server:** SUS-1 r8, section 3, point 5, already has the class "same-origin application mutations" for "any future state-changing call": `Origin` equal to the own address, a missing one refused, checked at the website's server and again at the service. The cart belongs to this class. Nothing is loosened.

**The login for writing widens U03.** Secrets, start check, stopping and replacing have to hold for a second login of each person. So U03 needs an amendment of its own **before** building. This text does not write it.

## 5A. Until when something can still stop a change *(r2)*

| Step | What happens | If it fails |
|---|---|---|
| **A1** | Session, origin, form, counter | Refused, nothing touched |
| **A2** | The write login starts a transaction and calls `change`. The function takes the lock `1900147` **for itself,** finds its result, and makes the change if there is one, not yet stored | `stale`, `absent`, `locked`: nothing is changed; go on with A5 *(r3)* |
| **A3** | **For every `add` that is not `stale`, whatever A2 has found,** missing perfume and `present` included *(r3)***:** the login for reading looks whether the perfume is visible, and until when. It takes **no** lock: A2 holds it already | Not visible: rolled back, 404. This goes before every result of A2 |
| **A4** | Only if something is changed: the full check of the database runs now, not at the end (`SET CONSTRAINTS ALL IMMEDIATE`) | Rolled back, 503 |
| **A5** | **The boundary, in one step in the memory of the service:** U03 still accepts session, login and credential; the deadline of the request and the end date from A3 have not passed. Then, in the same step, `COMMIT` is sent. Without a change: the same questions, then `ROLLBACK` *(r3)* | Rolled back: 401 if the session ended, otherwise 503; end date passed: 404 |
| **A6** | The database answers "stored" | See "unknown" below |
| **A7** | The answer is reserved, handed over and confirmed (section 4) | What is stored stays |

**What A5 says, and what it does not** *(r3)***.** After A5 a change is **allowed to be stored.** It is stored only when the database has said so (A6). Between the two nobody can stop it any more, and nobody knows yet how it ends.

| What can happen meanwhile | Result |
|---|---|
| **A permission of the catalogue is withdrawn** | It needs the same lock. Before A2: A3 sees it. After A2: it waits until after the commit. The entry then shows null |
| **A permission ends by its date, before A5.** No row changes and no lock helps | A3 gives the time that is left, A5 compares: rolled back, 404 |
| **A permission ends by its date after `COMMIT` was sent and before the database has answered** *(r3)* | It counted at A5, so the change was allowed. It is not looked at again and not taken back. **Stored:** `added`; the entry shows null from the next loading on, without a name. **Not stored:** 503, no entry. **Unknown:** as below; the list shows which of the two it was. In no case does an answer hold a name |
| **Signing out or revocation before A5** | Nothing stored, 401 |
| **Signing out or revocation after A5** | Allowed, and stored if the database finishes it *(r3)*. The answer is not delivered (section 4). Signing out does not wait for it |
| **The login or its credential is replaced (U03, R1 to R8)** | Before A5: as a revocation. After it: the database either finishes the commit or not; that is "unknown" |
| **Unknown:** connection lost or time over between A5 and A6 | 503. The service does **not** repeat and does not guess. The page loads the cart. If the person repeats, the numbers of section 3 make it safe: `present`, `unchanged`, `absent`, `stale`, the change itself, or 404 if the perfume is hidden by then *(r3)* |

**Why A3 has no lock:** the service for reading takes the lock in its shared form before its last look. Here that would wait for A2 of its own request, and never end well (trial). So this look is a request of its own kind, without lock, only inside A2 to A5.

**Price:** such a request holds two connections, one for writing and one for reading. How they count against the limits of U03 (4 for a session) is part of U03's amendment. Another way, with the look inside the function, would need one connection but gives the write login a path to the catalogue. The building plan may choose it with a reason; **the boundary A5 and the order stay.**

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

### Second trial, for r2

On the same base, with a changed function (`r2/015_cart_sketch.sql`). **19 of 19 and 5 of 5 cases as expected. No acceptance evidence.**

| Seen | Section |
|---|---|
| Add, remove, late repeat: `stale`, it does not come back. Old change and old removal do not touch the new entry. Late change after a newer one: `stale` | 3 |
| Change and removal: the same answer for a missing and a foreign perfume | 4 |
| With the change under way the look sees the perfume, and a withdrawal waits until after the commit. A perfume withdrawn before: the function alone would add it; the look says no, nothing is stored | 5A |
| With the shared lock the own look would block itself | 5A |
| The connection is lost before the commit: nothing stored. The answer to the commit is lost: the repeat says `present` | 5A |
| The end date passes between look and commit: the deadline in memory says so, nothing is stored | 5A |
| Missing and hidden perfume: both end before the full check. Times 139 and 139 ms in the middle of 7, but most of it is the start of the test program. **No statement about small differences** | 4 |

**Not tried in r2 either:** the service itself, sessions, signing out in the middle, reservation and confirmation of these answers, two connections under U03, the browser. Files, local only: `015_cart_sketch.sql` `d231bd65c30a1121ac67566c95aa1e8cc2e7412434f3bd9be776bf0ef922ead6`, `run.py` `d6413115f81ea3b15c51ed165a25a55a20c0b2d7b20f3f3e364cb32b8690d6d6`, `run.out` `cfbb4c1c1ddbaa8b7b9653650c36d7b9d5d3f56b782af48ca1e9a40707772e5a`, `order.py` `4b50574f72aeab0de370ec87b7586f15ff57a08f659e2619e10c47de66710a85`, `order.out` `b3ab19fcc34d76bacdfbc8217f6d9285ee5cfe792e03ff7d0867e3dae646eba6`.

### Model for r3, without a database

`r3/number_model.py` plays every sequence of four changes, with and without the restore of an old copy, under five behaviours of the clock (normal, standing still, set back, two changes in one tick, one jump back). Counted are the sequences in which a number from before fits a later, different state. **It is a calculation about the rule. Nothing was run against a database, and it is no acceptance evidence.**

| Number | Without a restore, 81 sequences for each clock | With a restore, 256 for each clock |
|---|---|---|
| Time (r2) | 0 with a normal clock, **32 to 80** with the others | 0 with a normal clock, **78 to 240** with the others |
| Counter alone | 0 | **36 with every clock** |
| **Counter and mark (r3)** | **0** | **0** |

The trials of r2 used the time; their results about order, look and commit do not depend on it. The changed order of `add`, counter and mark were **not** tried in a database. SHA-256: `number_model.py` `098a83e3b83abfa8bad2426e695140a7ce3ca6f0a410636a0df24baea33ae041`, `number_model.out` `5e4c42b9ac8151121f2e7cedb344425207eae34639ab17198417508fd7171724`.

## 9. The building task, and what it waits for

`IMP-CART-01` (proposed ID): migration, function, the two requests, tests. The page is a task of the frontend, with its own plan.

It waits for **all** of these: U06 and U07 as the map says; the amendment of U03 for a second login; the independent security review of sections 4, 5 and 5A before the start and of the finished migration before acceptance; P23-1 and P23-2; an exact task of the Owner. Use with real entries also waits for **UP-G1** and stage O of U03.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P23-1 and P23-2 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T23-01 | Each result of section 4, through the service |
| T23-02 | Same request twice, in a row and at the same time: one entry, one change |
| T23-03 | Two windows, one note: one wins, the other gets `stale` without the text, and the page shows the present one |
| T23-04 | Adding a missing, hidden and foreign perfume, **and a hidden one that is in the own cart already** *(r3)*: same status, headers and body, same steps; the look A3 is made in each case. The order of section 4, each pair of reasons at once. Times are measured and reported, not promised. Change and removal the same, without any question to the catalogue |
| T23-05 | User, area, role or an unknown key in the body: refused before the database |
| T23-06 | `Origin` missing, foreign, `null`; `GET`; loading ahead: nothing changes |
| T23-07 | Signing out, revocation, end by time and replaced login **before A2, between A2 and A5, between A5 and A6** (with each outcome: stored, not stored, unknown *(r3)*)**, between A6 and the handing over, and before the confirmation:** exactly the two tables of sections 4 and 5A |
| T23-08 | The write login can do nothing but the function. The login for reading still cannot write. U03's start check holds for both |
| T23-09 | A perfume that loses its permission: null in the list, removable, no name anywhere. Visible again afterwards |
| T23-10 | Limits of section 4 at the limit and one above, Thai text, CR LF |
| T23-11 | Note and ID in no log, address or error text. HTML in a note is shown as text |
| T23-12 | With the planned stock: time of a change, and readers served meanwhile |
| T23-13 | Ordered entry: neither changed nor removed by part 1 |
| T23-14 | After removal the note is in no table |
| T23-15 *(r2)* | Every row of the table in section 3, with the late request held back and sent after the others; also after a restart of the service. *(r3)* **Two changes at the same value of the clock; the clock set back between two changes and between two removals; a restored old copy:** no old number fits. Counter: up by one with each real change, unmoved by everything else |
| T23-16 *(r2)* | Permission withdrawn before A2, between A2 and A3, between A3 and the commit; ended by date between A3 and A5, **and between the sending of `COMMIT` and its end, with the outcomes stored, not stored and unknown** *(r3)*: as in section 5A, and the withdrawal is never lost |
| T23-17 *(r2)* | Connection lost before, during and after the commit; time limit in A4 and A6: 503, no repeat by the service, and the next loading shows what is true |
| T23-18 *(r2)* | No answer of `change` reaches the browser without a confirmation. Wrong handle, wrong session, second confirmation: refused. No answer holds a note or a name |
| T23-19 *(r2)* | Own entry of a hidden perfume: note readable, changeable, removable; **adding it again gives 404 while the entry is there and after its removal, and changes neither note nor number** *(r3)*. Another person's number and ID: no difference to an invented one |

## 11. Questions

| For the planning reviewer | |
|---|---|
| Q23-1 | Are W1 to W10 complete enough to be the base for parts 2 to 5, with the limit named under them? |
| Q23-2 | Is it right to do without a store of used keys (W2, W3)? [[Function_Interface_and_DTO_Contracts]] proposes keys |
| Q23-3 | Is the entry with `perfume` null consistent with READ-1, DPT-PLAN-019 and DPT-PLAN-020, and does it disclose nothing? |
| Q23-4 | Is section 5 right as planning, and does section 9 keep every condition of the merged map? |

*(r2)* On r1 all four were answered with NOT SATISFIED: [[2027-01-01_DPT-PLAN-023_r1_Planning_Review]]. Q23-1 now includes section 5A, Q23-2 the amendment in section 3.

*(r3)* On r2 F23-01 and F23-04 were CLOSED and Q23-4 SATISFIED; F23-02, F23-03 and Q23-1 to Q23-3 were still open, with three new findings: [[2027-01-02_DPT-PLAN-023_r2_Delta_Review]].

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P23-1** | Is this the planning contract for My Cart, with the number in place of a stored key for part 1 only? | Yes, if the reviewer accepts it |
| **P23-2** | Does "remove" really delete the entry and its note? | Yes |

## 12. Not decided

Parts 2 to 6, and with them how a repeated purchase is recognised; the amendment of U03; the form of the page answer that carries the number of the cart; the page and its words; wishlist; export of the own data; how long backups live.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
| **r2** | After the planning review of r1 (F23-01 to F23-04), 2027-01-01. **F23-01:** the exemption is taken out; every answer about the cart goes the whole private way, UP-G1 included; the answer holds no note (section 4; T23-07, T23-18). **F23-02:** number of the entry with its identity, number of the cart for adding, table of late repeats, open amendment of the older text for part 1 only (section 3; T23-15). **F23-03:** own entry and perfume separated, same way for missing, hidden and foreign (section 4; T23-04, T23-19). **F23-04:** new section 5A with one boundary, end dates, signing out, unknown outcome (T23-07, T23-16, T23-17). New trials (section 8) |
| **r3** | After the delta review of r2 (F23-R2-01 to F23-R2-03), 2027-01-02. **F23-R2-01:** counter and random mark instead of a time, for the entry **and for the cart** (section 3; model in 8; T23-15). **F23-R2-02:** one rule for a hidden perfume that is in the own cart: 404; one order of the results of `add` (4, 5A; T23-04, T23-19). **F23-R2-03:** after A5 a change is allowed, not stored; own row for an end date between sending and finishing the commit (4, 5A; T23-07, T23-16). Nothing else changed |
