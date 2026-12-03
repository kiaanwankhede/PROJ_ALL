# Build plan source

The build plan (`../index.html`) is generated from the files in this folder. Edit these, not the HTML.

| File | What it holds |
|---|---|
| `steps/plan.json` | The plan the page shows: 5 phases, each with parts, each part with its mini steps |
| `render.py` | Builds `../index.html` from `plan.json`, with the design's styles |
| `steps/step-NN.json`, `steps/cap-steps.json`, `steps/prep-*.json` | The earlier 25-step walkthroughs: source material for new mini steps, not shown on the page |
| `research/*.md` | Research notes with sources, behind the AI design in phase 1; not shown on the page |

To rebuild the page (Python 3.9 or newer, standard library only):

```bash
python3 projects/jd-agent/build/src/render.py
```

It reads the design's styles from `../../design/index.html`, so the plan looks like the design. It prints any markup it had to escape; the count should be 0.

## A mini step in `plan.json`

| Key | What it is |
|---|---|
| `title` | The mini step, one short line |
| `who` | Who does it: `btp`, `sf`, `ai` or `cap` (one or more) |
| `why` | One line, or a list of short lines, shown as sub-points |
| `how` | Optional numbered steps |
| `code`, `notes` | Optional example file (`label`, `text`, and `plain: true` to leave out "How:") and a short note per part of it |
| `figures` | Optional images under the mini step: each with `src` (`img/<name>.png` in `../img`, drawn at 2x), `alt`, `caption`, and `narrow: true` for a tall image |

A part has a `title`, its `steps` and optional `figures` (the same keys), shown under the steps.

Text may use only `<b>`, `<i>`, `<code>` and `<a href>`. A mini step goes in only after it is discussed and agreed, and stays short: bullets, no long paragraphs.
