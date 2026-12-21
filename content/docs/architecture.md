---
title: Architecture
summary: The stack layer by layer. What is reused, what Alder writes, and where each design is specified.
---

The rule that shapes everything: **Alder owns what the user sees, touches and feels, and nothing underneath that it does not have to.** Each layer below names what is reused and what Alder writes. The designs are written up as [RFCs]({{rfcs}}/README.md); the long form is [architecture.md]({{docsrc}}/architecture.md).

> **Partly run, in a virtual machine only.** A Fedora bootc image has booted, updated and rolled back, and a private ISO build has installed offline and reached a desktop with Alder’s taskbar, Files, Terminal, Editor and Groves, in a KWin session without `plasmashell`. Nothing has run on real hardware, and the rest of the stack is still a plan. See [status](/docs/status/); the [roadmap](/docs/roadmap/) says what proves each part.

## The layers

| Layer | Choice | Alder writes | Spec |
| --- | --- | --- | --- |
| Base | A Fedora bootc image. Fedora carries the kernel, the security updates and the signed boot chain. | A recipe, a package list, defaults, branding | [Base image and updates]({{rfcs}}/2026-12-10-base-image-and-updates.md) |
| Updates | bootc A/B deployments from a registry, signed with cosign; an installed machine accepts only the release key’s signature | `alder-update`, a small service with a state machine | [Releases and signing]({{rfcs}}/2026-12-10-releases-and-signing.md) |
| Compositor | KWin, unmodified, run without Plasma's shell and extended through its own extension points | Window effects, scripts, the overview, a window decoration | [KWin as the platform]({{rfcs}}/2026-12-10-kwin-platform.md) |
| Session services | Plasma's, without `plasmashell`: power, displays, portals, polkit, locker, login; PipeWire, NetworkManager | Lock and login themes, a notification service | [Notification model]({{rfcs}}/2026-12-10-notification-model.md) |
| Shell | GTK 4 on layer-shell, in Rust | Taskbar, launcher, notifications, quick settings, wallpaper | [GTK shell]({{rfcs}}/2026-12-10-gtk-shell.md) |
| Alder's apps | GTK 4 and libadwaita, in Rust | Groves, Settings, Welcome, the update interface | [GTK shell]({{rfcs}}/2026-12-10-gtk-shell.md) |
| Look across toolkits | One generator and one writer; colours, fonts, icons and cursors for other people's apps | The theme bridges and the appearance service | [Theming tiers]({{rfcs}}/2026-12-10-theming-tiers.md) |
| Hardware | NVIDIA and proprietary Wi-Fi and Bluetooth drivers, in the one image (in progress) | Packaging and defaults |
| Apps | Alder Files, Terminal and Editor in the image; Flatpaks from Flathub; Bazaar as the store; GNOME's everyday apps | Curation and defaults | [Default apps]({{rfcs}}/2026-12-10-default-apps.md) |
| Development | Groves, built into the image, on rootless Podman | The Groves app | [Groves]({{rfcs}}/2026-12-10-groves.md) |
| Finish | Named reference machines, budgets, golden samples | The polish programme | [Polish programme]({{rfcs}}/2026-12-10-polish-programme.md) |

## Base

Alder is built on Fedora bootc: the recipe starts `FROM quay.io/fedora/fedora-bootc` and adds the desktop packages and Alder's own binaries. Fedora supplies the kernel, Mesa and firmware updates, SELinux policy, security updates and signed boot components. Fedora’s release and logo packages are removed, and the installer, the boot entry and `os-release` say Alder Linux.

The aim is to include the drivers a machine needs without extra setup. Real hardware and Secure Boot checks are still outstanding. See [status](/docs/status/).

## Compositor

The compositor is KWin, run without Plasma's shell and extended through its own extension points: effects, scripts and decorations, with the shell attached over layer-shell. Window motion, snapping, the overview, latency, colour management, HDR, fractional scaling and screen locking are all KWin's, which is why Alder builds on it.

## Shell and toolkit

The shell is Alder's own: GTK 4 on gtk4-layer-shell, written in Rust. It draws the taskbar, launcher, notifications and quick settings. Other people's apps keep their own frames, in Alder's colours where they take them.

## Engineering

Decisions in the shell are small pure functions with claims that are proved, modelled or property-tested, and effects live at the edge. The [engineering notes]({{docsrc}}/engineering.md) give the tiers and the crate map, and [verification]({{docsrc}}/verification.md) says what is proved, what is only tested, and what proofs do not reach.

## Where to read more

- [All RFCs]({{rfcs}}/README.md) and the [open issues]({{issues}}).
