---
title: Desktop
summary: The Alder desktop: one taskbar, a launcher, quick settings, notifications, the overview and the look. Designs, with screenshots of what runs so far.
nav: Desktop
---

The desktop is one docked taskbar along the bottom edge, a launcher in the middle of the screen, quick settings above the status icons, the notifications and the calendar behind the clock, and an overview of the workspaces. It is built on KWin and a GTK 4 shell written in Rust, and it is drawn in [design language v3](/docs/design/).

> **Mostly designs.** The large pictures are design mockups. Where a first form of a surface runs, its page also has screenshots, taken in a virtual machine and labelled as such. [Status](/docs/status/) lists what exists.

{{gallery 02-desk 10-desk-dark 07-overview}}

## The surfaces

| Surface | What it is |
| --- | --- |
| [Taskbar](/docs/taskbar/) | Launcher and workspaces on the left, apps in the middle, status and the clock on the right. |
| [Launcher](/docs/launcher/) | A search panel in the middle of the screen, and a full-screen grid of apps. |
| [Quick settings](/docs/quick-settings/) | Wi-Fi, Bluetooth, night light, dark style, power mode, brightness, volume and the music that is playing. |
| [Notifications](/docs/notifications/) | Toasts, the notification centre and the calendar. |
| [Wallpaper and appearance](/docs/appearance/) | Light and dark, the four dark palettes, the accents, frost and the wallpaper. |

## The overview

The overview shows the workspaces in a strip along the top and the current workspace's windows laid out below.
