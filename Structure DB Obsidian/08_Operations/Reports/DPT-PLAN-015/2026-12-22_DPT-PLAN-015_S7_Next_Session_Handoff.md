---
id: DPT-PLAN-015-S7-HANDOFF
project: DoomParfum By TK
type: handoff
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning, real-data]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# Handoff after DPT-PLAN-015 S7 (PUBLIC_SAFE)

For the next agent session. Check every state on GitHub and in Git first.

| Branch | Published | Local on top | Rule |
|---|---|---|---|
| `docs/dpt-plan-015-live-catalogue-preparation` | `ca23e96` (#50) | S7 | New authorization before any push |
| `feat/imp-web-03-mock-catalogue-v1-2` | `96d0200` (#48) | S8 records, `2facfd2` | As above. Code stays `1f54af8` |
| `plan/p30-sus1-lr08-localized-404` | `3cd6881` (#51) | Revision 2, `dc5088e` | As above. Not in force before a merge |
| `plan/dpt-ops-005-validator-binary-files` | no | `ab091df` | As above. The tool itself is unchanged |
| `feat/imp-web-04-localized-404-spike` | no | `829c3e9` | Evidence, not for merge |
| `docs/dpt-plan-011-pr42-post-merge-records` | `3d0dcee` (#46) | – | The Owner merges |
| `plan/p30-u03-wr7-standalone` | `cb34a1f` (#44) | – | No new review cycle unless commissioned |
| `feat/p30-u03-disposable-principal` | `1f2642e` (#43) | – | As above |

**Start with** [[DPT-PLAN-015_Owner_Decision_Packet_S7]] and do only what the Owner's answers name.

| Answer | Work |
|---|---|
| PUB | Fresh preflight, push the exact heads, update the descriptions. #51 still describes revision 1 |
| V1, U2, S1 | Hand over the package. Do not review your own work |
| L1 | After the independent planning review: apply findings. S also needs a security review and another Docker build |
| D-LIVE-1, TXT | Enter the Owner's wording in the table. No code before U07-3 is authorized |
| I1 | Collect proof only in the way named; keep it private; record address or object, time and hash |
| VAL1 | Draft Planning PR, merge by the Owner, then one small implementation PR |

**Do not:** accept claims, answer DATA rows, reuse `database/scento_etl.py` for U04, add mock records, start U02 or U04 to U07, or retrieve another file. Both retrieval permissions are used.

Demo: `http://localhost:3000`, container `doomparfum-web`. Leave it running.
