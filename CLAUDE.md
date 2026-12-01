# Instructions for Claude

This repo is the user's home for **all** their AI projects. It has a central page
(`index.html`, published with GitHub Pages) that must link to every project's page.

## Layout

- `catalogue/`: the finalized project list (91 real-world AI projects built by individuals).
  `catalogue.json` is the source of truth; `catalogue/index.html` is generated. Do not change the
  list's rows unless the user asks.
- `catalogue/scenarios/`: scenario tabs on the project list, after the four list tabs and before the
  shortlist: projects the user could build (not projects someone built). Each `*.json` file is one
  tab (key, label, intro, how-to-choose notes, left-out list, rows); `successfactors-ai.json` is Tab 5,
  built from `successfactors-ai-research.md`. Rows take IDs like `SF-03` and work like list rows:
  stars, the shortlist, `#SF-03` links and `proj.py new <slug> --from SF-03`.
- `projects/<slug>/`: one folder per project the user works on or asks to deep dive:
  `project.json` (metadata), `README.md` (the write-up), `index.html` (generated page), plus code.
- `scripts/proj.py` and `templates/`: the generator (Python standard library only).
- `hub.json`: site title, repo, branch and Pages URL.
- `assets/reader.js`: the reading tools on every page under `projects/`, as in MyNotes: line numbers
  and a line pill, highlights with Revisit flags, Marked only, My highlights (every page's) and read
  aloud. Highlights sync to `proj-all/highlights.json` in the private MyNotes-highlights repo with the
  token MyNotes saved in the browser. Generated pages load it from `templates/project.html`. Any other
  page under `projects/` must load it (`<script src="<relative path>/assets/reader.js" defer></script>`)
  or, if it is a redirect or an app/mock, opt out with `<meta name="reader" content="off">`; `check`
  fails otherwise. Optional page hooks are listed at the top of the script.
- Publishing: GitHub Pages serves the `gh-pages` branch, which the `publish site` workflow
  (`.github/workflows/pages-sync.yml`) copies from `main` after every push. Push only to `main`;
  never commit to `gh-pages` by hand.

## Whenever the user works on a project or asks to deep dive one

1. If it doesn't have a folder yet, create it. Never put project work anywhere else.
   - From a row of the list: `python3 scripts/proj.py new <slug> --from <ID>` (e.g. `--from H-09`).
     This pre-fills title, summary, tags, sources and the rebuild starting point from that row.
   - A new idea: `python3 scripts/proj.py new <slug> --title "..." --summary "..."`.
   - Slugs: short, lowercase, hyphenated, named after the project (e.g. `resume-job-matcher`).
2. Do the work inside `projects/<slug>/`: the write-up goes in `README.md` (a deep dive fills the
   "Deep dive" and "Rebuild plan" sections with sourced facts, never invented ones); code goes in
   subfolders.
3. Keep `project.json` current: `status` (`idea` → `deep-dive` → `building` → `done`, or `paused`),
   `updated` (today's date), `tags`, `stack`, `links`. Add a dated line to the README's Log.
4. Run `python3 scripts/proj.py build`, then `python3 scripts/proj.py check` (must print "check ok").
5. Commit (`Project <slug>: <what changed>`) and push.

A project must never exist without its page on the central page; `build` guarantees this, so
never skip step 4.

## Rules

- Project pages are the user's personal notes, read by the user only. Write for someone who already
  knows the project: no "at a glance" or summary boxes, pitch lines, explanations aimed at an outside
  reader, version history or notes about the document itself. The one exception is a walkthrough the
  user asks to be written for beginners (such as the JD Agent build guide).
- Never hand-edit generated files: `index.html`, `catalogue/index.html`, `projects/*/index.html`
  (unless that project sets `"page_mode": "custom"`), and the README table between
  `<!-- PROJECTS:START -->` and `<!-- PROJECTS:END -->`. Change templates or source files and rebuild.
- Don't commit secrets, API keys, tokens or large datasets; link to public datasets instead.
- Keep `[hidden] { display: none !important; }` in a custom page's CSS: page styles such as
  `section { display: grid }` otherwise override the `hidden` attribute that tabs and filters use.
- Résumé bullets describe the user's own rebuild with [x]/[n] placeholders; never word them as if the
  user built the original project.
