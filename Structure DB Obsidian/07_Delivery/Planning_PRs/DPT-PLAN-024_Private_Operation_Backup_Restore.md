---
id: DPT-PLAN-024-CONTRACT
project: DoomParfum By TK
type: planning_contract
status: proposed
owner: human-owner
updated: 2027-01-02
revision: r4
tags: [doomparfum, planning, operations, backup, restore, public-safe]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# Private operation: place, backup and a restore that was really tried (U13)

**PROPOSED, revision 4. Documentation only.** `IMPLEMENTATION_NOT_STARTED=YES`. Task note: [[DPT-PLAN-024_U13_Private_Operation]]. In force only after an independent planning review, the Owner's answers to P24-1 to P24-4 and the Owner's merge. **It sets nothing up, chooses no provider, creates no login, costs nothing and is no permission for Production.**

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
| **B7** | All previews with invented data, on whatever port, stay separate and never see this data |

## 3. What is copied

**A copy is one set, or it is no copy** *(r2)***.** The parts belong together. A database of today with the sign-in server of last week would be a state that never existed.

| Part | How | Why |
|---|---|---|
| **Database** of DoomParfum | One file, `pg_dump` in its own format | Facts, sources, permissions, private lists |
| **Roles,** without passwords | A second file. The first one does not hold them | Without it nothing can be brought back |
| **Database of the sign-in server** | The same way, a file of its own with a key of its own | It decides who is who |
| **Images** (from U09 on) | The files with their list of SHA-256. A file never changes under its name, so only new ones are copied; the list names all | A database copy holds no image |
| **Short note** | Number of the set, time, versions of PostgreSQL and the sign-in server, **language setting of the databases** *(r2)*, last migration, digests of the images, SHA-256 and size of each file, number of rows, **number and SHA-256 of the last line of the list of ends** (section 5), **highest number in U03's ledger** | To recognise a wrong, damaged or mixed set |

**One moment for all parts** *(r2)***:** website, service and sign-in server are stopped while the set is made; the databases run but nobody writes. In the trial the copy of the main database took 0.3 s, so this is a short pause. It fits a computer that is switched off anyway: **a set is made when the application is stopped, or on command.** r1 copied while people work; then four parts would show four moments.

**The set counts only when every part is there,** compared with the note and read back from the place where it lies. Before that it is called "incomplete" and is never used.

**Which secret may be in which file** *(r4)*:

| Secret | Allowed | Everywhere else |
|---|---|---|
| Check values of the persons' passwords and second factors; the sign-in server's own signing keys; the secret of this application **as the sign-in server keeps it**; open sign-ins, depending on its version | **Only in the encrypted copy of the sign-in server's database,** which has a key of its own. Without them this file cannot be restored. It is the most sensitive file of the set. Section 5.3 says what happens with each before anything opens | Forbidden: the other files of the set, the note, logs, command lines, temporary files |
| Passwords of the database logins, also as check values; the same application secret **as a setting or file of service and website**; TLS keys and certificates; the service's own keys; the keys of the copies | **Nowhere.** They are made new | Forbidden, also inside an encrypted file |

The copy of the sign-in server is encrypted while it is written. An open version of it never lies on a disk.

**The list of ends and U03's ledger** are kept beside the copies, never inside them (section 5).

## 4. How often, how long, where to

These are the values that [[P1_Storage_Hosting_and_Recovery]] proposed on 2026-11-10. They were never decided (OD-05). **They are aims, no promises** *(r2)*.

| Point | Proposal P24-3 |
|---|---|
| How often | **Aim:** on every day on which the application was used, and **before every migration** |
| How long | 7 daily and 4 weekly sets |
| How much can be lost | **Everything since the last complete set.** With the aim reached that is one day. If a set failed or the disk was not connected, it is more |
| How long it takes to be back | **Aim:** 2 hours. Not known before a whole restore with all parts was done and measured (T24-12) |
| Where to | A second place that does not fail together with this computer, for example an external disk that is normally unplugged. **Not a cloud** without an own decision |
| Encryption | Always, before the file leaves the computer. The key is kept in two places, neither beside the copies. The tool is not chosen |

A source whose permission demands earlier deletion is stronger than these values.

### What is said about the protection *(r2)*

The operator's command shows one of three words, and the time of the last complete set. Nobody has to work it out.

| State | When | What follows |
|---|---|---|
| **Protected** | The last complete set was made and read back after the last use, or less than 26 hours ago; **and** a real restore was done in the last 3 months | – |
| **Late** | The last set is older, or the last try failed, or the restore is due | A message at every start, with the time since when everything would be lost. Private entries still work |
| **Not protected** | No complete set at all, or none that can be read, or never a real restore | **No first private entry of a real person, and no migration** |

A failed try never changes the time of the last good set and never replaces it. After three failed tries in a row the message stays until somebody has looked.

### How long something deleted can live on *(r2)*

r1 said "nothing lives longer than 5 weeks". **That was too much.** True is:

| Where | Normally | Longer, when |
|---|---|---|
| Daily and weekly sets | At most 35 days | The computer is off or the disk is not connected: nothing is deleted then. It happens at the next connection, **before** a new set is written |
| The last good set | As above | **No newer good set exists.** It is then kept, because otherwise nothing would be left. The state is "late" |
| Set before a migration | 35 days, like a daily one | As in the first line |
| The old database after a restore (R9) | 14 days | The computer is off |
| **A deleted entry that came back with a restore** | – | **Without limit,** until the person deletes it again. It also goes into all new sets |

Every set and every kept old database carries its own **delete-by date** in the note. The command shows everything that is past it and deletes it, the last good set excepted. **There is no fixed greatest number of days,** and none is promised to the person. Whether this is acceptable is the Owner's decision (P24-4), **before** the first real private entry.

## 5. What an old copy must not bring back

| Comes back with an old copy | What stops it |
|---|---|
| A closed login, an old password, an old binding | The closed door and U03's steps (5.1) |
| A permission that has ended, a selection that was taken back, an image that was put away | The list of ends (5.2) |
| An old state of the sign-in server: old passwords, keys, open sign-ins, persons who were shut out | 5.3 |
| A session of the service, a page handle, a running answer | They live only in the memory of the service and end when it stops |
| A private text that was deleted | Nothing. See section 4, and the notice in 5.4 |

### 5.1 The door stays shut *(r2)*

U03 r7, section 5A, points 3 and 4, calls every restore a **quarantine event.** r1 said it in short. Each of its conditions is kept, **none is replaced:**

| No. | Condition of U03 | Here |
|---|---|---|
| **D1** | Application logins are **refused by the server itself** (host-based authentication) until D2 is done | The new database starts with a rule that refuses every login but the operator's, and without network. Nothing has to be closed, because it was never open |
| **D2** | Every application login is `NOLOGIN` | The file with the roles is changed first, so each login is created as `NOLOGIN` |
| **D3** | Every activation record is `DISABLED` | Done and read back **before** the restore begins, outside the database |
| **D4** | A binding comes back only through fresh steps R5 to R8 of U03 | After everything else, one login at a time |
| **D5** | The number of the credential is higher than the **highest in the operator's ledger** | Compared with the ledger, not with the restored database. If the ledger is older than the number in the note of the set, or missing: stop |
| **D6** | The same for a restore of the mounted files, or of both | Every restore of any part is this event |
| **D7** | The service cannot notice it by itself | So it stays a duty of the operator and is not called a check of the service |

**Interrupted at any point means shut.** "Open" is not a state that remains when something stops; it is the last act and needs all of 5.2, 5.3 and R8. After a power cut the server starts with the refusing rule again (tried). R8 of U03, interrupted: back to `NOLOGIN` and a new number, as U03 says.

**Two kinds of access, never mixed** *(r4)***.** U03 itself demands checks with a real login (its R8, b), and R8 of this text looks at the result. That is no opening:

| | Normal access | Check by the operator |
|---|---|---|
| Who | Website, service, sign-in server, and every login of the application from its normal place | The operator, with **one** named login |
| When | **Never before the last act of R8** | Only in R7 (the probes of U03) and in R8 (the look), one check at a time |
| What the server lets in | Nothing | Exactly this login, this database, from this computer, as long as this check lasts |
| Everybody else at this time | – | Still refused, also with a right password; every other login is still `NOLOGIN` or not let in |
| The old password of this login | – | Refused. U03 demands that this is tried |
| End of the check | – | The rule is taken away **and the connections of this login are ended and counted: none.** A changed rule alone does not end a connection that is open |
| Stop in the middle | – | The exception does not survive: **each start of the server begins with the refusing rule** (D1). U03's own rule applies to the login: back to `NOLOGIN`, new number |

It takes nothing away from D1 to D7: U03 asks for the refusal by the server until D2 is done. Here it stays longer, and the check comes only after D2, D3 and the new password.

### 5.2 The list of ends *(r2)*

One line for each act that takes something out of sight: end of a permission, of a selection, of an image; also later ones of the vocabulary. **Two more kinds** *(r4)***:** "restored", with number and time of the set, and "notice ended" (5.4). They change nothing in the catalogue and are counted, chained and witnessed like the others. **Number, time, kind, internal ID, SHA-256 of the line before, own SHA-256.** No name and no reason.

| Point | Rule |
|---|---|
| **Order** | Numbers 1, 2, 3 without a gap. First the line, then the database. In the **same** transaction as the change the database stores the number and SHA-256 of the line |
| **Nothing wrong inside** | A changed, missing or exchanged line breaks the chain |
| **Nothing missing at the end** | A list that is only too short looks perfect in itself (tried). So its last number and SHA-256 are also kept in **witnesses:** the database, the note of every set, and U03's ledger, which takes them over at every set and at every activation. **The list must contain every witness that can be found** |
| **Two places** | On the computer and beside the sets. Both are compared; the longer one counts if the shorter one is its beginning. Otherwise: stop |
| **Changed permission** | The database does not allow a permission to be changed, only to be ended (`dpt_guard.append_only`, migration 005). A shorter time or another use is therefore an end and a new permission. The list holds the end |
| **Renewed permission** | Has an ID of its own. No line of the list touches it. If it was given after the copy, it is missing after the restore: **less is shown, never more.** It is entered again from its evidence |
| **End by date** | Needs no line. It needs a right clock: R3 compares it |
| **Applying** | Line by line from the number that the restored database knows. Each line is done once or not at all. A second time changes nothing |

| State of the list | What happens |
|---|---|
| Complete, all applied | The door may be opened, if the rest is done |
| Complete, partly applied; interrupted | Shut. The next start goes on from the last number |
| Older than any witness, broken, two different ones, missing, no witness at all | **Shut, and it stays so.** A person looks at every permission again and starts a new list. The old one is kept. **The first line of the new list is "restored"** *(r4)*, with the time of the newest set that is known, otherwise with the day of the new list: nobody can prove that no notice was open |
| In daily work: the line is written, the change failed | The end has **not** taken effect. The command says so and tries again; the service does not start while a line is open. If the second try fails, the service is stopped |

**What remains, said openly:** if list, database, notes of all sets and the ledger are **all** old in the same way, nobody can notice it. That is the same limit as U03's for its own ledger. It is why the list lies in two places.

**No list for deleted private texts:** it would itself be private, outside the database, and would have to be written at every click. Purchases (part 4 of U12) are never deleted, only added to.

### 5.3 The sign-in server *(r2)*

It is restored with the same set, without network, and stays closed like the database.

| Comes back | What is done before it opens |
|---|---|
| Open sign-ins, long-lived tokens, started sign-ins | All deleted, in every case, whether this version stores them or not |
| Its signing keys | New ones. The old ones are removed, not only replaced. The service accepts only the new ones |
| The secret of this application | New, by the same rule as every secret (B3) |
| Passwords and second factors of the persons | They may be older than the last change. **Each person sets the password again before the first sign-in,** and the second factor too if it was changed after the set or this is not known |
| A person who was shut out after the copy | The operator compares the persons with U03's ledger. Who has no valid binding there gets none |
| The internal number of a person | The same as before, so the binding fits. The **binding itself** comes only from U03, R5 to R8 |
| Settings: addresses, allowed times | Compared with the recorded ones of SUS-1. Different: stop |

If this part of the set is missing or damaged: a new sign-in server and new bindings for every person. **Never the one from another set.**

### 5.4 Only the whole set opens the door *(r2)*

**The restored database alone opens nothing.** All four have to be true: database and roles compared (R5); list of ends applied and complete (R6); sign-in server clean (5.3); images compared with the list, from U09 on. If images are missing or wrong, the operator may open without them: then no picture is shown, and that is written down.

| What was lost | What is brought back |
|---|---|
| One of the two databases, or the roles | **Both databases and the roles,** from one set |
| Only image files | The files with the right SHA-256. This is no return to an older state, so nothing else is touched |
| Only secrets or mounted files | New ones, U03's steps (D6) |

**The notice for the person:** "This is the state of <day, time>. Later changes are missing, deleted entries may be back." The restore writes the time of the set into a small file; **the door does not open without this file.** READ-1 is not changed for it. Words, place and the Thai text belong to the frontend, with the Owner's approval.

**The file always exists and says one of two things** *(r4)***.** In r3 a missing file was the normal state. So a lost file looked like a restore that nobody had to be told about.

| Part of the file | Content |
|---|---|
| State | `normal`, or `restored` with the time of the set |
| Where it comes from | Number and SHA-256 of the line in the list of ends that made this state; before the first restore the last line at the time of writing, or "start" |

**The list of ends is the memory, the file is only its copy for the website.** The last line "restored" or "notice ended" says which state is true; if there is none, it is `normal`. The list has numbers, a chain, witnesses and a second place (5.2), so this state cannot get lost quietly. Only the operator's command writes the file. The website may read it, nothing else.

| Found at the start | Result |
|---|---|
| List and file both say `normal` | Starts without a notice |
| Both say `restored`, same line, same time | Starts, notice on every private page |
| List: "notice ended"; file: still `restored` | Starts **with** the notice, and the command says that the ending is not finished. Too long is harmless |
| **List: `restored`; file: `normal`, another line or another time** | **Does not start** |
| **File missing, unreadable, without a valid time, with a time in the future, or from a line that the list does not have** | **Does not start,** whatever the list says |
| The list itself is missing, older than a witness or broken | Shut (5.2) |

- **Two look at it.** The start command compares file and list before it starts the website. The website looks at the file alone and does not start without a readable one, also when somebody starts it past the command. It is started only by the command; the container program does not start it again by itself.
- **The website reads the file only when it starts** *(r3)*. If the file is lost while the website runs, the notice stays; the next start stops and says why. The command can write the file again from the list.
- **Ending the notice is an act of the operator, in this order:** the line "notice ended" into the list, both places and the database, as for every line; then the file `normal`; then a new start of the website. Stopped in between: the notice stays. Who, when and why goes into the record of R9; the line itself says only which set.
- **Price:** a damaged file stops the website until the operator has run the command. That is wanted.
- **Said openly:** who puts an older file `normal` in place by hand **and** starts the website past the command, gets it without the notice. The next start by the command finds it. Against the operator's own intention no file helps.

## 6. Bringing it back

| Step | |
|---|---|
| **R1** | Stop website, service and sign-in server. Activation records on `DISABLED` and read back (D3). **The old databases are not touched,** even if they are damaged |
| **R2** | Choose one set. Compare the SHA-256 of each file with its note. Different or incomplete: stop, take the set before it |
| **R3** | **New, empty** databases without network, with the refusing rule of D1. The same version of PostgreSQL **and the same language setting** as in the note *(r2: the comparison of names depends on it, DPT-PLAN-022)*. Compare the clock. Never into a database that holds something |
| **R4** | Roles first, **every login as `NOLOGIN`** (D2). Then the databases, each all or nothing |
| **R5** | Compare: rows of each table, structure, owners, rights, row rules (section 7). Run the full check of the model; the restore itself does not run it |
| **R6** | Check the list of ends against all witnesses, then apply it (5.2). Run the full check again |
| **R7** | Clean the sign-in server (5.3). Then U03: new passwords, bindings by R5 to R8 of that contract with a number above the ledger (D4, D5). Its probes are checks by the operator (5.1) *(r4)* |
| **R8** | **Write the line "restored" into the list, both places and the database; then the file `restored` with the same line and time; read both back and compare them with the note of the set** *(r4)*. Look with one login, as a check by the operator (5.1), still without service and website: number of visible perfumes, one that must be hidden. End this check, no connection left. **Only now** replace the refusing rule by the normal one of U03 and start the service with its own start check; then the website by the start command (5.4) |
| **R9** | Write down time, duration, set, results. Keep the old databases until their delete-by date (14 days), then delete them with their key |

**Where it may stop, and what is open then** *(r2)*

| Stopped after | State | How to go on |
|---|---|---|
| R1, R2 | Nothing new exists. The old databases are as they were; their activation records stay `DISABLED` | Continue, or start the old state again **only** by U03's steps with new numbers |
| R3 to R6 | New databases behind the refusing rule, every login `NOLOGIN` | Throw them away and begin at R3, or go on at R6 from the last number |
| R7 | Some logins may have a new password. The refusing rule still stands | U03's own rule: back to `NOLOGIN`, new number |
| R8, before the rule is replaced | Shut. If the line "restored" is written and the file is not, the start command refuses too *(r4)* | Repeat R8. A second line "restored" for the same set does no harm |
| R8, after it | Open, and everything was checked before. **The notice is on until the operator ends it** *(r4)* | – |

(R1 to R9 here are the steps of this text. U03 has its own R1 to R8.)

**It may only be called a working backup after a restore was really done,** in a separate database: once **with all parts of the set** before the first private entry of a real person, then every 3 months and after every new version of PostgreSQL.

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
| 1,480 perfumes with 13,320 note links: copy 0.3 s, 2.6 MB; restore 2.2 s; full check 10.0 s | The database part is short. **No statement about the 2 hours:** R7, the sign-in server and the disk were not measured |

**Second trial, for r2,** same base, one container: **17 of 17 cases as expected.**

| Seen | Meaning |
|---|---|
| A list that was cut off at the end fits together in itself. Only a witness shows that it is too short. A list older than the copy is shown by the number in the restored database | 5.2 |
| One changed line, two exchanged, one left out, a whole other list, no list, no witness: each refused | 5.2 |
| Interrupted after the second line: shut, and it went on from there. All lines once more: no change. A stop between list and database: shut until the line was applied | 5.2 |
| A permission given later is not touched by the list | 5.2 |
| With the refusing rule a login that **may** log in is refused by the server itself, also after a restart of the server | D1 |

My first expectation for the comparison was wrong (identical text); the case was corrected after the cause was seen, and the first result is kept.

**Not tried:** encryption, **the sign-in server and everything in 5.3,** a set of several parts, U03's steps with real bindings, its ledger as a witness, images, the external disk, a computer that fails in the middle of a copy.

| File, local only | SHA-256 |
|---|---|
| `run.py`, `run.out` | `eaa0c270ded2c58801d0a8b229ab239cce5f1e6302e59c4ec442afa9956c80bc`, `b4f62d07b7822ff1310c44da9d81a5a42954c6a6d75b084e2f14741649baa8c4` |
| `run_first.out` (first run, 21 of 22) | `cca44932ec25119ea6e39097c164490d94ce1bb13cc5883fdc781c3a7810ff7f` |
| *(r2)* `ends.py`, `ends.out` | `7ab98a03cc65247f0417622643658a8372ab8b5a84f687cd8f59a18a405115bb`, `3c22d1b1fdd166d97d446d9a193fa0e3e0a420cb01b8414c05759cc0c88e1582` |
| `size.py`, `size.out` | `bcea056d0f645b0e87361873bcc69ac92941672b90d21dae4646f7a743559d85`, `af029c0334d199e3d268b51c5db8067945c30e1fc98a6f628500cd8e223824c6` |

**Already there:** Draft #8 holds `database/recovery.py` (roles file, comparison, test of objects) from 2026-11. It is blocked because of an unexplained time error while importing, not because of the restore. **The building task reads it first and takes over what fits, with a review of its own,** instead of writing it again. #8 itself is not touched, its error stays open, and its old good results are no evidence for this contract.

**Model for r4, without a database.** `r4/notice_model.py` stops after each single act of restoring and of ending the notice, damages or exchanges the file in six ways and then asks the start rule of 5.4: 30 cases. The notice was silently gone although nobody had ended it: **never by the rule of r4, in 2 cases by the rule of r3** (file lost). Without damage the website could be started in every state after the opening. It is a calculation about the rule; command, website and server were not run, and the check by the operator (5.1) was not tried. **No acceptance evidence.** SHA-256: `notice_model.py` `15c58b7508447c1b0b32ff54f9575edf99adae80144013ae4f344224da69430f`, `notice_model.out` `c147320ee8b4ea4df9489fb1a156ac30a6def1c993a0c0658e7c949bd706c30a`.

## 8. The building tasks, and what they wait for

| Task (proposed IDs) | Content | Waits for |
|---|---|---|
| **IMP-OPS-02** | Copy, compare, restore, list of ends, as commands for the operator; tried with invented data | U06 and U07 as the map says; this contract; an exact task |
| **IMP-OPS-03** | Setting up the place A, first start, first copy, first real restore | IMP-OPS-02 accepted; an independent security review of sections 3, 5 and 6; stage O of U03; SEQ-01 answered; **the Owner's own permission for operation** |

**Three conditions are added by this text, none is taken away:**

1. Before the first private entry of a real person (U12 in real use), one restore was really done.
2. The task that ends a permission (U04 in real use) writes the list of ends from the first day. An end that was not written down cannot be found later.
3. *(r2)* P24-4 is answered before the first private entry of a real person.

## 9. Accepted when

For this contract: a verdict of a planning reviewer who is not the author, P24-1 to P24-4 answered, one receipt, the Owner's merge. For building, all **SPECIFIED, NOT RUN:**

| Test | Shows |
|---|---|
| T24-01 | *(r2)* The set is refused while website, service or sign-in server run. All parts carry the same number and moment. One part missing or from another set: no set |
| T24-02 | Restore into an empty database: rows, structure, owners, rights, row rules, memberships the same; full check passes |
| T24-03 | Damaged, half, missing, exchanged and wrong-version file: refused before anything is opened |
| T24-04 | Restore into a filled database: refused |
| T24-05 | *(r2, r4)* **(a) Normal access:** website, service, sign-in server and each login from its normal place, with a right password, after every step of R1 to R8 before the last act, **also while a check by the operator runs, and after a stop and a restart of the server at every step:** always refused. **(b) Check by the operator,** only in R7 and R8: the one named login with the new password from this computer gets in. Refused: the same login before and after the check, with the old password, from another place, and every other login at the same time. After the check: no connection left. Stop during the check: after the restart it is refused. **(c)** D1 to D7 each broken once: the door does not open |
| T24-06 | Permission ended after the copy: hidden after the restore, in list, search and single perfume. List applied twice: no change |
| T24-07 | Login closed, password changed or binding renewed after the copy: the old one does not work (with U03-T45 and the restore cases of U03-T37) |
| T24-08 | The person sees the notice with the time of the copy on every private page, in both languages. Without the file the door does not open *(r2)*. *(r4)* Each row of the table in 5.4, by the command and past it. **File lost, damaged, exchanged for an older one or for one of another set, while the website runs and while it stands: never a start without the notice by the command, and no start at all without a readable file.** Stop after each act of writing and of ending. Ended: gone after the next start, and the line is in the list. New list after a lost one: notice on |
| T24-09 | *(r4)* A known value is planted for each secret of the table in section 3. **(a) Allowed ones:** found in the decrypted copy of the sign-in server's database and nowhere else. **(b) Forbidden ones:** in no file of the set, **also after decryption.** Both: not in the note, logs, command lines or temporary files. No file can be read without its key; the key of another file and a wrong key are refused |
| T24-10 | Crash in the middle of a copy and of a restore: the last good copy and the old database are unharmed |
| T24-11 | Deletion by the delete-by date for daily, weekly, pre-migration sets and the old database. *(r2)* Computer off for 60 days, disk missing, no newer good set: what section 4 says, and the command shows it |
| T24-12 | *(r2)* Time of a **whole** restore by a person, all parts, with the planned stock. Before it no recovery time is named anywhere |
| T24-13 | Ports and networks as SUS-1, APP03-T01; no way to the internet |
| T24-14 | *(r2)* Each row of 5.3: old session, old token, token signed with an old key, old application secret, old password, old second factor, a person shut out after the copy, changed setting: none works. The right person gets in with a new password and has the same number |
| T24-15 | Images (from U09): missing, changed and no longer permitted files are not shown |
| T24-16 *(r2)* | List of ends: missing, old, cut off, one line changed, exchanged or left out, two different lists, no witness, each witness alone newer: the door stays shut and the reason is named to the operator |
| T24-17 *(r2)* | List partly applied, stopped at each line; line written and database failed; permission shortened, renewed, given after the copy; end by date with a wrong clock |
| T24-18 *(r2)* | The three states of section 4: each way into and out of them, failed tries, disk full, set that cannot be read back. "Not protected": no first private entry, no migration |
| T24-19 *(r2)* | Another language setting or version of PostgreSQL than in the note: refused in R3 |

## 10. Questions

| For the planning reviewer | |
|---|---|
| Q24-1 | Does section 5 keep U03's quarantine and ledger unchanged, and is the list of ends enough for permissions? |
| Q24-2 | Is the order R1 to R9 safe at every point where it can stop? |
| Q24-3 | Is section 4 honest about how long a deleted private text can live on, with every exception named? |
| Q24-4 | Does section 8 keep every condition of the merged map, and is the use of #8 right? |

*(r2)* On r1 Q24-4 was answered with SATISFIED, the others with NOT SATISFIED: [[2027-01-01_DPT-PLAN-024_r1_Planning_Review]].

*(r4)* On r3 F24-01 to F24-05 were CLOSED, Q24-1 and Q24-3 SATISFIED and Q24-4 not weakened; Q24-2 was still open, with three new findings: [[2027-01-02_DPT-PLAN-024_r3_Delta_Review]].

| For the Owner, after the review | | Recommendation |
|---|---|---|
| **P24-1** | Is this the planning contract for private operation? | Yes, if the reviewer accepts it |
| **P24-2** | Does the first version run on this computer only (way A)? | Yes |
| **P24-3** | Are the aims of section 4 right: on every day of use, 7 and 4 sets, 2 hours, an external disk? | Yes |
| **P24-4** | May a deleted private note live on in copies, normally 35 days and longer in the named cases, and come back after a restore until it is deleted again, if the person is told? | Yes, for bookmarks with a note. It is your decision, and without it no real private entry is made |

## 11. Not decided

The tool for encryption; the exact disk; the sign-in server itself and how its version stores sign-ins; who the operator is if not the Owner; ways B and C; a second person; SEQ-01; the amendment that U03 needs for the second login (DPT-PLAN-023).

## 12. Revisions

| Revision | Change |
|---|---|
| r1 | First text, 2027-01-01 |
| **r2** | After the planning review of r1 (F24-01 to F24-05), 2027-01-01. **F24-01:** U03's conditions one by one, D1 to D7; shut is the normal state; table of stops (5.1, 6; T24-05). **F24-02:** list of ends with numbers, chain and witnesses; changed and renewed permissions; what happens in each bad state (5.2; T24-16, T24-17; new trial). **F24-03:** one set at one moment; sign-in server cleaned; only the whole set opens (3, 5.3, 5.4; T24-01, T24-14). **F24-04:** "5 weeks" taken back, every exception named, delete-by date, P24-4 reworded (4; T24-11). **F24-05:** aims instead of promises, three states of protection, no recovery time before a real restore (4; T24-12, T24-18). **From the website's author:** the file with the time for the notice (5.4), all previews (B7). **Own addition:** language setting of the database (3, R3; T24-19) |
| **r3** | 2027-01-01, before any publication of r2, from two questions of the website's author: when a removed notice file counts, and what an unreadable one means (5.4; R8; T24-08). Nothing else changed |
| **r4** | After the delta review of r3 (F24-R3-01 to F24-R3-03), 2027-01-02. **F24-R3-01:** the file always exists with the state `normal` or `restored`; the state itself is kept in the list of ends; a lost or exchanged file never means "no notice" (5.2, 5.4, R8; T24-08; model in section 7). **F24-R3-02:** table of allowed and forbidden secrets for each file (3; T24-09). **F24-R3-03:** normal access and check by the operator apart (5.1, R7, R8; T24-05). Nothing else changed |
