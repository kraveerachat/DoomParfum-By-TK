---
id: IMP-WEB-05-CHECKS-BY-PEOPLE
project: DoomParfum By TK
type: review_form
status: open
owner: human-owner
updated: 2026-12-24
tags: [doomparfum, frontend, live-pages, accessibility, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-WEB-05: checks that people have to do (PUBLIC_SAFE)

Nobody has done these yet: every line is **NOT RUN**. Automatic tests do not replace them. Please write what you saw or heard, also when it is not as expected.

## Part 1. The Owner looks at the pages (U7A-14)

Open `http://localhost:3100` on this computer. For phone size, make the browser window 375 px wide (Chrome: F12, then Ctrl+Shift+M).

| Page | English, desktop | Thai, desktop | English, 375 px | Thai, 375 px |
|---|---|---|---|---|
| Home: `/`, `/th` | | | | |
| Catalogue: `/explore`, `/th/explore` | | | | |
| Notes: `/notes`, `/th/notes` | | | | |
| About: `/about`, `/th/about` | | | | |

Two questions to answer in writing:

1. **Is phone size enough,** or do you want to see it on a real phone first? A real phone cannot open this preview. Without an answer U7A-14 stays open.
2. **P16-DN01.** Open `http://localhost:3100/explore?page=invalid`. The text asks the visitor to check "the options you chose", but this preview has no options. Leave it, or change it later with a new approved text?

## Part 2. A person with a screen reader (U7A-09 condition 5, U7A-11)

Narrator with Edge (start and stop: Ctrl+Windows+Enter), or NVDA with Chrome. **The author's check found no Thai voice on this computer.** Without one, the Thai part stays NOT RUN.

Person's role: ____ Program and version: ____ Browser: ____ Voice: ____ Date: ____

| Line | Do | Expected | Heard, English | Heard, Thai | As expected? |
|---|---|---|---|---|---|
| S-1 | Open Home, `localhost:3100` | Right page title and language; "Local preview — no real fragrance data" before the main heading | | | |
| S-2 | List the headings of the four pages | One main heading, no skipped level; "No fragrance is ready to be shown yet" is in the catalogue list | | | |
| S-3 | Read past the drawings on Home | The large drawing is described once; ornaments are silent | | | |
| S-4 | Go to the search field and send a search | Its name and help text are read; "No fragrance is ready to be shown yet" can be found afterwards | | | |
| S-5 | Open and close the menu (375 px), search and profile windows | Their names are read; Close is reachable; the focus is back on the button | | | |
| S-6 | Open a wrong address, `/nope` | Title, the preview notice, the heading and the link to the catalogue are read | | | |
| S-7 | Listen to the brand name and the language links | Foreign words are read in their own language, as far as a voice is installed | | | |
| S-8 | **In the mock demo with the new code,** not on port 3000: one list page in each language | The perfume name comes before "Image not available" | | | |

**S-8 needs the new mock build.** The demo on port 3000 is the accepted one and still has the old order. From `web/`:

```text
docker run -d --rm --name doomparfum-web-05-mock -p 127.0.0.1:3101:3000 doomparfum-web:imp-web-05-mock
docker stop doomparfum-web-05-mock
```

Then open `http://localhost:3101/explore` and `http://localhost:3101/th/explore`.

## Part 3. Not planned, stays NOT RUN

Firefox, Safari, a real phone, a second screen reader.
