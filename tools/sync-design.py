#!/usr/bin/env python3
"""Copy the design files this site uses from a checkout of alderlinux/alder.

    python3 tools/sync-design.py ../alder

The tokens are the single source of the site's colours, radii and type, and the
mockups are the approved pictures of design v3, copied as they are. The
site follows the visitor's light or dark preference, so the generated
`.theme-dark` block is repeated inside a `prefers-color-scheme` media query.
The commit the files came from is recorded in site/assets/DESIGN_COMMIT.
"""
import pathlib
import re
import shutil
import subprocess
import sys

FILES = {
    "design/assets/alder-mark.svg": "alder-mark.svg",
    "design/assets/alder-mark-light.svg": "alder-mark-light.svg",
    "design/assets/wallpapers/fen-dawn.svg": "fen-dawn.svg",
    "design/assets/wallpapers/fen-dusk.svg": "fen-dusk.svg",
    "design/fonts/Inter-Variable.ttf": "fonts/Inter-Variable.ttf",
    "design/fonts/Inter-OFL.txt": "fonts/Inter-OFL.txt",
    "design/fonts/Fraunces-Variable.ttf": "fonts/Fraunces-Variable.ttf",
    "design/fonts/Fraunces-OFL.txt": "fonts/Fraunces-OFL.txt",
}

# The mockups the site shows, in design/mockups/. The first is the hero.
MOCKUPS = [
    "02-desk",
    "04-launcher",
    "05-quick-settings",
    "07-overview",
    "10-desk-dark",
    "08-groves",
]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    source = pathlib.Path(sys.argv[1]).resolve()
    assets = pathlib.Path(__file__).resolve().parent.parent / "site" / "assets"
    for src, dst in FILES.items():
        target = assets / dst
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / src, target)

    mockups = assets / "mockups"
    mockups.mkdir(exist_ok=True)
    for old in mockups.glob("*.png"):
        old.unlink()
    for name in MOCKUPS:
        shutil.copyfile(source / "design/mockups" / f"{name}.png", mockups / f"{name}.png")

    css = (source / "design/mockups/src/tokens.css").read_text(encoding="utf-8")
    dark = re.search(r"\.theme-dark \{(.*?)\n\}", css, re.S)
    if dark is None:
        print("tokens.css has no .theme-dark block", file=sys.stderr)
        return 1
    css += (
        "\n/* Added by tools/sync-design.py: follow the visitor's preference. */\n"
        "@media (prefers-color-scheme: dark) {\n  :root {"
        + dark.group(1).replace("\n", "\n  ")
        + "\n  }\n}\n"
    )
    (assets / "tokens.css").write_text(css, encoding="utf-8")

    commit = subprocess.run(
        ["git", "-C", str(source), "rev-parse", "HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    (assets / "DESIGN_COMMIT").write_text(commit + "\n", encoding="utf-8")
    print(f"synced design files from alderlinux/alder@{commit[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
