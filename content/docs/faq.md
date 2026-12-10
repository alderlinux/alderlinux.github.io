---
title: FAQ
summary: Short answers about what Alder is, what it is built from, and when you can use it.
---

## Can I install it?

Not yet. Alder is pre-alpha, in Phase 0. The first thing a person will be able to install is [Groves](/docs/groves/), on any distribution, from Flathub. See [status](/docs/status/).

## Are the pictures screenshots?

No. They are design mockups, labelled as such, and they are the contract for what will be built. A mockup is replaced by a screenshot of the real thing when there is one.

## Is Alder a new Linux distribution?

It is an image derived from Fedora's bootc image, with its own desktop on top. Fedora carries the kernel, the security updates and the signed boot chain. Alder does not maintain a package ecosystem. See [architecture](/docs/architecture/).

## Why Fedora and not Debian, Arch or NixOS?

Fedora ships Atomic variants of KDE and GNOME, so the whole platform layer installs from its own repositories, and bootc is its supported route to image-based systems. The alternatives are weighed in the [architecture document]({{docsrc}}/architecture.md#base-os-derive-do-not-build).

## Why KWin, and is this just KDE?

KWin is the one complete compositor that is open to an outside shell and outside effects, scripts and decorations without a fork. Alder runs it without Plasma's shell and writes its own. Colour management, HDR, fractional scaling, gestures and screen sharing come with it. See [the KWin RFC]({{rfcs}}/2026-12-10-kwin-platform.md).

## What happened to COSMIC?

It was the first plan, chosen because it is written in Rust. An independent review found it lacks HDR, colour management and night light, and cannot be extended without a fork. The record is the [rejected COSMIC RFC]({{rfcs}}/2026-12-10-cosmic-platform.md).

## What if the plan does not work?

Phase 0 exists to find out. If a KWin session without Plasma's shell, or a GTK taskbar on it, does not work, the fallback is Plasma arranged as a taskbar in Alder's look. See the [gate review](/docs/roadmap/#the-five-gates).

## How do I install software?

Apps are Flatpaks from Flathub, and Bazaar is the store. The system is read-only and has no package manager. Compilers and command-line tools live in [groves](/docs/groves/).

## Does Groves need Alder?

No. It is a standalone app, for any distribution with Podman, and it ships first.

## Will it work with my Distrobox boxes?

Groves shows existing Distrobox boxes as cards and opens, updates and deletes them without changing how they are set up.

## Which hardware will it support?

Alder is finished on two or three named reference machines, not on everything. Naming them is an owner decision that blocks the first and fifth gates. Other hardware will run what Fedora runs, without Alder's tuning.

## Why Rust and GTK 4?

The shell and Alder's apps are Rust on GTK 4 and libadwaita, because GTK is mature, has layer-shell support and is what the apps around Alder use. See the [GTK shell RFC]({{rfcs}}/2026-12-10-gtk-shell.md).

## What are the licences?

Code is GPL-3.0-only, design tokens are MIT and artwork is CC BY-SA 4.0. See [licences](/docs/licences/).

## Where do I ask something else?

Open an [issue]({{issues}}). Issues are the only intake channel.
