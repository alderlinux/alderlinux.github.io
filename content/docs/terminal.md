---
title: Terminal
summary: Alder Terminal, the terminal in the Alder image: tabs, split panes, an F12 quick terminal, search and command status.
---

Alder Terminal is the desk’s terminal in the Alder image. Press **F12** for a quick terminal that appears over your windows, and **Ctrl+Shift+C** and **Ctrl+Shift+V** to copy and paste. Split a tab to keep a build, a watcher and a server in view. Press **Ctrl+Shift+F** to search the focused pane. The marks on the edge show where to look, and Enter takes you to the next match.

{{gallery terminal-search-light terminal-search-dark}}

These [headless screenshots]({{repo}}/blob/f1af6307a4a6398253bb6f5969b0f11b9cef349f/docs/evidence/apps/terminal/README.md) show the GTK app replaying recorded output in VTE. The search results are real. Separate tests ran Bash in independent panes on the host. The [grove](/docs/groves/) names here are examples. Terminal has also opened real groves in a development virtual machine, and the [evidence notes]({{repo}}/blob/main/docs/evidence/apps/terminal/README.md) say what was and wasn’t run.

## See which command failed

A red bar marks the failed test. Its exit status is on the right. The next run passed, so its bar is green.

{{gallery terminal-blocks-light terminal-blocks-dark}}

These [recorded examples]({{repo}}/blob/39a1ba6b2e9323c19e64a20b6735f1cb95e97e0a/docs/evidence/apps/terminal/README.md) use sample timings. In a live shell, Terminal relies on the marks VTE receives. When it can identify the output reliably, hover over the block and choose **Copy output**. Without marks, the gutter stays empty.

## Follow a compiler error

Point at the underlined path. Terminal offers to open `preview.rs` at line 112 in [Editor](/docs/editor/). It only asks another app to open the file when you hold **Ctrl** and click.

{{gallery terminal-path-light terminal-path-dark}}

The [test]({{repo}}/blob/784ced6ff1d901d03924437a8763c9ee505c5e93/docs/evidence/apps/terminal/README.md#paths-in-output-373) checked the file, line and column in the request. It used recorded output and a stand-in for the receiving app. It didn’t open a real file. Terminal leaves out the link when it can’t verify the path, including in a grove’s shared Projects folder.

## The design

The first drawing shows a **Run again** button that was dropped from the design. Terminal never runs commands from displayed text. The plans include a command palette and a quick terminal that drops down over a window.

{{gallery 16-terminal 16b-terminal-splits-dark 16c-terminal-new-tab 16d-terminal-settings 16e-terminal-palette 16f-terminal-quick-dark 16g-terminal-first-run}}
