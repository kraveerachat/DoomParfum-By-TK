---
id: IMP-WEB-05-ACCEPTANCE-CHECKLIST
project: DoomParfum By TK
type: review_form
status: open
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: one checklist for the acceptance (PUBLIC_SAFE)

This list replaces the form [[2026-12-24_IMP-WEB-05_Checks_by_People]], which stays unchanged as a record. **Nothing here has been done yet: every open field means NOT RUN or NOT DECIDED.** Please write what you really saw or heard, also when it is not as expected. Nobody fills in a field for somebody else, and no automatic test or AI does it.

| Part | Who | About | Closes |
|---|---|---|---|
| A | The Owner | Look at the pages, decide 3 questions | U7A-14, P16-DN01, U7A-13 |
| B | A person with a screen reader | Listen: S-1 to S-8 | U7A-11, U7A-09 (WEB-01) |
| C | The reviewer | Short second look | The review required by the plan |

**Before you start,** both addresses must open: `http://localhost:3100` (preview) and `http://localhost:3000` (accepted demo). If one does not open, stop and say so. Do not run `docker compose up` for the demo.

## Part A. The Owner

### A1. Look at the four pages (U7A-14)

Phone size: in Chrome press F12, then Ctrl+Shift+M, and set the width to 375. Write "ok" or what is wrong.

| Page | English, desktop | Thai, desktop | English, 375 px | Thai, 375 px |
|---|---|---|---|---|
| Home: `/` and `/th` | | | | |
| Catalogue: `/explore` and `/th/explore` | | | | |
| Notes: `/notes` and `/th/notes` | | | | |
| About: `/about` and `/th/about` | | | | |

### A2. Three decisions

**Decision 1: is phone size enough (U7A-14)?** This was a browser window of phone size, not a real phone. A real phone cannot open the preview, because it answers only on this computer.

- [ ] Yes, phone size is enough for this task. A real phone stays NOT RUN.
- [ ] No. Then U7A-14 stays open, and another way needs its own plan.

**Decision 2: the text of a refused search (P16-DN01).** See `http://localhost:3100/explore?page=invalid` and `http://localhost:3100/th/explore?page=invalid`. The text says "Check the search text and the options you chose", but the preview has no options.

- [ ] Keep it. It is the approved text, and it fits the demo, which has options. *(Suggested by the author: nothing has to be built or tested again.)*
- [ ] Change it only in the preview. Then the Owner gives or approves the new English and Thai words. The code changes, so tests and a short review are needed again.

**Decision 3: evidence for "starting or stopping one leaves the other as it was" (U7A-13, F-01).**

| Direction | Evidence |
|---|---|
| Preview stopped and started, demo unchanged | Done with the real containers |
| Demo started, preview unchanged | Done with the real containers |
| **Demo stopped, preview unchanged** | **Not done with the accepted demo.** Another container of the same image was started and stopped instead; the preview did not change |
| Do they share anything? | Checked again in S2, without stopping anything: two Compose projects, two networks, no shared storage, no link, different ports |

What this does not show: that the accepted container itself was stopped while the preview kept running.

- [ ] I accept the stand-in as equal evidence for this direction. *(Suggested by the author: the demo stays protected.)*
- [ ] I do not accept it. Then U7A-13 stays PARTIAL until the Owner allows one planned stop of the demo or changes the plan.

Name or role: ____ Date: ____

## Part B. The person with a screen reader

Narrator with Edge, or NVDA with Chrome. Useful Narrator keys: start and stop Ctrl+Windows+Enter; next heading H; list of headings Narrator+F6; page title Narrator+T.

**Thai voice.** The author found only English voices on this computer on 2026-12-24. Without a Thai voice write NOT RUN in every Thai field; U7A-11 and U7A-09 then stay open. Windows offers voices under Settings, Time and language, Speech. Installing one is up to the Owner.

Role: ____ Program and version: ____ Browser and version: ____ English voice: ____ Thai voice: ____ Date: ____

| Line | Do, on `http://localhost:3100` | Expected | Heard, English | Heard, Thai | As expected? |
|---|---|---|---|---|---|
| **S-1** | Open `/` and `/th` | Right page title and language. The notice "Local preview — no real fragrance data" comes before the main heading | | | |
| **S-2** | List the headings of the four pages | One main heading, no skipped level. The catalogue has "No fragrance is ready to be shown yet" | | | |
| **S-3** | Read past the drawings on Home | The large drawing is described once; ornaments are silent | | | |
| **S-4** | Catalogue: go to the search field, send a search | Name and help text are read. The heading of S-2 can be found afterwards | | | |
| **S-5** | Open and close search and profile; at 375 px also the menu | Their names are read; Close can be reached; the focus is back on the button | | | |
| **S-6** | Open `/nope` and `/th/nope` | Title, notice, heading and the link to the catalogue are read | | | |
| **S-7** | Listen to the places below | Foreign words are read in their own language, as far as a voice is installed | | | |
| **S-8** | **Port 3101, see below:** one list page in each language | The perfume name comes before "Image not available" | | | |

**S-7, where to listen.** The automatic test does not cover these places (F-02).

| Place | Mark in the page |
|---|---|
| Brand name at the top of every page | The visible words are marked English. On Thai pages the link is spoken as "หน้าแรก DoomParfum By TK", as one Thai text |
| Language links at the top and in the footer | "ภาษาไทย" is marked Thai, "English" is marked English. The short "TH" and "EN" have no mark of their own |
| `/th/about`, first paragraph | "DoomParfum By TK" stands inside a Thai sentence without a mark |
| `/th/about`, "เครดิต" | Names of fonts and licences stand inside a Thai sentence without a mark |

The unmarked places are proper names and short codes. V1.2 has them in the same way. Say whether they can be understood.

**S-8 needs the new mock build.** The accepted demo on port 3000 still has the old order. This starts a separate copy and does not touch the demo:

```text
docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 doomparfum-web:imp-web-05-mock
docker stop doomparfum-web-05-mock
```

Open `http://localhost:3101/explore` and `http://localhost:3101/th/explore` after the first line. Use the second line at the end.

## Part C. The reviewer, after A and B

- [ ] The filled-in Part B is complete and says who listened, with what and in which language
- [ ] The Owner's decision 3 answers F-01
- [ ] `web/` still has the tree `dc41e49dced67d5789fb29ef44789946cad311ad`, or the change was reviewed
- [ ] Result for the exact final commit, with what was not run

## Result

| Criterion | Closed when | Now |
|---|---|---|
| U7A-09, WEB-01 | S-8 as expected in English and Thai | NOT RUN |
| U7A-11 | S-1 to S-7 in English and Thai | NOT RUN |
| U7A-13 | Decision 3 | PARTIAL |
| U7A-14 | A1 and decision 1 | NOT RUN |
| P16-DN01 | Decision 2 | NOT DECIDED |

Stays NOT RUN and is not required: Firefox, Safari, a real phone, a second screen reader. If something is not as expected, it is written down first. It is then repaired within the plan, and the affected tests run again.
