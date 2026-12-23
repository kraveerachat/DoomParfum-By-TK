---
id: DPT-PLAN-011-LR08-R5-FINAL
project: DoomParfum By TK
type: review_handoff
status: ready-for-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, review, not-found, public-safe]
source_of_truth: "../../../../README.md"
---

# Localized 404, revision 5: final planning check

**For the reviewer of revision 4,** or another one who did not write the text. About ten minutes: only section 5.1 has new wording. Written by the author (Claude Code); it is not a review.

## 1. The answer to revision 4

ChatGPT checked revision 4 on 2026-12-23: **READY WITH CHANGES.** The result came through the Owner as a summary; there is no separate original file. Continued session, not a fresh one. No code or browser check was run.

| Finding | Reviewer on r4 | Change in r5 |
|---|---|---|
| **LR08-01, first part** | Largely addressed. One explanatory paragraph in r8 §10B still describes a first-response 404 for records | New row in 5.1 with the full replacement of the paragraph "Why this is only a candidate". Records: redirect, then the fixed address returns the 404. Unknown routes: still to be demonstrated |
| **LR08-01, second part** | SP-01 to SP-08 must be named exactly, because r8 uses SP numbers elsewhere too (session rules, §4) | A sentence before the table, and "§10B spike criterion" at every place |
| LR08-02 | Addressed by AC-404-5 and AC-404-7 | No change |
| LR08-03 | Addressed | No change |

The row "Unknown routes" also got one explaining sentence. No rule, criterion, gate or held item changed.

## 2. What to read

| Item | Where |
|---|---|
| **Amendment r5**, section 5.1 | [Commit `3c0a796`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_SUS1_Amendment_LR08_Localized_404.md), SHA-256 `13b8a9373584f2fbbcc3314d45da5082fa53e4b4b7aa46bf0d449d444789192e` |
| All differences from r4 | [r4 to r5](https://github.com/kraveerachat/DoomParfum-By-TK/compare/071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2...3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb); open the amendment |
| Contract r8, §4 and §10B, not edited | [On `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8.md), SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |

The first two links work after revision 5 has been published.

## 3. Questions

1. Does any sentence of r8 §9, §10, §10B, §15 or §16, read together with section 5.1, still say that a record address itself answers 404?
2. Can any SP number in the amendment be mistaken for a session rule of r8 §4?
3. Is it still clear that a merge chooses the method and passes no check, and that the live 404 stays blocked while H-1 and H-2 are open?

**Not asked:** whether H-1 and H-2 are acceptable. That needs a specialized review.

## 4. Answer form

```text
REVIEW: LR-08 amendment r5, final planning check
REVIEWER: <name, or model and version>          DATE:
AUTHORSHIP: I wrote no part of r1 to r5. <yes / no>   EARLIER INVOLVEMENT:
SESSION: fresh | continued
LR08-01: closed in text | open, reason
ANSWERS 1 to 3:
NEW FINDINGS: <clause, problem, proposed wording, blocks yes/no>
RESULT: READY FOR OWNER DECISION L1 | READY WITH CHANGES | NOT READY
This is a planning review. No code was run and no security approval is given.
```

## 5. After the answer

If the result is "ready", the Owner answers **L1**. Then the one receipt follows and the Owner merges #51. Only the merge puts section 5.1 in force. H-1, H-2, UP-G1 and U03 stay open.
