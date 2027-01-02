---
id: DPT-PLAN-027-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, media, storage, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-027 S1: the plan for taking in one picture is written (PUBLIC_SAFE)

2027-01-02. Claude Code, author. **Result: the first text for U08 exists. Its file part was tried with invented pictures, its database part was not. Nobody else has reviewed it, and it is LOCAL_ONLY.** It fetches, stores and approves no picture and completes no unit of BIG-01.

**Task:** [[DPT-PLAN-027_U08_Picture_Intake]]. **Tools:** Git, documentation validator; for the trial Python, Pillow, FFmpeg and Windows' own picture functions, all of them already on the computer. Nothing installed. Docker was not running and was not started. No other agent, no reviewer contacted. Production: no change.

## 1. What was done

| Step | Result |
|---|---|
| Publication r41, before this session | The Owner's word "Publish both", 2027-01-02T10:34:41Z: new Draft [#71](https://github.com/kraveerachat/DoomParfum-By-TK/pull/71) for DPT-PLAN-026 at `0d84666a9457df9df943f52562a35b0a444e4593`, and [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) at `015c213e5ae36a75d8ddbc94bec0e1eb201a599a`. Read back. **That permission has ended** |
| Read | The map, row P30-U08; MEDIA-01 and MEDIA-02; the retained list of pictures; the existing check and its guide; migrations 004 to 007; DPT-PLAN-018, 024, 025, 026 |
| Tried | Section 12 of the text: saving a photo, sizes, storing in a folder |
| Written | [[DPT-PLAN-027_Picture_Intake]] r1, commit `c5edc3dd75c79562e28b237223d9770126bdad2d`, SHA-256 `d16459fbae86ec6d1ccb1e72d2529410a189076a10285d95fd239c2d6dbbbb67`; request [[DPT-PLAN-027_r1_Review_Request]] |

## 2. What was found

- **The two pictures that MEDIA-01 names cannot be the first ones to be shown.** They show an oil vial and a ginger root. The plan for showing (DPT-PLAN-025) is for bottles only. Of six bottle leads none can be used today.
- **The existing check refuses 7 of 8 ordinary ways to save a photo as PNG,** because they add extra parts. So an own photo needs a decision of the Owner (P27-2).
- **One program kept camera and place inside** although it was told to drop them. The strict check catches it.
- **The database keeps the file** when a permission ends by its date. Nothing deletes it today.
- **Two points for DPT-PLAN-025:** a fetched file has no SHA-256 before it is there; an own photo has no link for its credit.

## 3. Proposals of the agent, in force only after the review and the Owner's merge

Own source record, permission and role for pictures; no download program; one bottle picture for each perfume; really deleting; MC-5 with a part A without a database. **Decisions of the Owner: none.**

## 4. Checks

| Check | Result |
|---|---|
| File trial | 1 of 8 ordinary files accepted; 3 of 3 after keeping the allowed parts, no pixel changed; 14 of 14 cases of storing as expected. A link instead of a file: NOT TRIED |
| Existing 20 tests of the check, without a database | Pass. No code was changed |
| Documentation validator, `git diff --check`, scan for private data, test merge with `main` | In the task note, session S1, because they run after this file exists |
| Trial in a database; T27-01 to T27-19 | **NOT RUN** |
| Planning review, security review | **NOT DONE** |

One result file of the trial was emptied by a mistake of the author's script while its checksum was taken. The trial was run again and gave the same checksum as the first time.

## 5. Limits

- The trial is the author's own, on one computer, with invented pictures. Real photos can be larger or smaller.
- Z1 to Z6 come from reading migrations, not from a run.
- The plan answers no question about rights, labels or brands.

## 6. Next action

Publication as a Draft PR, if the Owner allows it; the planning review; the database trial as soon as a throw-away database may run.

`SECURITY_APPROVAL=NO` · `PRODUCTION_MUTATION_PERFORMED=NO` · `OWNER_MERGE_ONLY=YES`
