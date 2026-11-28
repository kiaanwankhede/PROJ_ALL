# Build guide source

The build guide (`../index.html`) is generated from the files in this folder. Edit these, not the HTML.

| File | What it holds |
|---|---|
| `steps/step-NN.json` | One walkthrough for a BTP, SuccessFactors or AI step (NN = step number) |
| `steps/cap-steps.json` | The CAP developer's ten steps, in a shorter form |
| `steps/prep-<owner>.json` | "Before you start" for the BTP, SuccessFactors and AI developers (`btp`, `sf`, `ai`) |
| `render.py` | Builds `../index.html`; the plan of 25 steps and the CAP developer's "before you start" are in it |

To rebuild the page (Python 3.9 or newer, standard library only):

```bash
python3 projects/jd-agent/build/src/render.py
```

It reads the design's styles from `../../design/index.html`, so the guide looks like the design. It prints any markup it had to escape; the count should be 0.

## The walkthrough format

Each `step-NN.json` has: `step`, `owner` (`btp`, `sf` or `ai`), `title`, `goal`, `why`, `time`, `inputs`, `concepts` (term and meaning), `tasks` (title, where, do, optional code, check), `pitfalls` (problem and fix), `done_when`, `handover`, `docs` (label and URL of official pages) and `verify` (what to confirm on the tenant or in current docs).

Text fields are HTML fragments that may use only `<b>`, `<i>`, `<code>` and `<a href>`; code is plain text. Write for someone new to the area: plain English, short sentences, exact steps, and nothing that isn't in the official docs. Put anything unconfirmed under `verify`.
