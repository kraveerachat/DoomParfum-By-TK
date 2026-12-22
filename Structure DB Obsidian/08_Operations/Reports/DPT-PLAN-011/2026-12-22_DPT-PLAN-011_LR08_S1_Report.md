---
id: DPT-PLAN-011-LR08-S1-REPORT
project: DoomParfum By TK
type: session_report
status: final
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, planning-amendment, frontend, not-found]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-PLAN-011 LR-08 S1: localized 404 planning amendment (PUBLIC_SAFE)

2026-12-22. Claude Code, author. Branch `plan/p30-sus1-lr08-localized-404` from `main` `de3e1906668012c405116e5b28c156cfe760b57b`. Documentation only, class C. LOCAL_ONLY, PR NOT CREATED.

## Done

- [[Post_PR30_SUS1_Amendment_LR08_Localized_404]] r1: eight options compared, exact replacement text for the affected clauses, 12 acceptance criteria, rule for ending the exception.
- [[2026-12-22_LR08_Localized_404_Evidence]]: measurements that compare the App Router with the Pages Router. The IMP-WEB-04 spike did not have this comparison.

## Result

| Point | Finding |
|---|---|
| Recommended | Option A: a real 404; for missing records the text appears after the scripts run |
| Fallback | Option P: record page in the Pages Router. Complete without JavaScript, but two routers |
| Upgrade | Does not help today; the fault is open in Next.js |
| Excluded | Status 200, record list in the proxy, experimental function, asking the service from the proxy |

## Checks

- Accepted contract r8: not edited; SHA-256 `e6f613a14671f09796034326117e2ea9bb6f81cbd99abaff7740123a7fee8b62` rechecked.
- `validate_docs.py`: 38 diagnostics, all inherited from `main`, 0 new. **Not a clean result.**
- `git diff --check` clean. No code, database, receipt or accepted document changed.

## Not done

Independent planning review; test with the real read service; slow phone, screen reader, Firefox, Safari. No implementation. The IMP-WEB-04 prototype is not integrated.

## Decision needed

L1, by the Human Owner: accept option A (recommended), option P, or keep waiting.

## Tools

Next.js test app and Playwright outside the repository; public GitHub issues read through `gh`. The four UI tools were available and not used: no visual design changed.
