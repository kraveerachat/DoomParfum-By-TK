---
id: CORE-SPRINT-SUCCESSOR-REVIEW-2026-12-25
project: DoomParfum By TK
type: review_handoff
status: ready-after-publication
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Second look by ChatGPT: only the corrections B and E

For the Human Owner, who sends it. Written by the author of both texts (Claude Code); **it is not a review.** It follows [[2026-12-25_Consolidated_Planning_Review]]. **The links work after the publication of the named commits.**

## 1. What is asked

| Part | Text | Findings | Questions |
|---|---|---|---|
| **B** | Amendment: U03 accepted in two steps, **r2** ([#59](https://github.com/kraveerachat/DoomParfum-By-TK/pull/59)) | B-01, B-02, B-03 | 1 to 6 in its section 9 |
| **E** | Storage plan for name and brand, **r2** ([#60](https://github.com/kraveerachat/DoomParfum-By-TK/pull/60)) | E-01 to E-04 | Q18-1, Q18-2a, Q18-2b, Q18-4, Q18-5 in its section 12 |

**Not asked, because nothing changed:** policy r4 (accepted as planning), W-R7 r15, the U03 code, Q18-3. **Not asked, because somebody else has to do it:** the open points in section 5; amendment A1.

## 2. Exact versions

| Part | Revision 1, reviewed | Revision 2, to be read | Only the difference |
|---|---|---|---|
| **B** | `eb0ec509912bb031a1afdcb61fcf7d01aa1fe471` | [`fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a/Structure%20DB%20Obsidian/06_Engineering/Post_PR30_U03_Amendment_Acceptance_Stages.md), SHA-256 `4188dba0865f4e623056a997782b47c40377cd7a380822c84744f534d2c8c20a` | [Comparison](https://github.com/kraveerachat/DoomParfum-By-TK/compare/eb0ec509912bb031a1afdcb61fcf7d01aa1fe471...fcc72d02966cb9a28a2ea2ac436fb12275fd7b8a) |
| **E** | `c5182056450c344b0d37d9331490a6c92238ed82` | [`d22a561b2d3618e627066181b715105b54b10db5`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/d22a561b2d3618e627066181b715105b54b10db5/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-018_Storage_Contract_Name_and_Brand.md), SHA-256 `5e63660fecfb7bb8acf85f3a9155b52d638b3bb141b58f519d0b07e0a369a4b8` | [Comparison](https://github.com/kraveerachat/DoomParfum-By-TK/compare/c5182056450c344b0d37d9331490a6c92238ed82...d22a561b2d3618e627066181b715105b54b10db5) |

The comparisons also show the author's session note; it is not part of the review. The texts in force are on `main` `88576b24f4ec5b0d827b0a86b7161b12e33d32e3`: contract U03 r7, dependency map, decision register.

## 3. Where each finding is answered

| Finding | Answer in short | Section |
|---|---|---|
| **B-01** | Nine conditions for stage D, and only a confirmed `PASS` counts. The requirements that rest on the window rule are a closed list with their real outcome: two NOT MET, three NOT ESTABLISHED. **They block stage D** until somebody else has shown with own evidence that they are separate **and** the Owner has named them. The claim that no code depends on the rule is withdrawn; section 4 gives facts for and against | AS-2, AS-2b, AS-3, AS-4, 4 |
| **B-02** | Three levels: planning, controlled preparation, normal use. Twelve steps in order, none waits for a later one. A live server without a login still counts as live provisioning, so every live gate comes before it. No step is authorized | AS-4a |
| **B-03** | Two columns: nine cases with the manual clock in the process, **one** case in the running container. None of the nine is claimed for the container. Formal T39 is open | AS-5 |
| **E-01** | Each needed claim carries its own review record and must belong to exactly this key, row, revision, file and value. The same for the identity form and for the permission of each field. Every gap is a refusal. The database records evidence and does not certify a decision. Stored is not the same as may be shown | 2, 3, 5 |
| **E-02** | An entity is found by source, kind and key together. Eight cases say which entity, and what stays of the history. A rule for U05 checks the brand and the brand's decision at each request, without relying on `draft` | 4a, 6 |
| **E-03** | One table puts every requirement in force beside building and use. **DATA-04 is needed;** revision 1 was wrong. M5 is a limit of scope with a test. U04-NB is not U04 | 8 |
| **E-04** | The operations delete nothing; whether rows must be deleted later is open. Real intake is stopped, by rule and by a technical stop, until the Owner has decided | 6, 6a |

## 4. What the author would like to be tested hardest

1. **B:** can stage D still be reached although a requirement has failed?
2. **B:** is a live gate missing before the first live step, S7?
3. **E:** can a value be written with a claim, an identity or a permission of another record or another revision?
4. **E:** in 4a, a key that keeps its name but now means another real product is not seen by the database. The plan leaves it to U02. Is that stated clearly enough?

**Evidence of the author, not independent:** a new trial of the storage rules, 108 of 108 expected results, twice. With ten rules switched off in two groups, 23 and 16 cases failed. For part B the author only read and searched the code; no test was run.

## 5. Open for somebody else

They stay visible here and are not part of this request. **No one is named yet** (Owner decision S1-R).

| Point | What it needs | Blocks |
|---|---|---|
| W-R7 r15, S12-W7-02 and S12-W7-03 | Technical review of the design | W-R7, stage O |
| B-2 correction, S13-B2-01 and S13-B2-02 | Review with own runs | Stage D |
| M6-PX in U03-T11 | Review with own runs | Stage D |
| Formal T39, T46, B-3 for the image s14b, the runbook | Review with own runs on a throw-away database | Stage D |
| **New:** is the window rule separate from the code? (AS-2b) | Technical assessment with own evidence | Stage D |
| Section 7 of the storage plan, the write role | Security review, before building starts | Building U04-NB |
| PB-1, PB-2, PB-3, C-PUBLIC-H, C-PROV | As the register says | Stage O |

## 6. Answer form

```text
REVIEWER: model and version; earlier involvement: findings on r1 of both texts,
          findings on policy r2, advice on r3 and on the order of W-R7 and C-PROV;
          "I wrote none of the reviewed texts": yes or no
READ AT:  commits; what could not be opened
NOT RUN:  what you did not execute

B  B-01, B-02, B-03: CLOSED / NOT CLOSED, one line each; questions 1 to 6
   ACCEPT AS PLANNING / ACCEPT WITH CHANGES / CHANGES REQUIRED
E  E-01 to E-04: CLOSED / NOT CLOSED, one line each; Q18-1, 2a, 2b, 5
   ACCEPT AS PLANNING / ACCEPT WITH CHANGES / CHANGES REQUIRED
   Q18-4 (MC-1): a result of its own
NEW FINDINGS, only in changed parts: number, BLOCKER / HIGH / MEDIUM / LOW, section, what goes wrong
```

## 7. After the answer

| Good result for | Next step | Still open after it |
|---|---|---|
| B | The Owner decides (S1-P); receipt; merge of #59 | Every condition of stage D and stage O. U03 stays BLOCKED |
| E | The Owner decides (P18-1, P18-2); receipt; merge of #60, after U02-NB is accepted | The security review of section 7; U01 contract, DATA-01, DATA-04, stage D; the building task |

## 8. Message

```text
Please make a second look at two corrected planning texts of DoomParfum By TK, in our
existing conversation. Only what changed since your review of 2026-12-25 counts.

Start here; the page names both texts by full commit, shows where each finding is
answered, and has the answer form:
"2026-12-25_Core_Sprint_Successor_Review_Request.md" (branch of PR #50)

B  Amendment, U03 accepted in two steps, revision 2 (PR #59): findings B-01 to B-03.
E  Storage plan for name and brand, revision 2 (PR #60): findings E-01 to E-04, and the
   map change MC-1 with a result of its own.

For each finding: CLOSED or NOT CLOSED, with the reason. Say what you read, at which
commit, and what you did not run. Policy r4, W-R7 r15 and the U03 code have not changed
and are not asked again. Do not judge amendment A1. Accept no claim, identity, right,
real login or merge. This is no security approval.
```
