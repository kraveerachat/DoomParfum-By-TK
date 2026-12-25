---
id: DPT-PLAN-018-PLAN
project: DoomParfum By TK
type: planning_proposal
status: proposed
owner: human-owner
updated: 2026-12-25
revision: r1
tags: [doomparfum, planning, database, storage, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Storage contract for the name and the brand of a perfume (U04, first part)

**Planning only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-018_U04_Storage_Contract]]. Nothing here is in force before the Owner merges it, and the merge allows no real perfume to be stored.

## 1. Goal

**A checked perfume name and its brand can be written into the database in one safe step, and every stored value leads back to its source, its reviewers and its permission.** Nothing writes such rows today, except an old import tool that must not be used for this (section 9).

| Included | Not included |
|---|---|
| Brand name; perfume name; the link from perfume to brand | Edition, concentration, year, notes, images |
| The source record and the permission belonging to them | Any other field, any list, matching |
| Taking a record back, and withdrawing a permission | Reading for the website (U05), sign-in (U03) |
| Operations M1 to M4 of [[Post_PR30_Canonical_Field_Review_Packet]], for these fields only | M5 (note lists), conflicts, records on hold |

The two parts of U04 are called **U04-NB** (names and brands, this plan) and **U04-MN** (materials and notes, no plan yet).

## 2. Who does what

| Decision | Where it is made | U04 |
|---|---|---|
| The source says this value | U01, claim by claim | Reads the result. Never decides it |
| This record is this real product | U02, one form for each record | Reads the result. Never decides it |
| The value may be stored, and may be shown | The Owner, for each field | Reads the result. Never decides it |
| **Write it, or refuse** | **U04** | One step: all rows, or none |

**The database cannot prove that a person really decided.** It keeps the names, the time, the number and the SHA-256 of the decision, so that anybody can compare them with the signed record.

## 3. The input: one file for one record

Format `dpt.intake.v1`. **Exactly these parts;** a missing or an additional one is refused.

| Part | Content |
|---|---|
| `format`, `kind` | `dpt.intake.v1`; `brand` or `perfume` |
| `name` | The accepted value, letter for letter |
| `brand_key` | For a perfume: the source key of its brand. For a brand: empty |
| `source` | Name, address and publisher of the dataset |
| `record` | Source key, permission number, file SHA-256, file address, row, revision, **time of retrieval of that file** |
| `rights` | Fields covered, proof, licence and its address, credit, answer for storing, answer for showing, time of the check, end date or none, who decided |
| `identity` | Number and SHA-256 of the U02 form, its result, who checked, who decided, when |
| `claims` | Number and state of each claim used |

The command that a person starts builds this file from the three decision records. It calculates the SHA-256 itself and shows the file **before** it writes. The file holds private evidence and stays outside the public repository.

## 4. One write

| Step | Table | Rule |
|---|---|---|
| 1. Check the file | – | Section 5. Nothing is written if one point fails |
| 2. Source | `sources` | Used again if address and publisher are the same |
| 3. Permission | `rights_assessments` | One new row for each record. Storing and showing `allowed`; the five other uses `unknown` |
| 4. Source record | `source_records` | Key: `<kind>:<source key>#p<permission number>`. Never changed later (DB-4) |
| 5. Brand of a perfume | `brands` | Must be there and approved. Found by its source key, **never by its name** |
| 6. Entity | `entities`, `brands` or `perfumes` | New random ID. The short name (`slug`) is that ID (DB-10). A second permission number uses the entity of the first |
| 7. Link to the source | `entity_source_links` | |
| 8. What the source says | `source_observations` | Field `name`; for a perfume also `brand_id`, our own ID with the rule `house-key-to-brand-v1` (DB-3) |
| 9. Selection | `canonical_selections` | The person who decided, the real time; in the reason: number and SHA-256 of the form, who checked, claim numbers (DB-7) |
| 10. Approve | `brands` or `perfumes` | State `approved`. `matching_eligible` stays false |
| 11. Log | `audit_events` | The database logs each selection; the command logs the approval with the name of the real login |

Edition, concentration and year stay empty. **Empty means "not stored", not "the house has none".** The reason stays in the U02 form.

**Step 6 in words:** the same source key always leads to the same record. Two products with the same name and different keys stay two records. Nothing is ever merged.

## 5. What is refused

Always with one fixed reason, and with no row written:

- a claim that is not `ACCEPT`, or no claim; an identity that is not `ACCEPT`
- one person as both checker and decider, or a missing name
- a time in the future (retrieval, permission or decision)
- storing allowed but showing not allowed: the database cannot select such a value (DB-1), and this first part stores nothing that cannot be selected
- no licence, no licence address or no credit
- a permission that has ended
- the same file again; a permission number that is skipped
- a perfume whose brand is missing or not approved
- a source key with unexpected characters

## 6. Taking something back

Nothing is deleted. Old observations, permissions and log entries stay.

| Case | Operation | Effect |
|---|---|---|
| **The identity is in doubt** | `reopen`, with a reason | State goes back to `draft`. A new accepted decision with the next permission number approves it again, with the old ID |
| **The permission is withdrawn** | `withdraw_right`, with a reason | The permission is marked as ended. The value is hidden at the next request; the row stays |
| **The permission has reached its end date** | None needed | The same effect, from the date alone |
| **A name was wrong** | `reopen`, then a new decision | New observation and new selection. The old name stays in the history |

Two limits:

- **`draft` alone does not hide a private record today** (DB-6, seen again in the trial). U05 must return approved records only. Until then `reopen` is a mark, not a protection. If something has to disappear at once, withdraw the permission.
- **Whether a stored value is erased after its permission has ended is not decided here.** Before the first real row, the Owner answers that together with the permission (section 8).

## 7. Who may write

The database user of the website reads and never writes. Writing needs a second way, and that is the part with the highest risk. Proposed is way A of DB-2, **narrower than before:**

| Part | Rights |
|---|---|
| **Internal role** `dpt_intake`. Nobody can log in with it | May add rows in the ten tables of section 4, **only in one fixed private area.** May change only: the state of a brand or perfume, a selection, and the end mark of a permission. Cannot change a name, cannot delete, cannot read users |
| **Three functions**: `store`, `reopen`, `withdraw_right` | They run with the internal role. The only way in |
| **Operator login**, one, for the person who starts the command | May call these three functions. **No right on any table,** cannot read the catalogue, cannot take on another role |
| **The fixed area** | One row in a table that only an administrator can set |

**One point for the security reviewer.** The database accepts another person's name as reviewer only if the login is a member of `dpt_curator`. The operator login therefore is a member, but without inheriting its rights and without being able to switch to it (PostgreSQL 16: `INHERIT FALSE, SET FALSE`). So the membership is a mark and gives no access. In the trial the login could neither read nor write a table directly.

**Not allowed:** writing as administrator; giving the website's login any of this; `dpt_writer` for the operator; a function that takes a table name, a field name or SQL.

A **security review of this section by somebody who did not write it is required** before building is accepted. U03-T46 has to be repeated after each migration: the U03 login must not be able to use anything new. If the list changes, for example by the row type of the area table, that change is reviewed too.

## 8. When may it be built, and when may it be used?

### What is in force today

The merged map ([[Post_PR30_Dependency_and_Gate_Map]]) puts U01, U02 and U03, and DATA-01 to DATA-05, before U04. The accepted register (section 15.7) asks for accepted **contracts** of U01, U02 and U03, the operations M1 to M5, and a task of its own from the Owner. **Neither says whether the code may be built with invented rows before the first real perfume has passed U01 and U02.** Read strictly, the answer is no.

### Proposed change of the map, MC-1

**A separate question to the Owner. The rest of this plan does not depend on it.** It follows the Owner's direction of 2026-12-25 to separate development from operation.

| | **Build:** code and tests, invented rows, throw-away database | **Use:** the first real row |
|---|---|---|
| U01 | Its contract is accepted: DATA-01 answered, a reviewer named, the form of the review record fixed | The claims of this record are accepted, one by one |
| U02 | The policy for names and brands (U02-NB) is accepted. Not the materials and notes | The identity of this record is accepted by two named people |
| U03 | Stage D, if the amendment about two stages is merged. Otherwise U03 as a whole | **Stage O**, complete |
| DATA-02, 03, 05 | Accepted as a design (they are) | Fulfilled for this record |
| DATA-04 (missing values) | **Not needed for U04-NB:** it writes no missing value | The same |
| Permission | None. Invented rows only | To store and to show name and brand. What happens to the row afterwards is answered |
| U04 | This plan is merged; a task of its own is authorized | U04-NB is accepted, with its security review |

**What MC-1 does not change:** no check is dropped, only its place is named. A real row still needs everything. U04-MN, U05 and all later units keep their conditions. U04 as a whole is finished only when U04-MN is finished too. Without MC-1 the strict reading stays.

## 9. The building task

Proposed ID **IMP-DB-02**, to be checked when it is assigned. One branch, one PR.

| Part | Content |
|---|---|
| New migration, next free number after U03's `009` | Internal role, area table, rules, three functions. It changes no existing table, rule or function |
| `database/intake/` | Command: build the file, show it, write it, take it back. Uses the operator login only |
| Tests | Section 10, on a throw-away database, with invented rows |

**Look first at what exists:** the check of the local database address and the migration run in `database/local.py`. **Not reused:** `database/scento_etl.py`, because it writes the time of the import as the time of retrieval, permission and review.

**No real login, password or live database is part of it.** They belong to U03 stage O.

**To be fixed while building:** take the write lock before the first check. In the trial, two identical files at the same moment were stored once, as they should be, but the second one ended with a raw database error and not with a fixed reason.

## 10. Accepted when

| No. | Must be shown | Trial |
|---|---|---|
| T18-01 | Brand, then perfume: stored, approved, linked; edition, concentration, year empty; not eligible for matching | Yes |
| T18-02 | Perfume before its brand: refused, no row | Yes |
| T18-03 | Each point of section 5: refused with its fixed reason, and the row counts of all tables are the same before and after | Yes, 16 cases; a decision time in the future was not tried |
| T18-04 | An error in the middle of a write leaves no row | In part |
| T18-05 | Two identical files at the same time: stored once, the second refused **with a fixed reason** | Stored once; reason missing |
| T18-06 | Same name, different key: two records | Yes |
| T18-07 | Operator login: no table can be read or written, no role can be taken on, only three functions | Yes |
| T18-08 | Internal role: cannot write into the public or into another private area, cannot change a name, a permission answer or an observation, cannot delete | Yes |
| T18-09 | The reading login cannot write and cannot call the functions; another user sees nothing | Yes |
| T18-10 | Each selection holds number and SHA-256 of the form; the log names the real login | Yes |
| T18-11 | `reopen`, new decision, `withdraw_right`, new permission: the ID stays, nothing is deleted | Yes |
| T18-12 | A permission that reaches its end date hides the value without any operation | No |
| T18-13 | Wrong transaction mode: refused | Yes |
| T18-14 | The SHA-256 is calculated from the decision record and not taken from the input | No |
| T18-15 | No secret and no private value in output or error text | No |
| T18-16 | The existing database tests pass unchanged with the new migration, and U03-T46 is repeated | No |

Also: an independent functional review, and the security review of section 7.

## 11. The trial behind this plan

**Author's trial on 2026-12-25. It is no acceptance evidence.** A sketch of section 7 and 51 cases with invented rows, in a new PostgreSQL 16.15 without network, removed afterwards. **51 of 51 gave the expected result**, once with migrations 001 to 008 and once with U03's `009` in addition (SHA-256 `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d`, not merged). One of the 51 confirms a gap and not a success (DB-6, section 6). No existing database was opened.

The sketch is not part of this PR and is not to be copied without review. Its files are kept on the author's computer: `010_sketch.sql` `cefdee15ab79e1952ed3d5a3b3910b05a3ea97343bc5a48bdf1666396734e254`, `run.py` `7e07c0c50519b839dabec374335a36dbb883d173a0b64740c4b29d66661dc7ae`.

## 12. Questions

**For the planning reviewer**

| No. | Question |
|---|---|
| Q18-1 | Can a value reach the catalogue without an accepted claim, an accepted identity and both permissions? |
| Q18-2 | Is anything lost, merged or overwritten that must be kept? |
| Q18-3 | Is it right to refuse "store, but do not show" in this first part? |
| Q18-4 | Does MC-1 only separate building from use, or does it drop a check? |

**For the security reviewer:** is section 7 narrow enough, above all the membership in `dpt_curator` as a mark?

**For the Owner, after the review:** P18-1, accept this contract? P18-2, accept MC-1, yes or no? **Later, before the first real row:** permission to store and to show, and what happens to the row when a permission ends.

## 13. What it waits for

- **The review of this plan** can start now. Section 3 uses the form `U02-NB-1` of policy r4 (DPT-PLAN-015, Draft PR #50, not accepted). If that form changes, section 3 is corrected.
- **The merge of this plan** follows the acceptance of that policy. The author proposes this order, because otherwise the plan would refer to a text that is not in force.
- **Building** waits for section 8.
