---
title: Status
summary: What exists today, what is only a plan, and where each piece is tracked. Alder is pre-alpha and in Phase 0.
---

Alder is **pre-alpha**. It is in **Phase 0**: proving, on real hardware, that the plan holds. So far it has run in a virtual machine only. Nothing here can be installed as an operating system yet. The repository's [README]({{repo}}#what-is-real-today) keeps the authoritative list; this page is a reading of it.

## What has run, in a virtual machine

Phase 0 has started, and everything below ran in a virtual machine (QEMU/KVM, software rendering), not on real hardware.

| Piece | State |
| --- | --- |
| The image | A Fedora bootc 45 image was built, installed with `bootc install` and booted. |
| Update and rollback | The A to B to A drill passed: update to a second image, boot it, roll back to the first, and a file created along the way was intact. |
| A KWin session without Plasma's shell | KWin 6.8.4 ran a usable Wayland session with no `plasmashell` (gate 1 of 5, passed in the VM). |
| A taskbar on it | A GTK 4 taskbar in Rust, on layer-shell, grouped the real windows from KWin's window list. A click focuses or minimises, a closed window's icon goes, and a killed taskbar came back with the windows untouched (gate 2, passed in the VM). **It is deliberately unstyled:** it is not the designed taskbar. |

The gates and their evidence are tracked in the [gate issues]({{repo}}/issues?q=is%3Aissue+label%3Agate), starting with [gate 1]({{issues}}/79) and [gate 2]({{issues}}/80).

## What else exists

| Piece | State |
| --- | --- |
| [The plan]({{docsrc}}/README.md) | Architecture, roadmap, risks and draft RFCs. None accepted yet. |
| [Design]({{designsrc}}/README.md) | Design language v3 and its mockups, with the milestone images and their acceptance points. Pictures of a design, not of software. |
| [Shell model]({{repo}}/tree/main/crates) | The taskbar's state logic as a toolkit-free crate with tests, and the design tokens as typed values. Tested, not proved. |

## What has not been done

- **Real hardware.** Nothing has run on a reference machine yet, so lid, sleep, a second monitor, a screen share, a GPU and fractional scaling are untested.
- Notifications, the wallpaper, and Alder's lock and login screens.
- The styled shell: the taskbar's look, frost, previews, workspaces, and the theme for other people's apps.
- Gates 3 (lock and login), 4 (a KWin effect) and 5 (the text lab).
- An installer, signed images, Alder's Settings and Welcome.
- Groves inside the image. [Groves](/docs/groves/) is specified and in development in [the Alder repository](https://github.com/alderlinux/alder/tree/main/apps/groves).
- **In progress:** NVIDIA and proprietary Wi-Fi and Bluetooth drivers in the image, so hardware works with nothing to install. Not landed yet.

## How to follow progress

- The [Phase 0 milestone]({{repo}}/milestone/1) lists the open work in pickup order.
- [Issues]({{issues}}) are the only intake channel and the only backlog.
- Decisions that are costly to reverse are written up as [RFCs]({{rfcs}}/README.md) first.
