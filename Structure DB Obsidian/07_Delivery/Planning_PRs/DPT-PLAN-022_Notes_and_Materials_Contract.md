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

**PROPOSED, revision 2. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-022_U02_Notes_and_Materials]]. In force only after an independent planning review, the Owner's answer to P22-1 and the Owner's merge. It accepts no word, claim, identity or right and lets nobody store or show a note.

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
| **Q2** Only spaces, hyphen, apostrophe, accent, or singular and plural differ, **and one proof from the list below shows that both mean the same** | "Toy Cedarwood", "Toy cedar wood" | The small difference alone. Two people who find it obvious. Then OPEN |
| **Q3** The same word in another language, confirmed by a named person who reads both | English and Thai | A translation by a program alone |
| **Q4** The source that uses both words says in writing that they are the same, **and** neither is narrower | An entry "also called" | A long list of search words. The dataset's 1,635 alias words are such a list; **none of them is accepted by being there** |

**Never a reason:** they smell alike, both come from the same plant, a program says they are similar, or most sources do it so.

### What proves Q2 *(r2)*

An accent, a space or an "s" can change a word. So the small difference only makes a pair a **candidate.** It becomes EQUAL with at least one of these proofs:

| Proof | What is written down |
|---|---|
| **B1** One source uses both forms for the same note of the same perfume, for example in its list and in its text | Source, record, both places, time |
| **B2** A named dictionary or an official word list gives the two as forms of one word, in the meaning of a smell or of the thing that smells | Title, edition, entry, time |
| **B3** The source that uses them says in writing that both are the same | Source, place, time |

**One sign against it is enough, also with a proof:** a source lists both forms as two notes of one perfume, or has two entries for them in its own word list. Then the pair is OPEN, or DIFFERENT if the source says so.

**No proof, or a proof that only one of the two people accepts: OPEN.** The second person looks at the proof, not only at the two words.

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

### Allowed signs, and how two words are compared *(r2)*

**Exactly these 522 signs,** as numbers of Unicode:

```text
0020 0026-0029 002C-0039 0041-005A 0061-007A 00C0-00D6 00D8-00F6 00F8-012F 0131 0134-013E
0141-0148 014A-017E 0180-01C3 01CD-01F0 01F4-024F 0E01-0E3A 0E40-0E4C 0E4E
```

That is: Latin letters with accents, Thai letters, digits, space, hyphen, apostrophe, and `. , & ( ) /`. Left out on purpose: `İ` (U+0130), 21 joined or doubled Latin signs such as `ĳ`, and the single Thai ring U+0E4D. SHA-256 of the list with one entry in each line: `32757749b6550df50933c9b01af91a9b93f8bbed247982d4067a57a0c2107a99`.

| Point | Rule |
|---|---|
| Stored | As written, in the form **NFC.** No space at the ends, no two spaces together |
| Compared | `lower(normalize(word, NFKC))`, in the database and in `normalize` of `database/scento_etl.py`. Nothing else: no accent is dropped, no space, no "s" |
| Any other sign | Stops the entry, until this rule is changed |
| **The database's language setting** | Is part of the contract, because `lower` depends on it. The report of the checker names the version of Python and Unicode; the storing program reads version and setting of the real database and runs T22-05 **there,** before the first word and after every change of them |

**Correction of r1:** it asked for the form NFKC. That would have refused every Thai word with `ำ` in its normal spelling, for example "water". The form for storing is now NFC; the comparison is unchanged.

**The result depends on the setting** (section 9, T12). With the normal setting of the image that the project uses there is no difference for the allowed signs. With the setting `C` or a Turkish one there are many. So **no general equality of the two programs is claimed,** only for this list, these versions and this setting.

### Relations may not contradict each other *(r2)*

Checked over the whole file at every new version, withdrawn entries included.

| No. | Rule | Refused, for example |
|---|---|---|
| **K1** | Two entries have one relation at most. NARROWER has a direction | A is narrower than B, and A and B are different |
| **K2** | EQUAL exists only inside one entry. Every alias is compared **with the word shown,** never only with another alias | "a = b, b = c" without a decision for a and c |
| **K3** | NARROWER never runs in a circle. What follows from it counts as said | A narrower than B, B narrower than C, and then C narrower than A, or A different from C |
| **K4** | A word that stands in an entry of its own cannot become an alias of another entry as long as NARROWER, DIFFERENT or OPEN stands between the two | An old OPEN that is silently swallowed by a new alias |
| **K5** | To change a relation, the new decision names the old one and the reason. Two people | – |
| **K6** | A withdrawn entry keeps its relations. Bringing one of its words back means answering them | – |

**One broken rule refuses the whole new version.** The version before stays in use. Nobody repairs it on the way. Two EQUAL entries found later are joined by K5: one number stays, the other is withdrawn and points to it.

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

- It needs its own permission record. **This contract does not say that words taken from a dataset are free.** That is a question of rights, for the Owner, before the first real entry is stored.
- **It is one more permission, never a replacement.** See the next part.
- **It never replaces the credit of a list.** Which notes a perfume has is a statement of the list's source, and its origin is shown with the list.

### Each word keeps its own origin and its own permission *(r2)*

DATA-03 asks for the source and the current permission of each selected field. For the vocabulary the "field" is **each single word:** the word shown, the Thai word and every alias.

| For each word | |
|---|---|
| Origin | Every record that the word rests on, with place and time. Also the records behind a proof B1 to B3 and the name of the person for Q3 |
| Permission | For each of these records: may it be stored, may it be shown, to whom, until when, and with which credit |
| State | "Not clear" counts as no |

| Rule | |
|---|---|
| **V1** | A word may be used for something only if **the vocabulary's own permission and the permission of a record behind this word** both allow exactly this. The narrower one counts |
| **V2** | If a word rests on several records that each prove it alone, one valid permission is enough, and the credit is that of this record. If the proof needs two records, both are needed |
| **V3** | The permission of the vocabulary can never allow what the record behind a word forbids. A limit such as "not to be shown" is copied into the entry and stays there |
| **V4** | **An accepted entry is not an accepted claim of U01,** and no permission either. It says: this word may stand for this note, if the permissions hold |

**If one of these permissions ends:**

| What ended | What happens at once | Afterwards |
|---|---|---|
| The one behind an alias | The alias is no longer used. A list that needs it: its notes are `unavailable` | New version without the alias, or with another valid origin |
| The one behind the word shown | The note is not shown. Lists that use it: `unavailable`, never shorter | Another word of the entry with a valid permission may become the word shown. K5 and T7 apply |
| The one of the vocabulary | No note at all is shown | – |

**"At once" needs the database to know the permission behind each word.** It does not today: for the database the vocabulary is one source with one permission. So U04-MN has to store this link for each word and let the visibility rule check it (section 7). **Until that exists, the end of any permission behind a used word ends the permission of the whole vocabulary version.** Then all notes disappear until the next version. Names and brands stay. That is hard, but it never shows too much.

## 5. The notes of one perfume

| No. | Rule | Why |
|---|---|---|
| **L1** | The list stays as the source wrote it: words, order, layer, place, time. Nothing is corrected in it | Policy r4, section 5 |
| **L2** | **All layers of a perfume come from one source record.** Never the top from one source and the base from another | The database does not stop it (T6), and nobody ever published such a list |
| **L3** | Which source's list is used is decided **for each perfume, with a reason,** after **all** kept lists were compared with each other (next part). There is no automatic winner; the other lists are kept beside it | Policy r4, section 5; DATA-03 |
| **L4** | **A layer is taken over whole or not at all.** One word without an accepted entry stops the layer. It is never left out silently | The database refuses it too (T1) |
| **L5** | Two words of one layer that belong to one note stop the layer. Neither is dropped | T2. This is the same question as the 43 proposals, which stay undecided |
| **L6** | If a source gives layers and also a flat list, the layers are used and the flat list is kept as an observation. **If the two name different notes, that is a conflict, and the notes of this perfume wait** (not its name, see below) | T4. A related case exists: in the Khamrah record the list and the description disagree. It stays on hold |
| **L7** | A flat list stays flat (`general`). Nobody sorts it into layers | Taxonomy, P1 clarification |
| **L8** | The order says nothing about strength | [[Normalization_Closure_and_Materialization_Transition]] |
| **L9** | A missing layer, a stopped layer and an empty list never mean "has no notes", and a word that is not in the list never means "does not contain". The state is `incomplete`, `unknown` or `unavailable`, as READ-1 defines them | The recommended text of DATA-04 |
| **L10** | The list of a record on hold is refused | DATA-05 |

### Comparing the lists of two sources *(r2)*

If more than one list of a perfume is kept, **each pair of lists is compared completely** before one is chosen. Every word of both lists gets exactly one line:

| Result | When | Word of the other list |
|---|---|---|
| **equal** | Both words belong to one accepted entry | Named |
| **more general** or **narrower** | NARROWER stands between the two entries. The direction is written down | Named |
| **different** | DIFFERENT stands between them, and a person has put the two words opposite each other | Named |
| **only here** | No word of the other list fits | – |
| **open** | A word has no accepted entry, or the relation is OPEN | If there is one |

The policy knows the first four. **"Open" is not a fifth result but a missing one:** the comparison is then not finished. The layer of each word is written down too; the same word in another layer is `equal` with two layers, and that is a disagreement that L3 has to answer.

**No list is changed by this, and no word is moved from one to the other.** A comparison is not a mixture (L2).

### What a disagreement about notes stops, and what not *(r2)*

| Stopped until it is decided | **Not stopped** |
|---|---|
| The selection of a note list for this perfume | Its name and brand, if U02-NB, its permissions and its own gates allow them |
| Showing its notes: the state is `unavailable` or `incomplete` | Keeping both lists as observations |
| Using it in matching | The notes of other perfumes |

Policy r4, section 5, point 5: "A disagreement about notes does not stop an identity that is otherwise proved." **This contract neither blocks nor allows the way of name and brand.** Whether a record on hold may be used for name and brand is a question of U02-NB and DATA-05, not answered here.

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

**For DATA-03 and DATA-05:** the form for each perfume is `U02-MN-1`: number, version of this contract, version of the vocabulary, source record, layers, result for each word, **the complete comparison of every pair of kept lists,** decision of L3 with reason, comparison of L6, names and times, and the decision it replaces. **For DATA-02:** no alias is accepted without an entry as in section 4.

## 7. What the later parts take over

| Part | Duty |
|---|---|
| **U04-MN,** storing | A word can be renamed only together with an alias for the old word, in one step (T7). A new version of the vocabulary is checked against all stored lists before it is written |
| | **The permission of a list can end.** Then the visibility rule inside the database hides the whole perfume, its name too (T8). **That must not happen** *(r2)*: only the notes may disappear. U04-MN has to show how, before the first real list, for example by ending the selection in the same step as the permission. It belongs to P18-6a |
| | *(r2)* **For each word of the vocabulary** the records and permissions behind it (V1 to V4), so that the visibility rule can check them; and the whole comparison of section 5 as evidence |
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
| Does | Reads one file; checks form, signs, numbers, reasons, proofs, origin and permission entries, second person, K1 to K6, and that no word stands twice; compares with the version before; writes a report. It lists pairs that **could** be Q2, and never decides |
| Does not | Connect to a database or a network, read the dataset, hold a real word, store anything |
| Uses | Python standard library. **The comparison that exists is used again:** `normalize` in `database/scento_etl.py` |
| Why now | A person can fill the file correctly before U04-MN exists. It touches no data, no login and no right, so none of the gates of U04 is involved |
| Waits for | The merge of this contract, P22-3 and an exact task. Its own branch and PR |

**This is a tool for U02, not a part of U04.** It changes nothing in the map: U04-MN still waits for U01, U02, U03, DATA-01, DATA-04, M5 and its own plan.

## 9. What was tried

Author's trial, 2027-01-01, with invented words, on the unchanged database of `main` (migrations 001 to 008, PostgreSQL 16, throw-away container without network). **48 of 48 cases as expected; for r2 one more trial, T12. It is no acceptance evidence.**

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
| **T12** *(r2)* | 691,332 texts: every allowed sign, **every pair of signs,** and every row of three Thai letters or marks. Python 3.11.9 (Unicode 14) against PostgreSQL 16.15. With the normal setting of the image (`en_US.utf8`) and with `C.UTF-8`: **no difference** except for `İ`. ICU without a language and with Thai: none. **With the setting `C`: 170,810. With Turkish: 2,174** |

**Why pairs are enough for more than a sample, and what that is worth:** with these settings `lower` works letter by letter, and all letters were tried. NFKC depends on neighbours only for marks that stand above or below a letter; in the list only Thai has them, and all rows of three were tried. This is a reason, not a proof, and it holds for these versions only. So T22-05 is repeated on the real database.

T8 and T9 use the existing function `entity_visible` and the existing reading rules. The reading login of DPT-PLAN-019 has its own rule and looks only at name and brand. So T8 is not a mistake in that plan; U05 for notes has to answer it.

Files of r2, local only: `letters.py` `1454ba5b4f1479b80de2c811381b27ab666a81e8f44ed49d1e49e8c609f08e0e`, `letters.out` `dca251a6d8c5905c64bc8aeab0a956151fedcef17ef48390f49cd096a46ad9a5`, `list.py` `62effd47d8de0e198212a880541feefb2e15fd59c9b8287625bcbbc62802f9f8`, `list.out` `936292f86ac96b7b21dae1a33d1687333b953869b11b50822f1f55249a1064ca`.

Files of r1, local only: `size.py` `be78866763e69944b531964ad585c6a20bf62a2e70fdd649453a8318fd0d5334`, `size.out` `cc63bb2a0a8566d48cf0f68b20b2ecd38695397de8f704fe3c485188bab0eb0c`, `run.py` SHA-256 `b4f13abdb23f37bc47ab087db2bd669b41e019509a76a6faf2558a5e6604c05a`, `run.out` `77ecfd4fc3e94cb779b2e18e4014e9c00baedb1e81f68084cb31c14b17ec191c`.

**Size of the work,** from the audit of 2026-11-14 ([[Note_Vocabulary_and_Field_Readiness_Audit]]): 420 words in the dataset, 417 of them used, 12,448 uses. Each use fits exactly one entry of the dataset's own dictionary. So most entries are a word taken over as it is. Aliases are needed above all for lists of makers. **First batch: the words of the two pilot perfumes,** not all 420.

## 10. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P22-1 to P22-3 answered, one receipt, the Owner's merge.

For a later program, all **SPECIFIED, NOT RUN:**

| Test | Shows | Part |
|---|---|---|
| T22-01 | A correct file with invented words passes; the report names version and number of entries | IMP-VOC-01 |
| T22-02 | A word twice is found: shown and shown, shown and alias, alias and alias; capital letters, Unicode forms, draft entries | IMP-VOC-01 |
| T22-03 | Each rule of section 4 broken once, K1 to K6 each alone and with a withdrawn entry: the whole version is refused and the one before stays. Also: signs, spaces, reason, evidence, second person missing or the same as the first, number used again | IMP-VOC-01 |
| T22-04 | An alias without Q1 to Q4 is refused. A pair that could be Q2 is listed and not decided. **Q2 without B1 to B3, with a proof that names no place, or with a sign against it: refused, also with two names under it** | IMP-VOC-01 |
| T22-05 | The list of signs has the SHA-256 of section 4; each sign outside is refused. Each sign, each pair and each row of three Thai signs, capital letters, NFC against NFKC, `ำ`: the same comparison. **Against the real database with its real version and setting, which the report names.** With the setting `C` the test must fail | IMP-VOC-01 for the list; **U04-MN for the real database** |
| T22-06 | A new version: entries that vanished, changed words and numbers used again are reported | IMP-VOC-01 |
| T22-07 | No database, no network, no real word in the program and its tests | IMP-VOC-01 |
| T22-08 | L1 to L10, each broken once, is refused and nothing is stored | U04-MN |
| T22-13 *(r2)* | The permission behind the word shown, behind one alias, behind a proof, and of the vocabulary ends, each alone, by withdrawal and by date: what section 4 says, never a shorter list, names and brands unchanged | U04-MN, U05 |
| T22-14 *(r2)* | A word whose record may be stored but not shown: never shown, whatever the vocabulary's permission says | U04-MN, U05 |
| T22-15 *(r2)* | Two kept lists: every word has one line; a missing line, an open word or an unanswered layer stops the selection of the notes, and name and brand stay visible | U04-MN |
| T22-09 | Renaming, and a new vocabulary against stored lists | U04-MN |
| T22-10 | One unreadable note: the field is `unavailable`, never shorter | U05 |
| T22-11 | The permission of a list ends: the notes are `unavailable`, name and brand stay | U04-MN, U05 |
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

*(r2)* On r1 the reviewer answered Q22-1 and Q22-5 with SATISFIED and the others with NOT SATISFIED: [[2027-01-01_DPT-PLAN-022_r1_Planning_Review]].

**To the Owner, after the review**

| No. | Question | Recommendation |
|---|---|---|
| **P22-1** | Is this the planning contract for materials and notes? | Yes, if the reviewer accepts it |
| **P22-2** | Is one person enough for a word that is taken over as it is, and a second needed only for EQUAL by Q2 to Q4 and for changes of used entries? | Yes. Otherwise some 400 simple words each need two people, and the second look adds nothing there |
| **P22-3** | May the checker be built after the merge, with invented words only? | Yes |

## 12. Not decided

Who fills and who checks the vocabulary; the rights for its words; which dictionaries count for B2; every single word; Thai words; DATA-04; P18-6a for lists; how lists are stored (U04-MN); what matching does with the relations.

## 13. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
| **r2** | After the planning review of r1 (F22-01 to F22-04), 2027-01-01. **F22-01:** proofs B1 to B3 for Q2, one sign against it is enough, rules K1 to K6 against contradictions (sections 3, 4; T22-03, T22-04). **F22-02:** origin and permission for each word, V1 to V4, what happens when one ends, an entry is no claim (sections 4, 7; T22-13, T22-14). **F22-03:** complete comparison of every pair of lists; a disagreement stops the notes, never name and brand; the same for the end of a list's permission (sections 5 to 7; T22-11, T22-15). **F22-04:** exact list of 522 signs, comparison with version and setting of the database, new trial T12 (sections 4, 9; T22-05). **Own correction:** NFC for storing, because NFKC refused normal Thai spelling |
