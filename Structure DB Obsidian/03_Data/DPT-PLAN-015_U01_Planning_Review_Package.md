---
id: DPT-PLAN-015-U01-REVIEW-PACKAGE
project: DoomParfum By TK
type: review_package
status: ready-to-commission
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data, data-review]
source_of_truth: "../../README.md"
---

# U01 contract r14: package for the planning and data-governance review

For the person the Owner commissions. Written by an author session, so **it is not a review and it satisfies no gate**. It replaces sections 2 and 3 of [[DPT-PLAN-015_U01_U02_Review_Readiness]].

## 1. Correction first: what "ACCEPT" means in U01

Our earlier planning notes said that ACCEPT confirms a value, its meaning and its use. **Contract r14 says less.** It has one single question, called `SOURCE_ASSERTION_FAITHFUL`:

> Does the recorded value truthfully repeat what the pinned source file says?

Everything else is outside U01. Where our notes and the contract differ, the contract wins.

| Question | Decided in | Not in U01 |
|---|---|---|
| Is the value copied correctly from the source? | **U01** | |
| Which real product, house and edition is it? What does the label mean? | U02 (DATA-02) | X |
| Does "missing" mean "none"? Is a list complete? | DATA-04 as a policy; U10 for matching | X |
| Spelling, aliases, repeated notes | DATA-05 | X |
| Which value is stored? | U04 (DATA-03) | X |
| May it be stored and shown? | U04 and U05 (DATA-03) | X |

**What follows:**

1. The U01 review is lighter than we planned. For each claim the reviewer needs the source file, the row and the recorded value. No outside research is needed.
2. U01 alone puts nothing on a page. Identity, edition and permission are still required afterwards.
3. The evidence codes E2 to E7 in [[DPT-PLAN-015_Field_Review_Batch_Outline]] belong to U02, and E8 to U04 and U05. Only E1 belongs to U01.
4. The "intended use" of a U01 answer is the check against the source. It is not "display in the app", as the outline suggested.

## 2. What is reviewed

| File (held privately, handed over by the Owner) | Bytes | SHA-256 |
|---|---:|---|
| Contract r14 | 418450 | `9a97aa61587d9ba419ad6a6c08bfbadb2607de3ab7621b911ac0714ea36262e3` |
| Gate Package r14 | 27825 | `1f633dffa86693e229395782ab8b075543dc14552f0aa39cf0ecc62a9f3a6c92` |

Both hashes were computed again on 2026-12-22 and match the record. **Read in the contract:** sections 1, 3.1, 3.2, 9, 13 and 14.1. The other sections describe keys, signatures and trusted computers. They belong to the separate security review.

**Public material:** [[Post_PR30_Canonical_Field_Review_Packet]], [[DPT-PLAN-015_Claim_Review_Register]], [[DPT-PLAN-015_Retrieval_R1_Result]], [[DPT-PLAN-015_First_Record_Evidence_Packet]].

## 3. Who may do it

| Role | Requirement | Source | State |
|---|---|---|---|
| **Reviewer of this package** | A person, or a model of another family than the authors. Wrote none of r1 to r14. Every author so far was a Claude model, so no Claude session qualifies | Contract r14, section 0.1; gate record | NOT DESIGNATED |
| **Reviewer for the security review and G-IND** | The same, plus a computer and account that agents do not use, and hashes given by the Owner outside the agent chat | Gate record | NOT DESIGNATED |
| **Person who answers the 46 claims** | "Owner-designated independent human reviewer" | Field review packet, step M0 | NOT DESIGNATED |

**May the Owner answer the claims?** The documents do not settle it. For reviews of the *contract*, r14 has a rule: the Owner may act, but the result is then marked `OWNER_SELF` and is never called independent. For the *claims* there is no such rule. Two clean ways:

| Option | Effect |
|---|---|
| **Use the same honest marking for claims** (proposed) | The Owner may answer. Every record says that no independent person checked it. Needs one sentence in the contract or in BatchA |
| Name a second person | Fits the present wording without a change |

This matters less than we thought, because U01 only compares a value with a file.

## 4. Questions for the reviewer

For each: **agree**, or a finding with severity, place and proposed wording.

| No. | Topic | Question | Author's note |
|---|---|---|---|
| G1 | Claim review | Is it clear what the reviewer compares, and with which copy? | The claims for the perfumes name `perfumes.csv`; the private preview is a second possible place to look |
| G2 | Separation | Is it clear to a normal reader that ACCEPT is not a fact about the product? | Our own notes got this wrong, so the wording may need to be stronger |
| G3 | Evidence | ACCEPT and REJECT need at least one evidence reference. Is the file hash with row and field enough? | Proposed: yes, for this one question |
| G4 | Reviewer | Is the claim reviewer's eligibility defined well enough? | No. See section 3 |
| G5 | Retrieval | Must an unknown retrieval time stop a U01 answer? | Proposed: no. It stops U04 |
| G6 | Missing values | Three claims (005, 018, 030) are empty in the source. Only DEFER or "request evidence" is possible. Is that right? | Proposed: yes. An empty field is not "none" |
| G7 | Rights | Does anything in U01 give, or seem to give, permission to store or show? | It should not |
| G8 | BatchA | Can the Owner understand and answer every line of BatchA? | It has many technical lines. A plain-language guide may be needed |
| G9 | Same result | Would two reviewers give the same answer? | Likely, now that the question is narrow |
| G10 | Correction | Can a wrong answer be corrected without erasing it? | Yes, a new record replaces the old one, which stays |
| G11 | Scope | Do all 46 claims stay in the batch, whatever the order of work? | Yes |

## 5. Form of the answer

Name or model, date, statement that the reviewer is not an author · both hashes as computed by the reviewer · one line for each of G1 to G11 · one result: **READY FOR OWNER DECISION**, **READY WITH FINDINGS** or **CHANGES REQUIRED** · the sentence "This is not the security review and does not satisfy G-IND."

## 6. What a good result changes, and what it does not

It shows that the data rules are clear. It does not start BatchA. BatchA still needs the independent security review of r14 with no open HIGH or MEDIUM finding, the Owner's acceptance of that reviewer (Q-F), and then the Owner's own answers. If a finding changes the contract text, the security review must use the new version. **So this review should come first.**

## 7. Unchanged

G-IND NOT SATISFIED. Q-F PENDING. BatchA NOT AUTHORIZED. DATA-01, DATA-04 and SEQ-01 PENDING. 0 of 46 claims accepted. No reviewer was contacted.
