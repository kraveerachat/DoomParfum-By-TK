---
id: DPT-PLAN-018-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-25
revision: r3
tags: [doomparfum, planning, database, storage, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Storage contract for the name and the brand of a perfume (U04, first part)

**Planning only, revision 3.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-018_U04_Storage_Contract]]. Nothing here is in force before the Owner merges it, and the merge allows no real perfume to be stored. What changed since revision 2: section 14.

## 1. Goal

**A checked perfume name and its brand can be written into the database in one safe step, and every stored value leads back to its source, its reviewers and its permission.** Nothing writes such rows today, except an old import tool that must not be used for this (section 9).

| Included | Not included |
|---|---|
| Brand name; perfume name; the link from perfume to brand | Edition, concentration, year, notes, images |
| The source record and the permission belonging to them | Any other field, any list, matching |
| Taking a record back, and withdrawing a permission | Reading for the website (U05), sign-in (U03) |
| Operations M1 to M4 of [[Post_PR30_Canonical_Field_Review_Packet]], for these fields only | M5 (note lists): section 8. Conflicts and records on hold: refused |

The two parts of U04 are called **U04-NB** (names and brands, this plan) and **U04-MN** (materials and notes, no plan yet).

## 2. Who does what

| Decision | Where it is made | U04 |
|---|---|---|
| The source says this value | U01, claim by claim | Reads the result. Never decides it |
| This record is this real product | U02, one form for each record | Reads the result. Never decides it |
| The value may be stored, and may be shown | The Owner, for each field | Reads the result. Never decides it |
| **Write it, or refuse** | **U04** | One step: all rows, or none |
| Show it to a user, at this moment | U05, at each request | Gives U05 the rule of section 6. **A stored and approved record is not thereby a record that may be shown** |

**The database records evidence. It does not certify that a person decided.** Three different things are checked in three places:

| Checked by | What |
|---|---|
| **The command**, from the signed records themselves | It reads the U01, U02 and permission records and the evidence sheet (section 3a), calculates their SHA-256, and takes each value and each link between them from there. Nothing of it is typed in, **and a missing link is never filled in.** A record that is not in its fixed form is refused |
| **The database function**, from the file and the stored rows | Everything in section 5: the parts belong together and to this record, they are complete, and they are valid now |
| **Nobody automatically** | That the named person really decided and really checked. That is shown only by comparing the signed records with the numbers and hashes in the database. The independent reviewer of the real intake does this |

## 3. The input: one file for one record

Format `dpt.intake.v3`. **Exactly these parts;** a missing or an additional one is refused.

| Part | Content |
|---|---|
| `format`, `kind` | `dpt.intake.v3`; `brand` or `perfume` |
| `name` | The accepted value, letter for letter |
| `brand_key` | For a perfume: the source key of its brand. For a brand: empty |
| `source` | Name, address and publisher of the dataset |
| `record` | Source key, row, revision of the dataset, SHA-256 and address of the source file, permission number, **time of retrieval of that file** |
| `claims` | **One entry for each claim:** claim number, field, state, accepted value; number, SHA-256 and time of its U01 review record; and the source key, row, revision and file SHA-256 that this review was about |
| `identity` | Number and SHA-256 of the U02 form, form version `U02-NB-1`, policy revision, source key and row, claim numbers, result, conflicts, which decision it replaces; who decided and who checked, both times, same result |
| `sheet` | Number and SHA-256 of the evidence sheet of section 3a, and every line of it |
| `rights` | Number and SHA-256 of the permission record; the source key, revision and file SHA-256 it was given for; **for each field: store, show;** proof, licence and its address, credit, time of the check, end date or none, who decided |

**The claims that must be there, no more and no fewer:**

| Kind | Field and pilot claim of `afnan` and `afnan-9-am` |
|---|---|
| Brand | `id` 027, `name` 028 |
| Perfume | `id` 001, `name` 002, `house_id` 003, `house` 004, and `concentration` 006 |

These are conditions 1 and 2 of section 7 of the U02 policy. `concentration` is needed as evidence for the identity and is **not** stored as a value. If the source row has no concentration, the file and the form must both say so; a silent gap is refused.

**The permissions that must be there:**

| Field | Store | Show |
|---|---|---|
| Name of the brand; name of the perfume; link from perfume to brand | allowed | allowed |
| Source keys | allowed | not needed. They are never shown |

The command builds this file from the decision records and shows it **before** it writes. The file holds private evidence and stays outside the public repository.

**One dependency on another text.** The review record of U01 is not fixed yet. It has to give the entries of `claims`; if it does not, this section is corrected before building.

### 3a. The evidence sheet: what a U02 decision was about

**The gap (finding E-R2-01).** The form `U02-NB-1` names the source key, the row and the **numbers** of the claims. It names no dataset revision, no source file and no version of a claim review. Its line `POLICY REVISION` is the revision of the policy, not of the dataset. A claim keeps its number when it is reviewed again. **So the form alone does not show which evidence the two people had in front of them.** A decision about revision 1 of the dataset could be stored with claims about revision 2.

**The answer: one signed companion record for each U02 decision.** Policy r4 and its form stay exactly as accepted.

```text
SHEET VERSION:       NB-EV-1            NUMBER: <used once>
U02 DECISION:        <number, and SHA-256 of the complete form>
SOURCE:              <name and address of the dataset>
SOURCE KEY AND ROW:
DATASET REVISION:    <as the source names it; not the policy revision>
SOURCE FILE:         <SHA-256>
CLAIM REVIEWS:       <for each claim of this record: number, field, and number and SHA-256 of its U01 review record>
BRAND:               <only for a perfume: number and SHA-256 of the brand's U02 decision, and of the brand's sheet>
STATEMENT:           The decision was made on exactly this evidence.
DECIDED BY:          <the person of the form>
CHECKED BY:          <the second person of the form>
SIGNED BY BOTH, TIME:
```

| Point | Rule |
|---|---|
| **Who** | The two people of the form, both. Not the person who starts the command, and not the command |
| **When** | After the form is complete, because the sheet names its SHA-256; before the file of section 3 is built |
| **How often** | One sheet for one decision. It is never changed. A wrong line, another file or a new review of a claim needs a **new U02 decision** with a new sheet |
| **No sheet, or one of the two cannot confirm it** | The identity stays what U02 made it. **U04 refuses it.** Nobody derives the link later from dates, file names or other records; the record is decided again |
| **Brand of a perfume** | The perfume's form lists the claims of its house by number (027 and 028). Their versions are in the **brand's** sheet, and the perfume's sheet names that one by SHA-256. The brand may have been decided on another dataset revision; its own sheet says which |
| **Where the rule belongs** | It is a condition of U04 for its input. It adds no condition to a U02 result and is no new version of the U02 form. If that form ever gets these lines, by its own review and acceptance, a revision of this plan can drop the sheet |

The sheet accepts nothing and grants no right.

## 4. One write

| Step | Table | Rule |
|---|---|---|
| 1. Lock, then check the file | – | The write lock comes first, so that two writes cannot check at the same time. Section 5. Nothing is written if one point fails |
| 2. Source | `sources` | The one source that is set for this area |
| 3. Permission | `rights_assessments` | One new row for each record; its `scope` names record, revision, permission number and fields. Storing and showing `allowed`; the five other uses `unknown` |
| 4. Source record | `source_records` | Key: `<kind>:<source key>#p<permission number>`. Never changed later (DB-4) |
| 5. Brand of a perfume | `brands` | Approved, with a permission that is valid now, and with the identity decision and the sheet that the perfume's evidence sheet names. Found by its source key **in the same source, never by its name** |
| 6. Entity | `entities`, `brands` or `perfumes` | Section 4a. A new entity gets a random ID. The short name (`slug`) is that ID (DB-10) |
| 7. Link to the source | `entity_source_links` | |
| 8. Evidence | New table, rows are only added | One row for each write: number and SHA-256 of the identity form, of its evidence sheet, of the brand's decision, of the permission and of each claim's review record; which decision was replaced; SHA-256 of the file; the real login; the time. No value of `concentration` |
| 9. What the source says | `source_observations` | Field `name`; for a perfume also `brand_id`, our own ID with the rule `house-key-to-brand-v1` (DB-3). Each names its claim number |
| 10. Selection | `canonical_selections` | The person who decided, the real time; in the reason the numbers of step 8 (DB-7) |
| 11. Approve | `brands` or `perfumes` | State `approved`. `matching_eligible` stays false |
| 12. Log | `audit_events` | The database logs each selection; the function logs the approval with the name of the real login |

Edition, concentration and year stay empty. **Empty means "not stored in this version". It never means "none" or "the source has none"** (section 8, DATA-04).

### 4a. Which entity a record belongs to

**A source key has a meaning only inside its source.** An entity is found by three things together: source, kind (`brand` or `perfume`) and source key. The same key in another source is another record. A name is never used to find one.

| Case | Entity | What is needed | History |
|---|---|---|---|
| First record of this source, kind and key | New random ID | Everything in section 3 | – |
| Same name, other key | Another entity. Never merged | The same | – |
| Same key in another source | Another entity. This first part allows **one** source, so it is refused. Joining two sources is a decision that does not exist yet | A plan of its own | – |
| **New permission,** nothing else changed | The same ID | The next permission number. Identity decision, evidence sheet, claims, name, row, revision and file must be exactly those stored | New permission, source record and evidence row. Old ones stay |
| **New revision of the dataset,** or another file, row or name | The same ID | New claim reviews for that revision, and a new identity decision, with its own evidence sheet, that names the one it replaces and is later | Old and new values stay as observations; the selection names the new one |
| **The key now stands for another real product or house** | **None. Refused** | U02 must say OPEN or REJECT for it. A person looks at it; the old record is reopened if it is in doubt. A later task may give the new product an entity; this plan has no way to do it | Nothing changes |
| The perfume now belongs to another brand | **None. Refused** | The same | Nothing changes |
| A reopened record | The same ID | A **new** identity decision. A new permission alone is not enough | All decisions stay in the evidence table |

**A limit:** the database sees another key, brand, name or decision number. It cannot see that an unchanged key and name now mean another real product. That is the question U02 answers for each new revision.

## 5. What is refused

Always with one fixed reason, without a value from the file in the message, and with no row written. **Incomplete, inconsistent and mismatched evidence all count as a refusal; there is no warning and no partial write.**

| Group | Refused |
|---|---|
| **Form** | A missing or additional part; another format or form version; a source key with unexpected characters; a time that is no time |
| **Claims** | One that is missing, additional or there twice; a state other than `ACCEPT`; one that was reviewed for another key, row, revision or file; an accepted value that differs from the name, key or brand key that is written; a house name that differs from the stored brand; no number or no SHA-256 of the review record; a review later than the identity decision |
| **Identity** | A result other than `ACCEPT`; the checker came to another result; one person for both roles, or a missing name; an open conflict in the form or in the database; a form for another record, or with other claims than those of this file and, for a perfume, of its brand; a decision number that another record already used; a new decision that does not name the one it replaces, or is not later |
| **Evidence sheet** | Missing; another sheet version; no number or no SHA-256; made for another decision, or for another text of the same decision; another source, key, row, dataset revision or source file than the record; a claim review that is missing, additional, there twice, or **another version than the one in the file**; signed by other people than the form; signed before the decision; a sheet number that another decision used; another sheet for a decision that is stored already |
| **Permission** | One for another record, revision or file; a field that is missing; a name or brand link that may be stored but not shown (DB-1); no licence, licence address, credit or proof; one that has ended; a number that is skipped or already used |
| **Brand of a perfume** | Missing, not approved, without a valid permission now; another decision, or another sheet of it, than the ones the perfume's evidence sheet names; a perfume decided earlier than that decision |
| **Time** | Any time of retrieval, check, decision or signature that lies in the future |
| **Retention** | Every source that is not an invented one, until the decision of section 6a is recorded |

## 6. Taking something back, and what U05 must check

**The operations of this plan delete nothing.** They add rows, or mark a state or an end. **That is no decision that rows are kept for ever:** section 6a.

| Case | Operation | Effect |
|---|---|---|
| **The identity is in doubt** | `reopen`, with a reason | State goes back to `draft`. For a brand, an entry is also written to the log of each linked perfume |
| **The permission is withdrawn** | `withdraw_right`, with a reason | All permissions of this record are marked as ended. For a brand, the linked perfumes get a log entry too |
| **The permission has reached its end date** | None needed | The same effect, from the date alone |
| **A name was wrong** | `reopen`, then a new decision | New observation and new selection. The old name stays in the history |

**`draft` is a mark and gives no protection.** Today's reading rule of the database hides a value whose permission has ended. It does **not** hide a private record in state `draft` (DB-6), and it does **not** look at the brand of a perfume. The trial shows both. The protection has to come from the reading side:

**Rule for U05. A perfume may be shown only if all of this is true at the moment of the request:**

1. The perfume **and its brand** are `approved`.
2. Name, link and brand name are selected, and each selected value comes from the newest evidence row of its record.
3. The permission of each of these values allows storing and showing, is not withdrawn and has not ended.
4. **The brand's identity decision is still the one with which the perfume was decided.** If the brand was decided again, its perfumes stay hidden until each has a new decision.
5. Neither record has an open conflict.

If one point fails, U05 answers as if the record did not exist. A renewed permission of the brand, with an unchanged decision, makes the perfumes visible again without a new decision.

This rule is a requirement on the later U05 contract. **This plan neither builds nor accepts U05.** Until U05 has it, nothing may be shown from these tables. If something has to disappear at once, withdraw the permission.

### 6a. What happens to stored rows after a permission ends

**Open. It is a decision of the Owner, and the first real row needs it.** No real intake may rely on this plan before it is made. The answer has to say, for a permission that ended and for one that was withdrawn:

- whether the rows, the source file and backups must be deleted, may be kept hidden, or must be kept, and for how long;
- on which basis: the licence, a promise, or a rule of law;
- who does it, and how it is recorded.

**Not every answer fits today's database.** Observations, source records and permissions cannot be deleted there by design. If the answer is "delete", a deletion with its own plan and review has to exist **before** the first real row.

**Technical stop:** the function refuses every source or file whose address does not end in `.invalid`, a name that is reserved for examples, until an administrator has entered number and SHA-256 of this decision. This stop is not a permission. Everything in section 8 is needed too.

## 7. Who may write

The database user of the website reads and never writes. Writing needs a second way, and that is the part with the highest risk. Proposed is way A of DB-2, **narrower than before:**

| Part | Rights |
|---|---|
| **Internal role** `dpt_intake`. Nobody can log in with it | May add rows in the ten tables and the evidence table of section 4, **only in one fixed private area.** May change only: the state of a brand or perfume, a selection, and the end mark of a permission. May read open conflicts of this area. Cannot change a name or an evidence row, cannot delete, cannot read users |
| **Three functions**: `store`, `reopen`, `withdraw_right` | They run with the internal role. The only way in |
| **Operator login**, one, for the person who starts the command | May call these three functions. **No right on any table,** cannot read the catalogue, cannot take on another role |
| **The fixed area** | One row in a table that only an administrator can set: area, source, and the decision of section 6a |

**One point for the security reviewer.** The database accepts another person's name as reviewer only if the login is a member of `dpt_curator`. The operator login therefore is a member, but without inheriting its rights and without being able to switch to it (PostgreSQL 16: `INHERIT FALSE, SET FALSE`). So the membership is a mark and gives no access. In the trial the login could neither read nor write a table directly.

**A deviation from the packet.** The operations M1 to M4 name a login with the rights of `dpt_writer`. This plan gives less: no such login, only the three functions. The planning review does not cover whether that is safe.

**Not allowed:** writing as administrator; giving the website's login any of this; `dpt_writer` for the operator; a function that takes a table name, a field name or SQL.

**Two security reviews by somebody who did not write the section or the code, both open:** of this section before building starts, and of the finished migration with own runs before building is accepted. U03-T46 has to be repeated after each migration: the U03 login must not be able to use anything new. If the list changes, for example by the row type of the new tables, that change is reviewed too.

## 8. When may it be built, and when may it be used?

### What is in force today

The merged map ([[Post_PR30_Dependency_and_Gate_Map]]) puts U01, U02 and U03, and DATA-01 to DATA-05, before U04. The accepted register ([[Post_PR30_Owner_Decision_Register]], section 15.7) asks for accepted **contracts** of U01, U02 and U03, the operations M1 to M5 with their authority, provenance and rollback, and an exact task of its own from the Owner. **Neither says whether the code may be built with invented rows before the first real perfume has passed U01 and U02.** Read strictly, the answer is no.

### Proposed change of the map, MC-1

**A separate question to the Owner (P18-2). The rest of this plan does not depend on it, and the merge of this plan does not answer it.** MC-1 is a **limited exception,** for U04-NB only, to the merged map and to the requirements for U04 in the accepted register. It is not a reading of them. If the Owner accepts it, the decision is recorded with these words in the Decision Log and in a new revision of the register, before building starts.

It follows the Owner's direction of 2026-12-25 to separate development from operation. It adds a first part of U04 and says for **each** requirement in force how that part stands to it. A requirement that is not in this table applies in full.

| Requirement in force | **Build** U04-NB: code and tests, invented rows, throw-away database | **Use** U04-NB: the first real row |
|---|---|---|
| **U01** | The U01 contract is accepted. That needs the Owner's answers to DATA-01 and DATA-04, a named human reviewer and the fixed form of the review record | The needed claims of this record are `ACCEPT`, one by one |
| **U02** | The contract of U02-NB is accepted (Owner, 2026-12-25) and on `main`. **Limited:** U02-MN is not needed, because this part writes no material and no note | The identity of this brand and of this perfume is `ACCEPT`, each by two named people and with its evidence sheet. The other pilot records are not needed |
| **U03** | **Stage D is accepted, with the independent review it asks for,** including the answer about the window rule (AS-2b), if the amendment about two stages is merged. Otherwise U03 as a whole | **Stage O**, complete |
| **DATA-01** | Answered (today: UNANSWERED) | The same |
| **DATA-02, 03, 05** | Accepted as a design (they are) | Fulfilled and shown for this record |
| **DATA-04** | **Answered (today: UNANSWERED).** Its reading of missing values applies, see below | The same |
| **M1 to M4** | In scope, for `name` and `brand_id` only, with authority (section 7), provenance (3 and 4) and rollback (one step or none; 6) | The same |
| **M5** | **Reviewed limit of scope, not a waiver.** M5 writes `perfume_notes` and `note_aliases`. This part has no right on either table and a test for it. M5 stays required for U04-MN, unchanged | The same |
| **Security** | Independent review of section 7 before the start; of the finished migration before acceptance | Independent review of the live state, with stage O |
| **Permission** | None. Invented rows only | To store and to show, for each field, for this record. **Section 6a is decided** |
| **Task** | This plan is merged; the Owner gives an exact task of its own | U04-NB is accepted; the Owner authorizes this intake by name |

**DATA-04 in this part.** The proposed answer says: missing is unknown, not zero, not false and not "known to be empty". The plan keeps to it although it writes no missing value:

- No row says that a value is missing or that there is none. Only values with an accepted claim are written.
- An empty column for edition, concentration or year gives no information about the perfume. U05 may not turn it into "none" or "not recorded". Which words are shown is decided in U05, with DATA-04.
- The claims for the year stay `UNKNOWN`. Nothing here closes them.
- `matching_eligible` stays false. No record becomes complete.

If the Owner answers DATA-04 in another way, this section is checked again before building.

**What MC-1 does not change:**

- **U04-NB is not U04.** U04 is finished only when U04-MN is finished too, with M5. Units that need U04 (U05, U08, U10) keep that condition. If U05 is to start after U04-NB alone, that is another change of the map, with its own review and merge.
- Materials, notes, note lists, conflicts, records on hold and all later units keep every condition they have.
- A real row needs everything in the third column. Code that works with invented rows is no evidence for it.
- Without MC-1 the strict reading stays.

## 9. The building task

Proposed ID **IMP-DB-02**, to be checked when it is assigned. One branch, one PR.

| Part | Content |
|---|---|
| New migration, next free number after U03's `009` | Internal role, area table, evidence table, rules, three functions. It changes no existing table, rule or function |
| `database/intake/` | Command: read the decision records and the evidence sheets, build the file, show it, write it, take it back. Uses the operator login only. An empty form for the evidence sheet |
| Tests | Section 10, on a throw-away database, with invented rows |

**Look first at what exists:** the check of the local database address and the migration run in `database/local.py`. **Not reused:** `database/scento_etl.py`, because it writes the time of the import as the time of retrieval, permission and review.

**No real login, password or live database is part of it.** They belong to U03 stage O.

## 10. Accepted when

"Yes" means: seen in the author's trial with a sketch. It is not a pass.

| No. | Must be shown | Trial |
|---|---|---|
| T18-01 | Brand, then perfume: stored, approved, linked; edition, concentration, year empty; no row for a missing value; not eligible for matching | Yes |
| T18-02 | Perfume before its brand: refused, no row | Yes |
| T18-03 | **Each** point of section 5: refused with its fixed reason, the row counts of all tables are the same before and after, no value in the message | In part: 95 refusals from all groups. Not tried: an open conflict row in the database, a missing name, a missing proof, a permission check in the future |
| T18-04 | An error in the middle of a write leaves no row | Yes, at the last step |
| T18-05 | Two identical files at the same time: stored once, the second refused with a fixed reason | Yes |
| T18-06 | Same name, different key: two records | Yes |
| T18-07 | Operator login: no table can be read or written, no role can be taken on, only three functions | Yes |
| T18-08 | Internal role: cannot write into the public or into another private area, cannot change a name, a permission answer, an observation or an evidence row, cannot delete | Yes |
| T18-09 | The reading login cannot write and cannot call the functions; another user sees nothing | Yes |
| T18-10 | Evidence row, selection and log hold the numbers and hashes of step 8 and the real login | In part: the evidence row. Selection and log were looked at in the trial of revision 1 only |
| T18-11 | Each row of section 4a: the right entity or a refusal; nothing deleted; old values and decisions still there | Yes, as far as the database can see it. Whether a key stands for another real product is decided by people. A second source is refused |
| T18-12 | A permission that reaches its end date hides the value without any operation | Yes |
| T18-13 | Wrong transaction mode: refused | Yes |
| T18-14 | **The command** calculates the SHA-256 of the U02 form, the evidence sheet, each claim review, the permission record and the source file itself, and takes every value and link from them. It refuses: a changed record; one not in its fixed form; a form without its sheet; a sheet with a line that does not match the records or the file that were read. It says which line is missing or different, without its value, and fills in nothing | No |
| T18-15 | No secret and no private value in output or error text | In part: error texts of the refusals only |
| T18-16 | The existing database tests pass unchanged with the new migration, and U03-T46 is repeated | No |
| T18-17 | The rule of section 6 for U05: perfume or brand reopened, permission of either withdrawn or ended, brand decided again: not eligible each time. Renewed or decided again: eligible as described | In part. Not tried: permission of the perfume withdrawn, permission of the brand ended by its date |
| T18-18 | A source or file that is not invented is refused without the decision of section 6a | Yes |
| T18-19 | No right on, and no change in, `perfume_notes` and `note_aliases` | Yes |
| T18-20 | **The tests notice a missing rule:** each rule of section 5 is switched off once, and at least one test fails | In part: the nine rules of the evidence sheet, one by one; ten others in two groups, with revision 2 |
| T18-21 | **Decision and evidence belong together.** A decision about one dataset revision, source file or version of a claim review cannot be stored with another one, also when record, claims and permission agree with each other. Each line of the evidence sheet is wrong once, and refused | Yes |

Also: an independent functional review, and the two security reviews of section 7.

## 11. The trial behind this plan

**Author's trial on 2026-12-25. It is no acceptance evidence and no independent review.** The sketch of revision 2 with the evidence sheet added, and 141 cases with invented rows (the 108 of revision 2 and 33 new ones), in a new PostgreSQL 16.15 without network, removed afterwards. **141 of 141 gave the expected result,** once with migrations 001 to 008 and once with U03's `009` in addition (SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d`, not merged). Two of the 141 confirm a gap of today's reading rule and not a success (section 6).

**The case of finding E-R2-01,** a decision about revision 1 with record, claims and permission of revision 2: refused. With the rule for the record switched off it **was stored,** so the gap was real.

**Do the cases notice a missing rule?** Each of the nine rules of the evidence sheet was switched off alone. Each time the cases for that rule failed. In revision 2, ten other rules were switched off in two groups of five, and 23 and 16 cases failed. That shows it for the groups, not for each of the ten.

The sketch simplifies: it always asks for a concentration, it does not read decision records or sheets (T18-14), and it knows one source. **It checks that the lines agree with each other. It cannot see whether two people really signed.** No existing database was opened.

The sketch is not part of this PR and is not to be copied without review. Its files are kept on the author's computer: `r3/010_sketch.sql` `0986def67dbe0f9d49aa70cad95accb816b1541517af12801ab2e234cbb02c68`, `r3/011_disposable_login.sql` `8eccdc2da373f4e3dcfcb43123ba0f4fd395e38364acf43ffd0c5cd1f1711f2a`, `r3/run.py` `20acdf64ea155f1ede3b37c69170bbdde193076130db4f6fe83a45f098ac0441`, `r3/probe_gap.py` `e01817fcc69ce16218c01dc2bcda166539c4e0afed4c25044d5ce00fdd9daf15`. The trials of revisions 1 and 2 (51 and 108 cases) are named in those revisions.

## 12. Questions

**For the planning reviewer.** Only the correction of E-R2-01. Q18-2a, Q18-2b and Q18-5 are satisfied, Q18-3 and Q18-4 (MC-1) accepted as planning; they are not asked again.

| No. | Finding | Question |
|---|---|---|
| Q18-1 | E-R2-01 | Do section 3a, the group "Evidence sheet" of section 5 and the tests T18-14 and T18-21 tie the U02 decision to exactly the record, the dataset revision, the source file and the versions of the claim reviews, with every gap a refusal and no link filled in by anybody else? |

**For the security reviewer:** is section 7 narrow enough, above all the membership in `dpt_curator` as a mark, the deviation from `dpt_writer`, and the two new tables?

**For the Owner, after the review:** P18-1, accept this contract? P18-2, accept MC-1 as the limited exception of section 8, yes or no? **Later, before the first real row:** permission to store and to show for each field, and the decision of section 6a.

## 13. What it waits for

- **The confirmation of the one correction** in this revision (Q18-1).
- **The merge of [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50).** The Owner accepted U02-NB, policy r4, on 2026-12-25. It is in force when #50 is on `main`. This plan is merged after it, because otherwise it would refer to a text that is not in force.
- **The Owner's answers** to P18-1 and P18-2.
- **Building** waits for section 8.

## 14. Revisions

| Revision | Commit, SHA-256 | Result |
|---|---|---|
| r1 | `c5182056450c344b0d37d9331490a6c92238ed82`, `d4c479748b52eb159ec11a67d29ff22047657b371cb351fa5b0dc90e1aae4da5` | Planning review by ChatGPT, 2026-12-25: `CHANGES REQUIRED`, E-01 to E-04. Q18-3 `ACCEPT` |
| r2 | `d22a561b2d3618e627066181b715105b54b10db5`, `5e63660fecfb7bb8acf85f3a9155b52d638b3bb141b58f519d0b07e0a369a4b8` | Second look by ChatGPT, 2026-12-25: `CHANGES REQUIRED`, only for **E-R2-01**, HIGH, the rest of E-01. E-02, E-03 and E-04 closed; MC-1 `ACCEPT AS PLANNING` |
| r3 | This text | **Not reviewed** |

**Revision 3 changes only this:**

| Point | Changed in r3 |
|---|---|
| **E-R2-01** | New section 3a, the evidence sheet. Because of it: section 2 (the command); 3, format `v3` and the part `sheet`, which now also carries the brand's decision; 4, steps 5 and 8; 4a, two rows; 5, the new group and three words elsewhere; 9, the command; T18-03, T18-14, T18-20, T18-21; 11 |
| Remark of the reviewer on MC-1 | Section 8: it is named as a limited exception with a decision of its own. **Its table keeps every condition;** the evidence sheet is added to the first real row |
| State | Sections 8 and 13: U02-NB accepted by the Owner |

**Not changed:** the rule for U05 (6), retention (6a), who may write (7), the conditions of section 8, the limits of the trial.

**Changed in revision 2:**

| Finding | Severity | Changed in r2 |
|---|---|---|
| E-01 | HIGH | Section 2 (who checks what); 3 (one entry for each claim, permission for each field); 4, step 8; 5, by groups; T18-03, T18-14, T18-20 |
| E-02 | MEDIUM | Section 4a; 5, brand of a perfume; 6, rule for U05; T18-11, T18-17 |
| E-03 | HIGH | Section 8, whole table; DATA-04; limits; T18-19. Revision 1 said that DATA-04 is not needed. **That was wrong** |
| E-04 | MEDIUM | Section 6, first sentences; 6a; T18-18 |
| Author | – | The write lock comes before the first check; the first security review of section 7 comes before building starts |
