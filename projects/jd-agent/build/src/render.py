"""Render the JD Agent build guide (Solution 2) from the step files.

Inputs (steps/): step-NN.json for the BTP, SuccessFactors and AI steps, cap-steps.json for the
CAP steps, prep-<owner>.json per role. The design document supplies the shared styles.
Output: projects/jd-agent/build/index.html. Run: python3 projects/jd-agent/build/src/render.py
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent          # projects/jd-agent/build/src
STEPS = HERE / "steps"
DESIGN = HERE.parent.parent / "design" / "index.html"
OUT = HERE.parent / "index.html"

OWNERS = {"btp": "BTP developer", "sf": "SuccessFactors consultant", "ai": "AI developer", "cap": "CAP developer"}
SHORT = {"btp": "BTP", "sf": "SuccessFactors", "ai": "AI", "cap": "CAP"}
PHASES = {
    "s0": ("Sprint 0", "1 week", "Foundations: the platform and the SuccessFactors connection, test data, both services and the first real AI call."),
    "p1": ("Phase 1", "4 to 5 weeks", "Managers draft and apply: the drafting flow, the manager's pages, apply, new requisitions, the first evaluation and the first deployment."),
    "p2": ("Phase 2", "3 weeks", "HR and languages: writing masters to Job Profile Builder, re-merge, the HR and HR Head pages, the nightly import, a second language, scheduled jobs and monitoring."),
    "p3": ("Phase 3", "2 to 3 weeks", "Evidence: market research with its search step, the HR Head's approval, and evidence on the Draft page."),
    "live": ("Go-live", "after Phase 3", "Real-tenant checks, test and production, cut-over, the evaluation on real JDs and acceptance tests."),
}
PLAN = [
    (1, "btp", "Platform set-up and the SuccessFactors connection", [], "s0"),
    (2, "sf", "Section mapping and test data", [], "s0"),
    (3, "ai", "AI service skeleton and the AI contract", [], "s0"),
    (4, "cap", "CAP service and data model", [2, 3], "s0"),
    (5, "cap", "Test data and a SuccessFactors stub for automated tests", [2], "s0"),
    (6, "ai", "First real AI Core call", [1, 3], "s0"),
    (7, "ai", "Drafting flow G1, embeddings and the deviation check", [6], "p1"),
    (8, "cap", "Draft and refine actions; rule checks", [4, 5, 7], "p1"),
    (9, "cap", "Workbench pages: My roles and Draft", [8], "p1"),
    (10, "cap", "Approve and apply", [9], "p1"),
    (11, "cap", "New requisitions (F2) and the recruiter queue", [10], "p1"),
    (12, "ai", "First evaluation set", [7], "p1"),
    (13, "btp", "First deployment to BTP", [1, 11], "p1"),
    (14, "sf", "Writing to Job Profile Builder; internal and external posting texts", [2], "p2"),
    (15, "ai", "Re-merge flow G2 and translation", [7], "p2"),
    (16, "cap", "HR page, HR Head approvals and re-merge (F3)", [14, 15], "p2"),
    (17, "cap", "Nightly import (F0), second language, internal and external postings", [16], "p2"),
    (18, "btp", "Scheduled jobs, the market data key, monitoring", [13], "p2"),
    (19, "ai", "Market research flow G3", [7, 18], "p3"),
    (20, "cap", "Market research page, HR Head approval, evidence on the Draft page", [18, 19], "p3"),
    (21, "sf", "Real-tenant checks and production set-up", [2], "live"),
    (22, "btp", "Test and production subaccounts; connect production SuccessFactors", [13, 21], "live"),
    (23, "cap", "Cut-over to production; fix what the checks find", [22], "live"),
    (24, "ai", "Rerun the evaluation on real JDs", [23], "live"),
    (25, "sf", "Acceptance tests with the client's users; go-live", [23, 24], "live"),
]
CAP_PREP = {
    "owner": "cap",
    "accounts": ["<b>Space Developer</b> in the dev Cloud Foundry space (from the BTP developer, step 1).",
                 "A user in the SuccessFactors test instance for each persona you test as (from the SuccessFactors consultant, step 2).",
                 "Write access to the project's Git repository."],
    "tools": [{"name": "Node.js (LTS) and <code>@sap/cds-dk</code>", "why": "Build and run the CAP service.", "install": "<a href=\"https://cap.cloud.sap/docs/get-started/\">CAP: Getting started</a>"},
              {"name": "SAP Business Application Studio or VS Code", "why": "CAP and SAPUI5 tooling.", "install": "<a href=\"https://cap.cloud.sap/docs/tools/cds-editors\">CAP: editors and IDEs</a>"},
              {"name": "cf CLI with the MultiApps plugin, and <code>mbt</code>", "why": "Deploy to the dev space and use <code>cds bind</code> for hybrid testing.", "install": "From the BTP developer's list in this section."}],
    "learn": [{"label": "CAP documentation (Capire)", "url": "https://cap.cloud.sap/docs/", "why": "CDS models, services, authorization, hybrid testing."},
              {"label": "SAPUI5 SDK", "url": "https://ui5.sap.com/", "why": "Controls, the OData V4 model, routing."},
              {"label": "SAP Fiori design guidelines", "url": "https://experience.sap.com/fiori-design-web/", "why": "The Horizon look the workbench follows."}],
    "glossary": [],
}

ALLOWED = re.compile(r'</?(?:b|i|code)>|<a href="(?:https?://|\.\./|#)[^"<>]+">|</a>')
ENTITY = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);")
problems = []


def frag(text, where):
    """Inline HTML from the step files: keep b, i, code and links; escape everything else."""
    if not isinstance(text, str):
        problems.append(f"{where}: not a string")
        text = str(text)
    out, stack, i = [], [], 0
    while i < len(text):
        c = text[i]
        if c == "<":
            m = ALLOWED.match(text, i)
            if m:
                tag = m.group(0)
                name = re.match(r"</?([a-z]+)", tag).group(1)
                if tag.startswith("</"):
                    if stack and stack[-1] == name:
                        stack.pop()
                        out.append(tag)
                    else:
                        problems.append(f"{where}: unbalanced {tag}")
                        out.append(html.escape(tag))
                else:
                    stack.append(name)
                    if name == "a" and '"http' in tag:
                        tag = tag[:-1] + ' target="_blank" rel="noopener">'
                    out.append(tag)
                i = m.end()
                continue
            if text[i + 1:i + 2].isalpha() or text[i + 1:i + 2] == "/":
                problems.append(f"{where}: escaped tag-like text {text[i:i + 20]!r}")
            out.append("&lt;")
        elif c == ">":
            out.append("&gt;")
        elif c == "&":
            m = ENTITY.match(text, i)
            if m:
                out.append(m.group(0))
                i = m.end()
                continue
            out.append("&amp;")
        else:
            out.append(c)
        i += 1
    if stack:
        problems.append(f"{where}: unclosed {stack}")
        out.append("".join(f"</{n}>" for n in reversed(stack)))
    return "".join(out)


def ul(items, where, cls="plain"):
    return f'<ul class="{cls}">' + "".join(f"<li>{frag(x, where)}</li>" for x in items) + "</ul>"


def links(items, where):
    out = []
    for d in items:
        url = d.get("url", "")
        if not re.match(r"https?://", url):
            problems.append(f"{where}: bad url {url!r}")
            continue
        out.append(f'<li><a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{frag(d.get("label", url), where)}</a></li>')
    return '<ul class="plain">' + "".join(out) + "</ul>"


def needs_html(needs):
    return ", ".join(f'<a href="#step-{k}">{k}</a>' for k in needs) if needs else "nothing"


def head(n, owner, title, needs, phase, time):
    ph = PHASES[phase][0]
    effort = f"<span>Effort: about {frag(time, f'step {n} time')}</span>" if time else ""
    return (f'<div class="chapter-head"><span class="num {owner}">{n}</span><div><h2>{html.escape(title)}</h2>'
            f'<div class="step-meta"><span class="own {owner}">{OWNERS[owner]}</span><span>{ph}</span>'
            f"<span>Needs first: {needs_html(needs)}</span>{effort}</div></div></div>")


def done_list(n, items):
    rows = []
    for k, x in enumerate(items, 1):
        cid = f"d{n}-{k}"
        rows.append(f'<li><label for="{cid}"><input type="checkbox" id="{cid}"><span>{frag(x, f"step {n} done_when")}</span></label></li>')
    return '<ul class="done">' + "".join(rows) + "</ul>"


def render_walkthrough(row, st):
    n, owner, title, needs, phase = row
    w = f"step {n}"
    if st.get("owner") != owner or st.get("step") != n:
        problems.append(f"{w}: owner/step mismatch in file")
    parts = [head(n, owner, title, needs, phase, st.get("time", ""))]
    parts.append(f'<div class="answer"><p><b>Goal:</b> {frag(st.get("goal", ""), w)}</p><p><b>Why now:</b> {frag(st.get("why", ""), w)}</p></div>')
    if st.get("inputs"):
        parts.append(f'<div class="part"><h3>Before you start</h3>{ul(st["inputs"], w + " inputs")}</div>')
    if st.get("concepts"):
        terms = "".join(f'<div><dt>{frag(c.get("term", ""), w)}</dt><dd>{frag(c.get("meaning", ""), w)}</dd></div>' for c in st["concepts"])
        parts.append(f'<div class="part"><h3>Words to know</h3><dl class="terms">{terms}</dl></div>')
    tasks = []
    for k, t in enumerate(st.get("tasks", []), 1):
        tw = f"{w} task {k}"
        body = [f'<h4>{frag(t.get("title", ""), tw)}</h4>']
        if t.get("where"):
            body.append(f'<p class="where"><b>Where:</b> {frag(t["where"], tw)}</p>')
        if t.get("do"):
            body.append('<ol class="do">' + "".join(f"<li>{frag(x, tw)}</li>" for x in t["do"]) + "</ol>")
        for c in t.get("code", []) or []:
            label = html.escape(c.get("file") or c.get("lang") or "")
            body.append((f'<p class="codefile">{label}</p>' if label else "") + f'<pre><code>{html.escape(c.get("text", "").strip(chr(10)))}</code></pre>')
        if t.get("check"):
            body.append(f'<p class="check"><b>Check:</b> {frag(t["check"], tw)}</p>')
        tasks.append('<li class="task">' + "".join(body) + "</li>")
    parts.append(f'<div class="part"><h3>Walkthrough</h3><ol class="tasks">{"".join(tasks)}</ol></div>')
    if st.get("pitfalls"):
        rows = "".join(f'<tr><td>{frag(p.get("problem", ""), w)}</td><td>{frag(p.get("fix", ""), w)}</td></tr>' for p in st["pitfalls"])
        parts.append(f'<div class="part"><h3>Common mistakes</h3><div class="table-wrap"><table><thead><tr><th>What goes wrong</th><th>What to do</th></tr></thead><tbody>{rows}</tbody></table></div></div>')
    if st.get("done_when"):
        parts.append(f'<div class="part"><h3>Done when</h3>{done_list(n, st["done_when"])}<p class="caption">Tick the boxes as you go; they are saved in this browser only.</p></div>')
    if st.get("handover"):
        parts.append(f'<div class="part"><h3>Hand over</h3><p>{frag(st["handover"], w)}</p></div>')
    if st.get("docs"):
        parts.append(f'<div class="part"><h3>Official docs</h3>{links(st["docs"], w)}</div>')
    if st.get("verify"):
        parts.append(f'<div class="part"><h3>To confirm</h3><p class="muted small-note">Check these in SAP\'s current documentation or on the tenant before relying on them.</p>{ul(st["verify"], w + " verify", "plain verify")}</div>')
    return parts


def render_cap(row, st):
    n, owner, title, needs, phase = row
    w = f"step {n}"
    parts = [head(n, owner, title, needs, phase, st.get("time", ""))]
    parts.append(f'<div class="answer"><p><b>Goal:</b> {frag(st["goal"], w)}</p></div>')
    parts.append(f'<div class="part"><h3>Before you start</h3>{ul(st["inputs"], w)}</div>')
    parts.append(f'<div class="part"><h3>What to build</h3>{ul(st["build"], w)}</div>')
    parts.append(f'<div class="part"><h3>Done when</h3>{done_list(n, st["done_when"])}</div>')
    parts.append(f'<div class="part"><h3>Hand over</h3><p>{frag(st["handover"], w)}</p></div>')
    return parts


def render_prep(p):
    owner = p["owner"]
    w = f"prep {owner}"
    body = [f'<h3><span class="own {owner}">{SHORT[owner]}</span> {OWNERS[owner]}</h3>']
    if p.get("accounts"):
        body.append(f'<h4>Access you need</h4>{ul(p["accounts"], w)}')
    if p.get("tools"):
        rows = "".join(f'<tr><td>{frag(t.get("name", ""), w)}</td><td>{frag(t.get("why", ""), w)}</td><td>{frag(t.get("install", ""), w)}</td></tr>' for t in p["tools"])
        body.append(f'<h4>Tools to install</h4><div class="table-wrap"><table><thead><tr><th>Tool</th><th>For</th><th>How to get it</th></tr></thead><tbody>{rows}</tbody></table></div>')
    if p.get("learn"):
        items = "".join(
            f'<li><a href="{html.escape(x["url"], quote=True)}" target="_blank" rel="noopener">{frag(x.get("label", ""), w)}</a>: {frag(x.get("why", ""), w)}</li>'
            for x in p["learn"] if re.match(r"https?://", x.get("url", "")))
        body.append(f'<h4>Learn first</h4><ul class="plain">{items}</ul>')
    if p.get("glossary"):
        terms = "".join(f'<div><dt>{frag(g.get("term", ""), w)}</dt><dd>{frag(g.get("meaning", ""), w)}</dd></div>' for g in p["glossary"])
        body.append(f'<h4>Words you will meet</h4><dl class="terms">{terms}</dl>')
    return f'<div class="part prep" data-prep="{owner}">' + "".join(body) + "</div>"


# Line numbers, as in MyNotes: every block of a section gets data-line, its line in that section.
# A code block or a table counts all its lines (data-span), so the numbers work like line numbers.
# CSS draws them in a gutter, so the page text is unchanged.
BLOCK = re.compile(r"<(h2|h3|h4|p|li|pre|div)(?=[\s>])([^>]*)>")
LABELS = {"how": "How to use", "plan": "The 25 steps", "prep": "Before you start"}


def number_lines(body):
    out, pos, n = [], 0, 1
    for m in BLOCK.finditer(body):
        if m.start() < pos:
            continue
        tag, attrs = m.group(1), m.group(2)
        span, skip_to = 1, None
        if tag in ("h2", "h3", "h4", "p"):
            pass
        elif tag == "li":
            if 'class="task"' in attrs:
                continue
        elif tag == "pre":
            skip_to = body.index("</pre>", m.end())
            span = body[m.end():skip_to].count("\n") + 1
        elif 'class="table-wrap"' in attrs:
            skip_to = body.index("</table>", m.end())
            span = body.count("<tr", m.end(), skip_to)
        elif 'class="step-meta"' in attrs or (attrs == "" and body.startswith("<dt>", m.end())):
            pass
        else:
            continue
        extra = f' data-span="{span}"' if span > 1 else ""
        out.append(body[pos:m.start()] + f'<{tag}{attrs} data-line="{n}"{extra}>')
        pos = m.end()
        n += span
        if skip_to is not None:
            out.append(body[pos:skip_to])
            pos = skip_to
    out.append(body[pos:])
    return "".join(out), n - 1


def number_section(m):
    attrs, body = m.group(1), m.group(2)
    sid = re.search(r'id="([^"]+)"', attrs).group(1)
    label = f"Step {sid[5:]}" if sid.startswith("step-") else LABELS.get(sid, sid)
    body, total = number_lines(body)
    return f'<section {attrs} data-label="{label}" data-total="{total}">{body}</section>'


def main():
    design = DESIGN.read_text(encoding="utf-8")
    base_css = design[design.index("<style>") + len("<style>"):design.index("</style>")]
    cap = {s["step"]: s for s in json.loads((STEPS / "cap-steps.json").read_text(encoding="utf-8"))}
    missing, sections, plan_rows, counts = [], [], [], {}
    current_phase = None
    for row in PLAN:
        n, owner, title, needs, phase = row
        if phase != current_phase:
            label, dur, text = PHASES[phase]
            plan_rows.append(f'<tr class="phase-row" data-phase="{phase}"><th colspan="4">{label} · {dur}</th></tr>')
            sections.append(f'<div class="group-head phase-head" data-phase="{phase}" id="phase-{phase}"><span class="eyebrow">{label} · {dur}</span><p class="muted">{text}</p></div>')
            current_phase = phase
        badge = "" if owner == "cap" else ' <span class="wt">walkthrough</span>'
        plan_rows.append(f'<tr data-owner="{owner}"><td class="num-cell">{n}</td><td><span class="own {owner}">{SHORT[owner]}</span></td>'
                         f'<td><a href="#step-{n}">{html.escape(title)}</a>{badge}</td><td>{needs_html(needs)}</td></tr>')
        if owner == "cap":
            parts = render_cap(row, cap[n])
        else:
            f = STEPS / f"step-{n:02d}.json"
            if f.exists():
                st = json.loads(f.read_text(encoding="utf-8"))
                parts = render_walkthrough(row, st)
                counts[n] = (len(st.get("tasks", [])), len(re.findall(r"\w+", json.dumps(st))))
            else:
                missing.append(f.name)
                parts = [head(n, owner, title, needs, phase, ""), '<p class="muted">This walkthrough is being written.</p>']
        sections.append(f'<section id="step-{n}" class="step" data-owner="{owner}" data-phase="{phase}" data-title="{html.escape(title, quote=True)}">' + "\n".join(parts) + "</section>")

    preps = []
    for owner in ("btp", "sf", "ai"):
        f = STEPS / f"prep-{owner}.json"
        if f.exists():
            preps.append(render_prep(json.loads(f.read_text(encoding="utf-8"))))
        else:
            missing.append(f.name)
    preps.append(render_prep(CAP_PREP))

    fill = {"BASE_CSS": base_css, "GUIDE_CSS": GUIDE_CSS, "PLAN_ROWS": "\n".join(plan_rows),
            "PREPS": "\n".join(preps), "STEPS": "\n\n".join(sections), "SCRIPT": SCRIPT}
    page = re.sub(r"\{(BASE_CSS|GUIDE_CSS|PLAN_ROWS|PREPS|STEPS|SCRIPT)\}", lambda m: fill[m.group(1)], TEMPLATE)
    page = re.sub(r"(?s)<section ([^>]*)>(.*?)</section>", number_section, page)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {OUT} ({len(page) // 1024} KB)")
    print("missing:", ", ".join(missing) or "none")
    for n, (t, words) in sorted(counts.items()):
        print(f"  step {n}: {t} tasks, about {words} words")
    print("problems:", len(problems))
    for p in problems[:60]:
        print("  ", p)


GUIDE_CSS = """
/* Build guide */
.rolebar { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); display: flex; flex-wrap: wrap; gap: 6px; align-items: center; padding-block: 10px; border-bottom: 1px solid var(--line); margin-bottom: -28px; }
.rolebar .lbl { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); font-weight: 600; margin-right: 2px; }
.rolebar button { font: inherit; font-size: 0.88rem; font-weight: 600; color: var(--ink); background: var(--surface); border: 1px solid var(--line); border-radius: 999px; padding: 5px 13px; cursor: pointer; }
.rolebar button:hover { border-color: var(--accent); }
.rolebar button[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--surface); }
.rolebar button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.own { display: inline-block; font-size: 0.72rem; font-weight: 700; padding: 1px 9px; border-radius: 999px; white-space: nowrap; vertical-align: 1px; }
.own.btp { background: var(--sap-soft); color: var(--sap); }
.own.sf { background: var(--hr-soft); color: var(--hr); }
.own.ai { background: var(--accent-soft); color: var(--accent); }
.own.cap { background: var(--req-soft); color: var(--req); }
.num.btp { background: var(--sap); } .num.sf { background: var(--hr); } .num.ai { background: var(--accent); } .num.cap { background: var(--req); }
.step-meta { display: flex; flex-wrap: wrap; gap: 4px 14px; align-items: center; font-size: 0.86rem; color: var(--muted); }
main.content { gap: 60px; }
main.content > .otp-mobile { margin-bottom: -36px; }
.step { scroll-margin-top: 70px; }
.phase-head + .step { margin-top: -30px; }
.answer p + p { margin-top: 6px; }
.terms { margin: 0; display: grid; }
.terms div { display: grid; grid-template-columns: 210px minmax(0, 1fr); gap: 14px; padding: 8px 0; border-bottom: 1px solid var(--line); }
.terms div:last-child { border-bottom: 0; }
.terms dt { font-weight: 600; }
.terms dd { margin: 0; }
ol.tasks { list-style: none; margin: 0; padding: 0; display: grid; gap: 14px; counter-reset: t; }
ol.tasks > li { counter-increment: t; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; display: grid; gap: 10px; min-width: 0; }
ol.tasks > li > * { min-width: 0; }
ol.tasks > li > h4::before { content: counter(t) ". "; color: var(--accent); font-family: var(--font-mono); }
.where { font-size: 0.88rem; color: var(--muted); margin: 0; }
.where b { color: var(--ink); }
ol.do { margin: 0; padding-left: 22px; display: grid; gap: 6px; }
p.check { display: block; border-left: 3px solid var(--req); padding: 4px 0 4px 12px; font-size: 0.92rem; margin: 0; }
.check b { color: var(--req); }
.codefile { font-family: var(--font-mono); font-size: 0.76rem; color: var(--muted); margin: 0 0 -6px; }
ul.done { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
ul.done label { display: grid; grid-template-columns: 20px minmax(0, 1fr); gap: 8px; align-items: start; cursor: pointer; }
ul.done input { margin-top: 5px; accent-color: var(--accent); }
ul.verify li::marker { color: var(--warn); }
.small-note { font-size: 0.86rem; }
.prep h3 { display: flex; gap: 8px; align-items: center; }
.prep h4 { margin-top: 8px; }
#plan td.num-cell { font-family: var(--font-mono); color: var(--muted); }
#plan tr.phase-row th { background: var(--bg); font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--accent); }
#plan tr.dim td { opacity: 0.38; }
.wt { font-size: 0.7rem; color: var(--muted); border: 1px solid var(--line); border-radius: 999px; padding: 0 7px; margin-left: 4px; white-space: nowrap; }
.side nav .ph { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); font-weight: 600; margin-top: 10px; }
footer.guide-foot { font-size: 0.86rem; color: var(--muted); border-top: 1px solid var(--line); padding: 18px 0 30px; display: grid; gap: 6px; }
@media (max-width: 760px) { .terms div { grid-template-columns: minmax(0, 1fr); gap: 2px; } ol.tasks > li { padding: 14px; } }
/* Line numbers, as in MyNotes: each block shows its line in its step; drawn by CSS, so the page text is unchanged */
main.content { position: relative; }
main.content.ln { padding-left: 56px; }
main.content.ln [data-line]::before { content: attr(data-line); position: absolute; left: 0; width: 44px; margin: 0; padding: 0; border: 0; background: none; text-align: right; font-family: var(--font-mono); font-size: 11px; font-weight: 500; font-style: normal; line-height: 30px; line-height: 1lh; letter-spacing: 0; text-transform: none; color: var(--muted); opacity: 0.6; white-space: nowrap; pointer-events: none; -webkit-user-select: none; user-select: none; }
main.content.ln pre[data-line]::before { line-height: calc(0.8rem * 1.55); }
main.content.ln .table-wrap[data-line]::before { line-height: calc(0.72rem * 1.6); margin-top: 10px; }
.rolebar .lnopt { margin-left: auto; display: flex; gap: 6px; align-items: center; font-size: 0.82rem; color: var(--muted); cursor: pointer; }
.rolebar .lnopt input { width: 16px; height: 16px; margin: 0; accent-color: var(--accent); }
#lnpill { position: fixed; right: 14px; bottom: calc(14px + env(safe-area-inset-bottom, 0px)); z-index: 55; font: 500 12px/1 var(--font-mono); color: var(--ink); background: var(--surface); border: 1px solid var(--line); border-radius: 999px; padding: 7px 11px; box-shadow: 0 4px 14px rgba(0, 0, 0, 0.14); opacity: 0; transition: opacity 0.35s; pointer-events: none; }
#lnpill.on { opacity: 0.92; }
@media (max-width: 760px) { main.content.ln { padding-left: 38px; } main.content.ln [data-line]::before { width: 30px; font-size: 10px; } }
@media (prefers-reduced-motion: reduce) { #lnpill { transition: none; } }
"""

SCRIPT = r"""
(function () {
  var KEY = 'jd-build-guide';
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* private mode */ } }
  var state = load();
  state.done = state.done || {};
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.rolebar button'));
  var steps = Array.prototype.slice.call(document.querySelectorAll('section.step'));
  var preps = Array.prototype.slice.call(document.querySelectorAll('[data-prep]'));
  var rows = Array.prototype.slice.call(document.querySelectorAll('#plan tr[data-owner]'));
  var heads = Array.prototype.slice.call(document.querySelectorAll('.phase-head'));
  var side = document.getElementById('side-links');
  var mob = document.getElementById('mob-links');
  var observer = null;
  var NAMES = { s0: 'Sprint 0', p1: 'Phase 1', p2: 'Phase 2', p3: 'Phase 3', live: 'Go-live' };

  function link(id, text, cls) { return '<a href="#' + id + '" class="' + cls + '" data-id="' + id + '">' + text + '</a>'; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function buildNav() {
    var html = link('how', 'How to use this guide', 'h2') + link('plan', 'The 25 steps', 'h2') + link('prep', 'Before you start', 'h2');
    var phase = null;
    var watched = [document.getElementById('how'), document.getElementById('plan'), document.getElementById('prep')];
    steps.forEach(function (s) {
      if (s.hidden) return;
      if (s.dataset.phase !== phase) { phase = s.dataset.phase; html += '<span class="ph">' + NAMES[phase] + '</span>'; }
      html += link(s.id, s.id.replace('step-', '') + ' · ' + esc(s.dataset.title), 'h3');
      watched.push(s);
    });
    side.innerHTML = html;
    mob.innerHTML = html;
    if (observer) observer.disconnect();
    if ('IntersectionObserver' in window) {
      observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          document.querySelectorAll('.side nav a, .otp-mobile a').forEach(function (a) { a.classList.toggle('active', a.getAttribute('data-id') === e.target.id); });
        });
      }, { rootMargin: '-15% 0px -75% 0px' });
      watched.forEach(function (el) { if (el) observer.observe(el); });
    }
  }
  function setRole(role) {
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.role === role ? 'true' : 'false'); });
    steps.forEach(function (s) { s.hidden = role !== 'all' && s.dataset.owner !== role; });
    preps.forEach(function (p) { p.hidden = role !== 'all' && p.dataset.prep !== role; });
    rows.forEach(function (r) { r.classList.toggle('dim', role !== 'all' && r.dataset.owner !== role); });
    heads.forEach(function (h) { h.hidden = !steps.some(function (s) { return !s.hidden && s.dataset.phase === h.dataset.phase; }); });
    state.role = role;
    save();
    buildNav();
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { setRole(b.dataset.role); }); });

  document.querySelectorAll('ul.done input').forEach(function (cb) {
    cb.checked = !!state.done[cb.id];
    cb.addEventListener('change', function () { state.done[cb.id] = cb.checked; save(); });
  });

  var asked = (location.search.match(/[?&]role=(btp|sf|ai|cap|all)/) || [])[1];
  var role = asked || state.role || 'all';
  var target = location.hash && document.getElementById(location.hash.slice(1));
  if (target && target.classList.contains('step') && role !== 'all' && target.dataset.owner !== role) role = 'all';
  setRole(role);
  if (target) target.scrollIntoView();

  // Line numbers, as in MyNotes: the numbers sit in a gutter, and a pill shows where you are while you scroll.
  var content = document.querySelector('main.content');
  var pill = document.getElementById('lnpill');
  var lnBox = document.getElementById('lnchk');
  var bar = document.querySelector('.rolebar');
  var lnTimer = null, lnRaf = 0;
  function setLn(on) {
    state.ln = on;
    save();
    content.classList.toggle('ln', on);
    lnBox.checked = on;
    if (!on) pill.classList.remove('on');
  }
  function lnPill() {
    if (state.ln === false) return;
    var y = (bar ? bar.getBoundingClientRect().bottom : 0) + 24;
    var secs = document.querySelectorAll('main.content > section[data-total]'), sec = null;
    for (var i = 0; i < secs.length; i++) {
      if (secs[i].hidden) continue;
      var sb = secs[i].getBoundingClientRect();
      if (sb.top <= y && sb.bottom > y) { sec = secs[i]; break; }
    }
    if (!sec) { pill.classList.remove('on'); return; }
    var els = sec.querySelectorAll('[data-line]'), n = 1, last = null;
    for (var k = 0; k < els.length; k++) {
      var r = els[k].getBoundingClientRect();
      if (!r.height) continue;
      if (r.top <= y) { last = els[k]; n = +last.getAttribute('data-line'); } else break;
    }
    if (last && last.hasAttribute('data-span')) {
      var lb = last.getBoundingClientRect(), span = +last.getAttribute('data-span'), start = n;
      if (y < lb.bottom) {
        if (last.tagName === 'PRE') {
          var cs = getComputedStyle(last), lh = parseFloat(cs.lineHeight) || 20;
          n = start + Math.max(0, Math.floor((y - lb.top - (parseFloat(cs.paddingTop) || 0)) / lh));
        } else {
          last.querySelectorAll('tr').forEach(function (row, q) { if (row.getBoundingClientRect().top <= y) n = start + q; });
        }
        n = Math.min(n, start + span - 1);
      }
    }
    var total = +sec.getAttribute('data-total');
    pill.textContent = sec.getAttribute('data-label') + ' · Line ' + n + ' of ' + total + ' · ' + Math.round(n * 100 / total) + '%';
    pill.classList.add('on');
    clearTimeout(lnTimer);
    lnTimer = setTimeout(function () { pill.classList.remove('on'); }, 1600);
  }
  lnBox.addEventListener('change', function () { setLn(lnBox.checked); lnPill(); });
  setLn(state.ln !== false);
  window.addEventListener('scroll', function () {
    if (lnRaf) return;
    lnRaf = requestAnimationFrame(function () { lnRaf = 0; lnPill(); });
  }, { passive: true });

  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#step-"]');
    if (!a) return;
    var el = document.getElementById(a.getAttribute('href').slice(1));
    if (el && el.hidden) setRole('all');
  });
})();
"""

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>JD Agent · Build guide</title>
<meta name="description" content="The 25 build steps for JD Agent Solution 2, with beginner walkthroughs for the BTP developer, the SuccessFactors consultant and the AI developer.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Space+Grotesk:wght@500;600;700&display=swap">
<style>{BASE_CSS}{GUIDE_CSS}</style>
</head>
<body>

<div class="wrap">

<header id="top">
  <a class="hub-link" href="../design/index.html#build">&#8592; JD Agent design</a>
  <div class="hero">
    <div class="hero-text">
      <div class="eyebrow">JD Agent · Solution 2 · Build guide</div>
      <h1>How to build it, step by step</h1>
      <p class="lede">The 25 build steps for Solution 2, each one person's work. Every step for the BTP developer, the SuccessFactors consultant and the AI developer is a full walkthrough for someone new to it: what to learn first, where to click or what to type, how to check it worked, and the mistakes to avoid.</p>
    </div>
    <dl class="glance" aria-label="At a glance">
      <div><dt>Steps</dt><dd>25, each one developer's work; steps that don't depend on each other run at the same time</dd></div>
      <div><dt>Walkthroughs</dt><dd>BTP (4 steps), SuccessFactors (4) and AI (7) in full; shorter notes for CAP (10)</dd></div>
      <div><dt>Time</dt><dd>Sprint 0 (1 week), Phases 1 to 3 (about 10 weeks), then go-live</dd></div>
      <div><dt>Systems</dt><dd>A SuccessFactors test instance from day one; production only at go-live</dd></div>
      <div><dt>Design</dt><dd><a href="../design/index.html#setup">Solution 2, C3.1 to C3.7</a> · <a href="../mockups/index.html">mock screens</a></dd></div>
      <div><dt>Status</dt><dd>Plan and walkthroughs, 28 November 2026; no code yet</dd></div>
    </dl>
  </div>
</header>

<div class="rolebar" role="group" aria-label="Show the steps of one person"><span class="lbl">Show</span><button type="button" data-role="all" aria-pressed="true">All steps</button><button type="button" data-role="btp" aria-pressed="false">BTP</button><button type="button" data-role="sf" aria-pressed="false">SuccessFactors</button><button type="button" data-role="ai" aria-pressed="false">AI</button><button type="button" data-role="cap" aria-pressed="false">CAP</button><label class="lnopt"><input type="checkbox" id="lnchk" checked> Line numbers</label></div>

<div class="layout">
<main class="content">
<details class="otp-mobile"><summary>Steps on this page</summary><nav id="mob-links" aria-label="Steps on this page"></nav></details>

<section id="how">
  <div class="chapter-head"><span class="num b sub">?</span><div><h2>How to use this guide</h2><p class="muted">For the four people who build Solution 2. Pick your role in the bar above to see only your steps.</p></div></div>
  <div class="answer"><p><b>In short:</b> do your steps in order. <b>Needs first</b> lists the steps that must be finished before yours can start; everything else can run at the same time. Each walkthrough has the same parts: before you start, words to know, the walkthrough itself (where, what to do, how to check), common mistakes, done when, hand over, official docs and what to confirm.</p></div>
  <div class="part">
    <ul class="plain">
      <li><b>SAP renames screens often.</b> If a label differs from the guide, look for it on the linked official page, and tell the team so the guide can be fixed.</li>
      <li><b>To confirm</b> lists facts to check in SAP's current documentation or on the tenant (checks S1 to S9 in the design) before relying on them.</li>
      <li><b>Never put keys or passwords in Git, chat or email.</b> They go in service bindings, the pipeline's credential store or a password manager.</li>
      <li><b>Develop against the SuccessFactors test instance only.</b> Production is connected at go-live (steps 21 to 23).</li>
      <li><b>Done when</b> boxes can be ticked as you go; they are saved in this browser only.</li>
      <li><b>Line numbers</b> count the lines of each step, code included. Quote them when something needs fixing, for example "step 7, line 120". While you scroll, a pill at the bottom right shows the line you are on and the step's total; switch the numbers off at the top right.</li>
    </ul>
  </div>
</section>

<section id="plan">
  <div class="chapter-head"><span class="num b sub">25</span><div><h2>The 25 steps</h2><p class="muted">Each step is one developer's work. Steps marked <span class="wt">walkthrough</span> are written for someone new to the area.</p></div></div>
  <div class="table-wrap"><table>
    <thead><tr><th>#</th><th>Who</th><th>Step</th><th>Needs first</th></tr></thead>
    <tbody>
{PLAN_ROWS}
    </tbody>
  </table></div>
  <p class="caption">The CAP developer is on the critical path in every phase; the other three work alongside. The design's <a href="../design/index.html#team">C3.5</a> describes the four roles.</p>
</section>

<section id="prep">
  <div class="chapter-head"><span class="num b sub">0</span><div><h2>Before you start</h2><p class="muted">The access, tools, learning and words each person needs before their first step.</p></div></div>
{PREPS}
</section>

{STEPS}

<footer class="guide-foot">
  <span>Part of <a href="../design/index.html">JD Agent: Role-Based JD Assistant</a> (design) · <a href="../mockups/index.html">mock screens</a> · <a href="../../../index.html">all AI projects</a>.</span>
  <span>Each walkthrough links the official pages it is based on. SAP's products change: check those pages when something looks different.</span>
</footer>
</main>
<aside class="side" aria-label="Steps"><span class="eyebrow">Steps</span><nav id="side-links"></nav><a class="top" href="#top">&#8593; Back to top</a></aside>
</div>

</div>
<div id="lnpill" aria-hidden="true"></div>
<script>{SCRIPT}</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
