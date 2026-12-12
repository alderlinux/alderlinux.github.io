---
title: Terminal
summary: The terminal of the Alder desk: tabs in the host or in any grove, splits, a palette and a quick terminal. On VTE; the new design is not built yet.
---

The terminal is where commands run: on the host for the system, and in a [grove](/docs/groves/) for development. A new tab opens in the host or in any grove from one list, and a tab is named for the grove it runs in. Splits put a build, a watcher and a server side by side. The palette starts a tab, a split or an update, or repeats a command from this shell's history. The quick terminal drops down over any window from a shortcut. A compiler error in the output is underlined and opens the file at that line.

Alder Terminal is planned as the one terminal of the desk, with Ghostty leaving the image. It is built on VTE, GTK 4's terminal widget, with Alder's tabs, splits and palette around it. New windows open in your default grove; "Terminal (Alder system)" opens the host. Groves opens a grove in this same terminal.

> **A design, not an app.** The terminal described here is drawn in the mockups below and has not been built.

{{gallery 16-terminal 16b-terminal-splits-dark 16c-terminal-new-tab 16d-terminal-settings 16e-terminal-palette 16f-terminal-quick-dark 16g-terminal-first-run}}
