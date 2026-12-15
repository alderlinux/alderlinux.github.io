#!/usr/bin/env python3
"""Make the site's pictures from the design v3 mockups.

    python3 tools/make-images.py <alder>/design/mockups [--groves=<groves>/docs/screenshots]
                                    [--evidence=<a folder with the PNGs of alder's docs/evidence/m1 and m2>]
                                    [--apps=<alder>/docs/evidence/apps] [--groves-current=<earlier fixtures>]
                                    [--groves-native=<native window fixtures>]
                                    [--shell=<alder>/docs/evidence/shell] [--all]
    python3 tools/make-images.py --native=<folder of separately rendered high-density app PNGs>
                                --revision=<full Alder commit for one capture set>

The mockups are 3456 x 2160 PNGs, 1 to 3 MB each. For every picture in
content/shots.json this writes AVIF and WebP at four widths into
site/assets/shots/, with the height every width shares recorded in
site/assets/shots/sizes.json so pages can reserve the space before the picture
loads. Nothing is cropped or recoloured. Only pictures that are not in sizes.json yet are made,
so adding a shot leaves the others byte for byte as they were; --all makes again every one whose source folder is given. A shot
with a "from" key is a screenshot from that folder (Groves, VM, shell or headless apps);
it gets only the widths it can fill. "file"
names its PNG when that differs from the id. It also writes the social-card image.

Needs Pillow with AVIF support (Pillow 11.3 or later):  pip install Pillow
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "assets" / "shots"
WIDTHS = (480, 960, 1440, 1920)
AVIF_QUALITY, WEBP_QUALITY = 52, 80


def native(folder: pathlib.Path, revision: str) -> None:
    """Keep original pixels out of regular srcsets and the incremental thumbnail build."""
    spec = json.loads((ROOT / 'content/native.json').read_text())
    sizes = json.loads((OUT / 'sizes.json').read_text())
    revisions = spec['revisions']
    if revision not in revisions:
        raise SystemExit(f'No native captures pinned to {revision}')
    # Multiple builds share PNG stems. Never use one folder for all revisions.
    for base, stem in revisions[revision].items():
        for scheme in ('light', 'dark'):
            sid = f'{base}-{scheme}'
            size = sizes[sid]
            expected = (size['width'] * spec['scale'], size['height'] * spec['scale'])
            with Image.open(folder / f'{stem}-{scheme}.png') as image:
                if image.size != expected:
                    raise ValueError(f'{sid}: expected {expected}, got {image.size}')
                dest = OUT / f'{sid}-{image.width}.webp'
                image.save(dest, lossless=True, method=5)
                print(dest.name, dest.stat().st_size)


def main() -> int:
    if any(arg.partition('=')[0] == '--native' for arg in sys.argv[1:]):
        parser = argparse.ArgumentParser()
        parser.add_argument('--native', type=pathlib.Path, required=True)
        parser.add_argument('--revision', required=True)
        options = parser.parse_args()
        native(options.native, options.revision)
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    everything = "--all" in sys.argv[1:]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    src = {"mockups": pathlib.Path(args[0])}
    for a in sys.argv[1:]:
        if a.startswith("--groves="):
            src["groves"] = pathlib.Path(a.split("=", 1)[1])
        elif a.startswith("--groves-current="):
            src["groves-current"] = pathlib.Path(a.split("=", 1)[1])
        elif a.startswith("--groves-native="):
            src["groves-native"] = pathlib.Path(a.split("=", 1)[1])
        elif a.startswith("--evidence="):
            src["evidence"] = pathlib.Path(a.split("=", 1)[1])
        elif a.startswith("--apps="):
            src["apps"] = pathlib.Path(a.split("=", 1)[1])
        elif a.startswith("--shell="):
            src["shell"] = pathlib.Path(a.split("=", 1)[1])
    shots = json.loads((ROOT / "content" / "shots.json").read_text(encoding="utf-8"))["shots"]
    OUT.mkdir(parents=True, exist_ok=True)
    sizes_path = OUT / "sizes.json"
    sizes = json.loads(sizes_path.read_text(encoding="utf-8")) if sizes_path.exists() else {}
    made = 0
    for shot in shots:
        if shot["id"] in sizes and not everything:
            continue
        origin = shot.get("from", "mockups")
        if origin not in src:
            print(f"skipped {shot['id']}: no source folder for '{origin}'", file=sys.stderr)
            continue
        image = Image.open(src[origin] / f"{shot.get('file', shot['id'])}.png")
        image = image.convert("RGBA" if "A" in image.mode else "RGB")
        w, h = image.size
        widths = tuple(x for x in WIDTHS if x <= w) or (w,)
        if w not in widths and w < WIDTHS[-1] and w > widths[-1]:
            widths += (w,)
        sizes[shot["id"]] = {"width": widths[-1], "height": round(widths[-1] * h / w)}
        if widths != WIDTHS:
            sizes[shot["id"]]["widths"] = list(widths)
        for width in widths:
            small = image if width == w else image.resize((width, round(width * h / w)), Image.LANCZOS)
            small.save(OUT / f"{shot['id']}-{width}.avif", quality=AVIF_QUALITY, speed=4)
            small.save(OUT / f"{shot['id']}-{width}.webp", quality=WEBP_QUALITY, method=6)
        made += 1
    sizes_path.write_text(json.dumps(sizes, indent=1) + "\n", encoding="utf-8")

    if everything or not (OUT / "social-card.jpg").exists():
        card = Image.open(src["mockups"] / "02-desk.png").convert("RGB")
        card = card.resize((1200, 750), Image.LANCZOS).crop((0, 60, 1200, 690))
        card.save(OUT / "social-card.jpg", quality=84, optimize=True)
    print(f"wrote {made} new pictures to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
