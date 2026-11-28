# PROJ_ALL

All my AI projects in one place, with a central page that links to every project's page.

- **Central page:** <https://kiaanwankhede.github.io/PROJ_ALL/> (`index.html`, published with GitHub Pages)
- **Project list:** [`catalogue/`](catalogue/): 91 real-world GenAI and agent projects built by individuals, each with sources, stack, a résumé bullet and how to rebuild it. Pick projects from here.
- **My projects:** [`projects/`](projects/): one folder per project I work on or deep dive. Each has its own page, linked from the central page and from its row in the project list.

## My projects

<!-- PROJECTS:START -->
_No projects yet. Ask Claude to deep dive a row of the [project list](catalogue/index.html), for example “deep dive H-09”; it will appear here._
<!-- PROJECTS:END -->

## How a new project is added

```bash
# start a deep dive from a row of the project list (pre-fills the write-up and sources)
python3 scripts/proj.py new resume-job-matcher --from H-09

# or start a project of your own
python3 scripts/proj.py new my-idea --title "My idea" --summary "One sentence on what it does."

# after editing projects/<slug>/README.md or project.json
python3 scripts/proj.py build    # regenerates the central page and all project pages
python3 scripts/proj.py check    # what CI runs: fails if anything is invalid or stale
```

Each project folder holds:

| File | What it is |
|---|---|
| `project.json` | Title, summary, status (`idea`, `deep-dive`, `building`, `done`, `paused`), kind, tags, stack, dates, links, and the list row it came from |
| `README.md` | The write-up. The project page is generated from it. |
| `index.html` | The project page (generated; set `"page_mode": "custom"` to ship your own page instead) |
| anything else | Code, notebooks, notes for that project |

Generated files (don't edit by hand): `index.html`, `catalogue/index.html`, `projects/*/index.html` and the table between the markers above.

## Publishing the central page

GitHub Pages serves the site from the `gh-pages` branch. The `publish site` workflow
(`.github/workflows/pages-sync.yml`) copies `main` onto `gh-pages` after every push to `main`, so
just push to `main`: a minute later the central page is live at the URL above, and every project
page at `…/PROJ_ALL/projects/<slug>/`. Never commit to `gh-pages` by hand.

## Requirements

Python 3.9 or newer; no packages to install.
