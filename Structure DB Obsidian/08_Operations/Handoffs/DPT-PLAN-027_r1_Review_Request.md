---
id: DPT-PLAN-027-R1-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: open
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: taking in one picture (U08)

For the Human Owner, who sends it to ChatGPT. Written by the author of the text (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-027_Picture_Intake]], **r1** at [`9f862e1a8da6ccf700bc4c28f1e222e91b6efe8b`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/9f862e1a8da6ccf700bc4c28f1e222e91b6efe8b/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-027_Picture_Intake.md) |
| SHA-256, Git blob | `cf896118289cc70fd9b460d26b0841bd46452ac266b97273707db5bee8799e58`, `31612fc488772b40db5db8114ad7b55f933bfd6f` |
| Base | `main` `7d23b7ccc33d367829d93f29e03c3280a732e6ae` |
| It rests on | [[Post_PR30_Dependency_and_Gate_Map]], row P30-U08; [[Post_PR30_Owner_Decision_Packet]], MEDIA-01 and MEDIA-02; [[Post_PR30_Media_Rights_Readiness]]; [[DPT-PLAN-018_Storage_Contract_Name_and_Brand]], sections 5, 6a, 7 and 8; `database/IMAGE_VALIDATION.md`; `database/migrations` 004 to 006. Not on `main`: DPT-PLAN-025 r3, sections 3, 6 and 9 (branch `plan/dpt-plan-025-picture-delivery`) |

**In short:** a form with a yes for each step; a check that exists already and stays unchanged; a folder in which each file has its SHA-256 as its name; a picture with a source record and a permission of its own; a link that a person decides; an end that really deletes the file.

## Questions

They are Q27-1 to Q27-5 in section 14 of the text.

**Where the author is least sure:**

1. **Section 6.** The rules forbid changing a file to get it through the check. May the maker of an own photo do it before handing it in? It is put to the Owner as an exception. Is that the right way, or does it open a door for other people's files?
2. **Section 8.** The deletion of a file and the row in the database are two steps. Is the entry "to be deleted" enough for every interruption?
3. **Nothing was tried in a database for this revision** (section 12). Z1 to Z6 come from reading.
4. **Section 11.** Part A is said to be independent of U02, U03 and U04, because it touches no database and no real picture.

**Not part of this review:** the security of the role, the functions and the reading of files; any right; any real picture.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q27-1 to Q27-5: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one planning contract for DoomParfum By TK (DPT-PLAN-027), in our existing
conversation. It is U08: how one original picture of a bottle is checked, stored, linked
to a perfume and really deleted again, with a permission of its own for each step.

Start here, it has the exact commit, the questions and the answer form:
"DPT-PLAN-027_r1_Review_Request.md" (branch plan/dpt-plan-027-picture-intake)

Say what you read at which commit, and what you did not run. Accept no picture, right,
building start or merge. This is no security approval and no legal advice.
```

**After a good answer:** the database trial of section 12, if it has not been done by then; the Owner answers P27-1 to P27-4; then the one receipt and the merge.
