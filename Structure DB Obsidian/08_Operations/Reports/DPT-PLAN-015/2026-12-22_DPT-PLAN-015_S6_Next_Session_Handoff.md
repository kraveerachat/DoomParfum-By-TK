---
id: DPT-PLAN-015-S6-HANDOFF
project: DoomParfum By TK
type: handoff
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Handoff after DPT-PLAN-015 S6 (PUBLIC_SAFE)

For the next agent session. Check every state on GitHub and in Git first.

| Branch | Published | Local on top | Rule |
|---|---|---|---|
| `docs/dpt-plan-015-live-catalogue-preparation` | `bf6a394` (#50) | S6 | New authorization before any push |
| `feat/imp-web-03-mock-catalogue-v1-2` | `c68b5b9` (#48) | S7 records, `96d0200` | As above. Code stays `1f54af8` |
| `plan/p30-sus1-lr08-localized-404` | no | Amendment, `3cd6881` | Not in force before a merge |
| `feat/imp-web-04-localized-404-spike` | no | `829c3e9` | Evidence, not for merge |
| `docs/dpt-plan-011-pr42-post-merge-records` | `3d0dcee` (#46) | – | The Owner merges |
| `plan/p30-u03-wr7-standalone` | `cb34a1f` (#44) | – | No new review cycle unless commissioned |
| `feat/p30-u03-disposable-principal` | `1f2642e` (#43) | – | As above |

**Start with** [[DPT-PLAN-015_Owner_Decision_Packet_S6]] and do only what the Owner's answers name.

| Answer | Work |
|---|---|
| PUB | Fresh preflight, push the exact heads, open the Draft Planning PR for L1 |
| L1 A | After the independent review: apply findings. The merge puts it into force |
| R-CSV | Retrieve one file with the same method, compare it with the pinned hash, record both times |
| D-LIVE-1 | Draft the live English and Thai texts for the Owner's approval. No code |
| V1, U2, U1, S1 | Hand over the package. Do not review your own work |

**Do not:** accept claims, enter a retrieval time for a file that was not retrieved, reuse `database/scento_etl.py` for U04, add mock records, or start U02 or U04 to U07.

`validate_docs.py` stops at new image files, because it reads every changed file as text. On #48 it runs only with the images left out.

Demo: `http://localhost:3000`, container `doomparfum-web`. Leave it running.
