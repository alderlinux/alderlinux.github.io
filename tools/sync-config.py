#!/usr/bin/env python3
"""Builds content/docs/configuration.md from the reference page that `cargo xtask config-docs`
generates in a checkout of alderlinux/alder (docs/reference/configuration.md).

    python3 tools/sync-config.py ../alder           # write the page
    python3 tools/sync-config.py ../alder --check   # fail if the page is out of date

The introduction is written here; everything from the first area heading on is the generated text.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "content/docs/configuration.md"

INTRO = """---
title: Configuration reference
summary: Every setting Alder has, in plain text files in one folder: its type, default and meaning.
---

Alder's whole desktop lives in `~/.config/alder`: one small TOML file per area. Any dotfiles tool can carry that folder from one machine to another. Settings writes the same files, so a change made in either place shows in the other, and Settings keeps your comments.

```toml
# ~/.config/alder/desk.toml
[taskbar]
pins = ["systemsettings", "org.mozilla.firefox"]

[windows]
buttons_right = ["minimize", "maximize", "close"]
double_click = "maximize"
focus = "click"
```

- **Every key is optional.** A key you leave out has its default.
- **Layers.** `~/.config/alder/` is yours, `/etc/alder/` is an administrator's, and the image's defaults are in `/usr/share/alder/defaults/`. Yours wins.
- **A mistake is named, not fatal.** A wrong value is ignored and the desk keeps the last good one. Alder says which file, line and key.
- **Changes apply live.** Save the file and the desk follows.
- **Keep the TOML.** The derived files at the end of this page are rewritten at sign-in and on every change; leave them out of a dotfiles repository.

Alder is pre-alpha. These keys are not stable until a release reads them. The page is generated from the schemas the desk validates with, so it matches the code; the source is [`docs/reference/configuration.md`]({{repo}}/blob/main/docs/reference/configuration.md).

"""


def build(alder: pathlib.Path) -> str:
    text = (alder / "docs/reference/configuration.md").read_text()
    body = text[text.index("\n## ") + 1 :]
    return INTRO + body


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = build(pathlib.Path(args[0]))
    if "--check" in sys.argv:
        if PAGE.read_text() != text:
            print("content/docs/configuration.md is out of date: run tools/sync-config.py")
            return 1
        return 0
    PAGE.write_text(text)
    print(PAGE.relative_to(ROOT))
    return 0


sys.exit(main())
