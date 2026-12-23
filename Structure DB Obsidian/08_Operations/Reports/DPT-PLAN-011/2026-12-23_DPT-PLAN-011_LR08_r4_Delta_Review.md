---
id: DPT-PLAN-011-LR08-R4-DELTA
project: DoomParfum By TK
type: review_handoff
status: ready-for-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, review, not-found, public-safe]
source_of_truth: "../../../../README.md"
---

# Localized 404, revision 4: check of the changes

**For the reviewer who read revision 3,** or another one who did not write the text. Only the changes need a check. Written by the author (Claude Code); it is not a review.

## 1. What to read

| Item | Where |
|---|---|
| **Amendment r4**, sections 3 to 6 | [Commit `071e1cb`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_SUS1_Amendment_LR08_Localized_404.md), SHA-256 `d9e995e7c4f1dfcc9a6d8c2ce4829f0d4aabd672766ae6f0b8cc7c9d85cd2315` |
| All differences from r3 | [r3 to r4](https://github.com/kraveerachat/DoomParfum-By-TK/compare/fe4c757e532a84f38525ad948de2bff6856ddbbf...071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2). In the list of files, open the amendment; the rest is records and `main` |
| Accepted contract r8, sections 9, 10, 10A, 10B, 15 and 16 | [On `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8.md). Not edited |
| The review of r3 | [[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]]; section 3 of the stored original |

## 2. Finding by finding

| Finding | Answer in r4 | Place |
|---|---|---|
| **LR08-01, blocks planning closure.** §10B, SP-01, SP-03 and SP-08 were not fully adapted | **Done.** New full text for "Unknown records", SP-01, SP-03, SP-08 and the blocker rule. The rows for §9, the option table, APP03-T10 and §16 are named too. SP-02 and SP-04 to SP-07 are unchanged | 5.1 |
| The same: do not mark a check as passed | **Done.** The live 404 stays BLOCKED until the amended SP-01 to SP-04 pass and are accepted | 5.1, LR-08 and the text below the table |
| **LR08-02, should change.** Both languages; two ways to arrive; Back button | **Done** | AC-404-5, AC-404-7 |
| **LR08-03, should change.** "Same page as an unknown address" was designed, not measured | **Done.** Marked in the comparison. The evidence section lists what was not measured, including JavaScript off in English | 3, 4, AC-404-4 |
| Questions 3 and 4 on data exposure are reserved for specialized review | **Taken out of the text in force** and kept as held items H-1 and H-2 | 5.2 |

## 3. Questions

1. Does section 5.1 name every place in r8 that speaks about the 404 of a record? The author searched r8 for `404`, `notFound`, `LR-0`, `SP-0` and `not-found`.
2. Do LR-03, LR-08, SP-01, SP-03 and SP-08 now say the same thing?
3. Is it clear that a merge chooses the method and passes no check?
4. Is it clear that the live 404 stays blocked while H-1 and H-2 are open?

**Not asked:** whether H-1 and H-2 are acceptable. That belongs to a specialized review, which is not commissioned here.

## 4. Answer form

```text
REVIEW: LR-08 amendment r4, check of the changes
REVIEWER: <name, or model and version>          DATE:
AUTHORSHIP: I wrote no part of r1 to r4. <yes / no>   EARLIER INVOLVEMENT: <e.g. review of r3>
SESSION: fresh | continued
SHA-256 COMPUTED BY ME: <or: read on GitHub>
LR08-01: closed in text | open, reason      LR08-02: ...      LR08-03: ...
ANSWERS 1 to 4:
NEW FINDINGS: <clause, problem, proposed wording, blocks yes/no>
RESULT: READY FOR OWNER DECISION L1 | READY WITH CHANGES | NOT READY
This is a planning review. No code was run and no security approval is given.
```

## 5. After the answer

If the result is "ready", the Owner answers **L1**. Then the one receipt for this amendment follows, and the Owner merges #51. Only the merge puts section 5.1 in force. H-1, H-2, UP-G1, U03 and the other gates stay open.
