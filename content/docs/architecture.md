---
title: Architecture
summary: The stack layer by layer. What is reused, what Alder writes, and where each decision is recorded.
---

The rule that shapes everything: **Alder owns what the user sees, touches and feels, and nothing underneath that it does not have to.** Each layer below names what is reused and what Alder writes. The decisions are recorded as [RFCs]({{rfcs}}/README.md); the long form, including the alternatives that lost, is [architecture.md]({{docsrc}}/architecture.md).

> **Partly run, in a virtual machine only.** A Fedora bootc image has booted, updated and rolled back, and a KWin 6.8.4 session without `plasmashell` has run with an unstyled Rust GTK 4 taskbar on KWin's window list. Nothing has run on real hardware, and the rest of the stack is still a plan. See [status](/docs/status/); the [roadmap](/docs/roadmap/) says what proves each part.

## The layers

| Layer | Choice | Alder writes | Decision |
| --- | --- | --- | --- |
| Base | A Fedora bootc image. Fedora carries the kernel, the security updates and the signed boot chain. | A recipe, a package list, defaults, branding | [Base image and updates]({{rfcs}}/2026-12-10-base-image-and-updates.md) |
| Updates | bootc A/B deployments from a registry, signed with cosign | `alder-update`, a small service with a state machine | [Releases and signing]({{rfcs}}/2026-12-10-releases-and-signing.md) |
| Compositor | KWin, unmodified, run without Plasma's shell and extended through its own extension points | Window effects, scripts, the overview, a window decoration | [KWin as the platform]({{rfcs}}/2026-12-10-kwin-platform.md) |
| Session services | Plasma's, without `plasmashell`: power, displays, portals, polkit, locker, login; PipeWire, NetworkManager | Lock and login themes, a notification service | [Notification model]({{rfcs}}/2026-12-10-notification-model.md) |
| Shell | GTK 4 on layer-shell, in Rust | Taskbar, launcher, notifications, quick settings, wallpaper | [GTK shell]({{rfcs}}/2026-12-10-gtk-shell.md) |
| Alder's apps | GTK 4 and libadwaita, in Rust | Groves, Settings, Welcome, the update interface | [GTK shell]({{rfcs}}/2026-12-10-gtk-shell.md) |
| Look across toolkits | One generator and one writer; colours, fonts, icons and cursors for other people's apps | The theme bridges and the appearance service | [Theming tiers]({{rfcs}}/2026-12-10-theming-tiers.md) |
| Apps | Flatpaks from Flathub; Bazaar as the store; Ghostty as the terminal; GNOME's everyday apps | Curation and defaults | [Default apps]({{rfcs}}/2026-12-10-default-apps.md) |
| Development | Groves, on rootless Podman | The Groves app | [Groves]({{rfcs}}/2026-12-10-groves.md) |
| Finish | Named reference machines, budgets, golden samples | The polish programme | [Polish programme]({{rfcs}}/2026-12-10-polish-programme.md) |

## Base: derive, do not build

Alder starts `FROM quay.io/fedora/fedora-bootc`, adds the desktop packages and its own binaries. That buys a kernel that tracks upstream, Mesa and firmware updates, SELinux policy, a security team, and a boot chain a firmware already trusts. It costs two rebases a year and the removal of Fedora's branding, both small next to maintaining a distribution.

The alternatives that were weighed and rejected for now (BuildStream and Freedesktop SDK, an imported kernel, Arch with mkosi, NixOS, Debian or Ubuntu, from scratch) are in the [architecture document]({{docsrc}}/architecture.md#base-os-derive-do-not-build) with the reasons.

## Compositor: KWin, extended

Sorting what a user feels by the component that produces it shows why the compositor matters more than the shell. Window open, close and snap, the workspace switch, the overview, latency and frame pacing, colour management, HDR, fractional scaling and screen locking are all the compositor's. A shell on a compositor it cannot change controls one row of that list.

KWin is complete, and it is the one complete compositor that is open to an outside shell (layer-shell) and to outside effects, scripts and decorations without a fork. Alder commits to it; there is no second compositor. The earlier plan, cosmic-comp, was dropped because it lacks HDR, colour management and night light and cannot be extended without a fork: see the [rejected COSMIC RFC]({{rfcs}}/2026-12-10-cosmic-platform.md).

## Shell and toolkit

The shell is Alder's own: GTK 4 on gtk4-layer-shell, written in Rust. It draws the taskbar, launcher, notifications and quick settings. Other people's apps keep their own frames, in Alder's colours where they take them.

## Engineering

Decisions in the shell are small pure functions with claims that are proved, modelled or property-tested, and effects live at the edge. The [engineering notes]({{docsrc}}/engineering.md) give the tiers and the crate map, and [verification]({{docsrc}}/verification.md) says what is proved, what is only tested, and what proofs do not reach.

## Where to read more

- [Landscape, December 2026]({{docsrc}}/landscape.md): the state of KWin, GTK as a shell toolkit, Distrobox and Podman, COSMIC, bootc and Fedora Atomic, with sources.
- [Scope, effort and risks]({{docsrc}}/scope-and-risks.md): why this shape, how big it is, what is deliberately out.
- [All RFCs]({{rfcs}}/README.md) and the [open issues]({{issues}}).
