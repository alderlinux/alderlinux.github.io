---
title: App suite
summary: See running builds of Files, Editor, Terminal, Groves and Monitor alongside the designs.
nav: App suite
---

Files, Terminal, Editor and Groves are installed in the Alder image, and Monitor is not yet. The pictures below are headless GTK builds running with sample data, not an installed desktop. For pictures of the installed apps in a virtual machine, see [Status](/docs/status/#in-the-image).

{{gallery monitor-build-light files-tabs-light editor-quick-light terminal-path-light groves-overview-light}}

## The suite

Open an app’s page to compare the running build with the design. Each guide has screenshots in light and warm charcoal.

| App | What it does | What runs today |
| --- | --- | --- |
| [Groves](/docs/groves/) | Development environments, as cards. | Preinstalled. Grove cards, resource details and a New grove dialog; a grove has not yet been created in an installed image. |
| [Files](/docs/files/) | Browse folders and open files. | In the image, the default for folders. Tabs, grid and list views, Git status, copy, move, rename and Trash as undoable jobs, bookmarks. |
| [Terminal](/docs/terminal/) | Run shells side by side. | In the image. Host shells, tabs, splits, search, command status, file path hints, an F12 quick terminal, copy and paste. |
| [Editor](/docs/editor/) | Write notes and edit code. | In the image, the default for text. Opens and saves real files; quick open, outlines, find and replace, Markdown preview and focus mode. |
| [Monitor](/docs/monitor/) | See what the computer is doing, by app and by grove. | Not in the image yet. Live machine readings, searchable groups and a [minute of processor use](/docs/monitor/#where-the-minute-went) with simulated groves. |

## The rest of the desk

[Settings](/docs/settings/) covers the desktop, hardware and accounts. The [default apps RFC]({{rfcs}}/2026-12-10-default-apps.md) describes the plans for the other everyday apps. See [Status](/docs/status/) for what has run in an Alder image. The pinned taskbar apps are Files, Terminal, Editor and Settings.
