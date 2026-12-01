#!/usr/bin/env python3
"""Project hub for PROJ_ALL (Python 3.9+, standard library only).

Every project lives in projects/<slug>/ with a project.json (metadata) and a README.md
(the write-up). This script turns them into pages and keeps the central page in sync.

Commands
  python3 scripts/proj.py new <slug> --title "..." [--summary "..."] [--from H-09]
                                     [--kind deep-dive|build|research] [--status idea|deep-dive|building|done|paused]
                                     [--tags a,b] [--stack x,y]
      Create projects/<slug>/. With --from (a catalogue ID such as H-09, or a catalogue key),
      title, summary, tags and the README are pre-filled from that row of the project list.
  python3 scripts/proj.py build
      Regenerate everything: index.html (central page), catalogue/index.html (project list with
      links to project pages, plus a tab for each scenario list in catalogue/scenarios/),
      projects/<slug>/index.html (unless page_mode is "custom") and the project table in README.md.
  python3 scripts/proj.py check
      Validate every project and fail (exit 1) if a generated file is out of date, or if a page under
      projects/ does not load the reading tools (assets/reader.js). Used by CI.
  python3 scripts/proj.py list
      Print the projects.
"""
import argparse
import datetime
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "hub.json"
CATALOGUE = ROOT / "catalogue" / "catalogue.json"
SCENARIOS = ROOT / "catalogue" / "scenarios"
PROJECTS = ROOT / "projects"
TEMPLATES = ROOT / "templates"
README = ROOT / "README.md"
READER = ROOT / "assets" / "reader.js"

STATUSES = ["idea", "deep-dive", "building", "done", "paused"]
KINDS = ["deep-dive", "build", "research"]
REQUIRED = ["slug", "title", "summary", "status", "kind", "created", "updated"]
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TAB_LABEL = {"HCM": "HCM", "AICORE": "SAP AI Core", "JOULE": "Joule", "OTHER": "Other domains"}
SCENARIO_KEY_RE = re.compile(r"^[A-Z][A-Z0-9]{1,15}$")
SCENARIO_ID_RE = re.compile(r"^[A-Z]{1,3}-\d{2,3}$")
# Words every scenario row is rated with; the page filters on them and sorts in this order.
SCENARIO_VOCAB = {
    "kind": ["Fill a gap", "Extend an SAP feature", "Governance"],
    "vehicle": ["Joule Studio skill", "Pro-code agent (Joule, A2A)", "Side-by-side BTP app", "Data pipeline"],
    "ai_act_risk": ["Low", "Medium", "High"],
    "sap_overlap": ["Low", "Medium", "High"],
    "verdict": ["Top pick", "Good next build", "Build thin, retire later", "Only for a specific need"],
}
SCENARIO_TEXT = ["id", "key", "name", "summary", "subdomain", "client", "agents", "gap", "btp_services",
                 "ai_act_note", "sap_overlap_note", "how_to_build", "resume_bullet"]
SCENARIO_EVIDENCE = {"Fill a gap": "No SAP feature found", "Extend an SAP feature": "SAP feature falls short",
                     "Governance": "Needed for compliance"}
START, END = "<!-- PROJECTS:START -->", "<!-- PROJECTS:END -->"
READER_OFF = re.compile(r'<meta\s+name="reader"\s+content="off"', re.I)


# ---------------------------------------------------------------- loading

def read(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def load_config():
    return json.loads(read(CONFIG))


def load_catalogue(errors=None):
    """The project list (catalogue/catalogue.json) plus the scenario tabs in catalogue/scenarios/. Scenario
    rows join the list's rows so stars, the shortlist, #ID links and `new --from` work for them too.
    Problems in the scenario files are added to `errors` when a list is passed."""
    catalogue = json.loads(read(CATALOGUE))
    tabs, rows, notes, problems = load_scenarios(catalogue)
    catalogue["scenario_tabs"] = tabs
    catalogue["rows"] = catalogue["rows"] + rows
    catalogue.setdefault("notes", {}).update(notes)
    if errors is not None:
        errors.extend(problems)
    return catalogue


def load_projects():
    out = []
    if not PROJECTS.exists():
        return out
    for d in sorted(p for p in PROJECTS.iterdir() if p.is_dir()):
        pj = d / "project.json"
        if not pj.exists():
            out.append({"_dir": d, "_error": f"projects/{d.name}/ has no project.json"})
            continue
        try:
            meta = json.loads(read(pj))
        except json.JSONDecodeError as e:
            out.append({"_dir": d, "_error": f"projects/{d.name}/project.json is not valid JSON: {e}"})
            continue
        meta["_dir"] = d
        out.append(meta)
    return out


def load_scenarios(catalogue):
    """Scenario tabs: projects you could build (not projects someone built), shown after the four list
    tabs and before the shortlist. Each catalogue/scenarios/*.json file is one tab with a key, label,
    order, domain, intro, based_on, patterns, excluded and rows. The loader fills the fields that list
    rows have, so a scenario row works wherever a list row does. Returns (tabs, rows, notes, errors)."""
    tabs, rows, notes, errors = [], [], {}, []
    if not SCENARIOS.exists():
        return tabs, rows, notes, errors
    ids = {r["id"] for r in catalogue["rows"]}
    keys = {r["key"] for r in catalogue["rows"]}
    tab_keys = set(TAB_LABEL) | {"SHORT"}
    loaded = []
    for f in sorted(SCENARIOS.glob("*.json")):
        where = f"catalogue/scenarios/{f.name}"
        try:
            t = json.loads(read(f))
        except json.JSONDecodeError as e:
            errors.append(f"{where} is not valid JSON: {e}")
            continue
        if not isinstance(t, dict) or not isinstance(t.get("rows"), list):
            errors.append(f"{where} must be an object with a list of rows")
            continue
        k = str(t.get("key", ""))
        if not SCENARIO_KEY_RE.match(k) or k in tab_keys:
            errors.append(f"{where}: key '{k}' must be 2-16 capital letters or digits and not a list tab or SHORT")
            continue
        tab_keys.add(k)
        missing = [x for x in ("label", "domain", "intro") if not isinstance(t.get(x), str) or not t[x].strip()]
        if missing:
            errors.append(f"{where} needs a non-empty {', '.join(missing)}")
            continue
        loaded.append((t.get("order", 0), where, t))
    for _, where, t in sorted(loaded, key=lambda x: (x[0], x[1])):
        k, tab_rows = t["key"], []
        for i, r in enumerate(t["rows"], 1):
            at = f"{where} row {i}"
            if not isinstance(r, dict):
                errors.append(f"{at} must be an object")
                continue
            bad = [x for x in SCENARIO_TEXT if not isinstance(r.get(x), str) or not r[x].strip()]
            bad += [x for x, allowed in SCENARIO_VOCAB.items() if r.get(x) not in allowed]
            bad += [x for x in ("langchain", "rag", "mcp") if not isinstance(r.get(x), dict) or not r[x].get("status")]
            srcs = r.get("sources")
            if not isinstance(srcs, list) or not srcs or not all(isinstance(s, dict) and s.get("label") and s.get("url") for s in srcs):
                bad.append("sources")
            if bad:
                errors.append(f"{at} has a missing or invalid {', '.join(bad)} (allowed words: {SCENARIO_VOCAB})")
                continue
            if not SCENARIO_ID_RE.match(r["id"]) or r["id"] in ids:
                errors.append(f"{at}: id '{r['id']}' must look like SF-01 and be unique across the project list")
            if not SLUG_RE.match(r["key"]) or r["key"] in keys:
                errors.append(f"{at}: key '{r['key']}' must be a unique lowercase-hyphenated slug")
            ids.add(r["id"])
            keys.add(r["key"])
            row = dict(r)
            row.update({
                "home_tab": k, "tabs": [k], "scenario": True, "is_hcm": False, "domain": t["domain"],
                "builder": "Not built yet", "builder_type": "Scenario to build",
                "evidence_level": SCENARIO_EVIDENCE[r["kind"]], "results": "Not built yet", "reports_numbers": False,
                "sources": [dict({"published": "Not stated", "check": t.get("source_check", ""), "check_ok": True}, **s) for s in srcs],
            })
            tab_rows.append(row)
        rows += tab_rows
        tabs.append({"key": k, "label": t["label"], "count": len(tab_rows), "vocab": SCENARIO_VOCAB})
        notes[k] = {x: t[x] for x in ("intro", "patterns", "excluded", "excluded_title", "excluded_note", "based_on") if t.get(x)}
    return tabs, rows, notes, errors


def validate(projects, catalogue):
    errors = []
    keys = {r["key"]: r for r in catalogue["rows"]}
    for p in projects:
        d = p["_dir"]
        where = f"projects/{d.name}"
        if "_error" in p:
            errors.append(p["_error"])
            continue
        for f in REQUIRED:
            if not isinstance(p.get(f), str) or not p[f].strip():
                errors.append(f"{where}: project.json needs a non-empty '{f}'")
        if p.get("slug") != d.name:
            errors.append(f"{where}: slug '{p.get('slug')}' must equal the folder name '{d.name}'")
        if not SLUG_RE.match(d.name):
            errors.append(f"{where}: folder name must be lowercase letters, digits and hyphens")
        if p.get("status") not in STATUSES:
            errors.append(f"{where}: status must be one of {STATUSES}")
        if p.get("kind") not in KINDS:
            errors.append(f"{where}: kind must be one of {KINDS}")
        for f in ("created", "updated"):
            if not DATE_RE.match(str(p.get(f, ""))):
                errors.append(f"{where}: {f} must be YYYY-MM-DD")
        if DATE_RE.match(str(p.get("created", ""))) and DATE_RE.match(str(p.get("updated", ""))) and p["updated"] < p["created"]:
            errors.append(f"{where}: updated is earlier than created")
        for f in ("tags", "stack"):
            if not isinstance(p.get(f, []), list) or not all(isinstance(x, str) for x in p.get(f, [])):
                errors.append(f"{where}: {f} must be a list of strings")
        for l in p.get("links", []):
            if not isinstance(l, dict) or not l.get("label") or not l.get("url"):
                errors.append(f"{where}: every link needs a label and a url")
        o = p.get("origin")
        if o is not None:
            r = keys.get(o.get("catalogue_key", ""))
            if not r:
                errors.append(f"{where}: origin.catalogue_key '{o.get('catalogue_key')}' is not in catalogue/catalogue.json")
            elif o.get("catalogue_id") != r["id"]:
                errors.append(f"{where}: origin.catalogue_id should be '{r['id']}' for key '{r['key']}'")
        mode = p.get("page_mode", "generated")
        if mode not in ("generated", "custom"):
            errors.append(f"{where}: page_mode must be 'generated' or 'custom'")
        elif mode == "generated" and not (d / "README.md").exists():
            errors.append(f"{where}: generated pages are built from README.md, which is missing")
        elif mode == "custom" and not (d / p.get("page", "index.html")).exists():
            errors.append(f"{where}: custom page '{p.get('page', 'index.html')}' is missing")
    return errors


def reader_errors():
    """Every page under projects/ loads the reading tools (line numbers, highlights, read aloud) from
    assets/reader.js, or opts out with <meta name="reader" content="off"> (a redirect, a mock app)."""
    if not READER.exists():
        return ["assets/reader.js is missing"]
    errors = []
    for f in sorted(PROJECTS.rglob("*.html")):
        rel = f.relative_to(ROOT)
        if "node_modules" in rel.parts:
            continue
        text = read(f)
        if READER_OFF.search(text):
            continue
        src = os.path.relpath(READER, f.parent).replace(os.sep, "/")
        if f'src="{src}"' not in text:
            errors.append(f'{rel}: add <script src="{src}" defer></script> before </body> (line numbers, highlights, '
                          f'read aloud), or opt out with <meta name="reader" content="off">')
    return errors


# ---------------------------------------------------------------- markdown (small, safe subset)

def esc(s):
    return html.escape(s, quote=True)


def safe_url(u):
    u = html.unescape(u.strip())
    if re.match(r"^\s*(javascript|data|vbscript):", u, re.I):
        return "#"
    return u


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-") or "section"


def inline(text):
    out = []
    for part in re.split(r"(`[^`]+`)", text):
        if len(part) >= 2 and part.startswith("`") and part.endswith("`"):
            out.append("<code>" + esc(part[1:-1]) + "</code>")
            continue
        s = esc(part)
        held = []

        def hold(markup):
            held.append(markup)
            return f"\x00{len(held) - 1}\x00"

        s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: hold(f'<img alt="{m.group(1)}" src="{esc(safe_url(m.group(2)))}">'), s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: hold(f'<a href="{esc(safe_url(m.group(2)))}">{m.group(1)}</a>'), s)
        s = re.sub(r"&lt;(https?://[^\s]+?)&gt;", lambda m: hold(f'<a href="{m.group(1)}">{m.group(1)}</a>'), s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])", r"<em>\1</em>", s)
        s = re.sub(r"(?<![\w])_(?![\s_])(.+?)(?<![\s_])_(?![\w])", r"<em>\1</em>", s)
        s = re.sub(r"\x00(\d+)\x00", lambda m: held[int(m.group(1))], s)
        out.append(s)
    return "".join(out)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]


def md_to_html(md):
    lines = md.replace("\r\n", "\n").replace("\t", "    ").split("\n")
    n = len(lines)
    out = []
    blank = lambda l: not l.strip()
    fence = lambda l: re.match(r"^\s*(```|~~~)", l)
    heading = lambda l: re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", l)
    hr = lambda l: re.match(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$", l)
    item = lambda l: re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", l)
    quote = lambda l: re.match(r"^\s{0,3}>\s?(.*)$", l)
    sep_re = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
    table = lambda k: "|" in lines[k] and k + 1 < n and sep_re.match(lines[k + 1])
    starts_block = lambda k: fence(lines[k]) or heading(lines[k]) or quote(lines[k]) or item(lines[k]) or hr(lines[k]) or table(k)
    i = 0
    while i < n:
        l = lines[i]
        if blank(l):
            i += 1
            continue
        m = fence(l)
        if m:
            mark, lang = m.group(1), l.strip()[3:].strip()
            buf = []
            i += 1
            while i < n and not lines[i].strip().startswith(mark):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{esc(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{esc(chr(10).join(buf))}</code></pre>")
            continue
        m = heading(l)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            out.append(f'<h{lvl} id="{slugify(inline(txt))}">{inline(txt)}</h{lvl}>')
            i += 1
            continue
        if hr(l):
            out.append("<hr>")
            i += 1
            continue
        if quote(l):
            buf = []
            while i < n and quote(lines[i]):
                buf.append(quote(lines[i]).group(1))
                i += 1
            out.append("<blockquote>" + md_to_html("\n".join(buf)) + "</blockquote>")
            continue
        if table(i):
            head = split_row(lines[i])
            i += 2
            body = []
            while i < n and "|" in lines[i] and not blank(lines[i]):
                body.append(split_row(lines[i]))
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        m = item(l)
        if m:
            base, ordered = len(m.group(1)), m.group(2)[0].isdigit()
            items, cur = [], None
            while i < n:
                l2 = lines[i]
                if blank(l2):
                    j = i + 1
                    while j < n and blank(lines[j]):
                        j += 1
                    if j < n:
                        m2 = item(lines[j])
                        ind = len(lines[j]) - len(lines[j].lstrip())
                        if (m2 and len(m2.group(1)) == base and m2.group(2)[0].isdigit() == ordered) or ind > base:
                            if cur is not None:
                                cur.append("")
                            i = j
                            continue
                    break
                m2 = item(l2)
                ind = len(l2) - len(l2.lstrip())
                if m2 and len(m2.group(1)) == base:
                    if m2.group(2)[0].isdigit() != ordered:
                        break
                    cur = [m2.group(3)]
                    items.append(cur)
                    i += 1
                    continue
                if cur is not None and ind > base:
                    cut = base + 2
                    cur.append(l2[cut:] if not l2[:cut].strip() else l2.lstrip())
                    i += 1
                    continue
                if cur is not None and not m2 and not starts_block(i):
                    cur.append(l2.strip())
                    i += 1
                    continue
                break
            lis = []
            for it in items:
                inner = md_to_html("\n".join(it))
                mm = re.fullmatch(r"<p>(.*)</p>", inner, re.S)
                if mm and "<p>" not in mm.group(1):
                    inner = mm.group(1)
                lis.append(f"<li>{inner}</li>")
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(lis) + f"</{tag}>")
            continue
        buf = [l.strip()]
        i += 1
        while i < n and not blank(lines[i]) and not starts_block(i):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- rendering

def embed(data):
    s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("<!--", "<\\u0021--")


def page_href(p, prefix=""):
    return f"{prefix}projects/{p['slug']}/{p.get('page', 'index.html') if p.get('page_mode') == 'custom' else 'index.html'}"


def code_href(cfg, p):
    return f"https://github.com/{cfg['repo']}/tree/{cfg['branch']}/projects/{p['slug']}"


def origin_of(p, catalogue):
    o = p.get("origin")
    if not o:
        return None
    r = next((x for x in catalogue["rows"] if x["key"] == o.get("catalogue_key")), None)
    if not r:
        return None
    return {"id": r["id"], "key": r["key"], "name": r["name"], "tab": r["home_tab"]}


def ordered(projects):
    return sorted(projects, key=lambda p: (p["updated"], p["title"].lower()), reverse=True)


def render_catalogue(catalogue, projects):
    data = json.loads(json.dumps(catalogue))
    linked = {}
    for p in ordered(projects):
        o = p.get("origin")
        if o and o.get("catalogue_key") not in linked:
            linked[o["catalogue_key"]] = {"slug": p["slug"], "title": p["title"], "status": p["status"],
                                          "url": "../" + page_href(p)}
    for r in data["rows"]:
        for s in r.get("sources", []):
            s.pop("quote", None)
            s.pop("quote_score", None)
        if r["key"] in linked:
            r["deep_dive"] = linked[r["key"]]
    tpl = read(TEMPLATES / "catalogue.html")
    return tpl.replace("__DATA__", embed(data))


def render_project(cfg, catalogue, p):
    tpl = read(TEMPLATES / "project.html")
    md = read(p["_dir"] / "README.md")
    lines = md.split("\n")
    k = 0
    while k < len(lines) and not lines[k].strip():
        k += 1
    if k < len(lines) and re.match(r"^#\s+", lines[k]) and lines[k][1:].strip().lower() == p["title"].strip().lower():
        k += 1
        while k < len(lines) and not lines[k].strip():
            k += 1
        if k < len(lines) and lines[k].lstrip().startswith(">") and lines[k].lstrip()[1:].strip() == p["summary"].strip():
            k += 1
    body = md_to_html("\n".join(lines[k:]))
    badges = [f'<span class="badge s-{esc(p["status"])}">{esc(p["status"])}</span>']
    if p["kind"] != p["status"]:
        badges.append(f'<span class="badge">{esc(p["kind"])}</span>')
    badges += [f'<span class="badge">{esc(t)}</span>' for t in p.get("tags", [])]
    badges.append(f'<span class="date">started {esc(p["created"])} · updated {esc(p["updated"])}</span>')
    links = [f'<a class="btn primary" href="{esc(code_href(cfg, p))}" target="_blank" rel="noopener noreferrer">Code on GitHub &#8599;</a>']
    o = origin_of(p, catalogue)
    if o:
        links.append(f'<a class="btn" href="../../catalogue/index.html#{esc(o["id"])}">From the list: {esc(o["id"])} · {esc(o["name"])}</a>')
    for l in p.get("links", []):
        links.append(f'<a class="btn" href="{esc(safe_url(l["url"]))}" target="_blank" rel="noopener noreferrer">{esc(l["label"])} &#8599;</a>')
    rep = {"{{TITLE}}": esc(p["title"]), "{{SUMMARY}}": esc(p["summary"]), "{{BADGES}}": "".join(badges),
           "{{LINKS}}": "".join(links), "{{BODY}}": body, "{{SLUG}}": esc(p["slug"])}
    for a, b in rep.items():
        tpl = tpl.replace(a, b)
    return tpl


def render_hub(cfg, catalogue, projects):
    linked = {p["origin"]["catalogue_key"] for p in projects if p.get("origin")}
    counts = catalogue["meta"]["counts"]
    data = {
        "site": {"title": cfg["title"], "repo": cfg["repo"], "branch": cfg["branch"]},
        "catalogue": {
            "title": cfg["catalogue_title"],
            "description": cfg["catalogue_description"],
            "url": "catalogue/index.html",
            "total": catalogue["meta"]["total"],
            "with_page": sum(1 for r in catalogue["rows"] if r["key"] in linked),
            "tabs": [{"key": k, "label": TAB_LABEL.get(k, k), "count": counts[k]} for k in ["HCM", "AICORE", "JOULE", "OTHER"] if k in counts]
                    + [{"key": t["key"], "label": t["label"], "count": t["count"]} for t in catalogue.get("scenario_tabs", [])],
        },
        "projects": [],
    }
    for p in ordered(projects):
        o = origin_of(p, catalogue)
        data["projects"].append({
            "slug": p["slug"], "title": p["title"], "summary": p["summary"], "status": p["status"], "kind": p["kind"],
            "tags": p.get("tags", []), "stack": p.get("stack", []), "created": p["created"], "updated": p["updated"],
            "page": page_href(p), "code": code_href(cfg, p),
            "origin": {"id": o["id"], "name": o["name"], "url": f"catalogue/index.html#{o['id']}"} if o else None,
        })
    return read(TEMPLATES / "hub.html").replace("__DATA__", embed(data))


def render_readme(cfg, catalogue, projects):
    text = read(README)
    if START not in text or END not in text:
        raise SystemExit(f"README.md must contain {START} and {END}")
    base = cfg.get("pages_url", "").rstrip("/")
    if not projects:
        table = "_No projects yet. Ask Claude to deep dive a row of the [project list](catalogue/index.html), for example “deep dive H-09”; it will appear here._"
    else:
        rows = ["| Project | Status | Kind | From the list | Updated | Folder |", "|---|---|---|---|---|---|"]
        for p in ordered(projects):
            o = origin_of(p, catalogue)
            page = f"{base}/{page_href(p)}" if base else page_href(p)
            title = p["title"].replace("|", "\\|")
            rows.append(f"| [{title}]({page}) | {p['status']} | {p['kind']} | {o['id'] if o else '—'} | {p['updated']} | [projects/{p['slug']}](projects/{p['slug']}/) |")
        table = "\n".join(rows)
    pre, rest = text.split(START, 1)
    _, post = rest.split(END, 1)
    return f"{pre}{START}\n{table}\n{END}{post}"


def outputs():
    errors = []
    cfg, catalogue = load_config(), load_catalogue(errors)
    projects = load_projects()
    errors += validate(projects, catalogue)
    if errors:
        return errors, {}
    files = {
        ROOT / "index.html": render_hub(cfg, catalogue, projects),
        ROOT / "catalogue" / "index.html": render_catalogue(catalogue, projects),
        README: render_readme(cfg, catalogue, projects),
    }
    for p in projects:
        if p.get("page_mode", "generated") == "generated":
            files[p["_dir"] / "index.html"] = render_project(cfg, catalogue, p)
    return [], files


# ---------------------------------------------------------------- commands

def cmd_build(_args):
    errors, files = outputs()
    if errors:
        print("Cannot build:\n  " + "\n  ".join(errors))
        return 1
    changed = 0
    for path, content in files.items():
        if not path.exists() or read(path) != content:
            path.write_text(content, encoding="utf-8", newline="\n")
            changed += 1
            print(f"wrote {path.relative_to(ROOT)}")
    for e in reader_errors():
        print("WARNING", e)
    n = len(load_projects())
    print(f"build ok: {n} project(s); {changed} file(s) updated")
    return 0


def cmd_check(_args):
    errors, files = outputs()
    stale = [str(p.relative_to(ROOT)) for p, c in files.items() if not p.exists() or read(p) != c]
    errors = errors + reader_errors()
    if errors or stale:
        for e in errors:
            print("ERROR", e)
        for s in stale:
            print("STALE", s, "(run: python3 scripts/proj.py build)")
        return 1
    print(f"check ok: {len(load_projects())} project(s), all generated files up to date")
    return 0


def cmd_list(_args):
    catalogue = load_catalogue()
    ps = load_projects()
    if not ps:
        print("No projects yet.")
    for p in ordered([p for p in ps if "_error" not in p]):
        o = origin_of(p, catalogue)
        print(f"{p['slug']:40} {p['status']:10} {p['kind']:10} {p['updated']}  {o['id'] if o else '-':6} {p['title']}")
    return 0


def row_for(catalogue, ref):
    ref = ref.strip()
    for r in catalogue["rows"]:
        if r["id"].lower() == ref.lower() or r["key"] == ref:
            return r
    raise SystemExit(f"'{ref}' is not an ID (e.g. H-09 or SF-03) or key in the project list")


def readme_from_row(title, summary, r, today):
    cell = lambda s: str(s or "Not stated").replace("|", "\\|").replace("\n", " ")
    def tri(t):
        d = (t.get("detail") or "").strip()
        if not d or d == "Not stated" or d.lower() == t["status"].lower():
            return t["status"]
        return d if d.lower().startswith(t["status"].lower()) else f"{t['status']}: {d}"
    src = "\n".join(f"- [{s['label']}]({s['url']})" + (f" (published {s['published']})" if s.get("published") and s["published"] != "Not stated" else "") for s in r.get("sources", []))
    if r.get("scenario"):
        origin = f"""Scenario **{r['id']}** in the [project list](../../catalogue/index.html#{r['id']}): *{r['name']}* (not built yet), for {r['client']}.

| | |
|---|---|
| Module | {cell(r['subdomain'])} |
| Type | {cell(r['kind'])} |
| Why build it | {cell(r['gap'])} |
| Build with | {cell(r['vehicle'] + ': ' + r['btp_services'])} |
| Agents | {cell(r['agents'])} |
| LangChain / LangGraph | {cell(tri(r['langchain']))} |
| RAG | {cell(tri(r['rag']))} |
| MCP | {cell(tri(r['mcp']))} |
| EU AI Act risk | {cell(r['ai_act_risk'] + ': ' + r['ai_act_note'])} |
| Chance SAP ships it | {cell(r['sap_overlap'] + ': ' + r['sap_overlap_note'])} |
| Verdict | {cell(r['verdict'])} |"""
        dive = "_To do: who uses it and how the work is done today, the data and APIs it needs, the design, human checkpoints, failure modes and what the sources do not say._"
    else:
        origin = f"""Row **{r['id']}** in the [project list](../../catalogue/index.html#{r['id']}): *{r['name']}*, built by {r['builder']} for {r['client']}.

| | |
|---|---|
| Domain | {cell(r['domain'] + ' · ' + r['subdomain'])} |
| Builder type | {cell(r['builder_type'])} |
| Evidence | {cell(r['evidence_level'])} |
| Results reported | {cell(r['results'])} |
| Agents | {cell(r['agents'])} |
| LangChain / LangGraph | {cell(tri(r['langchain']))} |
| RAG | {cell(tri(r['rag']))} |
| MCP | {cell(tri(r['mcp']))} |"""
        dive = "_To do: how the original works end to end — inputs, steps or agents, retrieval, tools, outputs, human checkpoints, failure modes and what the sources do not say._"
    return f"""# {title}

> {summary}

## Where it comes from

{origin}

Sources:

{src}

## Deep dive

{dive}

## Rebuild plan

Starting point from the list:

{r['how_to_build']}

_To do: milestones, data, evaluation set, and what you will measure for the résumé bullet._

## Résumé bullet

{r['resume_bullet']}

_Replace [x], [n] and [y] with what you measure in your own rebuild._

## Log

- {today}: project created from list row {r['id']}.
"""


def readme_blank(title, summary, today):
    return f"""# {title}

> {summary}

## Goal

_To do: what this project should do, and for whom._

## Approach

_To do: architecture, stack and data._

## Plan

- _To do_

## Log

- {today}: project created.
"""


def cmd_new(args):
    if not SLUG_RE.match(args.slug):
        print("slug must be lowercase letters, digits and hyphens, e.g. resume-job-matcher")
        return 1
    d = PROJECTS / args.slug
    if d.exists():
        print(f"projects/{args.slug} already exists")
        return 1
    catalogue = load_catalogue()
    today = args.date or datetime.date.today().isoformat()
    row = row_for(catalogue, args.from_) if args.from_ else None
    title = args.title or (row["name"] if row else None)
    summary = args.summary or (row["summary"] if row else None)
    if not title or not summary:
        print("--title and --summary are required unless --from gives them")
        return 1
    tags = [t.strip() for t in (args.tags or "").split(",") if t.strip()]
    if row:
        tab = TAB_LABEL.get(row["home_tab"]) or next((t["label"] for t in catalogue.get("scenario_tabs", []) if t["key"] == row["home_tab"]), row["home_tab"])
        tags = [tab, row["domain"], row.get("hcm_process_area") or (row["subdomain"] if row.get("scenario") else "")] + tags
    meta = {
        "slug": args.slug, "title": title, "summary": summary,
        "status": args.status or ("deep-dive" if row else "idea"),
        "kind": args.kind or ("deep-dive" if row else "build"),
        "tags": list(dict.fromkeys(t for t in tags if t)),
        "stack": [s.strip() for s in (args.stack or "").split(",") if s.strip()],
        "created": today, "updated": today, "links": [], "page_mode": "generated",
    }
    if row:
        meta["origin"] = {"catalogue_key": row["key"], "catalogue_id": row["id"]}
    d.mkdir(parents=True)
    (d / "project.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (d / "README.md").write_text(readme_from_row(title, summary, row, today) if row else readme_blank(title, summary, today), encoding="utf-8", newline="\n")
    print(f"created projects/{args.slug}/ (project.json, README.md)")
    return cmd_build(args)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Project hub for PROJ_ALL")
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="create a project folder and register it")
    n.add_argument("slug")
    n.add_argument("--title")
    n.add_argument("--summary")
    n.add_argument("--from", dest="from_", help="catalogue ID (e.g. H-09) or key to start from")
    n.add_argument("--kind", choices=KINDS)
    n.add_argument("--status", choices=STATUSES)
    n.add_argument("--tags", help="comma-separated")
    n.add_argument("--stack", help="comma-separated")
    n.add_argument("--date", help=argparse.SUPPRESS)
    sub.add_parser("build", help="regenerate all generated files")
    sub.add_parser("check", help="validate and fail if generated files are stale")
    sub.add_parser("list", help="print the projects")
    args = ap.parse_args(argv)
    return {"new": cmd_new, "build": cmd_build, "check": cmd_check, "list": cmd_list}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
