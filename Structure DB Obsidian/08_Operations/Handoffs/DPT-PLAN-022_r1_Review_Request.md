---
id: DPT-PLAN-022-R1-REVIEW-REQUEST
project: DoomParfum By TK
type: review_handoff
status: open
owner: human-owner
updated: 2027-01-01
tags: [doomparfum, review, handoff, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Planning review: what is a note? (contract for materials and notes)

For the Human Owner, who sends it to ChatGPT. Written by the author of the text (Claude Code); **it is not a review.**

| Item | Value |
|---|---|
| Text | [[DPT-PLAN-022_Notes_and_Materials_Contract]], **r1** at [`f5ed370642a5c2f30ab8616e2662c423c1b529c9`](https://github.com/kraveerachat/DoomParfum-By-TK/blob/f5ed370642a5c2f30ab8616e2662c423c1b529c9/Structure%20DB%20Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-022_Notes_and_Materials_Contract.md) |
| SHA-256, Git blob | `d13166118be4ff3f523bc8ab95ffe9797ffe0b5428ab5bf4db2c7435d9f4d07c`, `17a818da5dfbd0c4caf6db55afe5b65fb9f85d86` |
| Base | `main` `eb792e6f834034ffb802c25ed70c209c8b0bb875` |
| It answers | [[DPT-PLAN-015_U02_Task_Proposal]] r4, section 9, "What U02-MN needs", six points |
| It rests on | DATA-02, 03 and 05 as accepted designs ([[Post_PR30_Owner_Decision_Register]], [[Post_PR30_Owner_Decision_Packet]]); [[Perfume_and_Note_Taxonomy]]; READ-1; the merged database, `database/migrations` 001 to 008 |

**In short:** a note is a word that a source uses for a smell, not a plant and not an ingredient. In doubt, two words are two notes. All accepted words stand in one reviewed file. The list of a perfume comes from one source, whole or not at all.

## Questions

| No. | Question |
|---|---|
| Q22-1 | Does the contract answer the six points of policy r4, section 9, without deciding DATA-04, the 43 proposals, the 44 records on hold or Khamrah? |
| Q22-2 | Is "in doubt, two notes" with the four reasons Q1 to Q4 clear enough that two people come to the same result? |
| Q22-3 | Is the vocabulary as an own source right, and is the limit to rights and credit clear enough? |
| Q22-4 | Are L1 to L10 complete and consistent with READ-1, DATA-03 and the database? |
| Q22-5 | Is the checker of section 8 really free of every gate of U04? |

**Where the author is least sure:**

1. **Section 4, one person for a simple word.** For identities the policy asks for two people always. Here the second person is asked for only where a word changes its meaning. This is P22-2, a question to the Owner.
2. **Section 4, the word shown.** The vocabulary is its own source, and the words in it come from somewhere. The text says that the rights are not settled by this. Is that enough?
3. **Section 7, a permission that ends.** In the trial the existing visibility rule hides the whole perfume. The text gives the decision to U04-MN and does not choose.
4. **Section 8.** The order of the map is U01, U02, U03, then U04. The checker is meant as a tool inside U02. If you see it as a start of U04, it has to wait.

**Not part of this review:** any single word; rights of a real source; the security of anything. The trial in section 9 was done by the author; its files are local.

## Answer form

```text
REVIEWER: model and version; "I wrote none of the reviewed text": yes or no
READ AT:  commit; what could not be opened
NOT RUN:  what you did not execute

Q22-1 to Q22-5: SATISFIED / NOT SATISFIED, each with the reason
FINDINGS: number, severity, section, what goes wrong
RESULT:   ACCEPT AS PLANNING / CHANGES REQUIRED
```

## Message

```text
Please review one planning contract for DoomParfum By TK (DPT-PLAN-022), in our existing
conversation. It says what a fragrance note is, when two words are the same note, and how
the note list of a perfume is taken over. It is the second part of U02.

Start here, it has the exact commit, the questions and the answer form:
"DPT-PLAN-022_r1_Review_Request.md" (branch plan/dpt-plan-022-notes-and-materials)

Say what you read at which commit, and what you did not run. Accept no word, claim,
identity, right, building start or merge. This is no security approval.
```

**After a good answer:** the Owner answers P22-1 to P22-3; then the one receipt and the merge.
