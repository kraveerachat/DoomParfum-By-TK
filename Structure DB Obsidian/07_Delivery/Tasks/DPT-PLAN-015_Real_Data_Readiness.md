---
id: DPT-PLAN-015
project: DoomParfum By TK
type: task
status: planning-merged-follow-up-merged
owner: human-owner
updated: 2026-12-25
tags: [doomparfum, planning, real-data]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-015: real-data readiness planning

## Current Task

- **State:** plan revision 2 MERGED with PR #49 on 2026-12-22 (`de3e190`). **S4 to S34 MERGED with PR #50 on 2026-12-25** (`a2487cd`). **U02-NB accepted** by the Owner and in force on `main`. A1 is not accepted. Current overview: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]].
- Type: PLANNING, documentation only. Agent: Claude Code.
- ID check: no `DPT-PLAN-015` branch, commit, note or PR existed.
- Branch `plan/dpt-plan-015-real-data-readiness`, own worktree, starting SHA `fd8404e2e1c38b92c8013e8c48b204d62c1d9ee1`. S1 published as Draft #49 (`04195db`); S2 and S3 are LOCAL_ONLY.
- Production mutation allowed: NO.

## Goal / Why

Show the Owner exactly what separates the mock catalogue from the first real record, and prepare the three open decisions.

## In Scope

A reconciled unit map, a register for the five existing candidates, a decision brief, PR states a transition roadmap, and an outline for the field review.

## Out of Scope / Do-not-touch

Data acquisition, database access, acceptance of claims or rights, answers to decision rows, U01 and U03 records, the frozen packets, `web/`, `service/`, `database/`, existing receipts, open PRs.

## Dependencies

PR #47 merged. DPT-GATE-012 (U01) and IMP-APP-01 (U03) are read, not changed.

## Acceptance Criteria + Evidence Needed

P15-1 to P15-5 in [[DPT-PLAN-015_Real_Data_Readiness_Plan]] §6. Author check repeated in S3, all met; Owner review pending.

## Task Map

C1 unit map · C2 register · C3 brief · D1 PR states · D2 roadmap · E1 field-review outline. All written.

## Session Register

| Session | Purpose | State | Result | Checkpoint SHA | Evidence |
|---|---|---|---|---|---|
| S1 | Write the package | CLOSED | Ready for Owner review | the commit that contains this note | [[2026-12-22_DPT-PLAN-015_S1_Report]] |
| S2 | Publish S1 as Draft #49 | CLOSED | Published | `42a176e` (local record) | Publication event below |
| S3 | Planning closeout | CLOSED | Plan revision 2, outline, Owner directions | `c6c12eb24983c65bb48598703e8621297ae7ab8d` | [[2026-12-22_DPT-PLAN-015_S3_Report]] |
| S4 | Record the merge; prepare the live catalogue | CLOSED | Ready for Owner review; LOCAL_ONLY | `c5e12c10a0b08f2b832ba7c9f3893fda2f2b162a`; records on top | [[2026-12-22_DPT-PLAN-015_S4_Report]] |
| S5 | Publication; evidence recovery; review readiness; live matrix | CLOSED | Ready for Owner decisions; LOCAL_ONLY | `ba032e0cee4bb46225694fcfe41820889f8a0961`; records on top | [[2026-12-22_DPT-PLAN-015_S5_Report]] |
| S6 | Publication event; retrieval R1; review packages; unit proposals | CLOSED | Ready for Owner decisions; LOCAL_ONLY | `1e0879ad0c5b0315f0e91ae82d80d7290b676a9a`; records on top | [[2026-12-22_DPT-PLAN-015_S6_Report]] |
| S7 | Publication event; `perfumes.csv`; first-record review; U01 handoff; live texts | CLOSED | Ready for Owner decisions; LOCAL_ONLY | `9ff5812f13eccc6d4c1c10cf3dbebd115f48d25c`; records on top | [[2026-12-22_DPT-PLAN-015_S7_Report]] |
| S8 | Publication event; Owner directions; merge queue | CLOSED | Records only; LOCAL_ONLY | the commit that contains this row | Session S8 below |
| S9 | I1: manufacturer reference for the first record | CLOSED | Evidence recorded, one look by a person open; LOCAL_ONLY | the commit that contains this row | [[DPT-PLAN-015_I1_Manufacturer_Reference_Result]] |
| S10 | #46 merge reconciliation; `main` integrated; U02 policy r2 | CLOSED | U02 ready for planning review; LOCAL_ONLY | the commit that contains this row | [[DPT-PLAN-015_U02_Task_Proposal]] and session S10 below |

## Reports

| File | Session | SHA-256 | Class |
|---|---|---|---|
| [[2026-12-22_DPT-PLAN-015_S1_Report]] | S1 | `4d0cdc4ec8e59b2b7bead5099bee12ab4915a2b2a95ace885dcdf5140d930bfb` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S1_Summary]] | S1 | `d869a4ef98fde25240a4deef52328610cc9bb112ad3adae8d809d50561ee62f7` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S3_Report]] | S3 | `2f930535224f2faaea7d8291819305aa6caaa83fca1e2825560da3ec30a4f6bd` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S3_Summary]] | S3 | `23716be620b5a98c393364ccbcf32ac00accb73c09fb2e9753fab6c4652969d4` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S4_Report]] | S4 | `e609a9139cef63b47729b09277bee37cf7dbe04a5cde2e9cdb9a3d7387202848` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S4_Next_Session_Handoff]] | S4 | `6d62c312ca1a03adffa084a4d891144295957c032bdb311135e63c0e29fa20dc` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S4_Summary]] | S4 | `5ac7d2827b0fc1b2154b3a135b08a1492119a3130ccf4aead48869c342dc19c2` | PUBLIC_SAFE |
| [[2026-12-22_Consolidated_Publication_Authorization_Packet]] | S4 | `851f35599937ac1bced61eb81d730e70d13c57a19b334c2de73ce946c3caf951` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S5_Report]] | S5 | `ffda6d200819dd467b65669def87a132f08b74d8e7670b1d8e729992c1eed314` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S5_Next_Session_Handoff]] | S5 | `4aa40032a26267e543b3d37100a34d667b5ed9067dbbaddad21751c60131fa74` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S5_Summary]] | S5 | `56476f0639f8b891126d86586665d72f64cfeef2967031e0f8e46d7966afe9fe` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S6_Report]] | S6 | `881dc979677f31b4c9688bd1a79c12007bdb1813b073eeac578897a3754ba031` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S6_Next_Session_Handoff]] | S6 | `925f5d02f1018b033a0c9679f125ac65f5612d96e663b332653362356c83ed5a` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S6_Summary]] | S6 | `636dea899e966bcb4178ffdece42a9d82c35ac5d65352db4a16e1bf9cd520234` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S7_Report]] | S7 | `a437c53ef79f03983a228cb18bd25a870448aaf937d3a21cce7e00f8c7bcbf15` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S7_Next_Session_Handoff]] | S7 | `a52a98cbd4ddffd01b9247ab90811655ca96878fefc6cb8a45c388ac59880464` | PUBLIC_SAFE |
| [[2026-12-22_DPT-PLAN-015_S7_Summary]] | S7 | `c1c975d62fa533504916e5eb56d695d14a8e96c2e95b16dff42b63e51134ef10` | PUBLIC_SAFE |
| [[DPT-PLAN-015_U02_Task_Proposal]] r2 | S10 | `f1546c5ed0b1778462d1dfe0dafe60a354ee56d3c8fb6f92c32abc37bd3f9011` | PUBLIC_SAFE |
| [[DPT-PLAN-015_U02_A1_Combined_Review_Package]] | S16 | `cea69101da4da6fc30463a2f0c6f38352eff33f499d454b5539d14da24c2b948` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S16_Report]] | S16 | `0138a6f94da58f18675576f1b4dc33766c3dd2ad27efaec029e87733ef00b06c` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S16_Summary]] | S16 | `d30c08a9bff9587cde111ee08a2a861839553f4ebd92ee057e4f82ec1cb0540e` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S17_Report]] | S17 | `458e8d5002127e0ac47edf7cfc49fdea34440e708575a138c5bf0815a0df7f39` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S17_Summary]] | S17 | `fffb3c4e6f71045a77cc9f8d2ffa131c1d56f34828dc62cce34d5a60516bca50` | PUBLIC_SAFE |
| [[DPT-PLAN-015_U02_A1_Reviewer_Instruction]] | S18 | `14fa9676cf7c24d6662501a592eed49da2eefb676160a4902aa0b6363b6a4f9d` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S18_Report]] | S18 | `7482ab580da62dd1ad25997eb3a6094e32b0f64445fa41bb646c6d89eab7c55f` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S18_Summary]] | S18 | `04879d32461dcaf5806ef365822d9b78291de2c62e624ef97d072783f91d5ee3` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S19_Report]] | S19 | `cf49155cd007df7100f14359db43a4ea9bfb4b053e12640677b703f499a958f5` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S19_Summary]] | S19 | `95594fed8f1330fbaf18ce0ea7fcd27e9ae1fbe4c9a38950453b0b96dca1a5ad` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S20_Report]] | S20 | `b35a9c3e4877df9e2d4b5015eb601e79a14e77930dbff045624b1ca833d09cab` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S20_Summary]] | S20 | `4a7c163d5cfa6dad7546e1b25d4837b12ebc651f5955604d289c2434855e2aae` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S21_Report]] | S21 | `1ce9da409159cebee908a5f399504b594486e7902fb49b4af1266d6b083867f2` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S21_Summary]] | S21 | `20135c62dc4db94b096e5d0c7e0bd299318a83eb25eb3b2e14bdde924d27180c` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S22_Report]] | S22 | `e0be3a3e783ca680c7d197254e675194a193d77f695f5ae87c6d71b78f7eb23f` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S22_Summary]] | S22 | `03a88b746fb91fa2a4230bb4990f9bc005b313b36cb60f2e20832ea820a98a0e` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S23_Report]] | S23 | `3b4ef422ae069bce45c5a4b92b08f54461930879198039a31dfc57c7a442bdeb` | PUBLIC_SAFE |
| [[2026-12-23_DPT-PLAN-015_S23_Summary]] | S23 | `589d1fa77e96da5b5ce1ff17a404fb964e72d78d378c76ff98d19961e0500ea2` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S24_Report]] | S24 | `93987644562723272f452216816f6471787f85c43c6f0aebd9c1fff32c1949c4` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S24_Summary]] | S24 | `65b9307e011601bb90a49b910bb78f3f9fa354a2f5b105297831b5ded023bfb7` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S25_Report]], shared with DPT-PLAN-017 | S25 | `aa8e1b2bf4948cf00291ea8a14603958d68a81e7cd173644c19b33cba9e18e0a` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S25_Summary]], shared with DPT-PLAN-017 | S25 | `a12caef9805b1842d8ba9d53ae6d4d12e9958366cd4613ad231296742df0ae8c` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S27_Report]] | S27 | `a0045b5f062956e5ca56db85f0504353f46f071e16a1a915ab9c7d6bad59668e` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S27_Summary]] | S27 | `bb494f0ce17eacdd5323d098edead02a4552178bc944e10a4030fdb1d068792b` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S29_Report]] | S29 | `0849979a87fe51a0f452507040b8eeee7022c3b8de05032396e4d3ee0b0ef916` | PUBLIC_SAFE |
| [[2026-12-24_DPT-PLAN-015_S29_Summary]] | S29 | `79985f16c3b930cbad0505c511a002ecb574f5dfbc5cccbbf8fcda365b24aa8b` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S31_Report]], shared with IMP-APP-01 and DPT-PLAN-011 (W-R7) | S31 | `9695390e625c6b0185a79b7f61600e43a2c24581e3c0cad61ea26510aeea54b7` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S31_Summary]], shared with the same | S31 | `97af9bfdf4b4c7cea17634fc68995385857eefb071c71798e4b4a11c6087294c` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S32_Report]], shared with DPT-PLAN-011, IMP-APP-01 and DPT-PLAN-018 | S32, row added in S33 | `8964380f7eaa7ab97ef2c7fd09c0aeab812156db689173a05d0f7dde5d9815c8` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S32_Summary]], shared with the same | S32, row added in S33 | `1461cf69f42c87e72c0e2151c4aaa7450acf7bb6cbba508faba309c072250036` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S33_Report]], shared with DPT-PLAN-011 (two steps) and DPT-PLAN-018 | S33 | `960519fc3c2a2b65cd5a882ddc951979e9c5574d05063377af8394a5affa71e6` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S33_Summary]], shared with the same | S33 | `0a02034f2241994790b476e3a0494388a7b27574d23f910cc379c5b798608fd3` | PUBLIC_SAFE |
| `2026-12-25_Consolidated_Planning_Review_Original.txt`, with the record [[2026-12-25_Consolidated_Planning_Review]] | S33, review text | `e2d6b559d3c8a67274cc360a5f2bc06dc42db5639a150a6ee3bf193c2368032f` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S34_Report]] | S34 | `7fbe1cd806e840dd0a926c84adb7d20de6a47ffd0d82acb466ef67f2beb92598` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S34_Summary]] | S34 | `9a9bd0549bec35aa8dc5d68394d3df2d704bc05a10e7a41deb92ea05ee7f9a1d` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S35_Report]] | S35 | `394d16bf3c014321ed03d567daf66de0a5ace8e26e95d03387ef8aeb94600865` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S35_Summary]] | S35 | `c70956cbfe3f10494bd789716085b00339b585c63ce587e0ecca355ff2a02655` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S36_Report]] | S36 | `1892006fedc212c4627a46a7dc84c23412d05cb5cc2f0de779830e0eadd78543` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S36_Summary]] | S36 | `cbc513bb17e9d7ffad04526cc144527ca995bf7b3907f56a5682debc0fbd10ee` | PUBLIC_SAFE |
| [[2026-12-25_U01_r14_Planning_Review]] | S36 | `b4a40df6c4de6f43c514d6c11fbe6de0ef2fe4bd68cf3d38540b3d43ddaf132e` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S37_Report]], shared with DPT-PLAN-019 | S37 | `512daf2b3aca59160054cb35f8ec2ca61792c8e001489097b123aa22362df975` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S37_Summary]], shared with DPT-PLAN-019 | S37 | `d51f1daa6c9d17cd29a37fbaff671327377fe91b6abd6906a757c964b457dc23` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S38_Report]], shared with DPT-PLAN-019 | S38 | `88c1ed386c771da0699d34d3a51d39b725872e2d1f174097de9f2780e9a88fbb` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S38_Summary]], shared with DPT-PLAN-019 | S38 | `5fc4a884e1d605b202b0a3fae6a21dfbd86dcfabc6f18a8677c5892bb6d4ffad` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S39_Report]], shared with DPT-PLAN-019 | S39 | `dec026dd2215886bc11a6c358f39b628111290a4476d53e12a70874c2098e99c` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S39_Summary]], shared with DPT-PLAN-019 | S39 | `d10bc3bece54b2184cfae48d93f27bcbf9850da05d6b39ae0074f5ab05c892c3` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S40_Report]], shared with DPT-PLAN-019 | S40 | `80f6130da9b2a713f997cec3bc55d4d49579538616eea4393bad5b0cb9952238` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S40_Summary]], shared with DPT-PLAN-019 | S40 | `dd8ec4f32152a165932f4cd2dc59b1d57232ccc52da3b90abfe56ecbd021698f` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S41_Report]], shared with DPT-PLAN-019 | S41 | `8a48009f10f8632c1466b738333fba5e7c7a076755bcc78ce9247b052c440b2f` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S41_Summary]], shared with DPT-PLAN-019 | S41 | `99b3e50ec56a1e295d2e0a59e4c63d024dd17aa665f5d99e8d0d9e8853f3f154` | PUBLIC_SAFE |
| [[2026-12-25_U01_r14_Delta_Confirmation]] | S42 | `d91f9d4034bbf8d5260734860d7df4d9c54b067de794c1d4da959bca1183b652` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S42_Report]] | S42 | `71b7df02d031f47b0f8c628fac2708a736668d68d7cbc92f26bf0905f0b5b0d3` | PUBLIC_SAFE |
| [[2026-12-25_DPT-PLAN-015_S42_Summary]] | S42 | `199f86c3a0a2846e7d4ea69ca3d37c3bba214a6dd49dfe6df183e5791102c86e` | PUBLIC_SAFE |
| [[2026-12-26_DPT-PLAN-015_S43_Report]], shared with DPT-PLAN-020 | S43 | `804712f6b7b43269c45bdc667fcb177e0826df8d3eceb3089eb1b4ac1a8ca99f` | PUBLIC_SAFE |
| [[2026-12-26_DPT-PLAN-015_S43_Summary]], shared with DPT-PLAN-020 | S43 | `e6846b3e37bb23dd8e3c81da870dc64aeef227778e5a96ce495222dc373ecb31` | PUBLIC_SAFE |
| [[2026-12-26_DPT-PLAN-015_S44_Report]], shared with DPT-PLAN-020 | S44 | `4346663c67603e29f6148917c7e2a41e33b71287ce8f04c01b6951fdf54c9565` | PUBLIC_SAFE |
| [[2026-12-26_DPT-PLAN-015_S44_Summary]], shared with DPT-PLAN-020 | S44 | `8d05d3c528cbea7ac116597ef4bee122ba6dbe161a0b0c9631f5bdfbaf879218` | PUBLIC_SAFE |

**S26 is shared with DPT-PLAN-017 and not part of this branch or PR** (§4.8). Record task DPT-PLAN-017, branch `plan/dpt-plan-017-shared-read-1-test-cases` ([#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57)), commit `6670081a7f812fc7166760d3fc0adace6ca01721`. Availability: **ON MAIN** since the merge of #57, 2026-12-24.

| Path from the repository root | Session | SHA-256 |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-017/2026-12-24_DPT-PLAN-017_S2_Report.md` | S26 | `95ca5e128d36f9556635d1e6479b283277359eb014bec4cc424d9ec256e37036` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-017/2026-12-24_DPT-PLAN-017_S2_Summary.md` | S26 | `58a2748bbace42bbad6d4e03ad9ae7c6c31e64a62bb659c33dbcbb1e9dc73b15` |

**S30 is shared with DPT-PLAN-017 and not part of this branch or PR** (§4.8). Record task DPT-PLAN-017, branch `plan/dpt-plan-017-shared-read-1-test-cases` ([#57](https://github.com/kraveerachat/DoomParfum-By-TK/pull/57)), commit `e22a90f0644f3bbd9bcf8b49c075cf4f43a759cf`. Availability: **ON MAIN** since the merge of #57, 2026-12-24.

| Path from the repository root | Session | SHA-256 |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-017/2026-12-25_DPT-PLAN-017_S3_Report.md` | S30 | `7d2be8e5f7ff2c7e208d40da338f88e6e5cce29e6908f96b8c46029c5761135e` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-017/2026-12-25_DPT-PLAN-017_S3_Summary.md` | S30 | `2d24ba3530843be60cc9fb1e71187a3acd82486dd3252f7188176fb56066bb14` |

**S28 is shared with DPT-GOV-WORKFLOW-003 and not part of this branch or PR** (§4.8). Record task DPT-GOV-WORKFLOW-003, branch `plan/dpt-gov-workflow-003-agent-roles`, no PR, commit `a34ff8db4f769e011204557d45b0c89da7a1181a`, **LOCAL_ONLY**.

| Path from the repository root | Session | SHA-256 |
|---|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-GOV-WORKFLOW-003/2026-12-24_DPT-GOV-WORKFLOW-003_S1_Report.md` | S28 | `9b3df3a450c82566573d9be719f6665caa71a312c22c5449efc312defc130e24` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-GOV-WORKFLOW-003/2026-12-24_DPT-GOV-WORKFLOW-003_S1_Summary.md` | S28 | `206a0de8703f7a76e3b4e0fe60327e0bf592287f6cac81675624a92b6f4fa163` |

## Receipt

[[2026-12-22_164417_DPT-PLAN-015_Real_Data_Readiness_Planning]], `planning_review_ready`, final review SHA `c6c12eb24983c65bb48598703e8621297ae7ab8d`. It is the only receipt of this task.

## Handoff

Next action: the Owner decides on publishing S2 and S3 to #49, then reviews the plan, register, brief and outline. Open: DATA-01, DATA-04, SEQ-01 (PENDING, inside U01 BatchA); whether the Owner counts as the independent reviewer (U01).

## Publication event (2026-12-22, S2)

Supersedes the `NOT_PUSHED` and `PR NOT CREATED` entries above for state only.

- The Owner authorized one publication of this exact checkpoint. The authorization is used and has expired.
- Published head `04195db15b215a852227a8f54bcf6d5b32d7212b`, Draft [#49](https://github.com/kraveerachat/DoomParfum-By-TK/pull/49), base `main` `fd8404e`, MERGEABLE at creation. Remote head and Draft state verified after creation.
- Preflight: scope, `git diff --check`, scan of all newly exposed commits (0 secrets, 0 private paths), 33 inherited validator diagnostics, and migrations, receipts and test evidence identical to `main`.
- This entry is LOCAL_ONLY. It is a successor of the published head and must not be pushed without a new authorization.
- Next: Owner planning review. DATA-01, DATA-04 and SEQ-01 stay pending.

## Merge event (2026-12-22)

Supersedes the state, branch and next-action statements above.

- PR [#49](https://github.com/kraveerachat/DoomParfum-By-TK/pull/49) was merged by the Human Owner on 2026-12-22T11:00:28Z: merge `de3e1906668012c405116e5b28c156cfe760b57b`, head `ecad0702f99058655655e952c81d745262f441aa`. The receipt is unchanged; there is no second one.
- Accepted as planning only. Every claim, right and decision row is unchanged.

### Session S4: live-catalogue preparation

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Branch `docs/dpt-plan-015-live-catalogue-preparation`, starting SHA `de3e1906668012c405116e5b28c156cfe760b57b`. PR NOT CREATED.

- **Plan and scope:** the Owner's consolidated instruction of 2026-12-22, parts 2 and 6 to 8. Documentation only.
- **Expected evidence:** counts and names compared with the merged register, map and migrations.
- **Work, findings, checks, tools:** [[2026-12-22_DPT-PLAN-015_S4_Report]].
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits.
- **Decisions:** none. Open ones: [[DPT-PLAN-015_Owner_Decision_Packet_S4]].
- **Security and privacy:** no source value, private location or personal data is repeated.
- **Next action:** Owner decisions A1 to A6. Continuation: [[2026-12-22_DPT-PLAN-015_S4_Next_Session_Handoff]].

### Session S5: publication and readiness

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `d3891724ac86d8d0c05b8be7cb758822d8cbc3e5`.

- **Publication event:** the Owner authorized one push. Draft [#50](https://github.com/kraveerachat/DoomParfum-By-TK/pull/50) created at `d389172`, base `main` `de3e190`, MERGEABLE / CLEAN, 14 files. The authorization is used and has ended. This supersedes "PR NOT CREATED" in S4.
- **Plan and scope:** the Owner's instruction of 2026-12-22, parts 1 to 10. Documentation on this branch; code only in IMP-WEB-04.
- **Work, findings, checks, tools:** [[2026-12-22_DPT-PLAN-015_S5_Report]].
- **Decisions:** none taken here. Open: [[DPT-PLAN-015_Owner_Decision_Packet_S5]].
- **Security and privacy:** no source value beyond record keys and house name, no private location, no personal data.
- **Next action:** Owner decisions. Continuation: [[2026-12-22_DPT-PLAN-015_S5_Next_Session_Handoff]].

### Session S6: live data foundation

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `bf6a394ce782cf0826dac2bbf073e900b79cd5c1`.

- **Publication event:** #50 moved from `d389172` to `bf6a394` and #48 from `e0e5c51` to `c68b5b9`, by one Owner authorization, now ended. Both stay Drafts. This supersedes "LOCAL_ONLY" for S5.
- **Plan and scope:** the Owner's instruction of 2026-12-22 (live data foundation and V1.2 finalization), parts 1 to 12. Documentation here; the 404 amendment and the V1.2 handoff are on their own branches.
- **Work, findings, corrections, tools:** [[2026-12-22_DPT-PLAN-015_S6_Report]].
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Decisions by the Owner:** P1 (publish #48 as it is) and R1 (one retrieval of six files). Both done. Open: [[DPT-PLAN-015_Owner_Decision_Packet_S6]].
- **Security and privacy:** the retrieved files are held privately. No source value beyond record keys and house name, no private location, no personal data.
- **Next action:** Owner decisions. Continuation: [[2026-12-22_DPT-PLAN-015_S6_Next_Session_Handoff]].

### Session S7: review readiness and the first real record

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `ca23e969a0e2c2ac22c2733865cb96b91c985276`.

- **Publication event:** #50 moved from `bf6a394` to `ca23e96`, together with #48 and the new #51, by one Owner authorization, now ended. All stay Drafts. This supersedes "LOCAL_ONLY" for S6.
- **Plan and scope:** the Owner's instruction of 2026-12-22 (review readiness and first live record), parts 1 to 5 and 9 to 11. Documentation here; parts 6 to 8 are on their own branches.
- **Work, findings, corrections, tools:** [[2026-12-22_DPT-PLAN-015_S7_Report]].
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Decisions by the Owner:** publication of three exact heads and R-CSV. Both done. Preparing draft live texts was approved; the texts themselves are not. Open: [[DPT-PLAN-015_Owner_Decision_Packet_S7]].
- **Security and privacy:** the retrieved file is held privately. No source value beyond record keys and house name, no private location, no personal data.
- **Next action:** Owner decisions. Continuation: [[2026-12-22_DPT-PLAN-015_S7_Next_Session_Handoff]].

### Session S8: publication and transition to review

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `cc529634c1fa88a75952b3578ffc4f7f09725cdb`. This entry is the full record; there is no separate report.

- **Publication event:** one Owner authorization for four exact heads, used and ended. One atomic, non-forced push. Read back from GitHub at 2026-12-22T15:40:19Z: all OPEN, Draft, no conflict with `main`, no auto-merge, not merged. This supersedes "LOCAL_ONLY" for S7.

| PR | From | To |
|---|---|---|
| #48 | `96d020003d21e3aa0db12785fe116665f2c0b180` | `2facfd24070cb8a3bc81431170f5011367e22e29`, code still `1f54af8` |
| #50 | `ca23e969a0e2c2ac22c2733865cb96b91c985276` | `cc529634c1fa88a75952b3578ffc4f7f09725cdb` |
| #51 | `3cd6881479d6d75c375966534ca759871d459fd5` | `dc5088e408429e31f4b1eaedc74f538e10e82836`, revision 2 |
| [#52](https://github.com/kraveerachat/DoomParfum-By-TK/pull/52), new | – | `ab091df20d26e3be75fea8a69b95a1194a74c37a`, DPT-OPS-005 |

- **Owner directions:** option R is the preferred planning direction for L1, subject to independent review and approval of the amendment. For I1, the Owner's own photos of box and bottle come first, otherwise an evidence request for an official product reference. Neither accepts anything.
- **Merge order, simulated:** #46 merges without conflict. After it, each of #43, #44, #48, #50, #51 and #52 needs `main` merged in, because all add lines to the same logs. The conflicts are in log and note files only.
- **Work:** the live-text batch now names the place of each text. No wording changed.
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all inherited, none new; privacy scan 0 hits. Not a clean validator result.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates and unit states of S7.
- **Next action:** Owner merges #46; reviewers for #48, #51, #52 and U01 r14.

### Session S9: manufacturer reference (I1)

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `80e5c469dc3cce7800a63b3c473036c0342658fd`. This entry and the evidence note are the full record.

- **Plan and scope:** the Owner's decision I1 of 2026-12-22.
- **Work:** official site identified and confirmed by an independent list; terms and access rules read; product pages refused our requests and were not forced; facts compared with the record; key and name collisions checked over all 1,479 perfumes.
- **Finding:** the record describes "9 AM", not the separately sold "9 AM – Pour Femme". The edition stays open.
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all inherited, none new; privacy scan 0 hits. Not a clean validator result.
- **Security and privacy:** no page or image of the maker is kept; no personal data was sent.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; all gates and unit states.
- **Next action:** one look at the product page by a person; otherwise as in S8.

### Session S10: PR #46 merged, U02 identity and edition policy

State: CLOSED. Agent: Claude Code (author). 2026-12-22. Starting SHA `dfa215bd101baaeba2e3929049ae7487f5cb23fc`. This entry is the full record; there is no separate report.

- **Merge event, read on GitHub at 2026-12-22T16:43:35Z:** PR [#46](https://github.com/kraveerachat/DoomParfum-By-TK/pull/46) MERGED by the Human Owner on 2026-12-22T15:57:11Z. Merge commit `101df04687d638f8abab24cc23f67588a4722703`, head `3d0dceec5e48720cd965759e0106b208396d25bd` as published. Four documents. The files on `main` equal those of the head.
- **Plan and scope:** the Owner's instruction of 2026-12-22 (post-PR #46 integration and product identity policy). Documentation only.
- **Integration:** `main` `101df04` merged into the four open branches. Only documents with appended entries were in conflict. A line-by-line comparison shows that no entry of either side is lost. Receipts and migrations are unchanged; the `web/` tree of V1.2 is still `2eb8ece744bb2575c8c3457dee821047e7844338`. #43 and #44 were not touched.

| PR | Published head | Merge of `main` (local) | Then |
|---|---|---|---|
| #48 | `2facfd24070cb8a3bc81431170f5011367e22e29` | `f10916f01fec86a3374e8ceb678d32fa1b5c8614` | Review handoff updated |
| #50 | `cc529634c1fa88a75952b3578ffc4f7f09725cdb` | `b905979d20441bfa628422e707e41e7058345859` | This session; S8 `80e5c46` and S9 `dfa215b` are included |
| #51 | `dc5088e408429e31f4b1eaedc74f538e10e82836` | `946aca569185775aaa6fe600b38486db8c8923c8` | Amendment r3 |
| #52 | `ab091df20d26e3be75fea8a69b95a1194a74c37a` | `cabfbfb9a7c7f61d751a7c931f9e7225c181d773` | Plan r2 |

- **Policy:** [[DPT-PLAN-015_U02_Task_Proposal]] r2 covers identity, edition, similar names, merging, conflicting notes and the way through all 1,479 records. DATA-02 is not changed; four questions for the planning reviewer are in its section 8.
- **I1, evidence against acceptance:** the house is supported by its own site and an independent list; name and concentration only by search results; the edition is not checked. **Accepted: nothing.** No further automated request was sent to the maker's site.
- **Checks on the records:** `git diff --check` clean; documentation validator 52 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Not run:** independent review, database tests. **Tools:** Git, GitHub CLI (reading), Python.
- **Security and privacy:** source values are limited to keys, names and counts needed for the rules; private files are unchanged.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; the 44 live texts; DATA-01, DATA-04 and SEQ-01 PENDING; all gates and unit states.
- **Next action:** publication decision; independent reviews of #48, #51, #52, U01 r14 and the U02 policy; one look at the product page by a person.

### Session S11: merge of PR #53 and the real catalogue foundation

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `b7456f8e25a209c12f64964e323bf0bf34d51282`. This entry is the full record; there is no separate report.

- **Publication event:** #48, #50 and #51 stand on GitHub at `b43d8bef8e765200599fa72bda2483d755f42cef`, `b7456f8e25a209c12f64964e323bf0bf34d51282` and `fe4c757e532a84f38525ad948de2bff6856ddbbf`. This supersedes "LOCAL_ONLY" for S8 to S10.
- **Merge event:** PR [#53](https://github.com/kraveerachat/DoomParfum-By-TK/pull/53) MERGED by the Human Owner on 2026-12-22T20:25:25Z as `12f829a4e07907031d65060aceaef2b9aa1fa5a4`. Details: [[IMP-OPS-01_Validator_Attachments]], S4.
- **Plan and scope:** the Owner's instruction of 2026-12-23 (post-PR53 consolidated catalogue advancement). Documentation only; no retrieval, no import, no unit started.
- **Integration:** `main` merged into the three open branches. Only logs and status notes were in conflict. A line comparison shows that no entry of either side is lost. Receipts, migrations and evidence are unchanged. #8, #43 and #44 were not touched.

| PR | Published head | Merge of `main` (local) | After it (local) |
|---|---|---|---|
| #48 | `b43d8bef8e765200599fa72bda2483d755f42cef` | `9293215d686b6a7e103a3bf69677ef6a0c6899b3` | `1a33491974f0821e9656aa677b57fcd287aeaa59`: review package |
| #50 | `b7456f8e25a209c12f64964e323bf0bf34d51282` | `9723b8c952f2170004d15101b08ed2391df84bd7` | This session |
| #51 | `fe4c757e532a84f38525ad948de2bff6856ddbbf` | `937c87aa883c7a4888719e5535020fc3207a0d84` | `f6ca6455481c4bcf6dbe4a70ebcf82825333c66a`: review handoff, r3 unchanged |

- **New documents:** [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]] (state, all units, blockers, shortest way), [[DPT-PLAN-015_Catalogue_Expansion_Plan]] (order for 1,479 perfumes), [[DPT-PLAN-015_Live_Text_Owner_Table]] (44 texts on one page, wording unchanged) and [[DPT-PLAN-015_U02_Planning_Review_Handoff]].
- **Findings from the retained files:** the source's house labels mix origin and market position and are not our classification; it has no label for "counter"; no house has the country Thailand or Indonesia, so Thai brands need other sources. The three sorting groups of the policy were counted again: 812, 472 and 195.
- **Checks on the records:** documentation validator 52 diagnostics (`IMP-P1-01`) and 51 (`IMP-P1-02`): the same numbers as after the merge, none new; 0 secret candidates; `git diff --check` clean; privacy scan of the added lines 0 hits. Not a clean validator result.
- **Not run:** independent reviews, database tests, unit and browser tests (no code changed). **Tools:** Git, GitHub CLI (reading), Python.
- **Security and privacy:** only totals and a few house names from the private files are named; the list by house stays private.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; 0 of 44 texts approved; DATA-01, DATA-04 and SEQ-01 PENDING; U02 policy r2 as published; all gates and unit states.
- **Next action:** publication decision for three exact heads; reviewers for #48, #51, the U02 policy and U01 r14; the texts; one look at the maker's page by a person.

### Session S12: publication, D-LIVE-1 and LT-13

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `36d4a83d99e80bb3605d1baf9b702d500299be94`. This entry is the full record.

- **Publication event:** one Owner authorization for three exact heads, used and ended. One atomic, non-forced push. Read back from GitHub at 2026-12-22T20:44:13Z: all OPEN, Draft, no conflict with `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4`, no auto-merge, not merged. Descriptions equal the prepared texts. This supersedes "LOCAL_ONLY" for S11, for S10 of IMP-WEB-03 and for S4 of LR-08.

| PR | From | To |
|---|---|---|
| #48 | `b43d8bef8e765200599fa72bda2483d755f42cef` | `1a33491974f0821e9656aa677b57fcd287aeaa59`, code still `1f54af8` |
| #50 | `b7456f8e25a209c12f64964e323bf0bf34d51282` | `36d4a83d99e80bb3605d1baf9b702d500299be94` |
| #51 | `fe4c757e532a84f38525ad948de2bff6856ddbbf` | `f6ca6455481c4bcf6dbe4a70ebcf82825333c66a`, r3 unchanged |

- **Owner directions:** D-LIVE-1 approved in principle; wording for LT-13. Recorded in [[Decision_Log]] and [[DPT-PLAN-015_Live_Text_Owner_Table]]. Neither approves the other texts or starts a unit.
- **LT-13, checked against the English text, LT-05 to LT-14 and the domain notes:** the phrase fits the approved terms. Only its place in the sentence changed, to avoid "โน้ตคือโน้ตกลิ่น". Draft wording only.
- **Checks on the records:** documentation validator 52 and 51 diagnostics, none new; `git diff --check` clean; privacy scan 0 hits. Not a clean validator result.
- **Unchanged:** #8, #43, #44; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; all gates and unit states. This session is LOCAL_ONLY.
- **Next action:** independent reviews of #48, #51 and the U02 policy; the Owner's reading of the texts.

### Session S13: external review answered, U02 policy r3, one text decision

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `09b771abe87d0411fca96f2d5ede273c15270cfb`. This entry is the full record.

- **Plan and scope:** the Owner's instruction of 2026-12-23 (consolidated review remediation and acceptance closeout). Documentation only. The review is stored unchanged with its limits: [[2026-12-23_PR48_PR50_PR51_Bounded_External_Review]].

| Finding | Disposition by the author | Where |
|---|---|---|
| U02-01, blocks | **Accepted.** `NOT STATED` is OPEN under DATA-02. Three Owner options (ED1); none is assumed | Policy r3, sections 3 and 8 |
| U02-02, blocks a record | **Accepted.** Claims, proof and second person named exactly; four decisions kept apart | Policy r3, sections 1, 2 and 7 |
| U02-03, should change | **Accepted.** One batch, one house; bundles only plan time; one order in both documents | Policy r3, section 6; expansion plan, section 3 |
| U02-04, should change | **Accepted.** Neighbour search, history and limits defined; word list and 50 % number never decide | Policy r3, sections 3 to 6 |
| U01 r14, no input | Private folder prepared for the Owner's hand-over; nothing published | [[DPT-PLAN-015_U01_Planning_Review_Handoff]] |
| Live texts | One decision, TXT-1, with every recommendation | [[DPT-PLAN-015_Live_Text_Owner_Table]] |

- **Policy r3** stands at local commit `6543af45a37f6fa6c6dc7e26bc2b6dddc065717c`. No finding is closed until a reviewer or the Owner says so.
- **Author's own corrections:** an identity needs **seven** accepted claims for the first record, not six, because the concentration is compared; and the pilot is two perfumes, not all 53 of `afnan`.
- **The other branches, local:** #48 `a5a950f5f5af704d8dff345e27c5436b0609142b` (S11: decisions ACC48 and WEB-01; website files unchanged) and #51 `2e169cfb53c06735375e856c99e614d17a115564` (S5: amendment r4 at `071e1cb4d8e8de7d09f3e19a65e57d8fe1dc97c2`).
- **LT-13:** the instruction asks to record option (a) if the Owner confirmed it there. It holds no such choice, so (a) stays a recommendation.
- **U01 r14:** both hashes computed again, equal to the record. No private file or path is in the repository.
- **Checks on the records:** documentation validator 52 (`IMP-P1-01`) and 51 (`IMP-P1-02`), none new; 0 secret candidates; privacy scan 0 hits. `git diff --check` reports one line, a trailing space inside the unchanged original report. Not a clean validator result.
- **Not run:** any independent check of r3, database, unit or browser tests (no code changed). **Tools:** Git, GitHub CLI (reading), Python.
- **Unchanged:** DATA-02; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; 0 of 44 texts approved; V1.2 texts; DATA-01, DATA-04 and SEQ-01 PENDING; all gates and unit states; #8, #43, #44. LOCAL_ONLY.
- **Next action:** the Owner's answers in [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 8.

### Session S14: publication, Owner decisions, amendment A1 to DATA-02

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `8d42f307c2494be27559f5c48e88625d91b0dd3f`. This entry is the full record.

- **Publication event:** one Owner authorization for three exact heads, used and ended. One atomic, non-forced push. Read back from GitHub at 2026-12-23T06:56:08Z: all OPEN, Draft, no conflict with `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4`, no auto-merge, not merged. Descriptions equal the prepared texts; 32 of 32 links open. This supersedes "LOCAL_ONLY" for S12 and S13, for S11 of IMP-WEB-03 and for S5 of LR-08.

| PR | From | To |
|---|---|---|
| #48 | `1a33491974f0821e9656aa677b57fcd287aeaa59` | `a5a950f5f5af704d8dff345e27c5436b0609142b`, code still `1f54af8` |
| #50 | `36d4a83d99e80bb3605d1baf9b702d500299be94` | `8d42f307c2494be27559f5c48e88625d91b0dd3f` |
| #51 | `f6ca6455481c4bcf6dbe4a70ebcf82825333c66a` | `2e169cfb53c06735375e856c99e614d17a115564`, amendment r4 |

- **The published descriptions were prepared before the Owner's answers.** They still call ACC48, WEB-01, ED1 and TXT-1 open. This note and [[Decision_Log]] are newer.
- **External report:** byte-identical on all three published heads, SHA-256 `7beaeb35e4c9b1b475d91e419b1a5625e11b8f66e9a09155869d5e2bba7bdc0f`. `git diff --check` reports its line 77, a trailing space of the original. It stays.
- **Owner decisions:** ACC48 B; WEB-01 to U07; L1 review commissioned; ED1 B; U02-R fresh non-author; P2 pending; TXT-1 approved; U2 prepared without hand-over. Effects and limits: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 8.
- **Amendment A1 to DATA-02:** PROPOSED at `3fbc530dfdfc956d50a5442278798d1c3a36053b`, SHA-256 `871f8f4af677dd222f056b6d2c16b72e50cba1344f6442eac38f5f37f553da1e`. DATA-02 is not edited and stays in force.
- **Texts:** all 44 rows carry the approved wording; English and Thai were read side by side again. In [[DPT-PLAN-015_Live_Text_Review_Batch]] five rows follow. `web/` is unchanged.
- **WEB-01:** taken over as U07-6 with five conditions, in [[DPT-PLAN-015_U04_U07_Task_Proposals]].
- **Reviews:** one page for all five, with links, versions and messages: [[DPT-PLAN-015_Review_Handoff_Set]]. No reviewer was contacted and no private file was sent.
- **Policy r3** is not edited, because it is under review. Its section 8 shows the state before the Owner's choice.
- **Checks on the records:** documentation validator 52 (`IMP-P1-01`) and 51 (`IMP-P1-02`), none new; 0 secret candidates; `git diff --check` clean; privacy scan 0 hits. Not a clean validator result.
- **Not run:** any independent review; unit, browser and database tests (no code changed). **Tools:** Git, GitHub CLI, curl, Python.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; no identity accepted; DATA-01, DATA-04 and SEQ-01 PENDING; deferred security reviews; all gates and unit states; #8, #43, #44. S14 is LOCAL_ONLY.
- **Next action:** the Owner sends reviews 1 and 2, names a fresh reviewer for 3 and 4, and decides about publishing S14.

### Session S15: publication 2, review requests for U02 and A1, evidence and next proposals

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Starting SHA `b5dc206527fe46502e0586083a1a3f1d584b927c`. This entry is the full record.

- **Publication event:** one Owner authorization for three exact heads, used and ended. One atomic, non-forced push. Read back from GitHub at 2026-12-23T07:22:16Z: all OPEN, Draft, no conflict with `main` `12f829a4e07907031d65060aceaef2b9aa1fa5a4`, no auto-merge, not merged. Descriptions equal the prepared texts; 61 of 61 links open. This supersedes "LOCAL_ONLY" for S14, for S12 of IMP-WEB-03 and for S6 of LR-08.

| PR | From | To |
|---|---|---|
| #48 | `a5a950f5f5af704d8dff345e27c5436b0609142b` | `3f1c704ed179a6ad5ecb385d618cf8afdd6991da`, code still `1f54af8` |
| #50 | `8d42f307c2494be27559f5c48e88625d91b0dd3f` | `b5dc206527fe46502e0586083a1a3f1d584b927c` |
| #51 | `2e169cfb53c06735375e856c99e614d17a115564` | `b72c2d03ba66088ec73710ee67d8c4b95c58223b` |

- **Plan and scope:** the Owner's instruction of 2026-12-23 (multi-workstream continuation), workstreams C, D and E. Documents only.
- **U02 (C):** [[DPT-PLAN-015_U02_Planning_Review_Handoff]] is now enough together with policy r3. Pilot, claims, sorting groups and the whole catalogue are compared in one table and agree. **Two points found by the author:** the policy has no rule for the two materials of the pilot, and an old product can keep a similar one OPEN for ever. Policy r3 is not edited, because it is under review; both are put to the reviewer as question R7.
- **A1 (D):** new review request [[DPT-PLAN-015_DATA-02_A1_Review_Handoff]]. Checked: a merge of #50 alone does not activate A1, because #50 does not change the decision register, the register has no entry for A1, and A1 asks for three steps that have not happened. A1 is not edited.
- **U01 (E):** contract r14 and Gate Package r14 have the recorded hashes, in the review folder and in the frozen original; all other files of the folder match their list. Entry point: the start page in the private folder. Afterwards the copies of the public notes in it were renewed. Nothing was sent.
- **First perfume (E):** [[DPT-PLAN-015_First_Record_Owner_Review]], section 2, keeps retrieval, facts, identity and rights apart. Corrected: "CSV open" in two documents, and "six claims", which is seven.
- **U04 to U07 (E):** [[DPT-PLAN-015_U04_U07_Task_Proposals]] names for each unit when code may start and what the next step is. U04-1 has six questions with proposals. U07-7 takes over two missing tests of V1.2. Nothing was implemented.
- **The other branches, local:** #48 `8b001e6a82c605bc3b3ea055330c6469482bb099` (S13: second reading, focused check, receipt) and #51 `f5d89665c6303a120d55c37d219eecd30cb947d4` (S7: amendment r5 at `3c0a796ad1f1ed576292908c6ba6f5bdfb0600eb`).
- **Checks:** 1,479 / 160, 812 / 472 / 195, 176 batches, 6,236 / 7,464 / 20,187 and the wave table counted again from the two retained files, whose hashes equal the packet: all equal. Validator 52 (`IMP-P1-01`) and 51 (`IMP-P1-02`) messages, none new, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** any independent review; database, unit and browser tests on this branch (no code changed). No request to the maker's site. **Tools:** Git, GitHub CLI, Python.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; no identity accepted; DATA-02 in force; DATA-01, DATA-04 and SEQ-01 PENDING; U03, W-R7, H-1, H-2, UP-G1 and all specialized reviews; #8, #43, #44. S15 is LOCAL_ONLY.
- **Next action:** publication; then the Owner merges #48, sends reviews 2 to 4 and decides about the private files for review 5.

### Session S16: publication 3, V1.2 ready to merge, combined package for U02 and A1

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `d0012e2abd3577015d04f94af246832edff96f17`. Full record: [[2026-12-23_DPT-PLAN-015_S16_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S16_Summary]].

- **Publication event:** #48 `8b001e6` (Ready for Review), #50 `d0012e2` and #51 `f5d8966` (Drafts), read back at 2026-12-23T07:45:35Z. The authorization has ended. This supersedes "LOCAL_ONLY" for S15.
- **Work:** combined review package at `fae599cf4e6ae18694f823d63554934722d1ecd5`; U01 manifest; U04 to U07, sections 8 to 11; U13; status page. Policy r3 and A1 are not edited.
- **Decisions:** none by the agent beyond routine wording. Policy r3 and A1 stay PENDING without a reviewer.
- **Checks on the records:** documentation validator 52 (`IMP-P1-01`) and 51 (`IMP-P1-02`) messages, none new, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S16 is LOCAL_ONLY.
- **Next action:** the Owner merges #48; the 404 check; a fresh reviewer for the package.

### Session S17: V1.2 merged, plan for the live catalogue

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `892374fa0a2743c9edac03ffb7a5d53bb699e2d9`. Full record: [[2026-12-23_DPT-PLAN-015_S17_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S17_Summary]].

- **Merge event:** #48 by the Human Owner at `540d0499e17b41a450bb8adbd681530f603c2f3a`, 2026-12-23T08:07:05Z. `main` taken into this branch at `d75d0e89c725fa2a04ed44e6a3f902d265f00791`.
- **Work:** `ef3b133028abcbc59ba42a58fb3b3ec83df29796`: plan for U04 to U07, sections 11 to 14; status page; handoff set; merge record of IMP-WEB-03. The combined package, policy r3 and A1 are not edited.
- **Owner decision recorded:** L1 = R, planning only; closeout on #51.
- **Checks:** documentation validator 52/51 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S17 is LOCAL_ONLY.
- **Next action:** publication, merge of #51, then the planning PR for U07-A; a fresh reviewer for the package.

### Session S18: publication 4, checklist for #51, reviewer message

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `cd1492c0dd7fbc30637f4acbc836e76d0190c30a`. Full record: [[2026-12-23_DPT-PLAN-015_S18_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S18_Summary]].

- **Publication event:** #50 `cd1492c` (Draft), #51 `9783178` (Ready for Review), #54 `503f0b0` (new Draft), read back at 2026-12-23T08:51:27Z. The authorization has ended. This supersedes "LOCAL_ONLY" for S16 and S17.
- **Work:** `8832a1ccb11c78dddea8ca521f9fc877f9bef05c`: reviewer message, handoff set, status page, pointer to the plan for U07-A (a task of its own, DPT-PLAN-016, local). The combined package, policy r3 and A1 are not edited.
- **Decisions:** none by the agent beyond routine wording.
- **Checks:** documentation validator 52/51 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S18 is LOCAL_ONLY.
- **Next action:** the Owner merges #51; the Owner's review of the U07-A plan; a fresh reviewer for the package.

### Session S19: merge of #51, Owner directions, state of all workstreams

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `1069f091c0c912bf6ff756a26e77da6d5fa222df`. Full record: [[2026-12-23_DPT-PLAN-015_S19_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S19_Summary]].

- **Merge event:** the Owner merged #51 at 2026-12-23T09:01:29Z, `902cf087515a456667e3bec762ba866221c581f5`. Taken in here at `86271b9435a53aa6ae1d2c2561f2cc3f1b42fd6b`, four shared logs, 0 lines lost.
- **Work:** `e7a7814a6168cada676f570cfa32be990531033f`: status page, handoff set, U04 to U07 proposals. Policy r3, A1, the review package and the reviewer message are not edited.
- **Decisions (Human Owner):** P16-1 to P16-4 for planning; W-1 to W-3 yes. Entry in [[Decision_Log]].
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S19 is LOCAL_ONLY.
- **Next action:** publication if the Owner allows it; planning reviews of DPT-PLAN-016 and #54; a fresh reviewer for policy r3 and A1.

### Session S20: publication 5, four reviews handed over

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `03ebac3b67dd2082730b1e57e26a463f0f3a3f6d`. Full record: [[2026-12-23_DPT-PLAN-015_S20_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S20_Summary]].

- **Publication event:** #50 `03ebac3`, #54 `bbf65cf`, #55 `f006af8` (new, DPT-PLAN-016), all Drafts, read back by 2026-12-23T10:24:40Z. The authorization has ended.
- **Work:** handoff set and status page. Policy r3, A1, their package and message are not edited.
- **Decisions:** none beyond the publication.
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S20 is LOCAL_ONLY.
- **Next action:** the Owner names reviewers.

### Session S21: one dependency matrix, two reviews answered

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `0b9c9f86a6ceec3ed59cd5fe4b86fc0a181a83ce`. Full record: [[2026-12-23_DPT-PLAN-015_S21_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S21_Summary]].

- **Work:** `04d6de8b6b7238eb3315c2ffc1ead6c9bf844745`: matrix for U01 to U13 in the status page; handoff set. Policy r3, A1, their package and message are not edited.
- **Decisions (Human Owner):** directions for DPT-PLAN-016 r3 and the sprint rules r5; entry in [[Decision_Log]]. None about data.
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews of policy r3, A1, U01, U03; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S21 is LOCAL_ONLY.
- **Next action:** publication if the Owner allows it; a fresh reviewer for policy r3 and A1.

### Session S22: publication 6, one message for the delta review

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `c9b8045ecf803aa018b4a6f03c26bb9604d88167`. Full record: [[2026-12-23_DPT-PLAN-015_S22_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S22_Summary]].

- **Publication event:** #50 `c9b8045`, #54 `454264b`, #55 `e52eb53`, all Drafts, read back at 2026-12-23T13:00:15Z. The authorization has ended.
- **Work:** handoff set and status page. Policy r3, A1, their package and message are not edited.
- **Decisions:** none beyond the publication.
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; unit, browser and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S22 is LOCAL_ONLY.
- **Next action:** the Owner sends the message for the delta review.

### Session S23: #55 and #54 ready for the Owner's merge

State: CLOSED. Agent: Claude Code (author). 2026-12-23. Class A. Starting SHA `3b0b2943fcdbc8df2ee796a04b888b7979795427`. Full record: [[2026-12-23_DPT-PLAN-015_S23_Report]]; summary: [[2026-12-23_DPT-PLAN-015_S23_Summary]].

- **Work:** answers of the second review, handoff set and status page. Policy r3, A1, their package and message are not edited.
- **Decisions (Human Owner):** the exact text of the sprint rules r5 may be applied locally (done on #54).
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews of this branch; database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; #8, #43, #44. S23 is LOCAL_ONLY.
- **Next action:** the Owner publishes and merges #55, then #54.

### Session S24: closeouts of #55 and #54 published

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `978e1bac0d0612976309d570ad8913742238562f`. Full record: [[2026-12-24_DPT-PLAN-015_S24_Report]]; summary: [[2026-12-24_DPT-PLAN-015_S24_Summary]].

- **Publication event:** #55 `d1b4c15`, #54 `5d7fd52`, both Ready for Review, read back at 2026-12-24T12:50:14Z. The authorization has ended.
- **Decisions:** none beyond the publication.
- **Checks:** preflight and read-back passed; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** website and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; all gates. S24 is LOCAL_ONLY.
- **Next action:** the Owner merges #55, then #54.

### Session S25: sprint; #50 with the newest `main`, plan DPT-PLAN-017

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `71e6095f6b1fe93cdb529d914ff86330163c2f50`. This is the record task of the sprint (§4.8). Full record: [[2026-12-24_DPT-PLAN-015_S25_Report]]; summary: [[2026-12-24_DPT-PLAN-015_S25_Summary]].

- **Events:** #54 published at `396be7b`, authorization ended; the Owner merged #55 (`c90600f`) and #54 (`b424475`).
- **Work:** `main` `b4244759a119996c317bcbb5122ff4a6118e6ff4` taken in at `68946e15646dccacf7d7271583f55493affdefb3`; overview pages at `0ced4e3c105c5ff726753d97a94b6bea9ffff921`. Policy r3, A1, their package and message are not edited.
- **Decisions:** the two merges (Human Owner). None by a reviewer.
- **Checks:** both sides of the logs complete; hashes unchanged; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; website and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; all gates. S25 is LOCAL_ONLY.
- **Next action:** the Owner names a reviewer for policy r3 and A1.

### Session S26: publication 9

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `c3ffab4ba01a32eea6745f6032e23e4398773f1f`. Shared record: see the Reports index.

- **Publication event:** #50 `c3ffab4` and the new Draft #57 `5adddcc`, read back at 15:02:34Z. The authorization has ended.
- **Work:** status page, handoff set and overview pages. Policy r3, A1, their package and message are not edited.
- **Decisions:** the publication (Human Owner).
- **Checks:** preflight and read-back passed; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; website and database tests (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; all gates. S26 is LOCAL_ONLY.
- **Next action:** the Owner names a reviewer for policy r3 and A1.

### Session S27: U04 to U06 compared with the database

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `53b46ef909486097eaedb0dbd997334dade22483`. Full record: [[2026-12-24_DPT-PLAN-015_S27_Report]]; summary: [[2026-12-24_DPT-PLAN-015_S27_Summary]].

- **Work:** ten gaps, DB-1 to DB-10, in [[DPT-PLAN-015_U04_U07_Task_Proposals]] section 15, and stale lines corrected, at `ef6c9adb97468ccf09c13d8208ff1079726942d9`. Policy r3, A1, their package and message are not edited.
- **Decisions:** routine agent decisions only. No reviewer answer was found, and the Owner made no new decision.
- **Checks:** 28 cases in a temporary database, author's check only; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; database and website test suites (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; all gates. S27 is LOCAL_ONLY.
- **Next action:** the Owner names a reviewer for policy r3 and A1.

### Session S28: who may review

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `fde9b43db29ffa5898a40d835aeae002ede17af9`. Shared record: see the Reports index.

- **Work:** three pages corrected at `fd869d3d3d9d2561fccf5556fad9877754510a97`: no other AI model is assumed as reviewer, and each open review says whether ChatGPT meets its condition. The published package, policy r3 and A1 are not edited.
- **Decisions:** the roles of the agents (Human Owner, 2026-12-24). Whether ChatGPT counts for policy r3 and A1 stays open (R-34).
- **Checks:** documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; database and website test suites (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; all gates and reviewer conditions. S28 is LOCAL_ONLY.
- **Next action:** the Owner sends the message for DPT-PLAN-017 to ChatGPT and decides R-34.

### Session S29: reviewers of policy r3 and A1

State: CLOSED. Agent: Claude Code (author). 2026-12-24. Class A. Starting SHA `2924a742dd2e084e2df0a8f41d8265c66042fefe`. Full record: [[2026-12-24_DPT-PLAN-015_S29_Report]]; summary: [[2026-12-24_DPT-PLAN-015_S29_Summary]].

- **Work:** decision recorded and the joint message split in two, at `0c63dffa8fd394e87861af60ed1a06ceb0018d45`. The package, policy r3 and A1 are not edited.
- **Decisions:** R-34 (Human Owner): a new ChatGPT chat counts for policy r3; A1 waits for a person. None by a reviewer.
- **Checks:** links and file hashes of both messages checked; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; database and website test suites (no code changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING; DATA-02 and all gates. S29 is LOCAL_ONLY.
- **Next action:** the Owner sends message 1 to ChatGPT and names a person for A1.

### Session S30: states corrected, no new reviewer answer

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Starting SHA `a510b9653c95973ced052e91770d059ba161dc2a`. Shared record: see the Reports index.

- **Work:** status page, handoff set, U04 to U07 proposals and project status corrected at `1c4bf2da450a5ac3ece4858f677188f1957257d3`: state of DPT-PLAN-017 (r1 assessed, r2 local) and of IMP-WEB-05 (built, not accepted). Policy r3 and A1 are not edited; their bytes were compared with the versions under review.
- **Decisions:** routine agent decisions only.
- **Checks:** no reviewer answer on #50, #43 or #44; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; privacy scan 0 hits.
- **Not run:** independent reviews; database and website test suites (no code changed). The schema comparison and the database trial of S27 were not repeated.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING and separate; A1 not in force; all gates. S30 is LOCAL_ONLY.
- **Next action:** the Owner sends message 1 (policy r3) to ChatGPT and names a person for A1.

### Session S31: sprint, core development recovery

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Starting SHA `37f980d4eee9727ba575d7b115b9c33fe643b869`. Record task of the sprint. Full record: [[2026-12-25_DPT-PLAN-015_S31_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S31_Summary]].

- **Work:** `main` `88576b2` taken in at `4ffb4b828bbcc3e3b5f3b82e3f2b09b2f4d90aaa`, both sides of four logs kept; #58 recorded once; status of all units, handoff set and U04 to U07 proposals corrected at `43781e3383c75179c4ef7d25450ea9040d6ace8a`. Policy r3, A1 and their messages are not edited.
- **Decisions:** the merge of #58 and the order of work (Human Owner). None by a reviewer.
- **Checks:** validator tests 27 of 27; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean for the new text; privacy scan 0 hits.
- **Not run:** independent reviews; database and website test suites (no code of this branch changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; policy r3 and A1 PENDING and separate; all gates. S31 is LOCAL_ONLY.
- **Next action:** the Owner sends message 1 (policy r3) and the U03 request.

### Session S32: sprint, core completion

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Starting SHA `38ecea41399922709c76ee9ec4c5fc40bed42529`. Record task of the sprint. Full record: [[2026-12-25_DPT-PLAN-015_S32_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S32_Summary]].

- **Publication event:** #50 moved from `37f980d` to `38ecea4` by one Owner authorization, now ended. Published 2026-12-24T19:31:53Z, read back 19:32:17Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S31.
- **Work:** policy r4 at `8550fbbd140c0b2bb69f9f476803ef1920888d64`; one review request, status page, handoff set, U04 to U07 proposals at `fd1b55c6c876a0a126ab3a600563b5fbb07aca2d`. Amendment A1 and its package are not edited; message 1 for policy r3 is history.
- **Decisions:** DIR-25 (Human Owner), [[Decision_Log]]. None by a reviewer. ChatGPT's advice on r3 came in the Owner's instruction and is recorded as advice, not as a verdict. Routine agent decisions: R-1 to R-7 of the report.
- **Checks:** validator tests 27 of 27; documentation validator 57/56 messages, none caused by the new text, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** independent reviews; database and website test suites (no code of this branch changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates. Policy r4 and A1 PENDING and separate. S32 is LOCAL_ONLY.
- **Next action:** publication, if the Owner allows it; then the Owner sends the one request to ChatGPT, and message 2 to a person for A1.

### Session S33: answers to the consolidated review

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Starting SHA `b2f3c7390e9978475c9e6e295c228204496d0da3`. Record task of the sprint. Full record: [[2026-12-25_DPT-PLAN-015_S33_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S33_Summary]].

- **Publication event:** #50 moved from `38ecea4` to `b2f3c73` by one Owner authorization, now ended. Published 2026-12-25T02:44Z, read back 02:45:44Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S32.
- **Independent reviewer decision:** ChatGPT on policy r4 (`8550fbbd140c0b2bb69f9f476803ef1920888d64`): **ACCEPT AS PLANNING, U02-NB only.** It accepts no A1, claim, identity, right, write, U02-MN or whole U02. Record: [[2026-12-25_Consolidated_Planning_Review]].
- **Human Owner decision:** none. U02-A (accept U02-NB) is open; the steps after it are prepared in section 4 of the record.
- **Work:** review record, one successor request for the corrected amendment (#59) and storage plan (#60), status page, handoff set, proposals at `22378e34ae00dd19f54c8679104e78a8177349f9`. Policy r4 and A1 are not edited.
- **Checks:** validator tests 27 of 27; documentation validator 57 messages, none caused by the new text, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** independent technical reviews; database and website test suites (no code of this branch changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; all gates; the one receipt of this task. S33 is LOCAL_ONLY.
- **Next action:** the Owner's decision U02-A; publication, if the Owner allows it; then the successor request to ChatGPT.

### Session S34: U02-NB accepted

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Starting SHA `f041be3e8b05de83b2363e3c09933b8050e6fec6`. Full record: [[2026-12-25_DPT-PLAN-015_S34_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S34_Summary]].

- **Publication event:** #50 moved from `b2f3c73` to `f041be3` by one Owner authorization, now ended. Published 2026-12-25T03:17Z, read back 03:18:16Z: Draft, not merged, no conflict. This replaces "LOCAL_ONLY" for S33.
- **Human Owner decision (U02-A):** U02-NB accepted, policy r4 at `8550fbbd140c0b2bb69f9f476803ef1920888d64`, planning only. [[Post_PR30_Owner_Decision_Register]], section 20.
- **Work:** register revision 10, policy status and note, status pages at `902f34fe3cbff6cd0d59b1dda049adc7ab0dfd49`. The rules of the policy are unchanged, compared byte for byte.
- **Checks:** validator tests 27 of 27; documentation validator 57 messages, none new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** independent technical reviews; database and website test suites (no code of this branch changed).
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-02; A1 PENDING; all gates; the one receipt of this task. S34 is LOCAL_ONLY.
- **Next action:** publication of #50 as Ready for Review, if the Owner allows it; the Owner's merge.

## Publication and merge event of #50 (2026-12-25)

Written in DPT-PLAN-011 AS-S4 on the branch of #59, because the branch of #50 is finished. Records only.

| Item | Value |
|---|---|
| Publication | "Publish PR 50" (Human Owner), ended. `f041be3` to `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5` and Ready for Review, pushed without force 2026-12-25T03:24:23Z, read back 03:24:41Z. This replaces "LOCAL_ONLY" for S34 |
| Merge | Human Owner, 2026-12-25T07:00:02Z, `a2487cdfa5bcf8cde2993ab7f32a91177e4c8c7f`; parents `88576b24f4ec5b0d827b0a86b7161b12e33d32e3` and `8fe69db0f2d82de6a658f5d85bec2cbee7e33bc5`. Read on GitHub 07:02:09Z |
| Content | The tree of the merge commit, `53f0c29a8966137995505571099e9007b0e1551e`, is the one calculated from the two parents. Nothing was added in the merge |
| Policy on `main` | [[DPT-PLAN-015_U02_Task_Proposal]] r4, blob `47cd8d4105de37428e6494c10524ae29ca0c8480`. Compared with the accepted version `8550fbbd140c0b2bb69f9f476803ef1920888d64`: only status, title and the acceptance note differ; sections 1 to 9 are the same |
| **In force** | **U02-NB:** policy r4 as the planning contract for names and brands |
| **Not in force** | A1 to DATA-02 (waits for a person); option B; U02-MN (materials and notes, no contract); U02 as a whole. DATA-02 applies word for word |
| Unchanged | 43 DEFER, 3 UNKNOWN, 0 ACCEPT; no identity, no right to store or show, no database write; all gates |
| Receipt | The one receipt of this task, [[2026-12-22_164417_DPT-PLAN-015_Real_Data_Readiness_Planning]], is unchanged. No second receipt |
| Reports | The records of S4 to S34 are ON MAIN now |

**Still open here:** A1-P, P2, U2-H, I1-P, and the missing-permission rule for stored rows. Overview: [[DPT-PLAN-015_Real_Catalogue_Foundation_Status]], section 8.

### Session S35: core sprint, continued after a cleared context

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `99fd08d2c9c29086cf57bb49d1ef7eb614e14683`. Record task of the sprint. Full record: [[2026-12-25_DPT-PLAN-015_S35_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S35_Summary]].

- **Result:** no core building task is eligible. The checkpoints of `main`, #43, #44 and #56 are as expected.
- **IMP-APP-01:** one skipped U03 test has an author's result now (passed, with a failing control). No commit on #43. E2 and E3 stay OPEN; the Owner says that the message was sent.
- **DPT-GATE-012:** the private package for the planning review of U01 r14 is complete, 10 of 10 hashes. Nothing was sent.
- **Checks:** validator tests 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** full U03 regression, T39, T46, database and website suites, any independent review.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 UNANSWERED; all gates; the one receipt of this task. S35 is LOCAL_ONLY.
- **Next action:** the Owner decides U2-H, the hand-over of the two private files of U01 r14 to the planning reviewer.

### Session S36: planning review of U01 r14

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `a97c256173ffc5e8c8c6e29793174d18bed1914a`. Full record: [[2026-12-25_DPT-PLAN-015_S36_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S36_Summary]].

- **Human Owner, U2-H:** the review folder of r14 was handed to ChatGPT, for the planning review only.
- **Review:** READY WITH FINDINGS, 3 MEDIUM, 2 LOW, [[2026-12-25_U01_r14_Planning_Review]]. It is no security review and does not satisfy G-IND.
- **Answer:** [[DPT-PLAN-015_U01_Claim_Review_Guide]], seven corrected pages and a private guide to BatchA. Contract r14 is unchanged; no r15. All five findings are ANSWERED, NOT CONFIRMED.
- **Checks:** validator tests 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits. The private guide to BatchA was compared line by line with section 14.1 of the contract, by the author.
- **Not run:** any test of U03, database and website suites, any independent review. No code changed.
- **Unchanged:** 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S36 is LOCAL_ONLY.
- **Next action:** the Owner decides who answers the claims (U3). Then the reviewer's short check, then U1.

**After S36, the same day:** the Owner decided U3, "Another person" ([[Decision_Log]]). This replaces "Next action" above: the reviewer's short check, then U1. The person is not named (U3-P). [[DPT-PLAN-015_First_Record_Owner_Review]] still shows U3 as open on purpose, because its exact text is part of the check. Documentation only; LOCAL_ONLY.

### Session S37: core catalogue foundation as one topic

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A for this task; record task of the sprint (§4.8), with DPT-PLAN-019 (class B). Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `f2456b1094ead2277386f35e46ff1dbe28eb1607`. Full record: [[2026-12-25_DPT-PLAN-015_S37_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S37_Summary]].

- **Human Owner:** one instruction for the units U01 to U07-B. It is no publication authorization and closes no gate. Earlier the same day the Owner said yes to sending the short check folder of U01 to ChatGPT; no answer is recorded yet ([[Decision_Log]]).
- **Work:** the status page shows the gap before U05 and withdraws its earlier advice against a paper for U05; the task proposals name the current state of DPT-PLAN-018; review set, backlog and project status follow. The new plan lies on its own branch: `DPT-PLAN-019_Read_Contract_Name_and_Brand.md` r2, `bed1e3d9f1858a001ac48613c78546f202de0230`, not reviewed.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** tests of U03, website suites, any independent review; no code changed. The database tests for images (`test_image_validation.py`) were started by accident with a too wide pattern; their database class stopped with an error, because the project's test database is not running. It was not started, and nothing in it was changed.
- **Unchanged:** #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S37 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication of the two branches. Then the planning review of DPT-PLAN-019, P19-1 and P19-2.

### Session S38: answers to the review of the read contract, state of #62 and U01

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A; record task of the topic (§4.8), with DPT-PLAN-019. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `a8ca040ee86ff81c1d1d29724b631a011f6b53d5`. Full record: [[2026-12-25_DPT-PLAN-015_S38_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S38_Summary]].

- **Publication (Human Owner, "Publish both"), done before this session:** this branch at `a8ca040` as Draft [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), and DPT-PLAN-019 at `19ab7e9` as Draft [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61). Read back on 2026-12-25 at 13:43 UTC. The permission has ended.
- **Independent reviewer decision:** none for this task. DPT-PLAN-019 r2: CHANGES REQUIRED, MC-2 accepted as planning (ChatGPT, planning only). The record is on the branch of #61.
- **Work:** status page, task proposals, review set, backlog, project status and three logs follow plan r3 (`d7072748a7b83f41c73df2cbc29ffb6de474e587`) and the two open PRs.
- **U01 and #62:** the five findings of the planning review are corrected by the author and **not confirmed.** No answer of the short check is recorded. The two public pages that the check refers to were not touched. #62 stays Draft until that answer is recorded.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** tests of U03, database and website suites (no code changed), any independent review.
- **Unchanged:** #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S38 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication of the new commits of #61 and #62. Then the short review of r3, and the answer of the U01 check.

### Session S39: two last points on the read contract, three Owner decisions prepared

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A; record task of the topic (§4.8), with DPT-PLAN-019. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `d08d7b230fe34be9e1f51bdd4dd860d2eb5e143a`. Full record: [[2026-12-25_DPT-PLAN-015_S39_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S39_Summary]].

- **Publication (Human Owner, "Publish both"), done before this session:** this branch at `d08d7b2` to [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), and DPT-PLAN-019 at `7afcfa0` to [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), with both descriptions. Read back on 2026-12-25 at 14:39 UTC. The permission has ended.
- **Independent reviewer decision:** none for this task. DPT-PLAN-019 r3: F19-01 to F19-04 closed, two small points left (ChatGPT, planning only). The record is on the branch of #61.
- **Work:** status page, task proposals, review set, backlog, project status and three logs follow plan r4 (`6f4b4d79955f4806dbd6b0cfdf4068481ece6d58`). One wrong statement of S38 about two letters is corrected in the new report; S38 itself is not rewritten.
- **U01 and #62:** no answer of the short check is recorded. The five findings are not confirmed, the two public pages under check were not touched, and #62 stays Draft.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** tests of U03, database and website suites (no code changed), any independent review.
- **Unchanged:** #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S39 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication of the new commits of #61 and #62. Then the confirmation of r4, P19-1 to P19-3, and the answer of the U01 check.

### Session S40: read contract accepted as planning, three Owner decisions recorded

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A; record task of the topic (§4.8), with DPT-PLAN-019. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `4ae632cd2f24122423fa11f93466fb379d5ee4fa`. Full record: [[2026-12-25_DPT-PLAN-015_S40_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S40_Summary]].

- **Publication (Human Owner, "Publish both"), done before this session:** this branch at `4ae632c` to [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62), and DPT-PLAN-019 at `794a925` to [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61), with both descriptions. Read back on 2026-12-25 at 14:59 UTC. The permission has ended.
- **Human Owner decisions:** P19-1, P19-2 (MC-2) and P19-3, all yes, with the limits in [[Post_PR30_Owner_Decision_Register]], section 23 (revision 13). MC-2 is in force when #61 and this revision are both on `main`.
- **Independent reviewer decision:** none for this task. DPT-PLAN-019 r4: ACCEPT AS PLANNING (ChatGPT, planning only). The record is on the branch of #61.
- **Work:** register, status page, task proposals, review set, backlog, project status and three logs follow the decisions.
- **U01 and #62:** no answer of the short check is recorded. The five findings are not confirmed, the two public pages under check were not touched, and #62 stays Draft.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** tests of U03, database and website suites (no code changed), any security review.
- **Unchanged:** #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S40 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication of the new commits of #61 and #62, then merges #61. The answer of the U01 check is still needed for #62.

### Session S41: read contract merged, remaining work in one list

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A; record task of the topic (§4.8), with DPT-PLAN-019. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `f0e05b82f6066460fa387c5862f8c31d9323a40d`. Full record: [[2026-12-25_DPT-PLAN-015_S41_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S41_Summary]].

- **Publication (Human Owner, "Publish both"), done before this session:** [#61](https://github.com/kraveerachat/DoomParfum-By-TK/pull/61) at `f12efe9`, Ready for Review, and [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) at the starting SHA, Draft. 2026-12-25, 15:30 UTC. The permission has ended.
- **Merge (Human Owner):** #61 on 2026-12-25 at 15:43:09 UTC, `d2adca8b2bc2944f83346797ddc75918f867ef2a`. Read from GitHub; the plan and the receipt on `main` are the reviewed bytes. P19-1 and P19-3 are in force; MC-2 needs #62 too.
- **Independent reviewer decision:** none new.
- **Work:** `main` taken in without a conflict; status page with one list of conditions and one of Owner actions; request [[2026-12-25_DPT-PLAN-019_Reading_Login_Security_Review_Request]]; task proposals, review set, backlog, project status, three logs and the note of DPT-PLAN-019 follow.
- **Finding for the security reviewer:** for an ended permission or an open conflict only the view hides the name, not the row rules (question R5-1). The accepted plan is not changed.
- **U01 and #62:** no answer of the short check is recorded. The five findings are not confirmed, the two public pages under check were not touched, and #62 stays Draft.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits.
- **Not run:** tests of U03, database and website suites (no code changed), any security review.
- **Unchanged:** #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S41 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication, and brings the answers of the U01 check and of Technical Reviewer 1.

### Session S42: the corrections for U01 r14 are confirmed

State: CLOSED. Agent: Claude Code (author). 2026-12-25. Class A. Branch `docs/dpt-plan-015-post-merge-records`, starting SHA `3b7bed6a69462379f2c54ed0eb5fc3dfa50386d2`. Full record: [[2026-12-25_DPT-PLAN-015_S42_Report]]; summary: [[2026-12-25_DPT-PLAN-015_S42_Summary]].

- **Publication (Human Owner, "Publish PR 62"), done before this session:** [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) at the starting SHA, Draft. Read back on 2026-12-25 at 15:51 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only, handed over by the Owner):** CONFIRMED, all five findings U01-PR14-01 to -05 resolved, no new finding, no r15. [[2026-12-25_U01_r14_Delta_Confirmation]]. No security review, no G-IND, no Q-F, no BatchA.
- **Work:** review record; status page, review set, backlog, project status and three logs follow. The claim guide keeps the confirmed bytes. In [[DPT-PLAN-015_First_Record_Owner_Review]] one row changed: U3 is shown as answered.
- **#62:** the condition for leaving Draft is met. Ready for Review waits for the Owner's permission to publish.
- **Checks:** tests of the documentation validator 27 of 27; documentation validator 56 messages (`--task IMP-P1-02`), 56 before, 0 new, not a clean result; `git diff --check` clean; scan for private data and secrets 0 hits; the hashes named by the reviewer are equal to the files.
- **Not run:** tests of U03, database and website suites (no code changed), any security review.
- **Unchanged:** contract r14; #43, #44, #56; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S42 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication and merges #62. Then the security review of U01 (U1), and the answer of Technical Reviewer 1.

### Session S43: MC-2 in force, core catalogue readiness, plan for U06

State: CLOSED. Agent: Claude Code (author). 2026-12-26. Class A, shared with DPT-PLAN-020 S1 (§4.8). Branch `plan/dpt-plan-020-read-service`, starting SHA `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. Full record: [[2026-12-26_DPT-PLAN-015_S43_Report]]; summary: [[2026-12-26_DPT-PLAN-015_S43_Summary]].

- **Publication (Human Owner, "Publish and set ready"), done before this session:** [#62](https://github.com/kraveerachat/DoomParfum-By-TK/pull/62) to `83d6fed3456360237a013e51b09c5a7cdcd9e983`, Ready for Review. Read back on 2026-12-25 at 16:26 UTC. The permission has ended.
- **Merge (Human Owner):** #62 on 2026-12-25 at 16:51:16 UTC, `6816fd1cb2c3bb72d82627e37aa468a6c77ec598`. Register revision 13 is on `main`. **MC-2 is in force.**
- **Independent reviewer decision:** none new. No answer to E2 or E3 was received.
- **Work:** [[2026-12-26_Core_Catalogue_Readiness_Handoff]] with the conditions and first steps of U01 to U07-B, one page for the Owner about U01, and the handoff to Workstream A; the plan DPT-PLAN-020 in its own task; status page, task proposals, review set, backlog, project status, three logs and the note of DPT-PLAN-019 follow the merge.
- **Corrected openly:** the status page advised against a plan for U06 before U05.
- **Not touched:** #43 (frozen for its reviewer), #44 (no conflict with `main`), #56 and everything of Workstream A.
- **Checks:** Tests of the documentation validator 27 of 27; documentation validator 51 messages (`--task IMP-P1-02`), not a clean result: 50 are old links that stand in `main` in the same files and are reported because these files changed, 1 is about a tool file that this branch does not change; 0 caused by this branch. `git diff --check` clean; scan for private data and secrets 0 hits; no conflict with `main`.
- **Not run:** tests of U03, database and website suites (no code changed), any review.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S43 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication, names the security reviewer for U01 (U1) and brings the answer of Technical Reviewer 1.

### Session S44: the plan for U06 after its first review

State: CLOSED. Agent: Claude Code (author). 2026-12-26. Class A, shared with DPT-PLAN-020 S2 (§4.8). Branch `plan/dpt-plan-020-read-service`, starting SHA `9137118276ff22d6493414cb8923c68104ee85d1`. Full record: [[2026-12-26_DPT-PLAN-015_S44_Report]]; summary: [[2026-12-26_DPT-PLAN-015_S44_Summary]].

- **Publication (Human Owner, "Publish draft PR"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) as Draft at the starting SHA, 2026-12-25 at 17:35 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only):** DPT-PLAN-020 r2 `CHANGES REQUIRED`, seven findings. Answered in r3, not confirmed.
- **Work:** the plan in its own task; status page, review set, readiness page, task proposals, backlog, project status and three logs follow. One new condition for U05-NB and U06-NB: the amendment for the source address in lists.
- **Corrected openly:** the task proposals said that the website's reader and adapter need no change.
- **Not touched:** #43 (frozen for its reviewer), #44, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the entry S2 of [[DPT-PLAN-020_U06_Read_Service]].
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S44 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication of the new commits of [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) and sends the request for r3. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S45: the plan for U06 after its second review, an amendment for lists

State: CLOSED. Agent: Claude Code (author). 2026-12-26. Class A; record task, shared with DPT-PLAN-020 S3 and DPT-PLAN-021 S1 (§4.8). Branch `plan/dpt-plan-020-read-service`, starting SHA `80d6540bb2fabdd77e7ac4aced97dabec1db0902`. Full record: [[2026-12-26_DPT-PLAN-015_S45_Report]]; summary: [[2026-12-26_DPT-PLAN-015_S45_Summary]].

- **Publication (Human Owner, "Publish PR 63"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at the starting SHA, still Draft, 2026-12-25 at 18:58 UTC. The permission has ended.
- **Reviewer decision (ChatGPT, planning only):** DPT-PLAN-020 r3: seven findings closed, one new, `CHANGES REQUIRED` for this point only. Answered in r4, not confirmed.
- **Work:** the plan in its own task; DPT-PLAN-021, a proposed amendment to READ-1, on its own branch; status page, review set, readiness page, task proposals, backlog, project status and three logs follow.
- **Not touched:** #43 (frozen for its reviewer), #44, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the entry S3 of [[DPT-PLAN-020_U06_Read_Service]] and in the report.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S45 is LOCAL_ONLY.
- **Next action:** the Owner decides about the publication and sends the two requests. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S46: the plan for U06 accepted, the amendment for lists corrected

State: CLOSED. Agent: Claude Code (author). 2026-12-26. Class A; record task, shared with DPT-PLAN-020 S4 and DPT-PLAN-021 S2 (§4.8). Branch `plan/dpt-plan-020-read-service`, starting SHA `08258e43cb62688c01ed8bb025a967af5555a4bc`. Full record: [[2026-12-26_DPT-PLAN-015_S46_Report]]; summary: [[2026-12-26_DPT-PLAN-015_S46_Summary]].

- **Publication (Human Owner, "Publish both"), done before this session:** [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) at the starting SHA and the new Draft [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64), 2026-12-26 at 05:38 UTC. The permission has ended.
- **Reviewer decisions (ChatGPT, planning only):** DPT-PLAN-020 r4 accepted; DPT-PLAN-021 r1 one finding, answered in r2, not confirmed. **Owner:** P20-1 yes, P20-2 yes.
- **Work:** the two plans in their own tasks; register revision 14; [[2026-12-26_1330_DPT-PLAN-015_Core_Continuity_Pack]]; status page, review set, readiness page, task proposals, backlog, project status and three logs follow.
- **Not touched:** #43 (frozen for its reviewer), #44, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the entry S4 of [[DPT-PLAN-020_U06_Read_Service]] and in the report.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S46 is LOCAL_ONLY.
- **Next action:** section M of the continuity pack. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S47: lists accepted, two new contracts, the whole programme mapped

State: CLOSED. Agent: Claude Code (author). 2027-01-01. Class A; record task, shared with DPT-PLAN-021 S3, DPT-PLAN-022 S1 and DPT-PLAN-023 S1 (§4.8). Branch `plan/dpt-plan-021-read-1-source-address`, starting SHA `65e89de36f4a46365e4e1c9da5243e602efb6efd`. Full record: [[2027-01-01_DPT-PLAN-015_S47_Report]]; summary: [[2027-01-01_DPT-PLAN-015_S47_Summary]].

- **Direction of the Owner (BIG-01):** all of U01 to U13 in scope; no gate changed. **Owner:** P21-1 yes; [#63](https://github.com/kraveerachat/DoomParfum-By-TK/pull/63) merged on 2026-12-26 (`eb792e6`).
- **Reviewer decision (ChatGPT, planning only):** DPT-PLAN-021 r2 accepted.
- **Work:** the three plans in their own tasks; [[BIG-01_Completion_Map]]; register revision 15; [[2027-01-01_2130_BIG-01_Core_Continuity_Pack]]; status page, review set, readiness page, task proposals, later units, backlog, project status and three logs follow. The entry of Workstream A for DPT-PLAN-030 was taken over.
- **Not touched:** #43 (frozen for its reviewer), #44, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the report, section 8.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S47 is LOCAL_ONLY.
- **Next action:** section M of the continuity pack. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S48: four contracts reviewed, each in revision 2

State: CLOSED. Agent: Claude Code (author). 2027-01-01, in Bangkok the night to 2027-01-02. Class A; record task, shared with S2 of DPT-PLAN-022, 023, 024 and 025 (§4.8). Branch `plan/dpt-plan-022-notes-and-materials`, starting SHA `1c86785d5ae24d05f7f0aefaa3cb3c3b5ed2153f`. Full record: [[2027-01-01_DPT-PLAN-015_S48_Report]]; summary: [[2027-01-01_DPT-PLAN-015_S48_Summary]].

- **Merge by the Human Owner:** [#64](https://github.com/kraveerachat/DoomParfum-By-TK/pull/64), 2027-01-01 15:15:19 UTC, `070e1e0`.
- **Reviewer (ChatGPT, planning only):** r1 of the four contracts `CHANGES REQUIRED`, 18 findings. All hold; answered in r2, not confirmed.
- **Work:** the four plans in their own tasks; status page, completion map, readiness page, later units, review set, backlog, project status and three logs follow. Entries that waited in the notes of DPT-PLAN-024 and 025 were taken over.
- **Not touched:** #43 (frozen for its reviewer), #44, #8, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the report, section 6.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S48 is LOCAL_ONLY.
- **Next action:** report, section 7. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S49: contract for notes accepted, three contracts corrected again

State: CLOSED. Agent: Claude Code (author). 2027-01-02. Class A; record task, shared with S4 of DPT-PLAN-022, 023, 024 and 025 (§4.8). Branch `plan/dpt-plan-022-notes-and-materials`, starting SHA `9adb3aa32d78c0c3a909164a90b09108ddeb7a4f`. Full record: [[2027-01-02_DPT-PLAN-015_S49_Report]]; summary: [[2027-01-02_DPT-PLAN-015_S49_Summary]].

- **Decisions of the Human Owner:** P22-1 to P22-3 yes; register revision 16.
- **Reviewer (ChatGPT, planning only):** DPT-PLAN-022 r2 accepted; seven points for the other three. All hold; answered, not confirmed.
- **Work:** the four plans in their own tasks; register, status page, completion map, readiness page, later units, review set, backlog, project status and three logs follow. The newest entry of Workstream A for DPT-PLAN-030 was taken over.
- **Not touched:** #43 (frozen for its reviewer), #44, #8, #56 and everything of Workstream A.
- **Checks, not run, limits:** in the report, section 6, and in the receipt of DPT-PLAN-022.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates; the one receipt of this task. S49 is LOCAL_ONLY.
- **Next action:** report, section 7. Beside it: U1, S1-R, and the answer of Technical Reviewer 1.

### Session S50: #65 merged, checker built

State: CLOSED. Agent: Claude Code (author). 2027-01-02. Class A; record task, together with IMP-VOC-01 S1. Branch `plan/dpt-plan-023-my-cart`, which carries the overview pages since the merge of #65.

- **Recorded once:** publication of four branches (09:36:33 UTC) and the Owner's merge of [#65](https://github.com/kraveerachat/DoomParfum-By-TK/pull/65) (10:07:03 UTC, `7d23b7c`). Details: [[Decision_Log]] and the task note of DPT-PLAN-022.
- **Work:** `main` taken into the branches of DPT-PLAN-023, 024 and 025, their plan texts unchanged; overview pages; the checker IMP-VOC-01 on its own branch.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates.

Report and summary are those of IMP-VOC-01 S1 (§4.8), branch `impl/imp-voc-01-vocabulary-checker`, commit `1f818c8ecd016ebb1ee6726cf2b534c8f9bb2f9e`, **LOCAL_ONLY:**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/IMP-VOC-01/2027-01-02_IMP-VOC-01_S1_Report.md` | `e36af9d11f63bb460b504ab8ea1cd9da6fea055deb34d307adcab1a6fa0b4f10` |
| `Structure DB Obsidian/08_Operations/Summaries/IMP-VOC-01/2027-01-02_IMP-VOC-01_S1_Summary.md` | `74f901a47404e3e163970112c3a06d540de8e2a61d6dc32b7c286fb262e69bd1` |

### Session S51: #70 opened, plan for storing notes

State: CLOSED. Agent: Claude Code (author). 2027-01-02. Class A; record task, together with DPT-PLAN-026 S1. Branch `plan/dpt-plan-023-my-cart`, which carries the overview pages.

- **Recorded once:** the publication of 10:24:32 UTC ([#70](https://github.com/kraveerachat/DoomParfum-By-TK/pull/70) new, [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) updated). Details: [[Decision_Log]].
- **Work:** overview pages; DPT-PLAN-026 r1 on its own branch.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates.

Report and summary are those of DPT-PLAN-026 S1 (§4.8), branch `plan/dpt-plan-026-storing-notes`, commit `0d84666a9457df9df943f52562a35b0a444e4593`, **LOCAL_ONLY:**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-026/2027-01-02_DPT-PLAN-026_S1_Report.md` | `f5d9083b45a2763598bb87c1aa00e488aa6f0eaf28efb1a7b0d57445a040dbc7` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-026/2027-01-02_DPT-PLAN-026_S1_Summary.md` | `994bf1927b4501fb85944bf6837b0f32d3d1af6b5927be2c1745030ff5c38b1d` |

### Session S52: #71 opened, plan for taking in one picture

State: CLOSED. Agent: Claude Code (author). 2027-01-02. Class A; record task, together with DPT-PLAN-027 S1. Branch `plan/dpt-plan-023-my-cart`, which carries the overview pages.

- **Recorded once:** the publication of 10:34:41 UTC ([#71](https://github.com/kraveerachat/DoomParfum-By-TK/pull/71) new, [#66](https://github.com/kraveerachat/DoomParfum-By-TK/pull/66) updated). Details: [[Decision_Log]].
- **Work:** overview pages; DPT-PLAN-027 r1 on its own branch.
- **Unchanged:** contract r14; 43 DEFER, 3 UNKNOWN, 0 ACCEPT; DATA-01, DATA-04 and SEQ-01 PENDING; all gates.

Report and summary are those of DPT-PLAN-027 S1 (§4.8), branch `plan/dpt-plan-027-picture-intake`, commit `ba18586059f2b09d4d923451123aa1ed67873144`, **LOCAL_ONLY:**

| Path from the repository root | SHA-256 |
|---|---|
| `Structure DB Obsidian/08_Operations/Reports/DPT-PLAN-027/2027-01-02_DPT-PLAN-027_S1_Report.md` | `f1ebdfe389db4ea6441154c182aecb8f92dff004e2a3dca92fd7ff28b8ba70c1` |
| `Structure DB Obsidian/08_Operations/Summaries/DPT-PLAN-027/2027-01-02_DPT-PLAN-027_S1_Summary.md` | `1600060260700686d3f90ae775aa1b802bb0a476076e57595a327be0dc1a72cf` |
