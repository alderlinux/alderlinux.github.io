#!/usr/bin/env python3
"""Check the site as it will be served. Standard library only; fetches nothing.

    python3 tools/check.py

Fails (exit 1) on: generated pages that are stale (see tools/build.py), an internal link, image,
script, stylesheet or #anchor that does not resolve, a duplicate id, an image without alt text or
dimensions, a request to another origin (the site makes none), a missing alt, a CNAME file (the
custom domain is set in the repository's Pages settings, not here), and a page or the whole
transfer over its budget.
"""
import gzip
import json
import pathlib
import re
import subprocess
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PAGE_BUDGET = 40_000       # bytes of gzipped HTML + CSS + JS the homepage loads, excluding images and fonts
HOME_IMAGE_BUDGET = 400_000  # bytes of each large homepage image as the browser would pick it at 1440 px


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.errors = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "img":
            if a.get("alt") is None:
                self.errors.append(f"img without alt: {a.get('src')}")
            if not (a.get("width") and a.get("height")):
                self.errors.append(f"img without width and height: {a.get('src')}")
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        for key in ("srcset",):
            if a.get(key):
                self.refs += [part.split()[0] for part in a[key].split(",")]
        if tag == "meta" and a.get("property") in ("og:image", "og:url"):
            self.refs.append(a["content"])


def main() -> int:
    problems = []
    build = subprocess.run([sys.executable, str(ROOT / "tools" / "build.py"), "--check"], capture_output=True, text=True)
    if build.returncode:
        problems.append(build.stdout.strip() or build.stderr.strip())
    if (SITE / "CNAME").exists():
        problems.append("site/CNAME exists: the custom domain is configured in the Pages settings")
    pages = sorted(SITE.rglob("*.html"))
    parsed = {}
    for path in pages:
        p = Page()
        p.feed(path.read_text(encoding="utf-8"))
        parsed[path] = p
        rel = path.relative_to(SITE)
        problems += [f"{rel}: {e}" for e in p.errors]
        dup = {i for i in p.ids if p.ids.count(i) > 1}
        problems += [f"{rel}: duplicate id {i}" for i in sorted(dup)]

    def resolve(url_path: str):
        t = SITE / unquote(url_path.lstrip("/"))
        if t.is_dir():
            t = t / "index.html"
        return t if t.is_file() else None

    for path, p in parsed.items():
        rel = path.relative_to(SITE)
        for ref in p.refs:
            u = urlparse(ref)
            if u.scheme in ("http", "https"):
                if u.netloc == "alderlinux.dev":
                    u = u._replace(scheme="", netloc="")
                else:
                    continue
            elif u.scheme:
                continue
            if u.path and not u.path.startswith("/"):
                problems.append(f"{rel}: relative link {ref} (use root-absolute paths)")
                continue
            target = path if not u.path else resolve(u.path)
            if target is None:
                problems.append(f"{rel}: broken link {ref}")
            elif u.fragment and target.suffix == ".html":
                tp = parsed.get(target) or Page()
                if target not in parsed:
                    tp.feed(target.read_text(encoding="utf-8"))
                if u.fragment not in tp.ids:
                    problems.append(f"{rel}: no #{u.fragment} in {target.relative_to(SITE)}")
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"(?:src|href)=\"(https?://[^\"]+)\"", text):
            tag = text[max(0, m.start() - 20):m.start()]
            if re.search(r"<(?:script|img|link[^>]*rel=\"(?:stylesheet|preload)\")", text[max(0, m.start() - 120):m.start()]) and "alderlinux.dev" not in m.group(1):
                problems.append(f"{rel}: loads {m.group(1)} from another origin")

    # budgets
    def gz(*names):
        return sum(len(gzip.compress((SITE / n).read_bytes(), 9)) for n in names)
    weight = gz("index.html", "assets/site.css", "assets/tokens.css", "assets/site.js", "assets/slider.js")
    if weight > PAGE_BUDGET:
        problems.append(f"homepage HTML+CSS+JS is {weight} bytes gzipped, over {PAGE_BUDGET}")
    sizes = json.loads((SITE / "assets/shots/sizes.json").read_text(encoding="utf-8"))
    welcome_w = sizes["desktop-welcome"]["width"]
    for name in ("assets/fen-retreat.webp", f"assets/shots/desktop-welcome-{welcome_w}.webp"):
        size = (SITE / name).stat().st_size
        if size > HOME_IMAGE_BUDGET:
            problems.append(f"{name} is {size} bytes, over {HOME_IMAGE_BUDGET}")
    for img in (SITE / "assets/shots").glob("*"):
        if img.stat().st_size > 400_000:
            problems.append(f"{img.name} is over 400 kB")
    if problems:
        print(*problems, sep="\n")
        return 1
    print(f"ok: {len(pages)} pages, links, anchors, ids, images; homepage {weight} B gzipped (HTML+CSS+JS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
