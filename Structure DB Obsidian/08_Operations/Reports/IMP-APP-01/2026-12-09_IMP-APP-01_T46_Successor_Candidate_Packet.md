---
id: IMP-APP-01-T46-SUCCESSOR-PACKET
project: DoomParfum By TK
type: review_packet
status: candidate
owner: human-owner
updated: 2026-12-09
tags: [doomparfum, implementation, application, p30-u03, t46, privileges, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S4: T46 successor candidate packet

PUBLIC_SAFE. Candidate evidence prepared for independent review, in response to S3 review finding R5. It is **not an accepted allowlist**: U03-T46 is **not passed**, and **C-PUBLIC-H stays BLOCKED** whatever is decided about this candidate. Predecessor packet: [[2026-12-06_IMP-APP-01_T46_Candidate_Review_Packet]] (unchanged). Report: [[2026-12-09_IMP-APP-01_S4_Report]].

## 1. Identity

| Item | Value |
|---|---|
| Candidate file | `service/tests/allowlists/t46_candidate_s4.json`, schema `dpt.t46.candidate.v2` |
| File SHA-256 (Git LF blob at `ed35f19`) | `7a8b16c6c1692e56ff536f8af30b6d076e02ecedd4ecfae8bff24b242ba5dd30` |
| Canonical content SHA-256 | `153d8c734ec29269121a03aa2b1e055e2001c7caf7578692bc306f2e7c1576f2` |
| Predecessor (`t46_candidate.json`) | file `6c875733…5ef31`, content `9e902bad…1d73b`. Preserved byte-for-byte, with its binding marked superseded (009 changed in S4) |
| Comparator | `service/tests/test_db_t46_s4.py` (class `T46_Successor`) |
| Entries | 3,237 routines, 725 types, 4 languages |

## 2. Binding (mandatory, all fields compared)

The comparator **fails** if `DPT_DB_IMAGE` is absent or not digest-pinned. It never skips.

- Database image `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`.
- Full `version()` `PostgreSQL 16.16 (Debian 16.16-1.pgdg13+1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 14.2.0-19) 14.2.0, 64-bit`, `server_version_num` 160016.
- Identity rendering `search_path=''`. Every routine is rendered `quote_ident(namespace).quote_ident(name)(identity arguments)`, and every type `namespace.name`, independent of the querying search path.
- Migrations 001–009 by Git LF SHA-256. 009 is `9b1ba032f41d453218683af6e3c142725ac0602a1b3f88cb1f5197afc3cc586d` (S4; S3 was `508df347…8ed5`). 001–008 are unchanged.

## 3. Migration-prefix inventories

Inventories were taken after each prefix 001…008 in a scratch database, which was dropped afterwards, and after 009 in the run database.

| Prefix | Inventory content SHA-256 |
|---|---|
| 001 | `2ba7a10c95b5468ea54f70186856fdc7665534e1208b2e8bd8587a0aa2397adf` |
| 002 | `9151090d92b3ed69e99ac77210a4e9717949f47e5aed3ad85e2efcbc938e638d` |
| 003 | `4c3a23aab6e9e3cc38c71606924f744c558c4a682917623c846ecbd214cac3c8` |
| 004 | `6c7b09bc2d9fc1628fd0fa6f79fb49a9d117bb8cbedab34ebbae8546c64f35c8` |
| 005 | `31a698ddd4abd128cd850217aabe3190fe291f11c5b7eab2343a28da819f155d` |
| 006 | `daa5e9cccf263a1fd57dc3acdd25e0b5c892b5075a15d6bca19dbf38a13e4f74` |
| 007 | `813b0101c6a4142ee67c5ed00d5162b15841a845390b3d9503b7f613bf9cdaf1` |
| 008 | `35daa4fcbc6175d9349b91187a935d69ec69b770108218055518514afa7dc1e0` |
| 009 | `153d8c734ec29269121a03aa2b1e055e2001c7caf7578692bc306f2e7c1576f2` (= the candidate) |

The 008 → 009 delta is exactly one routine: `dpt_guard.principal_id()`, granted via GROUP. No type or language changes.

## 4. Classification (provenance from actual ACLs and effective inheritance)

Provenance sources are `PUBLIC(default)`, `PUBLIC(explicit)`, the LOGIN itself, the GROUP, `member:<role>` and `owner:<role>`.

| Class | Count |
|---|---|
| Routine, built-in catalog, PUBLIC(default) | 3,236 |
| Routine, project, reachable (`dpt_guard.principal_id()`, GROUP; M6 and M7 checked) | 1 |
| Type, built-in catalog, PUBLIC(default) | 613 |
| Type, project, namespace unreachable to the LOGIN, PUBLIC(default) | 112 |
| Language `c`, `internal`, `plpgsql`, `sql`, PUBLIC(default) | 1 each |

There are no unexplained entries and no classification failures.

## 5. Capabilities (explicitly classified, including denied)

- **Granted:** CONNECT; TEMPORARY; USAGE on `pg_catalog`, `information_schema`, `public` and `dpt_guard`; membership in `dpt_catalogue_reader`.
- **Denied:** CREATE on the database; CREATE on every schema; any relation privilege (0).

**PUBLIC remainder, flagged and not accepted:** TEMPORARY on the database, and USAGE on the untrusted `c` and `internal` languages, come from PUBLIC defaults. They are listed for the C-PUBLIC-H decision. Catalog privilege predicates show only that the privilege exists; they do not establish that a capability can actually be exercised.

## 6. Negative controls (all detected)

Every control was detected:

- a missing entry;
- altered provenance (an explicit grant on `pg_catalog.lower(text)`);
- an unexpected namespace USAGE;
- a denied capability (CREATE);
- an unexplained entry;
- each tampered binding field (image, full version, version number, identity rendering, migrations);
- tampered candidate content.

## 7. Runs

| Run | Image / mode | Result |
|---|---|---|
| `s4t46b` | S3 test image, S4 tree mounted | All T46_Successor tests OK except the comparison (no committed candidate yet). The candidate was generated here |
| `s4db3` | S3 test image, S4 tree mounted, full DB suite | All seven T46_Successor tests OK; comparison `differing: []` |
| `s4final2` | Final S4 test image `sha256:1fe1a34a…5c17`, no mounts | All seven T46_Successor tests OK; comparison `differing: []`; live content = candidate `153d8c73…76f2` |

## 8. Decision requested

The independent reviewer decides whether this successor binding, qualification, prefix and classification method answers R5. The Owner then decides whether to retain the hash as candidate evidence. **No approval, no live use.** C-PUBLIC-H, C-REVAL, C-PROV and U06 keep their status.
