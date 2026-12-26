---
id: IMP-WEB-05-FUNCTIONAL-SOURCE-REVIEW
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: functional source review by ChatGPT, 2026-12-24 (PUBLIC_SAFE)

Commissioned and handed over by the Human Owner. **The report is stored unchanged** beside this note as `2026-12-24_IMP-WEB-05_Functional_Source_Review_Original.txt`: 10,804 bytes, SHA-256 `62bfc16902dd129c904c68b264d2887782ac8180bf328823d1b763e1ecf22553`, equal to the value the Owner gave. Only the file name was changed.

## 1. Result

**ACCEPT WITH FINDINGS, for the source review only. Final acceptance stays PENDING.** No change of the source is required. Read: code `b51a976b85f8cbb553318f5362ee8ef5b4064046`, published head `ed13eeb495f654b52ef626256d70a7fb55fc9040`.

| Finding | What the reviewer says | State after S2 |
|---|---|---|
| **F-01** | U7A-13 names the accepted demo. Another container of the same image is not literally that demo. S1 should not have called the criterion PASSED | **OPEN: Owner decision.** The criterion is now PARTIAL. Decision 3 of [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]] |
| **F-02** | The automatic test for "marked foreign words" looks only at Thai letters. It does not show correct speech or all foreign words | **OPEN: a person listens.** The test is not used as evidence for this. The places to listen to are now listed in S-7 |
| **F-03** | Test results, pictures and logs are the author's evidence. P16-DN01 is a decision of the Owner | **RECORDED.** The results stay marked as the author's. Decision 2 of the checklist |

Only the reviewer or the Owner can close a finding. The author closes none.

## 2. The reviewer's view of the criteria

| Criteria | Reviewer |
|---|---|
| U7A-01 to -08, -10, -12 | Supported on source and author evidence; U7A-04 and -05 bounded. The T4 change is acceptable under C16-04 |
| U7A-09, -11, -14 | NOT RUN in full |
| U7A-13 | PARTIAL, Owner decision on the evidence |

The reviewer also compared all 44 text pairs and PN-1 with the plan: no difference.

## 3. Limits stated by the reviewer

| Point | State |
|---|---|
| Independence | Not an author of the code. **Not a fresh session;** earlier discussions and planning reviews may be background |
| Not run by the reviewer | Any build, unit or browser test, planted content, screenshots, screen reader, phone, Firefox, Safari |
| Not a | Security review, G-IND, line-by-line audit, or Owner decision |
| Permission | None: not Ready for Review, no receipt, no merge, no live use |

## 4. Check of the report by the author

- The commits, the base and "two more commits, nine files, no web file" equal the repository. The plan commit is right.
- **One small difference:** the report speaks of all 42 changed web files. Git counts 43, or 42 without `web/README.md`. The report has no list, so the cause is not proven.

## 5. Still missing from this review

The plan (section 11, "Review") also wants the reviewer to read the record of the person with the screen reader. That record does not exist yet. **After the checks by people a short second look is needed:** the filled-in checklist, the decision on U7A-13, and the final commit. A new review of the code is not needed while `web/` stays the same.
