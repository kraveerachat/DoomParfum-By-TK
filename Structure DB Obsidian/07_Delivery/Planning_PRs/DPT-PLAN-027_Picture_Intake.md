---
id: DPT-PLAN-027-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-02
revision: r1
tags: [doomparfum, planning, media, storage, rights, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Taking in one picture (U08)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-027_U08_Picture_Intake]]. In force only after an independent planning review, the Owner's answers to P27-1 to P27-4 and the Owner's merge. It gives no permission to build, to fetch, to store or to show. It names no real picture as approved.

## 1. Goal

**One original picture of a bottle gets from a person's hand to a safe place, with a permission for each step. If the permission ends, the file is really gone, and the perfume stays.**

| Inside | Outside |
|---|---|
| The form with a yes for each step | The yes itself, for any real picture |
| Checking a file, storing it, linking it to one perfume | Showing it: U09, DPT-PLAN-025, not in force |
| Ending a permission, deleting the file | Pictures of notes: nothing can show them yet |
| Who may write, tests | A program that downloads; changing somebody else's file; uploads through the website |

## 2. Which picture could be the first?

**Today none.** The retained list ([[Post_PR30_Media_Rights_Readiness]]) was read again for this question:

| Kind | Result |
|---|---|
| B1-MEDIA-021 and -022, the only two that MEDIA-01 names | They show a vial of bergamot oil and a ginger root. **They are pictures of notes, not of a bottle.** U09 shows bottles only. They stay what they are: words, no file |
| Six bottles | For four the kept terms forbid reuse, for one everything is unknown, one is a JPEG of a model of 1970 |
| **A photo that the owner of a bottle takes** | Not there yet. [[DPT-PLAN-015_Data_and_Media_Inventory]] calls it the best way; that is a suggestion, no decision |

So this plan has two ways in: an **own photo,** and a file of **somebody else** with a licence. Whichever comes first, it is a new package. MEDIA-02 asks for a new, exact yes of the Owner for it. **This plan is not that yes.**

## 3. What goes wrong if nobody thinks of it

Z1 to Z6 were found by reading migrations 001 to 008. Z7 to Z9 were seen in a trial (section 12).

| No. | Today | Answer of this plan |
|---|---|---|
| **Z1** | The permission in the database needs the SHA-256. Nobody knows it before the file is there. So the database cannot hold the permission to fetch | The yes to fetch stands in the form, before anything else. The database gets its permission afterwards |
| **Z2** | A permission belongs to a source record. With one record for name and picture, the end of the picture ends the name | The picture gets a source record and a permission of its own |
| **Z3** | A permission that ends by its date changes no row. The picture is no longer shown, but **the file stays** | A daily look at what is due, and deletion (section 8) |
| **Z4** | The place of a file may stand in one row only, also if that row has ended. The source record of a row cannot be changed, and it keeps its ended right. So the same picture could not come back with a new right | The place is taken out of the row when its permission ends. A new permission is a new row |
| **Z5** | If the same picture comes back while the old file still waits for deletion, the late deletion would hit the new one | Storing is refused until the old deletion is done |
| **Z6** | The table that links picture and perfume has no place for who decided it and why | A table of its own |
| **Z7** | **The existing check refuses almost every ordinary PNG.** Of 8 ordinary ways to save one, 7 add extra parts, for example a colour profile | Somebody else's file stays refused. For an own photo: section 6 |
| **Z8** | One of these ways kept camera and place inside, although it was told to drop them | The check refuses it. That is why it stays as strict as it is |
| **Z9** | A phone often stores a photo lying down, with a note "turn me". If the note goes, the photo lies on its side | A person looks at the final file before it is linked |

## 4. One yes for each step

The form `PIC-1`, one for each picture, signed by people. It is kept with the private evidence, never in this repository.

| Step | The form names | Without it |
|---|---|---|
| **1. Fetch** | Exact address and revision; size and checksum **as the source publishes them;** way and number of requests; until when | The file must not even be saved from a browser. **Saving by hand is fetching** |
| **2. Store** | The **SHA-256** from the check; who made the picture, how that is known; licence; who looked at other rights (label, brand, persons) and with what result; credit, word for word; end date | The file stays outside |
| **3. Copies for safety** | That copies are allowed, **and may live until their own delete-by date** (DPT-PLAN-024, not in force) | **The file is not stored at all** |
| **4. Link** | Section 7 | Stored, belongs to nothing |
| **5. Show** | To whom, until when | Stored and linked, never shown |

One sheet may hold several answers. **None is read out of another one,** and a general licence is a proof for an answer, not the answer.

**Two rights in the database, not one.** The right of the source record says what the maker or the licence allows. The permission of the picture says what the Owner has said yes to. So a picture can be stored with "show: no", and a later yes adds only a new permission; the file is not touched. If the licence itself does not allow showing, a later yes is refused.

**For an own photo step 1 is not needed:** its maker hands it in, and the SHA-256 is known from the start. All other steps are the same. Owning the bottle does not make somebody the maker of the photo, and being the maker does not answer the question about the label.

**A difference from DPT-PLAN-025, section 9, named openly:** it asks for a permission "for exactly this file with this SHA-256" in every step. For fetching somebody else's file that is impossible (Z1). Here address, revision, size and published checksum stand in its place. SHA-1 may be used to recognise the file, never as the only proof.

## 5. Checking and storing

**There is no download program.** A person puts one file into a folder for incoming files. Both folders lie outside every Git repository and outside folders that are copied to a cloud. The command refuses such a folder where it can recognise it.

| Step | Command | |
|---|---|---|
| **A** | `check` | Reads at most 5,242,881 bytes, only an ordinary file, no link. Compares size and checksum with the form. Then the existing `inspect_png`, **unchanged** |
| **B** | – | Result: SHA-256, width, height, or one fixed reason. For extra parts it says which kinds. **Nothing is stored, no database is asked** |
| **C** | – | People complete the form with this SHA-256 |
| **D** | `store` | Repeats A and B with the SHA-256 of the form. Writes a temporary file, flushes it, reads it back, checks it again, and only then gives it its name: the SHA-256. **An existing file is never replaced** |
| **E** | `store` | One step in the database: each yes is checked again with the clock of the database, then source record, permission, picture, form number, log. All or nothing |

**First the file, then the rows.** If E fails, the file is removed again. If nobody knows whether E worked, the command asks the database before it touches the file. If the program dies in between, a file without a row stays behind. Section 8 finds it.

**A refused file** stays in the folder for incoming files, is not opened with other programs and not repaired. SHA-256, size, reason and date are written down. It is deleted by the date in the form, at the latest after 14 days; the command shows what is overdue.

**What the check does not see:** what is in the picture, who made it, and whether the people in the form really decided.

## 6. An own photo: who may make it bare?

Phones store JPEG or HEIC, and ordinary programs add extra parts (Z7). **Without an answer here no ordinary own photo will pass.**

The rules in force forbid converting, stripping and making smaller as a way around the check. They were written for somebody else's original, where the licence belongs to exactly those bytes. For an own photo the maker decides what the final work is. **Whether that is allowed is a decision of the Owner (P27-2), not an explanation by the author.** The row P30-U08 of the map says "no conversion/strip/resize workaround" without naming own photos, so a yes is a limited exception to it, for own photos only.

| With yes | |
|---|---|
| The maker saves the photo as PNG **before** handing it in, turned the right way, in sRGB colours, at most **1200 × 1600** | At this size the PNG had 3.0 to 3.9 MiB in the trial. At 1500 × 2000 one of two was above 5 MiB |
| A small helper of its own, `bare_own_photo`, keeps only the three parts that the check allows | In the trial no pixel changed. It refuses a colour profile, because the colours would change |
| **This PNG is the original of the intake.** The form says so, signed by the maker | The photo from the phone stays with its maker and is not stored |
| The helper asks for a form of the kind "own photo" and refuses every other | **It cannot see whether the form tells the truth** |

With no, the plan stays the same and the helper is not built. Then a photo is only possible with a program that writes a bare PNG by itself.

## 7. Linking a picture to a perfume

A check of bytes says nothing about what is in the picture. **A person looks at the checked file and decides:**

| The decision names | |
|---|---|
| Perfume | Source key, number of its present identity decision (`ACCEPT`) |
| What can be seen | Brand, name, edition and concentration as far as the bottle or its box shows them. **If they cannot be seen, it says how it is known** |
| The picture itself | The right way up; no person, no mirror image of one, no address, no order number, no other brand |
| SHA-256, who, when, why | One named person, no agent (P27-4) |

Only with the role `bottle`, and **one picture for one perfume.** For another one the first link has to be removed. **The link counts only as long as it names the present identity decision** of the perfume, as for notes in DPT-PLAN-026. After a new one somebody has to look again. The rule stands where the picture is read (section 10), because the role for names cannot touch pictures.

The picture shows a bottle. It proves no name, no edition and no ingredient, and no such fact is taken from it.

## 8. Ending, and the file is really gone

| What happens | Row | File |
|---|---|---|
| `unlink_picture` | The link goes, the decision stays as history | Stays |
| `end_right` | Permission marked as ended, state `archived`, **the place is taken out (Z4)**, one entry "to be deleted". All in one step | Deleted right after it |
| The end date passes | U09 refuses at that moment. The daily look then does the same as `end_right`. It starts together with the daily copy (DPT-PLAN-024) and can be started by hand. If it did not run, the next start of any intake command says so | Deleted at the next look, **at the latest after one day on which the computer runs** |
| The source's right ends | The same for every picture of this source | The same |

The entry "to be deleted" is closed only when the file is gone. Before each deletion the command asks, with the lock held, whether a valid picture uses this SHA-256. As long as an entry is open, this picture cannot be stored again (Z5).

**`compare` looks at folder and database** and names four cases: file without a row, row without a file, changed file, remains of an interrupted run. It repairs nothing by itself. A changed file is not shown and not replaced.

**Copies:** they end with their set (DPT-PLAN-024). After bringing back an old set, files come back whose permission has ended. So `compare` and the deletion run **before** anything is opened.

**What stays:** SHA-256, size, credit, form number, dates, reason. Whether that may stay is the open question P18-6a, **for pictures too,** with an entry of its own. Until then the functions refuse every source whose address does not end in `.invalid`.

No problem with a picture is written into `data_conflicts`, because an open conflict hides the perfume (DPT-PLAN-026, D2).

## 9. Who may write

The pattern of DPT-PLAN-018, section 7, with a role of its own.

| Part | Rights |
|---|---|
| **Internal role** `dpt_intake_pictures`, nobody can log in with it | In the one fixed private area. May read what sections 5, 7 and 8 check. May add one picture with its source record and permission, its link and its entries. May change state, permission and place of pictures, and the end mark **of permissions that it has made.** May remove links. **Not:** perfumes, brands, notes, their permissions, users |
| **Five functions** | `store_picture` (also for a later yes to showing), `link_picture`, `unlink_picture`, `end_right`, `file_removed` |
| **An operator login of its own** | Only these five, no right on a table. One person may have it beside the other two |
| **Administrator** | Enters each source once, and the decision about P18-6a |
| **Folders** | The operator's account writes. The service reads the folder for stored pictures and cannot write. Website, sign-in server and TLS part have neither folder |

The two security reviews by somebody who wrote none of it, before the start and of the finished work, are a condition as in DPT-PLAN-018. **New for them:** reading a foreign file, and a program that deletes files.

Each write waits for the same lock as all others. The limit of 500 milliseconds of DPT-PLAN-026, section 9, counts here too. Reading and writing files happens outside the lock.

## 10. What other texts have to say later

**Nothing is changed by this plan.**

| Text | Point |
|---|---|
| **DPT-PLAN-025** | (1) Section 9, "this SHA-256" for fetching: section 4 above. (2) Its credit has a link to the source and to the licence. **An own photo has neither.** The page needs an answer for a credit without links. (3) Its rules for showing need one more: the link names the present identity decision (section 7) |
| **DPT-PLAN-024** | `compare` and deletion before opening after a restore; the folder is part of the set |
| **The map, row P30-U08** | Only what the Owner accepts with P27-2 and P27-3, as limited exceptions |

## 11. When may it be built, and when used?

The merged map asks for U02, U03 and U04, MEDIA-01 and MEDIA-02 before U08. So today the answer is: no building.

### Proposed change of the map, MC-5

A separate question to the Owner (P27-3). The rest of this plan does not depend on it. **It is an exception, not an explanation.** (MC-3 and MC-4 are proposals of DPT-PLAN-030 and DPT-PLAN-026.)

| Requirement in force | **Part A:** form, `check`, folder, `compare`, helper. No database | **Part B:** role, functions, tables, deletion | **Use:** the first real picture |
|---|---|---|---|
| **U04** | Not needed | U04-NB built, accepted, on `main` | U04-NB in use, with this perfume |
| **U02** | Not needed | Identity contract in force (it is) | This perfume is `ACCEPT` |
| **U03** | Not needed | Stage D accepted | Stage O, complete |
| **MEDIA-01, MEDIA-02** | Accepted as design (they are) | The same | **A new, exact yes of the Owner for this file,** with everything MEDIA-02 lists |
| **Rights** | None. Pictures made by the tests only | The same | All five steps of section 4; P18-6a answered for pictures |
| **Security** | Independent review of reading and writing files before acceptance | Independent review of section 9 before the start, of the finished work before acceptance | Review of the live state |
| **Copies** | – | – | DPT-PLAN-024 in force and a restore really tried |
| **Task** | This plan merged; exact task | The same | The Owner authorises this intake by name |

**What MC-5 does not change:** U08 is finished only when both parts are accepted and every condition of the map is fulfilled. U09 keeps all its conditions. Without MC-5 the strict reading stays.

**Proposed IDs:** `IMP-MEDIA-04` for part A, `IMP-MEDIA-05` for part B. `database/image_validation.py` is used as it is. New code lies beside it in `database/intake/`. Nothing new is installed.

## 12. What was tried

Author's trials, 2027-01-02, with pictures made by the program itself, invented camera data and an invented place. No database, no network, no real photo. **No acceptance evidence.**

| Trial | Seen |
|---|---|
| **One photo, 8 ways to save it as PNG** (Windows drawing, Windows imaging, Pillow, FFmpeg, each in two ways) | The check accepted 1 and refused 7 because of extra parts. Both FFmpeg files still had camera and place inside, one of them although it was told to drop them |
| **Keeping only the three allowed parts,** standard library | 3 of 3 accepted, every pixel the same, no camera or place data left |
| **A photo with the note "turn me"** | After saving and keeping three parts it lies on its side |
| **Size of a bare PNG,** 2 invented pictures for each size | 1200 × 1600: 3.0 and 3.9 MiB. 1500 × 2000: 4.7 and 6.1. 3024 × 4032: 19 and 25. Real photos can differ |
| **Storing in a folder,** a sketch of step D | 14 of 14 as expected: wrong file, one changed bit, too large, empty, a folder, a JPEG with a PNG name, a disk that returns something else, interrupted, killed, the same file again, a damaged file under the same name |
| **The existing 20 tests of the check without a database** | Pass, unchanged |

**Not tried:** a link instead of a file, because this login may not make links; **everything in the database,** Z1 to Z6 included, because no throw-away database was available on that day; a real photo; a folder that the service can only read. The database part is tried before this text is called final. A result that differs changes it.

| File, local only | SHA-256 |
|---|---|
| `export.py`, `export.out` | `9086a8db75752a237aabf6772b4bea714aa358a00726579752d73f4f4d05bf65`, `b1c152939e63f07d634035916e3a70b86aaf0707212fd87ace0d42a40aa89028` |
| `own.py`, `own.out` | `70db4bd07efac471bf95f4c8f79b853dd6567d26371acdf5da5c7e5e8756ad02`, `9cf655c45fc56ea91bfd312ce789ef94d9220a21107eff26be98bd0536e090f6` |
| `size.py`, `size.out` | `fd9fab66f4802ac1e730fbed6da0644709ca51e809c4629bf56d5bf36ce8631b`, `3f6d2b70bac950270a90927cbca55b67bf32642a79fa21377d79861c8aa5cc40` |
| `store.py`, `store.out` | `eb7028284e255f6a687b75064c2139bc804a0ea357da5847708c64d3e5a33057`, `c851acd26b611fc7285790be28e62d687dc6da1e7ed84965def1f3959834e843` |

## 13. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, the database trial, P27-1 to P27-4 answered, one receipt, the Owner's merge.

For the program, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T27-01 | Each yes of section 4 is missing or ended once: stopped at exactly this step, no row and no file of the later ones |
| T27-02 | Another file, size or checksum than in the form; the right SHA-1 with another SHA-256 in step D |
| T27-03 | Every refusal of `inspect_png` arrives as one fixed reason; extra parts are named by kind; no content, path or name in a message |
| T27-04 | Too large, growing while it is read, empty, folder, link, pipe, no right to read: refused, never more than the limit plus one byte in memory |
| T27-05 | Folder inside a repository or a known cloud folder: refused |
| T27-06 | Stopped and killed at every point of D and E: never a wrong file under a real name; `compare` names what is left |
| T27-07 | The answer of the database gets lost after it has stored: the file is **not** removed |
| T27-08 | The same file again; the same file by two commands at the same time; a damaged file under its name |
| T27-09 | The permission of the picture, its source and its record ends, by function and by date: picture gone, file gone, **name, brand and notes of the perfume unchanged, and names can still be stored** (Z2) |
| T27-10 | Stored with "show: no", later yes: a new permission, the same file; refused if the licence does not allow it. Ended and stored again with a new permission (Z4). Again while the deletion is open: refused (Z5). The late deletion never hits a valid picture |
| T27-11 | The deletion fails (file in use, no right): the entry stays open and the command says so each time |
| T27-12 | Link: each line of section 7 missing once; a second picture; a hidden perfume; after a new identity decision the link no longer counts |
| T27-13 | An old set is brought back: ended pictures are deleted before anything opens |
| T27-14 | The role and the login can do nothing outside section 9; the other two intake roles have no right on pictures; U03-T46 passes |
| T27-15 | The service can read the folder and not write; other parts do not see it |
| T27-16 | A source that is not invented is refused without the decision about P18-6a |
| T27-17 | `bare_own_photo`: pixels the same; colour profile refused; no camera, place or text left; refused without a form of its kind |
| T27-18 | Each write at most 500 milliseconds with the real stock; files are read outside the lock |
| T27-19 | **The tests notice a missing rule:** each rule of sections 4, 5, 7 and 8 is switched off once, and at least one test fails |

## 14. Questions

**To the planning reviewer**

| No. | Question |
|---|---|
| Q27-1 | Does each step have a yes of its own, and is none replaced by another one? |
| Q27-2 | Are Z1 to Z9 answered, so that a picture never touches the name of a perfume and no file outlives its permission without being noticed? |
| Q27-3 | Is section 6 rightly put to the Owner as a decision, and does it leave the rule for other people's files untouched? |
| Q27-4 | Does section 2 read the retained evidence correctly? |
| Q27-5 | Does MC-5 name every requirement in force, and is part A really independent of U02, U03 and U04? |

**To the Owner, after the review**

| No. | Question | Recommendation |
|---|---|---|
| **P27-1** | Is this the plan for taking in a picture? | Yes, if the reviewer accepts it |
| **P27-2** | May the maker of an own photo save it as a bare PNG, and does this file count as the original? | Yes. Otherwise almost no own photo passes. For other people's files nothing changes |
| **P27-3** | MC-5: may the program be built and tested with invented pictures before the first real perfume is stored? | Yes. A real picture still needs everything in the last column |
| **P27-4** | Is **one** named person enough to decide that a picture shows this bottle? | Yes. A wrong picture can be seen and removed in one step |

## 15. Not decided

Which picture is the first; any right; the question about labels and brands on a bottle; P18-6a; pictures of notes; formats other than PNG; a download program; pictures from the website's users; public use.

## 16. Revisions

| Revision | Change |
|---|---|
| **r1** | First text, 2027-01-02 |
