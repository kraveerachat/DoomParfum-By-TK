---
id: POST30-ODP-1-DECISION-REGISTER
project: DoomParfum By TK
type: owner_decision_register
status: recorded
owner: human-owner
updated: 2026-11-28
timezone: Asia/Bangkok
tags: [doomparfum, owner-decisions, post30, application, public-safe]
source_of_truth: "../../DEVELOPMENT_WORKFLOW.md"
---

# POST30-ODP-1 — Owner decision register, register revision 1

> [!IMPORTANT]
> **A record of Owner decisions, separate from the frozen packet.** [[Post_PR30_Owner_Decision_Packet]] (POST30-ODP-1 revision 1) and its nine normative annexes are frozen and unchanged; their text still reads "PROPOSED / UNANSWERED" because it records the proposal as reviewed. This register records what the Owner decided afterwards. Where the two differ, the packet is the proposal history and this register is the decision record. No signature or authenticated authorization artifact exists for these decisions; none is claimed.

## 1. Binding

| Item | Value |
|---|---|
| Packet | POST30-ODP-1 |
| Revision | 1 |
| Packet SHA-256 (Owner-supplied; verified against the Git LF bytes on `main` `a926385` and the freeze manifest) | `e828e0942037793b6d86c73de95b3c3511cba96b25eb267e13fb4f64ae1ed27c` |
| Normative annexes | 9/9 match [Post_PR30_Packet_Freeze.json](../08_Operations/Test_Evidence/Post_PR30_Packet_Freeze.json) (verified 2026-11-28) |
| Documents the Owner reviewed before deciding | [[Post_PR30_APP_Decision_Brief]] (`48d734d79dbf5bc343a60efd1c1defaded38ef337331cc4c4993cef5b1ffae53`); [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal]] (POST30-APP03-SUS-1 revision 1, `62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c`); the DPT-GATE-012 continuation proposal (recorded on the security workstream) |
| Channel | Owner instruction "Owner APP Decisions, Targeted SUS-1 Revision and U03 Contract Preparation", supplied through the agent chat. Under the project's rules a chat message is a provisional workflow instruction, not authenticated authority |
| Exact Owner decision time | **NOT CONFIRMED** (the instruction carries no decision timestamp) |
| Recorded by | Claude Code session `aeca52c3-529a-41df-a2d5-900da7b960b6`, DPT-PLAN-011 S3 |
| Recording time | 2026-11-28T16:52Z (23:52 Asia/Bangkok), session recording time only |

## 2. Decisions — Owner's exact wording

Each block reproduces the Owner's submitted text. Bracketed headings are added for navigation only.

### APP-01

> Disposition:
> ACCEPT-DESIGN APP01-C-PYTHON-SEPARATE
>
> Exact scope:
> Python backend/domain with logically separate UI; no framework or runtime selected.
>
> Operational / implementation authorization:
> NONE.

### APP-02

> Disposition:
> ACCEPT-DESIGN APP02-EVALUATE-FASTAPI
>
> Exact scope:
> Pinned backend/auth/driver ADR preparation only; no installation or framework selection.
>
> Operational / implementation authorization:
> NONE.

### APP-04

> Disposition:
> ACCEPT-DESIGN APP04-PER-SUBJECT-LOGIN-CLEAN
>
> Exact scope:
> Pinned principal annex and session profile; no provisioning, credentials, role or grant change.
>
> Operational / implementation authorization:
> NONE.

### APP-05

> Disposition:
> ACCEPT-DESIGN APP05-READONLY-CATALOGUE-DETAIL
>
> Exact scope:
> Authorized catalogue/detail and session/privacy controls, unknown states and image placeholders only.
>
> Operational / implementation authorization:
> NONE.

### APP-06

> Disposition:
> ACCEPT-DESIGN APP06-READ-V1-BOUNDS
>
> Exact scope:
> POST30-READ-1 and POST30-READ-BUDGET-1 including exact values in the pinned ADR/principal annexes, design only.
>
> Operational / implementation authorization:
> NONE.

### APP-07

> Disposition:
> ACCEPT-DESIGN APP07-NOSTORE-NOOFFLINE
>
> Exact scope:
> Private/no-store, no persistent/shared/offline private cache, clear managed buffers on logout/user switch.
>
> Operational / implementation authorization:
> NONE.

### APP-03

> Disposition:
> REQUEST-REVISION
>
> Target:
> POST30-APP03-SUS-1
>
> Expected SHA-256:
> 62a60760d1e6978b3942b3211f33b454721c16cb9e54cd6f953d325c413dd54c
>
> Revision scope:
> SUS-IR-01 through SUS-IR-06 only.
>
> Preserve the separate Next.js UI server direction and the accepted V1.1 visual baseline.
>
> APP-03 is NOT ACCEPTED.

The expected SHA-256 equals the committed bytes of SUS-1 revision 1 (verified 2026-11-28). The SUS-IR findings come from a static architecture-document review of SUS-1. **They are not G-IND findings and have no bearing on DPT-GATE-012 / U01 r14.**

### Additional Owner directions (not packet rows)

> Live-data 404:
> LR-08-B — evaluate a stable Single Root Layout architecture.
>
> This is a design/evaluation direction, not permission to implement the routing change.

> Notes:
> Preserve the existing visual design and route. Use editorial content or an honest unavailable state in the first live slice, without relying on the mock dataset.

## 3. Resulting status of the 15 packet rows

| Row | Status after this register | Notes |
|---|---|---|
| APP-01 | **ACCEPT-DESIGN** `APP01-C-PYTHON-SEPARATE` | Design only; authorization NONE |
| APP-02 | **ACCEPT-DESIGN** `APP02-EVALUATE-FASTAPI` | ADR preparation only; no framework selected |
| APP-04 | **ACCEPT-DESIGN** `APP04-PER-SUBJECT-LOGIN-CLEAN` | Design only; no provisioning |
| APP-05 | **ACCEPT-DESIGN** `APP05-READONLY-CATALOGUE-DETAIL` | Design only |
| APP-06 | **ACCEPT-DESIGN** `APP06-READ-V1-BOUNDS` | Design values only |
| APP-07 | **ACCEPT-DESIGN** `APP07-NOSTORE-NOOFFLINE` | Design only |
| APP-03 | **REQUEST-REVISION** of POST30-APP03-SUS-1 | **NOT ACCEPTED**; revised candidate: [[Post_PR30_APP03_Separate_UI_Server_Contract_Proposal_r2]] (revision 2), awaiting Owner review |
| DATA-01 | UNANSWERED | Inside the U01 BatchA gate (DPT-GATE-012, Contract r14 §7 step A2) |
| DATA-02 | UNANSWERED | |
| DATA-03 | UNANSWERED | |
| DATA-04 | UNANSWERED | Inside the U01 BatchA gate |
| DATA-05 | UNANSWERED | |
| MEDIA-01 | UNANSWERED | Outside the first slice |
| MEDIA-02 | UNANSWERED | Outside the first slice |
| SEQ-01 | UNANSWERED | Inside the U01 BatchA gate |

**Counts:** 6 ACCEPT-DESIGN (APP-01, -02, -04, -05, -06, -07); 1 REQUEST-REVISION (APP-03); 8 UNANSWERED (5 DATA, 2 MEDIA, SEQ-01). Total 15.

## 4. What these decisions unlock, and what they do not

| Unlocked (preparation only) | Not unlocked |
|---|---|
| A pinned backend/auth/driver ADR (APP-02): [[Post_PR30_Backend_Stack_ADR]] | Any package installation, dependency manifest, backend project or framework selection |
| P30-U03 contract preparation (APP-01, -02, -04, -07; U03 has no U01 prerequisite): [[Post_PR30_U03_Application_Principal_Contract]] | U03 implementation, a task ID, an implementation branch, provisioning, credentials, roles, grants or migrations |
| A revised APP-03 candidate (REQUEST-REVISION) | APP-03 acceptance, frontend code, configuration or route changes |
| | Any data transition, field acceptance, hold release or promotion (DATA rows remain UNANSWERED); media; matching; deployment |

Operational / implementation authorization for every row: **NONE**.

## 5. Register history

| Register revision | Date | Change |
|---|---|---|
| 1 | 2026-11-28 | First record of Owner dispositions for APP-01 to APP-07 and the two additional directions |

A later decision is recorded as a new register revision; earlier rows are never rewritten.
