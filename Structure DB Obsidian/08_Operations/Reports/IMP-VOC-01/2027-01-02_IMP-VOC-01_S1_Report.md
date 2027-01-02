---
id: IMP-VOC-01-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, implementation, notes, vocabulary, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-VOC-01 S1: the checker is built (PUBLIC_SAFE)

2027-01-02. Claude Code, author. **Result: the checker for vocabulary files works with invented words, and 73 of 73 tests pass. Nobody else has reviewed it. It is LOCAL_ONLY.** It stores nothing, accepts no word and completes no unit of BIG-01.

**Task:** [[IMP-VOC-01_Vocabulary_Checker]]. Permission: P22-3, in force since the Owner merged [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) on 2027-01-02 at 10:07:03 UTC (`7d23b7ccc33d367829d93f29e03c3280a732e6ae`; the merged content is that of the reviewed head `44c6beb`).

**Tools:** Python 3.11.9 (standard library), Git, GitHub CLI (reading), documentation validator. Nothing installed. Docker was not running and was not started. No other agent, no reviewer contacted. Production: no change.

## 1. What was built

Code commit `71b21b5913aa5d01924046ecccc9b305eee372dc`.

| File | SHA-256 | Git blob |
|---|---|---|
| `database/note_vocabulary.py` | `a7e25cc2ba952be429be185cd404063d2a10ad77b564e3ce6f97208ae603136e` | `29b6c26751aa6d894f0b340d9c55209b8bd88289` |
| `database/NOTE_VOCABULARY.md` | `1506eba37bfb945a7ca46e9751a736950c97ef34b5c95b6a4e6b0e26b8954b0a` | `6954b8f009a3124019f4ea59aaa84db1244a44e6` |
| `database/tests/test_note_vocabulary.py` | `8c739ea028fef6974539568cd3dce4da1e719ec05b4a3943cdf042e95c9ea280` | `e31888621673a0220f2b6fb2f34c5ab9a2668180` |

No existing file was changed. The program uses `normalize` of `database/scento_etl.py`, as the contract asks. That file also loads the helper for the local database; the checker calls nothing of it, and a test forbids sockets and other programs while it runs.

## 2. Tests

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

**Order of work:** the first 66 tests were written before the program and failed against an empty one. Counted again with the final 73: 66 fail against an empty program; the other 7 ask that something correct is accepted, or look at the program itself.

**Are the tests strict enough?** All passed at the first run of the program, so the tests were tested: a helper breaks the program in one place at a time, in memory, and runs all tests. First round: 65 of 644 breaks were not noticed. They showed real gaps; for example, the test for the form NFC had never tested NFC. Seven tests were added, others extended and needless conditions removed. **Last round: 634 of 636 noticed.** The two left are the start line of the program, which was run by hand, and a case that only says the same finding twice. The helper is local and no part of the PR.

| Other check | Result |
|---|---|
| 2,000 invented entries | 0.14 seconds |
| 64,000 randomly damaged files (local helper) | Passed or refused, the program never stopped with an error. That a passed one is right was not checked |
| Existing tests without a database: research audit 17, documentation validator 27 | All pass |
| Existing tests that need the local database or the local dataset (`test_foundation`, `test_deferred_performance`, `test_scento_etl`, parts of `test_image_validation`, `test_matching_input`, `test_scento_preview`) | **NOT RUN.** They stop because Docker and the data folder are not available here. None of their files was changed |

## 3. Limits

- Nobody except the author has read the program.
- Irregular plurals and letters such as `ø` are not recognized as a small difference and are refused as Q2.
- The program believes what the file says about people, places, proofs, and whether a list uses an entry.
- A passed file says nothing about the real database (T22-05, U04-MN).
- Who fills the vocabulary, and the rights for its words, are not decided.

## 4. Next action

Publication as a Draft PR, if the Owner allows it. Then a review by somebody who is not the author, with [[IMP-VOC-01_Review_Handoff]], one receipt and the Owner's merge. Beside it: the text for U04-MN may be written now.

`SECURITY_APPROVAL=NO` · `PRODUCTION_MUTATION_PERFORMED=NO` · `OWNER_MERGE_ONLY=YES`
