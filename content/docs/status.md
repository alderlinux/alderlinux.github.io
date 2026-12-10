---
title: Status
summary: What exists today, what is only a plan, and where each piece is tracked. Alder is pre-alpha and in Phase 0.
---

Alder is **pre-alpha**. It is in **Phase 0**: proving, on real hardware, that the plan holds. Nothing here can be installed as an operating system yet. The repository's [README]({{repo}}#what-is-real-today) keeps the authoritative list; this page is a reading of it.

## What exists

| Piece | State |
| --- | --- |
| [The plan]({{docsrc}}/README.md) | Architecture, roadmap, risks and draft RFCs. None accepted yet. |
| [Design]({{designsrc}}/README.md) | Design language v3 and its mockups, with the milestone images and their acceptance points. Pictures of a design, not of software. |
| [Image recipe]({{repo}}/tree/main/image) | A development recipe on Fedora's bootc base was built, installed to a disk image and booted in a virtual machine to Plasma's first-boot screen, and passed an update and rollback drill (A to B and back to A). |
| [Rust shell spike]({{repo}}/tree/main/crates) | The taskbar's state logic as a toolkit-free crate with tests, and the design tokens as typed values. Tested, not proved. |

## What does not exist yet

- A KWin session without Plasma's shell, a GTK taskbar on it, themed lock and login screens, a KWin effect and the text lab. These are the five [Phase 0 gates](/docs/roadmap/#the-five-gates).
- An installer, signed images, Alder's Settings and Welcome.
- A release of [Groves](/docs/groves/), which is specified and in development in [its own repository](https://github.com/alderlinux/groves).

## How to follow progress

- The [Phase 0 milestone]({{repo}}/milestone/1) lists the open work in pickup order.
- [Issues]({{issues}}) are the only intake channel and the only backlog.
- Decisions that are costly to reverse are written up as [RFCs]({{rfcs}}/README.md) first.
