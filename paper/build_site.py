#!/usr/bin/env python3
"""Build the HTML reading edition from the approved Markdown.

The Markdown is the single source of truth. Re-run after any edit:

    python build_site.py

Layout follows context/05-WEBSITE-COPY-LAYOUT.md: single file, sticky top bar,
288 px sidebar, warm paper surface, A4 print stylesheet, no external assets.
"""

from __future__ import annotations

import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "SmartSaver-Research-Paper.md")
OUT = os.path.join(HERE, "SmartSaver-Research-Paper.html")

TITLE = "SmartSaver: A Power Tracking, Management and Automated Control System for Household Use"
AUTHORS = ["Amboya, Kenneth E.", "Carillo, Bianca B.", "Perez, Jhude Christopher L."]
ADVISER = "Herliza F. Estrada, MIT"
INSTITUTION = "Dr. Yanga's Colleges, Inc. — Technology and Engineering College for Humanity, Bocaue, Bulacan"
DATE = "December 2026"
SMALL_WORDS = {"and", "of", "the", "for", "in", "a", "an", "to", "with", "on", "by", "as", "at"}


# ---------------------------------------------------------------- text helpers

def esc(text: str) -> str:
    return html.escape(text, quote=False)


def inline(text: str) -> str:
    """Escape and apply the inline subset: code, bold, italic."""
    t = esc(text)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
    return t


def slugify(text: str) -> str:
    s = re.sub(r"\*\*|`", "", text).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "section"


def smart_title(text: str) -> str:
    words = text.split()
    out = []
    for i, word in enumerate(words):
        low = word.lower()
        if i > 0 and low in SMALL_WORDS:
            out.append(low)
        elif word.isupper() and len(word) > 1:
            out.append(low.capitalize())
        else:
            out.append(word)
    return " ".join(out)


# ------------------------------------------------------------------- parsing

def split_cells(row: str) -> list[str]:
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def is_separator(row: str) -> bool:
    cells = split_cells(row)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c)


def parse(lines: list[str]) -> list[tuple]:
    blocks: list[tuple] = []
    i, n = 0, len(lines)
    while i < n:
        raw = lines[i].rstrip("\n")
        s = raw.strip()

        if not s:
            i += 1
            continue

        if s.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip("\n"))
                i += 1
            i += 1
            blocks.append(("code", "\n".join(buf)))
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            blocks.append(("h%d" % len(m.group(1)), m.group(2).strip()))
            i += 1
            continue

        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            blocks.append(("table", rows))
            continue

        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", s)
        if m:
            alt, src = m.group(1), m.group(2)
            caption = ""
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and re.match(r"^\*Figure\b.*\*$", lines[j].strip()):
                caption = lines[j].strip()[1:-1]
                i = j
            blocks.append(("figure", alt, src, caption))
            i += 1
            continue

        if s.startswith("**Table "):
            blocks.append(("tcaption", s))
            i += 1
            continue

        if s.startswith("- "):
            items = []
            while i < n and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            blocks.append(("ul", items))
            continue

        if re.match(r"^\d+\.\s", s):
            items = []
            while i < n and re.match(r"^\d+\.\s", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            blocks.append(("ol", items))
            continue

        if s.count("*") == 2 and s.startswith("*") and s.endswith("*"):
            blocks.append(("note", s[1:-1]))
            i += 1
            continue

        buf = [s]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("```", "|", "![", "#", "- ", "**Table "))
                or re.match(r"^\d+\.\s", nxt)
            ):
                break
            buf.append(nxt)
            i += 1
        blocks.append(("p", " ".join(buf)))
    return blocks


def merge_chapters(blocks: list[tuple]) -> list[tuple]:
    """Fold `# CHAPTER N` + the following `## TITLE` into one chapter block."""
    merged = []
    i = 0
    while i < len(blocks):
        kind, *rest = blocks[i]
        if kind == "h1":
            text = rest[0]
            m = re.match(r"(?i)^chapter\s*(\d+)", text)
            if m:
                title = None
                if i + 1 < len(blocks) and blocks[i + 1][0] == "h2":
                    title = blocks[i + 1][1]
                    i += 1
                merged.append(("chapter", "Chapter " + m.group(1), smart_title(title or text)))
            else:
                merged.append(("chapter", None, smart_title(text)))
        else:
            merged.append(tuple(blocks[i]))
        i += 1
    return merged


# ------------------------------------------------------------------ rendering

def render_table(rows: list[str]) -> str:
    cells = [split_cells(r) for r in rows]
    has_head = len(cells) >= 2 and is_separator(rows[1])
    if has_head:
        head, body = cells[0], cells[2:]
        aligns = []
        for c in cells[1]:
            c = c.strip()
            if c.startswith(":") and c.endswith(":"):
                aligns.append(' style="text-align:center"')
            elif c.endswith(":"):
                aligns.append(' style="text-align:right"')
            else:
                aligns.append("")
        # tolerate a separator row that is longer than the header row
        aligns = (aligns + [""] * len(head))[: len(head)]
    else:
        head, body, aligns = cells[0], cells[1:], [""] * len(cells[0])

    out = ['<div class="table-wrap"><table>']
    out.append("<thead><tr>")
    for cell in head:
        out.append(f"<th>{inline(cell)}</th>")
    out.append("</tr></thead><tbody>")
    for row in body:
        if is_separator("|" + "|".join(row) + "|"):
            continue
        is_group = len(row) > 1 and all(not c.strip() for c in row[1:])
        out.append('<tr class="group-row">' if is_group else "<tr>")
        for idx, cell in enumerate(row):
            align = aligns[idx] if idx < len(aligns) else ""
            out.append(f"<td{align}>{inline(cell)}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def build() -> str:
    with open(SRC, encoding="utf-8") as fh:
        lines = fh.read().split("\n")

    blocks = merge_chapters(parse(lines))

    seen: dict[str, int] = {}

    def uid(base: str) -> str:
        s = base
        k = 2
        while s in seen:
            s = f"{base}-{k}"
            k += 1
        seen[s] = 1
        return s

    # pass 1: ids and table of contents
    annotated = []
    toc = []
    for b in blocks:
        kind = b[0]
        if kind == "chapter":
            cid = uid(slugify(b[2]))
            label = f"{b[1]} \u00b7 {b[2]}" if b[1] else b[2]
            toc.append((1, cid, label))
            annotated.append((b, cid))
        elif kind == "h3":
            sid = uid(slugify(b[1]))
            toc.append((2, sid, smart_title(b[1]) if b[1].isupper() else b[1]))
            annotated.append((b, sid))
        elif kind == "h4":
            sid = uid(slugify(b[1]))
            annotated.append((b, sid))
        else:
            annotated.append((b, None))

    out: list[str] = []
    chapter_open = False

    for b, anchor in annotated:
        kind = b[0]

        if kind == "chapter":
            if chapter_open:
                out.append("</section>")
            kicker, title = b[1], b[2]
            refs = title.strip().lower() == "references"
            cls = "chapter chapter--refs" if refs else "chapter"
            out.append(f'<section class="{cls}" id="{anchor}">')
            out.append('<header class="chapter-head">')
            if kicker:
                out.append(f'<p class="kicker">{esc(kicker)}</p>')
            out.append(f"<h1>{esc(title)}</h1>")
            out.append("</header>")
            chapter_open = True
            continue

        if kind == "h3":
            out.append(f'<h2 id="{anchor}">{inline(b[1])}</h2>')
            continue
        if kind == "h4":
            out.append(f'<h3 id="{anchor}">{inline(b[1])}</h3>')
            continue
        if kind == "h5":
            out.append(f"<h4>{inline(b[1])}</h4>")
            continue

        if kind == "p":
            out.append(f"<p>{inline(b[1])}</p>")
        elif kind == "tcaption":
            out.append(f'<p class="table-caption">{inline(b[1])}</p>')
        elif kind == "note":
            out.append(f'<p class="table-note">{inline(b[1])}</p>')
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + "</ul>")
        elif kind == "ol":
            out.append("<ol>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + "</ol>")
        elif kind == "code":
            out.append(f"<pre><code>{esc(b[1])}</code></pre>")
        elif kind == "table":
            out.append(render_table(b[1]))
        elif kind == "figure":
            _kind, alt, src, caption = b
            label = caption or alt
            out.append(
                '<figure>'
                f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">'
                f"<figcaption>{inline(label)}</figcaption>"
                "</figure>"
            )

    if chapter_open:
        out.append("</section>")

    body = "\n".join(out)

    toc_html = []
    for level, anchor, label in toc:
        toc_html.append(
            f'<a class="lvl-{level}" href="#{anchor}">{esc(label)}</a>'
        )

    cover = f"""<section class="cover">
<p class="kicker">Capstone Research Paper</p>
<h1>{esc(TITLE)}</h1>
<p class="meta"><strong>{esc(AUTHORS[0])}</strong> · <strong>{esc(AUTHORS[1])}</strong> · <strong>{esc(AUTHORS[2])}</strong><br>
Adviser: {esc(ADVISER)}<br>
{esc(INSTITUTION)}<br>
{esc(DATE)}</p>
</section>

<aside class="callout">
<span class="label">Scope note</span>
<p>The History Server is part of the system design but is not deployed in this version. Every server-dependent statement in this paper describes designed capability rather than observed production behaviour, and avoided energy is an indirect estimate from runtime and declared wattage — never a metered reading.</p>
</aside>"""

    html_out = (
        PAGE_TEMPLATE.replace("{{TITLE}}", esc(TITLE))
        .replace("{{TOC}}", "\n".join(toc_html))
        .replace("{{COVER}}", cover)
        .replace("{{BODY}}", body)
    )

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html_out)
    return html_out


PAGE_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="SmartSaver capstone research paper — Chapters 1 to 4 and References.">
<style>
:root{
  --ink:#2f2a24; --paper:#fffdf8; --canvas:#f3ede2; --accent:#8a4b32; --line:#d8cdbb;
  --muted:#7a6f62; --serif:Georgia,"Iowan Old Style","Times New Roman",serif;
  --sans:"Segoe UI",Inter,-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;
  --mono:"Cascadia Mono",Consolas,"Courier New",monospace;
  --bar:56px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--bar) + 18px)}
body{
  margin:0;padding-top:var(--bar);background:var(--canvas);color:var(--ink);
  font-family:var(--serif);font-size:17px;line-height:1.75;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;
}

/* top bar */
.topbar{
  position:fixed;top:0;left:0;right:0;height:var(--bar);z-index:60;
  display:flex;align-items:center;gap:14px;padding:0 16px;
  background:var(--ink);color:#f4ece0;box-shadow:0 1px 0 rgba(0,0,0,.15);
}
.brand{display:flex;align-items:center;gap:11px;text-decoration:none;color:inherit;min-width:0}
.mark{
  width:28px;height:28px;flex:none;border-radius:6px;background:var(--accent);
  display:grid;place-items:center;font-family:var(--serif);font-size:16px;font-weight:700;color:#fff8ee;
}
.brand-text{display:flex;flex-direction:column;line-height:1.15;min-width:0}
.brand-text strong{font-family:var(--sans);font-size:14px;letter-spacing:.01em;white-space:nowrap}
.brand-text small{font-family:var(--sans);font-size:11px;color:#c9b9a4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topbar-actions{margin-left:auto;display:flex;gap:8px}
.btn{
  font-family:var(--sans);font-size:12.5px;color:#f2e9db;cursor:pointer;
  background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);
  padding:7px 13px;border-radius:999px;transition:background .15s;
}
.btn:hover{background:rgba(255,255,255,.16)}
.btn:focus-visible{outline:2px solid #e3c7ad;outline-offset:2px}

/* sidebar */
.sidebar{
  position:fixed;top:var(--bar);left:0;bottom:0;width:288px;z-index:50;
  overflow-y:auto;overscroll-behavior:contain;
  background:#efe7d9;border-right:1px solid var(--line);
  padding:18px 12px 60px;
}
.toc-title{
  font-family:var(--sans);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;
  color:var(--muted);margin:4px 0 10px;padding-left:10px;
}
.toc a{
  display:block;font-family:var(--sans);font-size:13px;line-height:1.45;
  color:#4a4136;text-decoration:none;padding:6px 10px;margin:1px 0;
  border-left:2px solid transparent;border-radius:0 4px 4px 0;
}
.toc a:hover{background:#e7dccb}
.toc a.active{background:#e9dfcd;border-left-color:var(--accent);color:var(--ink);font-weight:600}
.toc a.lvl-1{font-size:13.5px;font-weight:600;color:var(--ink);margin-top:9px}
.toc a.lvl-2{padding-left:10px}
.toc a.lvl-3{padding-left:24px;font-size:12px;color:#5d5347}

/* main column */
.main{margin-left:288px;min-height:100vh}
.paper{
  max-width:880px;margin:34px auto 90px;background:var(--paper);
  border:1px solid var(--line);border-radius:10px;
  box-shadow:0 14px 44px rgba(47,42,36,.09);
  padding:60px 68px 72px;
}

/* cover */
.cover{padding-bottom:26px}
.cover h1{font-size:32px;line-height:1.2;margin:0 0 18px;letter-spacing:-.01em}
.kicker{
  font-family:var(--sans);font-size:11px;letter-spacing:.16em;text-transform:uppercase;
  color:var(--accent);margin:0 0 10px;font-weight:600;
}
.cover .meta{font-family:var(--sans);font-size:13px;color:var(--muted);line-height:1.85;margin:0 0 22px}
.cover .meta strong{color:var(--ink);font-weight:600}
.abstract{
  font-size:15.5px;line-height:1.7;color:#463d32;margin:0;
  padding-top:18px;border-top:1px solid var(--line);
}

/* callout */
.callout{
  border-left:3px solid var(--accent);background:#f7f0e4;
  padding:14px 18px;margin:26px 0 8px;border-radius:0 6px 6px 0;
  font-size:15px;line-height:1.65;
}
.callout p{margin:0}
.callout .label{
  display:block;font-family:var(--sans);font-size:10.5px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:5px;
}

/* chapters and headings */
.chapter{padding-top:8px}
.chapter + .chapter{margin-top:8px}
.chapter-head{margin:44px 0 4px;padding-bottom:16px;border-bottom:2px solid var(--ink)}
.chapter:first-of-type .chapter-head{margin-top:20px}
.chapter-head h1{font-size:30px;line-height:1.18;margin:0;letter-spacing:-.01em}
h2{font-size:21px;line-height:1.3;margin:40px 0 12px;padding-top:16px;border-top:1px solid var(--line)}
h3{font-size:17px;line-height:1.35;margin:30px 0 8px;font-weight:700}
h4{font-size:15px;line-height:1.4;margin:24px 0 6px;font-style:italic;font-weight:700;color:#463d32}

p{margin:0 0 14px;text-align:justify;hyphens:auto}
strong{font-weight:700}
a{color:var(--accent)}

/* tables */
.table-caption{
  font-family:var(--sans);font-size:12.5px;font-weight:600;letter-spacing:.01em;
  margin:26px 0 8px;color:var(--ink);
}
.table-caption strong{font-weight:700}
.table-wrap{
  overflow-x:auto;margin:0 0 20px;border:1px solid var(--line);border-radius:6px;background:#fffefb;
}
table{border-collapse:collapse;width:100%;font-family:var(--sans);font-size:12.5px;line-height:1.5}
thead th{
  background:#f4ecdf;text-align:left;font-weight:600;color:var(--ink);
  padding:9px 11px;border-bottom:1px solid var(--line);vertical-align:bottom;
}
tbody td{padding:8px 11px;border-bottom:1px solid #ece3d4;vertical-align:top}
tbody tr:last-child td{border-bottom:0}
tbody tr:nth-child(even){background:#fcf8f0}
tbody tr.group-row td{background:#f6efe2;font-weight:600;padding-top:13px;border-top:1px solid var(--line)}
tbody tr.group-row + tr td{padding-top:9px}
.table-note{
  font-family:var(--sans);font-size:12px;color:var(--muted);
  margin:-12px 0 20px;text-align:left;
}

/* figures */
figure{margin:26px 0 24px}
figure img{
  width:100%;height:auto;display:block;background:#fff;
  border:1px solid var(--line);border-radius:4px;
}
figcaption{
  font-family:var(--sans);font-size:12px;line-height:1.55;color:var(--muted);
  margin-top:8px;text-align:left;
}

/* code */
pre{
  background:#f4ecdf;border:1px solid var(--line);border-radius:6px;
  padding:12px 14px;overflow-x:auto;margin:0 0 18px;
  font-family:var(--mono);font-size:12.5px;line-height:1.6;
}
pre code{background:none;padding:0;font-size:inherit}
code{font-family:var(--mono);font-size:.9em;background:#f4ecdf;padding:1px 4px;border-radius:3px}

/* lists */
ul,ol{margin:0 0 16px;padding-left:24px}
li{margin:0 0 7px}
li>strong{font-weight:700}

/* references */
.chapter--refs p{
  text-align:left;text-indent:-26px;padding-left:26px;margin:0 0 13px;
  font-size:15.5px;line-height:1.65;overflow-wrap:anywhere;
}

/* back to top */
.backtop{
  position:fixed;right:26px;bottom:26px;z-index:55;width:44px;height:44px;
  display:grid;place-items:center;border:0;border-radius:50%;cursor:pointer;
  background:var(--ink);color:#f4ece0;font-size:17px;
  opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;
  box-shadow:0 6px 18px rgba(47,42,36,.24);
}
.backtop.show{opacity:1;pointer-events:auto}
.backtop:hover{transform:translateY(-2px)}

/* responsive */
@media (max-width:1100px){
  .paper{padding:44px 38px 56px;margin:24px 18px 70px}
}
@media (max-width:900px){
  .sidebar{transform:translateX(-100%);transition:transform .22s ease;width:300px;box-shadow:0 0 40px rgba(0,0,0,.18)}
  .sidebar.open{transform:none}
  .main{margin-left:0}
  .paper{margin:16px 12px 64px;padding:30px 22px 44px;border-radius:0}
  body{font-size:16px}
  .cover h1{font-size:25px}
  .chapter-head h1{font-size:24px}
  h2{font-size:19px}
  .brand-text small{display:none}
}
@media (max-width:520px){
  .topbar-actions .btn{padding:6px 10px;font-size:12px}
  .paper{padding:24px 16px 40px}
}

/* print */
@media print{
  :root{--bar:0px}
  html{scroll-padding-top:0}
  body{background:#fff;padding-top:0;font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5;color:#000}
  .topbar,.sidebar,.backtop,.callout .label{display:none!important}
  .main{margin:0}
  .paper{
    max-width:none;margin:0;padding:0;border:0;border-radius:0;
    box-shadow:none;background:#fff;
  }
  .cover{padding-bottom:14pt}
  .cover h1{font-size:18pt}
  .abstract{font-size:11pt}
  .callout{border-left:2pt solid #000;background:none;padding:6pt 0 6pt 10pt;font-size:11pt}
  h2,h3,h4{page-break-after:avoid}
  h2{border-top:1px solid #999;font-size:14pt}
  .chapter{page-break-before:always}
  .chapter:first-of-type{page-break-before:auto}
  p{text-align:justify;orphans:3;widows:3}
  table,figure,pre,.table-wrap{page-break-inside:avoid}
  figure img{border:1px solid #999}
  thead th{background:#eee!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  tbody tr:nth-child(even){background:none}
  tbody tr.group-row td{background:none!important;border-top:1pt solid #666;padding-top:8pt}
  a{color:#000;text-decoration:none}
  .chapter--refs p{font-size:10.5pt}
  @page{size:A4;margin:20mm 18mm}
}
</style>
</head>
<body>
<header class="topbar">
  <a class="brand" href="#top" aria-label="SmartSaver paper, back to top">
    <span class="mark" aria-hidden="true">S</span>
    <span class="brand-text">
      <strong>SmartSaver</strong>
      <small>Capstone Research Paper</small>
    </span>
  </a>
  <div class="topbar-actions">
    <button class="btn" id="tocToggle" aria-controls="toc" aria-expanded="true">Contents</button>
    <button class="btn" id="printBtn">Print</button>
    <button class="btn" id="topBtn">Top</button>
  </div>
</header>

<div class="main" id="top">
  <nav class="sidebar" id="toc" aria-label="Table of contents">
    <p class="toc-title">Contents</p>
    <div class="toc">
{{TOC}}
    </div>
  </nav>
  <main class="page">
    <article class="paper">
{{COVER}}
{{BODY}}
    </article>
  </main>
</div>

<button class="backtop" id="backtop" aria-label="Back to top">&#8593;</button>

<script>
(function(){
  var sidebar = document.getElementById('toc');
  var toggle  = document.getElementById('tocToggle');
  var backtop = document.getElementById('backtop');

  toggle.addEventListener('click', function(){
    var open = sidebar.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });

  document.querySelectorAll('.toc a').forEach(function(a){
    a.addEventListener('click', function(){
      if (window.innerWidth <= 900) sidebar.classList.remove('open');
    });
  });

  document.getElementById('printBtn').addEventListener('click', function(){ window.print(); });
  document.getElementById('topBtn').addEventListener('click', function(){
    window.scrollTo({top:0, behavior:'smooth'});
  });
  backtop.addEventListener('click', function(){
    window.scrollTo({top:0, behavior:'smooth'});
  });

  function onScroll(){
    backtop.classList.toggle('show', window.scrollY > 700);
  }
  window.addEventListener('scroll', onScroll, {passive:true});
  onScroll();

  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  var byId = {};
  links.forEach(function(a){ byId[a.getAttribute('href').slice(1)] = a; });
  var heads = Array.prototype.slice.call(
    document.querySelectorAll('.paper h1[id], .paper h2[id], .paper h3[id]')
  ).filter(function(h){ return byId[h.id]; });

  var current = null;
  function activate(id){
    if (id === current) return;
    current = id;
    links.forEach(function(l){ l.classList.remove('active'); });
    var a = byId[id];
    if (!a) return;
    a.classList.add('active');
    var r = a.getBoundingClientRect(), sr = sidebar.getBoundingClientRect();
    if (r.top < sr.top + 40 || r.bottom > sr.bottom - 40) {
      sidebar.scrollTop += r.top - sr.top - 120;
    }
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if (e.isIntersecting) activate(e.target.id);
      });
    }, {rootMargin:'-70px 0px -72% 0px', threshold:0});
    heads.forEach(function(h){ io.observe(h); });
  }

  // keyboard: skip to content
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape') sidebar.classList.remove('open');
  });
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    document = build()
    print(f"wrote {OUT} ({len(document):,} characters)")
