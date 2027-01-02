---
id: DPT-PLAN-026-R1-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: open
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: storing the notes of a perfume (U04-MN)

For the Human Owner, who sends it to ChatGPT. Written by the author of the text (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-026_Storage_Contract_Notes]], **r1** at [`a0b7412716dbdccfc5627e1c14647fc4120f95e0`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/a0b7412716dbdccfc5627e1c14647fc4120f95e0/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-026_Storage_Contract_Notes.md) |
| SHA-256, Git blob | `372abd44dfa8f468620cb4026329dcd973c1f72bcb283a14c854f6d7fcafa4ed`, `b51bdbe49660ceeea8045a37c158dacb0ac8777f` |
| Base | `main` `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| It rests on | [[DPT-PLAN-022_Notes_and_Materials_Contract]], sections 4, 5 and 7; [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]], sections 2, 5, 6, 6a, 7 and 8; [[DPT-PLAN-019_Read_Contract_Name_and_Brand]], sections 2, 4 and 5; [[Post_PR30_Canonical_Field_Review_Packet]], operation M5; `database/migrations` 001 to 008 |

**In short:** a vocabulary version and the note list of one perfume are each written in one step. The list has its own source record, its own permission and its own evidence table, so that its end never touches the name. For each word the permissions behind it are stored. A role of its own writes, with four functions.

## Questions

They are Q26-1 to Q26-5 in section 14 of the text.

**Where the author is least sure:**

1. **Nothing was tried for this revision** (section 12). D1 to D8 come from reading. A trial with a throw-away database is still missing.
2. **Section 9.** The numbers come from the trial of DPT-PLAN-022, on one computer. 200 and 500 are chosen by the author.
3. **Section 6.** If people choose the maker's list, this version cannot store it. Is that limit acceptable, or does it make the rule L3 worthless?
4. **Section 8, N7.** It can hide a layer although every permission is valid, because READ-1 has room for one origin only.

**Not part of this review:** the security of the role and the functions (an independent security review is a condition of building); a real word, list or permission.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q26-1 to Q26-5: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one planning contract for DoomParfum By TK (DPT-PLAN-026), in our existing
conversation. It is the second part of U04: how a reviewed vocabulary and the note list
of a perfume are stored, so that a problem with notes never hides the name of a perfume.

Start here, it has the exact commit, the questions and the answer form:
"DPT-PLAN-026_r1_Review_Request.md" (branch plan/dpt-plan-026-storing-notes)

Say what you read at which commit, and what you did not run. Accept no claim, identity,
word, right, building start or merge. This is no security approval.
```

**After a good answer:** the trial of section 12, if it has not been done by then; the Owner answers P26-1 to P26-3; then the one receipt and the merge.
