#!/usr/bin/env python3
"""Make WOFF2 copies of the variable fonts, which are a quarter of the size of the TTFs.

    python3 tools/make-fonts.py

Reads site/assets/fonts/*.ttf (copied from alderlinux/alder by sync-design.py) and writes
the .woff2 beside them and removes the TTF, which the site no longer serves. The glyphs are not changed or subset. Needs: pip install fonttools brotli
"""
import pathlib
import sys

from fontTools.ttLib import TTFont

FONTS = pathlib.Path(__file__).resolve().parent.parent / "site" / "assets" / "fonts"


def main() -> int:
    for ttf in sorted(FONTS.glob("*.ttf")):
        ttf_size = ttf.stat().st_size
        font = TTFont(ttf)
        font.flavor = "woff2"
        out = ttf.with_suffix(".woff2")
        font.save(out)
        ttf.unlink()
        print(f"{out.name}: {ttf_size // 1024} KB -> {out.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
