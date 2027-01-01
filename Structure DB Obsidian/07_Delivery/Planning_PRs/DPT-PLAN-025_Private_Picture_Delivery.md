---
id: DPT-PLAN-025-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-01
revision: r1
tags: [doomparfum, planning, media, rights, service, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Showing a picture of a perfume, privately (U09)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-025_U09_Picture_Delivery]]. In force only after an independent planning review, the Owner's answers to P25-1 to P25-3 and the Owner's merge.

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

## 3. Which picture may be shown

The database decides with row rules and one view, in the way of DPT-PLAN-019. No new function, no right to write.

| Rule | |
|---|---|
| **M1** | The perfume itself is visible (`dpt_read.shown`). If its name may no longer be shown, its picture goes too |
| **M2** | The file is an original PNG in the state `validated`, at most 5,242,880 bytes, with a credit |
| **M3** | The permission of this file allows storing and showing, belongs to exactly this file (SHA-256, source, record), has not ended and is not withdrawn |
| **M4** | The same for the permission of the source and of the record it comes from |
| **M5** | The role is `bottle`. With several: the first in order that fulfils M1 to M4 |
| **M6** | The login never sees where the file lies, nor the original address |

**The version** is one number for everything that the page says about the picture: file, permissions, credit, licence. If any of it changes, the version changes.

**Second opinion:** for every end of a permission the view must say the same as the function `dpt_guard.asset_use_valid`, which has been in the project since migration 006.

## 4. Two requests to the service

READ-1 stays unchanged. It says "no image", and its recorded test cases stay valid.

| Request | Answer |
|---|---|
| **Picture, description** | Version, width, height, credit, creator, licence with address, source with address. Or "no picture" |
| **Picture, bytes:** perfume and version | The file, with `Content-Type: image/png` and its length. Or a refusal |

Both take the perfume's ID and go the whole way of DPT-PLAN-020: session, reservation, last look with lock, one step, confirmation.

**Limits:** the description counts as one of the 30 reads in 60 seconds. Bytes have a counter of their own: 30 in 60 seconds, at most 2 at the same time. Deadline for everything: 5,000 ms.

## 5. The way of the bytes

| Step | |
|---|---|
| **S1** | Session, form, counter |
| **S2** | Ask the view. Nothing, or another version than asked for: 404. Length above the limit: refused **here,** before anything is reserved |
| **S3** | Read the file, **outside the lock** and beside the main loop: at most the registered length plus one byte. Compare length and SHA-256. Different or missing: 503 and a message to the operator, without a name |
| **S4** | The lock in its shared form, then look again: the same version? Then reserve, start and body in one step |
| **S5** | The website takes the whole file, compares the length, and asks for the confirmation. This looks at the permission once more |
| **S6** | Only then the website sends the picture to the browser, in one piece |

**Files:** one folder outside the repository. Each file is named by its SHA-256. Only the service can read it, and it cannot write. The name comes from the database, never from a request. Website, sign-in server and TLS part do not have the folder.

**What is not solved here:** between the confirmation and the last step S6 a permission can still end. That is the known gap **UP-G1, and it is BLOCKED** for pages and for pictures alike. No live picture before it is solved.

## 6. Website and browser

| Point | Rule |
|---|---|
| Address | `/media/perfume/<ID>?v=<version>`, on the site's own address. It is no permission: every call is checked again. It is a new route, so the page plan (U07-B, later revision) must name it |
| Who may call it | Only a page of this site that shows a picture: `Sec-Fetch-Site: same-origin` and `Sec-Fetch-Dest: image`. Everything else: 404 |
| Nothing is kept | `Cache-Control: private, no-store, max-age=0`. No `ETag`, no `Last-Modified`. `Range` and `If-None-Match` are ignored |
| No other use | `X-Content-Type-Options: nosniff`, `Cross-Origin-Resource-Policy: same-origin`, a policy of its own that allows nothing |
| Not signed in | 401 without content. No redirect |
| Missing, hidden, ended, wrong version, wrong ID | **One and the same 404.** Nobody can tell which |
| Credit | Stands under the picture as text: credit, creator, source with link, licence with link, "unchanged". Without a credit there is no picture |
| Text for people who do not see it | A fixed sentence in English or Thai with name and brand, "Bottle of ...". No description is invented |
| No picture, or it does not arrive | The frame of the accepted design with "No picture available". The page works the same without it |
| Size on the page | Width and height are known before, so nothing jumps |

Look and place belong to the frontend (Workstream A). This text adds no colour and no movement.

## 7. What it must not do

- No smaller copy, no other format, no removal of data inside the file, also not "only for speed".
- No fetching from another address at the time of showing.
- No picture in the repository, in an image of a container, in a log or a test. Tests use pictures made by the test.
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

| File, local only | SHA-256 |
|---|---|
| `016_picture_sketch.sql` | `9987779b925ad6e54864b9bed875506422db116b0af9e917b8e20d56eb1a798a` |
| `rights.py`, `db.out` | `bb43057c9346064be6e2632b104f3939bcb0449c9e166ded57f56c2848e69f41`, `9be274b91e47cda8fdc3992c4116e27d1c171b86fd2c50876b1d7f7241d47d36` |
| `send.py` | `3b63ccbfbe1a905b008cc51aa365ca63ee39557b3e1dc95867dda0d9a487a8f1` |
| `plain.out`, `tls.out` | `2bd735be8c9f2874ac9f2609c07b65e0ee43a19ab5398d6222585a503510bfe5`, `3ab2c0869f65202f8928812457dba6cef4c3277c4657762d0617de5d5d506371` |

**Already there and used again:** `database/image_validation.py` (the check of a file), `asset_use_valid`, the tables `image_assets`, `asset_permissions`, `perfume_images`. Nothing of it is written a second time.

## 9. The building tasks, and what they wait for

| Task (proposed IDs) | Content |
|---|---|
| **IMP-MEDIA-01** | View and row rules (section 3) |
| **IMP-MEDIA-02** | The two requests and the folder (sections 4 and 5) |
| **IMP-MEDIA-03** | Route, credit, missing picture (section 6). **Workstream A** |

All three wait for: **U06, U07 and U08** as the map says; MEDIA-02 answered for real files; the amendment of U03 (way W2), reviewed and merged; an independent security review of sections 3 to 6; an exact task. For live use also UP-G1, stage O of U03 and the Owner's own permission.

**One condition for U08:** the existing check refuses a PNG with extra data inside, for example a colour profile or a date. Whether the two candidates have such data is UNKNOWN. A refused file stays refused. It is not cleaned.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P25-1 to P25-3 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T25-01 | Every rule M1 to M6 alone: fulfilled, broken; and the same answer as `asset_use_valid` |
| T25-02 | Permission of file, source and record: withdrawn and ended by date, before S2, between S2 and S4, between S4 and the confirmation |
| T25-03 | Another file, credit or licence under the same perfume: the old address gives 404; credit and picture on a page always belong together |
| T25-04 | File missing, longer, shorter, one bit changed, a link instead of a file: 503, no byte of it leaves |
| T25-05 | 5,242,880 bytes leave, 5,242,881 do not; every other answer keeps its limit of before |
| T25-06 | Session ended, request cancelled, slow reader, reader gone, at every step |
| T25-07 | Missing, hidden, ended, foreign, wrong version, malformed: the same status, headers and bytes. Times are compared and reported, not promised |
| T25-08 | No cookie, opened directly, from another site, `Range`, `If-None-Match`, other methods |
| T25-09 | After signing out nothing is in the browser's store; back and forward show no picture |
| T25-10 | 30 and 31 calls in 60 seconds, 2 and 3 at a time; names and lists still work meanwhile |
| T25-11 | No place, file name, SHA-256 or reason in an answer, log or page |
| T25-12 | The page without a picture, with a picture that fails, at 320 pixels, with a screen reader, in both languages; credit readable |
| T25-13 | Old copy restored: an ended picture stays hidden |
| T25-14 | The service cannot write into the folder; the other parts cannot see it |

## 11. Questions

| For the planning reviewer | |
|---|---|
| Q25-1 | Is the finding of section 2 right, and is W2 the way that keeps the protection of U03 and SUS-1? |
| Q25-2 | Do sections 3 and 5 show a picture only while every permission holds, except for the named gap UP-G1? |
| Q25-3 | Is it right to keep READ-1 unchanged and to add two requests? |
| Q25-4 | Does the text keep every condition of the merged map and of MEDIA-01 and MEDIA-02? |

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P25-1** | Is this the planning contract for showing pictures? | Yes, if the reviewer accepts it |
| **P25-2** | First version: one bottle picture on the page of one perfume, none in lists? | Yes. Lists would need up to 20 pictures at once |
| **P25-3** | May a small amendment of U03 be planned that raises the limit to 5,242,880 bytes, for pictures only, after the review of #43? | Yes |

## 12. Not decided

Pictures of notes: a picture shows a thing, a note is a word (DPT-PLAN-022, not accepted). Smaller copies. JPEG, WebP, AVIF. Pictures in lists. The exact folder. Who looks at the operator's message.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
