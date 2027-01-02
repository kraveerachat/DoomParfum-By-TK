---
id: DPT-PLAN-015-S49-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2027-01-02
tags: [doomparfum, planning, real-data, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015 S49: notes contract accepted, three contracts corrected once more (PUBLIC_SAFE)

2027-01-02. Claude Code, author. Shared report of DPT-PLAN-015 (S49, record task, class A) and of the sessions S4 of DPT-PLAN-022, 023, 024 and 025 (class C). **Result: ChatGPT accepted the contract for materials and notes as planning, and the Owner answered P22-1 to P22-3. The other three contracts got seven small findings; all hold and are answered, not confirmed. No core unit may be built.** BIG-01 is **PARTIAL.** All commits of this session are LOCAL_ONLY.

**Task:** the Owner's direction BIG-01, the four delta reviews that the Owner handed over in the chat on 2027-01-02 at 06:46 UTC, and the Owner's answers at 06:50 UTC.

**Tools:** Git, GitHub CLI (reading), Python, documentation validator. Nothing installed. Docker was not running and was not started, because that could also have started containers of the other workstream. No other agent was used, no reviewer contacted, no file sent. Production: no change.

## 1. Verified state

| Point | Read from GitHub and Git on 2027-01-02 |
|---|---|
| `main` | `070e1e04fdc9811ea2a215b10536e3c734153f31`, unchanged |
| Publication of 2027-01-01, 16:17:13 UTC, by the Owner's word "Publish all four" | [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) `9adb3aa`, [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) `51e1d11`, [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) `a00b03c`, [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68) `1c5cf01`: new commits and descriptions, all four still Drafts. **This permission has ended** |
| Other open Drafts | [#69](https://github.com/kraveerachat/DoomParfum-By-TK/pull/69) `5668a89`, [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56) `1b3b568`, [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44) `97ebb2a`, [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) `21f73e9`, [#8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) `84dccb1` |

## 2. The delta reviews and the answers

| Contract | Result | Open points | Answer, commit and SHA-256 |
|---|---|---|---|
| **DPT-PLAN-022,** materials and notes, r2 | **ACCEPT AS PLANNING.** F22-01 to F22-04 closed | None. One clarification on B2, already covered by the text | Text unchanged |
| **DPT-PLAN-023,** My Cart, r2 | CHANGES REQUIRED. F23-01, F23-04 closed | F23-02, F23-03; new: 2 MEDIUM, 1 LOW | r3 `e3846c5bdc1531916ba58359dec8a6e90c59d3e7`, `3222805ec549e991b79b05160b86430511b5101e655c4bc1abef401e3d01e7cf` |
| **DPT-PLAN-024,** operation, backup, restore, r3 | CHANGES REQUIRED. F24-01 to F24-05 closed | New: 1 MEDIUM, 2 LOW | r4 `444af07d20f2d46747aac012011ef0e145b770a4`, `d67686042641a75c22c1ee5848c99b3a73e57212a933d067f59ec71b5a67b304` |
| **DPT-PLAN-025,** pictures, r2 | CHANGES REQUIRED. F25-01 to F25-05 closed | New: 1 MEDIUM | r3 `55fc9bca98ed26430038da3255996f0a10aea05d`, `0371902574d2c3ebb6a6b549c47c9c366460938be70504888b84cad9d3f0a5a0` |

Of the 18 findings of the first round 16 are closed. The two that are left and the seven new ones are answered together. Each was compared with the texts first; none is refused. Details: the record `2027-01-02_DPT-PLAN-02x_..._Delta_Review` on each branch.

**What changed, in short**

- **My Cart:** the numbers that a page has seen rest on a counter and a random mark, no longer on a clock. A hidden perfume cannot be added, also if it is in the cart already. "Allowed" and "stored" are two different words.
- **Backup:** after a restore the notice for the person cannot disappear quietly; a lost file stops the website. It is written down which secret may be in which file. The operator's check with one login is kept apart from normal access.
- **Pictures:** a permitted credit stays on the page when only the picture's bytes do not arrive, the same with and without scripts.

## 3. Found beside the findings

| Found | Where |
|---|---|
| The number of the whole cart had the same weakness as the number of an entry; the finding names only the entry | DPT-PLAN-023, section 3 |
| A counter alone is not enough: after the restore of an old copy it starts again from an old value | The same |
| Changing the rule of the database server does not end a connection that is open. The operator's check has to end and count them | DPT-PLAN-024, section 5.1 |
| r3 of DPT-PLAN-024 had told the website's author that a missing file is the normal state. That is no longer so; the other workstream is informed | DPT-PLAN-024, section 5.4 |

**Calculations of the author, no database, no acceptance evidence:** sequences of four changes under five behaviours of the clock (time: an old number fits again in up to 240 of 256; counter and mark: never); a stop after each act of restoring and ending the notice, 30 cases (r3: 2 quiet losses, r4: none).

## 4. Decisions

**Human Owner, 2027-01-02, 06:50:56 UTC:** P22-1 yes, P22-2 yes, one person is enough for a word that is taken over as it is, P22-3 yes, after the merge. [[Post_PR30_Owner_Decision_Register]], section 26. In force with the merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65).

**Routine decisions of the agent,** proposals until the Owner merges: the three answers above; 404 instead of an exception for `present`; a damaged notice file stops the website; no trial in a database this time.

## 5. The other parts

- **After the merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) one building task is free: `IMP-VOC-01`,** the checker for vocabulary files, with invented words only. It needs its own branch and PR. It is a tool for U02 and completes no unit.
- U01, U03 and W-R7: unchanged, no answer of a reviewer was handed over. U04-NB, U05-NB, U06-NB: not eligible. [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43), [#44](https://github.com/kraveerachat/DoomParfum-By-TK/pull/44), [#8](https://github.com/kraveerachat/DoomParfum-By-TK/pull/8) and everything of Workstream A: not touched.
- **Workstream A, handoff 8:** DPT-PLAN-030 r1 got CHANGES REQUIRED, five findings; r2 `caf705b` is written, local, not confirmed. Two points for U03, nothing to do now: the website would send the service's own clearing header for the session cookie if the service gives no complete answer at signing out (LO-07); and the draft [#43](https://github.com/kraveerachat/DoomParfum-By-TK/pull/43) answers 401 for an ended session, while LO-08 asks for "the same safe ended result". Whether the draft meets LO-08 is a question for its reviewer.

## 6. Checks

| Check | Result |
|---|---|
| Review originals | Stored from the chat record; SHA-256 compared after the commit, four of four |
| Git blobs named by the reviewer | The same as in this repository, four of four |
| Documentation validator, `git diff --check`, scan for private data, test merges | Run on the finished branches. The results stand in the receipt of DPT-PLAN-022 and in the task notes, because this report was written before |

**Not run:** every acceptance test T22 to T25; tests of U03, database and website (no code changed); every security review; a trial in a database for the new revisions.

## 7. Next action

1. The Owner allows the publication: [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) with its receipt and "Ready for Review", and the new commits of [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66), [#67](https://github.com/kraveerachat/DoomParfum-By-TK/pull/67) and [#68](https://github.com/kraveerachat/DoomParfum-By-TK/pull/68), which stay Drafts.
2. The Owner merges [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65). Then `main` is taken into the other branches, the overview pages move to the branch of [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66), and `IMP-VOC-01` may start.
3. The Owner sends the three delta requests to ChatGPT. After a good answer: P23-1 and P23-2, P24-1 to P24-4, P25-1 to P25-3, one receipt each, the Owner merges.

Beside it, only through the Owner: E2 and E3, S1-R, U1.

`SECURITY_APPROVAL=NO` · `IMPLEMENTATION_AUTHORIZED=NO` · `PRODUCTION_MUTATION_PERFORMED=NO` · `OWNER_MERGE_ONLY=YES`
