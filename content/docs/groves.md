---
title: Groves
summary: The app for development environments. Groves 0.1 is built, and its pictures here are screenshots of the real app.
---

A **grove** is a development environment: its own Linux (Ubuntu, Fedora, Arch or Debian) in a rootless Podman container that shares the host's kernel, with its own packages and, by default, its own home. Several stand side by side without touching the ground they share.

**Groves** is the app that makes this a product instead of a set of commands. Each grove is a card with the two things people do most, open a terminal in it and open VS Code attached to it, plus its state, size, an update button, a way to rebuild it without losing work, and a way to delete it.

> **Groves 0.1 is built.** The screenshots below are of the real app, running on Linux. Groves has also [run in a development image]({{docsrc}}/evidence/m2/README.md) in a virtual machine. The source, the design specification and what runs so far are in [the Groves source in the Alder repository](https://github.com/alderlinux/alder/tree/main/apps/groves).

## Screenshots

{{gallery groves-all groves-creating groves-terminal groves-detail groves-new groves-update groves-exported-apps groves-error groves-first-run}}

## Built in

Groves is part of the Alder image from M1. The host has no package manager, so compilers, runtimes and tools live in groves.

## What it does

- **A real application.** Groves talks to Podman's API directly and never runs the `distrobox` command, so a card changes the moment the state does and creating a grove shows real progress. A terminal is built in. See the [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md).
- **Your boxes, untouched.** Environments you already made with Distrobox appear as cards. Groves opens, updates and deletes them and never changes how they are set up.
- **Reset without loss.** Rebuilding a grove keeps its home and your projects. That is a stated claim about the code, to be proved, not a hope.
- **Plain diagnosis.** When Podman is missing or misconfigured, Groves says so in plain words.

Groves is for development environments. Bazaar is for apps. They do not overlap.

## The designs

The design mockups go beyond 0.1: the card anatomy and its states, and Groves on the desk of the Alder image.

{{gallery 08-groves 08b-grove-detail 08c-grove-create 08g-groves-first-run 08h-groves-states 08i-groves-in-the-shell}}

## Releases

- **Groves 0.1:** create a grove from the curated list or any image, open it in the embedded terminal, see its states, update it, delete it, adopt existing Distrobox boxes.
- **Groves 1.0:** export apps to the host, open VS Code attached, reset and recovery, limits, translations, an accessibility pass.
- **In the image:** included from M1, and in M2 the shell names the grove a window runs in.

The plan is on the [roadmap](/docs/roadmap/#groves).

## Read more

- [Groves RFC]({{rfcs}}/2026-12-10-groves.md) and [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md)
- [The design specification]({{designsrc}}/groves.md)
- [Groves source](https://github.com/alderlinux/alder/tree/main/apps/groves)
