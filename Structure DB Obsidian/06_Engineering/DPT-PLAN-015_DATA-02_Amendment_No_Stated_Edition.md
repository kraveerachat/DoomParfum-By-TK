---
id: DPT-PLAN-015-DATA02-A1
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-23
revision: r1
tags: [doomparfum, planning, real-data]
source_of_truth: "../../README.md"
---

# Amendment A1 to DATA-02: products whose house states no edition (PROPOSED, r1)

**For:** a fresh reviewer who did not write it, then the Human Owner. **Not in force.** DATA-02 applies word for word until section 9 is fulfilled. Accepting this text accepts no perfume, no claim and no right.

## 1. Why

DATA-02 asks for an "independently reviewed exact identity, edition, concentration". No record of our dataset states an edition, and many houses state none either. Such a product can be known exactly by house, name and concentration, and still stay OPEN for ever.

On 2026-12-23 the Owner chose option B of ED1 in [[DPT-PLAN-015_U02_Task_Proposal]] r3: **prepare** this amendment and have it reviewed separately. That choice is not its acceptance.

## 2. DATA-02 as accepted, unchanged

Accepted as a design on 2026-12-01, [[Post_PR30_Owner_Decision_Register]], section 15.2:

> Source keys, ordinals and names are not canonical IDs or sufficient edition evidence. Require independently reviewed exact identity, edition, concentration, field meaning and existing allowlisted target. NOT_DEFINED remains unmapped.
>
> No alias acceptance, new field definition, canonical merge, source acquisition or database write.

## 3. Proposed addition

The text above stays. These clauses are added to it:

> **A1-1, scope.** This addition applies only if evidence of the house itself was read and states no edition: `NOT STATED`. It does not apply to `NOT CHECKED` or `CONFLICT`. A stated edition follows DATA-02 as accepted.
>
> **A1-2, what may be accepted.** A *product identity without an edition claim*: this house, this full product name and this concentration, as the house presents them on a stated date.
>
> **A1-3, conditions, all required for each record.**
> (a) Every dataset value used as evidence is an accepted U01 claim.
> (b) The house is proved by its own statement and one independent entry. The full name and the concentration are proved by the same product entry of the house.
> (c) The house shows exactly one product with this name and concentration. Sizes of one product are not separate products.
> (d) Nothing in the house's evidence mentions a second version, a new formula or a reissue of it. If something does, the state is `CONFLICT`.
> (e) Every similar product found in the dataset and in the present range of the house is told apart by the house's own evidence.
> (f) If earlier products of the house were not looked at, the record says `HISTORY NOT CHECKED`.
> (g) One named person decides, and another named person, who neither decided nor filled in the form, checks the same proof and agrees. `OWNER_SELF` does not replace that person.
>
> **A1-4, recording.** The decision record says `EDITION: NOT STATED`, with source and date. `edition_label` stays empty. No word such as "standard" or "original", and no year, is entered in its place.
>
> **A1-5, limits.** The decision does not say which version the dataset described, that the formula never changed, or that other dataset values, notes above all, describe today's product. Each of these needs its own decision.
>
> **A1-6, reopening.** A stated edition, a second product, a second version or any contradiction found later sets the record back to OPEN. The old decision stays readable. What then happens to stored or shown data is a rule of U04 and U07.
>
> **A1-7, everything else stays.** No alias, no new field, no canonical merge, no source acquisition, no database write, no right to store or show, and no automatic acceptance of a record, a group or a house.

## 4. Result for each case

| Finding about the edition | Today | With A1 |
|---|---|---|
| `STATED` by the house | Can be accepted with its edition | The same |
| `NOT STATED`, all conditions met | OPEN | **May** be accepted, without an edition claim |
| `NOT STATED`, one condition missing | OPEN | OPEN |
| `NOT CHECKED`, for example a page nobody could open | OPEN | OPEN |
| `CONFLICT`, for example "new formula" | OPEN | OPEN |
| Concentration not stated by the house | OPEN | OPEN |

**`afnan-9-am` stays OPEN in both columns today:** nobody has read the maker's product page, no claim is accepted and no second person is named.

## 5. Other accepted texts

None of them is edited. The last column says how they read once A1 is in force.

| Text | What it says | With A1 |
|---|---|---|
| [[Post_PR30_Owner_Decision_Packet]], DATA-02 | Asks for the exact meaning of edition; its table names "narrower exact identities" as an alternative | History stays. A1 is such a narrower identity |
| [[Post_PR30_Owner_Decision_Register]], section 15.2 | The accepted wording | Gets a new entry that points to A1. Section 15.2 stays |
| [[Post_PR30_Canonical_Field_Review_Packet]] | A key, name or concentration never proves an edition; "edition not inferred" | Fully kept: A1 claims no edition |
| [[Post_PR30_Dependency_and_Gate_Map]], P30-U02 | An **ambiguous** edition must be rejected | Kept. Two versions, or a hint of one, are ambiguous: `CONFLICT`. One product without edition wording is not |
| [[Post_PR30_First_Readonly_Web_Slice_ADR]] | A shown field needs a reviewed "identity/edition/meaning" | The reviewed finding about the edition is then `NOT STATED`. The page must not suggest another |
| [[DPT-PLAN-015_U02_Task_Proposal]] r3, section 8 | Conditions 1 to 6 of option B | The same content; (d) and (g) are more exact. A later policy revision points to A1 |
| Database | `edition_label` may be empty; no unique key uses it | No change |

## 6. Cases that must fail

Specified, **not run**. They become part of the U02 checks.

| No. | Case | Expected |
|---|---|---|
| N1 | Product page refused; a search result shows no edition | OPEN: `NOT CHECKED` |
| N2 | The house shows two products with the same name and concentration | OPEN: (c) |
| N3 | The house writes "new formula" and gives no edition name | OPEN: (d) |
| N4 | Same name, other concentration, not told apart | OPEN: (e) |
| N5 | The same person decides and checks | OPEN: (g) |
| N6 | Somebody enters "original" in `edition_label` | Rejected: A1-4 |
| N7 | A whole house is accepted with one decision | Rejected: A1-7 |
| N8 | An accepted record, and the house later names an edition | Back to OPEN: A1-6 |

## 7. Benefit and price

- **Benefit:** records can be accepted that DATA-02 would keep open for ever, without inventing anything.
- **Price:** a weaker statement. A later reader knows the product as shown on one date, not its version.
- **Remaining risk:** a house may change a product without saying so. A1 cannot detect that; A1-5 states it openly.
- **How many of the 1,479 records gain from it is not known.** It must be measured in the trial.

## 8. Open points

1. **Second person:** none is named (P2). Without one, A1-3 (g) keeps every record OPEN.
2. **Page text:** none of the 44 approved live texts says that an edition is not stated, and the read contract in the V1.2 code has no edition field. Whether the page needs a line is a later question for U06 and U07, with its own wording approval.
3. DATA-01, DATA-04 and SEQ-01 stay PENDING.

## 9. When it comes into force

All three, in this order:

1. A fresh reviewer who is not an author has read these exact bytes, and no blocking finding is open.
2. The Owner accepts the exact version in writing.
3. The accepted version is merged into `main`, with an entry in the decision register.

**A merge of PR #50 alone does not put it in force.** Going back: a later decision can withdraw A1; records accepted under it then become OPEN.

**Owner wording, a template and NOT an answer:**

> I accept amendment A1 to DATA-02, revision <r>, commit <SHA>, as a design rule. It accepts no record, claim or right and authorizes no database write.

## 10. For the reviewer

Please use a fresh session. State whether you wrote any part of it or took part in the discussion before.

| No. | Question |
|---|---|
| D1 | Do the clauses add only what is needed, and does the rest of DATA-02 really stay? |
| D2 | Is `NOT STATED` clearly different from `NOT CHECKED` and `CONFLICT`? Would two people decide alike? |
| D3 | Can a wrong product, a second version or an invented edition still pass A1-3? |
| D4 | Does section 5 name every accepted text that is touched? Is the reading of "ambiguous" right? |
| D5 | Are A1-5 and A1-6 honest and sufficient? |
| D6 | Is anything here an automatic acceptance, a new field or a right? It should not be |

```text
REVIEWER: <name, or model and version>        DATE, TIME:
WROTE ANY PART: yes | no      EARLIER INVOLVEMENT:      FRESH SESSION: yes | no
VERSION READ: <commit>        SHA-256 COMPUTED BY ME: <or: read on GitHub>
D1 to D6: agree | finding (severity, clause, proposed wording)
CASES N1 to N8 TRIED ON PAPER: <numbers and results>
NOT CHECKED:
RESULT: READY FOR OWNER DECISION | READY WITH CHANGES | NOT READY
```

Not part of the review: security, database code, rights, and whether any perfume is accepted.
