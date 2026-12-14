---
title: Launcher
summary: Search from the keyboard or browse a full-screen grid of apps.
---

Press `Super` or click the Alder mark to open the launcher. Start typing to look for apps, files, settings and open windows. Use the arrow keys to choose a result, Enter to open it and Escape to close the panel.

## Find a grove

Search for `rust` in the example below. The first result is the grove itself. The second is Builder, an app from that grove. Press Tab to move through the filters, or Shift+Tab to go back. If the Groves service doesn’t answer, the launcher skips its filter.

{{gallery launcher-grove-light launcher-grove-dark}}

## Browse all apps

Click the grid button beside the Alder mark to see all apps. Look for a small letter on the corner of an icon. Here **R** connects Builder to the `rust` grove, and **W** connects Sketch to `work`.

{{gallery launcher-grid-light launcher-grid-dark}}

These [running launcher screenshots]({{repo}}/blob/5141a1ea889ec5e74b2d51f5de89b3e0c53ab7f1/docs/evidence/shell/2026-12-14-954-launcher.md) use sample app entries and a simulated Groves service in a headless Wayland session. The search images are cropped to the panel area. This check didn’t launch or export any apps.

## Earlier builds and the design

The first pair shows an earlier build in a virtual machine with live results. The next three pictures are designs. Compare the planned actions for a grove with the [running search panel](#find-a-grove) above.

{{gallery ev-launcher-search ev-launcher-grid 04-launcher 04b-launcher-fullscreen 08e-groves-launcher}}
