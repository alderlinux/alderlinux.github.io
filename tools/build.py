#!/usr/bin/env python3
"""Build the generated pages of alderlinux.dev into site/. Standard library only.

    python3 tools/build.py            write the pages, the sitemap and robots.txt into site/
    python3 tools/build.py --check    write nothing; exit 1 if what is committed is stale

Sources, all under content/:
  home.html        the body of the homepage; {{slider desktop}} and friends are replaced by sliders
  shots.json       the screenshots, grouped into sliders, with captions and alt text
  pages/<slug>.md  one page each, served at /<slug>/: front matter (title, summary, and optionally
                   the name of a slider shown above the text), then Markdown

The generated output is committed, so the deploy workflow stays a plain upload of site/.
tools/check.py checks the result.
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
VARS = {"repo": REPO, "issues": f"{REPO}/issues"}
DESCRIPTION = ("Alder Linux is a personal, opinionated Fedora-based atomic desktop with its own apps, "
               "and a separate Linux environment for each project.")
NAV = (("/#apps", "Apps", "apps"), ("/groves/", "Groves", "groves"), ("/updates/", "Updates", "updates"),
       ("/download/", "Download", "download"), ("/contribute/", "Contribute", "contribute"))

esc = html.escape


def attr(s: str) -> str:
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- pictures

def load_sliders() -> dict[str, list[dict]]:
    sliders = json.loads((CONTENT / "shots.json").read_text(encoding="utf-8"))["sliders"]
    sizes = json.loads((SITE / "assets/shots/sizes.json").read_text(encoding="utf-8"))
    return {name: [dict(shot, **sizes[shot["id"]]) for shot in shots] for name, shots in sliders.items()}


def load_apps() -> list[dict]:
    return json.loads((CONTENT / "shots.json").read_text(encoding="utf-8"))["apps"]


def slider(shots: list[dict], label: str) -> str:
    """A scrollable strip of screenshots. slider.js adds tabs/controls and lightbox."""
    def name(s: dict) -> str:  # named slides get tabs with these names, the others get arrows
        return f' data-name="{attr(s["name"])}"' if "name" in s else ""

    slides = []
    for i, s in enumerate(shots):
        full = f'/assets/shots/{s["id"]}-{s["width"]}.webp'
        loading = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
        slides.append(
            f'<figure class="slide" role="group"{name(s)} aria-roledescription="slide" aria-label="{i + 1} of {len(shots)}">'
            f'<a href="{full}"><img src="{full}" srcset="/assets/shots/{s["id"]}-720.webp 720w, {full} {s["width"]}w" '
            f'sizes="(min-width: 1000px) 960px, 96vw" width="{s["width"]}" height="{s["height"]}" '
            f'alt="{attr(s["alt"])}" decoding="async" {loading}></a>'
            f'<figcaption>{esc(s["caption"])}</figcaption></figure>'
        )
    return (f'<section class="slider" data-slider aria-roledescription="carousel" aria-label="{attr(label)}">'
            '<div class="slides" data-slides tabindex="0" role="group" aria-label="Screenshots: scroll sideways or use the arrow keys">'
            + "\n".join(slides) + "</div></section>")


SOON = "Not in the ISO yet"


def app_desk(sliders: dict[str, list[dict]]) -> str:
    """The apps on a small Alder desktop: the taskbar's radio buttons choose the open window. No script."""
    apps = load_apps()
    shots = {s["id"]: s for group in sliders.values() for s in group}
    icons, windows = [], []
    for i, a in enumerate(apps):
        s = shots[a["shot"]]
        full = f'/assets/shots/{s["id"]}-{s["width"]}.webp'
        soon = f' <span class="soon">{SOON}</span>' if a.get("soon") else ""
        loading = "" if i == 0 else ' loading="lazy"'
        icons.append(
            f'<label title="{attr(a["title"])}"><input type="radio" name="app" value="{a["id"]}"{" checked" if i == 0 else ""}>'
            f'<img src="/assets/icons/{a["id"]}.svg" width="44" height="44" alt="">'
            f'<span>{esc(a["title"])}</span></label>')
        windows.append(
            f'<article class="app app-{a["id"]}"><div class="app-words">'
            f'<div class="app-title-row"><h3>{esc(a["title"])}</h3>{soon}</div>'
            f'<p>{esc(a["text"])} <a class="link-arrow" href="/{a["id"]}/">More about {esc(a["title"])} <span aria-hidden="true">→</span></a></p></div>'
            f'<div class="app-window"><img src="{full}" srcset="/assets/shots/{s["id"]}-720.webp 720w, {full} {s["width"]}w" '
            f'sizes="(min-width: 1200px) 980px, 90vw" width="{s["width"]}" height="{s["height"]}" alt="{attr(s["alt"])}"{loading} decoding="async"></div></article>')
    return ('<div class="desk">' + "\n".join(windows)
            + '<fieldset class="taskbar"><legend class="sr">Choose an app</legend>' + "".join(icons) + "</fieldset></div>")


def app_switcher(current_slug: str, apps: list[dict]) -> str:
    """Sibling app links shown below the prose on each app page."""
    items = []
    for a in apps:
        active = ' aria-current="page"' if a["id"] == current_slug else ""
        items.append(
            f'<a href="/{a["id"]}/"{active}>'
            f'<img src="/assets/icons/{a["id"]}.svg" width="32" height="32" alt="">'
            f'<span>{esc(a["title"])}</span></a>'
        )
    return (
        '<nav class="app-suite" aria-label="Alder apps">'
        '<p class="eyebrow">Alder apps</p>'
        '<div class="app-suite-grid">' + "".join(items) + "</div></nav>"
    )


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


def markdown(src: str) -> tuple[str, list[tuple[str, str]]]:
    lines = src.split("\n")
    out: list[str] = []
    headings: list[tuple[str, str]] = []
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
            rendered = inline(text)
            if level == 2:
                headings.append((sid, re.sub(r"<[^>]+>", "", rendered)))
            out.append(f'<h{level} id="{sid}">{rendered}</h{level}>')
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
            inner, _ = markdown("\n".join(block))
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
    return "\n".join(out), headings


def subst(text: str) -> str:
    return re.sub(r"\{\{(repo|rfcs|docsrc|designsrc|issues)\}\}", lambda m: VARS[m.group(1)], text)


# ---------------------------------------------------------------- pages

def page(title: str, description: str, path: str, current: str, main: str, *, robots: str = "") -> str:
    full = title if title.startswith("Alder") else f"{title} | Alder Linux"
    url = BASE + path
    links = "\n        ".join(
        f'<a href="{href}"{" aria-current=\'page\'" if key == current else ""}>{label}</a>' for href, label, key in NAV)
    scripts = '<script src="/assets/site.js" defer></script>\n'
    if "data-slider" in main:
        scripts += '<script src="/assets/slider.js" defer></script>\n'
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
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/shots/social-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/alder-mark.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/Inter-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Fraunces-Variable.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem("alder-theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/tokens.css">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<header class="site-header" data-site-header>
  <div class="wrap top">
    <a class="name" href="/">
      <img class="mark-light" src="/assets/alder-mark.svg" width="28" height="28" alt="">
      <img class="mark-dark" src="/assets/alder-mark-light.svg" width="28" height="28" alt="">
      <span>Alder Linux</span>
    </a>
    <nav aria-label="Site">
        {links}
        <a href="{REPO}">GitHub</a>
    </nav>
    <button class="theme" type="button" data-theme-toggle hidden aria-label="Colour scheme: follows the system">Auto</button>
  </div>
</header>
<main id="main" tabindex="-1">
{main}
</main>
<div class="horizon" aria-hidden="true"></div>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <a class="footer-name" href="/">
        <img class="mark-light" src="/assets/alder-mark.svg" width="22" height="22" alt="">
        <img class="mark-dark" src="/assets/alder-mark-light.svg" width="22" height="22" alt="">
        <span>Alder Linux</span>
      </a>
      <p>Free software under GPL-3.0-only. An independent project, not affiliated with or endorsed by Fedora, Red Hat, KDE, GNOME, Google or Microsoft; their names are their trademarks. This site has no trackers and no cookies.</p>
    </div>
    <nav class="footer-links" aria-label="Footer">
      <a href="/download/">Download</a>
      <a href="/groves/">Groves</a>
      <a href="/updates/">Updates</a>
      <a href="/contribute/">Contribute</a>
      <a href="{REPO}">Source</a>
      <a href="{REPO}/issues">Issues</a>
      <a href="{REPO}/security/policy">Security</a>
    </nav>
  </div>
</footer>
{scripts}</body>
</html>
"""


def parse_front(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("a page needs a front matter block")
    meta = dict(re.match(r"(\w+):\s*(.*)", ln).groups() for ln in m.group(1).split("\n") if ln.strip())
    return meta, text[m.end():]


def build_all() -> dict[str, str]:
    sliders = load_sliders()
    apps = load_apps()
    app_slugs = {a["id"] for a in apps}
    home = subst((CONTENT / "home.html").read_text(encoding="utf-8"))
    home = re.sub(r"\{\{slider (\w+)\}\}", lambda m: slider(sliders[m.group(1)], "Screenshots"), home)
    home = home.replace("{{apps}}", app_desk(sliders))
    files = {"index.html": page("Alder Linux: one desktop, many groves", DESCRIPTION, "/", "home", home)}
    urls = ["/"]
    for path in sorted((CONTENT / "pages").glob("*.md")):
        meta, src = parse_front(path.read_text(encoding="utf-8"))
        slug, title = path.stem, meta["title"]
        is_app = slug in app_slugs
        top = slider(sliders[meta["slider"]], f"{title} screenshots") if "slider" in meta else ""
        icon = f'<img src="/assets/icons/{slug}.svg" width="76" height="76" alt="">' if (SITE / f"assets/icons/{slug}.svg").exists() else ""
        soon = f'<span class="soon">{esc(meta["status"])}</span>' if "status" in meta else ""
        head = (
            f'<div class="app-head">{icon}<div class="app-head-text"><h1>{esc(title)}</h1>{soon}</div></div>'
            if icon else f"<h1>{esc(title)}</h1>"
        )
        note = '<p class="note">Screenshots are development builds with sample data.</p>' if top else ""
        body_html, headings = markdown(subst(src))
        toc = ""
        if not top and len(headings) >= 2:
            toc_links = "".join(f'<a href="#{sid}">{esc(label)}</a>' for sid, label in headings)
            toc = f'<nav class="page-toc" aria-label="On this page"><span class="toc-label">On this page</span>{toc_links}</nav>\n'
        suite = f'\n{app_switcher(slug, apps)}' if is_app else ""
        kind = "page-app" if top else "page-doc"
        nav_current = "apps" if (is_app and slug != "groves") else slug
        main = (
            f'<article class="wrap page {kind}">\n'
            f'<header class="page-header">\n{head}\n<p class="summary">{esc(meta["summary"])}</p>\n{toc}</header>\n'
            f'{top}\n{note}\n<div class="prose">\n{body_html}\n</div>{suite}\n</article>'
        )
        files[f"{slug}/index.html"] = page(title, meta["summary"], f"/{slug}/", nav_current, main)
        urls.append(f"/{slug}/")
    files["404.html"] = page(
        "Not found", "The page you asked for does not exist.", "/404.html", "",
        '<article class="wrap page page-doc">\n<header class="page-header">\n<h1>Nothing lives here.</h1>\n'
        '<p class="summary">The page may have moved.</p>\n</header>\n'
        '<div class="prose"><p><a class="button" href="/">Back to the homepage</a></p></div>\n</article>',
        robots='<meta name="robots" content="noindex">\n')
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                            + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    return files


def main() -> int:
    check = "--check" in sys.argv[1:]
    files = build_all()
    stale = [rel for rel, text in files.items()
             if not (SITE / rel).exists() or (SITE / rel).read_text(encoding="utf-8") != text]
    extra = sorted(str(p.relative_to(SITE)) for p in SITE.rglob("*.html") if str(p.relative_to(SITE)) not in files)
    if check:
        if stale or extra:
            print("stale generated files (run python3 tools/build.py):", *stale, *[f"{e} (no source)" for e in extra], sep="\n  ")
            return 1
        print(f"{len(files)} generated files are up to date")
        return 0
    for rel, text in files.items():
        (SITE / rel).parent.mkdir(parents=True, exist_ok=True)
        (SITE / rel).write_text(text, encoding="utf-8")
    for rel in extra:
        (SITE / rel).unlink()
        if not any((SITE / rel).parent.iterdir()):
            (SITE / rel).parent.rmdir()
    print(f"built {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
