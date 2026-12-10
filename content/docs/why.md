---
title: Why Alder
summary: The idea in one page, and the five promises that follow from it.
---

Shipping an operating system is no longer the hard part: a bootable, atomically updated system can be described as a container image on top of a maintained base. The desktop is where the work is, and a complete compositor and a mature toolkit already exist. What is missing on Linux is **one considered design applied end to end**, and the finish that comes from tuning and measuring it on particular machines.

That layer is small enough for a small team, and it is the one Alder writes. Everything underneath it is reused: [see the stack](/docs/architecture/).

## Updates you can undo

The system is one signed image. A new one is downloaded and verified in the background and applies when you restart. The previous one stays on disk, and going back is one click. [Updates and rollback](/docs/updates/)

## Groves

Development happens in groves: Ubuntu, Fedora, Arch or Debian environments, each a card with a terminal, an editor, an update button and a way to rebuild it without losing your work. [Groves](/docs/groves/)

## One design, end to end

One look from the firmware logo to the desktop: the same type, colour and motion in the login screen, the shell, the windows and the settings. Every value comes from one file, and the mockups are the contract for what ships. [Design language](/docs/design/)

## A host with nothing to break

The system is read-only and has no package manager. Apps are Flatpaks. Compilers and command-line tools live in groves, so you can break and rebuild them without touching the host.

## Finished on named hardware

Two or three reference machines are tuned and measured: text, colour, latency, motion, sound and the touchpad. A release that misses a budget on them does not ship. The budgets are in the [polish programme RFC]({{rfcs}}/2026-12-10-polish-programme.md).

## What Alder is not

- **Not a new kernel, compositor or toolkit.** It reuses Fedora's, KDE's KWin and GTK 4.
- **Not a Plasma or GNOME re-skin.** It runs KWin without Plasma's shell and writes its own.
- **Not a distribution in the packaging sense.** It is an image derived from Fedora's, so Alder does not maintain a package ecosystem.
