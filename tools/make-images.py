#!/usr/bin/env python3
"""Make the site's pictures from the design v3 mockups.

    python3 tools/make-images.py <alder>/design/mockups

The mockups are 3456 x 2160 PNGs, 1 to 3 MB each. For every picture in
content/shots.json this writes AVIF and WebP at four widths into
site/assets/shots/, with the height every width shares recorded in
site/assets/shots/sizes.json so pages can reserve the space before the picture
loads. Nothing is cropped or recoloured. It also writes the social-card image.

Needs Pillow with AVIF support (Pillow 11.3 or later):  pip install Pillow
"""
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "assets" / "shots"
WIDTHS = (480, 960, 1440, 1920)
AVIF_QUALITY, WEBP_QUALITY = 52, 80


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    src = pathlib.Path(sys.argv[1])
    shots = json.loads((ROOT / "content" / "shots.json").read_text(encoding="utf-8"))["shots"]
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.iterdir():
        old.unlink()
    sizes = {}
    for shot in shots:
        image = Image.open(src / f"{shot['id']}.png").convert("RGB")
        w, h = image.size
        sizes[shot["id"]] = {"width": WIDTHS[-1], "height": round(WIDTHS[-1] * h / w)}
        for width in WIDTHS:
            small = image.resize((width, round(width * h / w)), Image.LANCZOS)
            small.save(OUT / f"{shot['id']}-{width}.avif", quality=AVIF_QUALITY, speed=4)
            small.save(OUT / f"{shot['id']}-{width}.webp", quality=WEBP_QUALITY, method=6)
    (OUT / "sizes.json").write_text(json.dumps(sizes, indent=1) + "\n", encoding="utf-8")

    card = Image.open(src / "02-desk.png").convert("RGB")
    card = card.resize((1200, 750), Image.LANCZOS).crop((0, 60, 1200, 690))
    card.save(OUT / "social-card.jpg", quality=84, optimize=True)
    print(f"wrote {len(shots)} pictures x {len(WIDTHS)} widths to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
