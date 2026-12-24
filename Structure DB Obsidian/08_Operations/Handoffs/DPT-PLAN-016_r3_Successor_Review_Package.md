---
id: DPT-PLAN-016-R3-PACKAGE
project: DoomParfum By TK
type: review_handoff
status: pending-second-check
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, frontend, live-pages, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-016 revision 3: changed parts and answers

For the reader of the second check. Written by the author (Claude Code); it is not a review. **State: PENDING.** Only what changed since revision 2 is listed. Everything else in the plan is the same.

| | Commit | SHA-256 of the plan |
|---|---|---|
| Revision 2, reviewed | `7ed0f7a61d7b21ac7fb3b24b38bb56a10ecee1a5` | `47272e7adc0ff4d31e62af0804b870f6ad5b2e6c45949089b61dc74128c3d762` |
| **Revision 3, to check** | `07b1fa48d6a67d6291bf73bb4b33ee9715829a7d` | `5c797dd24d5fc30c409e96f929e4951a601e46af736230708a886e550273cc75` |

First review and its limits: [[2026-12-23_PR54_PR55_Bounded_External_Review]].

## 1. Answers to the findings

### P16-A01: the preview must identify itself

New section 5.6. The Owner chose the words on 2026-12-23:

> EN: Local preview — no real fragrance data
> TH: ตัวอย่างเว็บไซต์บนเครื่องนี้ — ไม่มีข้อมูลน้ำหอมจริง

- It is the first text of the content on the four pages, each search state, the 404 page and the failed pages. It is readable without JavaScript and cannot be closed.
- It has its own number, **PN-1**, outside the 44 live texts. LT-28 stays and stands below it.
- **U7A-02 now begins:** "PN-1 is on every page named in section 5.6 and in no other build." U7A-06 excludes it from `live`. New stop rule: if it is missing on a page or appears in another build, the preview is not shown.

### P16-A02: no paging where there is none

- **LT-17 is left out of the preview** until paging exists. Its approved words are unchanged; section 12 marks it "No: until paging exists". The list under LT-16 then holds LT-18, which says "once they have been reviewed".
- **Same fault, found by the author:** the V1.2 text for an old search address says "Pages of results are kept for a short time only". In the preview such an address now shows LT-41 and LT-42.

### P16-A03: evidence

| Point | Now |
|---|---|
| Without JavaScript | Section 10.1: cases N-1 to N-7 for pages, moving, empty, refused and old search, language links and 404; both languages, two widths, two browsers. The extras that need JavaScript are listed |
| Screen reader | Section 10.2: lines S-1 to S-8, done by a person, with the words heard. S-8 is condition 5 of WEB-01. Automatic tools do not replace them. What nobody did is NOT RUN and keeps U7A-11 open |
| Phone | Section 10.3: a real phone cannot open the preview, because it answers only on this computer, and that limit stays. Phone size (375 px) is recorded as "phone size, not a real phone". U7A-14 stays open until the Owner says in writing whether that is enough |
| "First byte" | "The first HTTP response already holds the complete page in the right language" (section 3.1, U7A-01) |

### P16-A04: consistency

| Point | Now |
|---|---|
| "46 selected perfumes" | "The 46 claims of the pilot (43 DEFER, 3 UNKNOWN, 0 ACCEPT)" |
| Branch | `feat/imp-web-05-pages-without-mock-data` |
| Ports | V1.2 demo: 3000, untouched. Preview: 3100, with its own Compose file, container and image. Both run at the same time (U7A-13) |
| Both directions | Section 8, point 4: neither `mock` nor `live` contains the empty source, PN-1 or another preview text. U7A-05 needs both directions and both counter-checks, in all three builds |
| Compared texts | U7A-02 compares texts written for the website. It does not compare what a visitor types, values the website fills in, or browser messages |

## 2. Three points found by the author

1. **Old search address:** see P16-A02.
2. **`src/app/global-error.tsx`,** the page for a completely failed website, has two sentences about "this mock" written directly in the code, so the check of the text files had missed them. The preview shows PN-1, the V1.2 title, LT-32 and the V1.2 buttons there, in both languages (section 5.2). The search of section 8 looks for the two sentences.
3. **Language links** keep a jump target only with JavaScript. Revision 2 said otherwise (section 5.4).

**Left as it is, for the reader to judge:** the V1.2 text for a refused search says "Check the search text and the options you chose". The preview has no options. The sentence is approved and still helps, so no new wording is proposed.

## 3. Not changed

The four directions P16-1 to P16-4, the five conditions and the stop rule for the 404 page, the closed `live` build, C16-01 to C16-04, the 44 approved pairs (compared again: 44 of 44), the V1.2 records and receipt. Nothing is built.

## 4. Message for the reader

The Owner sends it after the publication. `<HEAD55>` stands for the commit that contains this page, which the page itself cannot know; the message with the finished address is handed over with the publication packet.

```text
You are asked for a short second check of one plan. Please check only what changed
since the review of 2026-12-23. You must not have written any part of the plan. The
reader of revision 2 may do it. No account, code or private file is needed.

CHANGED PARTS AND ANSWERS (this page is enough to start):
https://github.com/kraveerachat/DoomParfum-By-TK/blob/<HEAD55>/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-016_r3_Successor_Review_Package.md
PLAN, revision 3, commit 07b1fa48d6a67d6291bf73bb4b33ee9715829a7d:
https://github.com/kraveerachat/DoomParfum-By-TK/blob/07b1fa48d6a67d6291bf73bb4b33ee9715829a7d/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-016_Pages_Without_Mock_Data_Plan.md

  C1 P16-A01: is the preview notice clear enough, on every page, and only there?
  C2 P16-A02: is no feature described any more that the preview does not have?
  C3 P16-A03: are the cases without JavaScript, the lines for a person with a
     screen reader and the meaning of "phone" sufficient and honest?
  C4 P16-A04: unit, branch, ports, both directions of the build check, compared texts?
  C5 The three points the author found: solved, without a new contradiction?
  C6 Did any changed part touch the live build, a protection rule or one of the
     44 approved texts?

RESULT: READY | READY WITH CHANGES | NOT READY
For each finding above: closed / not closed, and why. New findings: number, blocks /
should change / note, section, wording. Also say: who you are or which model and
version, whether the session is new, what you knew before, and what you could not
check. A result does not approve building.
```
