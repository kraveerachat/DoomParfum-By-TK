---
id: IMP-VOC-01
project: DoomParfum By TK
type: implementation_task
status: in_review
owner: human-owner
updated: 2027-01-02
planning_pr: 65
tags: [doomparfum, implementation, notes, vocabulary, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-VOC-01: checker for vocabulary files of notes

## Current Task

| Item | Value |
|---|---|
| Type | IMPLEMENTATION. Class B, §3.6 |
| Agent | Claude Code (author) |
| Approved plan | [[DPT-PLAN-022_Notes_and_Materials_Contract]] r2, sections 4, 8 and 10, [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) MERGED 2027-01-02T10:07:03Z as `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| Permission to build | P22-3 yes (Human Owner, 2027-01-02): after the merge, invented words only, no database, no network, no real data |
| Branch, base | `impl/imp-voc-01-vocabulary-checker`, from that merge commit |
| PR | NOT CREATED. LOCAL_ONLY |
| State | **Built and tested by the author. Not reviewed by anybody else. No receipt yet** |
| Production mutation allowed | NO |

## Goal and scope

A person can fill the vocabulary file correctly before notes can be stored. The program reads one file `NOTE-VOC-1` and the version before, checks the rules of section 4 and writes a report.

**Allowed:** `database/note_vocabulary.py`, `database/NOTE_VOCABULARY.md`, `database/tests/test_note_vocabulary.py`, own records. **Not allowed:** existing programs and tests, migrations, a database, a network, the dataset, a real word, every other part of U04, `web/`, `service/`.

**It is a tool for U02 and completes no unit of the map.**

## The exact task: what the contract leaves open

The contract names the parts of an entry, not the fields of the file. These are decisions of the author, described in `database/NOTE_VOCABULARY.md`. They only make the rules checkable or narrower:

| No. | Decision | Reason |
|---|---|---|
| E1 | JSON; every field stands there; unknown or doubled fields are refused | A forgotten answer must not look like "no" |
| E2 | Rights use the words of the database (`allowed`, `restricted`, `unknown`; three audiences). A permission ends on the day of its date | One language for U04-MN; "not clear" counts as no |
| E3 | Each word says what may be done with it, and the program calculates what the records allow (V1 to V3). More than that is refused | V3 asks that a limit is copied into the entry |
| E4 | The Thai word counts as Q3 and needs two people | It is the same word in another language |
| E5 | Singular and plural only by `s`, `es`, `y/ies`, `f/ves` | In doubt, two notes |
| E6 | `used` is a statement of the person; the program cannot see the lists | No database |
| E7 | Every change of a decided entry needs a line with a decision; with a used entry two people | K5, and the table "Who decides" |
| E8 | A relation is never just deleted. It changes, or the two entries become one | K5; "nobody has decided" has its own word, OPEN |
| E9 | A new number is higher than all before; a draft is withdrawn, not deleted | "Never used again" |

## Acceptance

| Test | Result of the author | How |
|---|---|---|
| T22-01 | **Met** | A correct file passes; the report names version, number of entries, SHA-256, day, Python and Unicode. The example of the guide is tested too |
| T22-02 | **Met** | Word twice: shown, alias, Thai word, drafts, capital letters, two Unicode forms |
| T22-03 | **Met** | Each rule broken alone; the test asks that **exactly this** rule speaks. K1 to K6, also with withdrawn entries. Both input files are unchanged afterwards |
| T22-04 | **Met** | Q1 to Q4; Q2 without proof, without a place, with a sign against it, also with two names under it. Possible pairs are listed only |
| T22-05, list | **Met** | The 522 signs are compared with the list in the contract; each other sign from U+0020 to U+2FFF is refused. The comparison is `normalize` of `scento_etl.py` |
| T22-05, real database | **NOT RUN** | Belongs to U04-MN |
| T22-06 | **Met** | Vanished entries, changed words, numbers used again |
| T22-07 | **Met** | Run with sockets and other programs forbidden; the imports are checked; every word in the tests is invented |

A review by somebody who is not the author, one receipt and the Owner's merge are missing.

## Session register

### Session S1: complete building batch

State: CLOSED. 2027-01-02. Class B. Starting SHA `7d23b7ccc33d367829d93f29e03c3280a732e6ae`.

- **Result:** program, guide and 73 tests at `71b21b5913aa5d01924046ecccc9b305eee372dc`. Details: [[2027-01-02_IMP-VOC-01_S1_Report]], [[2027-01-02_IMP-VOC-01_S1_Summary]].
- **Not run:** tests that need the local database or the local dataset; no such file was changed. T22-05 against the real database.
- **Next:** publication as a Draft PR, if the Owner allows it; review with [[IMP-VOC-01_Review_Handoff]]; receipt; Owner merge.

## Receipt

None yet. One, after the review.
