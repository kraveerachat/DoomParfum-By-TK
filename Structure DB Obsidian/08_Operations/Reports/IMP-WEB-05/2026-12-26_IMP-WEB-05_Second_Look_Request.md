---
id: IMP-WEB-05-SECOND-LOOK-REQUEST
project: DoomParfum By TK
type: review_handoff
status: prepared
owner: human-owner
updated: 2026-12-26
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: request for the second look (PUBLIC_SAFE)

**Prepared, not sent.** It is sent when three things are true: the listener's answers stand in [[2026-12-24_IMP-WEB-05_Screen_Reader_Sheet]], problems found there are solved or recorded, and the commit with them is on GitHub. The author then puts that commit in place of `FINAL_COMMIT` below.

**Who may answer:** somebody who did not write the change and whom the Owner names. The first review was done by ChatGPT, commissioned by the Owner ([[2026-12-24_IMP-WEB-05_Functional_Source_Review]]); the same reviewer may do the second look. The author, Claude Code, may not, also not in a new session.

## 1. Why it is short

The reviewer read the website code at `b51a976b85f8cbb553318f5362ee8ef5b4064046` and answered ACCEPT WITH FINDINGS. The plan ([[DPT-PLAN-016_Pages_Without_Mock_Data_Plan]], section 11) also wants the reviewer to read the listener's record, which did not exist then. **If the website code is unchanged, no new code review is needed.**

If the listening leads to a correction of code, section 2 no longer prints nothing. Then the author adds the exact difference and its tests here, and the reviewer reads that difference too.

## 2. Is the code the reviewed one?

Both commands must print nothing. On 2026-12-26 they printed nothing for `e95dead51c09314f2ad831897d4b3ba6864b06bd`.

```text
git diff --stat b51a976 FINAL_COMMIT -- web ":!web/tests/read-1-cases" ":!web/tests/read-1-cases.test.ts"
git diff --stat 6816fd1 FINAL_COMMIT -- web/tests/read-1-cases web/tests/read-1-cases.test.ts
```

The files left out of the first command are the 74 test files of IMP-READ-01. They came from `main` (#58) and had their own review.

## 3. Questions

| No. | Question | Where to look |
|---|---|---|
| L-1 | Does the listener's record say who listened (role), with which program and voices, in which language, and what was heard for each line? | The sheet, section 4 |
| L-2 | **U7A-11:** do the words for S-1 to S-7 support the criterion, in English and in Thai? | The sheet, sections 2 to 5; plan, section 10.2 |
| L-3 | **U7A-09, condition 5:** do the words for S-8 show that the perfume name comes first, in both languages? | The sheet, line S-8; plan, section 6 |
| L-4 | **F-02:** foreign words without a language mark on Thai pages. Can it be closed with the words for S-7, or what is still needed? | The sheet, line S-7 and section 6 |
| L-5 | **F-01, U7A-13:** the Owner accepted the test with a second container of the same image as equal evidence. The demo itself was not stopped, on purpose. Is that recorded correctly, and can F-01 be closed? | [[2026-12-24_IMP-WEB-05_Acceptance_Checklist]], "The Owner's decisions" |
| L-6 | **U7A-14:** is the Owner's written confirmation enough for the criterion? | The checklist, part A |
| L-7 | Is anything else missing before the one receipt? | The checklist, "Result" |

**A line that is empty or says NOT RUN is not met.** The reviewer does not guess what was heard.

## 4. The message to send

```text
You are the independent functional reviewer of IMP-WEB-05, Draft PR #56,
https://github.com/kraveerachat/DoomParfum-By-TK/pull/56

This is the short second look after your source review of b51a976
(ACCEPT WITH FINDINGS). Review exactly commit FINAL_COMMIT.

Read on that commit, in "Structure DB Obsidian/08_Operations/Reports/IMP-WEB-05/":
1. 2026-12-26_IMP-WEB-05_Second_Look_Request.md
2. 2026-12-24_IMP-WEB-05_Screen_Reader_Sheet.md (the listener's answers)
3. 2026-12-24_IMP-WEB-05_Acceptance_Checklist.md

Answer questions L-1 to L-7, each with a reason. Check with section 2 that
the website code is the reviewed one. Do not repeat the code review if it is.
Do not infer what a listener heard. An empty line is NOT RUN.

Give one result for FINAL_COMMIT: ACCEPT, ACCEPT WITH FINDINGS or
CHANGES REQUIRED. For each finding: place, effect, severity. Say for F-01 and
F-02 whether they are closed. List what you did not run.
This is no security approval, no Owner decision and no merge permission.
```

## 5. What happens with the answer

1. The report is stored unchanged beside the first one, with its SHA-256.
2. Findings inside the approved task are corrected; the reviewer checks only what changed.
3. **ACCEPT, or ACCEPT WITH FINDINGS that need no change,** and all 14 criteria met: the one receipt is written.
4. The Owner decides about "Ready for review" and the merge.
