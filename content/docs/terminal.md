---
title: Terminal
summary: Alder Terminal runs shells in tabs and split panes. See search results and command status in a running build.
---

Split a tab to keep a build, a watcher and a server in view. Press **Ctrl+Shift+F** to search the focused pane. The marks on the edge show where to look, and Enter takes you to the next match.

{{gallery terminal-search-light terminal-search-dark}}

These [headless screenshots]({{repo}}/blob/f1af6307a4a6398253bb6f5969b0f11b9cef349f/docs/evidence/apps/terminal/README.md) show the GTK app replaying recorded output in VTE. The search results are real. Separate tests ran Bash in independent panes on the host. The [grove](/docs/groves/) names here are examples; [live grove sessions]({{issues}}/439) are still to come.

## See which command failed

A red bar marks the failed test. Its exit status is on the right. The next run passed, so its bar is green.

{{gallery terminal-blocks-light terminal-blocks-dark}}

These [recorded examples]({{repo}}/blob/39a1ba6b2e9323c19e64a20b6735f1cb95e97e0a/docs/evidence/apps/terminal/README.md) use sample timings. In a live shell, Terminal relies on the marks VTE receives. When it can identify the output reliably, hover over the block and choose **Copy output**. Without marks, the gutter stays empty.

## The design

The first drawing shows a **Run again** button that was dropped from the design. Terminal never runs commands from displayed text. The plans include a command palette, a quick terminal that drops down over a window, and links from compiler errors to the line in [Editor](/docs/editor/).

{{gallery 16-terminal 16b-terminal-splits-dark 16c-terminal-new-tab 16d-terminal-settings 16e-terminal-palette 16f-terminal-quick-dark 16g-terminal-first-run}}
