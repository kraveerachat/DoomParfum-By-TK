---
id: DPT-PLAN-015-U02-A1-INSTRUCTION
project: DoomParfum By TK
type: review_handoff
status: ready-to-send
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, planning, real-data, review, handoff, public-safe]
source_of_truth: "../../README.md"
---

# Messages for the reviewers of policy r3 and amendment A1

For the Human Owner, who sends them. Written by the author of both texts (Claude Code); it is not a review. The [[DPT-PLAN-015_U02_A1_Combined_Review_Package]] is unchanged. **Both verdicts are PENDING.**

> **Update 2026-12-25: send message 2 only.** Message 1 is replaced by part A of [[2026-12-25_Core_Sprint_Consolidated_Review_Request]], because the policy is now revision 4 and the Owner wants its review in the existing conversation. The person who reviews A1 judges it with policy r4 and is asked one more thing: does "told apart by the house's own evidence" in A1-3 (e) allow documents of different dates, as section 4 of r4 describes it?

**Owner decision R-34, 2026-12-24:** for policy r3, version `6543af4`, a new ChatGPT chat counts as the fresh reviewer who is not an author, if it states the earlier involvement of ChatGPT. **Amendment A1 waits for a person,** because ChatGPT suggested its idea. Therefore the one message is now two. This replaces sections 10 and 13 of the package in this point.

## Message 1: policy r3, for ChatGPT

Use a new chat outside any project, with memory and the use of earlier chats switched off. Do not use the chat of another review of this project.

```text
You are asked for an independent planning review of one short text. You need no account,
code or private file. This is a new chat: please use no memory of this project.

START HERE (public), the review package:
https://github.com/kraveerachat/DoomParfum-By-TK/blob/cd1492c0dd7fbc30637f4acbc836e76d0190c30a/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-015_U02_A1_Combined_Review_Package.md

THE TEXT: identity policy r3, commit 6543af45a37f6fa6c6dc7e26bc2b6dddc065717c
https://github.com/kraveerachat/DoomParfum-By-TK/blob/6543af45a37f6fa6c6dc7e26bc2b6dddc065717c/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_U02_Task_Proposal.md
SHA-256 3e9833d9d381bb044e4bb9907f7efbd8856eaec59a2b9ae3958748c4924397cb

Judge it with rule DATA-02 exactly as it stands (quoted in section 2 of the package).
The package also describes a second text, amendment A1. Do not judge A1 and give no
verdict 2. A person will review it.

Please give a result for each topic:
  T1 Unknown edition: are "not stated", "not checked" and "conflict" kept apart?
     (package, section 4)
  T2 Similar products, and products no longer sold: may two documents of different
     dates tell them apart? (section 5)
  T3 Materials such as mint and bergamot: is a separate later contract enough, or must
     the policy be completed first? (section 6)
  T4 From 5 records to 1,479 perfumes: does the policy still work, one house in each
     batch? (section 7)

Then answer R1 to R7 (section 9), try the nine cases of the policy, section 10, on
paper, and fill in the blocks REVIEWER and VERDICT 1 of the form (section 11).

PLEASE STATE: your model and version; whether this chat is new; what you knew about the
project before; what you read and at which commit; what you could not open or check.
Repeat this in your answer: "An earlier ChatGPT conversation reviewed revision 2 of this
policy, and its findings led to revision 3."

Section 10 of the package says who can review. The Owner decided on 2026-12-24 that a
new ChatGPT chat counts for this text.

This is not a security review. Accept no perfume, claim, edition or right. Your answer
is advice to the Owner and puts nothing in force.
```

## Message 2: amendment A1, for a person

For a person who did not write the text and has not worked on this project. No AI model answers in their place.

```text
You are asked for an independent planning review of one short text. You need no account,
code or private file. Please read and judge it yourself, without an AI tool.

START HERE (public), the review package, sections 1 to 5:
https://github.com/kraveerachat/DoomParfum-By-TK/blob/cd1492c0dd7fbc30637f4acbc836e76d0190c30a/Structure%20DB%20Obsidian/08_Operations/Handoffs/DPT-PLAN-015_U02_A1_Combined_Review_Package.md

THE TEXT: amendment A1 r1, commit 3fbc530dfdfc956d50a5442278798d1c3a36053b
https://github.com/kraveerachat/DoomParfum-By-TK/blob/3fbc530dfdfc956d50a5442278798d1c3a36053b/Structure%20DB%20Obsidian/06_Engineering/DPT-PLAN-015_DATA-02_Amendment_No_Stated_Edition.md
SHA-256 871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e

In one sentence: today the rule DATA-02 asks for proof of the exact edition of a perfume.
A1 would allow a record when the maker names no edition, under fixed conditions.
Judge it as a change to DATA-02 (quoted in section 2 of the package). It is not in force.

Please answer D1 to D6 (section 9), try the cases N1 to N8 (A1, section 6) on paper, and
fill in the blocks REVIEWER and VERDICT 2 of the form (section 11). Leave out verdict 1;
the policy r3 is reviewed by somebody else.

PLEASE STATE: your name or initials; whether you knew the project before; what you read;
what you could not check.

Accept no perfume, claim, edition or right. Your answer is advice to the Owner and puts
nothing in force.
```

**What comes back** goes to the Owner unchanged. A good verdict 1 lets the Owner decide about the policy; it does not wait for verdict 2. A good verdict 2 lets the Owner accept A1 in writing; A1 is in force only after a separate merge with the register entry. Until then DATA-02 stays as it is, and a product without a stated edition stays OPEN.
