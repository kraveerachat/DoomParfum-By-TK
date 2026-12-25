---
id: DPT-PLAN-015-U01-REVIEW-HANDOFF
project: DoomParfum By TK
type: review_handoff
status: ready-to-commission
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, data-review]
source_of_truth: "../../README.md"
---

# U01 contract r14: handoff to the planning reviewer

For the reviewer whom the Owner names. Start here; everything else is linked. **Written by an author session. It is not a review and satisfies no gate.**

## 1. State

**Entry point:** the Owner opens `00_START_HERE.md` in the private folder. It holds the message for the reviewer. The reviewer then starts with this page. Nothing has been sent.

| Item | State |
|---|---|
| Package | Ready. The private part lies in one folder: both files, this page, the questions, a start page and a list of hashes |
| Reviewer | **NOT COMMISSIONED.** An external review of 2026-12-23 could not cover U01, because the reviewer had no files. The Owner's hand-over is the only blocker |
| Security review of r14 | Separate, not started, not prepared here |
| G-IND, Q-F, BatchA | NOT SATISFIED, PENDING, NOT AUTHORIZED |

## 2. Your task

Say whether the **data rules** of the contract are clear, complete and usable. About a dozen questions; no security knowledge needed.

| Step | Do |
|---|---|
| 1 | Check that you may do it (section 3) |
| 2 | Get the two private files from the Owner. Compute their SHA-256 yourself and compare (section 4) |
| 3 | Read contract sections 1, 3.1, 3.2, 9, 13 and 14.1, then the public documents in section 4. The evidence for the first perfume, in four kinds: [[DPT-PLAN-015_First_Record_Owner_Review]], section 2 |
| 4 | Answer G1 to G11 in [[DPT-PLAN-015_U01_Planning_Review_Package]], section 4 |
| 5 | Return the form in section 7 to the Owner |

If a hash differs, stop and tell the Owner.

## 3. Who may do it

- A person, or a model from another family than the authors.
- You wrote no part of revisions r1 to r14. Every author session so far was a Claude model, so no Claude session qualifies.
- **ChatGPT may do it, with two disclosures.** It wrote no part of r1 to r14, but it reviewed r12 and r13 on 2026-11-21, and its findings led to r13 and r14. It has also advised on planning since. The form asks for both. If a reviewer writes wording that the author takes over, that reviewer has contributed to r15 and is no longer independent for that wording.
- For this planning review no special computer is required. The security review has stricter rules.

## 4. Exact files

| File | Bytes | SHA-256 |
|---|---:|---|
| Contract r14 (private) | 418450 | `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3` |
| Gate Package r14 (private) | 27825 | `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92` |

Both were computed again on 2026-12-23, twice, and match; the frozen originals have the same hashes. The files are held privately; the Owner hands them over. **Uploading them to a chat service sends private files to an outside company.** That is the Owner's decision (U2); no agent does it. They never go to GitHub.

**Public:** [[Post_PR30_Canonical_Field_Review_Packet]] (the 46 claims), [[DPT-PLAN-015_Claim_Review_Register]] (one table), [[DPT-PLAN-015_Retrieval_R_CSV_Result]] (retrieval, all five records), [[DPT-PLAN-015_First_Record_Owner_Review]] (one record as an example).

**Changed since the package was written:** `perfumes.csv` now has a recorded retrieval time. For question G5 this means that all five records have one.

### Manifest, public-safe

| | Contract r14 | Gate Package r14 |
|---|---|---|
| What it is | The proposed rules for reviewing the 46 claims | The order of the gates around the contract |
| To read for this review | Sections 1, 3.1, 3.2, 9, 13, 14.1. Lines 169, 295, 315, 2917, 3114, 3154 of 3,480 | The whole file |
| Not part of this review | Keys, signatures, computers, custody | The same |
| State | PROPOSED, not approved | PROPOSED, not approved |
| Transfer to anybody | **NOT AUTHORIZED** | **NOT AUTHORIZED** |

The contents are not repeated here. A longer manifest lies beside the files. **State of the claims:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT. BatchA is not executed, and G-IND is NOT SATISFIED.

## 5. Who decides what

| Topic | The reviewer | The Human Owner |
|---|---|---|
| Are the data rules clear and complete? | **Decides:** result and findings | Reads the result |
| Is "accept" limited to "copied correctly"? | Confirms, or reports a finding | – |
| Wording changes in the contract | Proposes | Decides. A change makes a new revision with a new hash |
| Who answers the 46 claims (G4) | Says whether the rule is clear | **Decides** the person and accepts `OWNER_SELF`, if wanted |
| Is a missing value "none"? (DATA-04) | Checks that the question is asked correctly | **Decides**, only inside BatchA |
| Scope of the claim review (DATA-01) | The same | **Decides**, only inside BatchA |
| Order of the later work (SEQ-01) | The same | **Decides**, only inside BatchA |
| Did the right person do the security review? (Q-F) | Nothing | **Decides**, after that review |
| Approve the contract and start BatchA | Nothing | **Decides**, after the security review |
| Accept a claim, an identity or a right | Nothing | Not part of this step |

## 6. Limits

- Do not answer any of the 46 claims and do not judge whether a perfume fact is true.
- Do not review keys, signatures or computers. If you notice something there, list it as "for the security reviewer".
- Your result does not satisfy G-IND. Contract r14 does not name this planning review as a gate; we do it first because a changed text would need a new security review.

## 7. Answer form

```text
REVIEW: U01 contract r14, planning and data governance
REVIEWER: <name, or model and version>
DATE AND TIME: <with time zone>
AUTHORSHIP: I wrote no part of r1 to r14. <yes / no>
EARLIER INVOLVEMENT: <reviews of earlier revisions, planning advice, or none>
SHA-256 CONTRACT, computed by me: <64 characters>
SHA-256 GATE PACKAGE, computed by me: <64 characters>
G1  <agree | finding: severity, place, proposed wording>
G2  ...
G11 ...
FOR THE SECURITY REVIEWER: <list, or none>
RESULT: READY FOR OWNER DECISION | READY WITH FINDINGS | CHANGES REQUIRED
This is not the security review and does not satisfy G-IND.
```

## 8. After the answer

| Result | Next |
|---|---|
| READY FOR OWNER DECISION | The Owner commissions the security review of the same bytes |
| READY WITH FINDINGS | The Owner decides whether the findings need a new revision first |
| CHANGES REQUIRED | An author session prepares r15; this review is repeated on the changed parts |

BatchA stays closed in all three cases.
