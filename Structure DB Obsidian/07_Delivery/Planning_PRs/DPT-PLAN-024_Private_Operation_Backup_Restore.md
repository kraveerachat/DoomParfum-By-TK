---
id: DPT-PLAN-024-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-01
revision: r1
tags: [doomparfum, planning, operations, backup, restore, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Private operation: place, backup and a restore that was really tried (U13)

**PROPOSED, revision 1. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-024_U13_Private_Operation]]. In force only after an independent planning review, the Owner's answers to P24-1 to P24-4 and the Owner's merge. **It sets nothing up, chooses no provider, creates no login, costs nothing and is no permission for Production.**

## 1. Goal

The merged map ([[Post_PR30_Dependency_and_Gate_Map]], row P30-U13) asks for an "OPS-EXACT-CONTRACT". It does not exist. This text says where the application runs, what is copied, how a copy is brought back, and what an old copy must never bring back.

**The main point:** a copy is a picture of the past. Bringing it back also brings back **permissions that have ended, logins that were closed, and private text that was deleted.** Section 5 is about that.

## 2. Where it runs

| Way | For | Against |
|---|---|---|
| **A. This computer,** reachable from this computer only | SUS-1 r8, section 13, is written for it. No cost, no account, no open port | Only usable here; off when the computer is off |
| B. An own small machine at home | Runs all the time | Needs names and certificates in the home network, and a new review of SUS-1, section 13 |
| C. A rented server or a cloud service | Reachable from everywhere | Private data leaves the house; cost; account; every network rule has to be reviewed again |

**Recommendation P24-2: A.** B and C are not closed for ever. Each needs a contract of its own.

**What runs:** the parts and networks of SUS-1 r8, section 13, unchanged: TLS in front, website, service, database, sign-in server with its own database. Only the TLS part has a port, on loopback. No part has a way to the internet.

| Rule | |
|---|---|
| **B1** | Every image is named by its digest. Nothing updates itself |
| **B2** | Start: databases, sign-in server, service, website, TLS. Stop: the other way round. If a start check of U03 fails, the service stays closed, not half open |
| **B3** | Secrets lie in files outside the repository, one file for each part that needs it. Never in an image, a log or a command line |
| **B4** | A health check says "running" or "not running", without version, name or number |
| **B5** | Logs hold times, kinds and counts, no perfume, note, name or secret; at most 14 days |
| **B6** | At 70 percent of the disk there is a message, at 85 percent nothing new is taken in (from [[P1_Storage_Hosting_and_Recovery]]) |
| **B7** | The mock previews on ports 3000, 3100 and 3101 stay separate and never see this data |

## 3. What is copied

| Part | How | Why |
|---|---|---|
| **Database** of DoomParfum | One file, `pg_dump` in its own format, a complete picture of one moment while the application runs | Facts, sources, permissions, private lists |
| **Roles,** without passwords | A second file. The first one does not hold them | Without it nothing can be brought back |
| **Database of the sign-in server** | The same way, a file of its own with a key of its own | It decides who is who. If it is lost, the binding of each person has to be made again |
| **Images** (from U09 on) | The files with their list of SHA-256 | A database copy holds no image |
| **Short note** | Time, version of PostgreSQL, last migration, digests of the images, SHA-256 and size of each file, number of rows | To recognise a wrong or damaged copy |

**Never in a copy:** passwords of the database logins, keys, certificates. They are made new.

**The list of ends** is kept beside the copies, never inside them (section 5).

## 4. How often, how long, where to

These are the values that [[P1_Storage_Hosting_and_Recovery]] proposed on 2026-11-10. They were never decided (OD-05).

| Point | Proposal P24-3 |
|---|---|
| How often | Once a day while the computer runs, and **before every migration** |
| How long | 7 daily and 4 weekly copies. **So nothing that was deleted lives longer than 5 weeks in a copy** |
| How much can be lost | The work of 24 hours at most |
| How long it takes to be back | 2 hours at most |
| Where to | A second place that does not fail together with this computer, for example an external disk that is normally unplugged. **Not a cloud** without an own decision |
| Encryption | Always, before the file leaves the computer. The key is kept in two places, neither beside the copies. The tool is not chosen |
| If a copy is missing | A message after 26 hours. A failed copy never replaces a good one |

A source whose permission demands earlier deletion is stronger than these values.

## 5. What an old copy must not bring back

U03 already has the answer for logins ([[Post_PR30_U03_Application_Principal_Contract_r7]], section 5A, points 3 and 4): every restore is a **quarantine event,** and the operator's ledger outside the database is the reference. This text keeps both unchanged and adds the same idea for permissions.

| Comes back with an old copy | What stops it |
|---|---|
| **A closed login, an old password, an old binding** | U03: every login is closed (`NOLOGIN`) before the server accepts any connection. A binding returns only by U03's steps R5 to R8 with a higher number than the ledger holds. Passwords are not in the copy |
| **A permission that has ended** | **The list of ends:** one line for each end of a permission: time, kind, internal ID. No name, no reason. It is written **before** the database is changed. After a restore every line is applied again before anybody is let in |
| **A session, a page handle, a running answer** | They live only in the memory of the service and end when it stops |
| **A private text that was deleted** | Nothing. It lives at most 5 weeks in the copies. **After a restore the person is told:** "This is the state of <day, time>. Later changes are missing, deleted entries may be back." (P24-4) |

**Why no list for private deletions:** the list would itself be private data, outside the database, and would have to be written at every click. For a bookmark with a note this is not worth it. Purchases (part 4 of U12) are never deleted, only added to.

**If the list of ends is lost or damaged,** the restored database stays closed. Then every permission has to be looked at again by a person.

## 6. Bringing it back

| Step | |
|---|---|
| **R1** | Stop service and website. **The old database is not touched,** even if it is damaged |
| **R2** | Compare the SHA-256 of each file with the note. Different: stop, take the copy before it |
| **R3** | A **new, empty** database without network, the same version of PostgreSQL. Never into a database that holds something |
| **R4** | Roles first, **every login as `NOLOGIN`.** Then the database, all or nothing |
| **R5** | Compare: rows of each table, structure, owners, rights, row rules (section 7). Run the full check of the model; the restore itself does not run it |
| **R6** | Apply the whole list of ends. Run the full check again |
| **R7** | U03: new passwords, bindings by R5 to R8 of that contract, start checks |
| **R8** | Look with one login: number of visible perfumes, one that must be hidden. Only then open the service |
| **R9** | Write down time, duration, copy, results. Keep the old database for 14 days, then delete it with its key |

(R1 to R9 here are the steps of this text. U03 has its own R1 to R8.)

**It may only be called a working backup after a restore was really done,** in a separate database: once before the first private entry of a real person, then every 3 months and after every new version of PostgreSQL.

**An update** of an image, of PostgreSQL or a migration is a small task of its own: copy, try on a restored copy, then change, then the start checks of U03 (U03-T46 after each migration). The way back is the copy before it.

## 7. What was tried

Author's trial, 2027-01-01, invented data, migrations 001 to 008, the draft migration 009 of #43 (unchanged), the sketches of DPT-PLAN-018, 019 and 023, PostgreSQL 16, two throw-away containers without network. **26 of 26 cases as expected. No acceptance evidence, no security review.**

| Seen | Meaning |
|---|---|
| An old copy brings back an ended permission, and the perfume is visible again. With the list applied it is hidden; applying the list twice changes nothing | Section 5 |
| A deleted private note comes back | P24-4 |
| The file with the roles lets every login in, as it is | R4 writes `NOLOGIN` first |
| A login gets a new internal number in the new database | An old binding can never be used again. That fits U03 |
| Without the roles the restore stops and leaves nothing. A second restore into the same database is refused | R3, R4 |
| Rows of every table, roles and memberships are the same. The text of the structure differs in 48 lines, only in brackets and in the order of role names. A copy of the copy has no difference | The comparison of R5 has to ignore these two things. It must not ignore anything else |
| One changed bit: in some runs the restore did not complain. The SHA-256 always shows it | R2 |
| A copy with rows that break a rule is restored without a complaint. The full check finds it | R5 |
| 1,480 perfumes with 13,320 note links: copy 0.3 s, 2.6 MB; restore 2.2 s; full check 10.0 s | 2 hours are more than enough for the technical part. R7 is done by a person and was not measured |

My first expectation for the comparison was wrong (identical text); the case was corrected after the cause was seen, and the first result is kept.

**Not tried:** encryption, the database of the sign-in server, U03's steps with real bindings, images, the external disk, a computer that fails in the middle of a copy.

| File, local only | SHA-256 |
|---|---|
| `run.py`, `run.out` | `eaa0c270ded2c58801d0a8b229ab239cce5f1e6302e59c4ec442afa9956c80bc`, `b4f62d07b7822ff1310c44da9d81a5a42954c6a6d75b084e2f14741649baa8c4` |
| `run_first.out` (first run, 21 of 22) | `cca44932ec25119ea6e39097c164490d94ce1bb13cc5883fdc781c3a7810ff7f` |
| `size.py`, `size.out` | `bcea056d0f645b0e87361873bcc69ac92941672b90d21dae4646f7a743559d85`, `af029c0334d199e3d268b51c5db8067945c30e1fc98a6f628500cd8e223824c6` |

**Already there:** Draft #8 holds `database/recovery.py` (roles file, comparison, test of objects) from 2026-11. It is blocked because of an unexplained time error while importing, not because of the restore. **The building task reads it first and takes over what fits, with a review of its own,** instead of writing it again. #8 itself is not touched, its error stays open, and its old good results are no evidence for this contract.

## 8. The building tasks, and what they wait for

| Task (proposed IDs) | Content | Waits for |
|---|---|---|
| **IMP-OPS-02** | Copy, compare, restore, list of ends, as commands for the operator; tried with invented data | U06 and U07 as the map says; this contract; an exact task |
| **IMP-OPS-03** | Setting up the place A, first start, first copy, first real restore | IMP-OPS-02 accepted; an independent security review of sections 3, 5 and 6; stage O of U03; SEQ-01 answered; **the Owner's own permission for operation** |

**Two conditions are added by this text, none is taken away:**

1. Before the first private entry of a real person (U12 in real use), one restore was really done.
2. The task that ends a permission (U04 in real use) writes the list of ends from the first day. An end that was not written down cannot be found later.

## 9. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P24-1 to P24-4 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T24-01 | Copy while somebody writes: one moment, nothing half |
| T24-02 | Restore into an empty database: rows, structure, owners, rights, row rules, memberships the same; full check passes |
| T24-03 | Damaged, half, missing, exchanged and wrong-version file: refused before anything is opened |
| T24-04 | Restore into a filled database: refused |
| T24-05 | During the whole restore no login of the application gets in |
| T24-06 | Permission ended after the copy: hidden after the restore, in list, search and single perfume. List applied twice: no change. List missing or damaged: stays closed |
| T24-07 | Login closed, password changed or binding renewed after the copy: the old one does not work (with U03-T45 and the restore cases of U03-T37) |
| T24-08 | The person sees the notice with the time of the copy |
| T24-09 | No secret in a copy, log, note or command line. A copy cannot be read without the key. A wrong key is refused |
| T24-10 | Crash in the middle of a copy and of a restore: the last good copy and the old database are unharmed |
| T24-11 | Deletion after 7 daily and 4 weekly copies; the last good one is never deleted |
| T24-12 | Time with the planned stock, with R7 |
| T24-13 | Ports and networks as SUS-1, APP03-T01; no way to the internet |
| T24-14 | Sign-in database: restored, old sessions do not work, the person is the same |
| T24-15 | Images (from U09): missing, changed and no longer permitted files are not shown |

## 10. Questions

| For the planning reviewer | |
|---|---|
| Q24-1 | Does section 5 keep U03's quarantine and ledger unchanged, and is the list of ends enough for permissions? |
| Q24-2 | Is the order R1 to R9 safe at every point where it can stop? |
| Q24-3 | Is it honest and acceptable that a deleted private text can come back with a copy for up to 5 weeks, with the notice? |
| Q24-4 | Does section 8 keep every condition of the merged map, and is the use of #8 right? |

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P24-1** | Is this the planning contract for private operation? | Yes, if the reviewer accepts it |
| **P24-2** | Does the first version run on this computer only (way A)? | Yes |
| **P24-3** | Are the values of section 4 right: daily, 7 and 4 copies, 24 hours, 2 hours, an external disk? | Yes |
| **P24-4** | May a deleted private note come back after a restore, for up to 5 weeks, if the person is told? | Yes |

## 11. Not decided

The tool for encryption; the exact disk; who the operator is if not the Owner; ways B and C; a second person; SEQ-01; the amendment that U03 needs for the second login (DPT-PLAN-023).

## 12. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
