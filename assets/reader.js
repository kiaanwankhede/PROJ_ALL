/* Reading tools for every page in PROJ_ALL, ported from MyNotes (highlights.js and its read-aloud):
   - line numbers in a gutter, and a pill with the line you are on while you scroll
   - highlights: select text, tap Highlight or Revisit; tap a highlight to remove it; "Marked only" shows just the
     marked lines with their headings; "My highlights" lists them across all pages
   - read aloud from where you are, with a player (pause, previous, next, speed)
   Include on a page: <script src="RELATIVE-PATH/assets/reader.js" defer></script>. scripts/proj.py check fails for a
   page under projects/ that has neither this nor <meta name="reader" content="off">.
   Optional hooks in a page:
     data-reader-root    the element holding the text (default <main>, else <body>)
     data-reader-tools   where the buttons go; several are allowed, each with data-media="(media query)", and the first
                         that matches is used; data-compact shows icons only; with none, the buttons float bottom right
     data-reader-bar     the sticky bar at the top; the reading line sits just below it
     data-ln-skip        a part left out of line numbers and read aloud
     data-line, data-span, data-total, data-label   lines the page numbered itself (the build guide); otherwise lines
                         are numbered here, per tab panel ([role=tabpanel]) or for the whole page
     window.readerReveal(el)   called when a highlight sits in a part the page has hidden (the guide's role filter)
   Highlights are kept in this browser and, with a GitHub token, synced to proj-all/highlights.json in the private
   MyNotes-highlights repo, using the token MyNotes already saved in this browser (same site, same storage). */
(function () {
  'use strict';
  if (window.HubReader) return;
  window.HubReader = {};
  var SCRIPT = document.currentScript;
  var BASE = ((SCRIPT && SCRIPT.src) || '').replace(/assets\/reader\.js(?:[?#].*)?$/, '');
  var CFG = { owner: 'kiaanwankhede', repo: 'MyNotes-highlights', path: 'proj-all/highlights.json' };
  var API = 'https://api.github.com/repos/' + CFG.owner + '/' + CFG.repo + '/contents/' + CFG.path;
  var LS_DATA = 'reader-hl-data', LS_TOK = 'notes-hl-token', LS_ONLY = 'reader-hl-only', LS_LN = 'reader-ln',
      LS_RATE = 'notes-ra-rate', LS_VOICE = 'notes-ra-voice';

  var CSS = `
:root{--rd-bg:var(--bg,var(--ground,#fbfbf9));--rd-surface:var(--surface,#fff);--rd-ink:var(--ink,#1c2430);--rd-muted:var(--muted,var(--ink-3,#5d6877));--rd-line:var(--line,var(--rule,#e3e6ea));--rd-accent:var(--accent,#0b6b8a);--rd-accent-soft:var(--accent-soft,#e1f1f6);--rd-mono:var(--font-mono,var(--mono,ui-monospace,Menlo,Consolas,monospace));--rd-hl:#ffe27a;--rd-flag:#ff8a80}
:root[data-theme="dark"]{--rd-hl:rgba(255,205,60,.34);--rd-flag:rgba(255,100,90,.42)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--rd-hl:rgba(255,205,60,.34);--rd-flag:rgba(255,100,90,.42)}}
.rd-ui[hidden],.rd-ui [hidden]{display:none!important}
mark.rd-hl{background:var(--rd-hl);color:inherit;border-radius:3px;padding:0;cursor:pointer;-webkit-box-decoration-break:clone;box-decoration-break:clone}
mark.rd-hl.flag{background:var(--rd-flag)}
mark.rd-hl.flash{outline:2px solid var(--rd-accent);outline-offset:1px}
.rd-hide{display:none!important}
.rd-tools{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.rd-btn{font:inherit;font-size:14px;font-weight:600;line-height:1.2;color:var(--rd-ink);background:var(--rd-surface);border:1px solid var(--rd-line);border-radius:999px;padding:6px 11px;min-height:34px;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:4px}
.rd-btn:hover{border-color:var(--rd-accent)}
.rd-btn:focus-visible,.rd-card :focus-visible{outline:2px solid var(--rd-accent);outline-offset:2px}
#rd-only.on{background:var(--rd-hl);border-color:transparent}
#rd-ra.on{background:var(--rd-accent);border-color:var(--rd-accent);color:var(--rd-surface)}
.rd-dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#9aa3ad;margin-left:3px}
.rd-dot.ok{background:#22a35a}.rd-dot.busy{background:#e0a020}.rd-dot.err{background:#d23a3a}
.rd-tools.compact{flex-wrap:nowrap}.rd-tools.compact .rd-lbl{display:none}
.rd-tools.rd-float{position:fixed;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:57;flex-wrap:nowrap;background:var(--rd-surface);border:1px solid var(--rd-line);border-radius:999px;padding:4px;box-shadow:0 4px 16px rgba(0,0,0,.18)}
.rd-tools.rd-float .rd-lbl{display:none}
body.rd-busy-bottom .rd-tools.rd-float{display:none}
[data-reader-root].rd-ln{position:relative;padding-left:56px}
.rd-ln .rd-gb::before,.rd-ln .rd-ga::after{content:attr(data-line);position:absolute;left:0;width:44px;height:auto;margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;transform:none;text-align:right;font-family:var(--rd-mono);font-size:11px;font-weight:500;font-style:normal;line-height:30px;line-height:1lh;letter-spacing:0;text-transform:none;color:var(--rd-muted);opacity:.6;white-space:nowrap;pointer-events:none;-webkit-user-select:none;user-select:none}
.rd-ln .rd-ga::after{left:var(--rd-left,0px);top:0}
.rd-ln .rd-gb.rd-gtab::before{margin-top:9px}
#rd-pill{position:fixed;right:14px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:55;font:500 12px/1 var(--rd-mono);color:var(--rd-ink);background:var(--rd-surface);border:1px solid var(--rd-line);border-radius:999px;padding:7px 11px;box-shadow:0 4px 14px rgba(0,0,0,.14);opacity:0;transition:opacity .35s;pointer-events:none}
#rd-pill.on{opacity:.92}
body.rd-has-float #rd-pill{bottom:calc(66px + env(safe-area-inset-bottom,0px))}
body.rd-reading #rd-pill{opacity:0}
.rd-bar{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:60;display:flex;gap:10px}
.rd-hlbtn{font:inherit;font-weight:600;font-size:16px;line-height:1.2;border:0;border-radius:999px;padding:12px 22px;box-shadow:0 6px 22px rgba(0,0,0,.28);cursor:pointer;color:var(--rd-surface);background:var(--rd-accent);white-space:nowrap}
.rd-hlbtn.flagbtn{background:#d8453f;color:#fff}.rd-hlbtn.rmbtn{background:#545f6b;color:#fff}
.rd-note{background:var(--rd-surface);border:1px solid var(--rd-line);border-radius:10px;padding:10px 14px;margin:0 0 1em;font-size:.95rem;color:var(--rd-ink)}
.rd-note button{font:inherit;font-size:.9rem;border:1px solid var(--rd-line);background:var(--rd-bg);color:var(--rd-ink);border-radius:8px;padding:4px 10px;margin-left:6px;cursor:pointer}
.rd-dlg{position:fixed;inset:0;z-index:80;background:rgba(0,0,0,.45);display:flex;align-items:flex-end;justify-content:center}
.rd-card{background:var(--rd-bg);color:var(--rd-ink);width:100%;max-width:560px;max-height:88vh;overflow-y:auto;border-radius:16px 16px 0 0;padding:16px 18px 24px;font-size:16px;line-height:1.5;text-align:left;box-sizing:border-box}
@media (min-width:700px){.rd-dlg{align-items:center}.rd-card{border-radius:16px}}
.rd-head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:6px}
.rd-stat{color:var(--rd-muted);margin:.3em 0 .8em;font-size:.95rem}
.rd-card .rd-lab{display:block;font-size:.9rem;color:var(--rd-muted);margin-top:.6em}
.rd-card input[type=password],.rd-card input[type=search],.rd-card select{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:8px 10px;margin:4px 0 8px;border:1px solid var(--rd-line);border-radius:8px;background:var(--rd-surface);color:var(--rd-ink)}
.rd-row{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.rd-card button,.rd-file{font:inherit;font-size:.9rem;line-height:1.3;border:1px solid var(--rd-line);background:var(--rd-surface);color:var(--rd-ink);border-radius:8px;padding:6px 12px;cursor:pointer}
.rd-card a{color:var(--rd-accent)}
.rd-help{margin:6px 0 10px;font-size:.92rem}.rd-help summary{cursor:pointer}.rd-help ol{padding-left:1.2em;margin:.4em 0}
.rd-check{display:flex;align-items:center;gap:8px;margin:.9em 0 .3em;font-size:.95rem;cursor:pointer}
.rd-check input{width:18px;height:18px;margin:0}
.rd-orph{display:flex;gap:10px;align-items:flex-start;justify-content:space-between;border-top:1px solid var(--rd-line);padding:8px 0}.rd-orph q{flex:1;font-size:.92rem}
.rd-ctl{display:flex;flex-wrap:wrap;gap:8px;margin:.4em 0}.rd-card .rd-ctl select{flex:1 1 170px;width:auto;margin:0}.rd-card .rd-ctl input{flex:2 1 170px;width:auto;margin:0}
.rd-pg{font-size:1rem;margin:1.1em 0 .3em}
.rd-item{border:1px solid var(--rd-line);border-left:4px solid #e0b400;border-radius:10px;background:var(--rd-surface);padding:8px 12px;margin:.6em 0}
.rd-item.flag{border-left-color:#d8453f}
.rd-item blockquote{margin:.2em 0 .5em;padding:0;border:0;background:none;color:var(--rd-ink);font-size:.95rem}
.rd-sec{font-size:.8rem;color:var(--rd-muted)}
.rd-tag{font-size:.8rem;font-weight:600;color:#d8453f}
.rd-acts{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.rd-acts a,.rd-acts button{font-size:.88rem}
#rd-player{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:58;display:flex;align-items:center;gap:2px;background:var(--rd-surface);border:1px solid var(--rd-line);border-radius:999px;padding:5px 6px;box-shadow:0 6px 22px rgba(0,0,0,.25);max-width:calc(100vw - 20px);box-sizing:border-box}
#rd-player button{flex:none;border:0;background:none;color:var(--rd-ink);width:40px;height:40px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;font-family:inherit;font-size:14px;font-weight:600;padding:0}
#rd-player button:hover{background:var(--rd-accent-soft)}
#rd-player #rd-play{background:var(--rd-accent);color:var(--rd-surface)}
#rd-info{font:500 12px var(--rd-mono);color:var(--rd-muted);padding:0 6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
[data-reader-root] .rd-now{background:var(--rd-accent-soft)!important;border-radius:6px;box-shadow:0 0 0 4px var(--rd-accent-soft)}
@media (max-width:760px){.rd-tools .rd-lbl{display:none}.rd-btn{padding:6px 10px}[data-reader-root].rd-ln{padding-left:38px}.rd-ln .rd-gb::before,.rd-ln .rd-ga::after{width:30px;font-size:10px}#rd-player button{width:38px;height:38px}}
@media (prefers-reduced-motion:reduce){#rd-pill{transition:none}}
`;

  function ls(k, v) {
    try {
      if (v === undefined) return localStorage.getItem(k);
      if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v);
    } catch (e) { /* storage blocked: the tools still work for this visit */ }
    return null;
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function shown(x) { return !!x && x.getClientRects().length > 0; }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  function arr(list) { return Array.prototype.slice.call(list); }

  /* The page's key: its path under the site root, e.g. "projects/jd-agent/design/". */
  function pageKey() {
    var here = location.href.replace(/[?#].*$/, '');
    var k = BASE && here.indexOf(BASE) === 0 ? here.slice(BASE.length) : location.pathname.replace(/^\//, '');
    try { k = decodeURIComponent(k); } catch (e) { /* keep as is */ }
    return k.replace(/(^|\/)index\.html$/, '$1');
  }
  function pageUrl(k) { return BASE + encodeURI(k) + (k === '' || /\/$/.test(k) ? 'index.html' : ''); }
  var PAGE = pageKey();

  function start() {
    var root = document.querySelector('[data-reader-root]') || document.querySelector('main') || document.body;
    root.setAttribute('data-reader-root', '');
    var style = el('style'); style.id = 'rd-style'; style.textContent = CSS; document.head.appendChild(style);
    var barEl = document.querySelector('[data-reader-bar]');
    function readingTop() { return barEl ? Math.max(0, barEl.getBoundingClientRect().bottom) : 0; }
    function readingY() { return readingTop() + 24; }

    /* ---------- line numbers ---------- */
    var LN = { on: ls(LS_LN) !== 'off', groups: [] };
    var NUM = 'h1,h2,h3,h4,h5,h6,p,li,pre,table,dt,dd,summary,figcaption';
    var NO_NUM = 'pre,table,svg,h1,h2,h3,h4,h5,h6,p,dt,dd,summary,figcaption,button,select,textarea,nav,script,style,template,[data-ln-skip],.rd-ui,[aria-hidden="true"]';
    function within(x, sel) { var a = x.parentElement && x.parentElement.closest(sel); return !!a && a !== root && root.contains(a); }
    function ownText(x) { for (var c = x.firstChild; c; c = c.nextSibling) if (c.nodeType === 3 && c.data.trim()) return true; return false; }
    function maxLine(g) {
      var m = 0;
      arr(g.querySelectorAll('[data-line]')).forEach(function (x) { m = Math.max(m, +x.getAttribute('data-line') + (+x.getAttribute('data-span') || 1) - 1); });
      return m;
    }
    function numberLines() {
      if (root.querySelector('[data-line]')) {          // the page numbered its own lines
        var own = arr(root.querySelectorAll('[data-total]'));
        if (!own.length) { root.setAttribute('data-total', maxLine(root)); own = [root]; }
        return own;
      }
      var groups = arr(root.querySelectorAll('[role="tabpanel"]'));
      if (!groups.length) groups = [root];
      groups.forEach(function (g, gi) {
        var n = 1;
        arr(g.querySelectorAll(NUM)).forEach(function (x) {
          if (within(x, NO_NUM)) return;
          if (x.tagName === 'LI' && x.firstElementChild && x.firstElementChild.tagName === 'P' && !ownText(x)) return;
          var t = x, span = 1;
          if (x.tagName === 'PRE') span = x.textContent.replace(/\n+$/, '').split('\n').length;
          if (x.tagName === 'TABLE') {
            span = x.querySelectorAll('tr').length || 1;
            var w = x.parentElement;
            if (w && w !== g && w.tagName === 'DIV' && w.children.length === 1) t = w;
          }
          t.setAttribute('data-line', n);
          if (span > 1) t.setAttribute('data-span', span);
          n += span;
        });
        g.setAttribute('data-total', n - 1);
        if (groups.length > 1 && !g.hasAttribute('data-label')) g.setAttribute('data-label', 'Tab ' + (gi + 1));
      });
      return groups;
    }
    /* How each line's number is drawn in the gutter: by ::before (rd-gb); by ::after (rd-ga) on a positioned line
       whose ::before the page uses (numbered steps), placed by gutterLayout; or not at all inside another positioned
       box. Lines in a right-hand column (two panels side by side) show no number, so numbers never overlap. Every
       line still counts, for the pill and read aloud. */
    var gutter = [];
    function pseudo(x, which) { var c = getComputedStyle(x, which).content; return !!c && c !== 'none' && c !== 'normal'; }
    function gutterInit() {
      var pos = new Map();
      function placed(x) { var v = pos.get(x); if (v === undefined) { v = getComputedStyle(x).position !== 'static'; pos.set(x, v); } return v; }
      gutter = [];
      arr(root.querySelectorAll('[data-line]')).forEach(function (x) {
        var inBox = false;
        for (var a = x.parentElement; !inBox && a && a !== root; a = a.parentElement) inBox = placed(a);
        var self = getComputedStyle(x).position, mode = '';
        if (!inBox && self === 'static' && !pseudo(x, '::before')) mode = 'b';
        else if (!inBox && self === 'relative' && !pseudo(x, '::after')) mode = 'a';
        if (!mode) return;
        if (mode === 'b' && (x.tagName === 'TABLE' || (x.firstElementChild && x.firstElementChild.tagName === 'TABLE' && x.children.length === 1))) x.classList.add('rd-gtab');
        x.classList.add(mode === 'b' ? 'rd-gb' : 'rd-ga');
        gutter.push({ x: x, mode: mode });
      });
    }
    function gutterLayout() {
      if (!LN.on || !gutter.length) return;
      var rr = root.getBoundingClientRect(), vis = [];
      gutter.forEach(function (g) {
        var r = g.x.getBoundingClientRect(); if (!r.width && !r.height) return;   // hidden now: placed when shown
        vis.push({ g: g, r: r, right: false });
      });
      vis.sort(function (a, b) { return a.r.top - b.r.top; });
      for (var i = 0; i < vis.length; i++) {             // side by side (not nested): the right-hand one shows no number
        var a = vis[i];
        for (var j = i + 1; j < vis.length && vis[j].r.top < a.r.bottom - 1; j++) {
          var b = vis[j];
          if (a.g.x.contains(b.g.x) || b.g.x.contains(a.g.x)) continue;
          if (b.r.left > a.r.left + 8) b.right = true; else if (a.r.left > b.r.left + 8) a.right = true;
        }
      }
      vis.forEach(function (v) {
        var g = v.g;
        g.x.classList.toggle(g.mode === 'b' ? 'rd-gb' : 'rd-ga', !v.right);
        if (g.mode === 'a' && !v.right) g.x.style.setProperty('--rd-left', (rr.left + root.clientLeft - v.r.left - g.x.clientLeft) + 'px');
      });
    }
    var layoutRaf = 0, layoutTimer = null;
    function relayout() { if (layoutRaf) return; layoutRaf = requestAnimationFrame(function () { layoutRaf = 0; gutterLayout(); }); }
    LN.groups = numberLines();
    gutterInit();
    window.addEventListener('resize', function () { clearTimeout(layoutTimer); layoutTimer = setTimeout(gutterLayout, 150); });
    root.addEventListener('toggle', relayout, true);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(relayout);

    var pill = el('div', 'rd-ui'); pill.id = 'rd-pill'; pill.setAttribute('aria-hidden', 'true'); document.body.appendChild(pill);
    var pillTimer = null, pillRaf = 0;
    function groupAt(y) {
      for (var i = 0; i < LN.groups.length; i++) {
        var g = LN.groups[i]; if (!shown(g)) continue;
        var r = g.getBoundingClientRect(); if (r.top <= y && r.bottom > y) return g;
      }
      return null;
    }
    function lineAt(g, y) {
      var els = g.querySelectorAll('[data-line]'), n = 0, last = null;
      for (var k = 0; k < els.length; k++) {
        var r = els[k].getBoundingClientRect(); if (!r.height) continue;
        if (r.top <= y) { last = els[k]; n = +last.getAttribute('data-line'); } else break;
      }
      if (last && last.hasAttribute('data-span')) {      // inside a code block or a table: the exact line or row
        var lb = last.getBoundingClientRect(), span = +last.getAttribute('data-span'), first = n;
        if (y < lb.bottom) {
          if (last.tagName === 'PRE') {
            var cs = getComputedStyle(last), lh = parseFloat(cs.lineHeight) || 20;
            n = first + Math.max(0, Math.floor((y - lb.top - (parseFloat(cs.paddingTop) || 0)) / lh));
          } else {
            arr(last.querySelectorAll('tr')).forEach(function (row, q) { if (row.getBoundingClientRect().top <= y) n = first + q; });
          }
          n = Math.min(n, first + span - 1);
        }
      }
      return n || 1;
    }
    function lnPill() {
      if (!LN.on || RA.on || !LN.groups.length) { pill.classList.remove('on'); return; }
      var y = readingY(), g = groupAt(y), total = g ? +g.getAttribute('data-total') : 0;
      if (!g || !total) { pill.classList.remove('on'); return; }
      var n = Math.min(lineAt(g, y), total), de = document.documentElement;
      if (window.pageYOffset > 0 && window.innerHeight + window.pageYOffset >= de.scrollHeight - 4 && g.getBoundingClientRect().bottom <= window.innerHeight) n = total;
      var lab = g.getAttribute('data-label');
      pill.textContent = (lab ? lab + ' · ' : '') + 'Line ' + n + ' of ' + total + ' · ' + Math.round(n * 100 / total) + '%';
      pill.classList.add('on');
      clearTimeout(pillTimer); pillTimer = setTimeout(function () { pill.classList.remove('on'); }, 1600);
    }
    window.addEventListener('scroll', function () {
      if (pillRaf) return;
      pillRaf = requestAnimationFrame(function () { pillRaf = 0; lnPill(); });
    }, { passive: true });

    /* ---------- buttons ---------- */
    var tools = el('div', 'rd-tools rd-ui');
    tools.innerHTML =
      '<button type="button" class="rd-btn" id="rd-only" aria-pressed="false" aria-label="Marked only">★<span class="rd-lbl"> Marked only</span></button>' +
      '<button type="button" class="rd-btn" id="rd-ra" aria-pressed="false" aria-label="Listen: read aloud from here" title="Read aloud from here" hidden>🔊<span class="rd-lbl"> Listen</span></button>' +
      '<button type="button" class="rd-btn" id="rd-set" aria-label="Highlights, sync and reading settings">⚙<span class="rd-dot"></span></button>';
    var btnOnly = tools.querySelector('#rd-only'), btnRa = tools.querySelector('#rd-ra'), btnSet = tools.querySelector('#rd-set');
    var slots = arr(document.querySelectorAll('[data-reader-tools]'));
    function placeTools() {
      var s = null;
      for (var i = 0; i < slots.length && !s; i++) {
        var m = slots[i].getAttribute('data-media');
        if (!m || window.matchMedia(m).matches) s = slots[i];
      }
      if (s) { if (tools.parentNode !== s) s.appendChild(tools); }
      else if (tools.parentNode !== document.body) document.body.appendChild(tools);
      tools.classList.toggle('compact', !!s && s.hasAttribute('data-compact'));
      tools.classList.toggle('rd-float', !s);
      document.body.classList.toggle('rd-has-float', !s);
    }
    slots.forEach(function (s) {
      var m = s.getAttribute('data-media'); if (!m) return;
      var q = window.matchMedia(m);
      if (q.addEventListener) q.addEventListener('change', placeTools); else if (q.addListener) q.addListener(placeTools);
    });
    placeTools();

    /* ---------- highlights: text index of the page ---------- */
    var SKIP = '.rd-ui,script,style,noscript,template,svg,nav,button,select,textarea,input,[aria-hidden="true"]';
    var store = loadStore(), idx = null, orphans = [], only = ls(LS_ONLY) === '1', focusId = null;
    var busy = false, again = false, timer = null, status = 'local', errMsg = '';
    function loadStore() { try { var d = JSON.parse(ls(LS_DATA)); if (d && d.items) return d; } catch (e) { /* empty */ } return { v: 1, items: {} }; }
    function saveStore() { store.items = merge(loadStore().items, store.items).items; ls(LS_DATA, JSON.stringify({ v: 1, items: store.items })); }
    function token() { return ls(LS_TOK) || ''; }
    function buildIndex() {
      var nodes = [], S = '';
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
        var p = n.parentElement; return (!p || p.closest(SKIP)) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
      while (w.nextNode()) { var n = w.currentNode; nodes.push({ n: n, s: S.length }); S += n.data; }
      idx = { S: S, nodes: nodes };
    }
    function offsetOf(node, off) {
      var i, e;
      if (node.nodeType === 3) { for (i = 0; i < idx.nodes.length; i++) { e = idx.nodes[i]; if (e.n === node) return e.s + off; } }
      var r = document.createRange(); r.setStart(node, off); r.collapse(true);
      for (i = 0; i < idx.nodes.length; i++) { e = idx.nodes[i]; if (r.comparePoint(e.n, 0) >= 0) return e.s; }
      return idx.S.length;
    }
    function sfx(a, b) { var n = 0; while (n < a.length && n < b.length && a[a.length - 1 - n] === b[b.length - 1 - n]) n++; return n; }
    function pfx(a, b) { var n = 0; while (n < a.length && n < b.length && a[n] === b[n]) n++; return n; }
    /* Re-find a highlight: its exact text, the copy whose surroundings match best; if the text was rewritten, the text
       between its old surroundings. */
    function locate(h) {
      var S = idx.S, t = h.text, hits = [], i = -1;
      while ((i = S.indexOf(t, i + 1)) >= 0) hits.push(i);
      if (hits.length) {
        var best = hits[0], bs = -1;
        hits.forEach(function (p) {
          var sc = sfx(h.pre || '', S.slice(Math.max(0, p - 40), p)) + pfx(h.post || '', S.slice(p + t.length, p + t.length + 40));
          if (sc > bs) { bs = sc; best = p; }
        });
        return [best, best + t.length];
      }
      var pt = (h.pre || '').slice(-24), qt = (h.post || '').slice(0, 24);
      if (pt.length >= 12 && qt.length >= 12) {
        var a = S.indexOf(pt);
        if (a >= 0) { var s0 = a + pt.length, b = S.indexOf(qt, s0); if (b >= 0 && b - s0 > 0 && b - s0 <= Math.max(t.length * 2, 60)) return [s0, b]; }
      }
      return null;
    }
    function wrap(a, b, id, kind) {
      idx.nodes.forEach(function (e) {
        var s = e.s, t = s + e.n.data.length; if (t <= a || s >= b) return;
        var from = Math.max(a, s) - s, to = Math.min(b, t) - s;
        if (!e.n.data.slice(from, to).trim()) return;
        var r = document.createRange(); r.setStart(e.n, from); r.setEnd(e.n, to);
        var m = document.createElement('mark'); m.className = kind === 'flag' ? 'rd-hl flag' : 'rd-hl'; m.setAttribute('data-id', id);
        r.surroundContents(m);
      });
    }
    function unwrapAll() {
      arr(root.querySelectorAll('mark.rd-hl')).forEach(function (m) {
        var p = m.parentNode; if (!p) return;
        while (m.firstChild) p.insertBefore(m.firstChild, m);
        p.removeChild(m); p.normalize();
      });
    }

    /* ---------- highlights: show them ---------- */
    function items() { return Object.keys(store.items).map(function (k) { return store.items[k]; }).filter(function (h) { return h && !h.del && h.text; }); }
    function mine() { return items().filter(function (h) { return h.page === PAGE; }); }
    function render() {
      unwrapAll();
      buildIndex(); orphans = [];
      var placed = [];
      mine().forEach(function (h) { var r = locate(h); if (r) placed.push({ h: h, a: r[0], b: r[1] }); else orphans.push(h); });
      placed.sort(function (x, y) { return y.a - x.a; });   // from the end backwards, so earlier offsets stay valid
      var floor = Infinity;
      placed.forEach(function (p) {
        if (p.b > floor) buildIndex();                      // overlaps one already wrapped
        wrap(p.a, p.b, p.h.id, p.h.kind); floor = Math.min(floor, p.a);
      });
      arr(root.querySelectorAll('mark.rd-hl')).forEach(function (m) { var id = 'hl-' + m.getAttribute('data-id'); if (!document.getElementById(id)) m.id = id; });
      banner(); applyMode(); updateUi(); focus();
    }
    function banner() {
      var old = document.getElementById('rd-banner'); if (old) old.remove();
      if (!orphans.length) return;
      var d = el('div', 'rd-ui rd-note'); d.id = 'rd-banner';
      d.appendChild(el('span', '', '⚠ ' + plural(orphans.length, 'highlight') + ' on this page could not be placed because the text changed.'));
      var b = el('button', '', 'Review'); b.type = 'button'; b.addEventListener('click', openPanel); d.appendChild(b);
      root.insertBefore(d, root.firstChild);
    }
    function reveal(x) {
      for (var a = x.parentElement; a; a = a.parentElement) {
        if (a.tagName === 'DETAILS' && !a.open) a.open = true;
        if (a.getAttribute && a.getAttribute('role') === 'tabpanel' && a.id && !shown(a)) {
          var t = document.querySelector('[role="tab"][aria-controls="' + (window.CSS && CSS.escape ? CSS.escape(a.id) : a.id) + '"]');
          if (t) t.click();
        }
      }
      if (!shown(x) && typeof window.readerReveal === 'function') { try { window.readerReveal(x); } catch (e) { /* page hook failed */ } }
    }
    function markOf(id) { return /^[a-z0-9_-]+$/i.test(id || '') ? root.querySelector('mark.rd-hl[data-id="' + id + '"]') : null; }
    function focus() {
      if (!focusId) return;
      var m = markOf(focusId); if (!m) return;
      focusId = null; reveal(m);
      setTimeout(function () {
        m.scrollIntoView({ block: 'center' });
        var all = arr(root.querySelectorAll('mark.rd-hl[data-id="' + m.getAttribute('data-id') + '"]'));
        all.forEach(function (x) { x.classList.add('flash'); });
        setTimeout(function () { all.forEach(function (x) { x.classList.remove('flash'); }); }, 2200);
      }, 60);
    }

    /* ---------- "Marked only": just the marked lines, with the headings above them ---------- */
    function groupOf(x) { return x.closest('[role="tabpanel"]') || root; }
    function applyMode() {
      root.classList.toggle('rd-onlymode', only);
      arr(root.querySelectorAll('.rd-hide')).forEach(function (e) { e.classList.remove('rd-hide'); });
      arr(root.querySelectorAll('.rd-none')).forEach(function (e) { e.remove(); });
      if (!only) { relayout(); return; }
      var keeps = [];
      arr(root.querySelectorAll('mark.rd-hl')).forEach(function (m) {
        var k = m.closest('li,p,tr,pre,h1,h2,h3,h4,h5,h6,summary,dt,dd,figcaption,blockquote');
        if (!k || !root.contains(k)) k = m.parentElement;
        if (keeps.indexOf(k) < 0) keeps.push(k);
      });
      var full = new Set(), anc = new Set();
      var heads = arr(root.querySelectorAll('h1,h2,h3,h4,h5,h6')).filter(function (h) { return !h.closest('.rd-ui'); });
      function up(x) { for (var a = x.parentElement; a && a !== root; a = a.parentElement) anc.add(a); }
      keeps.forEach(function (k) {
        full.add(k);
        for (var x = k.parentElement; x && x !== root; x = x.parentElement) {
          anc.add(x);
          if (x.tagName === 'DETAILS') { x.open = true; var s = x.querySelector(':scope>summary'); if (s) full.add(s); }
          if (x.tagName === 'TABLE') { var hd = x.querySelector('thead tr') || x.querySelector('tr'); if (hd) full.add(hd); }
        }
        var lvl = 7, g = groupOf(k);
        for (var i = heads.length - 1; i >= 0 && lvl > 1; i--) {
          var h = heads[i];
          if (h === k || !(h.compareDocumentPosition(k) & Node.DOCUMENT_POSITION_FOLLOWING)) continue;
          var hl = +h.tagName.charAt(1);
          if (hl < lvl && groupOf(h) === g) { lvl = hl; full.add(h); up(h); }
        }
      });
      var tps = arr(root.querySelectorAll('[role="tabpanel"]')), gs = tps.length ? tps : [root];
      gs.forEach(function (g) {
        if (g !== root) anc.add(g);
        if (keeps.some(function (k) { return g.contains(k); })) return;
        g.insertBefore(el('p', 'rd-ui rd-note rd-none', tps.length ? 'No highlights in this tab.' : 'No highlights on this page.'), g.firstChild);
      });
      arr(root.querySelectorAll('*')).forEach(function (e) {
        if (anc.has(e) || e.closest('.rd-ui')) return;
        for (var x = e; x && x !== root; x = x.parentElement) if (full.has(x)) return;
        e.classList.add('rd-hide');
      });
      relayout();
    }

    /* ---------- create / remove ---------- */
    function secOf(r) {
      var hs = root.querySelectorAll('h1,h2,h3,h4'), last = null;
      for (var i = 0; i < hs.length; i++) {
        if (hs[i].closest('.rd-ui')) continue;
        if (r.comparePoint(hs[i], 0) < 0) last = hs[i]; else break;
      }
      return last ? last.textContent.replace(/\s+/g, ' ').trim().slice(0, 100) : '';
    }
    function readSelection() {
      var sel = window.getSelection(); if (!sel || sel.isCollapsed || !sel.rangeCount) return null;
      var r = sel.getRangeAt(0);
      if (!root.contains(r.startContainer) || !root.contains(r.endContainer)) return null;
      var sc = r.startContainer.nodeType === 1 ? r.startContainer : r.startContainer.parentElement;
      var ec = r.endContainer.nodeType === 1 ? r.endContainer : r.endContainer.parentElement;
      if ((sc && sc.closest(SKIP)) || (ec && ec.closest(SKIP))) return null;
      buildIndex();
      var a = offsetOf(r.startContainer, r.startOffset), b = offsetOf(r.endContainer, r.endOffset);
      if (b <= a) return null;
      var S = idx.S, t = S.slice(a, b), lead = t.length - t.replace(/^\s+/, '').length;
      a += lead; t = t.trim(); b = a + t.length;
      if (t.length < 2 || t.length > 2000) return null;
      return { text: t, pre: S.slice(Math.max(0, a - 40), a), post: S.slice(b, b + 40), sec: secOf(r) };
    }
    function newId() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
    function pageTitle() { var h = document.querySelector('h1'); return String(document.title || (h && h.textContent) || PAGE).replace(/\s+/g, ' ').trim().slice(0, 120); }
    function add(o, kind) {
      var id = newId();
      store.items[id] = { id: id, page: PAGE, title: pageTitle(), sec: o.sec, text: o.text, pre: o.pre, post: o.post, kind: kind === 'flag' ? 'flag' : 'hl', u: Date.now() };
      saveStore(); render(); schedule();
    }
    function removeId(id) {
      var h = store.items[id]; if (!h) return;
      store.items[id] = { id: id, del: 1, page: h.page, u: Date.now() };
      saveStore(); render(); schedule();
    }

    /* ---------- bottom bar: Highlight / Revisit / Remove ---------- */
    var pending = null, barMode = null, removeIds = [], barTouch = false, barTimer = null, selTimer = null;
    var bar = el('div', 'rd-bar rd-ui'); bar.hidden = true;
    var btnHl = el('button', 'rd-hlbtn', '✎ Highlight'), btnFlag = el('button', 'rd-hlbtn flagbtn', '🔴 Revisit'), btnRm = el('button', 'rd-hlbtn rmbtn', '✕ Remove mark');
    [btnHl, btnFlag, btnRm].forEach(function (b) { b.type = 'button'; bar.appendChild(b); });
    document.body.appendChild(bar);
    function bottomBusy() { document.body.classList.toggle('rd-busy-bottom', !bar.hidden || RA.on); }
    function showBar(mode) {
      barMode = mode;
      btnHl.hidden = mode !== 'add'; btnFlag.hidden = mode !== 'add'; btnRm.hidden = mode !== 'rm';
      if (mode === 'rm') { btnRm.textContent = '✕ Remove ' + (removeIds.length > 1 ? 'marks' : 'mark'); clearTimeout(barTimer); barTimer = setTimeout(hideBar, 7000); }
      bar.hidden = false; bottomBusy();
    }
    function hideBar() { bar.hidden = true; barMode = null; pending = null; removeIds = []; clearTimeout(barTimer); bottomBusy(); }
    bar.addEventListener('pointerdown', function (e) { barTouch = true; e.preventDefault(); setTimeout(function () { barTouch = false; }, 600); });
    bar.addEventListener('mousedown', function (e) { e.preventDefault(); });
    function doAdd(kind) { if (pending) { add(pending, kind); var s = window.getSelection(); if (s) s.removeAllRanges(); } hideBar(); }
    btnHl.addEventListener('click', function () { doAdd('hl'); });
    btnFlag.addEventListener('click', function () { doAdd('flag'); });
    btnRm.addEventListener('click', function () { removeIds.slice().forEach(removeId); hideBar(); });
    document.addEventListener('selectionchange', function () {
      clearTimeout(selTimer);
      selTimer = setTimeout(function () {
        if (barTouch) return;
        var sel = window.getSelection();
        if (sel && !sel.isCollapsed && sel.rangeCount && root.contains(sel.anchorNode) && root.contains(sel.focusNode)) {
          var r = sel.getRangeAt(0), hit = [];
          arr(root.querySelectorAll('mark.rd-hl')).forEach(function (m) {
            if (r.intersectsNode(m)) { var id = m.getAttribute('data-id'); if (hit.indexOf(id) < 0) hit.push(id); }
          });
          if (hit.length) { removeIds = hit; showBar('rm'); return; }
        }
        var o = readSelection();
        if (o) { pending = o; showBar('add'); }
        else if (barMode === 'add') hideBar();
      }, 140);
    });
    root.addEventListener('click', function (e) {
      var m = e.target.closest && e.target.closest('mark.rd-hl'), s = window.getSelection();
      if (!m || (s && !s.isCollapsed)) { if (barMode === 'rm') hideBar(); return; }
      removeIds = [];
      for (var x = m; x && x !== root; x = x.parentElement) if (x.tagName === 'MARK' && x.getAttribute('data-id')) removeIds.push(x.getAttribute('data-id'));
      if (removeIds.length) showBar('rm');
    });

    /* ---------- button states ---------- */
    function updateUi() {
      btnOnly.setAttribute('aria-pressed', only ? 'true' : 'false');
      btnOnly.classList.toggle('on', only);
      var n = mine().length;
      btnOnly.title = (only ? 'Showing marked lines only. ' : 'Show marked lines only. ') + (n ? plural(n, 'highlight') + ' on this page.' : 'No highlights on this page yet.');
      btnSet.querySelector('.rd-dot').className = 'rd-dot ' + status;
      btnSet.title = 'Highlights and sync: ' + statusText();
    }
    btnOnly.addEventListener('click', function () {
      only = !only; ls(LS_ONLY, only ? '1' : '0');
      applyMode(); updateUi();
      if (only) window.scrollTo(0, 0);
    });
    btnSet.addEventListener('click', openPanel);

    /* ---------- sync with the private repo ---------- */
    function b64e(s) { var b = new TextEncoder().encode(s), r = ''; for (var i = 0; i < b.length; i += 8192) r += String.fromCharCode.apply(null, b.subarray(i, i + 8192)); return btoa(r); }
    function b64d(s) { var r = atob(s.replace(/\s/g, '')), b = new Uint8Array(r.length); for (var i = 0; i < r.length; i++) b[i] = r.charCodeAt(i); return new TextDecoder().decode(b); }
    function gh(method, body) {
      return fetch(API, { method: method, cache: 'no-store', body: body ? JSON.stringify(body) : undefined,
        headers: { 'Accept': 'application/vnd.github+json', 'Authorization': 'Bearer ' + token(), 'X-GitHub-Api-Version': '2022-11-28' } });
    }
    function merge(a, b) {
      var out = {}, localChanged = false, remoteChanged = false, ids = {};
      Object.keys(a).forEach(function (k) { ids[k] = 1; }); Object.keys(b).forEach(function (k) { ids[k] = 1; });
      Object.keys(ids).forEach(function (k) {
        var x = a[k], y = b[k], c = !x ? y : !y ? x : (y.u > x.u ? y : x);
        out[k] = c;
        if (!x || x.u !== c.u) localChanged = true;
        if (!y || y.u !== c.u) remoteChanged = true;
      });
      return { items: out, local: localChanged, remote: remoteChanged };
    }
    function statusText() {
      if (status === 'ok') return 'Synced ✓';
      if (status === 'busy') return 'Syncing…';
      if (status === 'err') return 'Sync problem: ' + errMsg;
      return token() ? 'Offline: saved on this device, syncs when back online.' : 'Saved on this device only. Add the token to sync across devices.';
    }
    function setStatus(s) { status = s; updateUi(); var e = document.getElementById('rd-status'); if (e) e.textContent = statusText(); }
    function schedule() { if (!token()) return; clearTimeout(timer); timer = setTimeout(sync, 1200); }
    function sync() {
      if (!token()) { setStatus('local'); return Promise.resolve(); }
      if (busy) { again = true; return Promise.resolve(); }
      busy = true; setStatus('busy');
      return attempt(0).then(function () { setStatus('ok'); })
        .catch(function (e) { errMsg = String((e && e.message) || e); setStatus(navigator.onLine === false ? 'local' : 'err'); })
        .then(function () { busy = false; if (again) { again = false; schedule(); } });
    }
    function attempt(n) {
      return gh('GET').then(function (r) {
        if (r.status === 404) return { items: {}, sha: null };
        if (r.status === 401 || r.status === 403) throw new Error('GitHub rejected the token (' + r.status + '). It needs Contents read and write on ' + CFG.repo + '.');
        if (!r.ok) throw new Error('GitHub error ' + r.status);
        return r.json().then(function (j) { var d = {}; try { d = JSON.parse(b64d(j.content)); } catch (e) { /* empty file */ } return { items: d.items || {}, sha: j.sha }; });
      }).then(function (rem) {
        var mi = merge(store.items, rem.items);
        if (mi.local) { store.items = mi.items; saveStore(); render(); }
        if (!mi.remote && rem.sha) return;
        var body = { message: 'Update PROJ_ALL highlights', content: b64e(JSON.stringify({ v: 1, items: mi.items })) };
        if (rem.sha) body.sha = rem.sha;
        return gh('PUT', body).then(function (r) {
          if (r.status === 409 || r.status === 422) { if (n < 2) return attempt(n + 1); throw new Error('Conflict, will retry'); }
          if (r.status === 404) throw new Error('Repository ' + CFG.repo + ' not found, or the token has no access to it.');
          if (r.status === 401 || r.status === 403) throw new Error('GitHub rejected the token (' + r.status + '). It needs Contents read and write on ' + CFG.repo + '.');
          if (!r.ok) throw new Error('GitHub error ' + r.status);
        });
      });
    }
    setInterval(function () { if (!document.hidden) sync(); }, 15000);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) sync(); });
    window.addEventListener('online', sync);
    window.addEventListener('focus', sync);
    window.addEventListener('storage', function (e) {     // another tab of this site changed them
      if (e.key === LS_TOK) { sync(); return; }
      if (e.key !== LS_DATA) return;
      var m = merge(store.items, loadStore().items);
      if (m.local) { store.items = m.items; render(); }
    });

    /* ---------- settings panel ---------- */
    var panel = el('div', 'rd-dlg rd-ui'); panel.id = 'rd-panel'; panel.hidden = true;
    panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-modal', 'true'); panel.setAttribute('aria-label', 'Highlights and sync');
    panel.innerHTML =
      '<div class="rd-card"><div class="rd-head"><strong>Highlights &amp; sync</strong><button type="button" data-close aria-label="Close">✕</button></div>' +
      '<p id="rd-status" class="rd-stat"></p>' +
      '<label class="rd-lab" for="rd-token">GitHub token (stays in this browser; MyNotes uses the same one)</label>' +
      '<input id="rd-token" type="password" autocomplete="off" placeholder="github_pat_…">' +
      '<div class="rd-row"><button type="button" id="rd-save">Save &amp; sync</button><button type="button" id="rd-now">Sync now</button><button type="button" id="rd-forget">Disconnect</button></div>' +
      '<details class="rd-help"><summary>How to get a token</summary><ol>' +
      '<li>GitHub → Settings → Developer settings → Fine-grained tokens → Generate new token.</li>' +
      '<li>Repository access: only <code>' + CFG.repo + '</code>. Permissions → Contents: Read and write.</li>' +
      '<li>Paste it here or in MyNotes, once per browser.</li></ol></details>' +
      '<label class="rd-check"><input type="checkbox" id="rd-lnchk"> Show line numbers</label>' +
      '<div id="rd-voicebox" hidden><label class="rd-lab" for="rd-voice">Read-aloud voice</label><select id="rd-voice"></select></div>' +
      '<div class="rd-row"><button type="button" id="rd-all">★ My highlights</button><button type="button" id="rd-exp">Export</button>' +
      '<label class="rd-file">Import<input type="file" id="rd-imp" accept="application/json" hidden></label></div>' +
      '<div id="rd-orph"></div></div>';
    document.body.appendChild(panel);
    var tokIn = panel.querySelector('#rd-token'), lnBox = panel.querySelector('#rd-lnchk');
    function openPanel() {
      tokIn.value = token() ? '••••••••••••' : '';
      panel.querySelector('#rd-status').textContent = statusText();
      lnBox.checked = LN.on;
      panel.querySelector('.rd-check').hidden = !LN.groups.length;
      fillVoices();
      var box = panel.querySelector('#rd-orph'); box.innerHTML = '';
      if (orphans.length) {
        box.appendChild(el('p', 'rd-stat', 'Needs attention on this page (' + orphans.length + '): the text changed, so these could not be placed.'));
        orphans.forEach(function (o) {
          var row = el('div', 'rd-orph'), q = el('q', '', o.text.length > 160 ? o.text.slice(0, 160) + '…' : o.text), b = el('button', '', 'Remove');
          b.type = 'button'; b.addEventListener('click', function () { removeId(o.id); openPanel(); });
          row.appendChild(q); row.appendChild(b); box.appendChild(row);
        });
      }
      panel.hidden = false;
    }
    function closePanel() { panel.hidden = true; }
    panel.querySelector('[data-close]').addEventListener('click', closePanel);
    panel.addEventListener('click', function (e) { if (e.target === panel) closePanel(); });
    panel.querySelector('#rd-save').addEventListener('click', function () {
      var v = tokIn.value.trim();
      if (v && v.indexOf('•') < 0) ls(LS_TOK, v);
      tokIn.value = token() ? '••••••••••••' : '';
      sync();
    });
    panel.querySelector('#rd-now').addEventListener('click', function () { sync(); });
    panel.querySelector('#rd-forget').addEventListener('click', function () {
      if (token() && !window.confirm('Remove the token from this browser? MyNotes uses the same one, so it stops syncing here too.')) return;
      ls(LS_TOK, null); tokIn.value = ''; setStatus('local');
    });
    lnBox.addEventListener('change', function () { setLn(lnBox.checked); });
    panel.querySelector('#rd-all').addEventListener('click', function () { closePanel(); openList(); });
    panel.querySelector('#rd-exp').addEventListener('click', function () {
      var a = el('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify({ v: 1, items: store.items }, null, 1)], { type: 'application/json' }));
      a.download = 'proj-all-highlights.json'; document.body.appendChild(a); a.click(); a.remove();
    });
    panel.querySelector('#rd-imp').addEventListener('change', function (e) {
      var f = e.target.files[0]; if (!f) return;
      var rd = new FileReader();
      rd.onload = function () {
        try {
          var d = JSON.parse(rd.result);
          if (!d || typeof d.items !== 'object') throw new Error('no items');
          store.items = merge(store.items, d.items).items; saveStore(); render(); schedule(); openPanel();
        } catch (x) { window.alert('That file is not a highlights export.'); }
      };
      rd.readAsText(f); e.target.value = '';
    });
    function setLn(on) {
      LN.on = on; ls(LS_LN, on ? 'on' : 'off');
      root.classList.toggle('rd-ln', on && LN.groups.length > 0);
      lnBox.checked = on; gutterLayout(); lnPill();
    }

    /* ---------- "My highlights": every page's, in one list ---------- */
    var list = el('div', 'rd-dlg rd-ui'); list.id = 'rd-list'; list.hidden = true;
    list.setAttribute('role', 'dialog'); list.setAttribute('aria-modal', 'true'); list.setAttribute('aria-label', 'My highlights');
    list.innerHTML =
      '<div class="rd-card"><div class="rd-head"><strong>★ My highlights</strong><button type="button" data-close aria-label="Close">✕</button></div>' +
      '<div class="rd-ctl"><select id="rd-fpage" aria-label="Page"></select><input id="rd-ftext" type="search" placeholder="Search" aria-label="Search highlights"><button type="button" id="rd-copy">Copy all</button></div>' +
      '<p id="rd-count" class="rd-stat"></p><div id="rd-items"></div></div>';
    document.body.appendChild(list);
    var fSel = list.querySelector('#rd-fpage'), fIn = list.querySelector('#rd-ftext'), fBox = list.querySelector('#rd-items'), fCount = list.querySelector('#rd-count');
    var fPage = null, fText = '';
    function pagesOf(all) {
      var pages = {};
      all.forEach(function (h) {
        var p = pages[h.page] || (pages[h.page] = { key: h.page, title: h.title || h.page, u: 0 });
        if ((h.u || 0) >= p.u) { p.u = h.u || 0; p.title = h.title || h.page; }
      });
      return Object.keys(pages).map(function (k) { return pages[k]; })
        .sort(function (a, b) { return (a.key === PAGE ? -1 : b.key === PAGE ? 1 : 0) || b.u - a.u; });
    }
    function where(h) {                                   // "Tab 2 · line 41 · Section" for this page's marks
      var parts = [], m = h.page === PAGE && markOf(h.id);
      if (m) {
        var b = m.closest('[data-line]'), g = m.closest('[data-total]');
        if (g && g.getAttribute('data-label')) parts.push(g.getAttribute('data-label'));
        if (b) parts.push('line ' + b.getAttribute('data-line'));
      } else if (h.page === PAGE) parts.push('not placed: the text changed');
      if (h.sec) parts.push(h.sec);
      return parts.join(' · ');
    }
    function visible() {
      var q = fText.trim().toLowerCase();
      return items().filter(function (h) {
        return (!fPage || h.page === fPage) && (!q || h.text.toLowerCase().indexOf(q) >= 0 || (h.sec || '').toLowerCase().indexOf(q) >= 0);
      });
    }
    function ordered(hs) {
      var order = {};
      arr(root.querySelectorAll('mark.rd-hl')).forEach(function (m, i) { var id = m.getAttribute('data-id'); if (!(id in order)) order[id] = i; });
      return hs.slice().sort(function (a, b) {
        var x = a.page === PAGE && a.id in order ? order[a.id] : 1e9, y = b.page === PAGE && b.id in order ? order[b.id] : 1e9;
        return x - y || (a.u || 0) - (b.u || 0);
      });
    }
    function paintList() {
      var all = items(), vis = visible(), pages = pagesOf(all);
      fBox.innerHTML = '';
      fCount.textContent = vis.length ? plural(vis.length, 'highlight') + (vis.length !== all.length ? ' (of ' + all.length + ')' : '') : '';
      if (!all.length) { fBox.appendChild(el('p', 'rd-stat', 'No highlights yet. Select text on any page and tap Highlight.')); return; }
      if (!vis.length) { fBox.appendChild(el('p', 'rd-stat', 'No highlights match.')); return; }
      pages.forEach(function (p) {
        var hs = ordered(vis.filter(function (h) { return h.page === p.key; })); if (!hs.length) return;
        var hd = el('h3', 'rd-pg'), a = el('a', '', p.title + (p.key === PAGE ? ' (this page)' : ''));
        a.href = pageUrl(p.key); hd.appendChild(a); fBox.appendChild(hd);
        hs.forEach(function (h) {
          var row = el('div', 'rd-item' + (h.kind === 'flag' ? ' flag' : '')), w = where(h), acts = el('div', 'rd-acts');
          if (w) row.appendChild(el('div', 'rd-sec', w));
          row.appendChild(el('blockquote', '', h.text));
          if (h.page === PAGE) {
            var sh = el('button', '', 'Show'); sh.type = 'button';
            sh.disabled = !markOf(h.id);
            sh.addEventListener('click', function () { closeList(); focusId = h.id; focus(); });
            acts.appendChild(sh);
          } else {
            var op = el('a', '', 'Open'); op.href = pageUrl(h.page) + '#hl-' + h.id; acts.appendChild(op);
          }
          var rm = el('button', '', 'Remove'); rm.type = 'button';
          rm.addEventListener('click', function () { removeId(h.id); paintList(); });
          acts.appendChild(rm);
          if (h.kind === 'flag') acts.appendChild(el('span', 'rd-tag', '🔴 To revisit'));
          row.appendChild(acts); fBox.appendChild(row);
        });
      });
    }
    function openList() {
      var pages = pagesOf(items());
      if (fPage === null) fPage = mine().length ? PAGE : '';
      fSel.innerHTML = '';
      fSel.appendChild(new Option('All pages', ''));
      pages.forEach(function (p) { fSel.appendChild(new Option(p.title + (p.key === PAGE ? ' (this page)' : ''), p.key)); });
      if (fPage && !pages.some(function (p) { return p.key === fPage; })) fPage = '';
      fSel.value = fPage; fIn.value = fText;
      paintList(); list.hidden = false;
    }
    function closeList() { list.hidden = true; }
    list.querySelector('[data-close]').addEventListener('click', closeList);
    list.addEventListener('click', function (e) { if (e.target === list) closeList(); });
    fSel.addEventListener('change', function () { fPage = fSel.value; paintList(); });
    fIn.addEventListener('input', function () { fText = fIn.value; paintList(); });
    list.querySelector('#rd-copy').addEventListener('click', function () {
      var vis = visible(), out = [], cp = this;
      pagesOf(items()).forEach(function (p) {
        var hs = ordered(vis.filter(function (h) { return h.page === p.key; })); if (!hs.length) return;
        out.push('## ' + p.title); var last = null;
        hs.forEach(function (h) {
          if ((h.sec || '') !== last) { last = h.sec || ''; if (last) out.push('### ' + last); }
          out.push('- ' + (h.kind === 'flag' ? '🔴 ' : '') + h.text.replace(/\s+/g, ' '));
        });
        out.push('');
      });
      var txt = out.join('\n').trim() + '\n';
      function done() { cp.textContent = 'Copied ✓'; setTimeout(function () { cp.textContent = 'Copy all'; }, 1800); }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { /* clipboard blocked */ });
      else { var ta = el('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) { /* no copy */ } ta.remove(); }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closePanel(); closeList(); } });

    /* ---------- read aloud ---------- */
    /* The browser's own speech (no account; the voices come from the device). Reads the numbered lines in order from
       where you are, skips code and diagrams, reads tables row by row, and in "Marked only" reads only what is shown. */
    var RA = { on: false, playing: false, i: 0, els: [], tok: 0, rate: 1, voice: '', lock: null };
    var RA_OK = ('speechSynthesis' in window) && ('SpeechSynthesisUtterance' in window), RA_RATES = [0.8, 1, 1.2, 1.4, 1.7, 2];
    var PLAY = '<svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M6 4l11 6-11 6z"/></svg>';
    var PAUSE = '<svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M5 4h3.5v12H5zM11.5 4H15v12h-3.5z"/></svg>';
    RA.rate = parseFloat(ls(LS_RATE)) || 1; if (RA_RATES.indexOf(RA.rate) < 0) RA.rate = 1;
    RA.voice = ls(LS_VOICE) || '';
    var player = el('div', 'rd-ui'); player.id = 'rd-player'; player.hidden = true;
    player.setAttribute('role', 'group'); player.setAttribute('aria-label', 'Read aloud');
    player.innerHTML =
      '<button type="button" id="rd-prev" aria-label="Previous line"><svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M4 4h2v12H4zM17 4v12L8 10z"/></svg></button>' +
      '<button type="button" id="rd-play" aria-label="Pause"></button>' +
      '<button type="button" id="rd-next" aria-label="Next line"><svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M14 4h2v12h-2zM3 4v12l9-6z"/></svg></button>' +
      '<button type="button" id="rd-rate" aria-label="Reading speed">1×</button><span id="rd-info"></span>' +
      '<button type="button" id="rd-close" aria-label="Stop reading"><svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15"/></svg></button>';
    document.body.appendChild(player);
    var rPlay = player.querySelector('#rd-play'), rRate = player.querySelector('#rd-rate'), rInfo = player.querySelector('#rd-info');
    function raClean(t) {
      return t.replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{25A0}-\u{25FF}\u{FE0F}\u{200D}]/gu, '')
        .replace(/[‐‑]/g, '-').replace(/→/g, ' to ').replace(/\s·\s/g, ', ').replace(/\s+/g, ' ').trim();
    }
    function raText(x) {
      var tag = x.tagName;
      if (tag === 'PRE') return 'Code example, skipped.';
      var tb = tag === 'TABLE' ? x : (x.children.length === 1 && x.firstElementChild.tagName === 'TABLE' ? x.firstElementChild : null);
      if (tb) {
        var rows = arr(tb.querySelectorAll('tr')).filter(shown); if (!rows.length) return '';
        var hr = tb.querySelector('thead tr') || rows[0];
        var head = arr(hr.children).map(function (c) { return c.textContent.trim(); });
        return 'Table. ' + rows.filter(function (r) { return r !== hr; }).map(function (r) {
          return arr(r.children).map(function (c, k) { return (head[k] ? head[k] + ': ' : '') + c.textContent.trim(); }).join('; ');
        }).join('. ');
      }
      var c = x.cloneNode(true);   // the line's own words: nested lines are read on their own
      arr(c.querySelectorAll('ul,ol,pre,table,details,svg,figure,[data-line],.rd-ui,script,style')).forEach(function (r) { if (r.parentNode) r.parentNode.removeChild(r); });
      return c.textContent;
    }
    function raSplit(t, rx) { var p = t.split(rx), s = []; for (var i = 0; i < p.length; i += 2) s.push(p[i] + (p[i + 1] || '')); return s; }
    function raChunks(t) {   // short pieces at sentence ends: some browsers stop a long text after ~15 s
      var out = [], cur = '', parts = [];
      raSplit(t, /([.!?;:]\s+)/).forEach(function (s) { if (s.length > 240) parts = parts.concat(raSplit(s, /(,\s+)/)); else parts.push(s); });
      parts.forEach(function (s) { if (cur && (cur + s).length > 220) { out.push(cur); cur = ''; } cur += s; });
      if (cur.trim()) out.push(cur);
      return out;
    }
    function raVoice() { if (!RA.voice) return null; return speechSynthesis.getVoices().filter(function (v) { return v.name === RA.voice; })[0] || null; }
    function raMark(x) {
      var o = root.querySelector('.rd-now'); if (o) o.classList.remove('rd-now');
      if (!x) return;
      x.classList.add('rd-now');
      var r = x.getBoundingClientRect(), top = readingTop();
      if (r.top < top + 10 || r.top > window.innerHeight - 140) x.scrollIntoView({ block: 'center', behavior: 'smooth' });
    }
    function raStartIndex() {
      var y = readingY(), k = -1, first = -1;
      for (var i = 0; i < RA.els.length; i++) {
        var b = RA.els[i].getBoundingClientRect(); if (!b.height) continue;
        if (first < 0) first = i;
        if (b.top <= y) k = i; else break;
      }
      return k >= 0 ? k : Math.max(first, 0);
    }
    function raSpeak() {
      var tok = ++RA.tok, was = speechSynthesis.speaking || speechSynthesis.pending;
      speechSynthesis.cancel();
      while (RA.i < RA.els.length && !shown(RA.els[RA.i])) RA.i++;
      if (RA.i >= RA.els.length) { raStop(); return; }
      var x = RA.els[RA.i]; raMark(x); raUi();
      if (x.tagName === 'SUMMARY' && x.parentElement && x.parentElement.tagName === 'DETAILS') x.parentElement.open = true;
      var chunks = raChunks(raClean(raText(x))), v = raVoice();
      if (!chunks.length) { RA.i++; setTimeout(function () { if (tok === RA.tok && RA.playing) raSpeak(); }, 0); return; }
      function go() {
        if (tok !== RA.tok) return;
        chunks.forEach(function (t, k) {
          var u = new SpeechSynthesisUtterance(t); u.rate = RA.rate;
          if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
          if (k === chunks.length - 1) u.onend = function () { if (tok === RA.tok && RA.playing) { RA.i++; raSpeak(); } };
          u.onerror = function (e) { if (tok !== RA.tok || e.error === 'interrupted' || e.error === 'canceled') return; RA.i++; raSpeak(); };
          speechSynthesis.speak(u);
        });
      }
      if (was) setTimeout(go, 80); else go();   // Chrome can drop speech started straight after cancel
    }
    function raStart() {
      if (!RA_OK) return;
      RA.els = arr(root.querySelectorAll('[data-line]')); if (!RA.els.length) return;
      RA.i = raStartIndex(); RA.on = true; RA.playing = true; raWake(true); raSpeak();
    }
    function raPause() { RA.playing = false; RA.tok++; speechSynthesis.cancel(); raWake(false); raUi(); }
    function raResume() { RA.playing = true; raWake(true); raSpeak(); }
    function raStep(d) {
      var i = RA.i + d; while (i >= 0 && i < RA.els.length && !shown(RA.els[i])) i += d;
      if (i < 0 || i >= RA.els.length) return;
      RA.i = i;
      if (RA.playing) raSpeak(); else { RA.tok++; speechSynthesis.cancel(); raMark(RA.els[i]); raUi(); }
    }
    function raStop() { RA.on = false; RA.playing = false; RA.tok++; if (RA_OK) speechSynthesis.cancel(); raMark(null); raWake(false); raUi(); }
    function raWake(on) {
      try {
        if (on && navigator.wakeLock && !RA.lock) {
          RA.lock = true;
          navigator.wakeLock.request('screen').then(function (l) { if (RA.playing) RA.lock = l; else { l.release(); RA.lock = null; } }).catch(function () { RA.lock = null; });
        } else if (!on && RA.lock) { if (RA.lock.release) RA.lock.release().catch(function () { /* already released */ }); RA.lock = null; }
      } catch (e) { RA.lock = null; }
    }
    function raUi() {
      btnRa.hidden = !RA_OK || !LN.groups.length;
      btnRa.classList.toggle('on', RA.on); btnRa.setAttribute('aria-pressed', RA.on ? 'true' : 'false');
      player.hidden = !RA.on; document.body.classList.toggle('rd-reading', RA.on); bottomBusy();
      if (!RA.on) return;
      rPlay.innerHTML = RA.playing ? PAUSE : PLAY; rPlay.setAttribute('aria-label', RA.playing ? 'Pause' : 'Play');
      rRate.textContent = RA.rate + '×';
      var x = RA.els[RA.i], g = x && x.closest('[data-total]'), lab = g && g.getAttribute('data-label');
      rInfo.textContent = x ? (lab ? lab + ' · ' : '') + 'Line ' + x.getAttribute('data-line') + (g ? ' of ' + g.getAttribute('data-total') : '') : '';
    }
    btnRa.addEventListener('click', function () { if (RA.on) raStop(); else raStart(); });
    rPlay.addEventListener('click', function () { if (RA.playing) raPause(); else raResume(); });
    player.querySelector('#rd-prev').addEventListener('click', function () { raStep(-1); });
    player.querySelector('#rd-next').addEventListener('click', function () { raStep(1); });
    player.querySelector('#rd-close').addEventListener('click', raStop);
    rRate.addEventListener('click', function () {
      var k = RA_RATES.indexOf(RA.rate); RA.rate = RA_RATES[(k + 1) % RA_RATES.length];
      ls(LS_RATE, String(RA.rate));
      if (RA.playing) raSpeak(); else raUi();
    });
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState !== 'visible' || !RA.playing) return;
      RA.lock = null; raWake(true);
      if (!speechSynthesis.speaking) raSpeak();   // the phone may have stopped speech while the page was hidden
    });
    if ('MutationObserver' in window) {          // a tab switch or a filter: place the numbers it shows; stop reading a line it hid
      new MutationObserver(function () { relayout(); if (RA.on && RA.els[RA.i] && !shown(RA.els[RA.i])) raStop(); })
        .observe(root, { attributes: true, attributeFilter: ['hidden'], subtree: true });
    }
    var voiceSel = panel.querySelector('#rd-voice');
    function fillVoices() {
      if (!RA_OK) return;
      var vs = speechSynthesis.getVoices().filter(function (v) { return /^en/i.test(v.lang); });
      panel.querySelector('#rd-voicebox').hidden = false;
      voiceSel.innerHTML = '';
      voiceSel.appendChild(new Option('Device default', ''));
      vs.forEach(function (v) { var o = new Option(v.name + ' (' + v.lang + ')', v.name); if (v.name === RA.voice) o.selected = true; voiceSel.appendChild(o); });
    }
    if (RA_OK && speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', function () { if (!panel.hidden) fillVoices(); });
    voiceSel.addEventListener('change', function () { RA.voice = voiceSel.value; ls(LS_VOICE, RA.voice); if (RA.playing) raSpeak(); });

    /* ---------- start ---------- */
    var h0 = /^#hl-([a-z0-9]+)$/i.exec(location.hash); if (h0) focusId = h0[1];
    window.addEventListener('hashchange', function () { var m = /^#hl-([a-z0-9]+)$/i.exec(location.hash); if (m) { focusId = m[1]; focus(); } });
    setLn(LN.on);
    render();
    raUi();
    setStatus(token() ? 'busy' : 'local');
    sync();
    window.HubReader.page = PAGE; window.HubReader.render = render; window.HubReader.sync = sync;
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
