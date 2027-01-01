---
id: DPT-PLAN-022-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-01
revision: r1
tags: [doomparfum, planning, identity, notes, vocabulary, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# What a note is: contract for materials and notes (U02, second part)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-022_U02_Notes_and_Materials]]. In force only after an independent planning review, the Owner's answer to P22-1 and the Owner's merge. It accepts no word, claim, identity or right and lets nobody store or show a note.

## 1. Goal

The policy for names and brands ([[DPT-PLAN-015_U02_Task_Proposal]], r4) says about the second part, U02-MN: "**No contract exists. Nothing of it is decided here**". It lists six questions that must be answered before any note is stored, shown or compared. This text answers them.

| Inside | Outside |
|---|---|
| What a note is, and what it does not say | Any single word, for example what `mint` is |
| When two words are the same note | Families, accords, strength, smell descriptions |
| Who decides, on which evidence, in which form | The program that stores notes (U04-MN), reading them (U05), showing them (U07) |
| How a list of notes of a perfume is taken over | A matching method, a score (U10, U11) |
| What the later parts must take over | DATA-04, the 43 proposals, the 44 records on hold, the Khamrah conflict. **None of them is decided or released here** |

**It is not needed for the first perfume with name and brand** (MC-1, MC-2), and it does not delay it. It is needed for everything after that: U04 whole, images of notes, matching, and U02 as a whole.

## 2. What a note is

> **A note is a word for a smell that a source uses to describe a perfume.** It is not an ingredient, a plant, an oil, a molecule or a quantity.

This follows the accepted taxonomy ([[Perfume_and_Note_Taxonomy]], section 3) and README.

| Question | Answer |
|---|---|
| Which plant is `mint`? | **Not decided, and not needed.** The note says what the source says: "mint". If a source says "spearmint", that is a narrower word and a note of its own |
| The dataset calls its records "materials". Are they notes? | A material record shows that the source knows the word. **It becomes a note only when a list of a perfume uses the word** and the word is accepted (section 4). A record that no list uses stays a source record |
| Natural or synthetic? | `material_origin` stays empty. Filling it is a claim of its own, outside this contract |
| Is a perfume house a source for botany? | No. It is a source for the words in its own list |
| What does a note say about the formula? | Nothing. The pages may not suggest it |

## 3. When two words are the same note

**In doubt, they are two notes.** Two notes that mean the same lose a match. One note for two meanings says something false about every perfume that uses it, and nobody sees it later.

### The relations

| Relation | Meaning | What happens |
|---|---|---|
| **EQUAL** | The same word, for one of the four reasons below | One note; the other word is an alias |
| **NARROWER** | One word means a part of the other: "Calabrian bergamot" and "bergamot" | **Two notes.** The relation is written down |
| **DIFFERENT** | "Ambroxan" and "ambergris" | Two notes |
| **OPEN** | Nobody has decided | Two notes, and the question stays visible |

These are relations between two **words**. The policy also compares the lists of two **sources** and uses "equal, more general, different, or only here" (r4, section 5). "More general" is NARROWER seen from the other side; "only here" says that the other list has no such word, and needs no entry in the vocabulary.

NARROWER, DIFFERENT and OPEN stand only in the vocabulary file. The database has no place for them today, and nothing may read them as "similar" before U10 has a reviewed rule.

### The only four reasons for EQUAL

| Reason | Example, invented | Not covered |
|---|---|---|
| **Q1** The same letters after the comparison of the database: capital letters and Unicode forms do not count | "Toy Rose", "TOY ROSE" | – |
| **Q2** Only spaces, hyphen, apostrophe, accent, or singular and plural differ | "Toy Cedarwood", "Toy cedar wood" | Words where this changes the meaning. Then OPEN |
| **Q3** The same word in another language, confirmed by a named person who reads both | English and Thai | A translation by a program alone |
| **Q4** The source that uses both words says in writing that they are the same, **and** neither is narrower | An entry "also called" | A long list of search words. The dataset's 1,635 alias words are such a list; **none of them is accepted by being there** |

**Never a reason:** they smell alike, both come from the same plant, a program says they are similar, or most sources do it so.

## 4. The vocabulary

**One reviewed file holds all accepted words.** Form `NOTE-VOC-1`. A new version replaces the old one as a whole; old versions are kept.

| Part of an entry | Rule |
|---|---|
| Number | Never used again, also if the entry is withdrawn |
| Word shown | One of the words that a source really used, or the wording of the same word under Q1 or Q2 |
| Aliases | Each with language, reason Q1 to Q4 and source |
| Relations | NARROWER, DIFFERENT, OPEN to another number, with reason |
| Evidence | For the word shown and each alias: source, record key, place, time. **The record is named, not its text copied** |
| Thai word | Empty until a named person who reads Thai has confirmed it |
| Decision | Who, when, version of this contract |
| Second person | See below |

**Allowed letters:** Latin letters with accents (to U+024F, without `İ`), Thai letters, digits, space, hyphen, apostrophe, and `. , & ( ) /`. No space at the ends, no two spaces together, already in the form NFKC. Any other sign stops the entry, until this rule is changed. Reason: a program outside the database and the database must come to the same result (section 9).

**No word twice:** a word, shown or alias, may belong to one entry only, compared as the database does, **over the whole file, drafts included.** The database finds a double word only when a list uses it (section 9, T3). So the file has to be checked before.

### Who decides

| Step | One person | Second named person |
|---|---|---|
| Take one word over as it is, no alias | Yes | No. The entry says only that a source uses this word |
| EQUAL by Q1 | By program | No |
| **EQUAL by Q2, Q3 or Q4** | Yes | **Yes.** This changes the meaning of every list that uses the word |
| NARROWER, DIFFERENT, OPEN | Yes | No |
| Change or withdraw an entry that a list uses | Yes | **Yes** |

This is less than for identities, where every record needs two people and a sample is not enough (r4, sections 7 and 8). **It is a question to the Owner (P22-2),** not a decision of this text. Without a yes, every entry needs both. The second person is not the one who decided and not an agent.

### Where the vocabulary stands as a source

The database takes the aliases of a note from **one** source record, and always the whole list of it (section 9, T5). So the accepted aliases cannot be picked out of the dataset's list. **The vocabulary is therefore a source of its own:** our record, one version at a time, for the word shown, the Thai word and the aliases.

- It needs its own permission record. That says where each word comes from and why we may use it. **This contract does not say that words taken from a dataset are free.** That is a question of rights, for the Owner, before the first real entry is stored.
- **It never replaces the credit of a list.** Which notes a perfume has is a statement of the list's source, and its origin is shown with the list.

## 5. The notes of one perfume

| No. | Rule | Why |
|---|---|---|
| **L1** | The list stays as the source wrote it: words, order, layer, place, time. Nothing is corrected in it | Policy r4, section 5 |
| **L2** | **All layers of a perfume come from one source record.** Never the top from one source and the base from another | The database does not stop it (T6), and nobody ever published such a list |
| **L3** | Which source's list is used is decided **for each perfume, with a reason.** There is no automatic winner; the other list is kept beside it | Policy r4, section 5; DATA-03 |
| **L4** | **A layer is taken over whole or not at all.** One word without an accepted entry stops the layer. It is never left out silently | The database refuses it too (T1) |
| **L5** | Two words of one layer that belong to one note stop the layer. Neither is dropped | T2. This is the same question as the 43 proposals, which stay undecided |
| **L6** | If a source gives layers and also a flat list, the layers are used and the flat list is kept as an observation. **If the two name different notes, that is a conflict, and the perfume waits** | T4. A related case exists: in the Khamrah record the list and the description disagree. It stays on hold |
| **L7** | A flat list stays flat (`general`). Nobody sorts it into layers | Taxonomy, P1 clarification |
| **L8** | The order says nothing about strength | [[Normalization_Closure_and_Materialization_Transition]] |
| **L9** | A missing layer, a stopped layer and an empty list never mean "has no notes", and a word that is not in the list never means "does not contain". The state is `incomplete`, `unknown` or `unavailable`, as READ-1 defines them | The recommended text of DATA-04 |
| **L10** | A record on hold is refused | DATA-05 |

**DATA-04 is PENDING.** L9 follows the recommended text for it. If the Owner answers in another way, section 5 is checked again before anything is built on it.

**What the page may call it:** "as listed by" the source of the list. "As the maker wrote it" only if the maker's own list is used **and** the word shown is the maker's word.

## 6. The 22 claims of the pilot

| Claims | What an `ACCEPT` can be used for under this contract | What it cannot |
|---|---|---|
| 033, 040 (`id` of `mint`, `bergamot`) | The record of the source, as evidence for a word | A note number, a plant |
| 034, 041 (`name`) | The source uses this word | That it is the word shown |
| 035, 042 (`aliases`) | The source lists these words together | EQUAL. That needs Q1 to Q4 for each word |
| 036 to 039, 043 to 046 | Nothing here. Kept as observations | Family, origin, smell, address |
| 009 to 011, 022 to 024 (the layers) | The list of this source, L1 to L10 | Completeness, strength, the maker's wording |
| 012, 025 (`notes`) | The comparison in L6 | A second stored list |

All stay as they are: **43 DEFER, 3 UNKNOWN, 0 ACCEPT** for all 46. This table changes no claim and no contract of U01.

**For DATA-03 and DATA-05:** the form for each perfume is `U02-MN-1`: number, version of this contract, version of the vocabulary, source record, layers, result for each word, decision of L3 with reason, comparison of L6, names and times, and the decision it replaces. **For DATA-02:** no alias is accepted without an entry as in section 4.

## 7. What the later parts take over

| Part | Duty |
|---|---|
| **U04-MN,** storing | A word can be renamed only together with an alias for the old word, in one step (T7). A new version of the vocabulary is checked against all stored lists before it is written |
| | **The permission of a list can end.** Then the visibility rule inside the database hides the whole perfume, its name too (T8). U04-MN must say what is meant to happen, before the first real list: remove the selection of the list in time, or accept that the perfume disappears. It belongs to P18-6a |
| | **Time.** The database checks the whole stock at every single write and keeps out everybody else meanwhile, the last look of a reader too (DPT-PLAN-020, 8.2, waits 1 second at most). With note lists in the size of the dataset one write took **9.6 seconds,** with one more index 0.95 (T11). U04-MN needs this index and a limit that it measures, before many lists are stored. The checks themselves stay as they are |
| **U05,** reading | **Count the notes.** If a note cannot be read, its link stays and the note is missing (T9). A reader that only joins the two tables would show a shorter list and nobody would notice. If the numbers differ, the field is `unavailable`. Never a shortened list |
| **READ-1** | Thai words of notes, aliases and a list of all notes have no place in it. Each needs its own amendment |
| **U07-B** | The wording in section 5; no hint of a formula |
| **U08,** images of notes | A picture shows a thing, a note is a word. The picture of a plant needs its own decision that it fits the word |
| **U10,** matching | What NARROWER and OPEN mean for a comparison; whether a stopped layer excludes the perfume. **Until then no comparison of real notes** |

## 8. What may be built after the merge

**One small program, if the Owner says yes to P22-3:** `IMP-VOC-01` (proposed ID), a checker for files of the form `NOTE-VOC-1`.

| | |
|---|---|
| Does | Reads one file; checks form, letters, numbers, reasons, evidence entries, second person, and that no word stands twice; compares with the version before; writes a report. It lists pairs that **could** be Q2, and never decides |
| Does not | Connect to a database or a network, read the dataset, hold a real word, store anything |
| Uses | Python standard library. **The comparison that exists is used again:** `normalize` in `database/scento_etl.py` |
| Why now | A person can fill the file correctly before U04-MN exists. It touches no data, no login and no right, so none of the gates of U04 is involved |
| Waits for | The merge of this contract, P22-3 and an exact task. Its own branch and PR |

**This is a tool for U02, not a part of U04.** It changes nothing in the map: U04-MN still waits for U01, U02, U03, DATA-01, DATA-04, M5 and its own plan.

## 9. What was tried

Author's trial, 2027-01-01, with invented words, on the unchanged database of `main` (migrations 001 to 008, PostgreSQL 16, throw-away container without network). **48 of 48 cases as expected. It is no acceptance evidence.**

| No. | Seen |
|---|---|
| **T1** | One word without a note: the whole list is refused |
| **T2** | Two words of one list with one note, or one word in capital and small letters: refused |
| **T3** | A word that belongs to two notes: refused when a list uses it, also if one note is a draft. **Accepted without a message as long as no list uses it** |
| **T4** | A flat list beside layers: refused. Kept as an observation: accepted |
| **T5** | A part of the source's aliases, or aliases from two records: refused. The accepted ones from an own record: accepted |
| **T6** | Top from one source and heart from another: **accepted.** The rule L2 has to stand in the program |
| **T7** | Renaming a used note: refused. With the old word as alias in the same step: accepted |
| **T8** | The permission of a selected list ends: an ordinary reader sees **neither the list nor the perfume.** If the list was only kept as an observation, nothing is lost |
| **T9** | The permission for the word of one note, or only for one alias of it, ends: three links stay, **two notes can be read** |
| **T10** | The comparison of Python and of the database: 613 letters in 3,177 texts, 5 differences, all with `İ` |
| **T11** | 1,480 invented perfumes, 417 notes, 13,320 links: one small write took 9.6 to 10.5 seconds; without notes 0.45. With an index on the compared form of `notes.name`: 0.92 to 0.97 seconds. One computer, no load; an order of size, not a promise |

T8 and T9 use the existing function `entity_visible` and the existing reading rules. The reading login of DPT-PLAN-019 has its own rule and looks only at name and brand. So T8 is not a mistake in that plan; U05 for notes has to answer it.

Files, local only: `size.py` `be78866763e69944b531964ad585c6a20bf62a2e70fdd649453a8318fd0d5334`, `size.out` `cc63bb2a0a8566d48cf0f68b20b2ecd38695397de8f704fe3c485188bab0eb0c`, `run.py` SHA-256 `b4f13abdb23f37bc47ab087db2bd669b41e019509a76a6faf2558a5e6604c05a`, `run.out` `77ecfd4fc3e94cb779b2e18e4014e9c00baedb1e81f68084cb31c14b17ec191c`.

**Size of the work,** from the audit of 2026-11-14 ([[Note_Vocabulary_and_Field_Readiness_Audit]]): 420 words in the dataset, 417 of them used, 12,448 uses. Each use fits exactly one entry of the dataset's own dictionary. So most entries are a word taken over as it is. Aliases are needed above all for lists of makers. **First batch: the words of the two pilot perfumes,** not all 420.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P22-1 to P22-3 answered, one receipt, the Owner's merge.

For a later program, all **SPECIFIED, NOT RUN:**

| Test | Shows | Part |
|---|---|---|
| T22-01 | A correct file with invented words passes; the report names version and number of entries | IMP-VOC-01 |
| T22-02 | A word twice is found: shown and shown, shown and alias, alias and alias; capital letters, Unicode forms, draft entries | IMP-VOC-01 |
| T22-03 | Each rule of section 4 broken once: letters, spaces, reason, evidence, second person missing or the same as the first, number used again | IMP-VOC-01 |
| T22-04 | An alias without Q1 to Q4 is refused; a pair that could be Q2 is listed and not decided | IMP-VOC-01 |
| T22-05 | For all allowed letters the same comparison as the database | IMP-VOC-01 |
| T22-06 | A new version: entries that vanished, changed words and numbers used again are reported | IMP-VOC-01 |
| T22-07 | No database, no network, no real word in the program and its tests | IMP-VOC-01 |
| T22-08 | L1 to L10, each broken once, is refused and nothing is stored | U04-MN |
| T22-09 | Renaming, and a new vocabulary against stored lists | U04-MN |
| T22-10 | One unreadable note: the field is `unavailable`, never shorter | U05 |
| T22-11 | The permission of a list ends: exactly what U04-MN has decided | U04-MN, U05 |
| T22-12 | One write with the whole planned stock stays under the limit that U04-MN sets; readers are served meanwhile | U04-MN |

## 11. Questions

**To the planning reviewer**

| No. | Question |
|---|---|
| Q22-1 | Does the contract answer the six points of policy r4, section 9, without deciding DATA-04, the 43 proposals, the 44 records on hold or Khamrah? |
| Q22-2 | Is "in doubt, two notes" with the four reasons Q1 to Q4 clear enough that two people come to the same result? |
| Q22-3 | Is the vocabulary as an own source right, and is the limit to rights and credit clear enough? |
| Q22-4 | Are L1 to L10 complete and consistent with READ-1, DATA-03 and the database? |
| Q22-5 | Is the checker of section 8 really free of every gate of U04? |

**To the Owner, after the review**

| No. | Question | Recommendation |
|---|---|---|
| **P22-1** | Is this the planning contract for materials and notes? | Yes, if the reviewer accepts it |
| **P22-2** | Is one person enough for a word that is taken over as it is, and a second needed only for EQUAL by Q2 to Q4 and for changes of used entries? | Yes. Otherwise some 400 simple words each need two people, and the second look adds nothing there |
| **P22-3** | May the checker be built after the merge, with invented words only? | Yes |

## 12. Not decided

Who fills and who checks the vocabulary; the rights for its words; every single word; Thai words; DATA-04; P18-6a for lists; how lists are stored (U04-MN); what matching does with the relations.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
