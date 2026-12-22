---
id: DPT-PLAN-015-U02-REVIEW
project: DoomParfum By TK
type: review_handoff
status: ready-for-independent-review
owner: human-owner
updated: 2026-12-23
tags: [doomparfum, planning, real-data, handoff]
source_of_truth: "../../README.md"
---

# Review request: identity and edition policy for real perfumes (U02)

For an independent reviewer: a person or an AI model that did not write the policy. Please use a fresh session. **No code, no account and no private file is needed.**

## 1. The project in four sentences

DoomParfum By TK is a private notebook about perfume. Its website runs on invented data today. A dataset with 1,479 perfumes and 160 houses is at hand, but no record of it is accepted as true. The policy decides how a dataset record becomes one real, clearly identified product.

## 2. What to read

| No. | Document | Why |
|---|---|---|
| 1 | **[Policy r2](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b7456f8e25a209c12f64964e323bf0bf34d51282/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md)** | The text under review |
| 2 | [Result of the first real check](https://github.com/kraveerachat/DoomParfum-By-TK/blob/b7456f8e25a209c12f64964e323bf0bf34d51282/Structure%20DB%20Obsidian/03_Data/DPT-PLAN-015_I1_Manufacturer_Reference_Result.md) | Shows the rules in use |
| 3 | [Expansion plan](DPT-PLAN-015_Catalogue_Expansion_Plan.md) | Order of the work, sections 3 to 5 |

The policy has not changed since that version.

**The accepted rule that must stay unchanged (DATA-02)** asks for "independently reviewed exact identity, edition, concentration". It allows no alias, no merge of records and no database write.

## 3. Questions

| No. | Question | What the policy proposes |
|---|---|---|
| Q1 | **The house shows one product with this name and concentration and says nothing about an edition. Is "edition: NOT STATED" enough for "exact edition"?** | Yes (section 3, rule 4). If not, almost every record stays open, because no dataset record states an edition |
| Q2 | Is an unknown concentration ever acceptable? | No, the record stays open |
| Q3 | Who counts as the independent second person? | A person who did not make the decision. If only the Owner decides, the record says so |
| Q4 | May the second person check only a sample of the clear records? | Not now |
| Q5 | Are the evidence classes H, L, D and S clear, and is "H for name and concentration" the right minimum? | Section 2 and section 7 |
| Q6 | Can a wrong merge still happen? Please try the cases in sections 4 and 10 on paper | No automatic merge; every similar product is named and ruled out |
| Q7 | Would two reviewers with the same proof reach the same result? | Section 10, point 1 |
| Q8 | After the trial: the largest houses first (policy, section 6) or the mostly clear medium houses first (expansion plan)? | The author now prefers the medium houses |
| Q9 | May one proof for the whole file replace the check of every copied value? | Open. It belongs to the contract of U01; an opinion is welcome |

**Known weak points, named by the author:** the word list that sorts the records was not reviewed; the limit "fewer than half of the note labels agree" is a starting value; the nine cases in section 10 were never run; the first check could not open the maker's product page.

## 4. Not part of this review

Security, database code, whether any perfume may be stored or shown, images, matching, and whether `afnan-9-am` is accepted. A good result accepts no record and starts no work.

## 5. Answer form

```text
REVIEWER:            <name or model>     WROTE ANY PART OF IT: yes | no
DATE, TIME:
VERSION READ:        b7456f8e25a209c12f64964e323bf0bf34d51282
RESULT:              ACCEPT | ACCEPT WITH FINDINGS | CHANGES NEEDED

Q1: agree | disagree, reason
Q2: ...
Q9: ...

FINDINGS
No. | Severity (blocks / should change / note) | Section | Problem | Proposed wording

CASES TRIED ON PAPER: <which, and the result>
NOT CHECKED:         <what and why>
```

Please send the answer to the Human Owner. The author answers every finding and does not change the reviewer's text. After that, the Owner decides about the policy.
