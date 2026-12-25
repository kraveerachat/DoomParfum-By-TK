---
id: DPT-PLAN-019-R4-CONFIRMATION-REQUEST
project: DoomParfum By TK
type: review_handoff
status: answered
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Two corrections to confirm: F19-R3-01 and F19-R3-02 in the read contract

For the Human Owner, who sends it to ChatGPT. Written by the author of the plan (Claude Code); **it is not a review.**

**Answered** on 2026-12-25: both findings closed, r4 ACCEPT AS PLANNING, [[2026-12-25_DPT-PLAN-019_r4_Confirmation]]. It is not sent again.

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-019_Read_Contract_Name_and_Brand]], **r4** at [`6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/6f4b4d79955f4806dbd6b0cfdf4068481ece6d58/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-019_Read_Contract_Name_and_Brand.md) |
| SHA-256, Git blob | `ff2d5c6366f5ba5569f014e46fbe6412aac425f1b3013f8f8590ce8debc91bcd`, `7b5082e4c86a3e8910ae749b8159d0f232b17944` |
| Reviewed before | r3 at `d7072748a7b83f41c73df2cbc29ffb6de474e587`, [[2026-12-25_DPT-PLAN-019_r3_Delta_Review]] |
| Only the difference | [r3 to r4](https://github.com/kraveerachat/DoomParfum-By-TK/compare/d7072748a7b83f41c73df2cbc29ffb6de474e587...6f4b4d79955f4806dbd6b0cfdf4068481ece6d58). It also shows notes about the earlier review, which are not part of the question |
| PR | [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) |
| **Unchanged** | Sections 1, 3 to 10, 13 and 15, with MC-2; in section 2 everything except two paragraphs after E4 |

## The findings and the answers

| Finding | Asked by the reviewer | Answer in r4 | Where |
|---|---|---|---|
| **F19-R3-01** | Name the exact exceptions in the question itself | P19-3 has its own block with two exceptions: (a) characters newer than Unicode 15.0; (b) Σ together with ʕ or ˤ | 14 |
| | Tell the tested set from "every text" | Said in the question and in a section "What this shows, and what not". Another difference would be a defect, not a part of the exception | 11a, 14 |
| | A set that can be built again, with its expected exceptions | A listing, five parts, 1,702,055 texts, SHA-256 of each part, and the 8 expected texts by code point | 11a |
| | P17-1 and T19-18 unchanged without the Owner | Both stay. T19-18 is NOT SATISFIED. A yes changes only its wording; the building task still has to show it | 11, 11a |
| **F19-R3-02** | T19-06 covers E4, with every required entry present and within its limits | Three ways to fail: at the brand's own fact, at both facts alike, and in the brand's own name | 11 |

**Corrected by the author, please look at it:**

1. r3 said that all 8 texts have the one letter U+0295. Four of them have U+02E4, which becomes U+0295.
2. "Present" is now defined: at least one character that is not a space. The sketch of the trial lets a credit of only spaces through; T19-06 says so.
3. If the same entry is missing at both facts of the brand, the whole perfume is hidden, because name and link rest on one record. Section 2 says this now.

**Trial by the author, no acceptance evidence:** 42 of 42 cases for E4; the letters measured with the exact set. The 139 cases of r3 were not repeated, because the sketch is unchanged.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

F19-R3-01, F19-R3-02: CLOSED / NOT CLOSED, each with the reason
Q19-5:    SATISFIED / NOT SATISFIED
P19-3:    is it now put to the Owner correctly and completely? yes / no
Did r4 materially change Q19-1 to Q19-4 or MC-2? yes / no
NEW FINDINGS, only in changed parts: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please confirm two corrections in the read contract of DoomParfum By TK (DPT-PLAN-019), in
our existing conversation: findings F19-R3-01 and F19-R3-02 on revision 3.

Start here, it has the exact commits, the answer to each point and the answer form:
"DPT-PLAN-019_r4_Confirmation_Request.md" (branch of PR #61)

Read only what changed in revision 4: the two paragraphs after E4 in section 2, T19-06 and
T19-18 in section 11, section 11a, and P19-3 in section 14. Say CLOSED or NOT CLOSED with
the reason, what you read at which commit, and what you did not run. Accept no claim,
identity, right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers three questions at once, [[DPT-PLAN-019_Owner_Decision_Packet]].
