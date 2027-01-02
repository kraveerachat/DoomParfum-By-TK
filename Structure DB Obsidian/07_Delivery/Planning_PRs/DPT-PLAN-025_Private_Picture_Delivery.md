---
id: DPT-PLAN-025-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-02
revision: r3
tags: [doomparfum, planning, media, rights, service, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Showing a picture of a perfume, privately (U09)

**PROPOSED, revision 3. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-025_U09_Picture_Delivery]]. In force only after an independent planning review, the Owner's answers to P25-1 to P25-3 and the Owner's merge.

**It fetches, stores and permits no picture.** MEDIA-01 and MEDIA-02 stay as the Owner answered them: no acquisition, no media operation. There is no picture in the project today.

## 1. Goal

The merged map ([[Post_PR30_Dependency_and_Gate_Map]], row P30-U09) asks for a contract for private delivery: current permission, the exact checked original, credit, nothing kept by the browser. This text says how **one picture that is already stored, checked and permitted** reaches the page.

| In this contract | Not in it |
|---|---|
| One picture of the bottle on the page of one perfume | Lists, search results, notes and materials, My Cart |
| The original file, PNG, unchanged | Smaller copies, other formats, cutting, filters: each is a change of the work and needs a permission of its own |
| Delivery to the signed-in Owner | Public pages, links from outside, a picture service, downloads |
| | Getting, checking and storing a picture: **U08** |

## 2. The main finding: the accepted sending step is too small for pictures

Every private answer leaves the service in one step, so that nothing can end between the last look and the sending. U03 r7, section 5B, limits this step to **131,072 bytes.** The existing picture check allows **5,242,880 bytes.** Both candidates of MEDIA-01 are larger than the step; their sizes as the source reports them: 535,064 and 3,689,052 bytes. They were not downloaded.

| Way | For | Against |
|---|---|---|
| W1. Only pictures up to 131,072 bytes | U03 stays as it is | Neither candidate fits. Making a file smaller is not allowed |
| **W2. The limit is raised for pictures only, to 5,242,880 bytes** | One step as before, the same protection. In the trial it worked with the largest size, plain and encrypted | U03 needs a small amendment with its own review |
| W3. Many parts of 131,072 bytes | U03 stays as it is | Up to 40 steps, each with a look and a confirmation; half a picture when something ends in the middle; the accepted rule "no streaming" would be broken |

**Recommendation P25-3: W2.** The amendment is a task of its own, **after** the review of #43 is finished. #43 is not touched. All other answers keep their limits.

### Which accepted texts this touches *(r2)*

**This plan changes none of them.** It names what the amendment has to change, in one planning text with its own number, its own review and the Owner's merge.

| Text | What it says today | What the amendment has to say |
|---|---|---|
| **U03 r7,** section 5B, `emit_body`; table in section 6 | Body at most 131,072 bytes; "no streaming, no compression" | One more kind of answer, `picture`, with 5,242,880 bytes. The kind is fixed by the route, never by the request. **No streaming and no compression stays** |
| **U03 r7,** section 5C | Handle: 2,000 ms, 16 in all, 4 for a session | Unchanged. A picture's handle counts among them. The times below have to fit into 2,000 ms, or the amendment says more |
| **SUS-1 r8,** section 11, PB-5 | The complete, size-checked body in one step. It names no size of its own | Nothing, if the one step stays. The reviewer of the amendment says whether this size changes its meaning |
| **POST30-READ-BUDGET-1** | 65,536 and 131,072 bytes; 30 reads in 60 seconds; 2 at a time for a session; 5,000 ms | Unchanged for READ-1. A budget of its own for the picture, section 4 |
| **DPT-PLAN-020,** sections 8 and 9 | The way of an answer and its refusals | Used, not changed |
| **AC-404-10** ([[Post_PR30_SUS1_Amendment_LR08_Localized_404]]) | One service read for each request | **Kept,** section 4 |
| **The merged map,** row P30-U09 | Tests for a "boundedstream" | The wording must change to "one bounded step, no stream". **That is a change of the map and needs its own yes.** Until then the map counts, and W2 is not allowed |

**Limits under load, to be measured, not only to be written** *(r2)*

| Point | Proposal |
|---|---|
| Pictures at the same time | 2 in the whole service, 1 for a session. A third request: 429, no queue |
| **A place is free again only** when the connection has delivered everything or was closed, not when the body was handed over | So at most 2 bodies lie in memory, also with slow readers |
| Memory of the service | At most 64 MB more than without pictures, with 2 readers that read nothing |
| The website's server | The same: 2 pictures at most, each held once. A browser that takes longer than 10 s is cut off |
| Time of the one step | At most 50 ms at the full size, encrypted. Everything else in the service waits for it. In the trial about 10 ms |
| Names, signing out and revocation meanwhile | Signing out takes effect within the limits of U03, also with 2 slow pictures |

If one of these cannot be reached, W2 is not built, and the smaller limit W1 or a new proposal comes back to planning.

## 3. Which picture may be shown

The database decides with row rules and one view, in the way of DPT-PLAN-019. No new function, no right to write.

| Rule | |
|---|---|
| **M1** | The perfume itself is visible (`dpt_read.shown`). If its name may no longer be shown, its picture goes too |
| **M2** | The file is an original PNG in the state `validated`, at most 5,242,880 bytes, with a credit |
| **M3** | The permission of this file allows storing and showing, belongs to exactly this file (SHA-256, source, record), has not ended and is not withdrawn |
| **M4** | The same for the permission of the source and of the record it comes from |
| **M5** | The role is `bottle`. With several: the first in order that fulfils M1 to M4. **The link between exactly this perfume and exactly this file exists now** *(r2)* |
| **M6** | The login never sees where the file lies, nor the original address |

### What the version binds together *(r2)*

One number, made by the database from **all** of this. If one of it changes, the version changes, and nothing that was prepared with the old one may leave.

| Part | Content |
|---|---|
| **The link** | Its own ID, perfume, file, role, place in the order. A link that was removed and made again is another link |
| **The file** | ID, SHA-256, size in bytes, width, height |
| **The permissions** | IDs of source, record, permission of the source, permission of the file; time of the check, **end date** |
| **The credit** | Credit, creator, licence and its address, source and its address |
| **The name** | The version of the perfume's own name and brand (DPT-PLAN-019), because the text for people who do not see the picture uses them |

The bytes are tied to it by S3: what is sent has the SHA-256 that is part of the version.

**An end date changes no row, so it changes no version.** Therefore the view also gives the **earliest end date of all permissions** in the table. It becomes U03's deadline `rights`, as in DPT-PLAN-020, 8.3, and is compared at the reservation, at the start, at the body and again at the confirmation.

### One condition of several: the existing function *(r2)*

**Correction of r1:** it wanted the view to say "the same" as `dpt_guard.asset_use_valid(…, 'display')`. That is too simple.

| Both ask | Only this contract asks |
|---|---|
| Permission of file, source and record exists, is not withdrawn, has not ended, allows storing and showing | M1: the perfume's own name may be shown |
| The permission belongs to this file with this SHA-256, source and record | The link to this perfume, and the role `bottle` |
| The file is not put away | It is `validated`; the function is content with "acquired" |
| | An original, PNG, at most 5,242,880 bytes; the function also allows changed copies |
| | A credit within its length |

**So the rule goes in one direction:** what the view shows, the function must allow. What the function allows, the view may still refuse. The trial shows three such cases.

## 4. One more part of the page, and one request for the bytes

*(r2)* r1 had two new requests: one for the description, one for the bytes. The website's author pointed out that a page would then ask twice and confirm twice. That breaks "One service read for each request" (AC-404-10); and the first handle, 2,000 ms, can end while the second question runs.

| | Answer |
|---|---|
| **The page of a perfume:** one request, one answer with parts | Part `profile`: **the READ-1 answer, unchanged, byte for byte.** Part `picture`: version, width, height, credit, creator, licence with address, source with address; **or null** |
| **Picture, bytes:** perfume and version | The file, with `Content-Type: image/png` and its length. Or a refusal |

**READ-1 itself stays as it is.** It says "no image", its own request goes on to exist, and its recorded test cases stay valid. The page request is new and has its own name and version. My Cart needs the same form for one number of its own (DPT-PLAN-023, not accepted); whoever is built first fixes the form, in the building plan.

**The description has a decision of its own** *(r2)*

| Rule | |
|---|---|
| Credit, creator, licence and source of a picture are shown **only if M1 to M6 hold for the picture now.** The permission for the perfume's name is not enough | No permitted picture, no word about it. **If only its bytes do not arrive later, the words that were permitted stay** (section 6) *(r3)* |
| `null` says only "no picture". Not: never had one, hidden, ended, wrong file | The same answer for all causes |
| Both parts come from one look under one lock, go out in one step, have one handle and one confirmation | The look and the confirmation compare **both** versions and both end dates |
| The permission of the picture ends before the handing over, or before the confirmation | **The whole answer is refused,** 503, as DPT-PLAN-020 says for every change. Nothing is taken out on the way. The next loading gives the page without the picture |

**Limits:** the page request is one of the 30 reads in 60 seconds and stays under 131,072 bytes, both parts together. Bytes have a counter of their own: 30 in 60 seconds, and the limits of section 2. Deadline for each request: 5,000 ms. The bytes are a request of their own from the browser, so AC-404-10 is kept there too. They go the whole way of DPT-PLAN-020: session, reservation, last look with lock, one step, confirmation.

## 5. The way of the bytes

| Step | |
|---|---|
| **S1** | Session, form, counter |
| **S2** | Ask the view: version, end date, size, SHA-256. Nothing, or another version than asked for: 404. Length above the limit: refused **here,** before anything is reserved |
| **S3** | Read the file, **outside the lock** and beside the main loop: at most the registered length plus one byte. Compare length and SHA-256. Different or missing: 503 and a message to the operator, without a name |
| **S4** | The lock in its shared form, then look again: the same version, **and the SHA-256 of S3 is the one in it?** Then reserve with the end date as deadline, start and body in one step |
| **S5** | The website takes the whole file, compares the length, and asks for the confirmation. This asks the database once more: **the same version, and the end date not reached by the clock of the database** *(r2)*. Different or ended: refused, the website throws the bytes away |
| **S6** | Only then the website sends the picture to the browser, in one piece |

**Files:** one folder outside the repository. Each file is named by its SHA-256. Only the service can read it, and it cannot write. The name comes from the database, never from a request. Website, sign-in server and TLS part do not have the folder.

**What is not solved here:** between the confirmation and the last step S6 a permission can still end. That is the known gap **UP-G1, and it is BLOCKED** for pages and for pictures alike. No live picture before it is solved.

## 6. Website and browser

| Point | Rule |
|---|---|
| Address | `/media/perfume/<ID>?v=<version>`, on the site's own address. **It is no permission** *(r2)*: whoever knows it has nothing. It is a new route, so the page plan (U07-B, later revision) must name it |
| **Every call is decided on its own** *(r2)* | By the session and by M1 to M6, at that moment. That the page was allowed a second ago counts for nothing |
| `Sec-Fetch-Site`, `Sec-Fetch-Dest` | **Only an additional filter** *(r2)*. They say how the browser describes the call. They do not prove that a permitted page made it, and a program can write anything into them. Allowed is only `same-origin` with `image`. **Missing or different: 404.** The supported browsers send them on `https`; whoever does not gets the page without the picture |
| Nothing is kept | `Cache-Control: private, no-store, max-age=0`. No `ETag`, no `Last-Modified`. `Range` and `If-None-Match` are ignored |
| No other use | `X-Content-Type-Options: nosniff`, `Cross-Origin-Resource-Policy: same-origin`, a policy of its own that allows nothing |
| Order of the refusals *(r2)* | 1. method, also `HEAD` and `OPTIONS`: **405**. 2. `Sec-Fetch`: **404**. 3. no or ended session: **401**, no redirect. 4. form of ID and version: **404**. 5. counter or place: **429**. 6. missing, hidden, ended, other version, no link: **404**. 7. fault, file wrong, changed meanwhile, time over: **503**. The first that fits counts |
| All refusals | **No body, the same headers for one status.** Nobody can tell the causes of a 404 from each other |
| Credit | Stands under the picture as text: credit, creator, source with link, licence with link, "unchanged". Without a credit there is no picture |
| Text for people who do not see it | A fixed sentence in English or Thai with name and brand, "Bottle of ...". No description is invented |
| No picture, or it does not arrive | The frame of the accepted design with the approved text "Image not available" / "ไม่มีภาพให้แสดง" *(r2)*. `picture` is null: always the frame. The bytes do not arrive: the frame if scripts run; **without scripts the browser shows the text for people who do not see it,** and that is accepted. The page works the same without it. What happens to the description: next part *(r3)* |
| Size on the page | Width and height are known before, so nothing jumps |

### Description permitted, bytes missing *(r3)*

The page and the bytes are two requests. So the page can hold credit, creator, licence, source and size, and the bytes may then be refused or not arrive.

**Decision: the description stays, in every way of showing the page.** Nothing takes it out afterwards, no script either.

| | Picture part of the page is `null` | Description there, bytes do not arrive |
|---|---|---|
| With scripts | Frame "Image not available". **No credit, creator, licence, source or size** | The same frame; the description stays under it |
| Without scripts | The same | The browser shows the text for people who do not see the picture; the description stays |
| Pictures switched off, screen reader, printed page, browser without `Sec-Fetch` | The same | The same as without scripts |
| Next loading of the page | Decided anew | Decided anew. If the permission has ended: `null`, and no word |

| Why it may stay | |
|---|---|
| **It was permitted** | M1 to M6 held for it, in the same look and with the same confirmation as the page. That is a decision of its own, not a part of the one about the bytes |
| **It gives nothing away later** | If the permission ends between the two requests, the page that is open keeps what it was allowed to show. The same holds for every name and for a picture that is already seen (C5) |
| **One rule for all** | Without scripts nobody could take it out. A rule only for pages with scripts would be two behaviours |

- **The other direction has no exception:** a picture is never shown without its credit. The credit stands in the page before the picture is asked for. If it cannot be shown, the page has no picture element and asks for no bytes.
- The words must be true without the picture too, for example "Credit for this picture: ...". Exact words and place belong to Workstream A, with the Owner's approval.
- The reason why the bytes are missing is not said.
- The bytes that belong to another version are refused (404). Then the page keeps the credit of the version that it names, never one of another picture.

**What is expected of the browser's store** *(r2)*

| Situation | Expected |
|---|---|
| Opening the page again, back, forward, a new tab | A new request, decided anew. After signing out: no picture |
| The same picture twice in one open document | The browser may use it again without asking. It was shown already; nobody can take it back (C5) |
| A permission ends while the page is open | The picture stays on the screen until the page is loaded again. The same holds for every name today |
| Saving by the person | Cannot be stopped and is not claimed to be |
| The framework's own picture service, which makes smaller copies | Stays off: `unoptimized`, and `/_next/image` answers 404 |

**Browsers to be tried:** Chrome and Edge, as in the merged tests of the website, current version at that time, each signed in, signed out, with scripts and without, over `https` on this computer. A browser that does not send `Sec-Fetch` must show the page with the text, not a broken page.

Look and place belong to the frontend (Workstream A). This text adds no colour and no movement.

## 7. What it must not do

- No smaller copy, no other format, no removal of data inside the file, also not "only for speed".
- No fetching from another address at the time of showing.
- No picture in the repository, in an image of a container, in a log or a test. Tests use pictures made by the test.
- No credit, creator, licence, source or size of a picture that was **not permitted** when the page was decided *(r3; r2 said "without the picture itself", which contradicted section 6)*.
- After a restore (DPT-PLAN-024, not accepted): first the list of ended permissions, then pictures.

## 8. What was tried

Author's trials, 2027-01-01, invented rows and random bytes, throw-away containers without network. **24 of 24 cases for the permissions, 11 of 11 for sending plain, 11 of 11 encrypted. No acceptance evidence, no security review.**

| Seen | Meaning |
|---|---|
| With today's limit 131,072 bytes leave, 131,073 do not. With the higher limit 5,242,880 bytes leave in one step: 0.1 ms plain, about 10 ms encrypted | Section 2 |
| Too long a body was noticed only after the start had been sent: the reader got "200" and then nothing | S2 compares the length first |
| The session ended while the reader had not read yet. All 5,242,880 bytes still arrived. The confirmation was refused | The website must confirm before it sends. Known case C5 |
| Each of 9 ends and changes hides the picture at once, and the existing function says the same | M2 to M4 |
| The name of the perfume ends: the picture goes, although its own permission still holds. The existing function alone would have shown it | M1 |
| A withdrawal waited while an answer held the lock | S4 |
| The start-up check of the draft sign-in gives the same with and without the new rules | No new right that U03 would refuse |
| Reading and comparing 5 MB: 3 to 8 ms. Whole test process: 116 MB at most | Two at a time are possible |

The first runs of the permission part failed because of wrong values in my test data. They were corrected; two of these results are kept.

**Real in the trials:** U03's published code at `21f73e90774f086e163f7de7d345725445820194`, with one number changed for the second part, the pinned server, the migrations 001 to 008. **Not tried:** the two halves together, a real PNG, the website, a browser, a folder mounted for reading only, UP-G1.

**Second trial of the permissions, for r2:** the view with the larger version and the link. **29 of 29 cases as expected.**

| Seen | Meaning |
|---|---|
| The link removed: no picture, although the file's permission holds. The link made again: another version | Binding, section 3 |
| The end date moved in the same row (only possible with the protection switched off): another version | Binding |
| **The end date passes and no row changes:** the view gives the time before, and nothing afterwards | S4, S5 |
| Only stored and not checked, another format, too long a credit, name hidden: the view says no and the function says yes | One direction only |
| The start-up check of the draft sign-in: no difference | No new right |

**Not tried in r2 either:** the page request with two parts, the limits under load of section 2, a browser.

| File, local only | SHA-256 |
|---|---|
| `016_picture_sketch.sql` | `9987779b925ad6e54864b9bed875506422db116b0af9e917b8e20d56eb1a798a` |
| `rights.py`, `db.out` | `bb43057c9346064be6e2632b104f3939bcb0449c9e166ded57f56c2848e69f41`, `9be274b91e47cda8fdc3992c4116e27d1c171b86fd2c50876b1d7f7241d47d36` |
| `send.py` | `3b63ccbfbe1a905b008cc51aa365ca63ee39557b3e1dc95867dda0d9a487a8f1` |
| *(r2)* `016_picture_sketch.sql` | `7b9735e1b985299e0a77818de1e01cceb85b277c7be7de9a46b6477ee1d1b7e7` |
| *(r2)* `rights.py`, `rights.out` | `ab3fe7bb44a2f012041e1c19b6c83426e8d70d999692d3872d01c81cee8f5893`, `691cb244dc884237c078f48280d45dd326804daa445029a592db1e613aa9e0f9` |
| `plain.out`, `tls.out` | `2bd735be8c9f2874ac9f2609c07b65e0ee43a19ab5398d6222585a503510bfe5`, `3ab2c0869f65202f8928812457dba6cef4c3277c4657762d0617de5d5d506371` |

**Already there and used again:** `database/image_validation.py` (the check of a file), `asset_use_valid`, the tables `image_assets`, `asset_permissions`, `perfume_images`. Nothing of it is written a second time.

## 9. The building tasks, and what they wait for

| Task (proposed IDs) | Content |
|---|---|
| **IMP-MEDIA-01** | View and row rules (section 3) |
| **IMP-MEDIA-02** | The page request, the request for the bytes and the folder (sections 4 and 5) |
| **IMP-MEDIA-03** | Route, credit, missing picture (section 6). **Workstream A** |

All three wait for: **U06, U07 and U08** as the map says; MEDIA-02 for each real file, as below; the amendment of section 2, the map's wording included, reviewed and merged; an independent security review of sections 3 to 6; an exact task. For live use also UP-G1, stage O of U03 and the Owner's own permission.

### What MEDIA-01 and MEDIA-02 allow, and what is missing *(r2)*

| | MEDIA-01, answered | MEDIA-02, answered | This contract |
|---|---|---|---|
| Is | ACCEPT-DESIGN, **words about two pictures only** (B1-MEDIA-021, -022) | ACCEPT-DESIGN, the conditions for a later intake | A way of delivery |
| Allows | Keeping the description as evidence, privately | **Nothing.** It names what a later request must contain | Nothing |
| Does **not** allow | Fetching, storing, linking to a perfume, showing, copying, contact | The same | The same |

**For each single file, and for each step, a permission of its own.** One never stands for the next:

| Step | Needs, for exactly this file with this SHA-256 | Part |
|---|---|---|
| **Fetch** | The Owner's exact yes under MEDIA-02; the source's permission to get it; limits of size and number | U08 |
| **Store** | Permission for storing; the check; the place | U08 |
| **Keep in a backup** | Permission covers copies for safety; delete-by date (DPT-PLAN-024, not accepted). **If it does not, the file is not stored at all** | U08, U13 |
| **Link to a perfume** | A person's decision that the picture shows this perfume in this edition | U08 |
| **Show privately** | Permission for showing to this audience, with credit | U09 |
| Make smaller, change, give on, show publicly | Not in this contract | – |

A licence that allows one of them in general is evidence for the decision, not the decision. **Today there is no file, no link and no permission for any of these steps.**

**One condition for U08:** the existing check refuses a PNG with extra data inside, for example a colour profile or a date. Whether the two candidates have such data is UNKNOWN. A refused file stays refused. It is not cleaned.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P25-1 to P25-3 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T25-01 | *(r2)* Every rule M1 to M6 alone: fulfilled, broken. **(a) Shared conditions:** each broken alone: view no, `asset_use_valid` no. **(b) Additional ones:** each broken alone: view no, whatever the function says. **(c)** Never view yes and function no |
| T25-02 | Permission of name, file, source and record, and the link: withdrawn, **and ended by date without any change of a row,** before S2, between S2 and S4, between S4 and the handing over, before the confirmation. For the page request and for the bytes, **and between the two: the bytes are refused, the open page keeps its description, the next loading has none** *(r3)* |
| T25-03 | Another file, credit or licence under the same perfume: the old address gives 404; credit and picture on a page always belong together |
| T25-04 | File missing, longer, shorter, one bit changed, a link instead of a file: 503, no byte of it leaves |
| T25-05 | 5,242,880 bytes leave, 5,242,881 do not; every other answer keeps its limit of before, **also if its request calls itself a picture** |
| T25-06 | Session ended, request cancelled, slow reader, reader gone, at every step |
| T25-07 | Missing, hidden, ended, foreign, wrong version, malformed: the same status, headers and bytes. Times are compared and reported, not promised |
| T25-08 | No cookie, opened directly, from another site, `Range`, `If-None-Match`, other methods, `HEAD`, `OPTIONS`. *(r2)* `Sec-Fetch` missing, wrong, and **right but sent by a program without a session.** Each pair of refusals at once: the order of section 6 |
| T25-09 | Each row of "What is expected of the browser's store", in each browser; after signing out nothing is in the store; back and forward show no picture; `/_next/image` answers 404 |
| T25-10 | 30 and 31 calls in 60 seconds, 1 and 2 for a session, 2 and 3 in all. *(r2)* Two readers that read nothing: memory, time of the step, names, signing out and revocation within the limits of section 2 |
| T25-11 | No place, file name, SHA-256 or reason in an answer, log or page |
| T25-12 | The page without a picture, with a picture that fails, at 320 pixels, with a screen reader, in both languages; credit readable. *(r3)* **Each cell of the table "Description permitted, bytes missing",** with the bytes answered 401, 404, 429 and 503, cut off in the middle, and never answered: description there and true, no picture of another version, no reason named |
| T25-13 | Old copy restored: an ended picture stays hidden |
| T25-14 | The service cannot write into the folder; the other parts cannot see it |
| T25-15 *(r2)* | Page request: part `profile` byte for byte the READ-1 answer, all its recorded cases; one service read, one handle, one confirmation; `picture` null for every cause alike |
| T25-16 *(r2)* | No credit, creator, licence, source or size of a picture that was not permitted when the page was decided, in any answer, page, title or log, with and without scripts *(r3)*. **No picture without its credit, in any way of showing the page** |
| T25-17 *(r2)* | A file without each single permission of section 9 (fetch, store, backup, link, show): stopped at exactly this step, and the steps after it do not exist |

## 11. Questions

| For the planning reviewer | |
|---|---|
| Q25-1 | Is the finding of section 2 right, and is W2 the way that keeps the protection of U03 and SUS-1? |
| Q25-2 | Do sections 3 and 5 show a picture only while every permission holds, except for the named gap UP-G1? |
| Q25-3 | Is it right to keep READ-1 unchanged and to add one page request with two parts and one request for the bytes? *(changed in r2)* |
| Q25-4 | Does the text keep every condition of the merged map and of MEDIA-01 and MEDIA-02? |

*(r2)* On r1 Q25-1 (as a proposal) and Q25-3 were answered with SATISFIED, Q25-2 and Q25-4 with NOT SATISFIED: [[2027-01-01_DPT-PLAN-025_r1_Planning_Review]]. **Q25-3 is asked again,** because section 4 changed.

*(r3)* On r2 F25-01 to F25-05 were CLOSED, Q25-2 to Q25-4 SATISFIED and Q25-1 not weakened, with one new finding, F25-R2-01: [[2027-01-02_DPT-PLAN-025_r2_Delta_Review]].

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P25-1** | Is this the planning contract for showing pictures? | Yes, if the reviewer accepts it |
| **P25-2** | First version: one bottle picture on the page of one perfume, none in lists? | Yes. Lists would need up to 20 pictures at once |
| **P25-3** | May one amendment be planned, after the review of #43: the limit of 5,242,880 bytes for pictures only, and the map's wording "one bounded step" instead of "bounded stream"? | Yes. This allows the planning text, not the change itself |

## 12. Not decided

Pictures of notes: a picture shows a thing, a note is a word (DPT-PLAN-022, not accepted). Smaller copies. JPEG, WebP, AVIF. Pictures in lists. The exact folder. Who looks at the operator's message. The name and form of the page request.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
| **r2** | After the planning review of r1 (F25-01 to F25-05), 2027-01-01. **F25-01:** all texts that the amendment touches, the map's wording included; limits for memory and time under load (section 2; T25-05, T25-10). **F25-02:** what the version binds, link included; end date as a deadline and in the confirmation; own decision for the description (3 to 5; T25-02, T25-16). **F25-03:** the function is one condition of several, one direction only (3; T25-01). **F25-04:** every call decided on its own, `Sec-Fetch` only a filter, missing headers, order of refusals, browser's store, browsers (6; T25-08, T25-09). **F25-05:** MEDIA-01 and MEDIA-02 apart, one permission for each file and step (9; T25-17). **From the website's author:** one page request instead of a second read (4; T25-15), approved text, page without scripts, no body, `HEAD`, the framework's picture service (6). New trial (8) |
| **r3** | After the delta review of r2 (F25-R2-01), 2027-01-02: a permitted description stays when only the bytes do not arrive, the same with and without scripts; what was not permitted is never there; no picture without its credit (sections 4, 6, 7; T25-02, T25-12, T25-16). Nothing else changed |
