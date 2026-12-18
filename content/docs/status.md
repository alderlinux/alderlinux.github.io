---
title: Status
summary: What exists today, what is only a plan, and where each piece is tracked. Alder is pre-alpha and in Phase 0.
---

Alder is **pre-alpha**, in **Phase 0**. There is no public image to install. A [private offline installation](/download/) reached the Alder desktop twice without the installer attached. The other disk stayed intact. We tried Welcome, the launcher, Calculator and Quick Settings. The same ISO failed with less memory, and we found problems with storage and the default login session. The development builds below are separate tests.

## Running apps

[Files](/docs/files/) browses local folders and shows Git status. [Editor](/docs/editor/) supports focus mode, find and replace, a live Markdown preview and a code outline in sample documents. [Terminal](/docs/terminal/) runs host shells in separate panes, searches their output and shows command status when the shell provides it. It [asks before closing]({{repo}}/blob/7cfca89d4a1f700f925eb207fb2a5c56fa8aae83/docs/evidence/apps/terminal/README.md#confirm-before-closing-759) when work might still be running.

[Monitor](/docs/monitor/) reads processor, memory, network and storage figures on a development machine. Its Apps & groves page can search, sort and expand groups. The new [Processor page](/docs/monitor/#where-the-minute-went) shows how the last minute breaks down by grove, apps and system. The groves in the screenshots are simulated.

The [app screenshots](/docs/apps/) show the running GTK windows with sample data in a headless Wayland session. They do not show an installed desktop. The [capture notes]({{repo}}/tree/784ced6ff1d901d03924437a8763c9ee505c5e93/docs/evidence/apps) explain what was tested separately.

## What has run, in a virtual machine

These tests used QEMU/KVM with software rendering. They do not replace the checks on reference hardware.

| Piece | State |
| --- | --- |
| The image | A Fedora bootc 45 image was built, installed with `bootc install` and booted. |
| Update and rollback | The A to B to A drill passed: update to a second image, boot it, roll back to the first, and a file created along the way was intact. |
| A KWin session without Plasma's shell | KWin 6.8.4 ran a usable Wayland session with no `plasmashell` (gate 1 of 5, passed in the VM). |
| A taskbar on it | A GTK 4 taskbar in Rust, on layer-shell, grouped the real windows from KWin's window list. A click focuses or minimises, a closed window's icon goes, and a killed taskbar came back with the windows untouched (gate 2, passed in the VM). That first test used an unstyled bar. |
| Shell and apps | [Launcher and quick settings]({{docsrc}}/evidence/m1/README.md), then [notifications, previews, the lock screen and Groves]({{docsrc}}/evidence/m2/README.md) ran in development images. |

The gates and their evidence are tracked in the [gate issues]({{repo}}/issues?q=is%3Aissue+label%3Agate), starting with [gate 1]({{issues}}/79) and [gate 2]({{issues}}/80).

## What else exists

| Piece | State |
| --- | --- |
| [The plan]({{docsrc}}/README.md) | Architecture, roadmap, risks and RFCs. Each RFC records its status. |
| [Design]({{designsrc}}/README.md) | Design language v3 and its mockups, with the milestone images and their acceptance points. Pictures of a design, not of software. |
| [Shell model]({{repo}}/tree/main/crates) | The taskbar's state logic as a toolkit-free crate with tests, and the design tokens as typed values. Tested, not proved. |

## What has not been done

- **Reference hardware.** VM captures cannot establish text quality, motion, display scaling or sleep and wake behaviour on a laptop.
- **App replacement.** The image checks for [Files]({{issues}}/410), [Editor]({{issues}}/394), [Terminal]({{issues}}/377) and [Monitor]({{issues}}/360) are separate from running each app on its own.
- **Release.** The [Phase 0 gates]({{issues}}/16) still need evidence before Alder moves on.

## How to follow progress

- The [Phase 0 milestone]({{repo}}/milestone/1) lists the open work in pickup order.
- [Issues]({{issues}}) are the only intake channel and the only backlog.
- Decisions that are costly to reverse are written up as [RFCs]({{rfcs}}/README.md) first.
