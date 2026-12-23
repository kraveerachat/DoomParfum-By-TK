---
id: DPT-PLAN-011-LR08-S2-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning-amendment, frontend, not-found]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 LR-08 S2: a 404 that works without JavaScript (PUBLIC_SAFE)

2026-12-22. Claude Code, author. Branch `plan/p30-sus1-lr08-localized-404`, start `3cd6881479d6d75c375966534ca759871d459fd5`. Documentation only. LOCAL_ONLY.

## Publication event

By one Owner authorization, now ended: branch pushed at `3cd6881479d6d75c375966534ca759871d459fd5` and Draft [#51](https://github.com/kraveerachat/DoomParfum-By-TK/pull/51) created. Read back at 2026-12-22T15:06Z: OPEN, Draft, base `main` `de3e190`, 1 commit, 8 files, no conflict, no auto-merge. No existing PR had the same purpose. The IMP-WEB-04 prototype was not published.

## Result

| Point | Finding |
|---|---|
| Question from the Owner | Is there a reliable not-found page without a client-side dependency? |
| Answer | **Yes, two.** R: redirect to one fixed address that is a complete 404. S: a custom server that replaces the empty 404 |
| Changed recommendation | r1 recommended the version that needs JavaScript. **r2 withdraws that** and recommends R; S if the record address itself must answer 404 |
| What was missed in r1 | It compared ways to repair `notFound()`, not ways to avoid it |

## Checks

- Contract r8 not edited; SHA-256 as recorded.
- Documentation validator: see the task note, session LR-08 S2.
- Published r1 stays readable at its commit; its evidence, report and summary are unchanged.

## Not done

Independent planning review; test with the real service, in our Docker image, with a slow phone, screen reader, Firefox or Safari. No implementation.

## Tools

Next.js test app and Playwright outside the repository. The four UI tools were available and not used: no visual design changed.
