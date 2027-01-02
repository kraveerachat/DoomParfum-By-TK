---
id: DPT-PLAN-025-R2-DELTA-REQUEST
project: DoomParfum By TK
type: review_handoff
status: ready
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Five corrections to confirm: F25-01 to F25-05 in the plan for showing a picture privately

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-025_Private_Picture_Delivery]], **r2** at [`26e159d642f043bca2d184d79e55015b48fd1c2e`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/26e159d642f043bca2d184d79e55015b48fd1c2e/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-025_Private_Picture_Delivery.md) |
| SHA-256, Git blob | `a234a8f179357cb11fcafa227ebda7afbcebd87a64bd02ea9c9659205dc28711`, `d021c7cdaacefc157bc5aaa4cd4718cda1f04ac8` |
| Reviewed before | r1 at `d97622aaef46829484f561bb5919cee2566cb711`: `CHANGES REQUIRED`, [[2027-01-01_DPT-PLAN-025_r1_Planning_Review]] |
| Only the difference | [r1 to r2](https://github.com/kraveerachat/DoomParfum-By-TK/compare/d97622aaef46829484f561bb5919cee2566cb711...26e159d642f043bca2d184d79e55015b48fd1c2e) |
| PR | [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68) |
| **Unchanged, not to be read again** | **Section 1,** and the rows of section 7 apart from the new one |

**Before the publication** the revision label in the header was corrected (it still said r1); no other line changed. Report S48 was written earlier and names the version before, `2bc9d67`. This page counts.

## The findings and the answers

| Finding | Asked by the reviewer, in short | Answer in r2 | Where |
|---|---|---|---|
| **F25-01** MEDIUM | Touched contracts, limits under load and the map's wording not named | One table with every touched text and what an amendment has to say; the map's wording needs its own yes and counts until then. Limits for memory, time and places, to be measured. #43 is not changed | 2; P25-3; T25-05, T25-10 |
| **F25-02** HIGH | Publication not bound to the exact link, version, permissions, bytes and credit; end dates change no row | The version binds link, file, permissions, credit and name. The earliest end date is a deadline at each step and is compared again in the confirmation. The description has its own decision: no word about a picture that may not be shown | 3; 4; 5; T25-02, T25-16 |
| **F25-03** MEDIUM | `asset_use_valid` is not the same decision | One direction only: what the view shows, the function must allow. Shared and additional conditions stand in two columns and are tested apart | 3; T25-01 |
| **F25-04** MEDIUM | `Sec-Fetch` is no permission; missing headers, order, store and browsers open | Every call is decided on its own. The headers are an additional filter; missing means 404. Order of refusals, expected behaviour of the store and the browsers to be tried are written down | 6; T25-08, T25-09 |
| **F25-05** MEDIUM | MEDIA-01 and MEDIA-02 not kept apart for each file | Table of what each one allows, and one permission for each file and each step: fetch, store, backup, link, show. Today there is none | 9; T25-17 |

**Where the author is least sure:**

1. **Section 4 was changed beyond the findings, and Q25-3 was satisfied before.** Two requests for one page break "One service read for each request" (AC-404-10), which is in force. The website's author saw it. r2 has one page request with two parts: the unchanged READ-1 answer, and the description. Please answer Q25-3 again.
2. **If only the picture's permission ends, the whole page answer is refused once (503)** and the next loading works. Simple and strict; the other way would be to take a part out after the look.
3. **Missing `Sec-Fetch` means no picture (section 6).** It can cost an old browser its picture, never the page.

**Trial by the author, no acceptance evidence:** 29 of 29 cases with invented data and a throw-away database: link removed and made again, end date passing without a changed row, and the cases in which the function says yes and the view no. The page request and the limits under load were not part of it.

**Not part of this review:** the security of the design. That needs a technical reviewer before building starts.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F25-01 to F25-05: CLOSED / NOT CLOSED, each with the reason
Q25-2, Q25-3, Q25-4: SATISFIED / NOT SATISFIED
Did r2 weaken Q25-1? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm five corrections in the plan for showing a picture privately of DoomParfum By TK
(DPT-PLAN-025), in our existing conversation: findings F25-01 to F25-05 on revision 1.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-025_r2_Delta_Review_Request.md" (branch of PR #68)

Read sections 2 to 6, 8 to 11 of revision 2. Say CLOSED or NOT CLOSED with the reason, what you
read at which commit, and what you did not run. Accept no claim, identity, right, building
start or merge. This is no security approval.
```

**After a good answer:** the Owner answers the questions P25, then the one receipt and the merge. **Building still waits** for everything that the plan names.
