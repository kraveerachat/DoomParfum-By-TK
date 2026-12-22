---
id: IMP-WEB-03-DEMO-GUIDE
project: DoomParfum By TK
type: owner_guide
status: current
owner: human-owner
updated: 2026-12-22
tags: [doomparfum, frontend, demo, mock-only]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-03: how to open and test the local demo

The demo runs only on this computer. Other devices cannot reach it.

## Open it

1. Start Docker Desktop and wait until it says it is running.
2. Open <http://localhost:3000> in Chrome or Edge.

If the page does not open, start the demo in PowerShell, from the project folder:

```powershell
cd ".local\worktrees\imp-web-03-mock-catalogue-v1-2\web"
docker compose up --detach
```

To stop it, use `docker compose down` in the same folder. After a code change, use `docker compose up --build --force-recreate --detach`.

## Test it

| Try | You should see |
|---|---|
| **Explore** in the menu | Ten records, "Showing items 1–10" and a **Next page** button |
| **Next page** four times | Page 5 with items 41–48 and no further button. **Back to first page** returns to the start |
| Search `glass` | Three records. The address shows a code, never your search text |
| Search `หน้าต่าง` | One record with a Thai name |
| Search `zzz` | "No records fit this search" and a button that clears it |
| Choose Family "Deep study", then **Apply** | Three records and a "Deep study" label that removes the filter |
| Open **Night ledger study** (search `night`) | Brand, concentration, year, three note layers, general notes and "About this record" |
| Open **Paper study A** | "Not recorded" in Heart, and "No notes recorded; this list may be incomplete" in Base. These are different on purpose |
| **TH** at the top right | The same page in Thai. Filters stay; the search text is dropped |
| Make the window narrow, or use a phone view | One column, with the filters behind **Filter and sort** |
| <http://localhost:3000/explore?family=x> | "This filter is unavailable" with a reset button |

If a results page has been open for more than a minute, reloading it says the page is no longer available. That is intended: the Owner kept the 60-second limit.

## What is mock only

- Every record, brand, note, year, family and description is invented. No picture shows a product.
- There is no sign-in, saved data, shopping, price, rating or similarity score.
- Search text stays in the memory of the program on this computer and is lost when it stops.
