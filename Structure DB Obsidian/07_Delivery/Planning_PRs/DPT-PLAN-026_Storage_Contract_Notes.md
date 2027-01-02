---
id: DPT-PLAN-026-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-02
revision: r1
tags: [doomparfum, planning, database, storage, notes, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Storing the notes of a perfume (U04, second part)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-026_U04_Storing_Notes]]. In force only after an independent planning review, the Owner's answers to P26-1 to P26-3 and the Owner's merge. It gives no permission to build, stores nothing and accepts no word, claim, identity or right.

## 1. Goal

**A reviewed vocabulary and the reviewed note list of a perfume can be written into the database, each in one safe step. If a permission ends, only the notes disappear, never the name of the perfume, and never a part of a list.**

U04 has two parts. Names and brands (U04-NB) have a plan in force, [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]]. This is the plan for **U04-MN, materials and notes.** What a note is, when two words are the same, and which list may be used is decided in [[DPT-PLAN-022_Notes_and_Materials_Contract]], in force since 2027-01-02. This text repeats none of it and changes none of it.

| Inside | Outside |
|---|---|
| Storing the vocabulary, one version after the other | Filling it. Any real word |
| Storing the list of one perfume | Lists from a second source (section 6) |
| Taking a list back; ending a permission | Reading and showing notes: U05 and U07, with texts of their own. Section 8 gives them the rule |
| Who may write, tests, limits of time | Matching (U10), images of notes (U08), Thai words (section 4) |
| Operation M5 of [[Post_PR30_Canonical_Field_Review_Packet]], for notes and their aliases | Accords, families, tags |

## 2. What the database does today, and what follows

Found by reading migrations 001 to 008 and the plans in force. **Read, not tried:** section 12.

| No. | Today | What goes wrong if nobody thinks of it | Answer of this plan |
|---|---|---|---|
| **D1** | To find the note for a word, the check looks at the names of **all** notes, withdrawn ones too | Two entries are joined: the old word becomes an alias of the first and is still the name of the second. Every list with this word is refused | A withdrawn note loses its word in the same step (section 4) |
| **D2** | **An open conflict of any field hides the perfume,** its name too (DPT-PLAN-018, section 6, point 5; DPT-PLAN-019, section 2) | A disagreement about notes, stored as a conflict, would take the name away. DPT-PLAN-022, section 5, forbids that | A disagreement about notes is never stored in `data_conflicts`. It stays in the decision form, and there is no list |
| **D3** | Name and brand must come from the **newest** row of the table `dpt_intake.evidence` | A row for a note list in that table would be the newest, and the perfume would be hidden | An evidence table of its own |
| **D4** | A permission belongs to a source record. The note list stands in the same row of the same file as the name | With one record for both, the end of the permission for the notes ends the name | The list gets a source record and a permission of its own, although it comes from the same row |
| **D5** | The function `entity_visible` hides a whole perfume if the permission of **any** selected field has ended (T8 of DPT-PLAN-022) | The same | The website's login does not use this function. No login may have one of the old reading roles (T26-16). `take_back_notes` also repairs the old view |
| **D6** | In DPT-PLAN-019 the website's login may see every **selected** observation, if the missing right on the schema ever failed | A stored note list would be such an observation. One of two walls would be open before anybody decided to show notes | This migration adds one more rule for that login: only `name` and `brand_id`. The text for reading notes changes it later |
| **D7** | "Has anything changed?" counts the logged events of the perfume and its brand | If the permission of a **word** ends, nothing is logged at the perfume. An answer that is on its way would still be sent | Each operation writes a log entry at every perfume that it touches |
| **D8** | READ-1 has one origin for each field | The list has a credit, and the word shown can come from somebody else, with another credit | Each origin is stored completely. If one record cannot name all, the layer is `unavailable` (section 8, N7) |

## 3. Who does what

| Decision | Where | U04-MN |
|---|---|---|
| This word may stand for this note | Vocabulary file, form `NOTE-VOC-1`, by people | Reads the result |
| The source says this list | U01, claim by claim | Reads the result |
| This list is used for this perfume, and why | Form `U02-MN-1`, by people | Reads the result |
| The word or the list may be stored, may be shown | The Owner | Reads the result |
| **Write it, or refuse** | **Here** | All rows, or none |
| Show it now | U05, at each request | Gives the rule of section 8 |

The limits of DPT-PLAN-018, section 2, hold here too: the command reads the signed records itself and calculates their SHA-256; the function checks that the parts belong together and are valid now; **nothing automatic can see whether the named people really decided.**

## 4. Storing a version of the vocabulary

**Input:** the complete file `NOTE-VOC-1` of the new version, and the version before. The command first runs the checker of IMP-VOC-01 over both. One finding, and nothing is sent to the database.

**The function does not rely on the checker alone.** It checks again what the database can know: the version follows the stored one and names its SHA-256; no number is used again; every word is unique, compared with the database's own expression; every accepted entry has a decision, and a second person where DPT-PLAN-022 asks for one; every origin has a permission that is valid now. **It does not check again:** the relations K1 to K6 and the 522 signs. It stores the SHA-256 of the checker's report and of the file.

| What | Stored as | Rule |
|---|---|---|
| The vocabulary as a source | One row in `sources`, one permission for each permission number | Our own record (DPT-PLAN-022, section 4). Its permission must allow storing **and** showing, otherwise the database refuses every selected word |
| The records behind the words | One permission for each, in the source where it belongs | Its end can be marked alone |
| An accepted entry | `entities`, `notes`, state `approved`. The short name is the ID | Found by its **number,** never by its word |
| This state of the entry | One source record for each entry **and** change: `note:<number>#v<version>` | An unchanged entry keeps its record. So a small change stays a small write |
| Word shown, aliases | Observations `name` and `aliases`, selected; `note_aliases` | The whole list of aliases at once |
| **Each word and what it rests on** | New tables `word` and `word_need`, rows are only added | See below |
| The version | New table `vocabulary_version` | Number, SHA-256 of file and report, number of entries, real login, time |

**Not stored:** drafts; aliases that may not be stored; the relations NARROWER, DIFFERENT and OPEN (the database has no place for them, and nothing may read them before U10); **Thai words,** because nothing can read them yet (READ-1) and every stored word needs a permission.

### What a word rests on

DPT-PLAN-022, V1 to V4, ask for the permission behind **each** word. It is stored as groups:

| Group | Permissions in it | |
|---|---|---|
| 1 | The vocabulary's own | Always |
| 2 | Of every record that shows the word in use | Always |
| 3 | Of every record with a proof B1 to B3, or with the statement for Q4 | Only for Q2 and Q4. If one proof needs two records, each gets a group of its own (V2) |

> **A word may be used now if in every group at least one permission is valid now.** For finding the note of a list, storing must be allowed. For showing the word, storing and showing must be allowed, **and** the entry must not say "not to be shown".

This is the same calculation as in the checker of IMP-VOC-01. One difference, on purpose: the checker counts a permission as ended for the whole day on which it ends, the database from the exact time. So a file is never accepted that the database would refuse an hour later for this reason.

Publisher, licence, address and credit of each origin are kept with its permission (D8). **Each source behind a word has to be entered once by an administrator.** A word from any other source is refused.

### Changing and withdrawing

| Case | In the same step |
|---|---|
| New word shown, old one stays as an alias | Name, aliases and words. Lists stay as they are (T7 of DPT-PLAN-022) |
| An alias is removed that a list needs | **Refused,** with the number of affected perfumes. First take these lists back |
| An entry is withdrawn that a list uses | The same |
| Two entries are joined | Lists of the withdrawn note point to the other one. **If both stand in one layer of a perfume, refused** (L5); first take that list back |
| The note of a withdrawn entry | State `archived`. Selections and aliases go. Its name becomes `#<number>`: the sign `#` is not among the allowed ones, so it can never be equal to a word (D1). Number, old words and decisions stay in the observations and in the log |
| A withdrawn entry comes back | A new version with a new decision (K6). The same note |

Every perfume whose list uses a changed entry gets a log entry (D7).

## 5. Storing the list of one perfume

**Input:** one file `dpt.notelist.v1`, built by the command from the signed records. Exactly these parts:

| Part | Content |
|---|---|
| `perfume` | Source key; number and SHA-256 of its identity decision |
| `record` | Row, revision, SHA-256 and address of the source file, time of retrieval, permission number |
| `claims` | All note claims of this record, each `ACCEPT`, with its value and its U01 review record. For the first pilot perfume: 009 to 012 |
| `form` | `U02-MN-1`: number, SHA-256, version of DPT-PLAN-022, version of the vocabulary, the entry for each word, each layer `taken` or `stopped` with the reason, decision L3 with reason, comparison L6, names and times, the decision it replaces |
| `compared` | **The whole comparison** for every pair of kept lists: number and SHA-256 of both records, how many words each list has, and one line for each word of both lists with layer, place, entry number on each side if there is one, and the result. **Without the words of the other list,** because nobody has asked for the right to store them. They stay in the private evidence, tied by the SHA-256 |
| `rights` | Number and SHA-256; for **these notes:** store, show; licence, address, credit, proof, dates |

**What the function writes, all or nothing:** permission; source record `notes:<source key>#p<number>`; one observation for each layer and for the flat list; a selection and the rows in `perfume_notes` for each layer that is taken; in new tables the decision with the comparison (`note_list`) and for each word its place, its entry and **which word of the entry it was** (`note_list_word`); log.

### What is refused

With one fixed reason, without a value in the message, and without a row.

| Rule | Refused |
|---|---|
| **Perfume** | Not stored, not approved, its brand not approved; another identity decision than the present one |
| **Record** (L1, L2) | Another key, row, revision or file than the one the perfume was identified with; layers from two records |
| **Claims** | One that is missing, additional or not `ACCEPT`; a value that differs from the list |
| **Words** (L4) | A word of a taken layer without exactly one accepted entry; another entry than in the form; a word whose permission does not allow storing now. **The layer has to be marked as stopped by the people, not by the program** |
| **Double** (L5) | Two words of one layer with one note; the same word twice |
| **Flat list** (L6, L7) | Layers and a flat list that name different notes: no list at all. A flat list alone goes into `general` only |
| **Comparison** (L3) | A kept list without a comparison; a word without a line or with two; one open word; no reason. Then there is no list, **and the name stays visible** |
| **Hold** (L10) | A record on hold |
| **Vocabulary** | Another version than the one in force |
| **People** | Missing; a second person where section 11, P26-3, asks for one; the same person twice; an agent |
| **Permission** | For another record; storing or showing not allowed; ended; no licence, address, credit or proof; a number used before |
| **Size** | More than 64 notes in a layer or 256 in all (READ-1); more links than the limit of section 9 |
| **Time, retention** | As in DPT-PLAN-018, section 5. Retention: section 7 |

**No row says that something is missing.** A layer that the source does not give, and a layer that was stopped, are written down in `note_list` with a word for the reason, and nowhere else. They never mean "has no notes" (L8 and L9 stay as they are; DATA-04 is not answered here). `matching_eligible` stays false.

## 6. The first version takes the list of one source only

The list has to come from **the same row, revision and file with which the perfume was identified.** DPT-PLAN-018 allows one source for names and says that joining two sources is "a decision that does not exist yet". This plan does not make it.

**If the people choose the maker's list under L3, this version cannot store it.** Then the perfume has no notes until a plan for a second source exists. The choice is not changed to fit the program.

A new identity decision, for example for a new revision of the dataset, hides the notes until a new list decision exists, in the same way as a new brand decision hides its perfumes.

## 7. Taking something back

| Operation | What happens | The perfume's name |
|---|---|---|
| `take_back_notes`, with a reason | The selections of the note fields and the links are removed, the list is marked as taken back. Observations, decision and log stay | Stays |
| `end_right` of a list | The permission is marked as ended, and the list is taken back **in the same step** | Stays |
| `end_right` of a record behind words | Marked as ended, with a log entry at every perfume whose list uses such a word. Nothing else is changed: the rule of section 8 hides every layer that needs the word | Stays |
| `end_right` of the vocabulary | The same. All notes are hidden | Stays |
| A permission reaches its date | Nobody has to do anything. The rule hides the layer at that moment | Stays |

After a word has lost its permission, people write a new version of the vocabulary: without the alias, with another origin, or with another word shown. Until then the layers stay hidden.

**What happens to the rows after a permission has ended is P18-6a and still open.** It has to be answered **for words and lists too,** because a stored list and the old words cannot be deleted today. The answer for names is not taken over silently: this part has an entry of its own for number and SHA-256 of that decision. **Without it the functions refuse every source whose address does not end in `.invalid`.**

## 8. The rule for reading notes

For the later contract of U05. **This plan neither builds nor accepts U05.** Until U05 has this rule, nothing may be shown from these tables. Each layer is a field of its own in READ-1 and is answered whole.

| No. | A layer may be shown only if at the moment of the request |
|---|---|
| **N1** | The perfume is visible under DPT-PLAN-019 |
| **N2** | The newest list decision of this perfume is not taken back and names the perfume's **present** identity decision |
| **N3** | The permission of the list allows storing and showing and has not ended |
| **N4** | The layer is selected, and the selected value comes from the record of this list |
| **N5** | Every word of the layer may be used now, and the word shown of every note may be shown now (section 4) |
| **N6** | **Three numbers are equal:** words in the selected value, rows in `note_list_word`, notes that can be read |
| **N7** | The one origin that READ-1 has for this field names everything that the permissions of the list **and** of the words shown demand. Otherwise nothing may be left out, so the layer is not shown |

One point fails: the field is `unavailable`. **Never a shorter list, and never an effect on name, brand or another perfume.** A shown layer is always `incomplete`, as READ-1 says.

**What U05 has to add to its question "has anything changed?":** the end dates of all permissions of N3 and N5. Everything else is covered by the log entries (D7).

**N7 may hide more than expected.** If the words shown come from the dataset and the list too, one origin is enough. As soon as the word shown comes from a maker, it is not. That is known now, and a place for a second credit would be an amendment of READ-1, not part of this plan.

## 9. Time

The database checks its whole stock at every write, and meanwhile the service waits **1 second at most** (DPT-PLAN-020, section 8.2). Measured for DPT-PLAN-022 (T11) with 13,320 invented links: 9.6 to 10.5 seconds, with one more index 0.92 to 0.97. **Under 1 second, but without any reserve.**

| Point | Rule |
|---|---|
| **Index** | `lower(normalize(name, NFKC))` on `notes`, in this migration. No check is changed |
| **Limit of time** | The longest of 20 small writes, with the real stock, on the real computer, stays at **500 milliseconds** or less |
| **Limit of size** | The number of links is limited by a value that only an administrator sets. **It starts at 200** and is raised only after a measurement at the new size, with the result written down |
| **Above that** | No more lists, until the way of checking is changed by a plan of its own. The checks are not weakened and not switched off |

200 links are enough for the first perfumes. **The whole dataset does not fit under 500 milliseconds after today's measurement:** it has 12,448 uses of notes, and 1,480 perfumes took 0.45 seconds even without any note. That is a known task for later, not a surprise.

## 10. Who may write

The same pattern as DPT-PLAN-018, section 7, **but a role of its own.** The role for names has no right on note tables, and a test for it (T18-19). That stays.

| Part | Rights |
|---|---|
| **Internal role** `dpt_intake_notes`, nobody can log in with it | Only in the one fixed private area |
| – may read | What section 4 and 5 check: perfumes, brands, the evidence of names, its own tables |
| – may add | Rows of sections 4 and 5. Entities only of the kind `note` |
| – may change | Name and state of notes; selections **only** of note names, note aliases and `notes.*` of perfumes; the end mark **only of permissions that this role has created** |
| – may remove | Those selections, `note_aliases`, `perfume_notes`. Nothing else |
| – may not | Change a perfume, a brand, their selections or their permissions; read users; write the limit, the sources behind words or the retention decision |
| **Four functions** | `store_words`, `store_notes`, `take_back_notes`, `end_right` |
| **A second operator login** | May call these four, has no right on any table. One person may have both logins; each can do only its own part |

Membership in `dpt_curator` as a mark without rights, the forbidden ways, and the two security reviews by somebody else are as in DPT-PLAN-018, section 7. **New for the security reviewer:** this role can **remove** rows, which the role for names cannot; and the added rule for the website's login (D6).

**A difference from M5 of the packet, named openly:** M5 asks for a writer that is no administrator. Today that would be a login with the role `dpt_writer`, which may do much more than this. As for names, this plan gives less.

## 11. When may it be built, and when used?

The merged map asks for U01, U02, U03 and DATA-01 to DATA-05 before U04. MC-1 is an exception for names and brands **only** and says that M5 and U04-MN keep every condition. So today the answer is: no building before the first real claims and identities are accepted.

### Proposed change of the map, MC-4

A separate question to the Owner (P26-2). The rest of this plan does not depend on it. It follows the same thought as MC-1: code with invented rows, and use with real rows, are two steps. **It is an exception, not an explanation.** (MC-3 is the proposal of DPT-PLAN-030.)

| Requirement in force | **Build** U04-MN: code, tests, invented rows, throw-away database | **Use** it: the first real word or list |
|---|---|---|
| **U04-NB** | Built, accepted, on `main` | In use, with this perfume stored |
| **U01** | Contract accepted, as MC-1 asks | The note claims of this record are `ACCEPT` |
| **U02** | Both contracts in force (they are) | The perfume's identity is `ACCEPT`; a vocabulary with the needed words; the form `U02-MN-1` |
| **U03** | Stage D accepted | Stage O, complete |
| **DATA-01, DATA-04** | Answered (today: PENDING). If DATA-04 is answered in another way than recommended, sections 5 and 8 are checked again | The same |
| **DATA-02, 03, 05** | Accepted as a design (they are) | Fulfilled and shown for this record |
| **M5** | In scope, for notes and their aliases, with authority (10), provenance (4, 5), rollback (one step or none; 7) | The same |
| **Security** | Independent review of section 10 before the start, of the finished migration before acceptance | Review of the live state |
| **Permission** | None. Invented rows only | For the vocabulary, for every record behind a word, and for the list, each to store and to show. **P18-6a answered for words and lists** |
| **Task** | This plan merged; an exact task from the Owner | The Owner authorizes this intake by name |

**What MC-4 does not change:** U04 is finished only when both parts are. U05, U08 and U10 keep their conditions. The 43 proposals, the 44 records on hold and Khamrah stay untouched. Without MC-4 the strict reading stays.

**Proposed ID for building:** `IMP-DB-04` (02 and 03 are proposed for U04-NB and U05-NB). New migration, next free number; `database/intake/` from U04-NB is extended; the checker and `normalize` are used as they are. `database/scento_etl.py` is **not** used for writing, for the reasons in DPT-PLAN-018, section 9.

## 12. What was tried: nothing yet

**This revision was written from reading.** It rests on the trials of DPT-PLAN-022 (T1 to T12, 48 cases) and DPT-PLAN-018 (141 cases), both by the author, with invented rows, and no acceptance evidence. D1 to D8, the added rule of D6, the order of the steps in section 4 and the time of `store_words` with a few hundred entries **were not tried,** because no throw-away database was available on that day. The trial follows before this plan is called final; a result that differs changes the text.

## 13. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P26-1 to P26-3 answered, one receipt, the Owner's merge.

For the program, all **SPECIFIED, NOT RUN:**

| Test | Shows | From |
|---|---|---|
| T26-01 | Version 1, then 2: new, changed and unchanged entries; unchanged ones get no new record; one wrong entry: no row of the whole version | – |
| T26-02 | The function refuses, **with the checker left out:** a wrong version before, a number used again, a word twice, a missing second person, an ended permission, an unknown source | – |
| T26-03 | The comparison of words on the real database, with its version and setting; with the setting `C` the test fails | T22-05 |
| T26-04 | Renamed, joined, withdrawn, brought back; a joined word can be used in a list afterwards (D1); a change that would break a stored list is refused | T22-09 |
| T26-05 | L1 to L10 and each row of section 5 broken once: refused, and the row counts of all tables are the same as before | T22-08 |
| T26-06 | Two kept lists: a missing comparison or an open word stops the notes; the name stays visible; no row in `data_conflicts` | T22-15 |
| T26-07 | The permission of the list ends, by `end_right` and by date: the notes go, name and brand stay, **and names can still be stored and taken back afterwards** | T22-11 |
| T26-08 | The permission behind the word shown, an alias, a proof, and of the vocabulary ends, each alone, both ways: the right layers go, no list gets shorter, other perfumes stay | T22-13 |
| T26-09 | A word that may be stored and not shown is never shown | T22-14 |
| T26-10 | Two groups, two permissions in one: one ends, the word stays; all of one group end, the word goes | V2 |
| T26-11 | A new identity decision hides the notes; a renewed permission of the name does not | – |
| T26-12 | N1 to N7, each broken once | T22-10 |
| T26-13 | The limit of size refuses; 20 small writes at the allowed size stay under 500 milliseconds while a reader is served; time of `store_words` with 420 entries | T22-12 |
| T26-14 | The internal role and the operator login can do nothing outside section 10: each right once, above all the selections and permissions of names | – |
| T26-15 | The role for names still has no right on note tables | T18-19 |
| T26-16 | The website's login sees no note value, also with a right on the schema given in the test; no login has an old reading role | D5, D6 |
| T26-17 | The log: one entry at each touched perfume, none at others; the mark and the final check of DPT-PLAN-019 notice each operation | D7 |
| T26-18 | An error in the middle, two writes at the same time, a wrong transaction mode: all or nothing | – |
| T26-19 | A source that is not invented is refused without the retention decision for notes | 7 |
| T26-20 | No value in a message; existing tests and U03-T46 pass with the new migration | – |
| T26-21 | **The tests notice a missing rule:** each rule of sections 4, 5 and 8 is switched off once, and at least one test fails | – |

## 14. Questions

**To the planning reviewer**

| No. | Question |
|---|---|
| Q26-1 | Does the plan fulfil every duty that DPT-PLAN-022, sections 4, 5 and 7, gives to U04-MN, without changing that contract? |
| Q26-2 | Are D1 to D8 answered so that a problem with notes can never hide a name, and never shorten a list? |
| Q26-3 | Is the rule N1 to N7 complete enough for the later reading contract? |
| Q26-4 | Are the limits honest: one source only (6), 200 links and 500 milliseconds (9), N7? |
| Q26-5 | Does MC-4 name every requirement that is in force? |

**To the Owner, after the review**

| No. | Question | Recommendation |
|---|---|---|
| **P26-1** | Is this the plan for storing notes? | Yes, if the reviewer accepts it |
| **P26-2** | MC-4: may the code be built and tested with invented words before the first real perfume is checked? | Yes. Real words still need everything in the last column |
| **P26-3** | Is **one** named person enough to decide the list of a perfume, if only one list is kept and every word is accepted? With two or more kept lists, always two | Yes. With one list there is nothing to choose, and the words have been checked before. Otherwise every list needs two people |

## 15. Not decided

Who fills the vocabulary; the rights for words and lists; P18-6a; DATA-01; DATA-04; a list from a second source; Thai words; a place for a second credit in READ-1; the reading contract for notes; a faster way of checking for the whole dataset; what matching does with any of it.

## 16. Revisions

| Revision | Change |
|---|---|
| **r1** | First text, 2027-01-02 |
