---
id: DPT-PLAN-021-AMENDMENT
project: DoomParfum By TK
type: planning_amendment
status: proposed
owner: human-owner
updated: 2026-12-26
revision: r2
tags: [doomparfum, planning-amendment, read, provenance, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Amendment to READ-1: the source address in a list

**PROPOSED, revision 2. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-021_READ-1_Amendment]]. In force only after an independent planning review, the Owner's answer to P21-1 and the Owner's merge. Until then READ-1 applies as written.

It is a separate text, because the Owner accepted READ-1 "including exact values in the pinned ADR/principal annexes" (APP-06, [[Post_PR30_Owner_Decision_Register]]). The accepted file is not edited: [[Post_PR30_First_Readonly_Web_Slice_ADR]], Git blob `11fc4eafbe73e210d636ce1010965a8d3a2435a0`, SHA-256 `5f5efb9ef3293b932957be6c9e48ab5f91c389fa6d0c2a5673cf16caca6b10e5`.

## 1. The problem

**READ-1 asks for two things that cannot both be true for a list:**

| Place in READ-1 | Text |
|---|---|
| `Post30CatalogueItem.v1`, a record in the list | "No source URLs, raw source key, buying/collection overlay or media locator." |
| `Post30Provenance.v1`, the origin of every field | "All required license notices must fit and be authorized, otherwise field unavailable." |

The merged read contract [[DPT-PLAN-019_Read_Contract_Name_and_Brand]] counts the source address as a part of the complete origin (section 2, A2 and E2). It also says why nobody may simply leave it out: "The stored permission does not say whether naming the address is a duty".

**The effect:** a perfume may stand in the list only if somebody has recorded that its address may be left out. No permission record has a place for that ([[DPT-PLAN-018_Storage_Contract_Name_and_Brand]], section 3). **So the list and the search would always be empty.** This was found while planning the read service, DPT-PLAN-020 ([#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63), not merged). That plan names two ways out and chooses none. This text proposes the first one, way A.

**Two merged parts already read READ-1 as this amendment does:** the shared test cases C-02 to C-08 are lists **with** source addresses, listed as answers that the contract accepts ([[DPT-PLAN-017_Shared_READ-1_Test_Cases_Plan]]), and the website's check of answers accepts them. That is an observation, not a permission. It does show that the way costs no change there.

## 2. The proposed text

**Only one sentence of READ-1 changes,** in the row `Post30CatalogueItem.v1`:

| Today | After the merge |
|---|---|
| "No source URLs, raw source key, buying/collection overlay or media locator." | "**The provenance of a usable field may carry its authorized `source_url` and `license_url`, exactly as `Post30Provenance.v1` allows. No other URL in the item.** No raw source key, buying/collection overlay or media locator." |

`license_url` was never forbidden. It is named so that "no other URL" does not take it away.

**Four rules belong to the sentence and come into force with it:**

| No. | Rule |
|---|---|
| R1 | **The same origin in both answers.** For the same state of the data, the origin of a field in a list or a search is the same as in the answer for this one perfume: publisher, source address, licence, licence address, credit and both dates. Only `reference` is made anew for each |
| R2 | **An address is never dropped from a list,** not to save space and not for any other reason. If it is null in the list, it is null for the single perfume too. For name and brand, DPT-PLAN-019 does not permit null at all |
| R3 | **Complete or not shown, decided by DPT-PLAN-019 and not here.** Its section 2 says which perfume is visible and which brand is usable: points 1 to 5, A1 to A4, E1 to E4. **This amendment replaces none of these conditions and makes no field usable that they do not make usable.** An `unavailable` field has value and origin null, so also no address |
| R4 | **The address stands in the origin and nowhere else:** not in a name, a page handle, a header, an error or a log |

**What R3 means for name and brand.** A brand rests on two facts: its own name, and the link from the perfume. Perfume name and link always rest on **one** source record. "Address not good" means: missing, only spaces, longer than 2,048 characters, with a control character, or not `https://`.

| Case | When | List, search and single perfume, the same in all three |
|---|---|---|
| **C1, all good** | Points 1 to 5, A1 to A3 and E1 to E4 hold | Name and brand are shown. Each has its complete origin, with its address |
| **C2, the origins do not match** | The brand's own fact comes from another source than the link (E1), or from the same source with another entry, for example another address (E2), or its permission holds a further condition (E3). Everything else is good | The perfume is shown with its name and the name's address. **The brand is `unavailable`:** no ID, no name, no origin, no address of either fact. A search for the brand does not find the perfume |
| **C3, only the brand's own fact is not good** | For example its address is not good, while the shared record of name and link is good (E2, E4) | As C2 |
| **C4, the shared record is not good** | A2 fails at the record of name and link, for example its address is not good or its permission holds a further condition, **also if the brand's own fact fails in the same way** | **The whole perfume is hidden.** In list and search: before paging, no gap, not counted. As a single perfume: the same answer as for an unknown one |

**So two different source addresses never stand in one usable pair of name and brand.** A second address does not make the brand usable; it is the reason why the brand is not shown. If one of the points 1 to 5 fails for the name, the link or the brand, for example because a permission has ended, the whole perfume is hidden, as in C4.

## 3. What stays exactly as it is

| Rule of READ-1 and READ-BUDGET-1 | Unchanged |
|---|---|
| What an address may be | "authorized safe HTTPS attribution URL or null", at most 2,048 ASCII bytes, never shortened |
| Permission | The address appears only while the permission for **this field** allows showing it: when it is read, and again at the last look before the answer is handed over. **This amendment gives no permission** and does not say that any source allows it |
| What is never sent | "No raw observation/record/rights UUID, private locator, local path, payload hash, raw value or unrestricted evidence dereference." The raw field `url` of a data set stays excluded, and so does the address of a permission paper |
| Size | A list has at most 65,536 bytes. "never a truncated success" |
| Form | No new key, no new type, no new version. `Post30Provenance.v1` has `source_url` already |
| Errors | They hold no address ([[State_and_Error_Contracts]]) |

**In the answer is not yet on the page.** This amendment lets the address travel from the service to the website's server. **An address in an answer fulfils no duty to name a source.** So U07-B takes over one duty from here:

- **If the licence or the permission of a value demands a notice or an address, every page that shows the value must show it too:** list, search and single perfume. Which notice a real source demands is decided with its permission.
- **The Owner may choose words, place and form. Nobody may leave a demanded notice out.**
- **If a page cannot show it, that page does not show the value.**
- Until this is built, the address does not go to the browser. Today's pages show no address at all (the website's open point FB-02, [#56](https://github.com/kraveerachat/DoomParfum-By-TK/pull/56)).

## 4. Effect on the other plans

| Plan | Effect |
|---|---|
| DPT-PLAN-018, storing | None. The address is already stored for each source record. No permission has to answer a new question |
| DPT-PLAN-019, reading | None. A2, A4, E2 and E4 already treat the address as required, for list, search and single perfume alike. The reading login may already read `source_records.source_url`: **no new right in the database** |
| DPT-PLAN-020, read service, proposed | Its rule in section 7 is written for the time until an amendment exists, and then ends: no perfume is left out because "nothing is said". In I-8 the address is then a part of every list record. How its test T20-26 reads then: below this table |
| DPT-PLAN-017, shared cases | None. No case and no expected result changes |
| Website | Its check of answers stays. What its pages show: section 3 |

**T20-26 after the merge of this text.** The test ends with "After way A: the address stands in the list in all cases". **"In all cases" means: whatever is recorded about leaving the address out, for every usable field with an authorized origin.** It never means an `unavailable` field or a hidden perfume. So the parts (a) to (d) of that test, which differ only in what is recorded about leaving out, all give C1. The cases C2, C3 and C4 give what section 2 says. **For the time after the merge this paragraph is the wording that counts.** It stands here, so that the reviewed text of DPT-PLAN-020 r4 stays as it is.

**The order of the merges does not matter.** If this text comes first, section 7 of DPT-PLAN-020 finds its condition fulfilled. If DPT-PLAN-020 comes first, its list stays empty until this text is merged. DPT-PLAN-020 makes this decision a condition for building U05-NB and U06-NB, because way B would change what U05 returns. **This amendment fulfils that one condition and no other.**

## 5. Does a record still fit?

Calculated from the limits alone: every text with its greatest number of characters, every character in its longest form, every address 2,048 characters and each of them doubled.

| Usable fields in the record | Without source addresses | With them | A page with one such record and the longest page handle |
|---|---:|---:|---:|
| Name and brand (first part) | 22,052 | 30,240 | 31,466 |
| All four fields that a list has | 41,760 | 58,136 | 59,362 |

- **One record always fits into 65,536 bytes,** also later with all four fields. The smallest space left is 6,174 bytes.
- Ordinary records grow little. Example: two addresses of 100 characters add 196 bytes to a record, 3,920 bytes to a page of 20.
- If a page does not fit, it holds fewer complete records and a next page follows (DPT-PLAN-020, section 6.2, proposed). No address is dropped for that (R2).

Calculation by the author, no acceptance evidence. `bound4.py`, only on the author's computer, SHA-256 `8309241851fa6a8166d51b921d6ab7636b668e29da0ee1567412ff5170887441`. The first line of the table agrees with the values in DPT-PLAN-020. The building task calculates it again from its own constants.

## 6. The other ways

| Way | For it | Against it |
|---|---|---|
| **A, this text** | One sentence. No permission has to answer a new question. Both answers name the same origin, so nobody has to judge what may be left out | One answer can hold up to 40 source addresses, 80 with all four fields. The answers get larger |
| **B:** record for each field whether a list may leave the address out | READ-1 stays | Changes DPT-PLAN-018 and DPT-PLAN-019. Somebody has to find out and decide the question for each permission. Perfumes without that answer stay out of the list |
| **Neither** | No change | The list and the search stay empty |

**Is it a risk that a list names many sources at once?** The same person with the same permission can already read each address in the answer for the single perfume. The list makes it faster, not possible. The limits for reading stay: 20 records for each page, 30 reads in 60 seconds.

**Advice:** way A. The planning reviewer of DPT-PLAN-020 r3 advised the same on 2026-12-26, as advice only. That was no review of this text.

## 7. What has to be shown later

Invented rows and addresses only. **All NOT RUN.** Each unit takes its lines over into its own acceptance.

| No. | Must be shown | By |
|---|---|---|
| T21-01 | **C1:** list, search for the name, search for the brand and single perfume give the same origin for the name and the same for the brand, except `reference`. Both hold the same address. One of 2,048 characters stands there complete | U05-NB for the values, U06-NB for the answer |
| T21-02 | **C2, C3 and C4, each on its own,** in list, search for the name, search for the brand and single perfume, with exactly the result of section 2, no gap and the right `has_more`. **C2 four times:** another source; the same source with another address; the same source with another entry (licence, credit); a further condition at the brand's own fact only. **C3 and C4** with each kind of "not good", as far as the database can store it: first only at the brand's own fact, then at the shared record, then at both | U05-NB for the values, with T19-04 and T19-06; U06-NB for the answer |
| T21-03 | An `unavailable` field holds no origin and no address. In C2 and C3 neither of the brand's two facts leaves a trace in the answer, except what the name shows for itself | U05-NB, U06-NB |
| T21-04 | In a whole list answer, addresses stand only in `source_url` and `license_url`. Headers, errors, page handles and logs hold none | U06-NB |
| T21-05 | A page that would be too long holds fewer records, and each of them has its address | U06-NB, with T20-05 |
| T21-06 | The permission is withdrawn after reading and before the handing over: the list with this address does not leave | U06-NB, with T20-06 and T20-23 |

What the visitor sees is not in this table. It belongs to U07-B, with the duty in section 3.

## 8. What this text does not do

- It starts no building and changes no code, no database and no page.
- It accepts no claim, identity, right or source. Claims stay 43 DEFER, 3 UNKNOWN, 0 ACCEPT.
- It does not say whether a licence demands its address. That is decided with each permission.
- It is no security approval. The security reviews of the reading login and of the read service look at the finished answers, with the addresses in them.
- It opens no other part of READ-1. Another need for a change needs its own text.

## 9. Questions

**For the planning reviewer.** For r1, Q21-1 and Q21-2 were satisfied, Q21-3 not in one point (F21-01). r2 answers that point:

| No. | Question |
|---|---|
| Q21-1 | Is the sentence in section 2 the only place in the accepted texts that keeps the address out of a list, and is the new sentence as narrow as it can be? |
| Q21-2 | Do R1 to R4 and section 3 keep the complete origin, the limits, the permission, the behaviour of an unavailable field, and the ban on private or unrestricted locators? |
| Q21-3 | Is the effect on the other plans in section 4 right, and is no merged text contradicted? |

**For the Owner, after the review:**

| No. | Question |
|---|---|
| **P21-1** | May the list carry the source address of each shown name and brand, as section 2 says (way A)? **Yes:** you merge this text. **No:** way B gets its own text, or the list stays empty |

## 10. Revisions

| Revision | Date | Change |
|---|---|---|
| r1 | 2026-12-26 | First version, `c725fdd5b889b9efd226b4ec599171490f38c669`. Reviewed on 2026-12-26: `CHANGES REQUIRED` for one point ([[2026-12-26_DPT-PLAN-021_r1_Planning_Review]]) |
| r2 | 2026-12-26 | **F21-01, MEDIUM:** T21-01 asked for a complete brand from another source than the name, which DPT-PLAN-019 excludes; T21-02 did not tell a mistake at the brand's own fact from one at the shared record. Now R3 names the conditions that count, section 2 has the four cases C1 to C4, T21-01 to T21-03 follow them, and section 4 says how T20-26 reads. **From the remark on Q21-2:** the duty to show a demanded notice goes to U07-B (section 3). The changed sentence of READ-1, R1, R2, R4 and the calculation are the same as in r1. Not confirmed yet |
