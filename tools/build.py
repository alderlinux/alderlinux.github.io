#!/usr/bin/env python3
"""Build the generated pages of alderlinux.dev into site/. Standard library only.

    python3 tools/build.py            write site/index.html, site/404.html, site/docs/, the sitemap
                                      and the search index
    python3 tools/build.py --check    write nothing; exit 1 if what is committed is stale

Sources, all under content/:
  home.html        the body of the homepage; {{slider}} is replaced by the screenshot slider
  nav.json         the docs sidebar: groups, in order, each a list of page slugs; a page can be
                   {"page": slug, "children": [slugs]}, which makes its children its subsections
  shots.json       the mockups (see tools/make-images.py) with their captions and alt text
  docs/<slug>.md   one docs page each: a small front matter (title, summary), then Markdown

The generated output is committed, like the CSS and scripts, so the deploy workflow stays a plain upload
of site/ and a pull request shows exactly what visitors will get. tools/check.py checks the result.

Markdown here is the small subset these pages use: headings, paragraphs, lists, tables, block quotes
(rendered as callouts), fenced code, inline code, links, emphasis, and raw HTML blocks. Beyond that:
  {{shot 08j-groves-overview}}   a figure with the mockup, its caption, and a link to the full size
  {{gallery 14-a 14-b}}   a small gallery of those pictures; a click enlarges one (gallery.js)
  {{repo}} {{rfcs}} {{docsrc}} {{issues}}   the GitHub locations of Alder's repository
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SITE = ROOT / "site"
BASE = "https://alderlinux.dev"
REPO = "https://github.com/alderlinux/alder"
VARS = {
    "repo": REPO,
    "rfcs": f"{REPO}/blob/main/docs/rfcs",
    "docsrc": f"{REPO}/blob/main/docs",
    "designsrc": f"{REPO}/blob/main/design",
    "issues": f"{REPO}/issues",
}
TAGLINE = "A calm, coherent Linux desktop"
DESCRIPTION = ("Alder Linux is a pre-alpha desktop built on Fedora bootc, with separate Linux environments "
               "for your projects. Explore the desktop designs and screenshots of early app builds.")
WIDTHS = (480, 960, 1440, 1920)

esc = html.escape


def attr(s: str) -> str:
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- pictures

def load_shots() -> dict[str, dict]:
    raw = json.loads((CONTENT / "shots.json").read_text(encoding="utf-8"))["shots"]
    sizes = json.loads((SITE / "assets/shots/sizes.json").read_text(encoding="utf-8"))
    native = json.loads((CONTENT / 'native.json').read_text())
    revisions = {base: rev for rev, captures in native['revisions'].items() for base in captures}
    out = {}
    for shot in raw:
        shot = dict(shot)
        shot.update(sizes[shot["id"]])
        base = shot['id'].rsplit('-', 1)[0]
        if shot.get('from') in ('apps', 'groves-native') and base in revisions:
            shot['scale'] = native['scale']
            shot['revision'] = revisions[base]
        out[shot["id"]] = shot
    return out


def srcset(shot: dict, ext: str) -> str:
    return ", ".join(f"/assets/shots/{shot['id']}-{w}.{ext} {w}w" for w in shot.get("widths", WIDTHS))


def largest(shot: dict) -> str:
    return f'/assets/shots/{shot["id"]}-{shot.get("widths", WIDTHS)[-1]}.webp'


def tag(shot: dict) -> str:
    return {"screenshot": "Screenshot", "vm": "Screenshot in a VM"}.get(shot.get("kind"), "Design mockup")


def default_src(shot: dict) -> str:
    ws = shot.get("widths", WIDTHS)
    w = 1440 if 1440 in ws else ws[-1]
    return f'/assets/shots/{shot["id"]}-{w}.webp'


def picture(shot: dict, sizes: str, eager: bool = False) -> str:
    img_loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<picture>'
        f'<source type="image/avif" srcset="{srcset(shot, "avif")}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{srcset(shot, "webp")}" sizes="{sizes}">'
        f'<img src="{default_src(shot)}" width="{shot["width"]}" height="{shot["height"]}" '
        f'alt="{attr(shot["alt"])}" decoding="async" {img_loading}>'
        f'</picture>'
    )


def figure(shot: dict) -> str:
    full = largest(shot)
    return (
        f'<figure class="shot">'
        f'<a href="{full}">{picture(shot, "(min-width: 1180px) 720px, (min-width: 760px) 90vw, 100vw")}</a>'
        f'<figcaption><span class="tag">{tag(shot)}</span> {esc(shot["caption"])} '
        f'<a href="{full}">Full size</a></figcaption></figure>'
    )


def gallery(ids: list[str], shots: dict[str, dict], *, tour: bool = False) -> str:
    """A scrollable strip with real links. Scripts add controls and a local lightbox."""
    label = 'Desktop design tour' if tour else 'Gallery: ' + attr(shots[ids[0]]['title'])
    sizes = '(min-width: 1200px) 1152px, 96vw' if tour else '(min-width: 820px) 680px, 95vw'
    items = []
    for i, sid in enumerate(ids):
        s = shots[sid]
        scale = s.get('scale', 1)
        width, height = s['width'] * scale, s['height'] * scale
        full = largest(s) if scale == 1 else f'/assets/shots/{sid}-{width}.webp'
        label_full = 'Full size' if scale == 1 else f'Full size ({width} px)'
        details = '' if scale == 1 else f' · <a href="{REPO}/tree/{s["revision"]}">{scale}× source</a>'
        tab = f' data-tour-label="{attr(s.get("tab", s["title"]))}"' if tour else ''
        items.append(
            f'<figure class="slide"{tab} role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(ids)}">'
            f'<a href="{full}" data-full="{full}" data-w="{width}" data-h="{height}" '
            f'data-title="{attr(s["title"])}" data-caption="{attr(s["caption"])}" data-tag="{tag(s)}" '
            f'aria-label="Enlarge: {attr(s["title"])}">'
            f'{picture(s, sizes, eager=tour and i == 0)}</a>'
            f'<figcaption><span class="tag">{tag(s)}</span> <b>{esc(s["title"])}</b> '
            f'<a href="{full}">{label_full}</a>{details}<br>{esc(s["caption"])}</figcaption></figure>'
        )
    return (f'<section class="slider" data-slider data-gallery aria-roledescription="carousel" aria-label="{label}">'
            '<div class="slides" data-slides tabindex="0" role="group" aria-label="Scroll sideways or use the arrow keys">'
            + '\n'.join(items) + '</div></section>')


def slider(shots: dict[str, dict]) -> str:
    return gallery([sid for sid, s in shots.items() if s.get('slider')], shots, tour=True)


# ---------------------------------------------------------------- markdown

def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).lower()
    text = re.sub(r"[^a-z0-9 -]+", "", text).strip()
    return re.sub(r"[ -]+", "-", text) or "section"


def inline(text: str) -> str:
    stash: list[str] = []

    def keep(m: re.Match) -> str:
        stash.append(f"<code>{esc(m.group(1))}</code>")
        return f"\x00{len(stash) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = esc(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f'<img src="{attr(m.group(2))}" alt="{attr(m.group(1))}">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{attr(html.unescape(m.group(2)))}">{m.group(1)}</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], text)


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def markdown(src: str, shots: dict[str, dict]) -> tuple[str, list[tuple[int, str, str]], str]:
    """Return (html, headings [(level, id, text)], plain text for the search index)."""
    lines = src.split("\n")
    out: list[str] = []
    heads: list[tuple[int, str, str]] = []
    used: set[str] = set()
    i = 0

    def para_end(j: int) -> bool:
        return (j >= len(lines) or not lines[j].strip() or re.match(r"(#{1,4} |```|>|\s*[-*] |\s*\d+\. |\||<|\{\{)", lines[j]))

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            lang = line[3:].strip()
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{attr(lang)}"' if lang else ""
            out.append(f'<pre tabindex="0"><code{cls}>{esc(chr(10).join(code))}</code></pre>')
        elif m := re.match(r"(#{1,4}) (.+)", line):
            level, text = len(m.group(1)), m.group(2).strip()
            sid = base = slugify(text)
            k = 2
            while sid in used:
                sid, k = f"{base}-{k}", k + 1
            used.add(sid)
            heads.append((level, sid, re.sub(r"[`*]", "", text)))
            if level == 1:
                out.append(f'<h1 id="{sid}">{inline(text)}</h1>')
            else:
                out.append(f'<h{level} id="{sid}">{inline(text)} <a class="anchor" href="#{sid}" aria-label="Link to this section">#</a></h{level}>')
            i += 1
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"\|?\s*:?-{3,}", lines[i + 1]):
            head = split_row(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            t = ["<div class=\"table-wrap\" tabindex=\"0\" role=\"region\" aria-label=\"Table\"><table><thead><tr>"]
            t += [f"<th scope=\"col\">{inline(c)}</th>" for c in head]
            labels = [re.sub(r"<[^>]+>", "", inline(c)) for c in head]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join(f'<td data-label="{attr(html.unescape(labels[k]) if k < len(labels) else "")}">{inline(c)}</td>' for k, c in enumerate(r)) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
        elif line.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].lstrip())
                i += 1
            inner, _, _ = markdown("\n".join(block), shots)
            out.append(f'<aside class="callout">{inner}</aside>')
        elif re.match(r"\s*[-*] ", line) or re.match(r"\s*\d+\. ", line):
            ordered = bool(re.match(r"\s*\d+\. ", line))
            items: list[str] = []
            while i < len(lines) and (re.match(r"\s*[-*] ", lines[i]) or re.match(r"\s*\d+\. ", lines[i]) or (lines[i].startswith("  ") and lines[i].strip() and items)):
                if lines[i].startswith("  ") and not re.match(r"\s*([-*]|\d+\.) ", lines[i]):
                    items[-1] += " " + lines[i].strip()
                else:
                    items.append(re.sub(r"^\s*(?:[-*]|\d+\.) ", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        elif m := re.fullmatch(r"\{\{shot ([\w-]+)\}\}", line.strip()):
            out.append(figure(shots[m.group(1)]))
            i += 1
        elif m := re.fullmatch(r"\{\{gallery ([\w -]+)\}\}", line.strip()):
            out.append(gallery(m.group(1).split(), shots))
            i += 1
        elif line.startswith("<"):
            block = []
            while i < len(lines) and lines[i].strip():
                block.append(lines[i])
                i += 1
            out.append("\n".join(block))
        elif line.strip() == "---":
            out.append("<hr>")
            i += 1
        else:
            block = [line.strip()]
            i += 1
            while not para_end(i):
                block.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(block))}</p>")
    body = "\n".join(out)
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<pre.*?</pre>", " ", body, flags=re.S)))).strip()
    return body, heads, text


def subst(text: str) -> str:
    return re.sub(r"\{\{(repo|rfcs|docsrc|designsrc|issues)\}\}", lambda m: VARS[m.group(1)], text)


# ---------------------------------------------------------------- pages

def head(title: str, description: str, path: str, *, og_type: str = "website", robots: str = "") -> str:
    full = title if title.startswith("Alder") else f"{title} · Alder Linux"
    url = BASE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{attr(description)}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:title" content="{attr(full)}">
<meta property="og:description" content="{attr(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/shots/social-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/alder-mark.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/Inter-Variable.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem("alder-theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/tokens.css">
<link rel="stylesheet" href="/assets/site.css">
</head>
"""


def header(current: str) -> str:
    def link(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""<body>
<a class="skip" href="#main">Skip to the content</a>
<div class="wrap">
  <header class="top">
    <a class="name" href="/">
      <img class="mark-light" src="/assets/alder-mark.svg" width="30" height="30" alt="">
      <img class="mark-dark" src="/assets/alder-mark-light.svg" width="30" height="30" alt="">
      Alder Linux
    </a>
    <nav aria-label="Site">
      {link("/docs/", "Docs", "docs")}
      {link("/docs/apps/", "Apps", "apps").replace("<a ", '<a class="opt" ')}
      {link("/docs/roadmap/", "Roadmap", "roadmap").replace("<a ", '<a class="opt" ')}
      {link("/docs/design/", "Design", "design").replace("<a ", '<a class="opt" ')}
      {link("/download/", "ISO status", "download").replace("<a ", '<a class="opt" ')}
      <a href="{REPO}">GitHub<span class="sr"> (opens the repository)</span></a>
      <button class="theme" type="button" data-theme-toggle hidden aria-label="Colour scheme: follows the system">Auto</button>
    </nav>
  </header>
</div>
"""


FOOTER = f"""<div class="wrap">
  <footer>
    <p class="links"><a href="/docs/">Docs</a> · <a href="/download/">ISO status</a> · <a href="/docs/faq/">FAQ</a> · <a href="/docs/roadmap/">Roadmap</a> · <a href="{REPO}">Source</a> · <a href="{REPO}/issues">Issues</a> · <a href="{REPO}/blob/main/CONTRIBUTING.md">Contributing</a> · <a href="{REPO}/security/policy">Security</a></p>
    <p>Alder Linux is free software. The code is GPL-3.0-only, the design tokens are MIT and the artwork is CC BY-SA 4.0. <a href="/docs/licences/">Licences and trademarks</a></p>
    <p>Alder is an independent project. It is not affiliated with or endorsed by the Fedora Project, Red Hat, KDE, GNOME, Google or Microsoft. Fedora, KDE, GNOME, Chrome and Visual Studio Code are trademarks of their owners.</p>
  </footer>
</div>
<script src="/assets/site.js" defer></script>
"""


def build_home(shots: dict[str, dict]) -> str:
    body = subst((CONTENT / "home.html").read_text(encoding="utf-8")).replace("{{slider}}", slider(shots))
    body = re.sub(r"\{\{gallery ([\w -]+)\}\}", lambda m: gallery(m.group(1).split(), shots), body)
    return (head("Alder Linux: a calm, coherent Linux desktop", DESCRIPTION, "/")
            + header("home") + "<main id=\"main\" tabindex=\"-1\">\n" + body + "\n</main>\n" + FOOTER
            + '<script src="/assets/slider.js" defer></script>\n'
            + '<script src="/assets/gallery.js" defer></script>\n</body>\n</html>\n')


def parse_front(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("a docs page needs a front matter block")
    meta = dict(re.match(r"(\w+):\s*(.*)", ln).groups() for ln in m.group(1).split("\n") if ln.strip())
    return meta, text[m.end():]


def nav_key(page: dict) -> str:
    """Which link of the top bar is current on this docs page."""
    top = page["slug"] if page["parent"] is None else page["parent"]
    return top if top in ("apps", "roadmap", "design", "download") else "docs"


def crumbs(page: dict, pages: dict[str, dict]) -> str:
    parts = ['<a href="/docs/">Docs</a>']
    parent = pages[page["parent"]] if page["parent"] else None
    if not parent or parent["meta"]["title"] != page["section"]:
        parts.append(esc(page["section"]))
    if parent:
        parts.append(f'<a href="{parent["url"]}">{esc(parent["meta"]["title"])}</a>')
    return " / ".join(parts)


def build_docs(shots: dict[str, dict]) -> tuple[dict[str, str], list[dict]]:
    nav = json.loads((CONTENT / "nav.json").read_text(encoding="utf-8"))["groups"]
    pages: dict[str, dict] = {}
    for path in sorted((CONTENT / "docs").glob("*.md")):
        meta, src = parse_front(path.read_text(encoding="utf-8"))
        body, heads, text = markdown(subst(src), shots)
        pages[path.stem] = {"slug": path.stem, "meta": meta, "body": body, "heads": heads, "text": text}
    def entries(group: dict) -> list[tuple[str, str | None]]:
        """The group's pages in reading order, each with its parent page (or None)."""
        out_: list[tuple[str, str | None]] = []
        for e in group["pages"]:
            if isinstance(e, str):
                out_.append((e, None))
            else:
                out_.append((e["page"], None))
                out_ += [(c, e["page"]) for c in e.get("children", [])]
        return out_

    listed = [slug for g in nav for slug, _ in entries(g)]
    if sorted(listed) != sorted(pages):
        raise SystemExit(f"nav.json and content/docs disagree: {sorted(set(listed) ^ set(pages))}")

    def url(slug: str) -> str:
        if slug == "download":
            return "/download/"
        return "/docs/" if slug == "index" else f"/docs/{slug}/"

    out: dict[str, str] = {}
    for group in nav:
        for slug, parent in entries(group):
            pages[slug].update(section=group["title"], url=url(slug), parent=parent)
    for idx, slug in enumerate(listed):
        page = pages[slug]
        title, summary = page["meta"]["title"], page["meta"]["summary"]
        def item(s: str, kids: list[str]) -> str:
            cur = ' aria-current="page"' if s == slug else ""
            label = esc(pages[s].get("meta", {}).get("nav") or pages[s]["meta"]["title"])
            sub = ""
            if kids:
                sub = '<ul class="sub">' + "".join(item(k, []) for k in kids) + "</ul>"
            return f'<li><a href="{url(s)}"{cur}>{label}</a>{sub}</li>'

        side = ['<nav class="side" id="docnav" aria-label="Documentation">']
        for group in nav:
            side.append(f'<details class="side-group" open><summary class="side-title">{esc(group["title"])}</summary><ul>')
            for e in group["pages"]:
                if isinstance(e, str):
                    side.append(item(e, []))
                else:
                    side.append(item(e["page"], e.get("children", [])))
            side.append("</ul></details>")
        side.append("</nav>")
        h2 = [(lvl, sid, t) for lvl, sid, t in page["heads"] if lvl in (2, 3)]
        toc = ""
        if len(h2) > 2:
            toc = ('<nav class="toc" aria-label="On this page"><h2 class="side-title">On this page</h2><ul>'
                   + "".join(f'<li class="l{lvl}"><a href="#{sid}">{esc(t)}</a></li>' for lvl, sid, t in h2)
                   + "</ul></nav>")
        pager = []
        if idx > 0:
            p = pages[listed[idx - 1]]
            pager.append(f'<a class="prev" href="{p["url"]}" rel="prev"><span>Previous</span>{esc(p["meta"]["title"])}</a>')
        if idx + 1 < len(listed):
            p = pages[listed[idx + 1]]
            pager.append(f'<a class="next" href="{p["url"]}" rel="next"><span>Next</span>{esc(p["meta"]["title"])}</a>')
        # the page's own h1 is not in the Markdown: the front matter title is it
        body = page["body"]
        edit = f"{REPO.removesuffix('/alder')}/alderlinux.github.io/edit/main/content/docs/{slug}.md"
        doc = f"""{head(title, summary, page["url"], og_type="article")}{header(nav_key(page))}
<div class="wrap docs">
<input type="checkbox" id="menu" class="menu-check" aria-label="Show the docs menu">
<label for="menu" class="menu-button" aria-hidden="true">Docs menu</label>
<aside class="sidebar">
<form class="search" role="search" data-search hidden><label class="sr" for="q">Search the docs</label><input id="q" type="search" placeholder="Search the docs" autocomplete="off" spellcheck="false"><ul class="results" data-results hidden></ul></form>
{chr(10).join(side)}
</aside>
<main id="main" class="doc" tabindex="-1">
<p class="crumbs">{crumbs(page, pages)}</p>
<h1>{esc(title)}</h1>
<p class="summary">{esc(summary)}</p>
{body}
<nav class="pager" aria-label="Pages">{"".join(pager)}</nav>
<p class="meta"><a href="{edit}">Edit this page on GitHub</a> · <a href="{REPO}/issues/new/choose">Report a problem</a></p>
</main>
{toc}
</div>
{FOOTER}<script src="/assets/search.js" defer></script>
{'<script src="/assets/slider.js" defer></script><script src="/assets/gallery.js" defer></script>' if 'data-gallery' in body else ''}
</body>
</html>
"""
        out[page["url"].lstrip("/") + "index.html"] = doc
    return out, list(pages.values())


def build_all() -> dict[str, str]:
    shots = load_shots()
    files = {"index.html": build_home(shots)}
    docs, pages = build_docs(shots)
    files.update(docs)
    # AppStream advertises /groves. Serve the same page without JavaScript,
    # retaining /docs/groves/ as the single canonical and searchable URL.
    files["groves/index.html"] = docs["docs/groves/index.html"]
    files["404.html"] = (
        head("Not found", "The page you asked for does not exist.", "/404.html", robots='<meta name="robots" content="noindex">\n')
        + header("") + """<main id="main" class="wrap narrow" tabindex="-1">
  <div class="hero">
    <h1>Nothing lives here.</h1>
    <p class="lede">The page you asked for does not exist. It may have moved: the homepage is short now, and the rest is in the docs.</p>
    <div class="actions"><a class="button" href="/docs/">Open the docs</a><a class="button quiet" href="/">Back to the homepage</a></div>
  </div>
</main>
""" + FOOTER + "</body>\n</html>\n")
    urls = ["/"] + [p["url"] for p in pages]
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                            + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    index = []
    for p in pages:
        index.append({"t": p["meta"]["title"], "u": p["url"], "h": "", "x": (p["meta"]["summary"] + " " + p["text"])[:4000]})
        # one entry per h2/h3, so a search can land on the section
        for lvl, sid, text in p["heads"]:
            if lvl in (2, 3):
                index.append({"t": p["meta"]["title"], "u": f'{p["url"]}#{sid}', "h": text, "x": ""})
    files["assets/search.json"] = json.dumps(index, separators=(",", ":"), ensure_ascii=False) + "\n"
    return files


GENERATED_DIRS = ("docs", "download")
GENERATED_FILES = ("index.html", "404.html", "sitemap.xml", "robots.txt", "assets/search.json")


def main() -> int:
    check = "--check" in sys.argv[1:]
    files = build_all()
    stale = []
    for rel, text in files.items():
        target = SITE / rel
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(rel)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
    present = set()
    for d in GENERATED_DIRS:
        present |= {str(p.relative_to(SITE)) for p in (SITE / d).rglob("*") if p.is_file()}
    extra = sorted(present - set(files))
    if check:
        if stale or extra:
            print("stale generated files (run python3 tools/build.py):", *stale, *[f"{e} (no source)" for e in extra], sep="\n  ")
            return 1
        print(f"{len(files)} generated files are up to date")
        return 0
    for e in extra:
        (SITE / e).unlink()
    for d in sorted((SITE / "docs").rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    print(f"built {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
