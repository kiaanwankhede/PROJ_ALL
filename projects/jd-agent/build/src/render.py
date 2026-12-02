"""Render the JD Agent build plan (Solution 2) from steps/plan.json.

The plan has 5 phases. Each phase has parts, and each part has mini steps: one line with who does it,
then short sub-points (why, how, an example file with notes). A mini step or a part can also show
images (figures, from build/img). The page uses the design document's styles.
steps/ also holds the earlier 25-step research (step-NN.json, prep-*.json, cap-steps.json): source
material for new mini steps, not shown on the page.
Output: projects/jd-agent/build/index.html. Run: python3 projects/jd-agent/build/src/render.py
"""
import html
import json
import re
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent          # projects/jd-agent/build/src
STEPS = HERE / "steps"
PLAN = STEPS / "plan.json"
DESIGN = HERE.parent.parent / "design" / "index.html"
OUT = HERE.parent / "index.html"

OWNERS = {"btp": "BTP developer", "sf": "SuccessFactors consultant", "ai": "AI developer", "cap": "CAP developer"}

ALLOWED = re.compile(r'</?(?:b|i|code)>|<a href="(?:https?://|\.\./|#)[^"<>]+">|</a>')
ENTITY = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);")
problems = []


def frag(text, where):
    """Inline HTML from the plan: keep b, i, code and links; escape everything else."""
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


def sub_items(xs, sw):
    """Sub-points: a line, or {"text": ..., "sub": [...]} for a line with its own sub-points,
    or {"text": ..., "steps": [...]} for a line with numbered steps."""
    out = []
    for x in xs:
        if isinstance(x, dict):
            tag = "ol" if "steps" in x else "ul"
            inner = "".join(f"<li>{frag(y, sw)}</li>" for y in x.get("steps", x.get("sub", [])))
            out.append(f'<li>{frag(x.get("text", ""), sw)}' + (f"<{tag}>{inner}</{tag}>" if inner else "") + "</li>")
        else:
            out.append(f"<li>{frag(x, sw)}</li>")
    return out


def render_steps(steps, w):
    """Mini steps: one bullet each, with who does it; under it the why lines, a numbered how,
    and an example file with notes."""
    rows = []
    for s in steps:
        sw = f"{w}: {s.get('title', '?')[:40]}"
        for o in s.get("who", []):
            if o not in OWNERS:
                problems.append(f"{sw}: unknown owner {o!r}")
        who = " ".join(f'<span class="own {o}">{OWNERS[o]}</span>' for o in s.get("who", []) if o in OWNERS)
        subs = s.get("why") or []
        subs = [subs] if isinstance(subs, str) else subs
        items = sub_items(subs, sw)
        if s.get("how"):
            items.append("<li><b>How:</b><ol>" + "".join(f"<li>{frag(x, sw)}</li>" for x in s["how"]) + "</ol></li>")
        if s.get("code"):
            c = s["code"]
            notes = ("<ul>" + "".join(f"<li>{frag(x, sw)}</li>" for x in s.get("notes", [])) + "</ul>") if s.get("notes") else ""
            lead = "" if c.get("plain") else "<b>How:</b> "
            items.append(f'<li>{lead}{frag(c.get("label", ""), sw)}<pre><code>{html.escape(c.get("text", "").strip(chr(10)))}</code></pre>{notes}</li>')
        sub = ("<ul>" + "".join(items) + "</ul>") if items else ""
        figs = "".join(render_figure(f, sw) for f in s.get("figures", []))
        rows.append(f'<li>{frag(s.get("title", ""), sw)} {who}{sub}{figs}</li>')
    return f'<ul class="minis">{"".join(rows)}</ul>'


def render_figure(f, w):
    """An image under a part: build/img/<name>.png, shown with its caption and opened full size on click.
    PNGs are drawn at 2x, so width and height are half the pixel size."""
    src = f.get("src", "")
    path = HERE.parent / src
    if not re.fullmatch(r"img/[a-z0-9-]+\.png", src) or not path.is_file():
        problems.append(f"{w}: missing image {src!r}")
        return ""
    wpx, hpx = struct.unpack(">II", path.read_bytes()[16:24])
    cls = "pic narrow" if f.get("narrow") else "pic"
    return (f'<figure class="{cls}"><a href="{src}" target="_blank" rel="noopener">'
            f'<img src="{src}" alt="{html.escape(f.get("alt", ""))}" width="{wpx // 2}" height="{hpx // 2}" loading="lazy"></a>'
            f'<figcaption>{frag(f.get("caption", ""), w)} <span class="tap">Tap the picture to open it full size and zoom in.</span></figcaption></figure>')


def render_phase(ph):
    n = ph["n"]
    w = f"phase {n}"
    out = [f'<section id="phase-{n}"><div class="chapter-head"><span class="num b">{n}</span><div><h2>{frag(ph["title"], w)}</h2></div></div>']
    group = None
    for part in ph.get("parts", []):
        # parts with the same "group" (e.g. "Step 1: the AI design") sit under one heading
        g = part.get("group")
        if g and g != group:
            out.append(f'<div class="part group-head"><h3 class="mini-part group">{frag(g, w)}</h3></div>')
        group = g
        steps = part.get("steps", [])
        figs = "".join(render_figure(f, w) for f in part.get("figures", []))
        cls = "mini-part" + ("" if steps else " todo") + (" sub" if g else "")
        out.append(f'<div class="part"><h3 class="{cls}">{frag(part.get("title", ""), w)}</h3>'
                   + (render_steps(steps, w) if steps else "") + figs + "</div>")
    out.append("</section>")
    return "\n".join(out)


# Line numbers, as in MyNotes: every block of a phase gets data-line, its line in that phase.
# A code block counts all its lines (data-span), so the numbers work like line numbers.
# assets/reader.js draws them in a gutter, so the page text is unchanged.
BLOCK = re.compile(r"<(h2|h3|h4|p|li|pre)(?=[\s>])([^>]*)>")


def number_lines(body):
    out, pos, n = [], 0, 1
    for m in BLOCK.finditer(body):
        if m.start() < pos:
            continue
        tag, attrs = m.group(1), m.group(2)
        span, skip_to = 1, None
        if tag == "pre":
            skip_to = body.index("</pre>", m.end())
            span = body[m.end():skip_to].count("\n") + 1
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
    label = f"Phase {sid[6:]}" if sid.startswith("phase-") else sid
    body, total = number_lines(body)
    return f'<section {attrs} data-label="{label}" data-total="{total}">{body}</section>'


def main():
    design = DESIGN.read_text(encoding="utf-8")
    base_css = design[design.index("<style>") + len("<style>"):design.index("</style>")]
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    phases = plan["phases"]
    links = "".join(f'<a href="#phase-{p["n"]}"><span class="n">{p["n"]}</span>{frag(p.get("short", p["title"]), "bar")}</a>' for p in phases)
    body = "\n\n".join(render_phase(p) for p in phases)
    fill = {"BASE_CSS": base_css, "GUIDE_CSS": GUIDE_CSS, "PHASE_LINKS": links, "PHASES": body, "SCRIPT": SCRIPT}
    page = re.sub(r"\{(BASE_CSS|GUIDE_CSS|PHASE_LINKS|PHASES|SCRIPT)\}", lambda m: fill[m.group(1)], TEMPLATE)
    page = re.sub(r"(?s)<section ([^>]*)>(.*?)</section>", number_section, page)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8", newline="\n")
    count = sum(len(part.get("steps", [])) for p in phases for part in p.get("parts", []))
    print(f"wrote {OUT} ({len(page) // 1024} KB): {len(phases)} phases, {count} mini steps")
    print("problems:", len(problems))
    for p in problems[:60]:
        print("  ", p)


GUIDE_CSS = """
/* Build plan */
.phasebar { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); display: flex; align-items: center; gap: 10px; padding-block: 6px; border-bottom: 1px solid var(--line); margin-bottom: -28px; }
.phasebar nav { display: flex; gap: 6px; overflow-x: auto; flex: 1 1 auto; min-width: 0; padding-block: 4px; }
.phasebar nav a { flex: 0 0 auto; font-size: 0.88rem; font-weight: 600; color: var(--ink); background: var(--surface); border: 1px solid var(--line); border-radius: 999px; padding: 5px 13px; text-decoration: none; white-space: nowrap; }
.phasebar nav a:hover { border-color: var(--accent); }
.phasebar nav a .n { color: var(--accent); margin-right: 7px; font-family: var(--font-mono); font-size: 0.82rem; }
.phasebar nav a.active { background: var(--accent); border-color: var(--accent); color: var(--surface); }
.phasebar nav a.active .n { color: var(--surface); }
.phasebar .rd-slot { flex: none; }
.phasebar .rd-slot:empty { display: none; }
.own { display: inline-block; font-size: 0.72rem; font-weight: 700; padding: 1px 9px; border-radius: 999px; white-space: nowrap; vertical-align: 1px; }
.own.btp { background: var(--sap-soft); color: var(--sap); }
.own.sf { background: var(--hr-soft); color: var(--hr); }
.own.ai { background: var(--accent-soft); color: var(--accent); }
.own.cap { background: var(--req-soft); color: var(--req); }
main.content { position: relative; gap: 60px; }
main.content > .otp-mobile { margin-bottom: -36px; }
main.content > section { scroll-margin-top: 70px; }
h3.mini-part { font-size: 1.05rem; margin: 4px 0 0; }
h3.mini-part.todo { color: var(--muted); font-weight: 600; }
h3.mini-part.group { font-size: 1.25rem; color: var(--accent); }
.part.group-head { margin-bottom: -6px; }
h3.mini-part.sub { font-size: 1rem; }
.side a.h4, .otp-mobile a.h4 { padding-left: 24px; font-size: 0.8rem; }
ul.minis ul ul { margin-top: 2px; font-size: 0.95em; }
ul.minis { margin: 0; padding-left: 20px; display: grid; gap: 6px; }
ul.minis li { min-width: 0; }
ul.minis .own { margin-left: 6px; }
ul.minis ul { margin: 3px 0 0; padding-left: 20px; color: var(--muted); font-size: 0.95rem; }
ul.minis ol { margin: 3px 0 0; padding-left: 22px; display: grid; gap: 2px; color: var(--ink); }
ul.minis ol code { font-size: 0.86em; }
ul.minis pre { margin: 6px 0; color: var(--ink); font-size: 0.8rem; max-width: 100%; overflow-x: auto; }
figure.pic { margin: 14px 0 0; }
figure.pic.narrow { max-width: 620px; }
figure.pic a { display: block; }
figure.pic img { display: block; max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: 10px; background: #fff; }
figure.pic figcaption { font-size: 0.85rem; color: var(--muted); margin-top: 6px; }
figure.pic .tap { display: none; }
@media (max-width: 700px) { figure.pic .tap { display: inline; } }
"""

SCRIPT = r"""
(function () {
  var side = document.getElementById('side-links');
  var mob = document.getElementById('mob-links');
  var bar = Array.prototype.slice.call(document.querySelectorAll('.phasebar nav a'));
  var secs = Array.prototype.slice.call(document.querySelectorAll('main.content > section[id]'));
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var html = '', watched = [];
  secs.forEach(function (s) {
    var h = s.querySelector('h2');
    html += '<a href="#' + s.id + '" class="h2" data-id="' + s.id + '">' + s.id.replace('phase-', '') + ' · ' + esc(h.textContent.trim()) + '</a>';
    watched.push(s);
    s.querySelectorAll('.part > h3').forEach(function (h3, i) {
      if (!h3.id) h3.id = s.id + '-' + (i + 1);
      html += '<a href="#' + h3.id + '" class="' + (h3.classList.contains('sub') ? 'h4' : 'h3') + '" data-id="' + h3.id + '">' + esc(h3.textContent.trim()) + '</a>';
      watched.push(h3);
    });
  });
  side.innerHTML = html;
  mob.innerHTML = html;
  function setActive(id) {
    document.querySelectorAll('.side nav a, .otp-mobile a').forEach(function (a) { a.classList.toggle('active', a.getAttribute('data-id') === id); });
    var el = document.getElementById(id), sec = el && el.closest('section');
    bar.forEach(function (a) { a.classList.toggle('active', !!sec && a.getAttribute('href') === '#' + sec.id); });
  }
  if ('IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) setActive(e.target.id); });
    }, { rootMargin: '-15% 0px -75% 0px' });
    watched.forEach(function (el) { observer.observe(el); });
  }
  if (secs.length) setActive(secs[0].id);
  document.addEventListener('click', function (e) {
    var a = e.target.closest('.otp-mobile a');
    if (a) a.closest('details').open = false;
  });
})();
"""

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>JD Agent · Build plan</title>
<meta name="description" content="The build plan for JD Agent Solution 2 in 5 phases: the AI design, jd-ai on a laptop, jd-ai on BTP, the rest on BTP, then SuccessFactors.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Space+Grotesk:wght@500;600;700&display=swap">
<style>{BASE_CSS}{GUIDE_CSS}</style>
</head>
<body>

<div class="wrap">

<header id="top">
  <div class="hub-links"><a class="hub-link" href="../design/index.html#build">&#8592; JD Agent design</a><a class="hub-link" href="../mockups/index.html">Mock screens</a><a class="hub-link" href="../../../index.html">All AI projects</a></div>
  <div class="eyebrow">JD Agent · Solution 2</div>
  <h1>Build plan</h1>
</header>

<div class="phasebar" data-reader-bar><nav aria-label="Phases">{PHASE_LINKS}</nav><span class="rd-slot" data-reader-tools></span></div>

<div class="layout">
<main class="content" data-reader-root>
<details class="otp-mobile"><summary>On this page</summary><nav id="mob-links" aria-label="On this page"></nav></details>

{PHASES}

</main>
<aside class="side" aria-label="On this page"><span class="eyebrow">On this page</span><nav id="side-links"></nav><a class="top" href="#top">&#8593; Back to top</a></aside>
</div>

</div>
<script>{SCRIPT}</script>
<script src="../../../assets/reader.js" defer></script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
