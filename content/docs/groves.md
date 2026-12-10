---
title: Groves
summary: The app for development environments. It ships first, on Flathub, for any distribution, and it does not need Alder.
---

A **grove** is a development environment: its own Linux (Ubuntu, Fedora, Arch or Debian) in a rootless Podman container that shares the host's kernel, with its own packages and, by default, its own home. Several stand side by side without touching the ground they share.

**Groves** is the app that makes this a product instead of a set of commands. Each grove is a card with the two things people do most, open a terminal in it and open VS Code attached to it, plus its state, size, an update button, a way to rebuild it without losing work, and a way to delete it.

> **In development, not released.** The source, the design specification and what runs so far are in [the Groves repository](https://github.com/alderlinux/groves).

{{shot 08-groves}}

## Why it comes first

Alder's host cannot be changed by installing things: it has no package manager. Compilers, runtimes and tools therefore live in groves. Groves needs no compositor, no shell and no image, so it does not wait for anything else in the plan. It is the first thing with Alder's name on it that a person can install, and it tests the engineering method, the design language in real GTK, and whether anyone wants it.

## What it does

- **A real application.** Groves talks to Podman's API directly and never runs the `distrobox` command, so a card changes the moment the state does and creating a grove shows real progress. A terminal is built in. See the [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md).
- **Your boxes, untouched.** Environments you already made with Distrobox appear as cards. Groves opens, updates and deletes them and never changes how they are set up.
- **Reset without loss.** Rebuilding a grove keeps its home and your projects. That is a stated claim about the code, to be proved, not a hope.
- **Plain diagnosis.** When Podman is missing or misconfigured, Groves says so in plain words.

Groves is for development environments. Bazaar is for apps. They do not overlap.

## The screens

{{shot 08b-grove-detail}}

{{shot 08c-grove-create}}

{{shot 08h-groves-states}}

## Releases

- **Groves 0.1:** create a grove from the curated list or any image, open it in the embedded terminal, see its states, update it, delete it, adopt existing Distrobox boxes. The target is Flathub, as `dev.alderlinux.Groves`, and the exit test is that it installs and works on Fedora Workstation, Fedora Silverblue, Ubuntu, Arch and Debian.
- **Groves 1.0:** export apps to the host, open VS Code attached, reset and recovery, limits, translations, an accessibility pass.
- **On Alder:** preinstalled in M1, and in M2 the shell names the grove a window runs in.

The exit test for 0.1 and the rest of the plan are on the [roadmap](/docs/roadmap/#groves-ships-first).

## Read more

- [Groves RFC]({{rfcs}}/2026-12-10-groves.md) and [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md)
- [The design specification]({{designsrc}}/groves.md)
- [Groves repository](https://github.com/alderlinux/groves)
