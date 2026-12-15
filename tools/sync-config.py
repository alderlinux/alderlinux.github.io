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
summary: Alder’s desktop configuration keys, their types and defaults, and how the TOML files fit together.
---

Alder reads desktop preferences from `~/.config/alder/`, one TOML file per area. You can keep these files in a dotfiles repository. For example, to set taskbar pins and window behaviour, use `desk.toml`:

```toml
# ~/.config/alder/desk.toml
[taskbar]
pins = ["systemsettings", "org.mozilla.firefox"]

[windows]
buttons_right = ["minimize", "maximize", "close"]
double_click = "maximize"
focus = "click"
```

- **Every key is optional.** Your value takes precedence over `/etc/alder/`, then `/usr/share/alder/defaults/`, then the built-in default. A list replaces the list beneath it.
- **On reload**, an invalid value keeps its last good setting. If the file cannot be parsed, the previous settings stay in effect.
- **Keep the TOML**, not the derived files listed below. Alder can regenerate those files.

Alder is in pre-alpha. These keys can change. The tables come from [Alder’s configuration schemas]({{repo}}/blob/main/docs/reference/configuration.md). A key listed here does not guarantee a Settings control or live reload in every app.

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
