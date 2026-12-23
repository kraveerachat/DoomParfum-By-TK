---
id: DPT-PLAN-011-LR08-R3-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-not-commissioned
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning-amendment, not-found, review, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Localized 404, revision 3: handoff to the planning reviewer

**For a reviewer who has only this file and the public repository**, for example ChatGPT. Written by the author (Claude Code). It is not a review. The Human Owner commissions the review and decides afterwards.

## 1. The question

When a real perfume record is missing, the website must answer with an honest 404 in the right language. The normal function of Next.js 16.4.6 sends an empty page. The amendment proposes **option R:** the record address redirects (307) to one fixed address, and that address answers with a complete 404.

**Is the proposed text correct, complete and safe to put in force?** You review a plan. Nothing is built.

| Read | Exact file |
|---|---|
| 1. Amendment r3, sections 3, 5 and 6 | [Published at `fe4c757`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/fe4c757e532a84f38525ad948de2bff6856ddbbf/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_SUS1_Amendment_LR08_Localized_404.md), SHA-256 `265cce1f28c2cce312335e483c8cbaf59925984dbbcdaa6425f256c534aa3f0c` |
| 2. Accepted contract r8, sections 9, 10, 10A, 10B | [On `main`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/12f829a4e07907031d65060aceaef2b9aa1fa5a4/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r8.md), SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` |
| 3. Measurements for R and S | [Evidence 2](https://github.com/kraveerachat/DoomParfum-By-TK/blob/fe4c757e532a84f38525ad948de2bff6856ddbbf/Structure%20DB%20Obsidian/08_Operations/Test_Evidence/DPT-PLAN-011/2026-12-22_LR08_Localized_404_Evidence_2.md) |
| 4. Measurements for the normal function | [Evidence 1](https://github.com/kraveerachat/DoomParfum-By-TK/blob/fe4c757e532a84f38525ad948de2bff6856ddbbf/Structure%20DB%20Obsidian/08_Operations/Test_Evidence/DPT-PLAN-011/2026-12-22_LR08_Localized_404_Evidence.md) |

Both hashes are those of the files as stored in Git. A Windows checkout can change line endings and then shows another hash.

## 2. What the author checked on 2026-12-23

Revision 3 was read again against r8 and the two evidence files. No new measurement.

| Statement in r3 | Evidence | Covered? |
|---|---|---|
| Missing record: 307, then a complete 404, English and Thai | Measured on the server | Yes |
| The same when the service is 1.5 s late | Measured | Yes |
| Complete without JavaScript | Server answers in both languages. In the browser only the **Thai** page was opened with JavaScript off | Mostly |
| Two missing records give the same redirect | Equal apart from the requested address | Yes |
| The final page equals the page of an unknown address | Follows from the design, because the fixed address is itself an unknown page. Measured for S, **not directly for R** | **No.** AC-404-4 will test it |
| Every cause (hidden, denied, revoked, expired) looks the same | Only "does not exist" was simulated | **No.** AC-404-1 will test it |
| Links inside the app show the right page | Seen in both browsers. The status of the background request was not recorded | Partly |
| Costs of R: first answer is not 404, address changes, reload does not try again | Stated in sections 1 and 3 | Yes |
| Final answer is never 200 | LR-03, LR-08, AC-404-1, AC-404-2 | Yes |

The tradeoff and the twelve acceptance criteria are stated clearly enough to test. All twelve are SPECIFIED, NOT RUN.

## 3. Points found by the author. Please judge them

Revision 3 was **not** changed, so that you review the published bytes.

| No. | Point | Proposed wording, if you agree |
|---|---|---|
| **O-1** | r8 §10B still says that the record page calls `notFound()`, and its rule keeps the 404 blocked until SP-01 to SP-04 pass. Section 5 changes LR-08 but does not name these places, so two sentences would contradict each other | New row, "§10B, 'Unknown records' and blocker rule": "Read as LR-08: the record page uses `redirect()`. The blocker rule is settled for the 404 method only; SP-02 and SP-04 to SP-08 stay" |
| **O-2** | For links inside the app, r3 does not say which status the background request must have | Add to AC-404-7: "The background request reveals no cause. Its status and headers are recorded and are the same for all causes" |
| **O-3** | AC-404-5 asks for the check without JavaScript but does not say "in both languages" | Add "in English and Thai" |

O-1 should be settled before the merge. O-2 and O-3 can also be settled in the live task.

## 4. Questions

1. Is a temporary redirect plus a real 404 an honest answer, or must the record's own address answer 404 (option S)?
2. Do LR-03, LR-06, LR-08 and the §10A rule fit together and to the rest of r8?
3. An unknown page answers 404 at once, a missing record answers 307 first. So a visitor can see that an address has the *form* of a record. The author sees no secret in that, because the form is public. Do you agree?
4. Is it right that the requested address may stand in the hidden body of the redirect?
5. Are the twelve criteria enough? Is one missing?
6. O-1 to O-3: agree, or other wording?

**Fixed, not open:** no status 200, no list of records in the proxy, no service call from the proxy, no experimental function.

## 5. Answer form

```text
REVIEW: DPT-PLAN-011, LR-08 amendment r3, planning review
REVIEWER: <name, or model and version>          DATE:
AUTHORSHIP: I wrote no part of r1 to r3. <yes / no>   EARLIER INVOLVEMENT: <or none>
FILES REVIEWED, SHA-256 COMPUTED BY ME: <or: read on GitHub at the commits above>
ANSWERS 1 to 6:
FINDINGS: <severity, clause, proposed wording, blocks approval yes/no>
RESULT: READY FOR OWNER APPROVAL | READY WITH CHANGES | NOT READY
This is a planning review. No code was reviewed and no security approval is given.
```

## 6. After the answer

| Result | Next |
|---|---|
| Ready for approval | The Owner answers L1. Then receipt and the Owner's merge of #51; only the merge puts the text in force |
| Ready with changes | The author writes r4 with exactly these changes; the reviewer confirms them; then as above |
| Not ready, or S preferred | New plan. S also needs a security review and another Docker build |

Until the merge, r8 applies unchanged and live record pages stay blocked. After it they still need UP-G1, U03 and the other gates.
