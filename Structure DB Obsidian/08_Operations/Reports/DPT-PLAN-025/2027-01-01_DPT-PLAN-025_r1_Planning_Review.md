---
id: DPT-PLAN-025-R1-REVIEW-RECORD
project: DoomParfum By TK
type: review_record
status: final
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, planning, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review by ChatGPT: showing a picture privately, revision 1 (#68)

Record of a review that the Human Owner handed over on 2027-01-01. **The message is stored unchanged** beside this note as `2027-01-01_DPT-PLAN-025_r1_Planning_Review_Original.txt`: 3,800 bytes, SHA-256 `4d296d1f1fe5e766a273ad2327bcf0f560262d06d3a5f3a1eb62351b59657180`. The author calculated this value from the text as it was pasted; the Owner gave none to compare with. It answers [[DPT-PLAN-025_r1_Review_Request]].

## 1. Result

| Point | Result of the reviewer |
|---|---|
| Text | [[DPT-PLAN-025_Private_Picture_Delivery]], r1 at `d97622aaef46829484f561bb5919cee2566cb711`, read at head `7c625b9a4213d703d026788d003fb515d30d9297` |
| SATISFIED | Q25-1 (as a planning proposal), Q25-3 |
| NOT SATISFIED | Q25-2, Q25-4 |
| **Result** | **CHANGES REQUIRED** |

## 2. What this review is, and what it is not

| Point | State |
|---|---|
| Reviewer | ChatGPT, GPT-6.2, by its own statement. "I wrote none of the reviewed text": YES. Continued conversation with earlier planning reviews of this project |
| Same text | The reviewer names the Git blob `64a766022dbdda130b1615650474ec2842803107`. It is the blob of r1 in this repository. The reviewer did not calculate the SHA-256 |
| **Not run by the reviewer** | The author's trials, the acceptance tests, a security assessment |
| Security | **No approval** |
| `SECURITY_APPROVAL=NO` | Said by the reviewer |

**It accepts no** contract, claim, identity, right, building start, publication or merge.

## 3. The findings, and what the author did

**All five hold.** Each was compared with the merged texts first, and the unclear ones were tried. None is refused.

| Finding | Severity | Subject | Checked | Answer in r2 | Where |
|---|---|---|---|---|---|
| **F25-01** | MEDIUM | Touched contracts, limits under load and the map's wording not named | Holds. The map asks for "boundedstream" tests, and r1 proposed the opposite without saying so | One table with every touched text and what an amendment has to say; the map's wording needs its own yes and counts until then. Limits for memory, time and places, to be measured. #43 is not changed | 2; P25-3; T25-05, T25-10 |
| **F25-02** | **HIGH** | Publication not bound to the exact link, version, permissions, bytes and credit; end dates change no row | Holds. The version of r1 did not contain the link between perfume and picture | The version binds link, file, permissions, credit and name. The earliest end date is a deadline at each step and is compared again in the confirmation. The description has its own decision: no word about a picture that may not be shown | 3; 4; 5; T25-02, T25-16 |
| **F25-03** | MEDIUM | `asset_use_valid` is not the same decision | Holds. The function also accepts a file that was only stored, other formats and changed copies | One direction only: what the view shows, the function must allow. Shared and additional conditions stand in two columns and are tested apart | 3; T25-01 |
| **F25-04** | MEDIUM | `Sec-Fetch` is no permission; missing headers, order, store and browsers open | Holds | Every call is decided on its own. The headers are an additional filter; missing means 404. Order of refusals, expected behaviour of the store and the browsers to be tried are written down | 6; T25-08, T25-09 |
| **F25-05** | MEDIUM | MEDIA-01 and MEDIA-02 not kept apart for each file | Holds | Table of what each one allows, and one permission for each file and each step: fetch, store, backup, link, show. Today there is none | 9; T25-17 |

r2 is commit `2bc9d67657aa5c58b3a6a155b1b055f227031f79`, SHA-256 `5a0e917fd881e589bd16de2e35b77b118d382c6a1680de8b326bc29047204936`. Before the publication the revision label in the header was corrected (it still said r1); no other line changed: commit `26e159d642f043bca2d184d79e55015b48fd1c2e`, SHA-256 `a234a8f179357cb11fcafa227ebda7afbcebd87a64bd02ea9c9659205dc28711`. **Answered is not closed:** the reviewer decides that, [[DPT-PLAN-025_r2_Delta_Review_Request]].
