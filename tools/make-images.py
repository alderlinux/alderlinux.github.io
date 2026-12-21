#!/usr/bin/env python3
"""Make the site's screenshots from a checkout of alderlinux/alder.

    python3 tools/make-images.py ../alder

For every picture in content/shots.json this writes WebP at up to two widths into site/assets/shots/,
records the sizes in sizes.json so pages can reserve the space, and writes the social-card image.
Nothing is cropped or recoloured. Needs Pillow:  pip install Pillow
"""
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "assets" / "shots"
SMALL = 720


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    evidence = pathlib.Path(sys.argv[1]) / "docs" / "evidence"
    sliders = json.loads((ROOT / "content" / "shots.json").read_text(encoding="utf-8"))["sliders"]
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = {}
    for shot in (s for group in sliders.values() for s in group):
        image = Image.open(evidence / shot["src"]).convert("RGB")
        w, h = image.size
        sizes[shot["id"]] = {"width": w, "height": h}
        for width in (SMALL, w):
            small = image if width == w else image.resize((width, round(width * h / w)), Image.LANCZOS)
            small.save(OUT / f"{shot['id']}-{width}.webp", quality=86, method=6)
    (OUT / "sizes.json").write_text(json.dumps(sizes, indent=1) + "\n", encoding="utf-8")
    keep = {f"{i}-{w}.webp" for i, s in sizes.items() for w in (SMALL, s["width"])} | {"sizes.json", "social-card.jpg"}
    for old in OUT.iterdir():
        if old.name not in keep:
            old.unlink()
    card = Image.open(evidence / sliders["desktop"][0]["src"]).convert("RGB")
    card = card.resize((1200, 750), Image.LANCZOS).crop((0, 60, 1200, 690))
    card.save(OUT / "social-card.jpg", quality=86, optimize=True)
    print(f"wrote {len(sizes)} screenshots to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
