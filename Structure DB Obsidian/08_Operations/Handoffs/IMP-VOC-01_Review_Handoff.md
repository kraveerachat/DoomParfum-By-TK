---
id: IMP-VOC-01-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, implementation, notes, vocabulary, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Please review: the checker for vocabulary files (IMP-VOC-01)

For the Human Owner, who sends it to a reviewer that did not write the program. Written by the author (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Program | [note_vocabulary.py](https://github.com/kraveerachat/DoomParfum-By-TK/blob/71b21b5913aa5d01924046ecccc9b305eee372dc/database/note_vocabulary.py), 525 lines |
| Guide | [NOTE_VOCABULARY.md](https://github.com/kraveerachat/DoomParfum-By-TK/blob/71b21b5913aa5d01924046ecccc9b305eee372dc/database/NOTE_VOCABULARY.md) |
| Tests | [test_note_vocabulary.py](https://github.com/kraveerachat/DoomParfum-By-TK/blob/71b21b5913aa5d01924046ecccc9b305eee372dc/database/tests/test_note_vocabulary.py) |
| Code commit | `71b21b5913aa5d01924046ecccc9b305eee372dc` |
| Rules | [DPT-PLAN-022 r2](https://github.com/kraveerachat/DoomParfum-By-TK/blob/71b21b5913aa5d01924046ecccc9b305eee372dc/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-022_Notes_and_Materials_Contract.md), sections 4, 8 and 10 (T22-01 to T22-07) |
| Own decisions of the author | [[IMP-VOC-01_Vocabulary_Checker]], E1 to E9 |

To run it, with Python 3.11 and nothing else, from `database/tests`:

```text
python -m unittest test_note_vocabulary
```

## Questions

| No. | Question |
|---|---|
| V-1 | Does the program refuse everything that section 4 refuses: signs, Q1 to Q4, B1 to B3, "no word twice", K1 to K6, V1 to V3, second person? |
| V-2 | Does it refuse, or silently allow, something that section 4 decides otherwise? |
| V-3 | Do E1 to E9 stay inside the contract, or does one of them need a change of the contract? |
| V-4 | Is there a file that breaks a rule and still passes? Please give the smallest example |
| V-5 | Is it true that it touches no database, no network and no real data? |

**Where the author is least sure:** E5 (an honest irregular plural is refused), E8 (a relation can never just end), and the two-step case: an entry is joined into another one and later brought back.

**Not part of this review:** security approval, a real word, the rights, U04-MN.

## Answer form

```text
REVIEWER: model and version, or name; "I wrote none of the reviewed code": yes or no
READ AT:  commit; what could not be opened
RUN:      commands and results, or "nothing was run"

V-1 to V-5: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, file and line, what goes wrong, smallest example
RESULT:   ACCEPT / ACCEPT WITH FINDINGS / CHANGES REQUIRED
```
